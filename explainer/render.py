"""Store explainers as Markdown that GitHub displays, and build the website from them.

The text comes from a model that has read a stranger's PDF, so nothing in it is trusted:
HTML, links and images are all switched off.
"""
import html
import json
import os
import re
import shutil
import tomllib
import unicodedata
from pathlib import Path

from markdown_it import MarkdownIt

from . import CONFIG, ROOT
from .github import issue_title
from .ledger import Ledger, now

STORE = ROOT / "explainers"
SITE = ROOT / "_site"
EXPOSITIONS = ROOT / "expositions"
REPO = os.environ.get("GITHUB_REPOSITORY", "fortnow/proof-explainer")
REPO_URL = f"https://github.com/{REPO}"
SITE_URL = "https://{}.github.io/{}".format(*REPO.lower().split("/"))
SUBMIT_URL = CONFIG["site"]["submit_page"]

INLINE = re.compile(r"\$`(.+?)`\$", re.S)


def to_github(text: str) -> str:
    r"""Turn \( \) and \[ \] into the math syntax that GitHub displays."""
    def block(m):
        prefix = m[1]
        lines = [line[len(prefix):] if line.startswith(prefix) else line.lstrip("> ")
                 for line in m[2].strip().split("\n")]
        return "\n".join(prefix + line for line in ["```math", *filter(str.strip, lines), "```"])

    text = re.sub(r"^([ >]*)\\\[(.*?)\\\][ \t]*$", block, text, flags=re.S | re.M)
    text = re.sub(r"\\\[(.*?)\\\]", lambda m: f"$`\\displaystyle {m[1].strip()}`$", text, flags=re.S)
    return re.sub(r"\\\((.*?)\\\)", lambda m: f"$`{m[1].strip()}`$", text, flags=re.S)


def _fence(self, tokens, i, options, env):
    token = tokens[i]
    if token.info.strip() == "math":
        return f'<div class="display">\\[{html.escape(token.content.strip())}\\]</div>\n'
    return f"<pre><code>{html.escape(token.content)}</code></pre>\n"


MD = MarkdownIt("commonmark", {"html": False}).enable("table")
MD.disable(["link", "image", "autolink", "reference"])
MD.add_render_rule("fence", _fence)


def to_html(text: str, inline=False) -> str:
    """Convert stored Markdown, keeping Markdown's hands off the math."""
    math = []

    def hide(m):
        math.append(m[1])
        return f"\ue000{len(math) - 1}\ue001"

    text = INLINE.sub(hide, text.replace("\ue000", "").replace("\ue001", ""))
    out = MD.renderInline(text) if inline else MD.render(text)
    return re.sub("\ue000(\\d+)\ue001",
                  lambda m: f"\\({html.escape(math[int(m[1])])}\\)", out)


def file_name(title: str) -> str:
    """A readable file name made from the paper's title, not yet used by another paper."""
    words = issue_title(title).replace("#", " sharp ")
    words = unicodedata.normalize("NFKD", words).encode("ascii", "ignore").decode().lower()
    name = ""
    for word in re.findall(r"[a-z0-9]+", words.replace("'", "")):
        if len(name) + len(word) > 70:
            break
        name += "-" * bool(name) + word
    name = name or "paper"
    taken = {p.stem for p in STORE.glob("*.md")}
    choices = [name] + [f"{name}-{i}" for i in range(2, len(taken) + 3)]
    return next(c for c in choices if c not in taken)


def save(key: str, meta: dict, body: str) -> str:
    """Write an explainer and return its file name. The key, which identifies the paper
    when it is submitted again, is kept inside the file."""
    name = file_name(meta["title"])
    note = (f"*An AI-written explainer of [the paper]({meta['paper_url']}). " if meta["paper_url"]
            else "*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. ")
    note += "It has not been checked by a person and may contain mistakes.*"
    head = {"key": key} | {k: to_github(v) if isinstance(v, str) else v for k, v in meta.items()}
    (STORE / f"{name}.md").write_text(
        f"<!-- {json.dumps(head, ensure_ascii=False).replace('--', '-\\u002d')} -->\n"
        f"# {head['title']}\n\n{head['authors']}\n\n{note}\n\n<!-- body -->\n\n"
        f"{to_github(body).strip()}\n", encoding="utf-8")
    return name


def expositions() -> list[dict]:
    text = (EXPOSITIONS / "list.toml").read_text(encoding="utf-8")
    return tomllib.loads(text)["exposition"]


