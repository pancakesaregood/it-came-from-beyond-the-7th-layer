# v0.13.0 Plan: Less Repetition, Same Book

**Status:** draft for the author. Nothing changed yet.
**From:** v0.12.1. **Branch when approved:** `editorial/v0.13.0-reduce-repetition`.
**Author's complaint (2026-12-07):** the reading is dense and repetitive; Layers 8, 9 and 10 are presented the same way over and over, and it drones.

## Diagnosis

The phrase "Layers 8, 9 and 10" appears only 6 times in the book, so the droning doesn't come from that phrase. It comes from the structure of chapters 8 to 30 (68,096 words, a little over half the book).

1. **Three passes over the same sublayers.** Physical to Application for people (8.1 to 8.7), again for the org (9.1 to 9.7), and again for rules (10.1 to 10.7).
2. **One template, 21 times.** Each chapter runs: What lives at this layer, The networking analogy, The theory (or framework) behind it, In the packet, Failure symptoms, Show commands, Fixes, Scenario, Key takeaways. Every chapter has exactly five takeaways (10.7 has six). The template also leaks into chapters 23, 31, 32 and 36.
3. **Stock sentences.** Measured across the book:

   | Formula | Count |
   |---|---:|
   | "8.X is about…" / "9.X is about…" as the first line of What lives at this layer | 21 chapters |
   | "At 9.2, a Directive picks up its **…**" | 12 |
   | "In header terms, …" | 15 |
   | "The most common cross-layer failure that starts here is … Chapter N covers …" | 18 |
   | Layer 10 scenarios opening "Back to [character] and …" | 6 of 7 |

4. **Networking ideas taught more than once.** The analogies are mostly different, but these are explained in full in more than one place:

   | Idea | Taught in | Keep the full version in | Elsewhere |
   |---|---|---|---|
   | Administrative distance | 8.3, 9.3, Ch 23 | 8.3 | One-line callback in 9.3; Ch 23 keeps only "longest match" |
   | Session lifecycle (handshake, keepalives, teardown) | 8.5, 10.5 | 8.5 | 10.5 keeps TLS certificates; lifecycle becomes a callback |
   | Character sets and code pages | 8.6, 9.6 | 8.6 | 9.6 says what's different about a team's code page |
   | Header vs payload | Ch 6, 8.7, 10.7, Ch 31, Ch 36 | Ch 6 | 8.7 and 10.7 cut their subsections to a paragraph; 31 and 36 use it without re-explaining |
   | Priority marking (DSCP, "everything EF") | Ch 6, 8.2, 9.4, 9.7 | Ch 6 (field) and 9.4 (EF inflation) | 8.2 and 9.7 point back |
   | Broadcast domains and storms | 8.2, 9.2, Ch 34 | 8.2 | 9.2 starts from "teams are broadcast domains" without re-teaching flooding |

5. **Sections that duplicate the appendices.** Each chapter's Show commands (about 125 words) repeats Appendix C. Key takeaways (about 105 words) often restates the chapter's own closing paragraph.

## What stays

- The three layers and seven sublayers, the numbering, chapter titles, and the order of chapters. Reordering by sublayer (8.1, 9.1 and 10.1 together) would put the near-twins side by side and make the sameness *worse*.
- Every Failure symptoms list, Fixes section, and Scenario. These are what readers come back to.
- Every `show` command. They live in full in Appendix C and the Command Codex; chapters keep the command name and one line.
- Evidence labels, citations, the six ground rules, the Halvorsen cast.

## The changes

### A. Teach once, then call back

The first pass (Layer 8) teaches each networking idea in full. On the second and third passes an idea that was already taught gets one sentence of callback ("the same administrative distance from 8.3, but the sources are roles, not people") and the words go to what's *new* at that layer. The table under Diagnosis item 4 lists the six ideas affected.

### B. Make the template flexible

| Section | Change |
|---|---|
| What lives at this layer | Drop the "8.X is about…" opener. Start with the concrete thing (a situation, a question, a list). On the 9.x and 10.x passes, lead with what changes at this layer, not a general definition again. |
| The networking analogy | Keep, minus the duplicates listed under Diagnosis item 4. Target: about 450 words on average, down from about 610. |
| The theory / framework behind it | Keep. Light trims only where it repeats the analogy. |
| In the packet | Remove as a heading. Its one useful fact (which header field this sublayer writes) moves into the opening or the analogy, phrased freshly each time. The cross-layer pointer ("Chapter 34 follows storms") stays as a sentence wherever it fits naturally, not as a fixed closing formula. |
| Failure symptoms | Keep. |
| Show commands | Replace the block with one or two lines naming the command and linking to Appendix C. Exception: a command that is the subject of the chapter keeps its worked output. |
| Fixes | Keep. Where "If it doesn't work" or "What to escalate" just restates ground rule 5 or Chapter 40, cut to a pointer. |
| Scenario | Keep. Vary the openings: no more than two Layer 10 scenarios start "Back to…". |
| Key takeaways | Two to four bullets, not a fixed five. Drop a bullet that repeats the last paragraph word for word. |

