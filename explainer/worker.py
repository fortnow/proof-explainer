"""Work through the waiting requests. Runs inside GitHub Actions."""
from datetime import datetime, timedelta

import anthropic

from . import CONFIG
from . import paper as papers
from . import render, write
from .github import GitHub, form, issue_title, plain, push
from .ledger import Ledger, Refused, now

LEVELS = {
    "Researcher in the area": "a researcher in this area of theory who has not read this paper",
    "Theory graduate student": "a graduate student in theoretical computer science who does not "
                               "work in this area",
    "Advanced undergraduate": "a strong undergraduate who has had one course each in algorithms "
                              "and complexity",
}
DEFAULT_LEVEL = "Theory graduate student"


def site(gh: GitHub) -> str:
    return f"https://{gh.owner.lower()}.github.io/{gh.repo.split('/')[1]}"


def site_link(gh: GitHub, name: str) -> str:
    return f"{site(gh)}/papers/{name}.html"


def existing(gh: GitHub, key: str, top: list[str] = []) -> str:
    """The reply to give if this paper has been explained already, or an empty string.

    A paper is recognized by its arXiv, ECCC or ePrint number whatever the version, by its
    file, or by an explained paper's title appearing at the top of its first page.
    """
    for path in render.STORE.glob("*.md"):
        meta, _ = render.load(path)
        if meta["key"] == key or papers.has_title(top, meta["title"]):
            text = f"This paper is already explained: {site_link(gh, path.stem)}"
            if meta["paper_url"]:
                text += f"\n\nThe explainer was made from {meta['paper_url']}."
            return text
    for item in render.expositions():
        if papers.has_title(top, item["paper"]):
            return ("There is already an exposition of this paper: "
                    f"{site(gh)}/expositions/{item['file']}")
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


def process(gh: GitHub, claude, ledger: Ledger, issue: dict) -> bool:
    """Handle one request. Returns True if it used paid calls."""
    number, login = issue["number"], issue["user"]["login"]
    earlier = [e for e in ledger.entries if e["issue"] == number]
    if any(e["status"] == "done" and not e.get("told") for e in earlier):
        return False    # written; the reply goes out once the site is published
    if stuck := [e for e in earlier if e["status"] == "reserved"]:
        for e in stuck:   # its run died, so do not pay for it again without being asked
            e["status"] = "failed"
        push(f"Close interrupted request #{number}")
        gh.reply(number, "This request was interrupted before it finished. Sorry about that. "
                         "You can submit the paper again.", done=False)
        return False

    entry, cost = None, write.Cost()
    try:
        ledger.check_open()
        answers = form(issue["body"])
        source = papers.find(answers.get("Paper", ""))
        if found := existing(gh, source.key):
            gh.reply(number, found, done=True)
            return False
        if login.lower() != gh.owner.lower():
            if not CONFIG["open_to_everyone"]:
                raise Refused("The explainer is not open for submissions yet. "
                              "Please try again soon.")
            check_account(gh, login)
            ledger.check_user(login)
        paper = papers.fetch(source)
        key = paper.source.key
        if found := existing(gh, key, paper.top):
            gh.reply(number, found, done=True)
            return False
        level = LEVELS.get(answers.get("Reader", ""), LEVELS[DEFAULT_LEVEL])
        focus = answers.get("Focus", "")[:500].replace("<", " ")

        entry = ledger.reserve(login, key, number,
                               write.worst_case(claude, paper, level, focus))
        ledger.save()
        push(f"Reserve credit for #{number}")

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


def work():
    gh, ledger, claude, paid = GitHub(), Ledger(), write.client(), 0
    for issue in gh.waiting():
        if paid >= CONFIG["limits"]["papers_per_run"]:
            break
        paid += process(gh, claude, ledger, issue)


def notify():
    """After publishing, tell people their explainers are ready."""
    gh, ledger = GitHub(), Ledger()
    for e in ledger.entries:
        if e["status"] == "done" and not e.get("told"):
            meta, _ = render.load(render.STORE / f"{e['file']}.md")
            gh.reply(e["issue"], f"Your explainer is ready: {site_link(gh, e['file'])}\n\n"
                     "It was written by AI and no person has checked it, so trust the paper over "
                     "the explainer.", done=True, title=issue_title(meta["title"]))
            e["told"] = True
            ledger.save()
    push("Record replies")
    if gh.waiting():
        gh.run_again()
