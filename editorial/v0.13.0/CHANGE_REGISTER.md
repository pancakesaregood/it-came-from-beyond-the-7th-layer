# v0.13.0 Change Register: Template Removal

**Decision (author, 2026-12-08):** after the Session pilot, "template removal only". Remove the repeated frame from the sublayer chapters; don't trim theory or content.
**Branch:** `editorial/v0.13.0-reduce-repetition`, not pushed. No merge, tag, or release without the author's authorization.

## What changed

| ID | Change | Where |
|---|---|---|
| C-01 | `## In the packet` removed as a section. Each chapter states its PDU and header field once, in its own words: in What lives at this layer, or inside the analogy where the header is the analogy (9.3 *Policy-based routing*, 9.4 *Order and flags*, 9.5 *Decisions are cached*, 8.5 *Tunnels*, 10.7 *Payload vs headers*) | 21 sublayer chapters |
| C-02 | The cross-layer failure each chapter used to state with the same sentence ("The most common cross-layer failure that starts here is…") is now written fresh, usually after the Failure symptoms table, with its Part V pointer kept | 21 sublayer chapters |
| C-03 | `## Show commands` blocks replaced by one sentence naming the commands, each with its key question, pointing to Appendix C. Blocks moved to `commands/<chapter>.md`; `scripts/make_show_commands.py` reads them, so **Appendix C is unchanged** (100 blocks; CI check passes) | 21 sublayer chapters, 23, 31, 32, 36 |
| C-04 | Key takeaways: three per chapter (four in 10.7, which keeps its public-trust bullet), merged rather than dropped | Same 25 chapters |
| C-05 | Openers: no "8.3 is about…", no "That's 9.3." Layer 9 and 10 chapters open What lives at this layer by saying how this pass differs from the one before ("8.3 was one person's routing table. This is the org's") | 20 chapters |
| C-06 | Layer 10 scenarios reorient with a sentence of story instead of "Back to…" | 10.1 to 10.7 |
| C-07 | Teach once, call back: 9.5 points to 8.5's handshake; 10.5's session lifecycle cut to two sentences | 9.5, 10.5 |
| C-08 | Smaller cuts: 9.5's duplicate swap-test box; 10.5's procurement bullets merged into one paragraph (citations kept); 10.5's repeat of Chapter 5's "Criterion is a header field" note | 9.5, 10.5 |
| C-09 | `style-guide.md` section 7 rewritten as a checklist, not a script; pre-submit checklist updated; `outline.md` notes the change | Style guide, outline |
| C-10 | `scripts/lint.py` also lints `commands/` | Tooling |

## Measured

| Formula (whole book) | v0.12.1 | Now |
|---|---:|---:|
| `## In the packet` | 21 | 0 |
| "most common cross-layer failure that starts here" | 20 | 0 |
| "picks up its **…**" | 13 | 0 |
| "In header terms" | 15 | 1 (Chapter 23, not a template line) |
| "8.X is about / is where / manages" as a section opener | 12 | 0 |
| "That's 9.3." closing an opening hook | 8 | 0 |
| "Back to…" opening a Layer 10 scenario | 6 | 0 |
| `## Show commands` sections | 34 | 9 (Parts I, V, VI, which keep printed blocks) |
| Key takeaways bullets, chapters 8 to 30 | 106 | 70 |

Words, chapters 8 to 32 plus 36: 80,830 to 77,967 (-3.5%). Whole book: 138,633 to 135,770 (-2.1%). PDF: 347 pages. As agreed, this release removes repetition of frame, not substance, so the cut is small.

A second-order check: the first draft of C-01 opened 20 chapters with "In the header model, …", which swapped one stock phrase for another. All 20 were reworded before this record; the count is 0.

## Checks

| Check | Result |
|---|---|
| `scripts/lint.py` | Pass. Over-target warnings only for Chapters 2 and 40, as before |
| `scripts/tells.py` | Same counts as v0.12.1 except one more "just" (10 vs 9) |
| `scripts/make_show_commands.py` | Appendix C byte-for-byte unchanged |
| Full build | Standard PDF, dyslexia-friendly PDF, EPUB, web edition all build |
| EPUBCheck 5.4.0 | 0 fatals, 0 errors, 0 warnings |
| `scripts/check_output.py` | 69 pages, 0 problems |

## Release (2026-12-09)

Released as v0.13.0 on the author's instruction.

- Audio: the 25 changed chapters re-rendered, the rest skipped as unchanged; M4B repackaged (15.4 hours). Release gate passed locally and against the uploaded assets; 51 chapters in sync.
- Read-along audit on the live site: 4,571 of 4,593 segments matched (99.5%; v0.12.1 was 99.6%). Two new misses, both keep the previous highlight: the "UDP versus TCP" heading in 8.4 and the two-word line "It doesn't." in 10.6. The rest are the same part introductions, diagram descriptions and capture lines as before.
- Landing page: page count stays "about 350" (347). The audiobook line said "About 14 hours", already wrong in v0.12.1 (15.8 hours); corrected to "About 15 hours".
