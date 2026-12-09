# Style Guide: The Combined Book

This is the running config for the one-volume book built from the four *Troubleshooting* books. It merges their four style guides. Where this file and a source book's guide disagree, this file wins.

## 1. Who we're writing for

Network pros (whatever their job title says), sysadmins, helpdesk techs, and IT managers. They think in packets, stacks, and change windows, they know OSI and TCP/IP cold, and they have a finely tuned detector for fluff. They've never read a psychology paper, an org theory textbook, or a regulation, and don't want to start. They want something they can use in tomorrow's incident bridge, change review, or audit meeting.

## 2. Voice

Written by a network person, for network people. A senior network pro explaining something over lunch to someone sharp but frustrated.

- **Casual and direct.** Short sentences and fragments are fine. Get to the point.
- **First person singular** for the author ("I've watched this happen on a dozen bridges"). **Second person** for the reader.
- **Contractions always.** Uncontracted forms only for emphasis.
- **Funny, but the joke has to carry weight.** One good joke per section beats five okay ones.
- **Confident about networking, humble about everything else.** The author isn't a psychologist, an org theorist, or a lawyer, and says so when it matters.
- **Banned in the narrator's voice:** "journey," "unlock your potential," "show up as your best self," "hold space," "lean in," "empower," "on a deeper level," "synergy," "alignment" (unless mocking it), "circle back," "move the needle," "leverage" as a verb, "best-in-class," "holistic," "robust compliance posture," "peace of mind," "red tape," "bureaucracy," "overreach," "box-ticking," "burden," "difficult person." Characters can say them.

### Fair to every end of every link

Each source book had a flip, and the combined book keeps all four:

- **You're Layer 8 too.** Every model and fix applies to the reader first.
- **The org isn't "them."** Managers and techs both work inside the same structure, each with constraints the other can't see.
- **Your org is a Layer 10 actor too.** A lot of what feels like "the regulator" is your own org's reading of the regulator.
- **You're a hop.** Every reader wraps and unwraps PDUs for someone else.

Humor targets protocols, headers, processes, situations, and the author's own mistakes. Never a person, role, profession, team, org, regulator, government, or party. Compliance, security, privacy, legal, procurement, and auditors are **allies with constraints**.

### The words "engineer" and "engineering" (since v0.12.0)

Don't use them in the book's own prose (author decision, 2026-12-02). "Engineer" is restricted in Ontario: without a license you can't use it in a way that suggests you may practice professional engineering (*Professional Engineers Act*, s. 40(2)(a.1), (b)), and Professional Engineers Ontario reads that broadly. The author isn't licensed, and the book is for "network and IT pros." Use plain words that fit the sentence: network person or people, tech, sysadmin, network specialist, security analyst, designer, developer. The cast: Marcus and Priya are network specialists, Kenji a security analyst, Ana a sysadmin, Ray an account tech at Corvid.

The only exceptions are other people's words: proper names (the *Professional Engineers Act*, Professional Engineers Ontario), quotations and the old subtitle quoted in Chapter 31's case, and published titles in `references.md`. Decide each use by hand; Chapter 31 explains why a search-and-replace isn't enough.

## 3. Hard rules

These are lint rules. `scripts/lint.py` and the consistency pass check every one.

1. **No em-dashes. Anywhere.** No en-dashes as dashes or in ranges, no prose double hyphens. Use a period, comma, colon, parentheses, or "to." CLI and diagram syntax are exempt.
2. **No invented sources.** Every study, author, statistic, law, section, standard, and RFC must be real and in `references.md`. If unsure, tag `[VERIFY]` and keep going. Never "fix" an unsure citation by making it more specific.
3. **No diagnosing people or real orgs.** No clinical labels on characters, no personality types asserted as fact, no real company called "toxic" or "dysfunctional."
4. **Not clinical advice, not legal advice, politically neutral.** See section 8.
5. **Date-stamp regulatory claims.** Anything about what a rule currently requires, its status, or a deadline gets an "as of" marker.
6. **Every analogy teaches.** See section 4.
7. **One book.** No "Book 1," "Book 2," "the earlier books," "the series," or italic source-book titles in the text. Cross-references point to chapters and sublayers (section 6).
8. **Layer numbers, PDU names, data types, and header fields are always written the same way.** See section 6.

