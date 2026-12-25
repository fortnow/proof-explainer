"""Run with: python -m pytest. Nothing here calls the network or a paid API."""
import io
import json
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace as NS

import httpx2
import anthropic
import pytest

from explainer import CONFIG, ledger, paper, render, worker, write

GOOD = ("<title>A Title Long Enough To Match</title><authors>A. Author</authors>"
        "<summary>S</summary><explainer>\n## One\nLet \\(x_1*y*z_1\\) be wrong.\n</explainer>")
CHECKED = "<edit><find>be wrong</find><replace>be right</replace></edit><reviewed/>"


@pytest.mark.parametrize("text,key,url", [
    ("https://arxiv.org/abs/2608.17429", "arxiv-2608.17429", "https://arxiv.org/pdf/2608.17429"),
    ("see https://arxiv.org/pdf/2608.17429v2.", "arxiv-2608.17429",
     "https://arxiv.org/pdf/2608.17429v2"),
    ("arXiv:cs/0112001", "arxiv-cs-0112001", "https://arxiv.org/pdf/cs/0112001"),
    ("https://eccc.weizmann.ac.il/report/2026/045/", "eccc-2026-045",
     "https://eccc.weizmann.ac.il/report/2026/045/download/"),
    ("https://eprint.iacr.org/2026/123.pdf", "iacr-2026-123", "https://eprint.iacr.org/2026/123.pdf"),
    ("[p.pdf](https://github.com/user-attachments/files/123/p.pdf)", "",
     "https://github.com/user-attachments/files/123/p.pdf"),
])
def test_find(text, key, url):
    s = paper.find(text)
    assert (s.key, s.pdf_url) == (key, url)


def test_unknown_link_and_hosts():
    with pytest.raises(paper.PaperError):
        paper.find("https://example.com/paper.pdf")
    assert paper._allowed("https://export.arxiv.org/x")
    assert not paper._allowed("https://notarxiv.org/x")
    assert not paper._allowed("http://arxiv.org/x")


def test_title_must_fill_whole_lines():
    top = ["asimplerproofoftheuniquegamestheorem", "aauthor"]
    assert not paper.has_title(top, "The Unique Games Theorem")
    assert paper.has_title(["theunique", "gamestheorem", "x"], "The Unique Games Theorem")
    assert paper.has_title(["exactderandomizationoflogarithmicspacelrlbpl"],
                           "Exact Derandomization of Logarithmic Space: L = RL = BPL")


def test_render_is_safe_and_keeps_math():
    body = ("## T\n<script>alert(1)</script> [x](javascript:alert(1)) ![i](http://e.com/i.png)\n\n"
            "Take \\(a_1 < b_1 \\cdot *c*\\).\n\n> **Lemma.** So\n> \\[\n> x_1 < y_2\n> \\]\n> done.\n")
    out = render.to_html(render.to_github(body))
    assert "<script" not in out and "<a " not in out and "<img" not in out
    assert "\\(a_1 &lt; b_1 \\cdot *c*\\)" in out
    assert '<div class="display">\\[x_1 &lt; y_2\\]</div>' in out
    assert out.count("<blockquote>") == 1 and "done." in out


def test_edits_apply_only_when_unambiguous():
    review = ("<edit><find>a a</find><replace>b</replace></edit>"
              "<edit><find>zz</find><replace>q</replace></edit>"
              "<edit><find>c</find><replace>d</replace></edit>")
    assert write.apply_edits("a a c", review) == ("b d", 2)


def test_cost_prices_each_attempt():
    use = dict(input_tokens=1_000_000, cache_creation_input_tokens=0, cache_read_input_tokens=0,
               output_tokens=0)
    for why, usd in (("bio", 9), ("cyber", 5), (None, 5)):
        c = write.Cost()
        c.add(NS(model="claude-opus-4-8", content=[NS(type="fallback", trigger=NS(category=why))],
                 usage=NS(iterations=[NS(model="claude-opus-5-6", **use),
                                      NS(model="claude-opus-4-8", **use)])))
        assert c.usd == pytest.approx(usd)


