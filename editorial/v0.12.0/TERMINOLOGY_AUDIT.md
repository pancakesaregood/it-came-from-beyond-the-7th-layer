# Terminology Regression Audit: "engineer"

**Date:** 2026-12-02. **Trigger:** the subtitle change in commit `d73d1d0` ("A Network Engineer's Guide" to "A Field Guide to People, Politics, and Policy for Network and IT Pros"). The author is a network analyst in Ontario, where "engineer" is a regulated title. **Method:** `git grep -i engineer` across every tracked file, plus the live web page, the GitHub repository metadata, and the release list. Each use classified by hand.

## What actually happened (repository evidence)

| Item | Evidence |
|---|---|
| Original subtitle | *A Network Engineer's Guide to People, Politics, and Policy* (decided 2026-12-01, `outline.md`; shipped in v0.9.0 and v0.10.0) |
| Revised subtitle | *A Field Guide to People, Politics, and Policy for Network and IT Pros* |
| Author's stated reason | The author's title is network analyst, not engineer, which is a protected title in Canada (author, 2026-12-02); recorded in the commit message and CHANGELOG |
| Scope of the commit | 8 files, 13 lines in, 12 out: `cover/cover.typ`, `front/00-front.md`, `metadata.yaml`, `site/index.html`, `README.md`, `CONTRIBUTING.md`, `scripts/audiobook/prep.py`, `CHANGELOG.md`. No chapter text changed |
| Generated artifacts | Cover PNG and SVG, PDF title page and metadata, EPUB metadata, web page (republished 2026-12-02), audiobook opening and closing credits (re-rendered in the v0.11.0 release run) |
| Cover layout | Subtitle reduced from 13.5 pt to 12 pt to fit |

What the book's Chapter 31 account adds is the layer mapping and the diagnosis block. Those are a reconstruction through the framework for teaching, not a record of a formal process at the time; the decision itself took minutes.

## Missed by the original commit (found by this audit)

| Location | Problem | Action |
|---|---|---|
| `LICENSE.md` | Still carried the old subtitle | Fixed |
| `style-guide.md` section 1 and 2 | Audience "Network engineers"; voice "A senior engineer explaining something over lunch" | Fixed ("network pros", "senior network pro"); new rule on the word added |
| `outline.md` | Records the 2026-12-01 title decision | Kept as history, annotated with the change |
| GitHub repository description | "A free book for network engineers: ..." | Fixed 2026-12-02 with the author's OK: "A free book for network and IT pros: ..." |
| Tag `v0.11.0` source archive | Tagged before the subtitle commit | Left as is: rewriting a published tag would break downloads. Documented |
| Releases v0.9.0 and v0.10.0 | Old subtitle in their PDF, EPUB, and audiobook | Left as historical; superseded by v0.11.0, published 2026-12-02 (its PDF title page checked: new subtitle) |

## Remaining uses in the chapters (about 160 (`git grep -i -o engineer -- chapters` gives 165 occurrences on 136 lines), including the new Chapter 24, 31, and 39 text)

| Class | Count (approx.) | Examples | Decision |
|---|---:|---|---|
| Characters' and other people's job titles | 117 | Marcus (senior network engineer), Kenji (security engineer), Ray (account engineer), "Corvid's engineers" | Appropriate: someone else's title in a fictional workplace, as the industry uses it |
| Descriptions of the occupation and readers | 20 | "Every network engineer knows...", "experienced engineers know" | Appropriate: describes a job, not the author. New text prefers "network people" |
| Field and discipline names | 10 | site reliability engineering, "engineering organizations" (Allen), "reasonable engineering decisions" | Appropriate |
| Researchers' own terms | 5 | Schein's operator, engineering, and executive cultures; Perlow's software engineers | Appropriate: factual description of the research |
| The regulatory case itself | 4 | Chapters 1, 24, 31, 39 | Appropriate: the subject of the passage |
| Narrator-inclusive generalizations | 5 | 01:76 "Every engineer has opened a diagram", 35:78 "part of being a good engineer", 36:5, 39:7, 49:61 | **Ambiguous: author review.** They assume the reader is an engineer; harmless legally, but out of step with the new audience wording |
| Author or project describing itself as engineering | 0 remaining | | Corrected |

## Open questions for the author

1. ~~Approve changing the GitHub repository description.~~ Approved and changed 2026-12-02.
2. The five narrator-inclusive lines: keep, or change to "network person"/"good tech"?
3. ~~Confirm the book should say the author is in Ontario.~~ Confirmed by the author 2026-12-02; Chapters 1 and 31 keep it.
4. The cast's "network engineer" titles at a fictional company that also operates in Ontario: PEO's position would object to unlicensed staff holding such titles in Ontario. The book doesn't say whether Marcus or Priya are licensed, and the titles reflect common industry usage. Keep as is, or retitle (for example "network specialist") and say why in Chapter 31?
5. Legal applicability of the old subtitle stays undetermined; the book says so. A lawyer could settle it if it ever matters.

## Follow-up: author decision to remove the word (2026-12-02)

The author asked for every "engineer" and "engineering" in the book's own prose to go, in plain words, and for the author's voice to be gender-neutral. Done line by line (129 lines changed), not by search-and-replace:

| Before | After |
|---|---|
| Marcus, Priya: (senior) network engineer | (senior) network specialist |
| Kenji: security engineer | security analyst |
| Ana and others: systems engineer | sysadmin |
| Ray: account engineer; Corvid's sales engineer | account tech; presales tech |
| "every network engineer knows", "network engineers" | "every network person", "network people" |
| generic "the engineers", "an engineer" on teams | "the techs", "a tech" |
| Perlow's software engineers; Schein's engineering culture | software developers; designers |
| site reliability engineering practice; engineering organizations (Allen) | site reliability practice; R&D organizations |
| "I'm a network guy" (Ch 1), "Written by a network guy" (style guide) | "network person" |

Kept, because they're other people's words: the *Professional Engineers Act* and Professional Engineers Ontario, the old subtitle and old wording quoted in the Chapter 31 and 39 case, and published titles in `references.md` (for example the Internet Engineering Task Force on RFCs). Characters keep their own pronouns; only the author's voice was made neutral. This resolves open questions 2 and 4 above. The built web edition was scanned afterward: every remaining use is one of those exceptions.