## 4. Analogy rules

- **State the mapping explicitly.** A reader should be able to draw it on a whiteboard.
- **The analogy must predict something.** Each one ends in, or leads to, a "What this predicts" that tells the reader what to check or do.
- **One primary analogy per section, at most one secondary.** When condensing source chapters, keep the analogy that predicts the most and cut the rest.
- **Use real protocol behavior, precisely.** Hop count vs timer, DSCP vs IP precedence, NAT vs PAT. Cite the RFC when the behavior matters to the point.
- **Rate weak fits openly.** If a mapping is only OK or forced, say what the weakness is in the same section.
- **Every sublayer chapter and every Part V chapter has a "Where the analogy breaks" callout.** The universal break: every hop in this stack rewrites the payload, and routers don't.
- **Reuse with a scale shift.** Some analogies recur across layers (routing tables, administrative distance, NAT, broadcast storms, regulatory domains). The first use owns the full explanation. Later uses point back to it in one clause and say what changes at the new scale.
- **Programming analogies are allowed, labeled.** Types, null, schemas, and trace IDs get a one-sentence introduction for readers who don't code.

## 5. Core concepts (keep consistent)

### The ground rules

Introduced in Chapter 4, used everywhere:

1. Every conflict is between at least two stacks.
2. Peer layers talk to peer layers. Find the layer of the fault, fix from wherever you can reach, and verify the fix arrives.
3. Lower layers gate upper layers. Find the lowest broken sublayer first.
4. Everything surfaces at Layer 8. Layer 9 and 10 problems wear Layer 8 costumes.
5. Check your own hop first.
6. Diagnose configuration, never character.

### The swap test

If you swapped the people and the conflict would carry on, it isn't a Layer 8 problem. Chapter 15 adds the recurrence and spread tests.

### The direction of encapsulation

The Rule is the innermost payload. Layer 9 wraps it into a Directive. Layer 8 wraps that into a Message. Only the Message touches the wire between two people. Down the stack is 10 to 9 to 8, and "outer header" always means the Layer 8 header. Inside each layer, a PDU passes through the sublayers top-down on send (x.7 to x.1) and bottom-up on receive.

### Encapsulation, decapsulation, upstream

Three different directions, never mixed up: **encapsulation** is the sender's side, adding headers on the way down. **Decapsulation** is the receiver's side, stripping headers to reach the payload. **Upstream** is signals climbing from 8 to 9 to 10 (punts, telemetry, route advertisements), which works like a control plane, not encapsulation in reverse.

### Who owns the layer

At Layers 9 and 10, every sublayer chapter names its usual owners, so readers know where to escalate. Fixes come in two tiers: **what you can do** and **what to escalate**. Layer 10 chapters add **who to bring in**.

### Your compliance team is your upstream provider

At Layer 10, the far end is usually an institution you'll never talk to. You learn its routes through your own compliance, privacy, legal, and security teams, so that peering relationship is the one to invest in.

### Two clocks

Every rule has two clocks: when the rule takes effect, and when your org actually changes. Always ask which one someone means.

## 6. Terminology and formatting

### Layer and sublayer names

| Write this | Not this |
|---|---|
| Layer 8, Layer 9, Layer 10 | layer 8, L8 (in prose), Layer Eight |
| 9.3 or Layer 9.3 | L9.3, 9-3, layer 9.3, Sublayer 3 |
| 9.3 Network (when naming it) | 9.3 (Network), the network sublayer |
| Layers 8 to 10 | Layers 8-10, or any dash between numbers |
| sublayer | sub-layer, sub layer |
| org chart, postmortem | org-chart, post-mortem |

