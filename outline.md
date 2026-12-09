# Outline: The Cohesive Book

Checkpoint 1 for the combined work. This replaces the omnibus plan: the four books become **one book with one argument**, organized by layer, with encapsulation as the spine, at about **120,000 words**. Nothing has been written or copied yet. The four original repos stay untouched and serve as source material.

## The argument in one paragraph

Every conflict at work is a packet, and the problem is rarely where it surfaces. What two people say to each other (a **Message**, Layer 8) is the outer wrapper around what the organization asked for (a **Directive**, Layer 9), which is often wrapped around something the outside world requires (a **Rule**, Layer 10). Each layer has seven sublayers that mirror OSI, each one fails in recognizable ways, and people react to the outermost header first. So the book teaches one discipline, the one network engineers already have: isolate the layer, decapsulate before you react, fix at the layer of the fault, and verify end to end.

## What changes from the four books

- **One model, introduced once.** The whole 8-to-10 stack, the PDUs, and the header come up front (Part I), instead of each book building its own model and Book 4 tying them together at the end.
- **Encapsulation is the spine.** Every sublayer chapter gets a short **"In the packet"** callout naming its data type and the header field it writes (from Book 4's framework). Cross-layer failures get their own part after the three layers.
- **One method.** The methods from all four books (Book 1's approaches and capture, Book 2's swap test and decision tracing, Book 3's rule tracing and compensating controls, Book 4's decapsulation) merge into one toolkit.
- **One set of cases:** eight, chosen from the 24 so that together they cover the whole stack.
- **One story.** Halvorsen Freight over about three years: Book 1's events in year one, the Northway acquisition and reorg in year two, the clinical logistics division and Halvorsen Europe in year three. The parts follow the timeline, so the company grows up the stack as the reader does.
- **No recaps, primers, or "as Book 2 showed."** Every repeated orientation chapter goes. Internal references point to chapters.

## Structure and word budget

Targets assume each sublayer chapter keeps its strongest analogy, theory, symptoms, show commands, fixes, and one scenario, and drops secondary analogies and duplicated explanations. That's roughly 15% to 20% shorter than the source chapters.

### Front matter (3,500)

| # | Chapter | Built from | Words |
|---|---|---|---|
| 1 | **It's Always Layer 8 (and 9, and 10).** The 2:40 a.m. bridge call, then the same fight with new faces, then "compliance won't allow it." The joke extended up the stack, taken seriously. What this book is and isn't | B1 01, B2 01, B3 01, B4 01 openings | 2,200 |
| 2 | **How to Use This Book.** Three ways to read it, show commands and prompts, callouts, evidence tiers, not legal advice, meet Halvorsen (one cast list), when to put the book down (the master escalation list for all three layers) | B1 02, B2 02, B3 02, B4 02 reading guides | 1,500 |

### Part I: The Model (10,000)

| # | Chapter | Built from | Words |
|---|---|---|---|
| 3 | **OSI in Five Minutes** | B1 03 | 1,100 |
| 4 | **The Stack Above the Stack.** Layers 8, 9, and 10 with all 21 sublayers in one table. The merged ground rules: two stacks, peers talk to peers, lower layers gate upper, check your own stack first, the swap test, diagnose configuration not character. One request walked through all three layers. The map | B1 04, B2 03, B3 03, B4 02 | 3,200 |
| 5 | **Rules, Directives, and Messages.** The three PDUs, why the Rule is the innermost payload, delivery modes, and the 21 sublayer data types with one worked example | B4 03, 04 | 3,000 |
| 6 | **The Header.** The header fields every PDU carries, and the type system (what happens when a receiver can't tell a request from an order) | B4 05, 06 | 2,700 |

### Part II: Layer 8, the Person (24,000)

| # | Chapter | Built from | Words |
|---|---|---|---|
| 7 | **show version: Personality as Default Config** | B1 05 | 2,400 |
| 8 to 14 | **8.1 Physical** through **8.7 Application**, one chapter each | B1 06 to 12 | about 3,000 each (21,600) |

### Part III: Layer 9, the Organization (24,000)

| # | Chapter | Built from | Words |
|---|---|---|---|
| 15 | **show version org: Layer 8 or Layer 9?** The org profile plus the swap, recurrence, and spread tests. Opens the part, because the first question at Layer 9 is whether you're at Layer 9 at all | B2 04, 12 | 2,600 |
| 16 to 22 | **9.1 Physical** through **9.7 Application** | B2 05 to 11 | about 3,000 each (21,400) |

### Part IV: Layer 10, the Environment (24,000)

| # | Chapter | Built from | Words |
|---|---|---|---|
| 23 | **show rule-source: Is This Really a Rule?** The rule-source table plus the three disguises (Layer 9 habit and Layer 8 fear wearing a compliance badge) | B3 04, 12 | 2,800 |
| 24 to 30 | **10.1 Physical** through **10.7 Application** | B3 05 to 11 | about 3,000 each (21,200) |

### Part V: Across the Stack (11,000)

| # | Chapter | Built from | Words |
|---|---|---|---|
| 31 | **Down the Stack: From Rule to Message.** What each sublayer adds on the way down, and why one Directive arrives as five different Messages. Header-to-payload ratio | B4 07, 08, 09 | 2,800 |
| 32 | **Up the Stack: Punts, Telemetry, and Advertisements.** How people signal the org, and how orgs signal Layer 10 | B4 12, 13 | 2,400 |
| 33 | **Lost in Transit.** "It came from above" (NAT), too big to land (path MTU), rumors arrive first (loss, jitter, order), the answer took a different path (asymmetric routing) | B4 14, 15, 17, 21 | 3,000 |
| 34 | **Stuck and Amplified.** Conflicts inside conflicts (tunnels), grudges and stale policy (caches), everything is urgent (re-marking), storms that cross layers | B4 16, 18, 19, 20 | 2,800 |

### Part VI: One Method (13,500)

| # | Chapter | Built from | Words |
|---|---|---|---|
| 35 | **Before You Touch Anything.** Safety, your own stack, problem statement, baseline, which layer (swap test as the first fork), the loop | B1 14, B2 12 (tests), B4 28 | 2,000 |
| 36 | **Choosing an Approach.** Bottom-up, top-down, divide and conquer, plus decapsulation as the cross-layer approach | B1 15, B4 10, 11, 28 | 2,200 |
| 37 | **Traceroute: People, Decisions, and Rules.** Following a message, a decision, and a requirement back to the source. Mapping the real topology | B1 16, B2 13, 14, B3 13 | 2,600 |
| 38 | **Packet Capture for Humans.** Observation vs interpretation, capture ethics, and Book 4's capture format (frames, header fields, expert info) | B1 16, B4 22 to 27 format, B4 App. D | 2,000 |
| 39 | **Fixes That Stick.** Change management for a relationship, a process, a reorg. Reading the intent, compensating controls and exceptions. `copy run start` | B1 17, B2 16, B3 14, 16 | 2,400 |
| 40 | **When the Fix Isn't Yours.** Influence without authority, writing it up so leadership acts, working with auditors, escalating a broken rule, and absorb, escalate, or exit | B2 15, 17, 18, B3 15, 17, B1 17 | 2,300 |

### Part VII: Cases (12,800)

Eight cases at about 1,600 words each, every one using the Book 4 capture format and a stack trace table. Chosen so each layer is the root at least twice and every method gets used.

| # | Case | Source | Root layers | Method |
|---|---|---|---|---|
| 41 | The helpdesk ticket that turns personal | B1 21 (+ B2 9.7 follow-up) | 8.2, 8.7, 9.7 | Packet capture |
| 42 | The micromanager on the bridge | B1 22 | 8.2, 8.4, 9 polling cascade | Divide and conquer |
| 43 | The change request standoff | B1 19 | 8.5, 8.7, 10 | Top-down |
| 44 | The vendor nobody's allowed to criticize | B1 20 merged with B2 23 (both Corvid) | 8.3, 9.3, 9.6, 10.2 | Follow the path, then write it up |
| 45 | Two IT departments, one network | B2 25 (with B2 20, the reorg, folded in) | 9.1, 9.2, org profile | Absorb, escalate, or exit |
| 46 | Clinical vs IT | B3 22 | 10.6, 10.7 | Compensating controls |
| 47 | The privacy rule that became a firewall fight | B4 22 | 10 to 9 to 8 | Decapsulation |
| 48 | The grudge that outlived the fix | B4 27 | Caches at all three layers | Full method |

Cases dropped (material can feed sublayer scenarios where useful): B1 18, B2 19, 21, 22, 24, B3 18, 19, 20, 21, 23, B4 23, 24, 25, 26.

### Closing (1,200)

| # | Chapter | Built from | Words |
|---|---|---|---|
| 49 | **End to End.** Back to the bridge call with the whole stack. Only the endpoints can verify. Write it down | B4 29, B1 23 | 1,200 |

### Appendices (5,000)

| | Appendix | Built from |
|---|---|---|
| A | Cheat sheet: one table per layer, plus the PDU and header cards | All four cheat sheets, B4 App. A, B |
| B | Flowcharts: triage, which layer, the loop, is this really a rule? | B1, B2, B3 App. B |
| C | Show commands, grouped by prompt (`layer8#`, `layer9#`, `layer10#`, `stack#`) | All four |
| D | The full stack diagram | B3 App. D, B4 App. C |
| E | Capture worksheet | B4 App. D |
| F | Glossary | B4 App. E as the base, plus B1 to B3 |

### Totals

| Section | Words |
|---|---|
| Front matter | 3,500 |
| Part I: The Model | 10,000 |
| Part II: Layer 8 | 24,000 |
| Part III: Layer 9 | 24,000 |
| Part IV: Layer 10 | 24,000 |
| Part V: Across the Stack | 11,000 |
| Part VI: One Method | 13,500 |
| Part VII: Cases | 12,800 |
| Closing | 1,200 |
| Appendices | 5,000 |
| **Total** | **129,000** |

That's about 9,000 over the 120k target. If you want to hold 120k, the cleanest cut is the sublayer chapters at 2,600 instead of 3,000 (saves about 8,400). I'd rather decide that after the sample chapters show how much each one really needs.

## Inside a sublayer chapter

Same template as the books, with one addition:

1. Opening hook
2. What lives at this layer
3. The networking analogy (one primary, at most one secondary)
4. The theory behind it, with an evidence check
5. **In the packet** (new): the data type this sublayer produces, the header field it writes, and the most common cross-layer failure that starts here, with a pointer to Part V
6. Failure symptoms
7. Show commands
8. Fixes
9. Scenario
10. Callouts: Where the analogy breaks, Above your pay grade, and the Swap test at Layers 9 and 10
11. Key takeaways

**Changed in v0.13.0:** "In the packet" and "Show commands" are no longer separate sections. Their content is written into each chapter in its own words, and the command blocks live in `commands/`. The current template is in `style-guide.md` (section 7).

## One story, one cast

Halvorsen Freight, about three years:

- **Year one (Part II):** Book 1's events. Halvorsen as a single regional company.
- **Year two (Part III):** The CISO role is created, Linda consolidates infrastructure under Dana, and Halvorsen acquires Northway Transport.
- **Year three (Part IV):** Halvorsen Clinical Logistics, the Kestrel Ridge and Bramblewood contracts, Halvorsen Europe in Rotterdam.
- **Parts V to VII** draw on all three years.

One cast list in chapter 2, grouped by where people first appear. No new characters beyond the four books' casts. Characters who only appear in dropped cases get cut or folded into others.

## Style

One merged style guide, built from the four. Same voice and hard rules (no em-dashes, real sources with [VERIFY], no diagnosing, every analogy teaches). Additions:

- **Prompts:** `layer8#`, `layer9#`, `layer10#`, `stack#`.
- **Verbs:** the union of all four books.
- **Cross-references:** "8.3 (Chapter 10)" or "Chapter 33." Never "Book N."
- **House terms** from all four books in one table (PDU names, data type names, header fields, Conway's Law, Goodhart's Law, rule-source categories).

## Sources

All four `references.md` files merge into one, deduplicated, with their verification logs. Open items carried over: Book 3's one [VERIFY], and any flags still open in Books 2 and 4. Sources from dropped chapters leave the list unless a kept chapter still cites them.

## Workflow

Same checkpoints as the books:

1. **This outline.** STOP.
2. **Merged style guide, plus two sample chapters:** Chapter 4 (The Stack Above the Stack, the hardest merge) and Chapter 18 (9.3 Network, to show a condensed sublayer chapter with "In the packet" woven in). STOP.
3. **Remaining chapters,** in order, with a short summary after each.
4. **Build and full consistency pass.**

## Questions

1. **Title.** Subtitle changed 2026-12-02 to *A Field Guide to People, Politics, and Policy for Network and IT Pros* (see Chapter 31). Decided 2026-12-01: *It Came From Beyond the 7th Layer: A Network Engineer's Guide to People, Politics, and Policy*, with B-movie chapter titles (see style-guide section 7). Earlier options were: *Troubleshooting Layer 8: The Whole Stack*, *Troubleshooting Layers 8 to 10*, or *Above the Application Layer*. Subtitle along the lines of *A Network Engineer's Guide to People, Organizations, and the Rules Above Them*.
2. **The cases.** Are these the right eight? The Layer 10 side is lighter (two cases rooted there, plus two that cross into it). Swapping in B3 23 (a new regulation with a deadline) for one of the Layer 8 cases would balance it.
3. **One timeline.** Is the three-year Halvorsen arc right, or would you rather the cases and scenarios float free of a timeline?
