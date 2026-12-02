# Roadmap: Deferred and Future Work

Items raised during the v0.11.0 revision that are out of scope for it. Each one has a reason for deferral. Nothing here is committed to; the author decides.

## Before 1.0 (blocking a 1.0 decision)

| Item | Why it matters | Why deferred | Owner |
|---|---|---|---|
| Field validation study | The framework's usefulness and reliability are untested | Needs participants, an expert panel, and (if published) ethics review; see `FIELD_VALIDATION_PROTOCOL.md` | Author, ideally with an academic or professional partner |
| Human reviews | AI-assisted audits can't stand in for practitioners, lawyers, or psychologists | Requires recruiting reviewers; see `REVIEWER_PACKAGE/` | Author |
| Legal review of regulatory passages | The book describes statutes and standards in several jurisdictions | Needs a qualified lawyer; items listed in `REGULATORY_AUDIT.md` | Author |
| Chapter 1 field note | Still a composite placeholder, not the author's own story | Only the author can write it | Author |
| Raven (1965) page range | Last unconfirmed citation | Needs a library copy of the source | Author |
| Regulatory recheck | Snapshots dated late 2026 | Scheduled in the maintenance register | Author |
| Audiobook resync | Narration must match the revised text | Regenerate only after editorial checks pass; see `RELEASE_READINESS.md` | Author (local pipeline) |

## Future milestones (not 1.0 blockers)

| Item | Notes |
|---|---|
| Field manual edition | A short, standalone print and PDF edition of the Survival Kit, Escape Routes, Command Codex, and Field Kit. v0.11.0 only checks these appendices for consistency; a separate edition is a new product and needs its own design pass. |
| Standalone appendix downloads | The build makes one PDF and one EPUB. Splitting out appendix PDFs needs build pipeline work (a second Typst target). Worth doing alongside the field manual. |
| Printable capture worksheet | Appendix E as a fillable PDF form. |
| Instructor or team-workshop guide | Exercises and discussion prompts. Only after field validation, so it doesn't teach an unvalidated method as settled. |
| Translations, including French | Canadian audience; wait for a stable 1.0 text. |

## Considered and declined for now

| Item | Reason |
|---|---|
| New layers or sublayers | The 8/9/10 architecture and 21 sublayers are fixed by the directive |
| Interactive diagnostic tool or app | New product; would imply precision the method doesn't have |
| Courses, certification, community platform | Out of scope; would imply validation that doesn't exist |
| Site redesign | No accessibility or usability problem found that needs one |