class FakeGitHub:
    repo, owner = "fortnow/proof-explainer", "fortnow"

    def __init__(self, age=1000, kind="User"):
        self.replies, self.age, self.kind = [], age, kind

    def user(self, login):
        made = datetime.now(timezone.utc) - timedelta(days=self.age)
        return {"type": self.kind, "created_at": made.isoformat()}

    def waiting(self, ledger):
        return []

    def started(self, issue):
        pass

    def reply(self, issue, text, done, title=""):
        self.title = title
        self.replies.append((issue, text, done))


class FakeClaude:
    """Answers the two calls in turn; an exception in the list is raised."""
    def __init__(self, *answers, tokens=50_000):
        self.answers, self.calls = list(answers), 0
        self.messages = NS(count_tokens=lambda **k: NS(input_tokens=tokens))
        self.beta = NS(messages=NS(stream=self._stream))

    def _stream(self, **kwargs):
        self.calls += 1
        answer = self.answers.pop(0)
        if isinstance(answer, Exception):
            raise answer
        usage = NS(iterations=None, input_tokens=100, cache_creation_input_tokens=50_000,
                   cache_read_input_tokens=0, output_tokens=10_000)
        message = NS(stop_reason="end_turn", model="claude-opus-5-6", usage=usage,
                     content=[NS(type="text", text=answer)])

        class Stream:
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def get_final_message(self): return message
        return Stream()


@pytest.fixture
def world(tmp_path, monkeypatch):
    path = tmp_path / "ledger.json"
    path.write_text('{"halted": null, "entries": []}')
    (tmp_path / "explainers").mkdir()
    monkeypatch.setattr(render, "STORE", tmp_path / "explainers")
    pushes = []
    monkeypatch.setattr(worker, "push", lambda m: pushes.append(
        (m, json.loads(path.read_text())["entries"])))
    monkeypatch.setattr(paper, "fetch", lambda s: paper.Paper(
        s if s.key else paper.Source("upload-1", "", ""), b"%PDF-", 5, ["atitlelongenoughtomatch"]))
    monkeypatch.setitem(CONFIG["budget"], "closes", datetime(2100, 1, 1, tzinfo=timezone.utc))
    monkeypatch.setitem(CONFIG, "open_to_everyone", True)
    return NS(ledger=ledger.Ledger(path), pushes=pushes, store=tmp_path / "explainers")


def issue(number=1, who="ann", link="https://arxiv.org/abs/2608.17429"):
    return {"number": number, "user": {"login": who},
            "body": f"### Paper\n\n{link}\n\n### Reader\n\nTheory graduate student\n\n"
                    "### Focus\n\n_No response_\n"}


def api_error(status, text):
    r = httpx2.Response(status, request=httpx2.Request("POST", "https://api.anthropic.com"))
    return anthropic.APIStatusError(text, response=r, body=None)


def test_success_reserves_before_paying_and_applies_check(world):
    gh, claude = FakeGitHub(), FakeClaude(GOOD, CHECKED)
    assert worker.process(gh, claude, world.ledger, issue())
    first = world.pushes[0][1][0]
    assert first["status"] == "reserved" and first["usd"] > 3
    done = world.ledger.entries[0]
    assert done["status"] == "done" and done["usd"] == pytest.approx(1.2008)
    meta, body = render.load(world.store / "a-title-long-enough-to-match.md")
    assert meta["key"] == "arxiv-2608.17429" and done["file"] == "a-title-long-enough-to-match"
    assert "be right" in body and meta["authors"] == "A. Author"
    assert gh.replies == []    # told only after the site is published


@pytest.mark.parametrize("second", [
    "https://arxiv.org/pdf/2608.17429v3",                              # a newer version
    "https://github.com/user-attachments/files/9/copy.pdf",            # the same paper as a PDF
    "https://eccc.weizmann.ac.il/report/2026/045/"])                   # posted elsewhere
