"""The submission page (web/index.php), which keeps a queue that the worker collects."""
import hashlib
import os
import re
from functools import partial

import requests

from . import CONFIG
from .ledger import Ledger, Refused

URL = CONFIG["site"]["submit_page"]


class Page:
    def __init__(self):
        self.key = os.environ["SUBMIT_KEY"]
        self.ids = {}   # from the name used in our public records to the page's own id

    def _call(self, action: str, **data) -> requests.Response:
        r = requests.post(URL, params={"api": action}, json={"key": self.key, **data},
                          headers={"User-Agent": "Mozilla/5.0 (compatible; proof-explainer)"},
                          timeout=90)
        r.raise_for_status()
        return r

    @staticmethod
    def _state(ledger: Ledger) -> dict:
        """What the page tells its visitors."""
        limits, message = CONFIG["limits"], ""
        try:
            ledger.check_open()
            if not CONFIG["open_to_everyone"]:
                message = "Submissions are not open yet. Please come back soon."
        except Refused as reason:
            message = str(reason)
        return {"open": not message, "message": message, "max_pdf_mb": limits["max_pdf_mb"],
                "per_day": limits["per_user_per_day"], "per_visitor": limits["per_user_total"]}

    def waiting(self, ledger: Ledger) -> list[dict]:
        """The page's queue, oldest first, in the form of GitHub issues."""
        found = []
        for r in self._call("queue", state=self._state(ledger)).json()["requests"]:
            # Whoever knows an id can see that request, so the public records hold a hash of it.
            ref = "page-" + hashlib.sha256(r["id"].encode()).hexdigest()[:12]
            self.ids[ref] = r["id"]
            # The answers become a form, so they must not be able to add headings to it.
            line = {k: " ".join(r[k].split()) for k in ("link", "reader", "focus")}
            issue = {"number": ref, "user": {"login": "page"}, "owner": r["owner"] is True,
                     "body": f"### Paper\n\n{line['link']}\n\n### Reader\n\n{line['reader']}\n\n"
                             f"### Focus\n\n{line['focus']}\n"}
            if r["file"]:
                issue["pdf"] = partial(self._pdf, r["id"])
            found.append(issue)
        return found

    def _pdf(self, request_id: str) -> bytes:
        return self._call("pdf", id=request_id).content

    def _update(self, ref: str, **data):
        if ref not in self.ids:     # another run collected it
            self.waiting(Ledger())
        if ref in self.ids:         # otherwise the page has dropped it
            self._call("update", id=self.ids[ref], **data)

    def started(self, ref: str):
        try:
            self._update(ref, status="working")
        except requests.RequestException:
            pass    # only the wording on the request's page depends on it

    def reply(self, ref: str, text: str, done: bool, title: str = ""):
        """Show the answer on the request's page: a link to the explainer, or the reason."""
        link = re.search(r"https://\S+", text) if done else None
        self._update(ref, status="done" if link else "declined",
                     url=link[0] if link else "", message="" if link else text)
