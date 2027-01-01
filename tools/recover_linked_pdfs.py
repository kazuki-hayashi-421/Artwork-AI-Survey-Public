"""Check linked public PDFs for title-page identity and accessible abstracts.

Only bibliographic and access outcomes are written to the repository. Extracted
abstracts are cached in the OS temporary directory for a separate review.
"""
import csv
import json
import re
import subprocess
import tempfile
import threading
import time
import unicodedata
import urllib.request
import urllib.parse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "data/primary_page_recovery.csv").open(encoding="utf-8", newline="") as f:
    links = [r for r in csv.DictReader(f) if r["request_status"] == "ValueError: non-HTML source"]
with (ROOT / "data/evidence_atlas.csv").open(encoding="utf-8", newline="") as f:
    atlas = {r["candidate_group"]: r for r in csv.DictReader(f)}
locks = defaultdict(threading.Lock)
guard = threading.Lock()


def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFKD", s).casefold() if not unicodedata.combining(c))
    return " ".join(re.findall(r"\w+", s))


def inspect(link):
    key = link["candidate_group"]
    row = dict(candidate_group=key, requested_url=link["requested_url"], resolved_url="",
               checked_at=datetime.now().astimezone().isoformat(), status="", title_in_first_pages="",
               author_in_first_pages="", abstract_extracted="", review_status="")
    abstract = ""
    try:
        host = urllib.parse.urlparse(link["requested_url"]).hostname
        with guard:
            lock = locks[host]
        with lock:
            req = urllib.request.Request(link["requested_url"], headers={"User-Agent": "ArtworkSurveyResearch/1.0"})
            with urllib.request.urlopen(req, timeout=12) as response:
                row["resolved_url"] = response.geturl()
                data = response.read(18000001)
            time.sleep(.6)
        if not data.startswith(b"%PDF") or len(data) > 18000000:
            raise ValueError("not a PDF or exceeds size limit")
        with tempfile.TemporaryDirectory() as directory:
            pdf = Path(directory) / "source.pdf"
            pdf.write_bytes(data)
            result = subprocess.run(["pdftotext", "-f", "1", "-l", "3", "-layout", str(pdf), "-"],
                                    capture_output=True, text=True, timeout=15, check=True)
        text = result.stdout
        normalized = norm(text)
        title = norm(atlas[key]["inherited_title"])
        title_match = title in normalized or SequenceMatcher(None, title, normalized[:max(100, len(title)*3)]).ratio() >= .55
        authors = atlas[key]["inherited_authors"].split(";")
        first = authors[0].strip().split()
        author_match = bool(first and norm(first[-1]) in normalized.split())
        found = re.search(r"(?is)\babstract\b[\s.:—-]*(.{150,2500}?)(?=\n\s*(?:1[.\s]+)?(?:introduction|keywords|index terms|ccs concepts)\b)", text)
        if found and title_match and author_match:
            abstract = " ".join(found[1].split())
        row.update(status="ok", title_in_first_pages=str(title_match), author_in_first_pages=str(author_match),
                   abstract_extracted=str(bool(abstract)), review_status="manual identity and version review required")
    except Exception as e:
        row.update(status=type(e).__name__ + ": " + str(e)[:90], abstract_extracted="False",
                   review_status="unresolved")
    return row, abstract


with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(inspect, links))
rows = [r for r, _ in results]
with (ROOT / "data/linked_pdf_recovery.csv").open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
abstracts = {r["candidate_group"]: a for r, a in results if a}
(Path(tempfile.gettempdir()) / "artwork_linked_pdf_abstracts.json").write_text(
    json.dumps(abstracts, ensure_ascii=False), encoding="utf-8")
print("Linked PDFs", len(rows), "provisional abstracts", len(abstracts))
