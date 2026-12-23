"""Work through the waiting requests. Runs inside GitHub Actions."""
import os
from datetime import datetime, timedelta

import anthropic
import requests

from . import CONFIG
from . import paper as papers
from . import render, write
from .github import GitHub, form, issue_title, plain, push
from .ledger import Ledger, Refused, now
from .page import Page

LEVELS = {
    "Researcher in the area": "a researcher in this area of theory who has not read this paper",
    "Theory graduate student": "a graduate student in theoretical computer science who does not "
                               "work in this area",
    "Advanced undergraduate": "a strong undergraduate who has had one course each in algorithms "
                              "and complexity",
}
DEFAULT_LEVEL = "Theory graduate student"


def site_link(name: str) -> str:
    return f"{render.SITE_URL}/papers/{name}.html"


def existing(key: str, top: list[str] = []) -> str:
    """The reply to give if this paper has been explained already, or an empty string.

    A paper is recognized by its arXiv, ECCC or ePrint number whatever the version, by its
    file, or by an explained paper's title appearing at the top of its first page. The title
    does not count if that explainer was made from an uploaded PDF, since anyone could upload
    a fake under a real paper's title to keep the real one out.
    """
    for path in render.STORE.glob("*.md"):
        meta, _ = render.load(path)
        if meta["key"] == key or meta["paper_url"] and papers.has_title(top, meta["title"]):
            text = f"This paper is already explained: {site_link(path.stem)}"
            if meta["paper_url"]:
                text += f"\n\nThe explainer was made from {meta['paper_url']}."
            return text
    for item in render.expositions():
        if papers.has_title(top, item["paper"]):
            return ("There is already an exposition of this paper: "
                    f"{render.SITE_URL}/expositions/{item['file']}")
    return ""


def check_account(gh: GitHub, login: str):
    user = gh.user(login)
    age = now() - datetime.fromisoformat(user["created_at"])
    days = CONFIG["limits"]["min_account_age_days"]
    if user["type"] != "User" or age < timedelta(days=days):
        raise Refused(f"To keep bots from using up the credit, requests are taken only from "
                      f"personal GitHub accounts at least {days} days old.")


def halts(error: Exception) -> bool:
    """True when every later call would fail too: no credit, or a bad key."""
    return isinstance(error, anthropic.APIStatusError) and (
        error.status_code in (401, 402, 403) or "credit balance" in str(error).lower())


def check_visitor(ledger: Ledger, issue: dict, gh: GitHub | Page):
    """Raise Refused unless this person may submit now. The owner always may."""
    login = issue["user"]["login"]
    by_page = isinstance(gh, Page)
    if issue["owner"] if by_page else login.lower() == gh.owner.lower():
        return
    if not CONFIG["open_to_everyone"]:
        raise Refused("The explainer is not open for submissions yet. Please try again soon.")
    if not by_page:     # the page has checked its visitors already
        check_account(gh, login)
        ledger.check_user(login)


def answer_free(gh: GitHub | Page, ledger: Ledger, number, found: str) -> bool:
    """Point to an explainer that exists already."""
    gh.reply(number, found, done=True)
    ledger.count("already explained")
    ledger.save()
    push(f"Answer request #{number}")
    return False


