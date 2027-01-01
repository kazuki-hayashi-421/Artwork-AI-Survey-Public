"""Import selected linked-PDF studies after checking their publication metadata."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(path, rows):
    with (ROOT / path).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    records = read("data/linked_pdf_bibliography_review.csv")
    keys = {r["key"] for r in records}
    manual = [r for r in read("data/manual_source_metadata.csv") if r["key"] not in keys]
    access = [r for r in read("data/manual_content_access.csv") if r["key"] not in keys]
    entries = []
    for r in records:
        fields = [("title", "{" + r["title"] + "}"), ("author", " and ".join(r["authors"].split("; "))),
                  ("year", r["year"]), ("booktitle", r["venue"])]
        if r["doi"]:
            fields.append(("doi", r["doi"]))
        fields.append(("url", r["url"]))
        entries.append("@inproceedings{" + r["key"] + ",\n" +
                       "".join("  " + k + " = {" + v + "},\n" for k, v in fields) + "}\n")
        manual.append(dict(key=r["key"], title=r["title"], authors=r["authors"], year=r["year"],
                           venue=r["venue"], doi=r["doi"], url=r["url"], check_basis=r["check_basis"]))
        access.append(dict(key=r["key"], content_access=r["content_access"], locator=r["locator"],
                           basis="data/linked_pdf_bibliography_review.csv"))
    (ROOT / "manuscript/supplements/linked_pdf_review.bib").write_text("\n".join(entries), encoding="utf-8")
    save("data/manual_source_metadata.csv", manual)
    save("data/manual_content_access.csv", access)


if __name__ == "__main__":
    main()
