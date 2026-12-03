# v0.12.1 Release Readiness

**State:** author review candidate on local branch `editorial/v0.12.1-end-to-end-verification`, not pushed. `VERSION` is 0.12.1; the changelog entry is marked unreleased. A full dry-run release passed the new gate (see `REGRESSION_RESULTS.md`). Nothing has been tagged or published.

## Definition of done (directive section 19)

| Condition | Status |
|---|---|
| Disclaimers distinguish real and fictional material | Done and verified in built output (T-07) |
| No unfalsifiable diagnostic claim in the subtitle case | Done (T-07) |
| Ground rule 2 consistent throughout | Done; MC-002 closed (T-08) |
| Evidence classes describe their limits | Done (T-09) |
| Public-trust test covers justification, proportionality, accountability | Done, by extending `show protected-interest`; no new command (T-07, T-10) |
| Regulatory terminology jurisdictionally precise | Done: dated changelog clarification; Ontario-specific wording in the book (T-07) |
| Narration errors fail gracefully | Done (T-16) |
| Settings survive unavailable storage | Done (T-17) |
| Existing reading functionality accessible | Keyboard equivalent and focus outlines added (T-18); formal audit not done |
| Audio resume handles revised content | Done (T-19) |
| Citation issues resolved or documented | Uncited entries resolved; Raven documented, still open (I-17) |
| Artifacts synchronized or blocked | Gate blocks mismatches; dry run passed (T-12) |
| Release validation documented | `REGRESSION_RESULTS.md` |
| No material scope creep | No new chapters, layers, sublayers, commands, accounts, analytics, or features beyond fixing existing ones; +386 words |

## To publish (when the author authorizes)

1. Merge the branch to `main` and push.
2. Date the 0.12.1 changelog entry and commit.
3. `python scripts/release.py`: rebuilds, re-renders only changed narration (already rendered locally, so it should skip), runs the local gate, tags, uploads the five files plus `manifest.json` and `SHA256SUMS.txt`, runs the remote gate, then publishes the site.
4. Check the live page: links point at `releases/download/v0.12.1/`, sizes match the manifest, changelog link opens the `v0.12.1` tag.

## Known limits

- Read-along matching is heuristic (99.6% of segments matched); unmatched lines keep the previous highlight.
- Tested in Chromium only; see the recommended tests in `REGRESSION_RESULTS.md`.
- Earlier releases (v0.9.0 to v0.12.0) have no manifest and keep their original wording, by design.
- Raven (1965) page range needs the printed volume.
- No external human review or field validation yet (see `editorial/v0.11.0/REVIEWER_PACKAGE/`).

## Assessment

Scored by the AI-assisted editor, not independently. Weighted rubric from the v0.11.0 directive, recomputed from the criterion scores each time.

| Criterion | Weight | v0.10.0 (given) | v0.11.0 (editor) | v0.12.1 (editor) | Basis for any change |
|---|---:|---:|---:|---:|---|
| Originality and synthesis | 15% | 94 | 94 | 94 | Not raised for bug fixes |
| Framework architecture | 15% | 91 | 92 | 93 | Falsifiable diagnosis in the book's own case; ground rule 2 no longer contradicts the method; stewardship test |
| Practical applicability | 15% | 94 | 95 | 95 | Unchanged |
| Educational effectiveness | 10% | 93 | 93 | 93 | Unchanged; no reader testing |
| Writing and authorial voice | 10% | 87 | 87 | 87 | Unchanged |
| Research and evidence | 10% | 83 | 86 | 87 | Evidence classes no longer conflate legal authority with empirical support; uncited references resolved |
| Technical and factual precision | 10% | 85 | 89 | 90 | Ontario-specific regulatory wording; corrected changelog record |
| Structure and pacing | 5% | 77 | 78 | 78 | Unchanged |
| Reference and field usability | 5% | 96 | 97 | 97 | Unchanged |
| External validation and readiness | 5% | 72 | 74 | 74 | No external validation has happened |
| **Weighted total** | | **88.90** | **90.10** | **90.45** | |

Historical figures: the v0.10.0 assessment was reported as 89.2 and the v0.11.0 directive gave 88.55; the supplied criterion scores actually compute to 88.90. The external review of v0.12.0 reported 92.25 without a criterion breakdown here, so it can't be recomputed; it's recorded as reported, not used as a baseline.

**Publishing product (assessed separately):** the release pipeline now has a gate, a manifest, checksums, pinned links, and a tested failure path for the reader scripts. In v0.12.0 the review found four release-integrity defects; the v0.12.1 dry run found none, and the gate would have caught all four. That's a large improvement in the product, and it doesn't change the manuscript's scores.
