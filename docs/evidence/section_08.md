# Section 8 evidence log

Checked 2027-01-01 JST. This is a targeted evidence check for the claims in 08.tex. It does not establish exhaustive coverage, reproduce the studies, or supply an independent risk-of-bias review.

## Scope and source selection

The section-agent material in 02_Agent_Reports/08_Conversational_AI, its subagent_B report, and 02_Agent_Reports/31_conversation_extra informed the selection. The Longform chapter in Overleaf_Longform/chapters/partIII.tex, the corresponding Full and MasterSpec material, and Overleaf_ARR_Research/additions/human.tex informed the boundary with human encounters. The section concentrates on dialogue architecture, the production and attribution of responses, and evaluation across turns. It uses the human-encounter literature chiefly to specify outcomes for proposed tests.

Primary sources were checked for the individual claims below. The selection is purposive. It includes designs, deployments, a generated dataset, and studies of question formulation. These are different evidence types. The workstream reports were used for discovery and were not treated as independent replications.

Searches included the following queries. Search results were used to locate primary papers and publication records. No database hit totals or systematic recall estimates were available.

- Barth Candello Cavalin Pinhanez Intentions Meanings Whys voice art museum guide 5242 142463 pdf
- Schaffer Schwaetzer Russ Gustke Chatbot in the Museum field study 2024 pdf modality 61.6
- "Generating Reflective Questions for Engaging Gallery Visitors in ArtMuse" evaluation participants questions ratings 2023
- Tue Pohl Merritt Chatty art labels Evaluation conversational museum guide 2026 full text
- Exploring Artists’ and Art Viewers’ Perspectives for Art Chatbots 102 DOI
- "ArtiQ: An Artist-in-the-Loop Chatbot" study gallery questions 2026 Liu Law Shum
- "How to Make Museums More Interactive? Case Study of Artistic Chatbot" proceedings CIKM 2025
- "Art_GenEvalGPT" Scientific Data 2024 artwork dialogue dataset 13870
- "Designing Interactive Experiences to Explore Artwork Collections" Origlia 2016 CEUR

## Primary-source checks

### origlia2016 — multimedia dialogue

