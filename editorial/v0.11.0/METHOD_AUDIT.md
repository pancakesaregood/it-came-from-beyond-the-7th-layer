# Method, Cases, and Field Tools Audit

**Pass:** AI-assisted developmental review (raw output in `raw/method-cases.md`, 78 findings, with the proposed `show diagnosis detail` command and the case table). Checked by the editor against the manuscript; quotes were re-verified before each edit because files changed during the pass.

## What changed

- **Diagnostic vocabulary.** The method now separates observation, hypotheses still standing, working hypothesis with a confidence word (low, medium, high), contributing factors, intervention point, and a "wrong if" test. It lives in Chapter 35 (`stack# show diagnosis detail`), the case template (Chapter 38, renamed "Diagnosis and fix"), and the worksheet (Appendix E, section 6). No numeric precision: confidence is a word.
- **Single-cause language** softened where readers copy it: Chapter 4, Chapter 1's promise, method step 5, Chapter 39's "change one thing," Chapter 49's conclusions.
- **Adversarial dysfunction.** Four kinds of dysfunction (accident, structure, incentive, on purpose), tested in that order and on behavior, never on motive (Chapter 35). A fifth hypothesis in Chapter 35's list. Bad-faith counterparts and protecting yourself before escalating (Chapter 40). Deliberate tunnels (Chapter 34). Misconduct is a report, not a character diagnosis (Appendix A). Appendix E no longer tells readers not to document misconduct.
- **Cases.** Four cases now end differently: 41 (two faults, first verification fails), 44 (incentives, conflict of interest, lock-in, escalation succeeds on the second try), 46 (right diagnosis, no authority, interim controls with a date), 48 (insurer escalation still open). 45 stays partly open; 47 stays the clean showcase. The eight cases now teach eight lessons with four kinds of ending.
- **Continuity.** Log retention, reopen-rate history, Northway site and team counts, the on-call pilot, Hop limit placement, frame years, the billing-data segment, Owen's role, and Dana's year-one remit.
- **Field tools.** The Codex is complete (100 blocks) and has an index; the triage chart has a "partly" branch; verification sits before "Held?"; the worksheet has alternatives, Seq and Trace ID, and the three-column observation table.

## Status

| ID | Sev | Status |
|---|---|---|
| MC-001 | S2 | fixed (C-012/C-013) |
| MC-002 | S3 | fixed in v0.12.1 (author authorized changing the rule): "Find the layer of the fault, fix from wherever you can reach, and verify the fix arrives", consistent across chapters, appendices, flowcharts, and style guide (editorial/v0.12.1, I-08) |
| MC-003 | S3 | fixed (C-012/C-013) |
| MC-004 | S2 | fixed (C-012/C-013) |
| MC-005 | S3 | fixed (C-012/C-013) |
| MC-006 | S2 | fixed (C-012/C-013) |
| MC-007 | S4 | fixed (C-012/C-013) |
| MC-008 | S2 | fixed (C-012/C-013) |
| MC-009 | S3 | fixed (C-012/C-013) |
| MC-010 | S4 | fixed (C-012/C-013) |
| MC-011 | S2 | fixed (C-012/C-013) |
| MC-012 | S3 | fixed (C-012/C-013) |
| MC-013 | S3 | fixed (C-012/C-013) |
| MC-014 | S3 | fixed (C-012/C-013) |
| MC-015 | S3 | fixed (C-012/C-013) |
| MC-016 | S4 | fixed (C-012/C-013) |
| MC-017 | S3 | fixed (C-012/C-013) |
| MC-018 | S3 | fixed (C-011, as RB-021) |
| MC-019 | S4 | fixed (C-012/C-013) |
| MC-020 | S3 | fixed (C-012/C-013) |
| MC-021 | S3 | fixed (C-012/C-013) |
| MC-022 | S2 | fixed (C-012/C-013) |
| MC-023 | S3 | fixed (C-012/C-013) |
| MC-024 | S2 | fixed (C-012/C-013) |
| MC-025 | S4 | fixed (C-012/C-013) |
| MC-026 | S2 | fixed (C-013): 41 fails its first verification; 46 and 48 end partial and open |
| MC-027 | S2 | fixed (C-012/C-013) |
| MC-028 | S2 | fixed (C-012/C-013) |
| MC-029 | S2 | fixed (C-012/C-013) |
| MC-030 | S3 | fixed (C-012/C-013) |
| MC-031 | S3 | fixed (C-012/C-013) |
| MC-032 | S4 | fixed (C-012/C-013) |
| MC-033 | S2 | fixed (C-012/C-013) |
| MC-034 | S3 | fixed (C-012/C-013) |
| MC-035 | S2 | fixed (C-012/C-013) |
| MC-036 | S3 | fixed (C-012/C-013) |
| MC-037 | S3 | fixed (C-012/C-013) |
| MC-038 | S4 | fixed (C-012/C-013) |
| MC-039 | S4 | fixed (C-012/C-013) |
| MC-040 | S2 | fixed (C-012/C-013) |
| MC-041 | S3 | fixed (C-012/C-013) |
| MC-042 | S4 | fixed (C-012/C-013) |
| MC-043 | S3 | fixed (C-012/C-013) |
| MC-044 | S4 | fixed (C-012/C-013) |
| MC-045 | S3 | fixed (C-012/C-013) |
| MC-046 | S4 | no change: Chapter 47 stays the one clean showcase, by design |
| MC-047 | S2 | fixed (C-012/C-013) |
| MC-048 | S2 | fixed (C-012/C-013) |
| MC-049 | S3 | fixed (C-012/C-013) |
| MC-050 | S4 | fixed (C-012/C-013) |
| MC-051 | S3 | fixed (C-012/C-013) |
| MC-052 | S3 | fixed (C-012/C-013) |
| MC-053 | S4 | fixed (C-012/C-013) |
| MC-054 | S4 | fixed (C-012/C-013) |
| MC-055 | S3 | fixed (C-012/C-013) |
| MC-056 | S4 | fixed (C-012/C-013) |
| MC-057 | S3 | fixed (C-012/C-013) |
| MC-058 | S3 | fixed (C-012/C-013) |
| MC-059 | S4 | fixed (C-012/C-013) |
| MC-060 | S4 | deferred: optional argument-stripping in the Codex key; no duplicate occurs today |
| MC-061 | S3 | fixed (C-014) |
| MC-062 | S2 | fixed (C-008, C-014) |
| MC-063 | S2 | fixed (C-008, C-018) |
| MC-064 | S2 | fixed (C-008) |
| MC-065 | S3 | partial: Chapter 35's block is now the complete version and is what the Codex prints; Chapters 1 and 4 keep shorter versions on purpose, as the method builds |
| MC-066 | S4 | deferred (S4): repeated commands with different questions; Codex keeps the fullest |
| MC-067 | S3 | fixed (C-014) |
| MC-068 | S3 | fixed (C-012/C-013) |
| MC-069 | S3 | fixed (C-012/C-013) |
| MC-070 | S2 | fixed (C-012/C-013) |
| MC-071 | S4 | fixed (C-012/C-013) |
| MC-072 | S4 | fixed (C-012/C-013) |
| MC-073 | S3 | partial: "Layer hypothesis" and "Seq and Trace ID" added; other terms deferred to keep the glossary from growing |
| MC-074 | S2 | fixed (C-010, as RG-012) |
| MC-075 | S3 | fixed (C-012/C-013) |
| MC-076 | S3 | fixed (C-012/C-013) |
| MC-077 | S3 | fixed (C-010, as RG-015) |
| MC-078 | S4 | no change: Chapter 18 still explains null routes |
