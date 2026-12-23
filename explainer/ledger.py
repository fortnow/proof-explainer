"""The record of every request and what it cost. This is what keeps spending bounded.

The worst-case cost of a paper is recorded, and pushed, before any paid call. If a run
dies, that worst case stays counted, so the total can only be overestimated.
"""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import CONFIG, ROOT

PATH = ROOT / "data" / "ledger.json"


class Refused(Exception):
    """The request is over a limit. The message is shown to the submitter."""


def now() -> datetime:
    return datetime.now(timezone.utc)


class Ledger:
    def __init__(self, path: Path = PATH):
        self.path = path
        data = json.loads(path.read_text(encoding="utf-8"))
        self.halted, self.entries = data["halted"], data["entries"]
        self.free = data.get("free", {})    # how many requests ended without a paid call, and why

    def save(self):
        self.path.write_text(json.dumps({"halted": self.halted, "free": self.free,
                                         "entries": self.entries},
                                        indent=1) + "\n", encoding="utf-8")

    def count(self, outcome: str):
        self.free[outcome] = self.free.get(outcome, 0) + 1

    @property
    def spent(self) -> float:
        return sum(e["usd"] for e in self.entries)

    def check_open(self):
        if self.halted:
            raise Refused("The explainer has stopped: " + self.halted)
        if now() >= CONFIG["budget"]["closes"]:
            raise Refused("The explainer has closed, because the credit that paid for it "
                          "has expired. The finished explainers stay available.")

    def check_user(self, user: str):
        limits = CONFIG["limits"]
        mine = [e for e in self.entries if e["user"].lower() == user.lower()]
        if len(mine) >= limits["per_user_total"]:
            raise Refused(f"Each person can have {limits['per_user_total']} papers explained, "
                          "and you have reached that.")
        day_ago = now() - timedelta(days=1)
        if (sum(datetime.fromisoformat(e["time"]) > day_ago for e in mine)
                >= limits["per_user_per_day"]):
            raise Refused(f"Each person can submit {limits['per_user_per_day']} papers a day. "
                          "Please try again tomorrow.")

    def reserve(self, user: str, key: str, issue: int | str, usd: float) -> dict:
        budget = CONFIG["budget"]
        if usd > budget["per_paper_usd"]:
            raise Refused("This paper is too long to explain within the cost limit for one paper.")
        if self.spent + usd > budget["total_usd"]:
            raise Refused("There is not enough credit left to explain this paper.")
        day_ago = now() - timedelta(days=1)
        today = sum(e["usd"] for e in self.entries
                    if datetime.fromisoformat(e["time"]) > day_ago)
        if today + usd > budget["per_day_usd"]:
            raise Refused("The explainer has reached its spending limit for today. "
                          "Please try again tomorrow.")
        entry = {"time": now().isoformat(timespec="seconds"), "user": user, "key": key,
                 "issue": issue, "usd": round(usd, 4), "status": "reserved"}
        self.entries.append(entry)
        return entry

    @staticmethod
    def settle(entry: dict, usd: float, status: str):
        entry["usd"], entry["status"] = round(usd, 4), status