Short forms like `L9.3` are allowed in tables, diagrams, captures, and show-command output.

**Locked sublayer names:**

| | Layer 8: the person | Layer 9: the organization | Layer 10: the environment |
|---|---|---|---|
| .1 | Physical (body state and medium) | Physical: capacity and placement | Physical: location and jurisdiction |
| .2 | Data Link (emotional regulation) | Data Link: boundaries and handoffs | Data Link: legal roles and boundaries |
| .3 | Network (trust, reputation, routing) | Network: power and influence | Network: institutions and stakeholders |
| .4 | Transport (reliable delivery of meaning) | Transport: channels and escalation paths | Transport: how rules are made and delivered |
| .5 | Session (hard conversations) | Session: governance and decision rights | Session: the assurance lifecycle |
| .6 | Presentation (encoding, decoding, bias) | Presentation: culture and interpretation | Presentation: interpretation and culture |
| .7 | Application (needs, interests, values) | Application: strategy, metrics, and incentives | Application: intent and public interest |
| Cross-cutting | the device profile | the org profile | the rule-source table |

Never "Layer 8.0," "9.0," or "10.0" for the cross-cutting tools.

### PDUs, data types, header fields

- **PDUs:** Rule (Layer 10), Directive (Layer 9), Message (Layer 8). Capitalized only when they mean the PDU. An EU directive (the legal instrument) is always "EU directive," lowercase.
- **Sublayer data types**, capitalized as names when used as data types:
  - Layer 10: Purpose (10.7: the harm to prevent, and who it protects), Prevailing reading (10.6), Criterion (10.5), Instrument (10.4), Claim (10.3), Obligation (10.2), Applicability (10.1).
  - Layer 9: Objective (9.7), House reading (9.6), Decision (9.5), Notice (9.4), Mandate (9.3, a routing attribute), Assignment (9.2), Allocation (9.1).
  - Layer 8: Interest (8.7), Reading (8.6), Conversation (8.5), Utterance (8.4), Bid (8.3), Affect (8.2), Signal (8.1).
- **Never call human data by an OSI PDU name.** No "frames," "packets," or "segments" for people's data. Inside a capture, **frame** means a numbered event, as in Wireshark; say so once in Chapter 38.
- **Header fields,** in this order and with this capitalization: Src, Dst, Via, Type, DSCP, Hop limit, Flags, Cache TTL, Checksum, Payload, plus Seq and Trace ID. "Hop limit" for hop counts and "Cache TTL" for time-based expiry, never bare "TTL" (except for the real IPv4 field or DNS). DSCP is always split into **stated** and **resourced** priority. Checksums are always **hop-by-hop** or **end-to-end**.
- **Reading family:** Reading (8.6), House reading (9.6), Prevailing reading (10.6).

### Cross-references

- Point to a sublayer and chapter: "8.3 (Chapter 10)," or a chapter alone: "Chapter 33." Use the chapter number on first mention per chapter; after that, the sublayer number alone is fine.
- Every cross-reference carries a one-clause reminder of the idea, so a reader who skipped that chapter can still follow: "This is flooding, the point where someone's too overwhelmed to take in anything new (8.2, Chapter 9)."
- Never point to a source book.

### Other house terms

- **show command** (lowercase, two words).
- Conway's Law, Goodhart's Law (capital L). Attribute "when a measure becomes a target" to Strathern's restatement.
- Big Five trait names capitalized as traits. Thomas-Kilmann modes lowercase. Westrum types lowercase. French and Raven bases lowercase.
- **psychological safety** (lowercase), used Edmondson's way.
- RACI and CAB spelled out once per chapter.
- **decapsulate** (not "de-encapsulate"). **upstream** for signals going up; **downstream** for Rules and Directives coming down. **punt**, **telemetry**, **route advertisement** for the three upstream mechanisms.
- Regulatory terms (statute, regulation, guidance, standard, framework, certification, attestation, control, compensating control, exception, data residency, data sovereignty, data localization, controller and processor, custodian and agent, covered entity and business associate) are used precisely and defined on first use per chapter. Roles across jurisdictions are *similar*, never "the same."
- "Coworker," "teammate," "team," "leadership." Avoid "difficult person," and "silo" as a noun.

