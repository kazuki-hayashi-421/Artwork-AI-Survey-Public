# Section 11 evidence log

Checked 2027-01-01 JST. This log records targeted verification for `11.tex`. The section combines reported studies with explicitly prospective evaluation and deployment proposals. No experiments were rerun, and the selection is not an exhaustive review or a basis for estimating the prevalence of evaluation methods.

## Scope and method

The starting material was `Overleaf_Longform/chapters/partV.tex`, `Overleaf_MasterSpec/chapters/08.tex` and `chapters/10.tex`, `Overleaf_ARR_Research/additions/evaluation.tex` and its `evaluation_sources.md`, and the earlier section evidence logs, especially `05_sources.md` and `06.md`. The Full manuscript's evaluation chapter and tables were also consulted. The section uses the existing bibliography and the supplementary `ref09` entry in `additions/section06.bib`.

Primary papers, author manuscripts, institutional copies and author-maintained dataset material were checked through targeted searches and direct access where available. Searches covered ArtDL iconography, SemArt retrieval, AQUA and ArtQuest input comparisons, ArtHopQA evidence paths, ARTKGC leakage, ArtRAG human ranking, Getty provenance retrieval, art QA context comparisons, museum guide field studies, label viewing, educational transfer, accessible interfaces, robot orientation and curatorial workflows. Where only indexed primary passages or a proceedings abstract were available, the limits are recorded below. Numbers are the authors' reported results for the specified conditions.

## Source checks

### ref03 — iconography and class balance

