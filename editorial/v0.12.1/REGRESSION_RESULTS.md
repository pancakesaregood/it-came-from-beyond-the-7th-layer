# v0.12.1 Regression Results

Run 2026-12-02 (local time) on branch `editorial/v0.12.1-end-to-end-verification`. **Executed** means run in this environment with the result shown; **recommended** means not possible here and still to do.

## Build and release pipeline (executed)

| ID | Test | Result |
|---|---|---|
| T-01 | `scripts/lint.py` (dashes, double hyphens, source-book references, prompts) | Pass, 0 problems. 127,269 words (v0.12.0: 126,883; +386) |
| T-02 | `scripts/tells.py` | Report only; no new categories |
| T-03 | EPUB with EPUBCheck 5.4.0 | 0 fatals, 0 errors, 0 warnings |
| T-04 | Standard PDF (Typst) | Builds; 4.3 MB; copyright page reads "Version 0.12.1" (checked by the gate) |
| T-05 | Dyslexia-friendly PDF | Builds; 4.5 MB; "Version 0.12.1" (checked by the gate) |
| T-06 | Web edition, `scripts/check_output.py` | 69 pages, 0 problems (internal links, anchors, alt text, heading order, duplicate ids, lang, titles) |
| T-07 | Corrections survive into built output | Copyright page, site footer, Chapter 31 block and prose, Chapter 30 stewardship text, `show protected-interest`, changelog clarification all present in the built EPUB and web pages |
| T-08 | Ground rule 2 consistency | `grep` finds no "Fix at the layer of the fault" or "fix at the layer that broke" anywhere in chapters, appendices, flowcharts, or style guide |
| T-09 | Evidence labels | All 29 callouts audited; E1 used only for empirical findings; the one legal callout (Chapter 24) reads "primary texts, E3" |
| T-10 | Command Codex | Regenerated: 100 blocks; CI's Codex check passes; `show protected-interest` carries the new questions |
| T-11 | Audio re-render | Dry-run release re-rendered only the 14 narrated chapters whose text changed (1, 2, 3, 4, 15, 24, 30, 31, 32, 35, 39, 40, 47, 49); the other 37 were skipped as unchanged; M4B repackaged |
| T-12 | Release gate, local (`verify_release.py --manifest`) | **Pass, 0 problems.** Manifest: 5 artifacts with SHA-256, 51 narrated files in sync, download URLs pinned to `v0.12.1`. The same gate run against the v0.12.0 staging (before the fix) reported 8 problems, matching the external review: dyslexia PDF not staged, `latest` links, changelog on `main` |
| T-13 | Release gate, remote (`--remote`) against v0.12.0 | Fails as designed: v0.12.0 has no manifest. Shows `--site-only` would now refuse to republish a page for a release without one |
| T-14 | Read-along alignment, all 49 chapters | 4,575 of 4,593 spoken segments matched (99.6%) after the matching fixes (98.6% before). By kind: para 2143/2151, heading 703/704, item 870/870, cmdline 464/468, cmd 113/113, cue 124/124, title and subtitle all. Unmatched: 5 part introductions (read from separate part pages), 2 diagram descriptions (no text block), 11 short or table-adjacent lines that keep the previous highlight. Matching is heuristic, not perfect |

## Web reader (executed in the in-app Chromium browser, local server with HTTP Range support)

| ID | Test | Result |
|---|---|---|
| T-15 | Play, highlight, follow, click-to-jump | Pass (live site, v0.12.0, earlier session; and locally) |
| T-16 | Narration 404 | Chapter 9's MP3 hidden: status "The narration couldn't be loaded. The text is all here; you can try again." with a Retry button; play button resets; text unaffected; no highlight left behind. Restoring the file and pressing Retry plays and highlights |
| T-17 | Blocked or malformed storage | Settings: `setItem` made to throw: chosen font still applies, panel says it can't be saved. Malformed saved settings (unknown font, impossible size) fall back to defaults, valid values kept. Read-along storage guarded the same way (code review) |
| T-18 | Keyboard | Tab reaches Listen along, player controls, and the settings panel; Next and Previous move the narration by paragraph (0:00 to 0:46 and back to 0:21) with the highlight following; focus outline 3 px solid amber on every added control; closing returns focus to Listen along |
| T-19 | Versioned resume | A legacy `readalong:08` key is removed on load; positions save under a key that includes the chapter's audio revision; "Resume at 0:21" offered on return |
| T-20 | Close stops work | After closing: no `ra-live` class, no highlight, time display frozen (animation loop and save timer stopped) |
| T-21 | Mobile viewport (375 x 812 emulation) | No horizontal scroll; player wraps to two rows; settings panel single column |
| T-22 | Contrast | Highlight text 13.8:1 (light) and 7.8:1 (dark); EPUB labels inherit text colour (v0.11.0) |

## Recommended, not executed here

- Firefox and Safari smoke tests (only Chromium was available).
- Real phones and tablets (only viewport emulation was available).
- Screen readers (NVDA, VoiceOver) on the player status messages and settings panel.
- Browser zoom to 200% and 400% on a real browser window (reflow was checked at 375 px instead).
- A formal WCAG 2.2 AA audit. No compliance claim is made.
- Reduced-motion preference: the code uses instant scrolling when it's set, verified by reading the code, not by an emulated test.
- JavaScript disabled: by construction the pages are static HTML and the player and settings are added by script, so nothing is hidden without it; not separately tested.
