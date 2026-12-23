"""python -m explainer work | build | notify | try PAPER

"try" explains one paper on your own machine. PAPER is a PDF file or a link. It is paid for
with your own API credentials and is not recorded in the ledger.
"""
import sys
from datetime import date
from pathlib import Path


def try_one(what: str):
    from . import paper as papers
    from . import render, write
    from .worker import DEFAULT_LEVEL, LEVELS

    path = Path(what)
    paper = (papers.from_bytes(papers.Source("", "", ""), path.read_bytes())
             if path.is_file() else papers.fetch(papers.find(what)))
    claude, cost, level = write.client(), write.Cost(), LEVELS[DEFAULT_LEVEL]
    print(f"{paper.pages} pages, at most ${write.worst_case(claude, paper, level, ''):.2f}")
    e = write.explain(claude, paper, level, "", cost)
    key = paper.source.key
    name = render.save(key, {"title": e.title, "authors": e.authors, "summary": e.summary,
                      "paper_url": paper.source.page_url, "date": date.today().isoformat(),
                      "model": ", ".join(sorted(cost.models))}, e.body)
    render.build()
    print(f"Cost ${cost.usd:.2f}, {e.corrections} corrections by the checker.")
    print(f"Open {render.SITE / 'papers' / (name + '.html')}")


def main():
    match sys.argv[1:]:
        case ["work"]:
            from .worker import work
            work()
        case ["notify"]:
            from .worker import notify
            notify()
        case ["build"]:
            from .render import build
            build()
        case ["try", what]:
            try_one(what)
        case _:
            sys.exit(__doc__)


main()
