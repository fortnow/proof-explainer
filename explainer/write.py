"""The two Claude calls: write the explainer, then check it against the paper."""
import base64
import re
from dataclasses import dataclass, field
from pathlib import Path

import anthropic

from . import CONFIG
from .paper import Paper

MODEL = CONFIG["model"]
PRICES = CONFIG["prices"]
PROMPTS = Path(__file__).parent / "prompts"
# Declining before writing anything is free, except for these reasons:
# https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/pricing
BILLED = ("bio", "frontier_llm", "reasoning_extraction")
BETAS = ["server-side-fallback-2026-07-01"]


class NotSuitable(Exception):
    """The PDF is not a paper with a proof to explain."""


class WriteFailed(Exception):
    """The model did not return a usable explainer."""


@dataclass
class Cost:
    usd: float = 0.0
    models: set = field(default_factory=set)

    def add(self, message):
        """Price each attempt, since a refused request can be rerun on another model."""
        dearest = max(PRICES.values(), key=lambda p: p[3])
        # There is one fallback block for each attempt that was declined, in order.
        why = [b.trigger.category or "no category" for b in message.content if b.type == "fallback"]
        for n, u in enumerate(message.usage.iterations or [message.usage]):
            model = getattr(u, "model", None) or message.model
            fresh, write, read, out = PRICES.get(model, dearest)
            usd = (u.input_tokens * fresh + (u.cache_creation_input_tokens or 0) * write
                   + (u.cache_read_input_tokens or 0) * read + u.output_tokens * out) / 1e6
            declined = f", declined ({why[n]})" if n < len(why) else ""
            if declined and not u.output_tokens and why[n] not in BILLED:
                usd = 0.0
            self.usd += usd
            print(f"{model}: {u.input_tokens} in, {u.cache_creation_input_tokens or 0} cached, "
                  f"{u.cache_read_input_tokens or 0} reread, {u.output_tokens} out, ${usd:.2f}{declined}")
        self.models.add(message.model)


@dataclass
class Explainer:
    title: str
    authors: str
    summary: str
    body: str
    corrections: int = 0


def _request(paper: Paper, task: str) -> dict:
    # The system prompt and the PDF are identical in both calls, so the second reads them
    # from the cache.
    return {
        "model": MODEL["name"],
        "system": (PROMPTS / "system.md").read_text(encoding="utf-8"),
        "output_config": {"effort": MODEL["effort"]},
        "messages": [{"role": "user", "content": [
            {"type": "document",
             "source": {"type": "base64", "media_type": "application/pdf",
                        "data": base64.standard_b64encode(paper.pdf).decode()},
             "cache_control": {"type": "ephemeral", "ttl": "1h"}},
            {"type": "text", "text": task}]}],
    }


def _write_task(level: str, focus: str) -> str:
    return (PROMPTS / "write.md").read_text(encoding="utf-8") \
        .replace("{level}", level).replace("{focus}", focus or "(nothing in particular)")


def worst_case(client, paper: Paper, level: str, focus: str) -> float:
    """The most a paper can cost. Counting tokens is free."""
    tokens = client.messages.count_tokens(**_request(paper, _write_task(level, focus))).input_tokens
    dearest = max(PRICES.values(), key=lambda p: p[3])
    out = MODEL["max_output_tokens"]
    # As if both calls had to write the paper to the cache, with the first call's output
    # sent again as input to the second.
    return (2 * tokens * dearest[1] + out * dearest[0] + 2 * out * dearest[3]) / 1e6


def _ask(client, request: dict, cost: Cost) -> str:
    with client.beta.messages.stream(max_tokens=MODEL["max_output_tokens"], betas=BETAS,
                                     fallbacks="default", **request) as stream:
        message = stream.get_final_message()
    cost.add(message)
    if message.stop_reason == "refusal":
        raise WriteFailed("Claude's safety filter declined this paper. That happens now and "
                          "then with cryptanalysis and is not a judgment of the paper.")
    if message.stop_reason != "end_turn":
        raise WriteFailed("The explainer came out too long and was cut off.")
    return "".join(b.text for b in message.content if b.type == "text")


def _tag(name: str, text: str) -> str:
    m = re.search(rf"<{name}>(.*?)</{name}>", text, re.S)
    return m[1].strip() if m else ""


def parse(text: str) -> Explainer:
    if reason := _tag("not_suitable", text):
        raise NotSuitable(reason)
    e = Explainer(*(_tag(t, text) for t in ("title", "authors", "summary", "explainer")))
    if not (e.title and e.body):
        raise WriteFailed("The explainer came back in a form I could not read.")
    return e


def apply_edits(body: str, review: str) -> tuple[str, int]:
    """Make the checker's replacements, skipping any whose text is not found exactly once."""
    done = 0
    for edit in re.findall(r"<edit>(.*?)</edit>", review, re.S):
        old, new = _tag("find", edit), _tag("replace", edit)
        if old and body.count(old) == 1:
            body, done = body.replace(old, new), done + 1
    return body, done


def explain(client, paper: Paper, level: str, focus: str, cost: Cost) -> Explainer:
    e = parse(_ask(client, _request(paper, _write_task(level, focus)), cost))
    check = (PROMPTS / "check.md").read_text(encoding="utf-8").replace("{explainer}", e.body)
    review = _ask(client, _request(paper, check), cost)
    if "<reviewed/>" not in review:
        raise WriteFailed("The check of the explainer against the paper did not finish.")
    e.body, e.corrections = apply_edits(e.body, review)
    return e


def client() -> anthropic.Anthropic:
    return anthropic.Anthropic(timeout=1800.0)
