"""Map all inherited candidate titles to exploratory, overlapping topic signals.

A title match is a discovery aid. It does not establish identity, eligibility,
a method, an evaluation, or a research finding.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = {
    "Visual recognition and analysis": r"recogniti|classific|detect|segment|attribution|style|authentic",
    "Search and recommendation": r"retriev|search|recommend|similarity",
    "Language and text": r"language|linguistic|caption|translation|text|narrative|question answering|named entity",
    "Knowledge and provenance": r"knowledge|ontolog|linked data|semantic web|provenance|iconograph",
    "Multimodal representations": r"multimodal|multi.modal|vision.language|visual.question|image.text|cross.modal",
    "Conversation": r"dialog|convers|chatbot|chat.gpt|question answering",
    "Visitors and learning": r"visitor|learning|education|engagement|appreciation|experience",
    "Curatorial practice": r"curator|catalogu|catalogiz|catalogis|collection management|exhibition",
    "Embodiment and space": r"robot|virtual reality|augmented reality|embodi|spatial|telepresence",
    "Accessibility": r"accessib|disabil|blind|visually impaired|inclusive|tactile",
}


def read(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with (ROOT / path).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    atlas = read("data/evidence_atlas.csv")
    links = {r["candidate_group"]: r for r in read("data/candidate_source_links.csv")}
    coded = {r["candidate_group"] for r in read("data/coded_abstract_evidence.csv")}
    for name in ("primary_a", "primary_b", "linked_pdf_a", "linked_pdf_b"):
        coded.update(r["candidate_group"] for r in read("review/coded/" + name + ".csv"))
    records, flags = [], {}
    for r in atlas:
        key = r["candidate_group"]
        hits = [label for label, pattern in PATTERNS.items() if re.search(pattern, r["inherited_title"], re.I)]
        flags[key] = hits
        records.append(dict(candidate_group=key, title=r["inherited_title"],
                            source_url=links[key]["url"], link_basis=links[key]["link_basis"],
                            identity_status=r["lookup_status"],
                            title_signals="; ".join(hits) or "No listed title signal",
                            abstract_coded=str(key in coded), scope="title-only exploratory routing"))
    write("data/candidate_title_signals.csv", records)
    summaries = []
    for label in [*PATTERNS, "No listed title signal"]:
        group = [k for k, hits in flags.items() if label in hits or
                 (label == "No listed title signal" and not hits)]
        summaries.append(dict(signal=label, candidate_groups=len(group),
                              abstract_coded_groups=sum(k in coded for k in group),
                              denominator=len(atlas), scope="overlapping title-only signals"))
    write("data/candidate_title_signal_counts.csv", summaries)
    tex = [r"\begin{table*}[t]", r"\centering\small",
           r"\begin{tabular}{P{.49\textwidth}rr}", r"\toprule",
           r"Title signal & Candidate groups & Abstract-coded groups \\",
           r"\midrule"]
    tex.extend(f'{r["signal"]} & {r["candidate_groups"]} & {r["abstract_coded_groups"]} ' + r"\\"
               for r in summaries)
    tex.extend([r"\bottomrule", r"\end{tabular}",
                r"\caption{Exploratory title signals across the 575 inherited candidate groups. Groups may appear in several rows. Abstract coding is provisional and uses several access routes. Neither column measures the prevalence of methods or findings.}",
                r"\label{tab:title-signals}", r"\end{table*}"])
    (ROOT / "manuscript/sections/candidate_title_table.tex").write_text("\n".join(tex) + "\n", encoding="utf-8")
    print("Title-mapped candidate groups", len(records), "abstract-coded groups", len(coded))


if __name__ == "__main__":
    main()
