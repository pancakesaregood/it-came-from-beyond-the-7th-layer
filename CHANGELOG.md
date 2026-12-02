# Changelog

Versions follow a simple rule: **patch** (0.9.1) for fixes and corrections, **minor** (0.10.0) for new or substantially rewritten chapters, **major** (1.0.0) for a finished edition or a restructure. Each release on GitHub carries the PDF, EPUB, audiobook, and a matching web edition.

## 0.10.0 (2026-12-02)

Changes from the first reader review: too much theory up front, no plan for when a fix fails, and a chapter that lost its networking voice.

- **Lighter Chapter 6.** The header now starts with six core fields (Src, Dst, Via, Type, DSCP, Checksum, around the Payload). The other five arrive where they're first used: Seq and Flags in 9.4 (Chapter 19), Cache TTL in 9.5 (Chapter 20), Hop limit and Trace ID in Chapter 33. The full header lives in Appendix D, with a table of where each field is introduced.
- **"If it doesn't work" fallbacks** in the Fixes of every Layer 8 chapter (8.1 to 8.7), with scripts: what to do when someone ignores your recovery timer (8.2), how to write your own session ticket after a conversation ends in a RST (8.5), when a trust repair won't take (8.3), when nobody ACKs (8.4), and when no design serves both sides (8.7).
- **8.7 Fixes recast in network terms.** "Design before you choose" (two applications, one port), "Query the authoritative source," and "Let them announce the route," with Fisher and Ury still credited.
- Audiobook re-rendered for every changed chapter.

## 0.9.0 (2026-12-02), public preview

First public release.

- 49 chapters in seven parts, plus six appendices: about 122,000 words.
- PDF, EPUB (validated with EPUBCheck 5.4.0, no errors), read-online web edition, and a 15.4-hour audiobook (M4B with chapter markers, plus per-chapter MP3s) narrated by a synthetic voice.
- Licensed CC BY-NC-SA 4.0: free to read, share, and adapt; not for sale.

Known gaps, to be closed before 1.0:

- The Chapter 1 field note is a composite placeholder, not the author's own story.
- One citation is unconfirmed: the page range for Raven (1965), marked in `references.md`.
- Regulatory snapshots are as of late 2026 (HIPAA Security Rule update, NIS2 transposition) and need a recheck before 1.0.
