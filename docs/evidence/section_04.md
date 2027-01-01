# Section 4 evidence log

Checked 2027-01-01 JST. This log records targeted checks of the claims in
04.tex. The existing Longform chapter, MasterSpec plan, Full manuscript and
bibliography, and the Research additions informed the scope. Section 4 focuses
on language processing, knowledge representation and collection access.
Section 6 treats model-based answering and evidence use in greater depth.

The section cites entries in Overleaf_ARR_Full/references.bib and
additions/*.bib. New entries are in additions/04.bib. Include the needed
entries when assembling the manuscript, keeping one entry per key. No shared
bibliography or manuscript master was edited.

## Primary-source checks

### ref02 — provenance text and event boundaries

[Rother, Mariani and Koss, publisher chapter](https://www.wallstein-open-library.de/openaccess/9783835356153-008.pdf),
pp. 93–99, especially the Manet example and figures on pp. 95–97. The
chapter discusses segmentation and span categorisation. In the Manet record,
a semicolon can separate directly connected events and a period can mark a gap.
Abbreviations complicate sentence boundaries. A person span can carry a role
and life dates, while a separate span records the transfer time. The proposed
handling of gaps and footnotes is a synthesis based on the examples. The chapter
does not supply an end-to-end accuracy estimate for historical ownership.

### sierra2021ner — artwork-title recognition

[Sierra-Múnera and Krestel, proceedings PDF](https://aclanthology.org/2021.nlp4dh-1.20.pdf),
§3.2 and Tables 2 and 4. The manually revised target set has 180 training,
70 validation and 294 test sentences, including 74 test artwork mentions.
The target-only baseline reports 0.589 F1, averaged over ten runs. CrossNER
with domain-adaptive pretraining on news reports 0.594 in the unbalanced
comparison. The authors discuss title-boundary errors. The scores concern
recognised spans in this small corpus. They do not measure linking to physical
objects or establish that transfer reliably improves performance.

### santini2022 — challenges in historical prose

[Santini and colleagues, CEUR proceedings PDF](https://ceur-ws.org/Vol-3234/paper7.pdf),
§§2–3. The Vasari examples motivate discussion of entity recognition and
linking, coreference, time, motifs and artwork extraction. The paper proposes
annotation strategies, including for nested motifs and implicit references.
Its contribution is a task and annotation analysis. No general end-to-end
accuracy is attributed to the proposed workflow.

### liagkou2022ukiyo — place-names in print inscriptions

[Liagkou, Pavlopoulos and Machotka, proceedings PDF](https://aclanthology.org/2022.lrec-1.632.pdf),
§§3–5, Table 2 and discussion. The authors annotate inscriptions on 200
prints, split 100/100 for training and testing. An agreement check uses
20 prints and two experts. After merging GPE and LOC into PLACE, the
fine-tuned Japanese BERT reports 0.78 entity F1. The model is applied to
transcribed inscriptions associated with 20,408 retrieved prints. It does not
perform optical character recognition. The authors discuss the relation of
*meisho-e* to poetic and visual conventions. Named places may require further
interpretation before being counted as depictions or geolocated. Several
editions of a design can share inscriptions.

### mariani2025prova — reviewed provenance events

[Mariani, PROV-A article](https://zfdg.de/2025_012), §§2–4, especially the
Art Institute of Chicago case and Table 1. The NLP stage extracted 975 events
from 235 paintings. Manual enrichment increased the total to 1,166, in part
by adding creation events from object metadata. These totals cannot yield
extraction recall. The paper reports 0.99 F1 for sentence-boundary
disambiguation and 0.94 for span categorisation from earlier model work.
The component scores do not evaluate a complete ownership history. The
article describes temporal approximations, uncertainty and contextualisation
in the review workflow. No cross-institution time-saving estimate is claimed.

### sartini2023icon — interpretation ontology

[Sartini and colleagues, published ICON paper](https://iconclass.org/z/read/2023_sartini_jcch_16_3.pdf),
especially §§3–6, DOI 10.1145/3594724. The ontology represents levels of
artistic interpretation and supports attribution and variations. The authors
use competency questions, comparison with other models and manual examples
from Panofsky. These checks concern the ability to represent and query
interpretations. They do not establish automatic interpretation from images
or the unique correctness of an encoded reading.

### dutia2021 — record linkage and mention recognition

[Dutia and Stack, published article](https://digitaltools.labcd.unipi.it/wp-content/uploads/2022/06/LOD_A-machine-learning-framework-for-building-LOD.pdf),
§§4–5, Tables 2–3, DOI 10.1002/ail2.23. In ten-fold cross-validation the
decision tree reports precision/recall of 0.953/0.958 for people and
0.851/0.383 for organisations. The authors omit object cross-validation
because too little linkage data was available. In the recognition comparison,
the CNN-based model rises from 0.5845 to 0.6311 F1 with collection labels and
date annotation when overwriting is permitted. The transformer-based model
rises from 0.6562 to 0.6800 without overwriting. These are different
configurations and tasks within the Science Museum Group context. They do not
measure artwork identity or establish transfer to a fine-art collection.

### faralli2022linked — vocabulary alignment

[Faralli, Lenzi and Velardi, proceedings PDF](https://aclanthology.org/2022.lrec-1.675.pdf),
method and resource descriptions in §§3–5. The authors describe semi-automatic
linking of ArCo cultural heritage entities with Getty vocabulary concepts
and DBpedia, including Italian expressions and date normalisation. The
discussion of sparse Italian labels informs the section's language-access
caveat. The resource covers cultural heritage broadly. The proposed retention
of local terms and mapping relations is a design recommendation.

### ahola2025artsampo — faceted access to Finnish art

[Ahola, Rantala and Hyvönen, accepted author manuscript](https://aaltodoc.aalto.fi/server/api/core/bitstreams/6f0c56c2-e7c1-483d-96a9-a97bf50ac331/content),
§§2–3, DOI 10.1007/978-3-031-78952-6_18. The initial ArtSampo graph uses
metadata on more than 58,000 objects and 6,400 artists from three Finnish
National Gallery museums. The common source allowed the same conversion
script to be used. The portal demonstrates faceted search and analysis.
Independent catalogues would require additional alignment. This is a
description of the initial resource, not a controlled user study.

### castellano2022artgraph — graph features for classification

[Castellano and colleagues, published article](https://ricerca.uniba.it/retrieve/21ef75df-2c9b-4786-9768-97ba307268cf/2022_KBS.pdf),
§§3–5 and Table 2, DOI 10.1016/j.knosys.2022.108859. ArtGraph draws on WikiArt
and DBpedia. The authors learn a projection from visual features into the
graph embedding space for unseen works. For single-task classification,
ViT reports top-one accuracy of 52.37% for style and 65.92% for genre,
compared with 58.31% and 71.23% for ViT plus graph attention. The training
graph is used for learning embeddings. These values measure agreement with
the study's labels and split. They do not establish documented artistic
influence.

### henrickson2026 — provenance search

[Henrickson and colleagues, institutional author copy](https://eprints.whiterose.ac.uk/id/eprint/238115/1/Retrieval_augmented_generation_for_natur.pdf),
§§3.1.1–3.1.2 and Table 2, DOI 10.20935/AcadAI8122. The expanded retrieval
evaluation uses 100,000 records and 100 queries. SQL reference results use
keyword approximations for broad requests. Table 2 specifies precision and
recall at 100 for configurations without reranking and at 10 for configurations
with reranking. The paper discusses the risk of excluding relevant entries
when filtering incomplete metadata. The section distinguishes candidate
retrieval from establishing the identity of a physical work.

### wan2025 — graph and document question answering

[Wan and colleagues, publisher article](https://www.nature.com/articles/s40494-025-02219-3).
The publisher's indexed text was accessible, while direct article and PDF
opening failed. The accessible text describes question decomposition,
structured graph and external-document modules, and CHPCQAD's 4,055 questions
with query programs and answers. Templates are followed by language-model
rewriting. The section describes the construction and query types, without
claiming that these questions independently represent historians' enquiries.
Full-text verification remains limited.

### wan2024wumkg — Chinese painting and calligraphy graph

[Wan and colleagues, publisher article](https://www.nature.com/articles/s40494-024-01268-4).
Indexed publisher text and the article's abstract and selected passages were
available. The article describes a multimodal knowledge graph for Chinese
painting and calligraphy, including seals and subjects, and demonstrations
of cross-modal retrieval and question answering. The section makes no
quantitative performance claim. A graph count applies to its represented
records and relation definitions.

### bai2021 — generated art descriptions

[Bai and colleagues, author preprint](https://arxiv.org/pdf/2109.05743),
method and human evaluation sections, DOI 10.1109/ICCV48922.2021.00537.
The study organises descriptions by content, form and context, with
knowledge retrieval and filling. Section 4.1 and Table 1 describe 100
validation paintings, with images, original comments and metadata available
to annotators. Wikipedia and SAT receive mean relevance ratings of 2.29 and
1.94 and veracity ratings of 1.56 and 1.30 on a four-point scale.
Understandability is 2.71 and 3.62 respectively. The systems differ in more
than their knowledge source. These judgments do not independently audit each
historical claim against documentary sources. The author preprint was checked.

### ref04 — paired image and text retrieval

[Garcia and Vogiatzis, author-hosted paper](https://noagarcia.github.io/docs/VISART2018.pdf),
§§3 and 6, Table 3, DOI 10.1007/978-3-030-11012-3_52. SemArt pairs
paintings with comments and metadata and evaluates retrieval in both
directions. The bag-of-words configuration reports text-to-image R@10 of
0.454. The paired record is a reproducible target. Other works can be relevant to a scholarly
query, which requires separate relevance judgments.

## Interpretation and proposed evaluation

The examples of ambiguous titles, unsupported relation changes and alternative
sources illustrate the section's synthesis. The proposed checks distinguish
recognition, linking, event extraction, graph prediction, retrieval and
claim-level support. They also distinguish an assertion's source and date
from the date of the event. Suggested controls include document or work
splits, unresolved identities, conflicting records, and conditions that supply
the correct identifier or passage. These are proposed evaluations. No new
model experiments, user studies or independent replications were performed.

The cited studies use different collections, tasks and metrics. Their values
are not directly comparable. Access to a paper does not independently verify
its data or implementation. The source checks are targeted and do not
constitute an exhaustive literature review.