## 7. Recurring elements and Markdown conventions

Everything must compile cleanly with pandoc to PDF and EPUB.

### Headings

- `#` chapter title only, once per file. Part dividers are generated by the build.
- **Chapter titles are B-movie titles** (the book is *It Came From Beyond the 7th Layer*). Sublayer chapters keep the sublayer prefix ("8.3 Network: Revenge of the Routing Table"); cases start with "Case File:"; appendices keep their letter. The line right after the title is the plain descriptive subtitle in italics (`*Trust, Reputation, and Routing*`). Titles and subtitles are in title case; part titles live in `scripts/build.py` and chapter titles in `scripts/retitle.py`.
- **The monster is never a person.** Titles can make a monster out of a conflict, a config, a metric, a process, a rule, or a storm. Never out of a coworker, a manager, a team, or a profession. This is the "nobody is the villain" rule in costume.
- The B-movie voice stops at the titles. Chapter prose keeps the voice in section 1.
- `##` major sections, `###` subsections, nothing deeper than `####`.
- Sentence case, except proper nouns, layer names, PDU names, and names of laws.

### Sublayer chapter template (Parts II to IV)

The sections below are what readers look things up by. They are a checklist, not a script: the book covers the same seven sublayers three times, and identical framing in all 21 chapters reads as a drone (v0.13.0). Vary the wording, let each chapter's proportions follow its material, and on the second and third passes lead with what's different at this layer.

