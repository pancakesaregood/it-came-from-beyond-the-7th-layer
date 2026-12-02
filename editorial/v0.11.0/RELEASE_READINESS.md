# v0.11.0 Release Readiness

**State:** author review candidate on local branch `editorial/v0.11.0`. Not pushed, tagged, or released. The directive reserves that for the author's explicit authorization.

## Build and regression results (2026-12-02)

| Check | Result |
|---|---|
| `scripts/lint.py` (dashes, double hyphens, source-book references, prompts) | Pass, 0 problems |
| `scripts/tells.py` (phrasing scan) | Report only; "isn't X. It's Y." 12 to 13 instances (1.3 per 10k words), other counts unchanged |
| EPUB with EPUBCheck 5.4.0 | 0 fatals, 0 errors, 0 warnings, 0 infos; 1.56 MB |
| PDF (Typst) | Builds; 353 pages, 4.2 MB. Changed pages inspected as images: evidence table, Chapter 41 diagnosis block, Appendix B charts, Codex index across pages, worksheet |
| Web edition | Builds; `scripts/check_output.py`: 69 pages, 0 problems (links, anchors, alt text, heading order, ids, lang, titles) |
| External links | 176 found. All non-GitHub links answered. GitHub links to the book's own repository returned 429 (rate limited); recheck before release |
| Appendix C | Regenerates identically from the chapters (CI now checks this); 100 command blocks, all chapter commands present |
| CI workflow | Added (`.github/workflows/checks.yml`); not yet run on GitHub because nothing was pushed |
| Version stamp | `VERSION` is 0.11.0; outputs carry 0.11.0 |

## Length

| Part | v0.10.0 | v0.11.0 | Change |
|---|---:|---:|---:|
| Chapters 1 to 40 | 106,190 | 106,596 | +406 (+0.4%) |
| Cases and conclusion (41 to 49) | 12,648 | 13,103 | +455 (+3.6%) |
| Appendices (50 to 55) | 5,013 | 5,622 | +609 (+12.1%) |
| **Total** | **123,851** | **125,321** | **+1,470 (+1.2%)** |

Word counts from `scripts/lint.py` rules (prose only, code blocks excluded). About 700 words were cut in a line-edit pass. The directive's no-net-growth rule is **not met**: the growth comes from the restored and indexed Codex, the worksheet fields, the four case revisions, the uncertainty vocabulary, and the regulatory caveats. Further cuts would have started removing teaching content. Author decision: accept, or ask for a deeper cut (the scenario sections, 12,600 words, are the best source).

## Status by category

### Completed and verified

- Networking corrections (25), including the traceroute error; each quote located and reread in context.
- PHIPA ss. 10.1, 12, 17 read on Ontario e-Laws (current to 27 November 2026); Chapter 5's contract-versus-statute error fixed.
- Research corrections for chapters 1 to 22 and 31 to 40 (70; RB-027 deferred), each checked against the text; seven missing references added, one reference title corrected.
- Evidence classes E1 to E5 in Chapter 2, the style guide, and all 29 Evidence check callouts.
- Diagnostic vocabulary and `show diagnosis detail`; case template and worksheet updated.
- Case revisions (41, 44, 46, 48) and continuity fixes across cases.
- Codex generator bugs (dropped commands, Mermaid fence pairing), index, PDF long-table overflow, EPUB label contrast, output inspection script, CI.
- Independent review pass (28 findings), all addressed and rebuilt.

### Completed but awaiting independent human review

- Every content change above. The audits and the review pass were AI-assisted; no network engineer, psychologist, lawyer, or editor has read v0.11.0. See `REVIEWER_PACKAGE/`.
- Regulatory claims on the legal review list in `REGULATORY_AUDIT.md` (14 items, one now resolved on e-Laws).
- PCI DSS requirement numbers and EU texts, confirmed from secondary sources only (the primary documents block automated access).
- Evidence class assignments.

### Partially completed

- Length: +1.2% net (see above).
- Command consistency: Chapter 35 now carries the complete `show layer` block; repeated commands with different questions in other chapters are left as they are (MC-065, MC-066).
- Glossary: two method terms added; others deferred (MC-073).
- Appendix A rule 2 ("Fix at the layer of the fault") left as written because the style guide locks it; Chapter 4 now explains that the fix must reach that layer. Needs the author's call (MC-002).

### Blocked

- GitHub-hosted link checks: rate limited from this machine. Rerun before release.
- CI run: needs a push, which isn't authorized.

### Deferred (see `ROADMAP.md`)

- Field validation study, human reviews, legal review.
- Raven (1965) page range (library copy needed).
- Chapter 1 field note (author's own story).
- 18 uncited reference entries in the chapter 31 to 40 sections (RB-027).
- Evidence check callouts for chapters 33 and 34.
- Standalone field-kit downloads and the field manual edition.
- Appendix B, Chart 3 heading falls at a page foot in the PDF (PUB-006, polish).

## Release tasks (when the author authorizes)

1. Author reads the diff, especially the four revised cases and Chapter 35.
2. Recheck the regulatory maintenance register items marked "before print" and "each release" (Bill C-36, HIPAA Security Rule, PHIPA s. 10.1, DPF appeal).
3. **Audiobook:** regenerate every changed chapter with the local pipeline (`scripts/audiobook/prep.py`, `render.py`, then `--package`) only after the text is settled. Nearly every chapter changed, so a full re-render (about 30 minutes on the RTX 5080) is simpler than a partial one. Until then, the v0.10.0 audiobook doesn't match the text.
4. Merge `editorial/v0.11.0` to `main`, push, let CI run, then `python scripts/release.py`.
5. Recheck GitHub links once published.

## Definition of done (directive section 19)

| Condition | Status |
|---|---|
| No known critical technical inaccuracies unaddressed | Met (the one rated critical, traceroute, is fixed) |
| Unsupported substantive claims corrected, qualified, or flagged | Met, pending human review |
| Citation verification documented | Met (`RESEARCH_AUDIT.md`, `notes/reference-check-log.md`) |
| Regulatory claims have applicability and limits | Met; maintenance register and legal review list in `REGULATORY_AUDIT.md` |
| Framework accommodates uncertainty | Met (Chapter 35, case template, worksheet, cases) |
| Cases acknowledge diagnostic and organizational limits | Met (41, 44, 45, 46, 48) |
| Terminology consistent | Met as far as checked; review pass found and fixed 28 issues |
| Voice and aesthetic intact | Believed met; needs the author's read |
| Formats build or have documented blockers | Met (PDF, EPUB, web); audiobook pending as a release task |
| No material scope creep | Met: no new layers, chapters, cast, or products |
| External review requirements identified | Met (`REVIEWER_PACKAGE/`, `FIELD_VALIDATION_PROTOCOL.md`) |

Not met: the no-net-growth rule (+1.2%).
