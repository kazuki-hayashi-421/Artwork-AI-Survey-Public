# Artwork × AI Survey

A working cross-disciplinary survey of AI for artwork understanding and human appreciation. The manuscript follows the original five-part, twelve-topic contents. Its companion repository organizes literature by topic and records the limits of each check.

## Research materials

- [Manuscript source](manuscript/main.tex) and [sections](manuscript/sections/) in ACL/ARR review style.
- [Candidate index](data/candidate_index.csv), [inherited records](data/inherited_records.csv) and [section reading lists](docs/reading-lists/).
- [Crossref metadata checks](data/crossref_metadata_checks.csv) and [identifier suggestions](data/identifier_suggestions.csv). These checks concern identity, not the truth of reported findings.
- [Selected evidence](data/selected_evidence.csv), [illustrative coding](data/illustrative_coding.csv), [targeted searches](data/targeted_search_log.csv), and [workstream mapping](docs/workstream_crosswalk.md).

## Coverage and status

The inherited register has 658 rows grouped into 575 provisional candidate groups. Groups may combine versions or contain mistaken matches. The index routes records to multiple topics, so section totals are not unique-study counts. The Crossref check retrieved metadata for 336 groups, of which 285 had an exact normalized title match. There were 37 title conflicts, 14 similar titles, 41 DOI requests without a Crossref result and 198 groups without a usable DOI. The separate identifier search offers suggestions for unresolved records. These figures describe this register and automated checks, not completed full-text reviews.

The manuscript is a working synthesis. Full-text access and source checks vary. The repository does not claim exhaustive screening or independent human review. Candidate notes are inherited and may contain errors. Use the source notes and original publications before relying on a claim.

## Working manuscript status

Sections 1–6 are integrated. Sections 7–12 are being written and checked separately before integration. The source compiles the available sections during this stage. Section evidence notes are in [docs/evidence](docs/evidence/). The index is broader than the cited manuscript and includes unresolved and adjacent material.

The metadata follow-up found 82 title-exact identifier suggestions for unresolved groups, checked against Crossref or DataCite. Identity and content still require review. The [abstract signal index](data/abstract_signal_index.csv) records automated term mentions for 116 available registry abstracts. It does not reproduce abstracts or establish findings. [The citation map](data/candidate_citation_map.csv) distinguishes candidates linked to the manuscript from those awaiting review.

The manuscript uses the ACL review style for the long working version. The [ARR guidance](https://aclrollingreview.org/help) specifies a separate long-paper content limit. A public repository can reveal identity, so a submission package needs its own anonymity and venue checks. The public history remains public.

## Build and reproduce

Upload the contents of `manuscript/` to Overleaf and select pdfLaTeX with `main.tex` as the main document. For a local TeX installation run `latexmk -pdf manuscript/main.tex` from the manuscript directory using `latexmk -pdf main.tex` after changing into that directory.

From the repository root, run `python3 tools/build_candidate_index.py` and `python3 tools/render_reading_lists.py` to regenerate the index and lists. `python3 tools/check_crossref.py` and `python3 tools/resolve_unmatched.py` require network access. Results can change as metadata services update.

## Related organizational examples

- [RALM Survey](https://github.com/2471023025/ralm_survey) for a taxonomy-linked survey index.
- [VLM Survey](https://github.com/jingyi0000/VLM_survey) for task-oriented navigation.
- [Synthetic Images Survey](https://github.com/WiserZhou/A-Survey-of-Synthetic-Images-Methods-with-Diffusion) for a categorized paper list.

These repositories informed navigation only. Their material is not included as our research evidence.

## Contributions

Report an incorrect identity, missing study or source locator in an issue. Include a DOI or publisher link, the relevant section, and the evidence access level. Publication rights for third-party works remain with their holders. No license for the manuscript has been selected. Public repository ownership may reveal the project identity during anonymous review. Prepare a separate submission package and check the applicable venue rules.