Milani and Fraternali, [author-maintained ArtDL site](https://artdl.org/) and [indexed paper](https://re.public.polimi.it/retrieve/7cd13dc6-2605-4310-acda-7faff82c062d/arxiv_2010.11697v3.pdf), dataset description and §§3.1.3–3.1.4. The site gives 42,479 images and 19 classes and describes the Christian-art emphasis and semi-automatic annotation. Indexed paper passages also describe a ten-saint classification task, metadata-derived labels, manual revision and class-proportion splits. The section distinguishes the dataset description from the classification task. Direct access to the institutional PDF failed in the browser. The section uses no performance value from that paper. The dataset site also specifies academic research use and separate image rights.

### ref04 — paired image and text retrieval

Garcia and Vogiatzis, [author-hosted paper](https://noagarcia.github.io/docs/VISART2018.pdf), §6.2 and Table 3. The bag-of-words configuration has R@10 of 0.454 for text-to-image and 0.457 for image-to-text. These values describe recovery of the designated paired item under the study's split. The alternative-relevance assessment in the section is proposed.

### henrickson2026 — provenance search

Henrickson and colleagues, [institutional author copy](https://eprints.whiterose.ac.uk/id/eprint/238115/1/Retrieval_augmented_generation_for_natur.pdf), §§3.1.1–3.1.4, Table 2 and the retrieval results figure. The initial study used 10,000 records and 20 queries. The later retrieval evaluation used 100,000 records and 100 queries. For specific queries the figure reports precision 0.11 and recall 0.95 for semantic retrieval, and precision 0.30 and recall 0.73 for semantic retrieval with metadata filtering and reranking. Table 2 specifies P@100 and R@100 for the first configuration and P@10 and R@10 for the latter. The section therefore avoids attributing the difference solely to reranking or filtering. The authors discuss incomplete relevance sets for vague queries and a smaller manual assessment of generated outputs.

### garcia2020aqua — visual and knowledge branches

Garcia and colleagues, [author preprint](https://arxiv.org/pdf/2008.12520), §§3–5 and Table 3. AQUA derives questions from SemArt paintings and comments and uses crowdworker checks. Table 3 gives exact match of 0.555 for full VIKING, 0.204 without the knowledge branch and 0.352 without the painting branch. The knowledge branch uses the comment collection. The [proceedings DOI](https://doi.org/10.1007/978-3-030-66096-3_8) identifies the published version. The preprint was inspected for the values.

### ref06 — ArtQuest and language cues

Bleidt and colleagues, [WACV paper, indexed primary tables](https://openaccess.thecvf.com/content/WACV2024/papers/Bleidt_ArtQuest_Countering_Hidden_Language_Biases_in_ArtVQA_WACV_2024_paper.pdf#page=6) and [proceedings record](https://ieeexplore.ieee.org/document/10484162/). Direct PDF opening failed in the browser. Indexed passages from Table 4 give 23.4 and 50.2 percent exact match for fine-tuned closed-book Flan-T5 without and with CLIP visual encoding. The paper also evaluates open-book inputs and identifies language cues in AQUA. These comparisons depend on the input condition and do not verify the image region used for each answer.

### ref08 — ArtHopQA evidence exposure

Wei and colleagues, [ACL proceedings paper](https://aclanthology.org/2026.aacl-long.182.pdf), §§3–7 and Table 2. The main benchmark has 4,885 image-grounded questions and stored supporting chains. Qwen2.5-VL-72B has normalized exact match of 36.87 percent with image and title and 99.80 percent with the gold path. The latter supplies answer-bearing evidence from the fixed graph. The paper discusses template dependence, image-title conflicts and path diagnostics. The section does not treat the gold-path condition as autonomous retrieval.

### ref09 — ARTKGC leakage controls

Zhou and colleagues, [ACL Anthology record and abstract](https://aclanthology.org/2026.findings-emnlp.2299/). The PDF could not be opened directly. The abstract describes links to graph facts, text and images, controls for ambiguous mappings and answer leakage, and relation-dependent visual utility. The section makes qualitative claims only. The suggested checks for inverse relations and duplicates are proposed safeguards.

### ref07 — ArtRAG automatic and human evaluation

Wang and colleagues, [final published paper in UvA-DARE](https://pure.uva.nl/ws/files/266269690/3746027.3755673.pdf), §§4–5, Tables 3–4. The SemArt GPT-4o-mini ablation gives BLEU-1 of 22.7 without extra knowledge and 29.27 for the full configuration. Table 4 reports first-rank percentages of 51.9 for ArtRAG, 28.3 for GPT-4o and 19.8 for KALE. Ten evaluators ranked descriptions for 60 paintings, with at least three evaluators per painting. They received title, artist and year. The text near the table gives a slightly different ArtRAG percentage, so the section uses the table. Ranking criteria included relevance, contextual content and comprehensiveness. The study provides no claim-by-claim source audit.

### ramos2025 — full context and retrieval

Ramos-Varela and colleagues, [ACL proceedings paper](https://aclanthology.org/2025.iwsds-1.10.pdf), §§3–6 and Table 3. The authors construct synthetic QA pairs and compare context-based answers with retrieval configurations. Table 3 gives overall embedding similarity of 0.879 for context-based answers and 0.698 for sentence-based ModernBERT retrieval. The retrieval outputs were evaluated raw. The difference includes answer-production and context-selection differences. It does not isolate a general advantage of one retrieval strategy.

### ref02 — provenance extraction

Rother, Mariani and Koss, [publisher chapter](https://www.wallstein-open-library.de/openaccess/9783835356153-008.pdf), pp. 93–102, especially the provenance examples and discussion of role spans and gaps. The Galerie Charpentier example distinguishes an exhibition in 1951 from the editor's hypothesis about ownership. The chapter illustrates why a relation needs source context. The proposed review record and workflow measures are the section's suggestions.

### barth2020 — public guide logs

Barth and colleagues, [author-hosted paper](https://fbarth.net.br/docs/bar2020.pdf), §§3–5 and Figure 5. The authors analyze 142,463 utterances from 5,242 sessions over nine months for seven artworks. The guide mapped speech to intents and prepared answers. Meaning was the largest category, followed by artwork facts and artist biography. About 10 percent were unrecognized or out of scope. Utterances and sessions have different denominators and cannot be equated with all museum visitors.

### schaffer2024 — field study of modality and experience

Schaffer and colleagues, [conference paper](https://www.essv.de/pdf/2024_13_21.pdf), §§4–5 and Table 1. The valid sample includes 108 participants and 2,406 questions about thirteen exhibits. The authors report 61.6 percent correct answers. One annotator scored the preliminary answer-quality data. Participants chose input modality. Perceived speech quality correlated with experience ratings, while answer correctness showed no significant correlation with the four experience scales. Some participants and interactions were excluded. These observations cannot identify the causal effect of choosing speech.

### castellotti2023 — descriptive labels

Castellotti and colleagues, [PLOS ONE article](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0284149), Methods, Results and Figures 2–3. Thirty non-art university students participated. All saw essential labels first, and twenty received descriptive labels on the second visit while ten saw essential labels again. Viewing time increased in the descriptive condition and decreased in the repeated essential-label condition. Reported comprehensibility increased, while aesthetic appreciation did not differ significantly by label type. Repeated exposure and the fixed first session limit interpretation. No AI labels were tested.

### kisida2016 — transfer to an unfamiliar work

Kisida, Bowen and Greene, [author-hosted published paper](https://briankisida.github.io/website/measuring_critical_thinking__journal_of_research_on_educational_effectiveness_2016.pdf), Methods and Table 3. Matched applicant groups were assigned to immediate or deferred museum visits. Coders assessed responses to an unfamiliar work without knowing treatment status. The basic model for the spring representational-art sample reports 0.10 standard deviations. The estimate applies to the visit program and its associated educational activities.

### cavazos2021 — accessible interaction

Cavazos Quero and colleagues, [Electronics article](https://www.mdpi.com/2079-9292/10/3/297), §3.3 and results. Eighteen blind or visually impaired participants with tactile-graphics experience compared the multimodal guide and tactile graphics in a counterbalanced design. Participants described localized audio on the relief as helpful for confirming spatial features. Multiple interface features varied together. The study did not evaluate generated descriptions.

### pitsch2014 — orientation in a gallery

Pitsch and Wrede, [institutional author copy](https://duepublico2.uni-due.de/servlets/MCRFileNodeServlet/duepublico_derivate_00073434/Pitsch_et_al_Referential_Practices_ROMAN_2014_AP.pdf), §§III–V. Video analysis of selected museum robot interactions describes failures to follow gestures when visitors were oriented elsewhere and cases where verbal cues supported orientation. The cases concern reference and bodily orientation. The proposed screen-based test would require separate evidence.

### abele2025archive — catalogue description ratings

Abele and colleagues, [author preprint](https://arxiv.org/pdf/2507.07551), Materials, Results and supplementary Table B1.4. The experiment used 40 labelled photo cards and 139 participants, including 29 archive or archaeology experts. Mean perceived accuracy was 67.61 percent for AI-generated and 76.11 percent for expert-written descriptions. Mean perceived usefulness was 58.01 and 70.01 percent respectively. These are participant ratings on percentage scales. The authors discuss OCR errors and hallucinations. The source material includes labels on photographic mounts, and the study does not time production of an approved record. The section reports the preprint version.

### zhang2025curators — curatorial workflows

Zhang and colleagues, [publisher reprint in Aalto's repository, indexed primary passages](https://aaltodoc.aalto.fi/server/api/core/bitstreams/60f683c8-38a4-4fea-8bd4-1f05cb7b4162/content#page=5) and [publication DOI](https://doi.org/10.1145/3769534.3769605). Direct PDF opening failed in the browser. Indexed reprint passages describe interviews and follow-up virtual exhibition cases, including theme selection, research and production. The section uses the qualitative description and makes no time-saving estimate.

## Interpretation and proposed tests

The suggestions on object-level splitting, unfamiliar works, common retrieval cutoffs, claim-level review, counterfactual inputs, access options, correction time, operational monitoring and cross-collection assessment are prospective. They are not outcomes of new experiments. The reviewed datasets overlap in source material, especially SemArt and its derivatives. Field logs, comparative preference judgments, assigned educational interventions and professional case studies have different units and support different conclusions. The selected evidence gives limited direct information about long-term AI use, general learning gains and institution-wide productivity.

## Integration checks

`11.tex` has one section heading and ten subsections. All 18 distinct natbib keys resolve in `Overleaf_ARR_Full/references.bib` together with `additions/section06.bib` for `ref09`. The Full bibliography already contains the keys also present in `additions/evaluation.bib`, so do not load that supplement alongside the Full bibliography. Structural checks covered citation keys, balanced braces and unescaped percent signs. A local TeX compiler was unavailable, so the complete manuscript and rendered layout were not compiled.
