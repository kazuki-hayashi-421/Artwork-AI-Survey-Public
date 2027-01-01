# Section 6 evidence log

Checked 2027-01-01 JST. This is a targeted verification of the studies and claims used in `06.tex`. It is not an exhaustive search or independent replication. The section uses keys from `Overleaf_ARR_Full/references.bib`, `additions/knowledge.bib`, and `additions/section06.bib`. The last file supplies `ref09`, which is absent from the Full bibliography and the other additions. Include each key only once when assembling the manuscript.

## Verification method and scope

The existing Longform chapter, the Full chapter and the project’s `08_Quality_Control/master_knowledge_audit.csv` guided source selection. The claims below were checked against the linked primary sources, with access limits recorded individually. The links identify the versions consulted. Numbers describe the reported experiments, not a reproduction of them.

Searches included `Context or Retrieval Evaluating RAG Methods Art and Museum QA`, `An LLM-based QA system for Chinese Painting and Calligraphy graph external documents table 5`, `s40494-025-02219-3 52.31 51.22`, `ARTKGC leakage controlled multimodal knowledge graph completion`, `10.15499/kds-005-008 Sammlungsforschung Rother Mariani Koss`, and `Retrieval-augmented generation for natural language art provenance searches Henrickson evaluation 100 queries`. Direct URLs from the project audit were also checked for the other papers. Access to a full paper does not imply independent verification of its underlying data or code.

## Sources and claims

### lewis2020rag — RAG formulation