def process(gh: GitHub | Page, claude, ledger: Ledger, issue: dict) -> bool:
    """Handle one request, from GitHub or the submission page. Returns True if it used paid calls."""
    number, login = issue["number"], issue["user"]["login"]
    earlier = [e for e in ledger.entries if e["issue"] == number]
    if any(e["status"] == "done" and not e.get("told") for e in earlier):
        return False    # written; the reply goes out once the site is published
    # Its run died, or the page could not be told how it ended. Either way, do not pay for it
    # again without being asked. Reopening an issue is asking; nothing on the page is.
    if any(e["status"] == "reserved" or isinstance(number, str) for e in earlier):
        for e in earlier:
            if e["status"] == "reserved":
                e["status"] = "failed"
        push(f"Close interrupted request #{number}")
        gh.reply(number, "This request was interrupted before it finished. Sorry about that. "
                         "You can submit the paper again.", done=False)
        return False

    entry, cost = None, write.Cost()
    try:
        ledger.check_open()
        answers = form(issue["body"])
        source = papers.find(answers.get("Paper", "")) if "pdf" not in issue else \
            papers.Source("", "", "")
        if found := existing(source.key):
            return answer_free(gh, ledger, number, found)
        check_visitor(ledger, issue, gh)
        paper = papers.upload(issue["pdf"]()) if "pdf" in issue else papers.fetch(source)
        key = paper.source.key
        if found := existing(key, paper.top):
            return answer_free(gh, ledger, number, found)
        level = LEVELS.get(answers.get("Reader", ""), LEVELS[DEFAULT_LEVEL])
        focus = answers.get("Focus", "")[:500].replace("<", " ")

        entry = ledger.reserve(login, key, number,
                               write.worst_case(claude, paper, level, focus))
        ledger.save()
        push(f"Reserve credit for #{number}")
        gh.started(number)

        e = write.explain(claude, paper, level, focus, cost)
        entry["file"] = render.save(key, {"title": e.title, "authors": e.authors, "summary": e.summary,
                          "paper_url": paper.source.page_url, "date": now().date().isoformat(),
                          "model": ", ".join(sorted(cost.models))}, e.body)
        ledger.settle(entry, cost.usd, "done")
        ledger.save()
        push(f"Explain {key} (#{number})")
        return True
    except (Refused, papers.PaperError) as error:
        reason = str(error)
        ledger.count("turned away")
        print(f"#{number} turned away: {reason}")
    except write.NotSuitable as error:
        ledger.settle(entry, cost.usd, "not suitable")
        reason = "This does not look like a paper with a proof to explain. " + plain(str(error))
    except write.WriteFailed as error:
        ledger.settle(entry, cost.usd, "failed")
        reason = str(error)
    except anthropic.APIError as error:
        print(f"#{number}: {type(error).__name__}: {error}")
        # A call rejected outright costs nothing. One that broke off part way may have been
        # billed, so then the reserved amount stands.
        if entry and isinstance(error, anthropic.APIStatusError) and \
                error.response.status_code >= 400:
            ledger.settle(entry, cost.usd, "failed")
        elif entry:
            entry["status"] = "failed"
        if halts(error):
            ledger.halted = "the API credit has run out or the key no longer works."
        reason = "Claude's API returned an error, so this paper was not explained."
    ledger.save()
    push(f"Close request #{number}")
    gh.reply(number, reason, done=False)
    return entry is not None


def desks() -> list[GitHub | Page]:
    """The places requests come from."""
    return [GitHub()] + ([Page()] if os.environ.get("SUBMIT_KEY") else [])


def say(name: str, value: bool):
    """Tell the later steps of the GitHub Action something."""
    if path := os.environ.get("GITHUB_OUTPUT"):
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"{name}={str(value).lower()}\n")


def work():
    ledger, claude, paid, more = Ledger(), write.client(), 0, False
    for desk in desks():
        try:
            for issue in desk.waiting(ledger):
                if more := paid >= CONFIG["limits"]["papers_per_run"]:
                    break
                used = process(desk, claude, ledger, issue)
                print(f"{issue['number']}: handled, {'paid' if used else 'no paid calls'}")
                paid += used
        except requests.RequestException as error:
            # One place being out of reach must not hold up the other. The next run tries again.
            print(f"{type(desk).__name__} did not answer: {type(error).__name__}")
    say("more", more)
    say("finished", any(e["status"] == "done" and not e.get("told") for e in ledger.entries))


def notify():
    """After publishing, tell people their explainers are ready."""
    ledger = Ledger()
    by_kind = {type(desk): desk for desk in desks()}
    for e in ledger.entries:
        if e["status"] == "done" and not e.get("told"):
            desk = by_kind.get(Page if isinstance(e["issue"], str) else GitHub)
            if not desk:
                continue
            meta, _ = render.load(render.STORE / f"{e['file']}.md")
            try:
                desk.reply(e["issue"], f"Your explainer is ready: {site_link(e['file'])}\n\n"
                           "It was written by AI and no person has checked it, so trust the paper "
                           "over the explainer.", done=True, title=issue_title(meta["title"]))
            except requests.RequestException as error:
                print(f"{type(desk).__name__} did not answer: {type(error).__name__}")
                continue
            e["told"] = True
            ledger.save()
    push("Record replies")
    if os.environ.get("MORE") == "true":
        by_kind[GitHub].run_again()