def test_same_paper_is_not_paid_for_twice(world, second):
    gh = FakeGitHub()
    worker.process(gh, FakeClaude(GOOD, CHECKED), world.ledger, issue(1))
    claude = FakeClaude()
    assert not worker.process(gh, claude, world.ledger, issue(2, "bob", second))
    assert claude.calls == 0 and "already explained" in gh.replies[0][1]
    assert world.ledger.free == {"already explained": 1}


def pdf(first_line):
    """A one-page PDF with this text on it."""
    from pypdf import PdfWriter
    from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject
    w = PdfWriter()
    p = w.add_blank_page(600, 800)
    font = DictionaryObject({NameObject("/Type"): NameObject("/Font"),
                             NameObject("/Subtype"): NameObject("/Type1"),
                             NameObject("/BaseFont"): NameObject("/Helvetica")})
    p[NameObject("/Resources")] = DictionaryObject(
        {NameObject("/Font"): DictionaryObject({NameObject("/F1"): font})})
    s = DecodedStreamObject()
    s.set_data(f"BT /F1 12 Tf 50 700 Td ({first_line}) Tj ET".encode())
    p[NameObject("/Contents")] = w._add_object(s)
    out = io.BytesIO()
    w.write(out)
    return out.getvalue()


def test_an_arxiv_number_on_an_upload_is_not_believed(monkeypatch):
    real, asked = pdf("arXiv:2608.17429v2 The Real Paper"), []
    monkeypatch.setattr(paper, "_get", lambda url: asked.append(url) or real)
    got = paper.upload(pdf("arXiv:2608.17429v2 A Fake"))
    assert got.pdf == real and got.source.key == "arxiv-2608.17429"
    assert asked == ["https://arxiv.org/pdf/2608.17429v2"]
    plain = paper.upload(pdf("No Number Here"))
    assert plain.source.key.startswith("upload-") and not plain.source.page_url and len(asked) == 1


def test_an_upload_cannot_block_the_real_paper_by_its_title(world):
    gh = FakeGitHub()
    upload = "https://github.com/user-attachments/files/9/fake.pdf"
    assert worker.process(gh, FakeClaude(GOOD, CHECKED), world.ledger, issue(1, "eve", upload))
    assert worker.process(gh, FakeClaude(GOOD, CHECKED), world.ledger, issue(2))
    assert not worker.process(gh, FakeClaude(), world.ledger, issue(3, "bob", upload))


def test_expositions_are_found_by_title(world, monkeypatch):
    assert all((render.EXPOSITIONS / x["file"]).exists() for x in render.expositions())
    monkeypatch.setattr(paper, "fetch", lambda s: paper.Paper(s, b"%PDF-", 9,
                                                              ["theuniquegamestheorem", "openai"]))
    gh, claude = FakeGitHub(), FakeClaude()
    worker.process(gh, claude, world.ledger, issue())
    assert claude.calls == 0
    assert "/expositions/unique-games-theorem-expository.pdf" in gh.replies[0][1]


@pytest.mark.parametrize("gh", [FakeGitHub(age=10), FakeGitHub(kind="Bot")])
def test_new_and_bot_accounts_are_refused(world, gh):
    claude = FakeClaude()
    worker.process(gh, claude, world.ledger, issue())
    assert claude.calls == 0 and "keep bots" in gh.replies[0][1] and not world.ledger.entries