[Author text](https://arxiv.org/html/2005.11401), §2 and Fig. 1, and [NeurIPS proceedings record](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html). The paper describes a dense Wikipedia index, a sequence-to-sequence generator, and sequence- and token-level formulations. The section uses this for the general architecture. Its experiments concern general knowledge-intensive NLP, so no artwork-specific performance is attributed to it. The entry is in `additions/knowledge.bib`.

### henrickson2026 — provenance retrieval

[Institutional author copy](https://eprints.whiterose.ac.uk/id/eprint/238115/1/Retrieval_augmented_generation_for_natur.pdf), §§3.1.1–3.1.4, Table 2, Table 3 and the discussion of specific and vague searches. The initial sample contains 10,000 records. The subsequent retrieval comparison uses 100,000 records and 100 queries. Table 2 specifies different cutoffs for configurations with and without reranking. Table 3 reports mean manual output relevance of 3.00 for seven specific queries and 2.43 for seven vague queries on a 1–3 scale, within a 20-query assessment. The paper discusses a medium-constraint failure and the difficulty of establishing complete relevance sets for vague queries. These observations do not establish object identity, a universal query-type effect, or time savings.

### ramos2025 — context and retrieval

[ACL proceedings PDF](https://aclanthology.org/2025.iwsds-1.10.pdf), §§3–6, especially Table 3. The dataset contains 1,020 paintings and 12,240 generated QA pairs. The authors combine original text with generated visual captions and generate questions at two intended expertise levels. The full-context condition generates LLaMA 3.1-8B answers with the work’s context. The authors evaluate raw retrieval output for the retrieval configurations. Table 3 reports overall cosine similarity of 0.879 for context-based answers and 0.698 for sentence-based ModernBERT retrieval. Different processing and synthetic references limit causal interpretation and factual claims. The comparison does not evaluate finding the work in an unknown collection.

### ref02 — provenance extraction and uncertainty

[Publisher chapter](https://www.wallstein-open-library.de/openaccess/9783835356153-008.pdf), pp. 93–99, especially Fig. 1 and Fig. 2 on pp. 95–97, plus [publisher record](https://www.wallstein-verlag.de/9783835356153-008.html) for bibliographic details. Rother, Mariani and Koss explain sentence-boundary detection and span categorization. In the Manet example, display at the gallery does not establish ownership. A person span can carry overlapping roles and contain life dates. The chapter discusses extraction and the need for expert judgment. The suggested event fields and review procedures in Section 6 are proposals. No extraction accuracy is asserted.

### wan2025 — graph and document question answering

[Publisher article](https://www.nature.com/articles/s40494-025-02219-3), dataset construction, comparative experiment and ablation, Tables 5–6. The publisher’s indexed text and tables were accessible during this check. Direct opening of the article and PDF failed, so full-text review was incomplete. The indexed text describes template sampling followed by LLM rewriting and the use of graph and external-document modules. Table 5 reports 52.31% overall accuracy, 53.85% for comparison and 51.22% for counting, against RGCN’s 56.67% for counting. Table 6 reports 44.36% without external documents and 34.20% without the graph. These are benchmark results for constructed questions. Question categories can overlap. The integration prompt requests confidence scores, which were not independently checked for calibration here.

### ref07 — structured description and preference

[Published ACM paper, institutional copy](https://pure.uva.nl/ws/files/266269690/3746027.3755673.pdf), §§4.1–4.3 and 5.5, Table 4. ArtRAG extracts and refines an art-context graph, retrieves using visual descriptors and available attributes, and prunes the context before generation. Ten evaluators ranked three descriptions for 60 randomly selected test paintings, with at least three evaluators per painting. Title, artist and year were provided. Table 4 gives first-rank percentages of 51.9, 28.3 and 19.8 for ArtRAG, GPT-4o and KALE respectively. The table is used because nearby prose gives a slightly different ArtRAG percentage. Rankings concern relevance, context and comprehensiveness. They do not measure claim-level evidence support.

### ref08 — hidden paths and evidence exposure

[ACL proceedings PDF](https://aclanthology.org/2026.aacl-long.182.pdf), §§3–6, Tables 1–2 and §7. The main split has 4,885 image-grounded questions with stored two- or three-hop chains, built using a frozen graph. Table 2 reports Qwen2.5-VL-72B normalized exact match of 36.87% for image plus title, 98.32% for flat graph evidence, 99.24% for candidate paths, and 99.80% for the gold path. The last three conditions expose evidence. They do not measure open-ended retrieval from a collection. The paper discusses shortcuts and path-level diagnostics. Templates and graph coverage constrain transfer to independently posed historical questions.

### amar2026 — planning ablation

[Author preprint v1](https://arxiv.org/html/2604.19689v1), §§3–5, Tables 1 and 4. A-MAR plans evidence requirements and uses them for retrieval. Table 1 lists 227 questions and 227 paintings in ArtCoT-QA. Table 4 reports BLEU-1 of 40.2, 42.3 and 43.2 for static, text-only and full planning on Artpedia, and 31.2, 32.5 and 34.2 on SemArt. The authors say generation and reasoning components are held fixed for the ablation. The study also uses model-based judgments for step and grounding evaluation. BLEU-1 measures overlap with reference wording, and the reported results remain tied to v1. The preprint lists a proceedings DOI, whose final text was not compared.

### ref09 — graph completion and leakage

[ACL Anthology record and abstract](https://aclanthology.org/2026.findings-emnlp.2299/). The PDF could not be opened in this check. The abstract describes links to Wikidata, Wikipedia text and images, controls for ambiguous mappings and answer leakage, and a reranker combining graph, redacted text and visual evidence. It reports weak graph-only results for unseen works, inflation from raw text and relation-dependent visual utility. The section makes no numerical claim about this study. The discussion of inverse edges, duplicate records and the difference between extraction and inference is a proposed evaluation consideration.

### expart2026 — iterative retrieval

[Author preprint v1](https://arxiv.org/html/2609.00629v1), §§2–5, Table 1 and Appendix A.3. The graph uses candidate entities from dataset questions, reference explanations and metadata, with relations from Wikidata. The pipeline retrieves triples, generates an explanation and uses an LLM validator to decide whether to repeat. Table 1 gives QID entity F1 of 42.96 for validation-controlled retrieval, 43.85 for five iterations and 16.93 for the baseline with titles. Without titles, the first two scores are 8.65 and 11.12. The sampled evaluation requires valid image URLs and at least one graph entity in the reference. Entity F1 does not check the truth of relations or establish latency savings. These values refer to the v1 preprint.

## Scope of synthesis

The distinctions between observation, documentary assertion and interpretation, the proposed source fields, and the examples of possible failure are analytical synthesis. The suggested comparisons of context budgets, source support, missing evidence, abstention, collection transfer, reviewer work and visitor outcomes are proposed studies. They have not been run as part of this section. The cited studies share some data sources and do not constitute independent replications. No claim of improved visitor learning or curatorial productivity is inferred from benchmark scores.

## File checks

The section compiled successfully in an isolated ACL-style test using the Full bibliography and the two relevant supplements. A separate key check found all ten cited keys exactly once across the Full bibliography and current additions. The section has one section heading and ten subsections. The complete manuscript was not compiled.
