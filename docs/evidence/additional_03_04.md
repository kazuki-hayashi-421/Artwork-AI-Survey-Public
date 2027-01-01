# Sections 03–04 supplement — evidence checks

Checked 2027-01-01 JST. The seven works below were selected from
data/evidence_atlas.csv and checked against data/coded_abstract_evidence.csv,
the citation map and the manuscript's existing sources. The group identifiers
refer to the atlas. The linked primary sources support the claims in the supplement. The checks concern the versions linked below.

## Milani, Pinciroli Vago and Fraternali, 2022

- Atlas C2638bd763f966b. [Publisher full text](https://www.mdpi.com/2313-433X/8/8/215), [DOI](https://doi.org/10.3390/jimaging8080215).
- Journal of Imaging 8(8), article 215. The publisher lists the authors and
  identifiers. Section 3 and Figure 1 describe the classifier, activation maps,
  generated boxes and detector. Section 4, Table 7 reports 0.415 and 0.166
  Pascal VOC mAP for ArtDL 2.0 and IconArt. Figures 3–5 and the discussion
  show differences in box definitions and failures.
- The datasets differ in annotation and scene characteristics. Their score
  difference does not isolate the effect of crowding. Generated training boxes
  can carry classifier errors into the detector.

## Cohen, Newman and Shamir, 2022

- Atlas C72f572fd855ad3. [Publisher record and abstract](https://onlinelibrary.wiley.com/doi/10.1111/cgf.14473), [author preprint, full text](https://arxiv.org/html/2203.03238).
- Computer Graphics Forum 41(2), 261–275, DOI 10.1111/cgf.14473. The publisher
  record verifies the journal, year and pages, and the author text spells out
  the given names. Sections 3–5 describe DRAM, style transfer from PASCAL VOC,
  domain confusion, and combining movement-specific solutions at inference.
  Section 7.1 discusses edge artifacts and weaker results for abstract styles.
- Training does not require target-painting pixel labels, but the DRAM test set
  is segmented. The approach uses movement information to form training
  subdomains. The benchmark and unseen-style tests do not cover all painting.

## Li, Yao, Hendriks and Wang, 2012

- Atlas C055632fd91b578. [Author-hosted paper and citation](https://wang.ist.psu.edu/project/imsearch/ART/PAMI11/), [full paper](https://wang.ist.psu.edu/project/imsearch/ART/PAMI11/li.pdf), [DOI](https://doi.org/10.1109/TPAMI.2011.203).
- IEEE Transactions on Pattern Analysis and Machine Intelligence 34(6),
  1159–1176. The author page identifies the 2012 issue, despite the 2011 DOI
  string. Section I.A–B describes 45 digitized oils, the comparison groups,
  and the distinction between testing group differences and classification.
  Sections II–V describe edge/segmentation extraction, features and tests.
- The authors caution that group differences may coexist with overlap. The
  selected high-resolution museum images and contemporary comparison works
  constrain any extension to unfamiliar paintings.

## Banar, Daelemans and Kestemont, 2020

- Atlas C688ef7ffa4a92c. [ACL Anthology record](https://aclanthology.org/2020.latechclfl-1.5/), [conference full text](https://aclanthology.org/2020.latechclfl-1.5.pdf).
- Proceedings of the 4th Joint SIGHUM Workshop on Computational Linguistics
  for Cultural Heritage, Social Sciences, Humanities and Literature, 42–51.
  Sections 3.1–3.2 describe title and Iconclass concatenation and model
  training. Table 6, rows (a) and (d), distinguishes Dutch-to-English baseline
  BLEU 43.25 from the definition-augmented test score 46.02 and the same
  augmented model's unaugmented test score 42.25. Section 4.2 examines examples.
- The experiment assumes a usable Iconclass assignment and available
  definition. BLEU compares generated text with reference translations and
  cannot adjudicate every art-historical choice.

## Schneider, Göldl, Stalter and Vollmer, 2026

- Atlas C3a640d494b67c5. [Author preprint record](https://arxiv.org/abs/2602.19133), [preprint full text](https://arxiv.org/pdf/2602.19133).
- The title page and arXiv record verify the authors and 2026 preprint
  identity. No journal or proceedings venue was verified, so the bibliography
  identifies it as a preprint. Sections 2.1–2.3 describe filtering, the
  three annotation layers, 37 entity types, typed relations, independent
  annotation and curator adjudication.
- The selected descriptions focus on one artwork with explicit statements.
  The paper presents a resource for benchmarking extraction. Its annotations
  do not establish performance on multi-work or implicit historical prose.

## Carboni and de Luca, 2019

- Atlas Ca892dc02987167. [Publisher full text](https://www.mdpi.com/2571-9408/2/2/78), [DOI](https://doi.org/10.3390/heritage2020078).
- Heritage 2(2), 1191–1210. Sections 4.3–4.4 and 5 describe visual recognition,
  the distinction between a selected visual element and its interpretation,
  and examples from Byzantine and Renaissance art. Section 6 discusses limits
  of contextual representation.
- The examples demonstrate the model's expressive use. They do not measure
  automatic recognition accuracy or establish a single interpretation.

## Sartini, 2024

- Atlas C5d85829345cf76. [Springer record](https://doi.org/10.1007/978-3-031-60635-9_4), [author conference paper](https://2024.eswc-conferences.org/wp-content/uploads/2024/04/146640390.pdf).
- The publisher record identifies ESWC 2024, The Semantic Web, LNCS 14665,
  57–74. Sections 3–5 describe reengineering ArCo and Wikidata statements using
  ICON, the evaluation criteria and research questions. Section 4 explicitly
  excludes correcting wrong interpretations from the changes made.
- The reported completeness and structure assessments depend on the selected
  criteria. The graph's ability to answer the formulated questions does not
  independently verify the historical truth of each statement.

The final paragraph's proposed review procedure is a synthesis of the
comparisons. No cross-study ranking is inferred.
