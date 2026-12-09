# Changelog

Versions follow a simple rule: **patch** (0.9.1) for fixes and corrections, **minor** (0.10.0) for new or substantially rewritten chapters, **major** (1.0.0) for a finished edition or a restructure. Each release on GitHub carries the PDF, EPUB, audiobook, and a matching web edition.

## 0.13.0 (unreleased)

Less repetition, same book. Chapters 8 to 30 cover the same seven sublayers three times, and every chapter used the same frame. That frame is gone; the content is unchanged.

- **No more stock sections.** "In the packet" is no longer a section; each chapter states its header field and its cross-layer failure in its own words. Show commands are named in a sentence with the question each asks, and printed in full in Appendix C.
- **Each pass says what's different.** Layer 9 and Layer 10 chapters open by saying how this layer differs from the one before, and call back to ideas already taught instead of teaching them again.
- **Shorter takeaways:** three per chapter instead of five.

## 0.12.1 (2026-12-03)

A verification release: no new chapters or features, and every correction checked through the whole publishing stack.

- **Real and invented, distinguished.** The copyright page and site footer no longer call everything fictional: the scenarios and case files are invented, while the Chapter 1 field note and the story of the subtitle change are real.
- **Chapter 31's diagnosis is falsifiable.** "Wrong if: never" is gone. The case now separates three questions (was there a real title problem, was the change a reasonable precaution, did it reach everything) and names what would weaken each.
- **Ground rule 2 rewritten:** "Peer layers talk to peer layers. Find the layer of the fault, fix from wherever you can reach, and verify the fix arrives." Updated everywhere it appears.
- **Evidence classes tightened.** E1 is empirical evidence only. Laws and standards are primary texts, the authority on what they say, not a class. E3 now reads "established in practice; empirical support varies."
- **A fuller trust test.** `show protected-interest` adds justification, lawfulness, necessity, proportionality, the right to challenge, and independent checking. Acceptance stays the starting question, not the whole test.
- **Read-along and reading settings hardened.** Quiet error messages with retry, no failures when browser storage is blocked, Previous and Next paragraph buttons for keyboard users, visible focus outlines, and saved narration positions that reset when a chapter's audio changes.
- **Release gate.** Every release now ships a manifest and SHA-256 checksums, the download page links to its own version instead of "latest", and publishing stops if any edition, file, or audio timing doesn't match.
- **References.** Twelve uncited entries moved to a Further reading section; sFlow, IPFIX, and RPKI now cited where used.

## 0.12.0 (2026-12-02)

- **Read-along (web edition).** An optional "Listen along" button on each chapter page opens the narration and highlights the paragraph being read, follows it down the page, and lets you click a paragraph to jump there. Off until you ask for it.
- **Reading settings (web edition).** An optional "Aa Reading settings" panel: Atkinson Hyperlegible, OpenDyslexic, or a plain sans-serif; larger text; wider spacing without hyphenation; bold instead of italics. Saved on your device.
- **Dyslexia-friendly PDF.** The same book in Atkinson Hyperlegible with larger text, wider spacing, ragged-right lines, and bold emphasis, following the British Dyslexia Association's style guidance.
- **Decisions held in trust.** A Rule's Purpose now names who it protects as well as the harm it prevents, and `show intent` asks whether those people could see or check what you do. Chapter 30 adds a section on decisions made for people who can't see, check, or walk away from them, with a trust test: would they accept it if they could see it?
- **When the public interest and your org's part ways** (Chapter 40): the method's order still applies, then the routes and their limits: the EU whistleblower directive, Canada's federal *Public Servants Disclosure Protection Act*, and Ontario's PHIPA s. 70, all read on primary sources. Not legal advice.
- Public bodies decide in the public trust (Chapter 15); a sixth hypothesis in Chapter 35; glossary and cheat-sheet entries.
- **The Title That Came From Layer 10.** The book's own subtitle change, traced through the stack as a worked example: the Ontario *Professional Engineers Act* and PEO's reading of it (Chapter 31), with short cross-references on jurisdiction (Chapter 24) and on verifying every artifact, not just the sources (Chapter 39). It replaces the composite placeholder field note in Chapter 1 with the author's own story. A terminology audit found the old subtitle in the license file, "engineer" in the style guide's audience and voice lines, and the old wording in the GitHub repository description, and fixed all three; and the book's own prose no longer uses "engineer" or "engineering" at all: Marcus and Priya are network specialists, Kenji a security analyst, and readers are network people. Only proper names (the statute, the regulator, the IETF), quotations, and published titles keep the word. The author's voice is gender-neutral.

