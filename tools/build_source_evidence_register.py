"""Consolidate bibliographic and content-access records without inferring full-text review."""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


metadata = read(ROOT / "data/source_metadata_checks.csv")
selected = {r["paper_id"]: r for r in read(ROOT / "data/selected_evidence.csv")}
manual = {r["key"]: r for r in read(ROOT / "data/manual_content_access.csv")}
checks = defaultdict(list)
for path in sorted((ROOT / "review/claim_checks").glob("*.csv")):
    for row in read(path):
        if row.get("citation_key"):
            checks[row["citation_key"]].append((path.relative_to(ROOT).as_posix(), row))
notes = defaultdict(list)
for path in sorted((ROOT / "docs/evidence").glob("*.md")):
    text = path.read_text(encoding="utf-8")
    for m in metadata:
        if re.search(r"(?<![\w-])" + re.escape(m["key"]) + r"(?![\w-])", text):
            notes[m["key"]].append(path.relative_to(ROOT).as_posix())

rows = []
for m in metadata:
    k = m["key"]
    access, locators, paths = [], [], []
    if k in manual:
        access.append(manual[k]["content_access"])
        locators.append(manual[k]["locator"])
        paths.append(manual[k]["basis"])
    if k in selected:
        access.append(selected[k]["access"])
        locators.append(selected[k]["locator"])
        paths.append("data/selected_evidence.csv")
    for path, row in checks[k]:
        level = row.get("access_level") or row.get("access", "")
        locator = row.get("evidence_locator") or row.get("source_locator") or row.get("locator", "")
        if level:
            access.append(level)
        if locator:
            locators.append(locator)
        paths.append(path)
    paths.extend(notes[k])
    rows.append({
        "key": k, "title": m["bib_title"], "doi": m["doi"], "source_url": m["source_url"],
        "metadata_route": m["metadata_route"], "metadata_url": m["metadata_url"],
        "recorded_content_access": " | ".join(dict.fromkeys(x for x in access if x)) or
                                   "not normalized; consult linked notes",
        "recorded_locators": " | ".join(dict.fromkeys(x for x in locators if x)),
        "claim_check_rows": len(checks[k]),
        "evidence_records": " | ".join(dict.fromkeys(paths)),
        "scope": "access recorded for selected passages; not a certificate of full-text review",
    })
with (ROOT / "data/source_evidence_register.csv").open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
print("Source evidence register", len(rows), "records with normalized access",
      sum(r["recorded_content_access"] != "not normalized; consult linked notes" for r in rows))
