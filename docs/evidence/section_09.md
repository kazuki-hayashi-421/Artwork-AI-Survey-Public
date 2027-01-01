# Section 9 evidence log

This log covers AI for curatorial and professional practices, including collection description, provenance research and exhibition planning. The evidence is a targeted selection from the manuscript bibliography and additions. It is not an exhaustive review or a pooled estimate of effectiveness.

## Verification approach

The Longform curatorial chapter, the situated addition, the project curatorial reports and the existing bibliography informed selection. Primary texts or author versions were checked for the claims below. The linked versions identify the material consulted. The section distinguishes reported observations from proposed workflow and evaluation designs. No underlying datasets were reanalyzed. The evidence search used the following targeted queries and direct links.

- “Zhang Pick the Right Thing GenAI supported design production workflows curators 2025 full paper”
- “Abele ArchiveGPT human-centered evaluation vision language model image cataloguing 2507.07551”
- “Ahola generative AI LLMs enrich art collection metadata searching browsing studying art history 2024”
- “Villaespesa Crider 2021 critical comparison analysis human machine generated tags Metropolitan Museum collection pdf methods”
- “Cao He Wang DreamVR Curating an Interactive Exhibition in Social VR autobiographical design study 2023”
- “Chen VirtuNarrator crafting museum narratives spatial layout customized virtual museums 2025 study”
- “Henrickson Atwell Stell retrieval augmented generation natural language art provenance searches Getty 100 queries”
- “PROV-A web-based tool for structuring provenance linked open data Mariani 2025”

## Claims and sources

### villaespesa2021tags

[Article DOI](https://doi.org/10.1108/JD-04-2020-0060) and [indexed author abstract](https://ouci.dntb.gov.ua/en/works/96r5nGY9/). The abstract describes comparison of museum subject tags with three computer vision systems using the Art and Architecture Thesaurus. It identifies opportunities to expand terms and problems with accuracy and context. Direct DOI access failed. The section uses the abstract-level comparison and makes no claim about numerical performance or the full sample.

### ahola2024artsampo

[Author-hosted manuscript](https://seco.cs.aalto.fi/publications/2024/ahola-et-al-genai-2024.pdf), §§3–5, Table 1 and Fig. 6. The Finnish National Gallery case uses approximately 990 works, LLaVA keyword prompts and a portal view distinguishing keyword sources. Section 4 reports mean error rates of 6%, 5% and 18% across three prompts for a case-by-case sample of 20 works. The second prompt's factually correct but unwanted names or years were not counted as errors. Section 5 illustrates the snow search with 26 human-tagged objects and 60 combined hits, including 34 additions, two judged obviously erroneous and some ambiguous cases. The example does not supply a complete relevance set. The manuscript key refers to this study and is distinct from the ArtSampo platform paper.

### abele2025archive

[Author preprint](https://arxiv.org/pdf/2507.07551), methods on materials and experiment, results on participants and classification, and Supplementary Tables B1.4–B1.5. The material comprises 40 labelled photographic cards, each bearing one or more photographs. InternVL2 descriptions were generated at three temperatures, with human selection, German translation and expert verification. The experiment used 80 pairs and a final sample of 139, including 29 domain experts and 110 nonexperts. The preprint reports mean accuracy ratings of 67.61 and 76.11 and usefulness ratings of 58.01 and 70.01 for AI and expert descriptions, respectively. These are perceived ratings on percentage scales. The source reports above-chance classification and errors involving text recognition and hallucination. The expert category permits practitioners, students and people researching archives as a hobby. The study does not measure staff completion time. The journal version has [DOI 10.1057/s41599-026-08367-6](https://doi.org/10.1057/s41599-026-08367-6). The preprint and journal article represent one study. The numerical values here are from the preprint.

### ref02

[Publisher chapter](https://www.wallstein-open-library.de/openaccess/9783835356153-008.pdf), pp. 95–98, Figs. 1–2 and the discussion of sentence boundaries and span categorization. The Manet example distinguishes documented display from possible ownership. The authors report F1 values of 0.99 for sentence-boundary detection and 0.94 for span categorization on Art Institute of Chicago provenance texts. The scores assess text-processing tasks. The section makes no claim that the models verified historical events.

### mariani2025prova

[Primary article](https://zfdg.de/2025_012), case study of the Modern Art department's paintings and discussion of supervised processing. The case reports 235 artefacts, 975 extracted events and 1,166 after manual enrichment. The author explains the addition of creation events from object metadata and the contextualization of approximate dates. This case uses models from the earlier provenance experiment and is related evidence, not an independent replication. The event counts do not measure extraction accuracy.

### henrickson2026

[Author repository copy](https://eprints.whiterose.ac.uk/id/eprint/238115/1/Retrieval_augmented_generation_for_natur.pdf), §§3.1.1–3.1.4 and Table 2. The initial study used 10,000 records and 20 queries. The expanded retrieval comparison used 100,000 records and 100 queries. The authors used SQL-derived proxy sets and compared metadata filtering and reranking. Table 2 gives different cutoffs for configurations with and without reranking. The authors describe a drawing query that returned a painting and include a catalogue link in the response design. Relevance and object identity remain distinct. The comparison does not measure staff time.

### zhang2025curators

[Publisher version in Aalto repository](https://aaltodoc.aalto.fi/server/api/core/bitstreams/60f683c8-38a4-4fea-8bd4-1f05cb7b4162/content#page=3), §§3–5, Table 1 and Figs. 3–4. The 13 interviewees had prior generative AI experience. The three case participants were selected from them. The approximately three-week cases used VRChat, researcher assistance and openly available art sources. The paper describes different strategies for artwork selection. Eight participants reported using generated spatial references, and one reported generating an introductory video. The study describes workflow stages and reported concerns. It does not establish time savings or physical exhibition quality.

### cao2023dreamvr

[Author-hosted paper](https://users.cs.duke.edu/~jc851/assets/chi23b.pdf), §§3–6. The authors interviewed nine professional curators, developed an autobiographical VRChat exhibition and collected questionnaire feedback from 30 participants at a guided event. The study describes social interaction and technical difficulties. It informs the account of exhibition design and platform constraints. It does not test AI-assisted curation.

### chen2025virtu

[Publisher article](https://www.sciencedirect.com/science/article/pii/S2468502X25000403), §§3–6, Table 1 and the prototype evaluation. The formative study interviewed three curators, three space designers and five guides from one team. The prototype uses weighted and random choices for room generation. The authors recruited 12 visitors and describe a script covering over 600 artworks and twenty themes. The article reports visitor preferences and identifies AI development as future work. The publisher's indexed text was accessible for these passages, while direct opening of the page failed. The prototype is used as a workflow and narrative-design comparison, with no claim of a tested generative AI intervention.

## Interpretation and limits

The proposed interfaces, approval records, maintenance procedures and comparative study designs in the final subsections are recommendations derived from the comparisons. No source is presented as having tested the complete proposed workflow. In particular, perceived quality, retrieval relevance, span F1 and self-reported adoption refer to different outcomes. The case studies have different materials, participants and settings. Counts of suggestions, records or events do not establish a common effect size.

All citation keys in the section are already present in Overleaf_ARR_Full/references.bib or in the Research additions bibliography. The keys villaespesa2021tags and mariani2025prova are supplied by additions/section01.bib and additions/04.bib, respectively. No additional bibliography is required.