def spend(world, usd, who="x", days=0):
    t = (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()
    world.ledger.entries.append({"time": t, "user": who, "key": "k", "issue": 99, "usd": usd,
                                 "status": "done", "told": True})


@pytest.mark.parametrize("past,words", [
    ([(1, "ann", 0)] * 2, "a day"), ([(1, "ann", 3)] * 5, "reached that"),
    ([(39, "x", 0)], "limit for today"), ([(189, "x", 3)], "not enough credit")])
def test_limits(world, past, words):
    for usd, who, days in past:
        spend(world, usd, who, days)
    gh, claude = FakeGitHub(), FakeClaude()
    worker.process(gh, claude, world.ledger, issue())
    assert claude.calls == 0 and words in gh.replies[0][1]


def test_only_the_owner_before_opening(world, monkeypatch):
    monkeypatch.setitem(CONFIG, "open_to_everyone", False)
    gh, claude = FakeGitHub(), FakeClaude(GOOD, CHECKED)
    worker.process(gh, claude, world.ledger, issue(1))
    assert claude.calls == 0 and "not open" in gh.replies[0][1]
    assert world.ledger.free == {"turned away": 1}
    assert worker.process(gh, claude, world.ledger, issue(2, "fortnow"))


def test_closing_time(world, monkeypatch):
    monkeypatch.setitem(CONFIG["budget"], "closes", datetime(2020, 1, 1, tzinfo=timezone.utc))
    gh, claude = FakeGitHub(), FakeClaude()
    worker.process(gh, claude, world.ledger, issue())
    assert claude.calls == 0 and "closed" in gh.replies[0][1]


def test_no_credit_stops_everything(world):
    gh = FakeGitHub()
    worker.process(gh, FakeClaude(api_error(400, "Your credit balance is too low")),
                   world.ledger, issue(1))
    assert world.ledger.halted and world.ledger.entries[0]["usd"] == 0
    claude = FakeClaude()
    worker.process(gh, claude, world.ledger, issue(2, "bob"))
    assert claude.calls == 0


def test_broken_stream_keeps_the_reservation(world):
    worker.process(FakeGitHub(), FakeClaude(GOOD, api_error(200, "overloaded")),
                   world.ledger, issue())
    e = world.ledger.entries[0]
    assert e["status"] == "failed" and e["usd"] > 3 and not list(world.store.glob("*.md"))


def test_interrupted_request_is_not_paid_for_again(world):
    spend(world, 4)
    world.ledger.entries[0].update(issue=1, status="reserved")
    gh, claude = FakeGitHub(), FakeClaude()
    worker.process(gh, claude, world.ledger, issue(1))
    assert claude.calls == 0 and "interrupted" in gh.replies[0][1]


def test_replies_cannot_mention_or_link():
    from explainer.github import plain
    assert "@" not in plain("hi @fortnow https://x.y [a](b)") and "://" not in plain("https://x")


def test_finished_request_takes_the_papers_title(world, monkeypatch):
    gh = FakeGitHub()
    worker.process(gh, FakeClaude(GOOD.replace("A Title", "No \\(\\mathrm{P}^f\\) Title"), CHECKED),
                   world.ledger, issue())
    monkeypatch.setattr(worker, "GitHub", FakeGitHub)
    monkeypatch.setattr(worker, "desks", lambda: [gh])
    monkeypatch.setattr(worker, "Ledger", lambda: world.ledger)
    worker.notify()
    assert gh.title == "No P^f Title Long Enough To Match"
    assert "ready" in gh.replies[0][1] and world.ledger.entries[0]["told"]


def test_readme_lists_the_explainers(tmp_path, monkeypatch):
    readme = tmp_path / "README.md"
    readme.write_text("top\n<!-- explainers -->\n- old\n<!-- end -->\nbottom\n")
    monkeypatch.setattr(render, "ROOT", tmp_path)
    render.update_readme([("2026-12-23", "arxiv-1", {"title": "On $`\\mathrm{P}`$ [x]", "authors": "A",
                                                   "paper_url": "https://x"})])
    text = readme.read_text()
    assert "- [On P \\[x\\]](https://" in text and "/papers/arxiv-1.html), A\n<!-- end -->" in text
    assert "old" not in text and text.startswith("top") and text.endswith("bottom\n")


def test_file_names(world):
    title = "An Oracle Where No $`\\#\\mathrm{P}`$ Function: G\u00f6del's Case"
    assert render.file_name(title) == "an-oracle-where-no-sharp-p-function-godels-case"
    meta = {"title": title, "authors": "", "summary": "", "paper_url": ""}
    names = [render.save(f"k{i}", meta, "x") for i in range(3)]
    assert names[1:] == [names[0] + "-2", names[0] + "-3"]
