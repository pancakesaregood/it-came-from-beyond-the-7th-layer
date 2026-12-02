# v0.11.0 Revision Plan

**Book:** *It Came From Beyond the 7th Layer* by Jarnold B. Poppins
**From:** v0.10.0 (tag `v0.10.0`, commit `d455e98`)
**To:** v0.11.0 (author review candidate)
**Branch:** `editorial/v0.11.0` (no push, tag, or release without the author's authorization)
**Directive:** the Master Revision Directive (2026-12-02). Philosophy: harden, don't expand; refine, don't reinvent; verify, don't assume.

## Baseline (2026-12-02)

| Measure | Value | How measured |
|---|---|---|
| Manuscript words (chapters, prose, code excluded) | 123,851 | `python scripts/lint.py` |
| Chapters | 49 plus appendices A to F (55 files) | `chapters/` |
| Lint problems | 0 | `scripts/lint.py` exit 0 |
| Open [VERIFY] flags in references | 1 (Raven 1965 page range) | `references.md` |
| PDF | 353 pages, 4.1 MB | `dist/` after `python scripts/build.py` |
| EPUB | 1.5 MB; EPUBCheck 5.4.0: 0 fatals, 0 errors, 0 warnings | build output |
| Web edition | builds to `build/site` (index plus 71 read-online files) | build output |
| Build time | about 28 seconds | `python scripts/build.py` |
| External assessment | 89.2 reported; the directive gives 88.55 as the normalized figure, but the supplied scores and weights compute to 88.90 (see `SCORING.md`) | Directive section 17 |

## Repository conventions found

- **Canonical sources:** `chapters/*.md` (49 chapters plus appendices), `front/`, `references.md`, `metadata.yaml`, `epub-metadata.yaml`, `cover/`.
- **Rules:** `style-guide.md` (voice, hard lint rules, evidence tiers, callouts), `outline.md` (structure and targets).
- **Pipeline:** `scripts/build.py` (EPUB with EPUBCheck, PDF via typst, web edition), `scripts/lint.py` (house style), `scripts/tells.py` (machine-sounding phrasing), `scripts/make_show_commands.py` (Appendix C), `scripts/retitle.py` (B-movie titles), `scripts/release.py` (release flow), `scripts/audiobook/` (local narration).
- **Verification history:** `notes/reference-check-log.md` (legal pinpoint checks, 2026-11-30) and the Open [VERIFY] section in `references.md`.
- **Corrections intake:** `.github/ISSUE_TEMPLATE` forms, `CONTRIBUTING.md`. No open GitHub issues at baseline.
- **Versioning:** `VERSION`, `CHANGELOG.md`; minor version for substantial rewrites.

No `editorial/` convention existed, so this folder follows the directive's suggested layout.

## Scope

In scope: accuracy, credibility, readability, field usability, and publishing validation of existing content. Out of scope (recorded in `ROADMAP.md`, not implemented): new layers or sublayers, a sequel, a separate field manual, an interactive tool, courses or certification, community platforms, site redesign, unrelated infrastructure.

**Length rule:** no net manuscript growth. Any section that grows has to be offset or justified in `CHANGE_REGISTER.md`.

## Batches and quality gates

| # | Batch | Output | Gate |
|---|---|---|---|
| 0 | Discovery and baseline | this plan | Build and lint pass |
| 1 | Research audit | `RESEARCH_AUDIT.md`, register entries | Every substantive claim has a source, a class (E1 to E5), and a status |
| 2 | Networking technical audit | `TECHNICAL_AUDIT.md` | Every analogy's networking is correct on its own |
| 3 | Regulatory audit | `REGULATORY_AUDIT.md`, maintenance register | Instruments distinguished; currency noted; legal-review items listed |
| 4 | Framework corrections | diagnostic vocabulary, confidence, hypotheses | No one-root-cause or guaranteed-outcome claims left |
| 5 | Case study hardening | revised cases | Cases teach different lessons; some end unresolved or escalated |
| 6 | Editorial refinement | line edits | Lint, tells scan; no net growth |
| 7 | Appendices and commands | Appendix C, D, E, B, A consistent | Every command in chapters appears in the Codex |
| 8 | Publishing validation | build, EPUBCheck, links, headings, alt text | Generated output inspected, not just exit codes |
| 9 | Regression and review package | `REVIEWER_PACKAGE/`, `FIELD_VALIDATION_PROTOCOL.md`, `RELEASE_READINESS.md`, `CHANGELOG` | Definition of done (directive section 19) |

After each batch: inspect the diff, run lint and build, update `AUDIT_REGISTER.md` and `CHANGE_REGISTER.md`, record what's unresolved.

## How audits run

Audits 1 to 3 and the case and methodology review run as independent read-only passes over assigned chapters, writing raw findings to `raw/`. Every raw finding is checked against the manuscript before it enters the register. A separate review pass challenges the corrections after they're made. No reviewer feedback is simulated: these are AI-assisted editorial passes, labeled as such, and they don't stand in for the human reviewers listed in `REVIEWER_PACKAGE/`.

## Severity scale

| Severity | Meaning |
|---|---|
| S1 Critical | Factually wrong in a way that misleads practice, misstates law, or could cause harm |
| S2 Major | Overstates evidence, misdescribes a protocol, or undermines the method's credibility |
| S3 Minor | Imprecise, incomplete, or inconsistent, but not misleading |
| S4 Polish | Style, repetition, pacing |

## Evidence classes (directive section 4)

| Class | Meaning |
|---|---|
| E1 | Strong empirical support or established scientific consensus |
| E2 | Published research with meaningful limitations or uncertainty |
| E3 | Established professional practice or normative guidance |
| E4 | Author-developed heuristic, analogy, or synthesis |
| E5 | Speculative, contested, or insufficiently supported |

Classes are categories, not a ranking. They go into the existing **Evidence check** callouts, not onto every paragraph.
