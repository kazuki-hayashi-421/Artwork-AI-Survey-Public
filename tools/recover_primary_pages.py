"""Inspect the public landing pages of unresolved candidate records.

Only bibliographic fields and access outcomes are written to the repository.
Abstract text is cached in the operating system's temporary directory for review.
"""
import csv
import html
import re
import tempfile
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import json
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from difflib import SequenceMatcher
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "data/evidence_atlas.csv").open(encoding="utf-8", newline="") as f:
    records = [r for r in csv.DictReader(f) if r["abstract_available"] != "True"]
locks = defaultdict(threading.Lock)
last = defaultdict(float)
guard = threading.Lock()


def normalize(s):
    s = unicodedata.normalize("NFKD", s or "").casefold()
    return " ".join(re.findall(r"\w+", "".join(c for c in s if not unicodedata.combining(c))))


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = defaultdict(list)
        self.stack = []
        self.capture = None
        self.fragments = []
        self.abstract = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k.startswith("citation_") and a.get("content"):
                self.meta[k].append(a["content"])
        if tag in ("meta", "link", "br", "hr", "img", "input", "source", "wbr", "area", "base", "embed"):
            return
        self.stack.append(tag)
        tokens = ((a.get("class") or "") + " " + (a.get("id") or "")).lower().split()
        if self.capture is None and not self.abstract and tag in ("div", "section", "blockquote") and any(
            t in ("abstract", "acl-abstract", "abstractsection") for t in tokens
        ):
            self.capture = len(self.stack)

    def handle_endtag(self, tag):
        if tag not in self.stack:
            return
        idx = len(self.stack) - 1 - self.stack[::-1].index(tag)
        if self.capture is not None and idx < self.capture:
            self.abstract = " ".join(self.fragments).strip()
            self.capture = None
        self.stack = self.stack[:idx]

    def handle_data(self, data):
        if self.capture is not None:
            self.fragments.append(data.strip())


def inspect(r):
    url = r["inherited_url"] or r["publisher_landing"]
    stamp = datetime.now().astimezone().isoformat()
    row = {"candidate_group": r["candidate_group"], "candidate_title": r["inherited_title"],
           "requested_url": url, "resolved_url": "", "checked_at": stamp, "request_status": "",
           "source_title": "", "source_authors": "", "source_year": "", "source_venue": "",
           "source_doi": "", "title_similarity": "", "identity_status": "", "abstract_access": ""}
    try:
        u = urllib.parse.urlparse(url)
        if u.scheme not in ("https", "http") or not u.hostname:
            raise ValueError("no public HTTP link")
        host = u.hostname.lower()
        with guard:
            lock = locks[host]
        with lock:
            delay = 0.8 - (time.monotonic() - last[host])
            if delay > 0:
                time.sleep(delay)
            last[host] = time.monotonic()
        req = urllib.request.Request(url, headers={"User-Agent": "ArtworkSurveyResearch/1.0 (public scholarly metadata review)"})
        with urllib.request.urlopen(req, timeout=10) as f:
            row["resolved_url"] = f.geturl()
            if "html" not in (f.headers.get("Content-Type") or "").lower():
                raise ValueError("non-HTML source")
            raw = f.read(1500000)
        page = Page()
        page.feed(raw.decode("utf-8", "replace"))
        m = page.meta
        title = (m.get("citation_title") or [""])[0]
        authors = m.get("citation_author") or []
        year = (m.get("citation_publication_date") or m.get("citation_date") or [""])[0]
        year = (re.search(r"\d{4}", year) or [""])[0]
        venue = (m.get("citation_journal_title") or m.get("citation_conference_title") or [""])[0]
        doi = (m.get("citation_doi") or [""])[0]
        abstract = (m.get("citation_abstract") or [page.abstract])[0] or ""
        abstract = re.sub(r"^\s*Abstract\s*:?\s*", "", html.unescape(abstract), flags=re.I)
        abstract = " ".join(abstract.split())
        similarity = SequenceMatcher(None, normalize(r["inherited_title"]), normalize(title)).ratio() if title else 0
        family = normalize(authors[0].split(",")[0] if authors and "," in authors[0] else
                           authors[0].split()[-1] if authors else "").split()
        author_match = bool(family and family[-1] in normalize(r["inherited_authors"]).split())
        row.update(request_status="ok", source_title=title, source_authors="; ".join(authors),
                   source_year=year, source_venue=venue, source_doi=doi,
                   title_similarity=round(similarity, 3),
                   identity_status=("title and first author match; version review" if similarity >= .95 and author_match
                                    else "identity review required"),
                   abstract_access=("publisher or author page abstract" if abstract and similarity >= .95 and author_match
                                    else "not verified"))
        return row, abstract if abstract and similarity >= .95 and author_match else ""
    except (OSError, ValueError, urllib.error.URLError) as e:
        row.update(request_status=type(e).__name__ + ": " + str(e)[:100],
                   identity_status="unresolved", abstract_access="not verified")
        return row, ""


rows, abstracts = [], {}
with ThreadPoolExecutor(max_workers=3) as pool:
    jobs = [pool.submit(inspect, r) for r in records]
    for job in as_completed(jobs):
        row, abstract = job.result()
        rows.append(row)
        if abstract:
            abstracts[row["candidate_group"]] = abstract
rows.sort(key=lambda r: r["candidate_group"])
with (ROOT / "data/primary_page_recovery.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
cache = Path(tempfile.gettempdir()) / "artwork_primary_page_abstracts.json"
cache.write_text(json.dumps(abstracts, ensure_ascii=False), encoding="utf-8")
print("Records", len(rows), "provisional primary-page abstracts", len(abstracts))
