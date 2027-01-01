"""Import reviewed primary-page records into the manuscript's working bibliography.

The mapping was checked against the saved primary-page metadata and abstract
coding. This does not establish full-text support or version equivalence.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEYS = {
    "C158dd42f9490d0": "fanelli2026tokens",
    "C173f67a77e8363": "wei2026cartbench",
    "C36db16555891a5": "gonthier2018weak",
    "C419b33eb2966cc": "rodriguezboerwinkle2022ogar",
    "Caf9d9bac15c025": "schneider2026explain",
    "Cc2e36255cdab54": "fanelli2025artseek",
    "Ce60c84cda7a2a0": "yu2026vulca",
    "Ceb5cd11d3b0861": "avelar2026curation",
}
PREPRINTS = {"fanelli2026tokens", "wei2026cartbench", "gonthier2018weak",
             "fanelli2025artseek", "yu2026vulca"}


def read(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(path, rows):
    with (ROOT / path).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    source = {r["candidate_group"]: r for r in read("data/primary_page_recovery.csv")}
    manual = [r for r in read("data/manual_source_metadata.csv") if r["key"] not in KEYS.values()]
    access = [r for r in read("data/manual_content_access.csv") if r["key"] not in KEYS.values()]
    bib = []
    for group, key in KEYS.items():
        row = source[group]
        assert row["identity_status"] == "title and first author match; version review"
        assert row["abstract_access"] == "publisher or author page abstract"
        title, authors, year = (row[k] for k in ("source_title", "source_authors", "source_year"))
        url = row["resolved_url"]
        venue = "arXiv preprint" if key in PREPRINTS else row["source_venue"]
        doi = "" if key in PREPRINTS else row["source_doi"]
        assert title and authors and year and url and venue
        entry_type = "misc" if key in PREPRINTS else "article"
        fields = [("title", "{" + title + "}"), ("author", " and ".join(authors.split("; "))),
                  ("year", year)]
        fields.append(("howpublished" if key in PREPRINTS else "journal", venue))
        if doi:
            fields.append(("doi", doi))
        fields.append(("url", url))
        bib.append("@" + entry_type + "{" + key + ",\n" +
                   "".join("  " + field + " = {" + value + "},\n" for field, value in fields) + "}\n")
        manual.append(dict(key=key, title=title, authors=authors, year=year, venue=venue,
                           doi=doi, url=url, check_basis="Primary landing-page citation metadata; preprint version if marked arXiv"))
        access.append(dict(key=key, content_access="primary landing-page abstract only",
                           locator=url + " (abstract)",
                           basis="review/coded/primary_a.csv or review/coded/primary_b.csv"))
    (ROOT / "manuscript/supplements/primary_recovery.bib").write_text("\n".join(bib), encoding="utf-8")
    save("data/manual_source_metadata.csv", manual)
    save("data/manual_content_access.csv", access)


if __name__ == "__main__":
    main()
