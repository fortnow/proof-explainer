"""Find a paper from what the submitter typed, and download its PDF."""
import hashlib
import io
import re
from dataclasses import dataclass
from urllib.parse import urljoin, urlparse

import requests
from pypdf import PdfReader

from . import CONFIG

LIMITS = CONFIG["limits"]
HEADERS = {"User-Agent": "proof-explainer/1.0"}

ARXIV = re.compile(
    r"(?:arxiv\.org/(?:abs|pdf|html)/|arxiv:\s*|^\s*)"
    r"(\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})(v\d+)?", re.I | re.M)
STAMP = re.compile(r"arXiv:(?:\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})v\d+")
ECCC = re.compile(r"eccc\.weizmann\.ac\.il/+report/(\d{4})/(\d{1,3})", re.I)
IACR = re.compile(r"eprint\.iacr\.org/(\d{4})/(\d{1,5})", re.I)
UPLOAD = re.compile(r"https://github\.com/user-attachments/files/\d+/[^\s)\]>\"']+", re.I)

# Hosts a download may start at or be redirected to.
HOSTS = ("arxiv.org", "eccc.weizmann.ac.il", "eprint.iacr.org", "github.com",
         "githubusercontent.com", "amazonaws.com")


class PaperError(Exception):
    """A problem to report to the submitter, in words they can act on."""


@dataclass
class Source:
    key: str        # the same paper always gets the same key
    pdf_url: str
    page_url: str   # where readers are sent; empty for an upload


@dataclass
class Paper:
    source: Source
    pdf: bytes
    pages: int
    top: list[str]  # the first lines of page one, reduced by letters()


def letters(text: str) -> str:
    """Only the letters and digits, so that spacing, case and math markup do not matter."""
    text = re.sub(r"\\[a-zA-Z]+", "", text)
    return "".join(c for c in text.lower() if c.isalnum())


def has_title(top: list[str], title: str) -> bool:
    """True if some run of whole lines spells the title. Whole lines, so that a paper called
    "A Simpler Proof of X" is not taken for the paper called "X"."""
    title = letters(title)
    return len(title) >= 15 and any(
        "".join(top[i:j]) == title for i in range(len(top)) for j in range(i + 1, i + 6))


def find(text: str) -> Source:
    if m := ARXIV.search(text):
        number, version = m[1], m[2] or ""
        return Source("arxiv-" + number.replace("/", "-").lower(),
                      f"https://arxiv.org/pdf/{number}{version}",
                      f"https://arxiv.org/abs/{number}{version}")
    if m := ECCC.search(text):
        page = f"https://eccc.weizmann.ac.il/report/{m[1]}/{int(m[2]):03d}/"
        return Source(f"eccc-{m[1]}-{int(m[2]):03d}", page + "download/", page)
    if m := IACR.search(text):
        page = f"https://eprint.iacr.org/{m[1]}/{m[2]}"
        return Source(f"iacr-{m[1]}-{m[2]}", page + ".pdf", page)
    if m := UPLOAD.search(text):
        return Source("", m[0], "")   # the key comes from the file's contents
    raise PaperError("I could not find a paper in the request. Give an arXiv, ECCC or IACR "
                     "ePrint link, or drag a PDF into the paper box.")


def _allowed(url: str) -> bool:
    parts = urlparse(url)
    host = (parts.hostname or "").lower()
    return parts.scheme == "https" and any(host == h or host.endswith("." + h) for h in HOSTS)


def _get(url: str) -> bytes:
    limit = LIMITS["max_pdf_mb"] * 1_000_000
    for _ in range(6):
        if not _allowed(url):
            raise PaperError("That link leads somewhere I do not download from.")
        with requests.get(url, headers=HEADERS, stream=True, timeout=60,
                          allow_redirects=False) as r:
            if r.is_redirect:
                url = urljoin(url, r.headers["Location"])
                continue
            if r.status_code != 200:
                raise PaperError(f"The paper could not be downloaded (HTTP {r.status_code}). "
                                 "Try attaching the PDF instead.")
            data = bytearray()
            for chunk in r.iter_content(65536):
                data += chunk
                if len(data) > limit:
                    raise PaperError(f"The PDF is larger than {LIMITS['max_pdf_mb']} MB.")
            return bytes(data)
    raise PaperError("The link redirects too many times.")


def from_bytes(source: Source, pdf: bytes) -> Paper:
    if b"%PDF-" not in pdf[:1024]:
        raise PaperError("That link did not return a PDF. Try attaching the PDF instead.")
    try:
        reader = PdfReader(io.BytesIO(pdf))
        pages, first = len(reader.pages), reader.pages[0].extract_text()
    except Exception as e:  # pypdf raises many types on damaged files
        raise PaperError("The PDF could not be opened. It may be damaged or encrypted.") from e
    if pages > LIMITS["max_pages"]:
        raise PaperError(f"The paper has {pages} pages and the limit is {LIMITS['max_pages']}.")
    # arXiv prints the number and version in the margin of page one, so a link without a
    # version gets one. An uploaded copy claims to be that paper; see upload().
    stamp = STAMP.search(first)
    if stamp and (not source.key or source.key == find(stamp[0]).key):
        source = find(stamp[0])
    if not source.key:
        source.key = "upload-" + hashlib.sha256(pdf).hexdigest()[:12]
    lines = [letters(line) for line in STAMP.sub("", first).splitlines()]
    return Paper(source, pdf, pages, [line for line in lines if line][:25])


def fetch(source: Source) -> Paper:
    try:
        paper = from_bytes(source, _get(source.pdf_url))
        return paper if source.key else upload(paper.pdf)
    except requests.RequestException as e:
        raise PaperError("The paper could not be downloaded. Try attaching the PDF.") from e


def upload(pdf: bytes) -> Paper:
    """Read a PDF that came from the submitter. Anyone can print an arXiv number on a PDF of
    their own, so if there is one, arXiv's copy is the one that gets explained."""
    paper = from_bytes(Source("", "", ""), pdf)
    return fetch(paper.source) if paper.source.page_url else paper
