# v0.12.1 Revision Plan: End-to-End Verification

**From:** v0.12.0 (tag `v0.12.0`, published 2026-12-03). **To:** v0.12.1, author review candidate.
**Branch:** `editorial/v0.12.1-end-to-end-verification`. No merge, tag, or release without the author's authorization.
**Directive:** Editorial Directive v0.12.1 (2026-12-03). A corrective patch, not a feature release.

## Method

Observe, diagnose, intervene, verify, document. Every finding from the external review was reproduced (or found already resolved) against the repository and the live site before any change; see `ISSUE_REGISTER.md`.

## Batches

| Batch | Scope | Gate |
|---|---|---|
| 1 | Reproduce findings | Each finding marked reproduced, partly, or no longer |
| 2 | Manuscript: disclaimers, Chapter 31 diagnosis, ground rule 2, evidence classes, stewardship test, changelog clarification | Lint; grep for old wording; Codex regenerated |
| 3 | Publishing: manifest, local and remote gates, pinned links, sizes from the manifest | Gate run against the v0.12.0 staging reproduces the review's findings |
| 4 | Reader scripts: playback and settings hardening, keyboard equivalent, focus, versioned resume | Browser tests |
| 5 | Citations | Raven documented; uncited entries resolved |
| 6 | Full dry-run release: build, re-render changed audio, stage, gate | Gate passes; artifacts inspected |
| 7 | Read-along alignment audit across 49 chapters; accessibility checks | Results recorded |
| 8 | Records and rescoring | `RELEASE_READINESS.md` |

## Out of scope (directive section 16)

No new chapters, layers, sublayers, accounts, analytics, search, bookmarking, or redesign. Deferred ideas go to `editorial/v0.11.0/ROADMAP.md`.
