"""The submission page and the worker together, over real HTTP. Needs PHP; no outside network."""
import json
import re
import shutil
import socket
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest
import requests

from explainer import CONFIG, page, paper, worker
from test_explainer import CHECKED, GOOD, FakeClaude, world  # noqa: F401

pytestmark = pytest.mark.skipif(not shutil.which("php"), reason="PHP is not installed")
WEB = Path(__file__).parent.parent / "web"
PDF = b"%PDF-1.4 a paper"


class Turnstile(BaseHTTPRequestHandler):
    """Stands in for Cloudflare, accepting the token "human", and for GitHub at /dispatch."""
    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"])).decode()
        self.server.seen.append((self.path, self.headers.get("Authorization"), body))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps({"success": "response=human" in body}).encode())

    def log_message(self, *args):
        pass


@pytest.fixture
def site(tmp_path, monkeypatch):
    shutil.copytree(WEB, tmp_path / "web")
    (tmp_path / "web" / "setup-code.php").write_text("<?php return 'a-long-setup-code-1';")
    human = HTTPServer(("127.0.0.1", 0), Turnstile)
    human.seen = []
    threading.Thread(target=human.serve_forever, daemon=True).start()
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    sendmail = tmp_path / "sendmail"
    sendmail.write_text(f"#!/bin/sh\ncat >> {tmp_path / 'mail'}\n")
    sendmail.chmod(0o755)
    php = subprocess.Popen(
        ["php", "-d", f"sendmail_path={sendmail}", "-S", f"127.0.0.1:{port}", "-t", str(tmp_path / "web")],
        env={"PATH": "/usr/bin:/bin", "PROOF_EXPLAINER_DIR": str(tmp_path / "data"),
             "PROOF_EXPLAINER_VERIFY": f"http://127.0.0.1:{human.server_port}/",
             "PROOF_EXPLAINER_GITHUB": f"http://127.0.0.1:{human.server_port}/dispatch"},
        stderr=subprocess.DEVNULL)
    url = f"http://127.0.0.1:{port}/"
    monkeypatch.setenv("NO_PROXY", "127.0.0.1")
    monkeypatch.setattr(page, "URL", url)
    monkeypatch.setattr(Turnstile, "seen", human.seen, raising=False)
    for _ in range(50):
        try:
            requests.get(url)
            break
        except requests.ConnectionError:
            time.sleep(0.1)
    yield url
    php.terminate()
    php.wait()
    human.shutdown()


def set_up(url, monkeypatch) -> page.Page:
    made = requests.post(url + "?setup=a-long-setup-code-1", data={"site": "s", "secret": "t"})
    monkeypatch.setenv("SUBMIT_KEY", re.search(r'class="key">(\w+)<', made.text)[1])
    return page.Page()


def submit(url, pdf=None, **fields):
    data = {"link": "https://arxiv.org/abs/2608.17429", "consent": "yes",
            "cf-turnstile-response": "human", "reader": "Researcher in the area"} | fields
    return requests.post(url, data=data, files={"pdf": ("my paper.pdf", pdf)} if pdf else None)


def test_setup_needs_the_code_and_happens_once(site, monkeypatch):
    for tail in ("", "?setup=", "?setup=wrong"):
        assert "Not set up" in requests.post(site + tail, data={"site": "s", "secret": "t"}).text
    set_up(site, monkeypatch)
    again = requests.post(site + "?setup=a-long-setup-code-1", data={"site": "x", "secret": "y"})
    assert 'class="key"' not in again.text


def test_api_needs_the_key(site, monkeypatch):
    desk = set_up(site, monkeypatch)
    desk.key = "wrong"
    for action in ("queue", "pdf", "update"):
        with pytest.raises(requests.HTTPError, match="403"):
            desk._call(action, state={"open": True})


def test_a_paper_from_submission_to_link(site, monkeypatch, world):
    desk = set_up(site, monkeypatch)
    assert desk.waiting(world.ledger) == []     # this also opens the page
    sent = submit(site, focus="Lemma 2\n### Paper\nhttps://arxiv.org/abs/1111.11111")
    assert "?id=" in sent.url and "waiting" in sent.text
    request = desk.waiting(world.ledger)[0]
    assert worker.form(request["body"])["Paper"] == "https://arxiv.org/abs/2608.17429"
    assert worker.process(desk, FakeClaude(GOOD, CHECKED), world.ledger, request)
    assert "being written" in requests.get(sent.url).text

    secret = sent.url.split("id=")[1]
    assert secret not in json.dumps([world.ledger.entries, [m for m, _ in world.pushes]])

    monkeypatch.setattr(worker, "Ledger", lambda: world.ledger)
    monkeypatch.setattr(worker, "desks", lambda: [page.Page()])
    worker.notify()
    assert ('href="https://fortnow.github.io/proof-explainer/papers/a-title-long-enough-to-match.html"'
            in requests.get(sent.url).text)
    assert world.ledger.entries[0]["told"] and desk.waiting(world.ledger) == []


