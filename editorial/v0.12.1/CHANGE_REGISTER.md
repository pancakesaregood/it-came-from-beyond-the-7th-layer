# v0.12.1 Change Register

Branch `editorial/v0.12.1-end-to-end-verification`. Commits in order.

| ID | Commit | Files | Issues | What changed |
|---|---|---|---|---|
| C-01 | f578ba1 | `front/00-front.md`, `site/index.html`, `CHANGELOG.md` | I-01, I-11 | Disclaimer separates invented scenarios and case files from the real Chapter 1 field note and subtitle story; dated clarification on the subtitle change appended to the 0.11.0 changelog entry |
| C-02 | f578ba1 | Chapter 31 | I-07 | Diagnosis block: falsifiable "Wrong if" for the legal hypothesis and for propagation; prose separating the legal question, the precaution, and verification |
| C-03 | f578ba1 | Chapters 1, 3, 4, 35, 39, 47, 49; Appendices A, B, E; `style-guide.md` | I-08 (MC-002) | Ground rule 2 and its summaries and flowchart node rewritten |
| C-04 | f578ba1 | Chapters 2, 15, 24, 30, 35, 40; Appendices C, E, F; `style-guide.md` | I-09, I-10 | Evidence classes clarified (primary texts outside the scale; E3 reworded); `show protected-interest` extended into a stewardship test, with transparency and fiduciary caveats |
| C-05 | 51e6689 | `scripts/verify_release.py` (new), `scripts/release.py` | I-02, I-03, I-05, I-06 | Release manifest and SHA-256 checksums; local gate before tagging; remote gate before the site publishes; `--site-only` requires a complete published release |
| C-06 | 51e6689 | `site/index.html`, `scripts/build.py` | I-04, I-05 | Download and changelog links pinned to the version's tag; sizes from the manifest; chapter audio JSON carries a revision id |
| C-07 | 51e6689 | `site/read-along.js`, `site/read.css` | I-12, I-14, I-15, I-16 | Validated timings, guarded storage, MP3 support check, quiet status with retry, play() rejection handled, single animation loop, close stops work, drift detection, version-aware resume, Previous and Next paragraph buttons, focus outlines |
| C-08 | 51e6689 | `site/read-settings.js` | I-13 | Guarded storage, validated settings, note when a setting can't be saved |
| C-09 | 000efd8 | `references.md`, Chapter 32, `scripts/build.py` | I-17, I-18 | Further reading section for 12 uncited entries (rendered separately); citations for sFlow, IPFIX, RPKI; Raven flag documented |
| C-10 | 33b106e | `VERSION`, `CHANGELOG.md` | I-19 | 0.12.1 (unreleased) |

## Length

Manuscript prose changed by small amounts in the chapters listed above; see `REGRESSION_RESULTS.md` for the word count. No chapters, layers, sublayers, or commands were added; one command (`show protected-interest`) gained four questions.
