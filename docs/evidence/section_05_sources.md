# Section 5 evidence log

Checked 2027-01-01 JST. This log records targeted verification for the claims in `05.tex`. The section uses the existing `Overleaf_ARR_Full/references.bib`, `additions/knowledge.bib` for `radford2021clip`, and the new entries in `sections/05.bib`. The latter two files must be included with the full bibliography when compiling this section. No independent experiment or exhaustive literature search was performed.

## Verification by citation key

### ref04 — SemArt and paired retrieval

Garcia and Vogiatzis, [author-hosted paper](https://noagarcia.github.io/docs/VISART2018.pdf), §§3–4 and 6, Tables 3–4. The text describes the Web Gallery of Art source, image/comment/attribute triplets, shared representations and cosine-margin training. Table 3 reports text-to-image R@10 of 0.454 for the bag-of-words configuration and 0.256 for the LSTM configuration. Table 4 gives image-to-text R@10 of 0.457 for bag of words. The values measure recovery of the designated paired record in the authors' split. The manuscript's examples of multiple relevant works and relation-sensitive queries are proposed tests. The paper accessed is an author version of the ECCV workshop work, published in the proceedings in 2019.

### radford2021clip — contrastive image–text pretraining

Radford et al., [ICML proceedings record and paper](https://proceedings.mlr.press/v139/radford21a.html), abstract and method. The proceedings record describes training to match images and text and using text to specify concepts for zero-shot transfer. The paper concerns general visual tasks. It supplies the method background, with artwork-specific evidence drawn from other studies. The existing entry is in `additions/knowledge.bib`.

### khan2025cigar — phrase grounding

Khan and van Noord, [final published version in UvA-DARE](https://pure.uva.nl/ws/files/321047554/Context-Infused_Visual_Grounding_for_Art.pdf), §§3–5, especially Table 4 and its discussion. The paper describes context infusion, the manually annotated Ukiyo-eVG evaluation data and the use of refined pseudo-ground truth for DEArt Captions. Table 4 reports CIGAr and zero-shot GroundingDINO mAP of 25.1 and 19.7 on Ukiyo-eVG, and 29.1 and 19.6 on DEArt Captions. These are the paper's visual-grounding scores. The differing annotation sources constrain comparison across datasets.

### bai2021 — descriptions with external knowledge

Bai et al., [author preprint](https://arxiv.org/pdf/2109.05743), §3 and §4.1, and [CVF proceedings record](https://openaccess.thecvf.com/content/ICCV2021/html/Bai_Explain_Me_the_Painting_Multi-Topic_Knowledgeable_Art_Description_Generation_ICCV_2021_paper.html). The author text describes masked sentence generation, knowledge retrieval and filling, and the content/form/context topic scheme. Section 4.1 lists the image, SemArt comment, title, artist and year shown to evaluators. The CVF PDF could not be opened directly in this session, so the methodological detail is checked against the author preprint. The section makes no claim that the human ratings verify all individual source statements.

### reshetnikov2025captions — scene captions

Reshetnikov and Marinescu, [published paper](https://aclanthology.org/2025.lm4uc-1.6.pdf), abstract and §§3–5. The study reports about 7,500 DEArt images, five independently produced captions per artwork and a focus on visible scenes. It describes fine-tuning and examples of hallucinated details. The corpus supports comparisons among descriptions under the study's instructions. Its captions do not constitute evidence of historical context. Bibliographic metadata is from the [ACL record](https://aclanthology.org/2025.lm4uc-1.6/).

### ref05 — affective annotations

Achlioptas et al., [CVPR paper, indexed primary text](https://openaccess.thecvf.com/content/CVPR2021/papers/Achlioptas_ArtEmis_Affective_Language_for_Visual_Art_CVPR_2021_paper.pdf#page=4), and [author preprint](https://arxiv.org/pdf/2101.07396), §§3–4. The annotation procedure asks for the dominant felt emotion and a free-text explanation. The author preprint discusses different responses to the same image and associations beyond visible content. The CVF PDF direct opening failed, while indexed passages from the published version corroborated the procedure. No dataset count is used in the section because versions differ.

### garcia2020aqua — VIKING and the comment pool

Garcia et al., [author paper](https://arxiv.org/pdf/2008.12520), §§3–5, especially Table 3. AQUA questions are generated from SemArt paintings and comments. VIKING routes between visual and knowledge branches; the latter retrieves from the comment collection. Table 3 gives exact match of 0.555 for the full model, 0.204 without the knowledge branch and 0.352 without the visual branch. The comparison depends on the availability of the comment pool and the generated questions. The [proceedings DOI](https://doi.org/10.1007/978-3-030-66096-3_8) identifies the published workshop version.

### ref06 — ArtQuest and language cues

Bleidt et al., [WACV paper, indexed primary tables](https://openaccess.thecvf.com/content/WACV2024/papers/Bleidt_ArtQuest_Countering_Hidden_Language_Biases_in_ArtVQA_WACV_2024_paper.pdf#page=4) and [proceedings record](https://openaccess.thecvf.com/content/WACV2024/html/Bleidt_ArtQuest_Countering_Hidden_Language_Biases_in_ArtVQA_WACV_2024_paper.html). Direct PDF opening failed. Indexed primary passages from Table 1 and Table 4 report the closed-book fine-tuned Flan-T5 comparisons, respectively 70.9/79.5 percent for AQUA visual questions and 23.4/50.2 percent for ArtQuest without/with CLIP. The paper describes constructing ArtQuest from SemArt attributes. The [authors' repository](https://github.com/bletib/artquest) corroborates the task and publication. The two datasets differ in construction, which limits cross-dataset inference.

### ref08 — hidden supporting chains

Wei et al., [ACL proceedings paper](https://aclanthology.org/2026.aacl-long.182.pdf), §§4–7, especially Table 2 and the path diagnostics. The main visual benchmark has 4,885 examples. Table 2 reports Qwen2.5-VL-72B normalized exact match of 36.87 percent with image and title, and 99.80 percent with the gold path supplied. The gold-path setting exposes evidence that the ordinary input requires the model to recover. It does not evaluate autonomous retrieval of that path. The paper also reports a semantic audit of some exact-match negatives, so the quoted figures should be read as the specified metric.

### ref07 — ArtRAG

Wang et al., [final published paper in UvA-DARE](https://pure.uva.nl/ws/files/266269690/3746027.3755673.pdf), §§4–5 and Table 4. The paper describes an automatically constructed context graph and structured retrieval. Its human ranking study presents 60 paintings and metadata to a pool of ten evaluators, with at least three evaluators per painting. Table 4 gives average ranks of 1.58 for ArtRAG, 2.04 for GPT-4o and 2.38 for KALE. The ranking criteria include relevance, context presence and comprehensiveness. The study does not provide claim-by-claim source verification. The final paper establishes the proceedings DOI already used in the full bibliography.

### amar2026 — planning in retrieval

Wang et al., [A-MAR author preprint v1](https://arxiv.org/html/2604.19689v1), §§3 and 5.4, Table 4. The planner ablation reports BLEU-1 of 40.2/42.3/43.2 for static retrieval, text-only planning and full planning on Artpedia, and 31.2/32.5/34.2 on SemArt. The section uses the values as reference-overlap scores for those configurations. They do not measure factual support. The full bibliography identifies the preprint version; later publication status is not assumed.

### ramos2025 — full context and retrieval

Ramos-Varela et al., [ACL proceedings paper](https://aclanthology.org/2025.iwsds-1.10.pdf), §§4–6. The authors construct synthetic questions using textual information and generated captions, compare chunking and retrieval with a full-context model, and use embedding cosine similarity against reference answers. Section 6 states that raw retrieved answers are evaluated. The comparison therefore varies how the answer is produced as well as how context is selected.

### ozaki2025crosslingual — multilingual explanations

Ozaki et al., [NAACL Findings paper](https://aclanthology.org/2025.findings-naacl.209.pdf), §§3–6 and Table 7. The authors collect Wikipedia artwork articles in ten languages and construct aligned subsets of 28 works across ten languages and 306 across five. The Full setting treats languages independently. Their experiments report difficulties outside English and in transferring English-tuned knowledge. The article content comes from language-specific pages, while prompt templates also involve translation and checking. Results are tied to the selected pages and tested models. The [ACL record](https://aclanthology.org/2025.findings-naacl.209/) supplies the new bibliography entry.

## Search and selection

The longform chapter in `Overleaf_Longform/chapters/partII.tex`, the corresponding discussion in `Overleaf_ARR_Full/chapters/06.tex`, and the Vision & Language and LLM/VLM/RAG agent reports supplied the initial study list. The following targeted web searches and primary-text checks were performed on 2027-01-01 JST.

- `ArtQuest Countering Hidden Language Biases ArtVQA Bleidt arxiv 2024`, `"ArtQuest" "70.9" "79.5" Flan T5`, and `site:openaccess.thecvf.com/content/WACV2024/papers/Bleidt_ArtQuest "23.4%" "50.2%"` located the CVF tables and author repository. Indexed primary text was used where the PDF could not be opened.
- `ArtEmis affective language visual art dataset arxiv Achlioptas`, `A Dataset and Baselines for Visual Question Answering on Art VIKING arxiv`, and `Context Infused Visual Grounding for Art CIGAr arxiv` located author texts. The CIGAr final version was also checked in the institutional repository.
- `"ArtRAG" "Wang" structured context 2505.06020 full paper` led to the final UvA-DARE copy. The ArtHopQA, A-MAR, Ramos-Varela, Ozaki and Reshetnikov papers were opened at the URLs recorded above.
- Claims were selected where the primary text or indexed primary passages identified the input, comparison and evaluation. Studies outside the scope of artwork image–language tasks were left out. No total search-hit count or systematic coverage claim is made.

## Interpretation of proposed tests

The paired relevance examples, region removal and image substitution tests, claim-level review, and cross-collection study are proposals in this section. They have no reported outcome here. The reviewed sources do not establish visitor learning or professional time savings. Source access is uneven as noted above, and the selected evidence primarily concerns digital reproductions of paintings.

## Integration check

Section 5 compiled successfully in a temporary document using the project's ACL style, the full bibliography, `additions/knowledge.bib` and `sections/05.bib`. All 13 citation keys resolve uniquely in those files. This check covers the section and its references. The complete manuscript was not compiled.