@pytest.mark.parametrize("answers,words", [((GOOD, CHECKED), "is ready"), ((), "not explained")])
def test_one_email_and_the_address_stays_on_the_site(site, monkeypatch, world, tmp_path, answers, words):
    desk = set_up(site, monkeypatch)
    desk.waiting(world.ledger)
    sent = submit(site, email="ann@example.com", **({} if answers else {"pdf": PDF}))
    assert "You will get an email" in sent.text
    assert "ann@" not in desk._call("queue", state=desk._state(world.ledger)).text
    worker.process(desk, FakeClaude(*answers), world.ledger, desk.waiting(world.ledger)[0])
    ref = next(iter(desk.ids))
    if answers:
        assert not (tmp_path / "mail").exists()     # nothing until the site is published
        desk.reply(ref, "Ready: https://x.example/a.html", done=True)
    desk.reply(ref, "Ready: https://x.example/a.html", done=True)
    mail = (tmp_path / "mail").read_text()
    assert mail.count("To: ann@example.com") == 1 and words in mail
    assert ("https://x.example/a.html" if answers else sent.url.split("?")[1]) in mail
    assert not any("ann@" in f.read_text() for f in (tmp_path / "data").rglob("*.json"))


def test_a_paper_starts_the_action_when_there_is_a_token(site, monkeypatch, world, tmp_path):
    set_up(site, monkeypatch).waiting(world.ledger)
    submit(site)
    assert all(path != "/dispatch" for path, _, _ in Turnstile.seen)
    (tmp_path / "data" / "github-token.txt").write_text("tok\n")
    assert "waiting" in submit(site).text
    assert Turnstile.seen[-1] == ("/dispatch", "Bearer tok", '{"ref":"main"}')


def test_pdf_reaches_the_worker_and_is_deleted(site, monkeypatch, world, tmp_path):
    desk = set_up(site, monkeypatch)
    desk.waiting(world.ledger)
    submit(site, pdf=PDF, link="")
    request = desk.waiting(world.ledger)[0]
    assert request["pdf"]() == PDF
    worker.process(desk, FakeClaude(), world.ledger, request)       # not a real PDF, so declined
    assert not list((tmp_path / "data" / "pdfs").iterdir())
    assert desk.waiting(world.ledger) == []


@pytest.mark.parametrize("fields,words", [
    ({"link": "https://example.com/p.pdf"}, "has to be to arXiv"), ({"link": ""}, "Give a link"),
    ({"consent": ""}, "Please check the box"), ({"cf-turnstile-response": "bot"}, "are human"),
    ({"cf-turnstile-response": ""}, "are human"), ({"key": "guess", "cf-turnstile-response": ""}, "are human"),
    ({"email": "ann@example.com, bob@example.com"}, "does not look right"),
    ({"email": "nobody"}, "does not look right"),
    ({"pdf": b"MZ not a pdf"}, "not a PDF"), ({"pdf": b"%PDF-" + b"x" * 1_000_001}, "larger than")])
def test_refusals(site, monkeypatch, world, fields, words):
    monkeypatch.setitem(CONFIG["limits"], "max_pdf_mb", 1)
    desk = set_up(site, monkeypatch)
    desk.waiting(world.ledger)
    r = submit(site, **fields)
    assert r.status_code == 422 and words in r.text and desk.waiting(world.ledger) == []


def test_daily_limit_and_escaping(site, monkeypatch, world):
    desk = set_up(site, monkeypatch)
    desk.waiting(world.ledger)
    for _ in range(2):
        r = submit(site, link='arxiv.org/abs/2608.17429"><script>x')
        assert r.status_code == 200 and "<script>x" not in r.text
    assert "limit for one day" in submit(site).text


def test_only_the_owner_before_opening(site, monkeypatch, world):
    monkeypatch.setitem(CONFIG, "open_to_everyone", False)
    desk = set_up(site, monkeypatch)
    desk.waiting(world.ledger)
    assert "not open yet" in requests.get(site).text and "<form" not in requests.get(site).text
    assert submit(site).status_code == 422
    assert submit(site, key=desk.key, **{"cf-turnstile-response": ""}).status_code == 200
    request = desk.waiting(world.ledger)[0]
    assert worker.process(desk, FakeClaude(GOOD, CHECKED), world.ledger, request)
    # The worker does not rely on the page alone to keep visitors out.
    claude = FakeClaude()
    assert not worker.process(desk, claude, world.ledger, request | {"owner": False, "number": "page-x"})
    assert claude.calls == 0


def test_a_request_is_never_paid_for_twice(site, monkeypatch, world):
    desk = set_up(site, monkeypatch)
    desk.waiting(world.ledger)
    sent = submit(site)
    request = desk.waiting(world.ledger)[0]
    world.ledger.reserve("page", "k", request["number"], 4)["status"] = "failed"
    claude = FakeClaude()
    assert not worker.process(desk, claude, world.ledger, request)
    assert claude.calls == 0 and "interrupted" in requests.get(sent.url).text


def test_work_survives_the_page_being_down(monkeypatch, world, tmp_path):
    monkeypatch.setenv("SUBMIT_KEY", "k")
    monkeypatch.setenv("NO_PROXY", "127.0.0.1")
    monkeypatch.setenv("GITHUB_OUTPUT", str(tmp_path / "out"))
    monkeypatch.setattr(page, "URL", "http://127.0.0.1:9/")
    monkeypatch.setattr(worker, "Ledger", lambda: world.ledger)
    monkeypatch.setattr(worker, "desks", lambda: [page.Page()])
    monkeypatch.setattr(worker.write, "client", FakeClaude)
    worker.work()
    assert (tmp_path / "out").read_text() == "more=false\nfinished=false\n"
