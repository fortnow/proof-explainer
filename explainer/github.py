"""The few GitHub operations the worker needs."""
import os
import re
import subprocess

import requests

from . import ROOT

API = "https://api.github.com"
LABEL = "explain"


class GitHub:
    def __init__(self):
        self.repo = os.environ["GITHUB_REPOSITORY"]
        self.owner = self.repo.split("/")[0]
        self.http = requests.Session()
        self.http.headers.update({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
                                  "Accept": "application/vnd.github+json"})

    def _call(self, method: str, path: str, **kwargs):
        r = self.http.request(method, API + path, timeout=30, **kwargs)
        r.raise_for_status()
        return r.json() if r.content else None

    def waiting(self, ledger) -> list[dict]:
        """Open requests, oldest first."""
        found = self._call("GET", f"/repos/{self.repo}/issues", params={
            "labels": LABEL, "state": "open", "sort": "created", "direction": "asc",
            "per_page": 100})
        return [i for i in found if "pull_request" not in i]

    def user(self, login: str) -> dict:
        return self._call("GET", f"/users/{login}")

    def started(self, issue: int):
        """Nothing to say: the issue stays open until there is an answer."""

    def reply(self, issue: int, text: str, done: bool, title: str = ""):
        """Answer a request and close it, renaming it if a title is given."""
        self._call("POST", f"/repos/{self.repo}/issues/{issue}/comments", json={"body": text})
        self._call("PATCH", f"/repos/{self.repo}/issues/{issue}", json={
            "state": "closed", "state_reason": "completed" if done else "not_planned",
            **({"title": title} if title else {})})

    def run_again(self):
        self._call("POST", f"/repos/{self.repo}/actions/workflows/explain.yml/dispatches",
                   json={"ref": "main"})


def push(message: str):
    """Commit the ledger, the explainers and the README's list of them. Raises if they cannot be pushed."""
    def git(*args):
        subprocess.run(["git", *args], cwd=ROOT, check=True)

    git("add", "data", "explainers", "README.md")
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode == 0:
        return
    git("commit", "-q", "-m", message)
    git("pull", "-q", "--rebase")
    git("push", "-q")


def form(body: str) -> dict:
    """Read the answers out of an issue made with the form."""
    parts = re.split(r"^### (.+?)\s*$", body or "", flags=re.M)
    answers = dict(zip(parts[1::2], (p.strip() for p in parts[2::2])))
    return {k: "" if v == "_No response_" else v for k, v in answers.items()}


def issue_title(title: str) -> str:
    """A paper's title without LaTeX, which GitHub does not display in issue titles."""
    title = re.sub(r"\\(?:math|text|operatorname)\w*\*?", "", title)
    return " ".join(re.sub(r"[$`{}\\@]", "", title).split())[:200]


def plain(text: str, limit: int = 300) -> str:
    """Make model-written text safe to post: no mentions, links or markup."""
    return re.sub(r"[^\w\s.,;:'()\-]", "", text.replace("://", " "))[:limit].strip()
