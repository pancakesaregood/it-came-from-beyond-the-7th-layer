# v0.11.0 Audit Register

One row per verified issue. Raw audit output in `raw/` is not entered here until it has been checked against the manuscript. Severity uses the scale in `REVISION_PLAN.md`. Status: open, fixed, deferred, needs author, needs legal review.

| ID | Location | Description | Severity | Evidence | Proposed correction | Status | Verification |
|---|---|---|---|---|---|---|---|
| TA-001 | `chapters/37-traceroute.md` lines 5, 14 | Says traceroute shows "how long each one took" and that latency is "the sum of every hop". Traceroute reports a round-trip time from the source to each hop; the values aren't per-hop delays and aren't added together. A high RTT at an intermediate hop is often just the router deprioritizing ICMP replies and isn't proof of a slow link. | S2 | RFC 1393 background; standard traceroute behaviour (each probe's RTT is measured from the source) | Rewrite both lines: RTT to each hop, measured from you; a spike that doesn't carry on to later hops is usually the router being slow to answer, not slow to forward. Keep the analogy. | fixed (C-005) | Lines re-read after edit; lint clean |
| PUB-001 | `styles/epub.css` callout labels | Fixed label colours measured 3.2 to 3.8:1 on dark reader themes and 3.5 to 3.6:1 on white (gold labels), below WCAG 4.5:1 for small text | S3 | Contrast calculation against white and #121212 backgrounds | Labels inherit the reader's text colour; the border carries the hue | fixed (C-003) | EPUBCheck 0/0; colour rules removed |
| PUB-002 | release flow | Build success was judged by exit code only; generated pages weren't inspected | S3 | `scripts/build.py`, `scripts/release.py` | `scripts/check_output.py` checks links, anchors, alt text, headings, ids, lang, titles; run in release flow | fixed (C-001, C-002) | 69 pages, 0 problems at baseline |
| PUB-003 | repository | No continuous integration; lint and phrasing checks ran only by hand | S4 | `.github/` had issue templates only | `.github/workflows/checks.yml` runs lint and tells on push and pull request | fixed (C-004) | Workflow file present; not run on GitHub (no push authorized) |
| PUB-004 | external links | External check returned 119 failures, all HTTP 429 from github.com on the book's own repository links; every other link answered | S4 | `raw/link-check.txt` | Treat 429 as unverified, not broken; recheck GitHub links before release | fixed (C-006) | Non-GitHub links all OK |
| PUB-005 | PDF, long tables | Found while inspecting the rebuilt PDF: a table longer than a page (the new Codex index) overprinted its overflow rows at the page foot, because Pandoc's Typst output wraps tables in non-breakable figures | S2 | Rendered page images of the index | Make figures breakable in the PDF build | fixed (C-017) | Index renders across three pages; PDF 353 pages |
| PUB-006 | PDF, Appendix B | Chart 3 heading and lead sentence fall at the foot of a page, with the table on the next | S4 | Rendered page 317 (pre-fix numbering) | Keep heading with table, or accept | open (polish) | |

## Consolidated audits

The verified findings from the four content audits are tracked in their own files, with status per ID:

| Audit | File | Findings | Fixed | No change | Deferred or open |
|---|---|---|---|---|---|
| Research, chapters 1 to 14 | `RESEARCH_AUDIT.md` (RA) | 44 | 44 | 0 | 0 |
| Research, chapters 15 to 22 and 31 to 40 | `RESEARCH_AUDIT.md` (RB) | 27 | 26 | 0 | 1 (RB-027 uncited reference entries) |
| Networking | `TECHNICAL_AUDIT.md` (TA) | 25 | 25 | 0 | 0 |
| Regulatory | `REGULATORY_AUDIT.md` (RG) | 18 | 17 | 1 | 0 (14 items on the legal review list) |
| Method, cases, field tools | `METHOD_AUDIT.md` (MC) | 78 | 71 | 2 | 5 (2 partial, 2 deferred, 1 needs author) |
| Independent review pass | `raw/review-pass.md` (RV) | 28 | 28 | 0 | 0 (RV-016's suggested extra sentence not added: Chapter 40 already covers broken agreements) |