1. Opening hook (no heading, 150 to 300 words). Don't end it with "That's 9.3." or open the next section with "9.3 is about…".
2. `## What lives at this layer`. The sublayer's PDU and the header field it writes go here or in the analogy, in a sentence written for this chapter (no stock "picks up its…" or "In header terms" phrasing).
3. `## Who owns this layer` (Layers 9 and 10 only)
4. `## The networking analogy` (one primary, at most one secondary, each with "What this predicts"). Teach a networking idea in full once, on its first appearance; later chapters call back to it in a sentence ("the three-way handshake from 8.5") and spend the words on what's new.
5. `## The theory behind it` (Layer 10: `## The framework behind it`), with an Evidence check
6. `## Failure symptoms` (table: symptom, likely fault, network equivalent). After the table, where it fits: the cross-layer failure that starts here, with a pointer to Part V; and one sentence naming the chapter's two or three show commands, each with its key question, pointing to Appendix C. The full command blocks live in `commands/<chapter file>.md`, which `scripts/make_show_commands.py` reads.
7. `## Fixes`. Layer 8: subsections by situation. Layer 9: `### What you can do`, `### What to escalate`. Layer 10: adds `### Who to bring in`.
8. `## Scenario`, with the wrong first guess, the actual fault, the fix, and verification. When the scenario picks up the chapter's opening story, reorient the reader in a sentence of story, not "Back to…".
9. Callouts: "Where the analogy breaks" (required), "Swap test" (Layers 9 and 10), "Above your pay grade" (where relevant), "Not legal advice" (where a chapter discusses a specific law)
10. `## Key takeaways` (2 to 4 bullets; no fixed count, and no bullet that repeats the chapter's last paragraph)

### Part V chapters

Several short transit topics per chapter, each with the networking behavior, the cross-layer version, symptoms, and a fix. One "Where the analogy breaks" callout per chapter.

### Cases (Part VII)

Book 4's capture format: opening, capture summary (frame list: No., Time, Layer, Src, Dst, Type, Info), frame details (three to five frames, field by field, with Wireshark-style brackets for bad fields), expert info (Error, Warning, Note), follow stream (prose), root cause and fix, and a stack trace table (Frame, Layer, Field, Fault, Fix). Each case also states the wrong first guess and the method used.

### Show commands

CLI blocks. The command names what's being checked. Lines starting with `!` are the questions.

- **Prompts:** `layer8#`, `layer9#`, `layer10#` for commands that belong to one layer. `stack#` for commands that cross layers.
- **Verbs:** `show`, `debug` (use sparingly), `ping` (a low-stakes check-in), `traceroute` (following something back to its source), `monitor` (an ongoing capture), `copy` (saving an agreement), `clear` (a reset), `test` (a deliberate check, as in `test swap`), `diff` (comparing documented with actual), `decap` (strip one layer's header), `decode-as` (re-read a payload as another type). Real commands readers know (`show ip nat translations`, `show storm-control`, `show qos`) are also fine.
- Keep each layer's commands stable. Appendix C collects them all.
- **Where the blocks live:** Parts I and V to VI print their blocks in the chapter. Sublayer chapters (8.1 to 10.7), Chapter 23, and Chapters 31, 32, and 36 name their commands in a sentence and keep the blocks in `commands/`. CI checks that Appendix C matches.

### Callouts

Blockquotes with a bold label, so they survive PDF and EPUB:

```
> **Where the analogy breaks:** ...
```

Approved labels: `Where the analogy breaks`, `Evidence check`, `Check your own stack` (or `Check your own team`, `Check your own hop`), `Swap test`, `Above your pay grade`, `Not legal advice`, `Regulatory snapshot (as of YYYY)`, `Field note`.

### Diagrams and tables

- Mermaid in fenced blocks tagged `mermaid`, simple enough to render as static images. Decision nodes in flowcharts use short labels.
- Tables under 5 columns, except the 21-sublayer table, capture frame lists, and stack trace tables.

### Numbers and units

Spell out one through nine in prose, numerals for 10 and up, always numerals for layers, timers, field values, and stats. Money with a currency code or symbol. Fine amounts only from a primary source, with an "as of" date.

## 8. Guardrails

### Evidence classes (since v0.11.0)

Every **Evidence check** callout carries its class or classes in the label: `> **Evidence check (E2, E5):**`. Chapter 2 explains the classes to readers. Classes are categories, not a ranking.

| Class | Meaning | Examples | How we write about it |
|---|---|---|---|
| E1 | Strong empirical support or scientific consensus | Big Five, emotion regulation, sleep research | "Research consistently shows..." or "The act says...," cited |
| E2 | Published research with meaningful limits | Psychological safety, trust repair, attachment at work, French and Raven, Westrum, DORA, Gottman outside couples | "There's decent evidence that...," limits named |
| E3 | Established professional practice or guidance (empirical support varies) | Interest-based negotiation, ITIL, SRE roles, blameless postmortems, HALT, SCARF, one-way and two-way doors, Thomas-Kilmann as vocabulary | "Widely used in practice," not "research shows" |
| E4 | The author's heuristic, analogy, or synthesis | The sublayer map, the PDU model, trait-to-sublayer placements | "In my experience" or "a lens," never as a finding |
| E5 | Speculative, contested, or weakly supported | Hofstede's dimensions, Maslow's strict hierarchy, MBTI, DISC, Enneagram, ADKAR as measurement | The idea and its critique together |
| Primary texts | The authoritative wording of a law, regulation, standard, or contract | Statutes, PCI DSS, the GDPR, a customer contract | Cited and dated; not given a class, because the text is the authority on what it says, not evidence that it works. Label them "primary texts" in the callout |
| Avoid | Vendor whitepapers, uncited blog posts, "studies show" with no study | | Don't cite |

Author heuristics never use measurement words ("every time," "a huge fraction," "the single most effective") unless a source is cited.

### Not clinical advice

No clinical labels on characters. Describe behavior and state, not identity: "he was flooded," never "he's an angry person." Point to the EAP or a licensed professional when it's above the reader's pay grade.

### Not legal advice

The book explains how rules work, travel, and get interpreted. It never tells a reader what a law requires of their org. Phrase requirements as "the act says," "the regulator's guidance states," or "organizations often read this as." Never "you must" about a specific law. Chapter 2 says this once in full; chapters that discuss specific requirements add a short callout.

### Political neutrality

No partisan takes. Rules are described by their stated purpose and what they do. Contested topics get the main positions, fairly attributed. Jurisdictions are compared by mechanism, never by quality. Overreactions are always the org's own, never a regulator's.

### Above your pay grade

The master list lives in Chapter 2. Stop and escalate, in writing, when there's harassment, discrimination, threats, or any safety concern; signs of a mental health crisis; a possible breach or reportable incident; a request from law enforcement, a regulator, or a court; any decision about whether a law applies; or suspected fraud, retaliation, or deliberate violation (use the ethics channel). Escalating is opening a TAC case with people who have tools and authority you don't. These callouts are short, plain, and never jokey.

## 9. Citations

- **Inline:** author and year, "(Gross, 1998)," "(Mayer et al., 1995)." Legal sources with a pinpoint and an "as of" year when time-sensitive: "(GDPR, art. 28)." RFCs by number: "RFC 2308."
- **`references.md`** is the single source of truth, grouped by chapter and merged alphabetically at build time. Entries carried over from the source books keep their verification status.
- **`[VERIFY]`** goes immediately after any claim, source, number, or status we're not certain of.
- No made-up statistics, even as examples. Illustrative numbers must be obviously hypothetical.

## 10. One story, one cast

- **Halvorsen Freight over about three years.** Year one (Part II): a single regional company. Year two (Part III): the CISO role, infrastructure consolidated under Dana, the Northway Transport acquisition. Year three (Part IV): Halvorsen Clinical Logistics, the Kestrel Ridge and Bramblewood contracts, Halvorsen Europe in Rotterdam. Parts V to VII draw on all three. Scenarios state their year when it matters.
- Characters keep the roles and tendencies their source books gave them. Everyone is right sometimes and wrong sometimes. Nobody is the villain, and no role is consistently cast as the problem.
- Joe Tremblay (Northway) and Owen Tremblay (Kestrel Ridge) are unrelated. Always use first names for both.
- All companies, people, and incidents are fictional. Real laws, regulators, standards, RFCs, protocols, and products are named.

## 11. Length targets

- Total: about 120,000 to 130,000 words.
- Sublayer chapters: about 3,000 words (3,200 for 8.1 to 8.7, which carry an "If it doesn't work" fallback in their Fixes since 0.10.0). Chapter 6: about 1,900 (six core header fields; the rest arrive where they're first used). Profile chapters: about 2,500. Part V chapters: about 2,800. Method chapters: 2,000 to 2,600. Cases: about 1,600.
- A chapter more than 15% over its target gets trimmed before it's marked done.

## 12. Pre-submit checklist (per chapter)

- [ ] No em-dashes, en-dashes, or prose double hyphens
- [ ] No source-book references ("Book N," italic source titles, "the series")
- [ ] Cross-references use the chapter and sublayer format, each with a one-clause reminder
- [ ] Every analogy states its mapping and predicts something
- [ ] "Where the analogy breaks" present; the sublayer's PDU and header field stated once, in the chapter's own words (sublayer chapters)
- [ ] No stock framing repeated from other sublayer chapters; ideas already taught are called back, not re-taught
- [ ] Show commands use the right prompt and approved verbs
- [ ] Every citation is in `references.md`; uncertain ones tagged `[VERIFY]`
- [ ] No diagnostic labels on characters; no "you must" about a specific law
- [ ] Scenario fits the timeline year
- [ ] Word count within 15% of target
- [ ] `python scripts/tells.py` shows nothing new: no "It isn't X. It's Y." reframes beyond the few that earn it, no "delve," "crucial," "moreover"