[Proceedings paper](https://ceur-ws.org/Vol-1772/paper4.pdf), abstract and §§2–5, especially the corpus collection and command recognition. The authors elicited Italian utterances through a mobile application, used linguistic patterns and context to distinguish commands from information requests, and assembled annotated text with associated media. The Capodimonte case illustrates the implementation. The conclusion describes on-site feedback as future work. The section makes no claim of measured visitor learning or a field-test effect. The [volume record](https://ceur-ws.org/Vol-1772/) supplies the proceedings context.

### barth2020 — The Voice of Art

[Author-hosted proceedings paper](https://fbarth.net.br/docs/bar2020.pdf), §§3–5, especially §4.1 and Fig. 5. The guide selected curator-written responses using recognized intents. The nine-month deployment covered seven works. The analysis used 142,463 utterance records from 5,242 sessions. The reported distribution is about 60% meaning, 17% artwork facts, 7% artist biography and 10% outside scope or unrecognized. These are proportions of logged utterances, classified through system intents and the authors’ category mapping. They do not measure proportions of all museum visitors. Speech recognition and the available intent inventory constrain the observed stream.

### schaffer2024 — CHIM field test

[Published proceedings PDF](https://www.essv.de/pdf/2024_13_21.pdf), §§3–5 and Table 1. The field test offered speech and touchscreen entry. It reports 108 valid participants, 2,406 analyzed questions about 13 exhibits, and 33 typing-only, 22 speech-only and 53 mixed-mode participants. Twenty participants were excluded for asking too few questions. The authors also excluded duplicate or erroneous interactions. One annotator judged answer correctness and scored relevance for correct responses. The paper reports 61.6% correct answers and no significant association between correctness and the four AttrakDiff scales. Perceived speech quality correlated with those scales. The modes were self-selected. This is a test of the BERT-based guide, not a controlled test of generative dialogue or learning. The [institutional publication record](https://www.dfki.de/web/forschung/projekte-publikationen/publikation/15010) confirms the publication and authors.

### gollapalli2023 — ArtMuse

[AAAI paper](https://ojs.aaai.org/index.php/AAAI/article/download/27070/26842#page=1), method and User Evaluation Results on pp. 16434–16435. The authors used extractive question answering, rules and a chitchat model to construct synthetic sessions for training a reflective-question generator. Approximately twenty questions per type across five types were rated by five crowdworkers per question for fluency, relevance, engagingness and specificity. The authors describe moderate average ratings and higher engagement ratings for emotion and mood questions than for questions about the artist’s background. The evaluation concerns the questions’ wording. It did not measure changes in gallery visitors’ interpretations or learning. The paper is a short system contribution.

### liu2025artchat — expected respondent

[Author-hosted proceedings paper](https://hubertshum.com/publications/cui2025chatbot/files/cui2025chatbot.pdf), §§3–5, especially §4.1 and Tables 4–6. Five traditional Chinese painting artists were interviewed. In the viewer study, 102 participants viewed tablet images and were assigned to pose questions to an imagined artist or chatbot. They were told that answers would not be provided immediately. Questions differed in type and assessed complexity by expected respondent. The paper reports more factual questions for the chatbot condition and more interpretive questions for the artist condition. The study tests question formulation and expectations, with no live comparison of the quality of artist and chatbot answers.

### kucia2025 — Artistic Chatbot

[Author preprint](https://arxiv.org/html/2509.00572), §§2–4 and Tables 1–2. The Warsaw exhibition prototype used 226 organizer-supplied documents, Polish speech, retrieval and reranking, and the top three passages for generation. The system reset after each question and answer. The authors used an LLM judge to analyze 727 captured questions. Table 1 reports 142 questions relevant to the exhibition domain and 440 responses directly relevant to that domain. The study classified 230 questions as incomplete. Domain relevance is distinct from answering the intended question or verifying each claim. The paper discusses silence-based turn detection and possible translation errors. The cited Full bibliography entry identifies the preprint. The [CIKM publication record](https://doi.org/10.1145/3746252.3761485) has the same title with a different author order and publication DOI. The final proceedings text was not compared with the preprint.

### tue2026 — conversational art labels

[Publisher article](https://www.sciencedirect.com/science/article/pii/S2212054826000925) and [institutional record](https://vbn.aau.dk/en/publications/chatty-art-labels-evaluation-of-a-conversational-museum-guide/). The publisher abstract reports an exploratory field study with 22 visitors, an LLM guide for AR artwork viewed through a head-mounted device, positive guide-scale evaluations and predominantly factual questions. It reports qualitative themes of personalization, information gaps, question formulation and discomfort with public voice interaction. Direct access to the publisher PDF returned a challenge page. Indexed publisher text and the abstract support the claims used here. The section makes no claim of a controlled learning effect or independently verified factual accuracy.

### liu2026artiq — artist review

[Published author copy](https://durham-repository.worktribe.com/OutputFile/6230658), §§3.1–3.5, 4.1–4.3 and 5.4. The accessible indexed text includes the methods, results and limitations. The [repository record](https://durham-repository.worktribe.com/output/6230630) confirms publication details. Four artists and 51 viewers took part across four galleries focused on traditional Chinese painting. Viewers received immediate chatbot responses. Routed drafts were subsequently reviewed by artists after the on-site sessions. Figure 5 gives 169 true positives, 150 true negatives, 67 false positives and 34 false negatives relative to artist escalation judgements. The reported accuracy is 0.760 and recall 0.833. The labels reflect the participating artists’ decisions. They do not establish universal categories of questions. Immediate answer ratings differed by question category. In the editing comparison artists wrote from scratch first, then edited drafts about a day later. The fixed order and prior work limit causal estimates of time saved.

### gilmartin2024 — synthetic dialogue resource

[Scientific Data article](https://www.nature.com/articles/s41597-024-03661-x), Material and Methods, Table 1 and Technical Validation. Art_GenEvalGPT contains 13,870 generated dialogues covering 799 artworks. The authors describe prompting ChatGPT with artwork information and speaker characteristics derived in part from ArtEmis. Validation includes profile recovery, behaviour and toxicity measures. The section treats the dialogues as constructed examples. Their number and profile consistency do not establish the frequency of these behaviors in museums or the factual accuracy of every statement.

## Synthesis and limits

The examples of ambiguous figures, changed works, unsupported claims and possible repair procedures are illustrative analysis. The proposed comparisons and outcome measures have not been conducted as part of this section. No pooled effect on appreciation or learning is estimated. Studies differ in collection, input, setting and unit of analysis. The two Liu studies share a research line and cultural setting, which limits their use as independent evidence of generality.

The section uses barth2020, schaffer2024, kucia2025 and tue2026 from Overleaf_ARR_Full/references.bib. The five additional keys are in 08.bib. When assembling the manuscript, include the Full bibliography and 08.bib once each. Some other additions files repeat the Full keys, so loading every bibliography indiscriminately can create duplicates. No other project files were changed for this section.

## File checks

The section has one section heading and eight subsections. All nine cited keys occur exactly once across the Full bibliography and 08.bib. An isolated article wrapper using natbib and those two bibliographies compiled successfully with the desktop editor’s compiler. The full manuscript was not assembled or compiled.
