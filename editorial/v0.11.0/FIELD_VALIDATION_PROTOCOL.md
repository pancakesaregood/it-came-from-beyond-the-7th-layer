# Proposed Field-Validation Protocol

**Status:** proposal only. No data has been collected, and nothing in the book or in this folder should be read as evidence that the framework has been validated. This protocol describes how genuine evidence could be gathered after v0.11.0.

## 1. Questions

The framework makes practical claims, not psychological ones: that the layer model helps IT people locate where a conflict lives, generate better hypotheses, and pick better first interventions. The study asks:

1. **Inter-rater agreement.** Do trained readers assign the same primary layer and sublayer to the same situation?
2. **Diagnostic consistency.** Does the same reader assign the same layer to the same situation a few weeks later?
3. **Alternative hypotheses.** Do readers who use the method name more plausible alternative explanations than readers who don't?
4. **Intervention selection.** Do they choose first interventions that independent experts rate as more appropriate?
5. **Practical usefulness.** Do practitioners report the method as useful after using it on their own situations?
6. **Comprehension.** Do readers understand the core concepts (PDU nesting, headers, layer gating, check your own hop)?
7. **Potential misuse.** Do readers use the layers to label people ("he's an 8.2 problem") or to make accusations the evidence doesn't support?
8. **Limits.** Which kinds of situation does the model handle poorly?

## 2. Design

A two-arm study with a within-subject reliability component.

- **Arm A (method):** participants read a defined subset (Parts I and VI plus the Survival Kit and Command Codex) and use the capture worksheet.
- **Arm B (comparison):** participants read a length-matched general guide to workplace conflict and use a plain incident-notes template.
- **Reliability component:** Arm A participants code the same vignettes again after three to four weeks.

Random assignment to arms. Raters of outcomes (questions 3 and 4) are blind to arm.

## 3. Materials

- **Vignette set:** 24 short written scenarios of IT workplace conflict, built from anonymized, consented, composite accounts gathered for the study, not from the book's own case files (which would favour Arm A). Each vignette is reviewed by the expert panel for realism and for removal of identifying details.
- **Reference panel:** at least five people from different relevant backgrounds (senior network engineer, organizational psychologist, HR or labour relations professional, privacy or compliance professional, IT director), who independently code each vignette and rate a menu of candidate interventions. Panel disagreement is reported, not averaged away. Where the panel can't agree, the vignette is classed as ambiguous and analysed separately.
- **Comprehension check:** 15 short questions on core concepts, written before data collection.
- **Usefulness survey:** a short structured questionnaire, plus open comments, completed after participants apply the method to a situation from their own work (described only in their own private notes, never submitted).

## 4. Participants

Working IT practitioners (network and systems engineers, helpdesk, security, and IT managers), recruited through professional networks. Target: 60 or more completed participants (30 per arm), which is enough to estimate agreement with a useful confidence interval. A formal power calculation should be done once the primary outcome is fixed.

Exclusions: anyone who helped write or edit the book.

## 5. Measures and analysis

| Question | Measure | Analysis |
|---|---|---|
| Inter-rater agreement | Primary layer (8, 9, 10) and primary sublayer per vignette | Krippendorff's alpha (nominal) for each level, with bootstrapped confidence intervals. Krippendorff's commonly cited guidance treats alpha of at least 0.80 as reliable and 0.667 as the floor for tentative conclusions |
| Diagnostic consistency | Same coding at time 1 and time 2 | Cohen's kappa per participant, summarized |
| Alternative hypotheses | Count of distinct plausible alternatives, judged by blind raters | Compare arms (Poisson or negative binomial model) |
| Intervention selection | Panel rating of each participant's first intervention | Compare arms |
| Comprehension | Score out of 15 | Descriptive; item analysis to find concepts the book explains poorly |
| Usefulness | Survey scale plus coded comments | Descriptive; thematic coding by two coders with agreement reported |
| Misuse | Rate of person-labelling or unsupported accusations in free-text answers, coded blind | Descriptive, both arms; any instance is reviewed qualitatively |

Pre-register the questions, primary outcomes, and analysis plan (for example on the Open Science Framework) before collecting data. Report all outcomes, including null and unfavourable results.

## 6. What would count against the framework

Decide these before collecting data:

- Agreement on the primary layer below 0.667 would mean the layer assignments aren't reliable enough to teach as diagnostic categories.
- No difference between arms on alternative hypotheses or intervention quality would mean the method adds little beyond general conflict guidance.
- A meaningful misuse rate in Arm A would require changes to how the book frames layers and people.

Any of these results should lead to changes in the book before a 1.0 release, not to reframing the results.

## 7. Ethics and privacy

- If results are to be published, seek review from a research ethics board. In Canada, research involving human participants at institutions follows the Tri-Council Policy Statement (TCPS 2).
- Informed consent; participation is voluntary and anonymous to the research team where possible.
- Vignettes are composites with identifying details removed. Participants never submit information about real colleagues; the own-situation exercise stays in their private notes.
- Data stored securely and deleted on a stated schedule.

## 8. Known limitations of this design

- Vignettes are written, not live; real conflicts unfold over time and involve information people don't have.
- The reference panel's judgments are expert opinion, not ground truth.
- Self-reported usefulness is prone to bias toward the method participants were given.
- A volunteer sample of practitioners interested in the topic won't represent all IT workers.

## 9. Owner and timing

To be run after v0.11.0 author review and before any 1.0 decision. Owner: the author, ideally with an academic or professional partner who can provide independent analysis.
