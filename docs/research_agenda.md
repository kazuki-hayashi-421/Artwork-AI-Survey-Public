# Research agenda

These are prospective studies. The evidence identifies questions worth testing in the examined sources. It does not establish that the questions have never been studied.

## G01 · Dependence on the artwork

**Evidence.** ArtQuest examines language cues in artwork questions. ArtHopQA compares image-and-title inputs with supplied reasoning paths. The latter changes the available evidence, so the performance difference does not isolate one cause. See [source records](../data/source_evidence_register.csv) for `ref06` and `ref08`.

**Test.** Create questions with independently annotated image regions and supporting passages. Compare complete inputs, relevant removals, plausible substitutions and irrelevant substitutions. Include text-only and image-only controls. Score answer correctness, evidence support and appropriate deferral separately.

**Falsification.** The proposed evidence-sensitive system changes its answer as often for irrelevant substitutions, or produces unsupported answers despite access to the relevant evidence.

## G02 · Disputed provenance

**Evidence.** The provenance analysis in `ref02` describes the difficulty of distinguishing exhibition from ownership. The PROV-A study `mariani2025prova` provides a comparison involving human refinement of extracted events.

**Test.** Compare identical drafts with ordinary source links and with event types, date ranges, object identifiers and attribution qualifiers. Ask specialists to approve or correct records using the original sources. Record consequential errors and time through approval.

**Falsification.** The additional display produces no reduction in consequential errors or increases approval time beyond a prespecified tolerance.

## G03 · Learning beyond immediate engagement

**Evidence.** Label and field-trip studies `castellotti2023` and `kisida2016` examine different activities and measures. The exploratory guide study `tue2026` reports experience measures with a small sample. These findings offer design inputs for a comparison with delayed transfer.

**Test.** Compare guided observation, access to the same static information and usual practice. Use unfamiliar works in a delayed task, blinded scoring of explanations, and a separate measure of enjoyment. Record prior knowledge and attrition.

**Falsification.** The guide improves immediate ratings while the delayed explanation measure remains within a prespecified range of no meaningful benefit.

## G04 · Accessible navigation of descriptions

**Evidence.** The tactile and audio studies `cavazos2021`, `ahmetovic2021` and `rector2017eyesfree` examine different combinations of navigation and description. Preferences can depend on the available alternatives and the task.

**Test.** Co-design alternatives with blind and low-vision participants. Hold descriptions constant while varying navigation and overview access. Measure successful location of details, independent recovery from errors and participants' own accounts. Record accessibility barriers and allow participants to decline recording.

**Falsification.** A new navigation design lowers task completion or makes recovery harder than the accessible baseline.

## G05 · Professional review after generation

**Evidence.** The ArchiveGPT study `abele2025archive` reports perceived quality of descriptions. Interviews and cases in `zhang2025curators` identify professional uses and concerns. These provide different kinds of evidence about adoption.

**Test.** Compare matched cataloguing tasks with and without assistance. Count drafting, source checking, editing and approval time. Have a separate reviewer assess final claims against the source record. Include rejected and unfinished cases.

**Falsification.** Initial drafting is faster while total approval time or consequential error rates exceed a prespecified tolerance.

## G06 · In-gallery reference and repair

**Evidence.** The guide study `schaffer2024` examines museum questions and experience ratings. The robot guide `iio2020guide` provides a situated example. Neither alone establishes a learning benefit from a particular spatial repair.

**Test.** Compare stable landmarks, visitor-relative descriptions and an explicit clarification step using matched viewing positions. Record successful location, repair turns and visitor interruption. Include groups and offer nonvisual alternatives.

**Falsification.** The proposed repair produces no improvement in location or increases interruptions without improving access.

For each study, assess permissions and cultural restrictions with collection partners. Record the intended population, unit of analysis and uncertainty. Broader searching and independent review may reveal direct precedents or change the priority of these proposals.