The same rules apply to the template sections in chapters 23, 31, 32 and 36.

### C. Vary the rhythm across the three passes

Not every chapter needs the same proportions. The aim is for each pass to *feel* different:

- **Layer 8 (people):** full teaching, as now.
- **Layer 9 (org):** shorter analogies (callbacks), more weight on Who owns this layer and What to escalate.
- **Layer 10 (rules):** shortest analogies; the framework and the scenario do the work. These chapters already lean on a running case, so the openings can go straight into it.

### D. Part openers say the difference once

The Layer 9 and Layer 10 part pages (and the bridge chapters 15 and 23) each get a short paragraph telling the reader what will be different on this pass and what they can skip-read, so the reader isn't left to notice the repetition on their own.

## Targets

| Measure | Now | Target |
|---|---:|---:|
| Words, chapters 8 to 30 | 68,096 | 55,000 to 58,000 (cut 15 to 20%) |
| Whole book | 127,269 | about 115,000 |
| "In header terms" / "most common cross-layer failure" / "picks up its" | 15 / 18 / 12 | 5 or fewer each |
| Chapters with exactly five takeaways | 20 | No fixed count |
| Ideas taught in full more than once | 6 | 0 |

No content is removed from the book as a whole: anything cut from a chapter either already exists in full elsewhere (Chapter 6, Appendix C, the Codex, an earlier sublayer) or is a restatement.

## Method

1. **Pilot.** Rewrite one sublayer triple, Session (8.5, 9.5, 10.5), because it has the clearest duplicate (the session lifecycle). The author reads the three before and after. **Gate: the author approves the feel before anything else is touched.**
2. **Layer 9 and Layer 10 passes** (14 chapters), since that's where the repetition piles up. Then a light pass on Layer 8 (openers, In the packet, Show commands, takeaways).
3. **Template leaks** in chapters 23, 31, 32 and 36; part openers and bridge paragraphs.
4. **Cross-references.** Every "see 8.3" or "Chapter 34 covers" still points at something that exists; the index and the Codex still build.
5. **Records:** `CHANGE_REGISTER.md` with before and after word counts per chapter, and the formula counts re-measured.

## Gates (each batch)

- `scripts/lint.py` passes (dashes, double hyphens, prompts, no "engineer" or "engineering" in prose, gender-neutral author voice).
- `scripts/tells.py`: no new categories.
- The Codex regenerates and CI's Codex check passes; Appendix C is unchanged except where a chapter's own command moves into it.
- `scripts/check_output.py`: 0 problems (links, anchors).
- EPUBCheck 0 errors; both PDFs build.
- Read-along alignment re-run: matched segments stay at 99% or better.

## Effect on the other editions

- **Audiobook:** every rewritten chapter is re-rendered (expect 25 to 30 of the 51 narrated files) and the M4B repackaged. Shorter chapters mean roughly 1.5 fewer hours of audio. The release script re-renders only chapters whose text changed.
- **Read-along:** timings regenerate with the audio; each chapter's revision id changes, so saved positions in old chapters reset cleanly (built in v0.12.1).
- **Page count:** about 350 pages drops to about 315. The landing page's "about 350 pages" and "About 14 hours" need updating.

## Out of scope

No new chapters, layers, sublayers, commands or cases. No change to the framework itself, the evidence classes, or the cast. Reordering chapters is rejected for the reason under "What stays".

## Risks

- **Losing the lookup value.** Readers who jump straight to 10.5 won't get the session lifecycle in full. Mitigation: each callback names where the full version is, with a link in the web edition and EPUB.
- **Uneven chapters.** That's intended, within limits: no chapter in the three passes under about 2,000 words or over about 3,800.
- **Voice drift** from heavy rewriting. Mitigation: trim and restructure rather than rewrite wholesale; the pilot gate catches it early.

## Release

v0.13.0, a minor version, because the reading experience changes noticeably even though the content doesn't. No merge, tag or release without the author's authorization.
