"""Flag possible venue and version differences in the source metadata audit."""
import csv
import re
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def norm(value):
    value = unicodedata.normalize("NFKD", value or "").casefold()
    return " ".join(re.findall(r"\w+", re.sub(r"[{}\\]", "", value)))


with (ROOT / "data/source_metadata_checks.csv").open(encoding="utf-8", newline="") as f:
    source = list(csv.DictReader(f))
out = []
for r in source:
    a, b = norm(r["bib_venue"]), norm(r["source_venue"])
    similarity = SequenceMatcher(None, a, b).ratio() if a and b else None
    d1, d2 = r["doi"].casefold().strip(), r["source_doi"].casefold().strip()
    doi_check = "same" if d1 and d2 and d1 == d2 else "different" if d1 and d2 else "one or both unavailable"
    venue_check = ("close text match" if similarity is not None and similarity >= .78 else
                   "review wording or version" if similarity is not None else "venue unavailable")
    out.append({"key": r["key"], "bib_venue": r["bib_venue"], "source_venue": r["source_venue"],
                "venue_text_similarity": round(similarity, 3) if similarity is not None else "",
                "venue_review": venue_check, "doi_comparison": doi_check,
                "year_comparison": r["year_comparison"], "metadata_url": r["metadata_url"],
                "scope": "textual flag only; inspect publication version and venue manually"})
with (ROOT / "data/venue_version_audit.csv").open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(out[0]))
    writer.writeheader()
    writer.writerows(out)
print("Venue/version flags", len(out), "review wording or version",
      sum(r["venue_review"] == "review wording or version" for r in out))