## 0.11.0 (2026-12-02)

A hardening pass: accuracy, credibility, and field usability, with no new layers, chapters, or cast. AI-assisted audits, checked by the editor against the text; no human expert has reviewed this version yet. Full records in `editorial/v0.11.0/`.

- **Networking accuracy.** 25 corrections, including traceroute (each time is a round trip from you, not a per-hop delay that adds up), UDP, control plane policing, administrative distance versus longest-prefix match, GRE, LLDP and CDP, err-disable, OSPF MTU, BGP propagation, IPv6 path MTU, and two CLI examples with wrong syntax.
- **Research claims at their real strength.** 70 corrections across the people and organization chapters (stress and habit, free trait theory, MBTI, burnout, media richness, trust repair, listening, working memory, Gottman, attribution, Raven's informational power, Project Aristotle, DORA, Perlow, Conway, Brooks, and more). Author rules of thumb no longer read as measured results. Seven missing references added.
- **Evidence classes.** Chapter 2's tiers become classes E1 to E5, and every Evidence check callout carries its class.
- **Regulatory accuracy.** An agent's duty to notify a custodian under PHIPA is statutory (s. 17(4)(b)), not only contractual. PCI DSS MFA wording, Quebec's cross-border assessment, substantially similar provincial laws, Bill C-36's status, NIS2 infringement timing, and orphan citations cleaned up. A maintenance register and a list for legal review are in the editorial folder.
- **Diagnosing under uncertainty.** New `stack# show diagnosis detail`: hypotheses still standing, a working hypothesis with a confidence word, contributing factors, where you'll intervene, and what would prove you wrong. The case template is now "Diagnosis and fix." Four kinds of dysfunction (accident, structure, incentive, on purpose), tested in that order and on behavior.
- **Cases that don't all end neatly.** Chapter 41's first fix fails its verification; Chapter 44's escalation works on the second try, with the vendor's incentives and lock-in on the table; Chapter 46 ends with interim controls because the fix isn't Marcus's to fund; Chapter 48's insurer escalation is still open. Continuity errors across cases fixed.
- **Field tools.** Appendix C lists every command (six had been dropped by a generator bug) and has an index. The triage chart has a "partly" branch. The worksheet gains alternatives, confidence, Seq, Trace ID, and Chapter 38's three-column note.
- **Publishing.** EPUB callout labels now pass contrast on light and dark reader themes. Long tables break across PDF pages. A new check inspects the web edition's links, anchors, alt text, and headings, and CI runs lint, the phrasing scan, and a Codex consistency check.
- **New subtitle:** *A Field Guide to People, Politics, and Policy for Network and IT Pros*. "Engineer" is a protected title in Canada, and the author isn't one. The page and README now describe readers as network and IT pros.
  - *Clarification, 2026-12-03:* the subtitle and audience wording were changed to avoid ambiguity about regulated professional titles and the author's qualifications in Ontario, Canada. Title rules vary by province and context, and no legal finding was made about the original subtitle (see Chapter 31).
- **Length.** 123,851 to 125,321 words (+1.2%), mostly appendix tools and case revisions, after about 700 words of cuts.
- Audiobook re-rendered for every changed chapter.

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