def load(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    first, rest = text.split("\n", 1)
    return json.loads(first[5:-4]), rest.split("<!-- body -->", 1)[1].strip()


def _page(title: str, main: str, depth: str = "") -> str:
    name = html.escape(CONFIG["site"]["title"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{depth}style.css">
<script>MathJax = {{loader: {{load: ["ui/safe"]}}, chtml: {{displayAlign: "center"}}}};</script>
<script async src="{MATHJAX}"></script>
</head>
<body>
<header><a class="name" href="{depth or './'}">{name}</a>
<nav><a href="{SUBMIT_URL}">Submit a paper</a> <a href="{REPO_URL}">GitHub</a></nav></header>
<main>
{main}
</main>
</body>
</html>
"""


MATHJAX = os.environ.get("MATHJAX_URL",
                         "https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js")


def _explainer_page(meta: dict, body: str, key: str) -> str:
    paper = (f'<a href="{html.escape(meta["paper_url"])}">Read the paper</a>'
             if meta["paper_url"] else "This was made from an uploaded PDF, and its authorship has not been checked")
    problem = f"{REPO_URL}/issues/new?template=problem.yml&amp;title={html.escape(key)}"
    return _page(re.sub(r"[$`\\]", "", meta["title"]), f"""<article>
<h1>{to_html(meta["title"], inline=True)}</h1>
<p class="authors">{to_html(meta["authors"], inline=True)}</p>
<p class="links">{paper}. <a href="{REPO_URL}/blob/main/explainers/{key}.md">Source of this page</a>.</p>
<p class="caution"><strong>Written by AI ({html.escape(meta["model"])}, {meta["date"]}).</strong>
The authors did not write or approve this, and no person has checked it.
Trust the paper over this page, and <a href="{problem}">report a mistake</a> if you find one.</p>
{to_html(body)}
</article>""", "../")


NOTES = """<p><strong>Please use this only if you do not have a paid Claude account.</strong> If you
have one, you can give Claude the paper yourself, and leave this credit for people who can't.</p>
<p>Cryptography papers are welcome but might not go through, because Claude's safety filters
sometimes decline them.</p>"""


def _status() -> str:
    ledger, budget = Ledger(), CONFIG["budget"]
    if ledger.halted or now() >= budget["closes"] or ledger.spent >= budget["total_usd"] - 1:
        return "<p>Submissions are closed. The finished explainers stay here.</p>"
    if not CONFIG["open_to_everyone"]:
        return NOTES + "<p>Submissions open soon.</p>"
    left = round(100 * (1 - ledger.spent / budget["total_usd"]))
    return (NOTES + f'<p><a class="button" href="{SUBMIT_URL}">Submit a paper</a></p>'
            f'<p class="fine">This runs on promotional API credit that '
            f'expires on January 6, 2027. {left}% of it is left.</p>')


def _origin(meta: dict) -> str:
    return "" if meta.get("paper_url") else " (from an uploaded PDF)"


def update_readme(items: list[tuple]):
    """Rewrite the list of explainers in the README, between its two marker comments."""
    def plain(text):
        return re.sub(r"([\[\]*_<>|])", r"\\\1", issue_title(text))

    owner, name = REPO.split("/")
    lines = [f"- [{plain(m['title'])}](https://{owner.lower()}.github.io/{name}/papers/{key}.html), "
             f"{plain(m['authors'])}{_origin(m)}" for _, key, m in items]
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    start, end = "<!-- explainers -->", "<!-- end -->"
    before, after = text.split(start)[0], text.split(end)[1]
    path.write_text("\n".join([before + start, *lines, end]) + after, encoding="utf-8")


def build():
    shutil.rmtree(SITE, ignore_errors=True)
    (SITE / "papers").mkdir(parents=True)
    shutil.copy(Path(__file__).parent / "style.css", SITE)
    shutil.copytree(EXPOSITIONS, SITE / "expositions", ignore=shutil.ignore_patterns("*.toml", "*.md"))
    longer = "\n".join(
        f'<li><a href="expositions/{x["file"]}">{html.escape(x["paper"])}</a>'
        f'<span class="authors">{html.escape(x["source"])}. PDF</span></li>'
        for x in expositions())
    items = []
    for path in STORE.glob("*.md"):
        meta, body = load(path)
        (SITE / "papers" / f"{path.stem}.html").write_text(
            _explainer_page(meta, body, path.stem), encoding="utf-8")
        # The paper's number works as an address too, and leads to the page.
        (SITE / "papers" / f"{meta['key']}.html").write_text(
            f'<!DOCTYPE html><meta http-equiv="refresh" content="0; url={path.stem}.html">'
            f'<a href="{path.stem}.html">The explainer has moved.</a>', encoding="utf-8")
        items.append((meta["date"], path.stem, meta))
    items.sort(key=lambda i: i[:2], reverse=True)
    update_readme(items)
    listing = "\n".join(
        f'<li><a href="papers/{key}.html">{to_html(m["title"], inline=True)}</a>'
        f'<span class="authors">{to_html(m["authors"], inline=True)}{_origin(m)}</span>'
        f'<p>{to_html(m["summary"], inline=True)}</p></li>'
        for _, key, m in items)
    main = f"""<h1>{html.escape(CONFIG["site"]["title"])}</h1>
<p class="lead">Give it a new paper in theoretical computer science. Claude writes the main proof
out again so that you can see why it works, with pointers to the paper's own lemmas and a list
of the steps to look at twice.</p>
{_status()}
<h2>Explained so far</h2>
<ul class="papers">
{listing or "<li>Nothing yet.</li>"}
</ul>
<h2>Longer expositions</h2>
<p>These were prepared with Claude for Lance Fortnow before this service began.</p>
<ul class="papers">
{longer}
</ul>"""
    (SITE / "index.html").write_text(_page(CONFIG["site"]["title"], main), encoding="utf-8")
