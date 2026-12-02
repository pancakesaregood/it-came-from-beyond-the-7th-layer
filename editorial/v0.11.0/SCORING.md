# Before-and-After Editorial Scoring

**Who scored this:** the AI-assisted editor that made the revisions. It isn't an independent assessment, and it can't establish that the framework works or stand in for qualified human review. Treat it as the editor's own estimate.

## Baseline arithmetic

The directive supplied ten criterion scores and weights, a reported overall of 89.2, and a "normalized" baseline of 88.55. Recomputed, the supplied scores and weights give **88.90**, not 88.55:

| Criterion | Weight | Score | Weighted |
|---|---:|---:|---:|
| Originality and synthesis | 15% | 94 | 14.10 |
| Framework architecture | 15% | 91 | 13.65 |
| Practical applicability | 15% | 94 | 14.10 |
| Educational effectiveness | 10% | 93 | 9.30 |
| Writing and authorial voice | 10% | 87 | 8.70 |
| Research and evidence | 10% | 83 | 8.30 |
| Technical and factual precision | 10% | 85 | 8.50 |
| Structure and pacing | 5% | 77 | 3.85 |
| Reference and field usability | 5% | 96 | 4.80 |
| External validation and readiness | 5% | 72 | 3.60 |
| **Total** | 100% | | **88.90** |

The reported 89.2 is kept as the historical assessment. This report uses **88.90** as the comparison baseline, because that is what the supplied numbers produce. The 88.55 figure appears to be an arithmetic slip in the directive.

## Revised scores

| Criterion | Weight | Before | After | Weighted after | Confidence |
|---|---:|---:|---:|---:|---|
| Originality and synthesis | 15% | 94 | 94 | 14.10 | High that it didn't change |
| Framework architecture | 15% | 91 | 92 | 13.80 | Medium |
| Practical applicability | 15% | 94 | 95 | 14.25 | Medium |
| Educational effectiveness | 10% | 93 | 93 | 9.30 | Medium |
| Writing and authorial voice | 10% | 87 | 87 | 8.70 | Low to medium |
| Research and evidence | 10% | 83 | 86 | 8.60 | Medium |
| Technical and factual precision | 10% | 85 | 89 | 8.90 | Medium to high |
| Structure and pacing | 5% | 77 | 78 | 3.90 | Medium |
| Reference and field usability | 5% | 96 | 97 | 4.85 | Medium |
| External validation and readiness | 5% | 72 | 74 | 3.70 | High that it stays low |
| **Total** | | **88.90** | | **90.10** | |

**Change: +1.20 points (88.90 to 90.10).** The aspirational 93 isn't reached, and no criterion was scored up to approach it.

## Evidence for each revised score

**Originality and synthesis (94, unchanged).** No new ideas were added, by design. Evidence: no new layers, sublayers, or models.

**Framework architecture (91 to 92).** Improvements: the method now holds several hypotheses with a confidence word, separates the fault's layer from where you intervene, and has a "wrong if" test (`show diagnosis detail`, Chapter 35). It names four kinds of dysfunction (accident, structure, incentive, on purpose) and tests them in that order. Remaining weaknesses: the layer model is still E4 (untested); Appendix A rule 2 still says "fix at the layer of the fault" (left for the author, METHOD_AUDIT MC-002). Validation needed: inter-rater agreement on layer assignment (FIELD_VALIDATION_PROTOCOL).

**Practical applicability (94 to 95).** Improvements: the worksheet now captures alternatives, confidence, contributing factors, intervention point, and an escalation trigger; the Codex is complete and indexed; bad-faith counterparts and self-protection before escalating are covered. Remaining weaknesses: no standalone field-kit downloads yet (ROADMAP). Validation needed: practitioner use on real situations.

**Educational effectiveness (93, unchanged).** The cases now teach different endings (failed first fix, no authority, open escalation), which should help. But no reader has tested comprehension, and the added vocabulary could also make Part VI denser. Held, not raised.

**Writing and authorial voice (87, unchanged).** A line-edit pass cut about 700 words and the voice was protected, but trims of this kind can flatten prose, and no human reader has checked. The independent review pass looked for voice damage (see `raw/review-pass.md`). Held.

**Research and evidence (83 to 86).** Improvements: 71 research findings fixed; claims now stated at their real strength (Arnsten, Gottman, Perlow, Project Aristotle, DORA, Raven, MBTI, and others); actor-observer contradiction removed; seven missing references added; author heuristics no longer written as measured results; E1 to E5 classes on all 29 Evidence check callouts. Remaining weaknesses: most references were checked against standard records, not re-read in full; Raven (1965) page range still open; 18 uncited reference entries in chapters 31 to 40 remain (RB-027). Validation needed: review by an organizational psychologist.

**Technical and factual precision (85 to 89).** Improvements: 25 networking corrections, including the one rated critical (traceroute RTT); PHIPA ss. 10.1, 12, and 17 read directly on e-Laws, which corrected a contract-versus-statute error; PCI DSS MFA wording; Quebec and substantially similar provincial laws; NIS2 timing; continuity errors across cases fixed. Remaining weaknesses: PCI requirement numbers and EU texts confirmed from secondary sources only; 14 items await a lawyer or QSA. Validation needed: senior network engineer and legal review.

**Structure and pacing (77 to 78).** Improvements: long scenario paragraphs tightened; a Mermaid parsing bug and a PDF table overflow fixed. Remaining weaknesses: structure unchanged by design; Part V and Part VI remain dense; net length grew 1.2%. Small change only.

**Reference and field usability (96 to 97).** Improvements: Appendix C now lists all 100 command blocks (six had been dropped by a generator bug) with an index; the triage chart has a "partly" branch; the worksheet matches Chapter 38. Remaining: no printable field kit yet.

**External validation and readiness (72 to 74).** Improvements: reviewer package for eight reviewer types, a pre-registrable validation protocol, and a regulatory maintenance register. Remaining weaknesses: no external reviewer has read this version, and no validation data exists. Readiness for review improved; validation itself did not.

## Outstanding external validation

1. Senior and junior network engineer review (technical chapters, Codex).
2. Organizational psychologist (research claims, Evidence check classes, the person-vs-situation guardrails).
3. Ontario health-privacy lawyer and a privacy professional (legal review list in REGULATORY_AUDIT.md).
4. A PCI QSA (Chapters 23, 25).
5. HR or labour relations, IT director, technical editor (REVIEWER_PACKAGE).
6. The field-validation study before any 1.0 decision.
