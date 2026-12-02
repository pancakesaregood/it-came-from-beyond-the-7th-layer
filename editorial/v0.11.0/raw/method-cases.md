# Method, Cases, and Field Tools: Developmental Review (v0.11.0)

Scope: chapters 31 to 55 read in full; 01 to 06 and 15 skimmed for framing; `scripts/make_show_commands.py` read and run to a scratch copy (its output matches the current Appendix C byte for byte, so every Codex gap below is a generator bug, not a stale file). Read-only review; no chapter edited.

Severity: **S1** misleads a reader in a way that could cause harm; **S2** structural or teaches the wrong lesson; **S3** worth fixing this cycle; **S4** polish.

Overall: the method is better hedged than its slogans. Chapter 15's "Mixed: probably both" row, Chapter 37's "be honest about which hops you confirmed directly and which you inferred," Chapter 38's third column ("what else it could mean") and "one witness's account," and Appendix B's "your first hypothesis will often be wrong" already carry most of the epistemics. The problem is that the headline rules, the case template ("Root cause and fix"), the worksheet, and all eight case endings say the opposite: one layer, one root, one fix, verified. The fixes below mostly move the existing hedges into the places readers copy from.

---

## A. Diagnostic certainty

### Findings

| ID | File:line | Quote (exact) | Issue | Sev | Proposed correction |
|---|---|---|---|---|---|
| MC-001 | 04-the-stack-above-the-stack.md:54 | "A fault at one layer needs a fix at that layer." | Implies a fault can only be fixed where it originated. The book's own cases intervene elsewhere: Ch 42 fixes a 9.x polling cascade with an 8.4/9.4 trap; Ch 41 fixes a vendor fault through a 9.7 problem record. | S2 | "A fault at one layer needs a fix that reaches that layer. You can start wherever you have access, as long as the fix gets there." |
| MC-002 | 50-appendix-a-cheat-sheet.md:14 | "2. Peer layers talk to peer layers. Fix at the layer of the fault." | Same rule in the form readers will actually carry into meetings. Locked in style-guide section 5, so change both or neither. | S3 | "2. Peer layers talk to peer layers. Fix at every layer of the fault, starting where you can reach." |
| MC-003 | 01-intro.md:122 | "You'll fix at the layer of the fault, which is the most common thing people get wrong" | Singular "the layer" in the book's promise. | S3 | "You'll fix at the layers where the fault lives, which is the most common thing people get wrong" |
| MC-004 | 35-before-you-touch-anything.md:101 | "5. **Find the corrupted layer.** Where did it change shape?" | Method step assumes one corrupted layer, contradicting step 7 two lines later ("at every layer that broke") and Ch 15's "probably both." | S2 | "5. **Find the corrupted layers.** Where did it change shape? Keep two or three hypotheses alive until a test rules one out." |
| MC-005 | 35-before-you-touch-anything.md:136 | "Each is testable, and each points to a different fix. That's the whole point of the model." | Good: this is the multiple-hypothesis discipline. Missing are ranking, confidence, and a disconfirming test. Best home for the new distinctions (see Placement below). | S3 | Append: "Rank them, say how sure you are, and name the result that would prove each one wrong." |
| MC-006 | 38-packet-capture.md:77 | "**Root cause and fix.** Which layer and which header broke, what fixed it, and how it was verified end to end." | The case template every Part VII chapter copies hard-codes a single root cause. | S2 | "**Diagnosis and fix.** The working hypothesis, what contributed, what you ruled out and how sure you are, what fixed it, and how it was verified end to end." Rename the `## Root cause and fix` heading in 41 to 48 and Appendix E to match. |
| MC-007 | 38-packet-capture.md:51 | "so you can see exactly which hop broke the PDU" | Overclaims what a reconstructed trace shows (Ch 37:124 says the opposite). | S4 | "so you can see which hops changed the PDU" |
| MC-008 | 54-appendix-e-capture-worksheet.md:70 | "- **Layer and field where it broke:**" | Worksheet forces one answer; no slot for alternatives, confidence, intervention point, or "what would prove me wrong." | S2 | Replace section 6 bullets with the field list in the Placement note below (net about +3 lines). |
| MC-009 | 37-traceroute.md:34 | "Nobody was being disrespectful. The fault was a Directive with one dropped hop, and Tomás's layer hypothesis from Chapter 36 was right." | A trace proves the dropped hop; it can't prove an absence of disrespect. Also drops the 8.4 gap Ch 36 named. | S3 | "The trace found no sign of disrespect. The main fault was a Directive with one dropped hop, and Tomás's layer hypothesis from Chapter 36 held up." |
| MC-010 | 39-fixes-that-stick.md:79 | "the most useful part was finding out that "Dana doesn't respect me" had never been true." | Same: evidence can defeat a hypothesis, not prove a negative about a person's inner state. | S4 | "...finding out that "Dana doesn't respect me" didn't survive the evidence." |
| MC-011 | 41-case-helpdesk-ticket.md:77 | "The root was at Layer 9." | The case itself has two causes: a vendor update below Layer 8 and a 9.7 metric that kept it alive. Teaching "the root" here undercuts the contributing-factor idea. | S2 | "There were two roots: a vendor update below Layer 8, and at Layer 9, a metric that kept it alive." |
| MC-012 | 42-case-micromanager.md:71 | "Marcus wasn't really snapping at Dana. He was snapping at the CFO's office, four hops upstream, through her." | Reverse-engineers Marcus's intent from Dana's account. | S3 | "Marcus's snap landed on Dana, but the pressure behind it started at the CFO's office, four hops upstream." |
| MC-013 | 44-case-vendor.md:59 | "The swap test pointed at structure: any account engineer in Ray's seat would be leaning on the SOW" | A thought experiment presented as proof about "any" person. | S3 | "The swap test suggested structure: most account engineers in Ray's seat would lean on the SOW" |
| MC-014 | 45-case-merger.md:21 | "Different people, same fights. Layer 9." | Recurrence test run on two remembered anecdotes, then treated as conclusive. | S3 | "Different people, same fights. Probably Layer 9, though two stories make a hypothesis, not a proof." |
| MC-015 | 31-down-the-stack.md:111 | "The last question is the one people skip, and the only one that decides whether the Directive does anything." | Overclaims 9.1 as sole determinant; 9.7 and 9.4 also decided the outcome in this same chapter. | S3 | "...and often the one that decides whether the Directive does anything." |
| MC-016 | 33-lost-in-transit.md:43 | "**The smallest MTU is almost always at Layer 8.**" | Empirical claim with no evidence; the 9.1 examples elsewhere contradict it. | S4 | "**The smallest MTU is usually at Layer 8.**" |
| MC-017 | 36-choosing-an-approach.md:72 | "Decapsulation leads to the question that ends most cross-layer arguments" | Framework-validation claim. | S3 | "Decapsulation leads to the question that settles many cross-layer arguments" |
| MC-018 | 36-choosing-an-approach.md:130 | "Most cross-layer fights are about headers." | Same, in a takeaway. Chapter 5:119 frames this correctly as "a claim you can test." | S3 | "Many cross-layer fights turn out to be about headers. Check that before you argue the payload." |
| MC-019 | 36-choosing-an-approach.md:79 | "8.1 and 8.2 are almost certainly involved" | Certainty in a selection table readers will copy. | S4 | "8.1 and 8.2 are likely involved" |
| MC-020 | 39-fixes-that-stick.md:21 | "**Change one thing at a time,** the one that addresses the root fault, so you know what worked." | Assumes the root fault is known at fix time. | S3 | "**Change one thing at a time,** the one that tests your working hypothesis, so you know what worked." |
| MC-021 | 40-when-the-fix-isnt-yours.md:62 | "when reasonable fixes keep failing" | The only escalation threshold in the method, and it's open-ended. | S3 | "when two reasonable fixes have failed, or a deadline you can't move will arrive before your next test" |
| MC-022 | 49-end-to-end.md:31 | "It's almost always quicker than it sounds, and it's almost always the end of the argument." | The conclusion's promise of resolution. | S2 | "It's usually quicker than it sounds, and it often ends the argument. When it doesn't, you've learned the disagreement is real." |
| MC-023 | 49-end-to-end.md:43 | "Look back at the cases together, and the same few things went wrong every time." | Circular validation: the cases were chosen and written to show these faults. | S3 | "Look back at the cases together, and the same few things kept going wrong. I chose cases that show them, so test that against your own." |
| MC-024 | 51-appendix-b-flowcharts.md:20 | "Need -- Yes --> Swap{{Survives new people?}}" | Triage chart forces a binary layer assignment. Chapter 15's results table has a "Mixed: probably both, split it" row that the chart drops. | S2 | Add a third branch: `Swap -- Partly --> Both[Split it: fix each part at its layer]` then `Both --> Next`. |
| MC-025 | 51-appendix-b-flowcharts.md:46 | "J --> V{{Held?}}" | Step 8 (verify) comes after "Held?", but verifying is how you find out it held. | S4 | `J --> K[8. Verify end to end] --> V{{Held?}}`, `V -- Yes --> Save([copy run start])`. |
| MC-026 | 41 to 48 (all `Verification` / `**Verified:**` sections) | "**Verified:** Over the next quarter, Northway-site changes took the same median time as the rest of Halvorsen's." (48:119) | Every case verifies cleanly on the first attempt. Readers never see a failed verification or a reopened hypothesis. | S2 | See Section C revisions (41 gets a failed first fix). |

Already well hedged (keep): 03:49 ("or at least the first one"); 15:65 ("Mixed... Probably both. Split it"); 36:109 (test results "won't be as clean as a ping"); 37:124; 38:42 (third column); 38:93; 51:101.

### Does the method distinguish the eight things?

| Concept | Present? | Where | Gap |
|---|---|---|---|
| Observable symptom | Yes | 35 Move 3, 38 observation vs evaluation | None |
| Suspected cause | Yes | 35 "layer hypotheses" | Called "the fault" in cases |
| Primary hypothesis | Implicit | 36:107 ("Tomás now has a layer hypothesis") | No term; cases jump to "Root cause" |
| Contributing factor | Partly | Expert info "Warning: likely contributed" (54:50) | Never named in prose; case 41 hides one |
| Alternative explanation | Yes | 38 third column; 35 four hypotheses | Dropped from case template and worksheet |
| Intervention point | Partly | 40 "Who owns the layer this belongs to?" | Not distinguished from fault location (MC-001) |
| Diagnostic confidence | Partly | 37:124 confirmed vs inferred | No vocabulary for it anywhere in the tools |
| Verification outcome | Yes | 39 "Verify end to end"; Appendix B "Held?" loop | Never shown failing; no "wrong if" criterion |

### Placement (least added text)

1. **Chapter 35, "Hypotheses are layer hypotheses"**: MC-004 and MC-005 (two sentences), plus the `show diagnosis detail` question block below (9 lines). The script will pick it up for Appendix C automatically.
2. **Chapter 38, "The capture format"**: MC-006 renames "Root cause and fix" to "Diagnosis and fix" and lists the fields in one sentence. Cases inherit it through the heading rename.
3. **Appendix E, section 6**: replace the four bullets with these fields (no new prose):
   - Observed (facts only) / Not observed yet
   - Hypotheses still standing, with evidence for and against
   - Working hypothesis, and how sure: low, medium, high
   - Contributing factors
   - Intervention point (and whether it's yours)
   - Tried, and what happened
   - Verify by / Wrong if
   - Escalate if, and to whom
4. **Chapter 41** carries the worked output (it pairs with the Section C revision). Because its first command line contains a quoted argument, `make_show_commands.py` skips it, so it won't pollute the Codex.

### Proposed command

Question form (Chapter 35, goes to Appendix C):

```
stack# show diagnosis detail <problem>
! What did I observe, and what am I only inferring?
! Which hypotheses are still standing? What fits each, and what doesn't?
! Which is my working hypothesis, and how sure am I: low, medium, or high?
! What's contributing, even if it isn't the main fault?
! Where will I intervene? Is that the layer of the fault, or just one I can reach?
! What have I already tried, and what happened?
! What result would tell me I'm wrong, and when will I check?
! At what point does this stop being mine, and who gets it then?
```

Worked output (Chapter 41, after the proposed revision in Section C). Confidence is words, not numbers; unknowns are bracketed the way frame details mark bad fields.

```
stack# show diagnosis detail "Beverly's add-in, month-end"
Problem:    invoice add-in fails 5 times in 25 days; escalated, cc Linda
Observed:   each failure fixed by re-registering; 3 techs, no problem record
Missing:    [Beverly's side of the 27th call; vendor update log for the 17th]

Hypotheses
  H1  Vendor auto-update fails without admin rights (below Layer 8)
        for:      3 of 4 logged failures follow an update
        against:  [17th: no update found yet]
        confidence: medium
  H2  Metric rewards closing over fixing (9.7)
        for:      4 quick closes, nobody checked recurrence
        role:     contributing; keeps H1 alive whatever H1 turns out to be
        confidence: high
  H3  Beverly escalates everything (8.6)
        against:  her tone rose only after each reopen
        status:   dropped
  H4  Profile or cache problem on her PC
        status:   [untested, insufficient evidence]

Working:    H1, kept alive by H2
Intervene:  9.7 first (problem record, protected time); version pin for H1
            admin rights: not mine (Kenji)
Tried:      re-register x5 [held 2 to 8 days]
            "this is on me" [hid H2 from leadership]
Verify by:  no failures through the next close, confirmed with Beverly
Wrong if:   any failure with no update before it -> reopen H4
Escalate:   if the next close fails, to Linda, with this output
```

---

## B. Adversarial and deliberate dysfunction

### What the book covers now

| Topic | Coverage | Where |
|---|---|---|
| Harassment, discrimination, threats | Strong: escalate, document per HR | 02:86, 35:19, 38:91, 40:67, 40:88, 54:91 |
| Retaliation | Strong | 02:86, 10:219, 18:191, 21:170, 21:204, 40:88 |
| Abuse of authority, quid pro quo | Good, one callout | 18:191 ("offered something in exchange for a decision") |
| Pressure to bypass a control, falsify | Good | 02:92, 14:247, 40:48 ("Never alter, backdate, or create evidence") |
| Honest error vs reckless or malicious | Good, once | 21:101 (Dekker's just culture) |
| Harmful incentives | Strong | 22 (Goodhart, gaming question), 41, 45 opposing metrics |
| Metric manipulation | Framed as drift only | 22:135 "probably without meaning to"; 22:168 "Nobody decided to cheat" |
| Misrepresentation | Framed as honest drafting | 32:69 (questionnaire), 44:69 (Linda's softened report) |
| Information withholding | Benign only | 43 (confidential audit report) |
| Institutional self-protection | Implicit | 44 (POL flag, sponsor's project), 21 Westrum |
| Conflicts of interest | Not named | 44:44 shows one without naming it |
| Bad-faith negotiation | Absent | 14 and 40 assume good faith on both sides |
| Vendor lock-in | Absent | 44 never prices the exit |

The book has no explicit distinction between **accidental**, **structural**, **incentive-driven**, and **adversarial** dysfunction. Chapter 15 separates person from system and Chapter 21 separates honest from reckless, but the middle ground (legal, self-interested behavior: a vendor scoping narrowly to protect margin, a peer withholding to keep leverage, a manager softening a number to protect a sponsor) is either absent or recast as accident. Combined with "no villain" (02:78, 49:19) and "Nobody did anything wrong / Nobody ignored anything" (31:7, 33:79, 34:47), a reader facing real bad faith gets no model for it short of the Chapter 2 list, and may conclude they've misdiagnosed themselves. The fix is small: name the four kinds once, keep "deliberate" as the last hypothesis tested, and test it on behavior, never motive. That keeps the book's anti-paranoia stance.

### Findings

| ID | File:line | Quote (exact) | Issue | Sev | Proposed correction |
|---|---|---|---|---|---|
| MC-027 | 02-how-to-use.md:78 | "That's deliberate, because in real conflicts there usually isn't one either." | Generalizes the cast rule into a claim about the world. | S2 | "That's deliberate. In most workplace conflicts there isn't one, and when someone really is acting in bad faith, the list below is where to start." |
| MC-028 | 35-before-you-touch-anything.md:134 | "- "Dana and I want different things about how the helpdesk is run." (8.7.)" | Hypothesis list has no incentive or deliberate option, so readers never learn to test it fairly. | S2 | Add a fifth bullet: "- "Someone benefits from this staying the way it is." (9.7 incentive, maybe deliberate. Test it last, on behavior, never on motive.)" |
| MC-029 | 35-before-you-touch-anything.md:88 | "! Is there a Directive inside this Message? A Rule inside the Directive?" | Best place to introduce the four kinds without a new section. | S2 | After the block, one line: "Then ask why it's broken: by accident, by structure, by incentive, or on purpose. Test them in that order, on evidence." |
| MC-030 | 34-stuck-and-amplified.md:21 | "Treat a tunnel as deception and it stays sealed. Treat it as normal, and people can usually tell you what's inside." | Right default, but leaves no exit when a tunnel is deliberate. | S3 | Append: "If one turns out to be deliberate, that's a finding too, and it goes to the owner (Chapter 40), not back into the tunnel." |
| MC-031 | 49-end-to-end.md:29 | "In almost every case in this book, every hop in the middle did its best with what it received." | Conclusion restates the accidental frame as a general truth. | S3 | "In this book's cases, the hops in the middle mostly did their best with what they received. That's common. It isn't guaranteed." |
| MC-032 | 23-rule-source.md:64 | "And a disguised rule is almost never malicious, the way a spoofed packet is." | Overclaim; "compliance requires" is a known lever for winning internal arguments. | S4 | "And a disguised rule usually isn't malicious, the way a spoofed packet is." |
| MC-033 | 40-when-the-fix-isnt-yours.md:21 | "None of this is scheming if it passes the **transparency test**" | Covers the reader's conduct only. No guidance when the counterpart negotiates in bad faith (goalposts moving after agreement, commitments denied). | S2 | Append to the paragraph: "Expect the same from the other side. If a counterpart keeps moving the goalposts after agreeing, stop trading and put the history in writing to whoever owns the relationship." |
| MC-034 | 40-when-the-fix-isnt-yours.md:36 | "Keep it to a page, and pre-wire it" | Writing up a sponsor's failing project carries career risk (Ch 44 shows it going well). No line on protecting yourself before you escalate. | S3 | Add: "If raising it could cost you, talk to someone you trust first, and know your formal channels before you need them." |
| MC-035 | 44-case-vendor.md:61 | "So Ray's interest and Halvorsen's were the same thing." | Vendor's commercial incentive (a bigger contract) is never considered, and Halvorsen co-signs vendor-sourced numbers unchecked. | S2 | "On this point, Ray's interest and Halvorsen's lined up. A bigger contract was also Corvid's interest, so Priya checked his numbers against Halvorsen's own monitoring." |
| MC-036 | 44-case-vendor.md:44 | "Flags: POL (the contract is Victor's initiative)" | A conflict of interest (sponsor is also sole reviewer) is shown but not named. | S3 | Add an Expert info Warning row: "Warning / 4 / The decision's sponsor was also its only reviewer, a conflict of interest nobody named (9.3)". |
| MC-037 | 44-case-vendor.md:69 | "or bring Northway site monitoring in-house, at two hires and a platform." | Vendor lock-in absent from the book; this is the natural place. | S3 | Append: "Pricing option 3 showed how locked in Halvorsen was: Corvid held the only copy of the depot runbooks. The amendment added a clause giving Halvorsen a copy." |
| MC-038 | 22-layer-9-7-application.md:135 | "If there's an easy answer, someone will find it, probably without meaning to." | Fine default; one clause covers deliberate gaming without paranoia. | S4 | "...probably without meaning to, and occasionally on purpose. Design the metric so it doesn't matter which." |
| MC-039 | 38-packet-capture.md:91 | "harassment, discrimination, retaliation, threats, or anything you may need to report formally" | Good. Could extend to contract bad faith, where documentation is also right. | S4 | "...threats, a counterpart repeatedly breaking an agreement, or anything you may need to report formally." |
| MC-040 | 54-appendix-e-capture-worksheet.md:91 | "This worksheet is for understanding a problem, never for building a case against a person." | Contradicts Ch 38:91, which says detailed documentation is "exactly right" for harassment and retaliation. A reader who has found misconduct is told not to document it. | S2 | "This worksheet is for understanding a problem. If you need to document misconduct, follow HR's or legal's guidance on how." |
| MC-041 | 50-appendix-a-cheat-sheet.md:18 | "6. Diagnose configuration, never character." | Locked rule. Read alone, it can sound like "never name misconduct." Don't change the rule; add one line to the "Before anything else" box. | S3 | Add to line 9: "Deliberate misconduct isn't a character diagnosis. It's a report." |

Not recommended: a new chapter or a "spotting bad actors" section. The four-kinds line (MC-029), the fifth hypothesis (MC-028), and the Ch 40 counterpart line (MC-033) cover it in about 80 words and keep "test it last, on behavior" as the guardrail against armchair diagnosis.

---

## C. Case studies

### Part VII cases

| Ch | Lesson taught | First diagnosis wrong? | Info incomplete? | Alternatives weighed? | Failed interventions | Unintended consequences | Limited authority | Outcome | Escalation the answer? |
|---|---|---|---|---|---|---|---|---|---|
| 41 Ticket | Character theories vs a 9.7 metric; incident vs problem management | Yes (four character theories) | Briefly | Character theories only; once captured, one cause | Four re-registers; Tomás's "this is on me" | Pointer to Ch 22 (reopen rate becomes a target) | No | Neat: zero tickets; Beverly asks for Sam by name | No |
| 42 Bridge | Polling cascade; traps not polls | Yes (micromanager) | No (Dana explains fully) | No | Marcus's snap | None | Mild (CFO's office) | Very neat: both "working on" their flaws | Small, to Linda, succeeds |
| 43 CAB | Stripped reason codes; confidential constraint | Yes (8.5 behavior) | Yes (confidential report) | Three design options weighed | Marcus's resubmits | None | Vendor deadline | Neat: "Two repair attempts, and both take"; vendor grants extension, "has seen this before" | No |
| 44 Vendor | Re-marked bad news; sponsor-protected decision; wrong SLA metric | Yes | Yes | Swap test | Linda's angry email (round one) | Ray gets more formal | Yes, Priya and Linda need Victor | Neat: Victor picks option 2 and asks for reviews | Yes, and it works first time |
| 45 Merger | Org profile defaults; reorg without MOP | Yes | Partly | Swap and recurrence | Day 1; reorg itself | Workarounds, "cowboys" | Yes; smaller budget than asked | **Partly open**: engineer leaves, Joe's review date ahead | Yes, partly granted |
| 46 Clinical | Two legitimate Rules; compensating control | Yes | Yes (Marcus's stopwatch) | No | Memos up the chain | None | Marcus is a vendor engineer with none, yet facilitates the customer's executives without friction | Very neat: under three seconds | No |
| 47 Privacy | Via stripped, House reading widened, no Allocation | Layer 8 read "even true" but not the fault (good nuance) | No | No | None | None | Priya (peer) gets the CISO to reissue in five days, funded | Neat: logs same day | No |
| 48 Grudge | Negative caches at three layers; positive records | Implicit | Yes (insurer clause) | No | None | None | Insurer must agree; it does at renewal | Neat: equal medians | No |

Scenario cases in 31 to 40 follow the same pattern: 31 (Farah funds storage; Dana's resend works), 33 (all four transit faults fixed in one step each), 34 (tunnel resolved "in 15 minutes"; Friday rule trial), 37 (HR approves in time), 39 (Kestrel Ridge agrees in writing), 40 (Tomás's memo decided in a week; Kestrel Ridge amendment signed). Only four outcomes are imperfect: 32 (two resignations; unrecoverable), 34:59 (a contract penalty happens), 39:57 (exception renewed after a slip), 40:46 (an audit exception). None of the 8 cases shows a first fix failing, a diagnosis that stays uncertain, or a correct diagnosis nobody can act on.

### Findings

| ID | File:line | Quote (exact) | Issue | Sev | Proposed correction |
|---|---|---|---|---|---|
| MC-042 | 42-case-micromanager.md:85 | "Dana mentions she's been working on the waiting part of incidents, and Marcus mentions he's been working on not unmuting when he's annoyed." | Bow on a bow. The verification already landed. | S4 | Cut the sentence, or replace with: "Two incidents later, Dana sent one direct message. Nobody mentioned it." |
| MC-043 | 43-case-change-request-standoff.md:72 | "negotiates a one-week extension at no penalty. The vendor has seen this before." | Frictionless external authority. | S3 | "negotiates a one-week extension. It costs a small change fee, which Linda approves as cheaper than the penalty." |
| MC-044 | 43-case-change-request-standoff.md:74 | "Two repair attempts, and both take." | Neat close. | S4 | "Two repair attempts. Both mostly take." |
| MC-045 | 47-case-privacy-rule.md:151 | "and storage for 12 months of logs funded." | The CISO controls policy, not storage budgets (Ch 31:29 says exactly this about Hélène). Contradicts the book's own lesson. | S3 | "and asked Linda for the storage, which came out of the next quarter's budget." |
| MC-046 | 47-case-privacy-rule.md:154 | "Halvorsen produced them the same day." | Fine as the book's one clean showcase. Keep; it's the right case to stay neat if 41, 44, 46, 48 change. | S4 | Keep. |

### Recommended revisions (four cases, four different lessons)

1. **Chapter 41, The Ticket That Wouldn't Close: a contributing factor and a failed first fix.** Keep everything up to the problem record. The version pin and update fix cut failures, but one more failure hits in the next close with no update before it, which reopens H4 (a corrupted user profile from the earlier re-registers). Verification fails once, the team finds the second cause, and the following close is clean. Lesson: two causes, one of which the first fix masked; verification is a test, not a ceremony. Carries the worked `show diagnosis detail` output. Net about +120 words; trim the Sam paragraph to pay for it.

2. **Chapter 46, Two Worlds, One Ward: accurate diagnosis, no authority, no money.** Keep the diagnosis and the design. Marcus is a vendor engineer; the policy, the budget, and the decision all belong to Kestrel Ridge. The badge readers miss this fiscal year's capital cycle. The case ends with interim controls (shared account restricted to accessioning lookups, daily privacy monitoring, a 15-minute lock inside the badge-controlled room under a documented, expiring exception) and the full design queued for next year with the CMO's sponsorship. Marcus's job is to hand over a clean write-up, not to win. Lesson: being right is not the same as owning the fix; Chapter 40's "absorb with a date." Verification measures the interim, not the end state.

3. **Chapter 48, The Grudge That Would Not Die: left open, escalation the right answer.** Layers 9 and 8 resolve as written (they're Halvorsen's to fix). At Layer 10, the insurer declines to lift the condition at renewal and asks for a fresh independent assessment, which can't happen before the next cycle. Nadia escalates through the broker with the evidence and a date; Hélène's rescoped policy already removes the internal penalty, so the remaining cost is a premium line and a review clause. The case ends with the Layer 10 entry still cached and a date on it. Lesson: you can publish a positive record, but the cache owner decides when it expires. Also fixes the 45/48 tension (MC-055).

4. **Chapter 44, The Untouchable Vendor: incentive-driven and self-protective dysfunction, with escalation that works slowly.** Add MC-035 (vendor incentive, numbers cross-checked), MC-036 (named conflict of interest), MC-037 (lock-in priced in option 3). Make Victor's first response "let's see another quarter"; option 2 is approved after a third overnight outage, which is Chapter 40's "escalating again" made concrete. Lesson: some dysfunction serves someone, and a correct escalation can still take two tries.

With 45 (partly open, an exit) and 47 (the clean showcase) unchanged, the set then teaches eight different lessons and four different endings: clean, failed-then-fixed, open with a date, and partial with interim controls.

### Continuity

| ID | File:line | Quote (exact) | Contradiction | Sev | Proposed correction |
|---|---|---|---|---|---|
| MC-047 | 31-down-the-stack.md:18 / 37-traceroute.md:99 / 47-case-privacy-rule.md:91 | "Keep all logs, for everything, for 12 months, hot" / "keep all system and security logs for seven years" / "12 months into 13 to match an internal standard" | Three different values for Halvorsen's own logging standard, all in year three. Ch 31 says the platform deletes at four months for lack of storage; Ch 37 says storage is "on fire" because of a seven-year rule. | S2 | Pick one history. Simplest: Ch 37's seven-year standard is the old one, which Ch 31's revision replaced with "12 months for PCI scope, shorter elsewhere"; date Ch 37 earlier in year three and have Ch 31 cite it. Change Ch 47's "13 to match an internal standard" to "13, a month of margin nobody asked for." |
| MC-048 | 32-up-the-stack.md:5, 32-up-the-stack.md:41 | "Reopen rate went onto Dana's weekly dashboard next to time to close" | Ch 41:80 added reopen rate in year one; Ch 22:174 (year two) already paired time to close with reopen rate and user confirmation. Ch 32 (year three) treats both as new. | S2 | Ch 32:5: "...crept up from about 4% to 11% since the Northway integration, when the user-confirmation sample was quietly dropped." Ch 32:41: "Reopen rate went back onto Dana's weekly dashboard, next to time to close" |
| MC-049 | 37-traceroute.md:86 / 44-case-vendor.md:21 / 45-case-merger.md:37 | "Northway's two depots" / "the Northway integration adds six sites" / "site services: 2 people, 8 sites to cut over" | Northway site count varies: two, six, eight (and "Northway's old depot," singular, at 33:11). | S3 | Fix a number (suggest six Northway sites, two of them depots Priya cut over first) and make 45:37 "8 sites" read "the six Northway sites plus two distribution centers." |
| MC-050 | 45-case-merger.md:9 | "Joe Tremblay's team of five, now called "Northway IT," is miserable." | Ch 02:65 and 33:43 say a six-person team. | S4 | "Joe Tremblay and his team of five" |
| MC-051 | 33-lost-in-transit.md:45 / 39-fixes-that-stick.md:33 | "The small, visible things got through: Northway joined the on-call rotation." / "a one-month pilot with Northway's network issues paging Halvorsen's on-call" | Ch 33 has on-call joining in the Day 1 big bang; Ch 39 has it piloted carefully. | S3 | In Ch 39, make it explicit this was the redo after Day 1: "When Halvorsen redid Northway's move into the on-call rotation after Day 1 (Chapter 33)..." |
| MC-052 | 33-lost-in-transit.md:81 / 34-stuck-and-amplified.md:43 | "which is the Trace ID from Chapter 6" / "One more field from Chapter 6 belongs here: the **hop limit**." | Ch 06:29 says Trace ID and Hop limit "arrive later"; Ch 33:25 and 33:31 introduce them; Appendix D:89 credits Ch 33. Ch 34:43 also re-explains Hop limit under "caches," where it doesn't belong. | S3 | 33:81: "which is the Trace ID from earlier in this chapter." 34:43: cut the paragraph (Hop limit is already covered at 33:25). |
| MC-053 | 38-packet-capture.md:58 vs 47-case-privacy-rule.md:32,77 | "DSCP: EF (stated) / AF11 (resourced)" | Ch 38's sample is the Ch 47 capture with different dates (Mar 4, 11, 20 vs Day 0, 14, 21) and a different resourced DSCP (AF11 vs BE). | S4 | Align Ch 38's sample to Ch 47: "DSCP: EF (stated) / BE (resourced)" and dates "Day 0, Day 14, Day 21". |
| MC-054 | 48-case-grudge.md:27 vs 48-case-grudge.md:128 | "| 7 | Week 3 | L8.4 | Joe | Tomás | Utterance |" | Frame 7 is 8.4 in the table and frame details (48:84), 8.2 in the stack trace. | S4 | Stack trace row: "7 / 8.4 / Cache". |
| MC-055 | 45-case-merger.md:85 / 48-case-grudge.md:11 | "Changes outside the calendar stopped within a month, because there was no longer a reason to make them." / "every change Joe's team proposes still takes twice as long as anyone else's" | Ch 45 (year two) closes as if Northway's changes normalized; Ch 48 (year three) says an extra security review, in force since year two, doubled them all along. Ch 45 never mentions it. | S3 | Add to 45:85: "Northway changes were still slower than anyone else's, for a reason nobody had traced yet (Chapter 48)." Makes 45 less neat and sets up 48. |
| MC-056 | 48-case-grudge.md:21 | "| 1 | Year -2 | L8 | Incident | Kenji | Event | Northway USB malware |" | Relative years ("Year -2," "Year -1") clash with the book's absolute "year one / two / three." | S4 | "Year 1" for frames 1 to 3, "Year 2" for frame 4. |
| MC-057 | 42-case-micromanager.md:5, 43-case-change-request-standoff.md:5 | "**Year one. Method: divide and conquer, then change management.**" | Style guide section 10 and 02:65 put network, systems, and helpdesk under Dana in year two; in these year-one cases she already runs the network bridge and chairs CAB. | S3 | Either one clause in 02:65 ("...under one operations manager, formalizing what Dana had been doing informally") or move 42 to year two. |
| MC-058 | 43-case-change-request-standoff.md:25 | "Third parties with inbound access to the payment-data segment, no compensating controls" | Year-one payment-data segment and audit predate the card-payment portal (02:67, year three). | S3 | "billing-data segment" in 43:25, 43:62. |
| MC-059 | 46-case-clinical-vs-it.md:9 / 47-case-privacy-rule.md:48 | "Owen Tremblay's team finds out during an internal privacy audit" / "Kestrel Ridge Health (Owen Tremblay, contract owner)" | Owen is "IT security manager" (02:75) but acts as policy owner (46), contract owner (47), and privacy-office liaison (36:50). Plausible, but drifting. | S4 | 47:48: "(Owen Tremblay, the hospital's contact for this schedule)". |

---

## D. Field tools

### Show commands vs Appendix C

**Status note (files changed during this review).** When I started, `make_show_commands.py` output equalled Appendix C byte for byte, so every gap was a generator bug. While I was writing, the script's key line was fixed on disk (now line 40, keyed on the whole command line), Chapter 18's `show ip route null0` block was removed, and Chapter 40's command became `layer9# show ip bgp neighbors <stakeholder> advertised-routes`. I reran the current script to a scratch copy: it now emits 99 blocks and every prompt line in chapters 01 to 40 appears in it, with nothing extra. The on-disk Appendix C has **not** been regenerated (it still differs, for example at the Ch 13 `show alerts false-positive` question). MC-062 to MC-064 below describe the committed Appendix C and close as soon as it's regenerated.

1. **Key collision (fixed on disk, not yet regenerated).** The old key, prompt plus two words, made `layer9# show ip ospf neighbor`, `show ip route decision`, and `show ip bgp ...` share `layer9# show ip`, and likewise for `layer8# show ip`, `layer8# show session`, `layer8# show environment`, `layer10# show rule-source`, `stack# show pdu`.
2. **Fence pairing (still present).** `re.findall(r"```\n(.*?)```")` treats the closing fence of a ```` ```mermaid ```` block as an opener, so Chapter 4's `show layer` block (04:167) is never seen. Harmless today only because Chapter 1 has a `show layer` block too.
3. **Scope.** Chapters 41 to 49 are excluded (`PARTS` stops at 40). They have no command blocks today, so nothing is lost.

| ID | File:line | Quote (exact) | Issue | Sev | Proposed correction |
|---|---|---|---|---|---|
| MC-060 | scripts/make_show_commands.py:40 | "key = " ".join(cmds[0].split())" | Fixed on disk during review. Remaining risk: `<args>` now count, so `show pdu <thing>` and `show pdu <pdu>` would be two commands. Low. | S4 | Optionally strip args: `key = re.sub(r"\s*<[^>]*>", "", " ".join(cmds[0].split()))`. Then regenerate Appendix C. |
| MC-061 | scripts/make_show_commands.py:30 | "for block in re.findall(r"```\n(.*?)```", text, flags=re.S):" | Mermaid fences break pairing; Ch 4 block lost. Will bite the first time a unique command follows a Mermaid chart. | S3 | `re.findall(r"^```[^\n]*\n(.*?)^```", text, flags=re.S | re.M)` and skip blocks whose opener has a language tag. |
| MC-062 | 52-appendix-c-show-commands.md:266 | "layer9# show ip route decision <topic>" | In the committed Codex it's printed under "Chapter 17" but defined at 18:112, and Ch 17's own `show ip ospf neighbor` is gone. Appendix A:46 correctly assigns it to 9.3. | S2 | Regenerate Appendix C with the on-disk script. |
| MC-063 | 52-appendix-c-show-commands.md:5 | "Every show command in the book, in the order it first appears, grouped by part." | Not true of the committed file. Missing: `layer8# show environment peer` (08:112), `layer8# show session state` (12:150), `layer8# show ip nat translations` (13:126), `layer9# show ip ospf neighbor` (17:133), the Ch 40 `show ip bgp ...` command (40:95), `stack# show pdu <thing>` (05:126), and the base `layer10# show rule-source` with its own questions (23:90). | S2 | Regenerate; add a lint check that fails when the committed Codex differs from the script's output. |
| MC-064 | 50-appendix-a-cheat-sheet.md:33 | "`show session state`" | Cheat sheet points to two commands the committed Codex doesn't contain (`show session state`, `layer8# show ip nat translations`). | S2 | Closes on regeneration. |
| MC-065 | 52-appendix-c-show-commands.md:12 | "stack# show layer" | Printed under Chapter 1 with Ch 35's wording; Ch 1 and Ch 4 versions differ (Ch 4 adds "What's the lowest sublayer I haven't checked yet?"). Three wordings of the most-used command. | S3 | Make 01:116, 04:167, 35:85 identical (use Ch 4's four lines; in Ch 35 keep "(Chapter 15)"). |
| MC-066 | 36-choosing-an-approach.md:114 | "stack# show pdu detail <thing>" | Ch 36's questions ("Which header is causing the trouble: tone, source, priority, scope?") differ from Ch 5's and are dropped from the Codex. Same for `layer10# traceroute <requirement>` (27:117 vs 37:114) and `diff org-chart actual-paths` (18:120 vs 37:91). | S4 | Either make repeats identical, or rename the later one (`stack# show pdu header <thing>`). |
| MC-067 | 52-appendix-c-show-commands.md (whole) | "Every show command in the book, in the order it first appears" | Chapter order is useless mid-meeting. Same name, different layer (`show policy-map` at 8 and 9; `show bgp neighbors` at 8 and 10; `show ip nat translations` at 8 and stack; `debug decode` at 8 and 10; `show storm-control` at 8 and stack; `traceroute` at all four prompts) is deliberate scale shift but unindexed. | S3 | Have the script also emit a one-page index table: Command, Prompt(s), Chapter(s). No prose cost. |
| MC-068 | 35-before-you-touch-anything.md:99 | "3. **Read the headers.** Src, Dst, Via, DSCP, Flags, Hop limit, Cache TTL. The fields you can't fill in are your next questions (Chapter 6)." | Omits Type and Checksum (both central to Ch 47) and Seq, Trace ID; order differs from the locked order (style guide 6). | S3 | "3. **Read the headers.** Src, Dst, Via, Type, DSCP, Hop limit, Flags, Cache TTL, Checksum. The fields you can't fill in are your next questions (Chapter 6, Appendix D)." |
| MC-069 | 54-appendix-e-capture-worksheet.md:32 | "Frame __: [Message / Directive / Rule], [layer] ([who] -> [who])" | Frame template omits Seq and Trace ID. Trace ID is the field that ties a ticket to its Rule (33:31). | S3 | Add `Seq:` after Flags and `Trace ID:` after Cache TTL. |
| MC-070 | 54-appendix-e-capture-worksheet.md:16 | "List every artifact in order: emails, tickets, documents, meeting notes, contract clauses, and conversations" | Ch 38:42 says the three-column note (observed / what I think it means / what else it could mean) is "the point." The worksheet doesn't have it. | S2 | Add a section 1b table: "What I observed / What I think it means / What else it could mean," three blank rows. |
| MC-071 | 54-appendix-e-capture-worksheet.md:11 | "- **Swap test:** would this carry on with different people?" | Ch 15 has three tests; worksheet uses one. | S4 | "- **Swap, recurrence, spread:** would it carry on with different people? Has it happened before? Does it happen elsewhere?" |
| MC-072 | 51-appendix-b-flowcharts.md:5 | "Four charts." | Chart 3 is a table. | S4 | "Three charts and a table." |
| MC-073 | 55-appendix-f-glossary.md (missing entries) | "**Swap test.** If you swapped the people and the conflict would carry on, it isn't a Layer 8 problem (Ch. 15)." | Method terms with no entry: layer hypothesis, problem statement, baseline, Seq, Trace ID, standard change, problem management, voice / exit / neglect, absorb, positive record, tunnel test. | S3 | Add one line each; layer hypothesis and Trace ID first. |
| MC-074 | 24-layer-10-1-physical.md:91 | "(Case study 18 is built around exactly this.)" | Source-book numbering; violates style-guide hard rule 7. Same at 28:86 ("Case study 20") and 29:88 ("Case study 22", which is now Chapter 46). | S2 | 29:88: "(Chapter 46, on clinical vs IT priorities, is built around this.)" 24:91 and 28:86: cut the parenthetical (no surviving case). |
| MC-075 | 48-case-grudge.md:7 | "Halvorsen's hardened server image blocks USB storage (chapter 11)" | Wrong chapter (the USB control is in Ch 36:66) and lowercase. | S3 | "(Chapter 36)" |
| MC-076 | 48-case-grudge.md:49 | "waiting for a positive record that nobody published (chapter 18)." | Positive records and negative caches are Ch 34. | S3 | "(Chapter 34)" |
| MC-077 | 26-layer-10-3-network.md:63 | "which is why you need the rule-source table (chapter 4) alongside the routing map." | Rule-source table is Ch 23; lowercase. | S3 | "(Chapter 23)" |
| MC-078 | 55-appendix-f-glossary.md:177 | "**Null0 route.** A black hole where requests go in and nothing comes out." | Chapter 18's `show ip route null0` command was removed during this review; the glossary entry still points to Ch 18. Fine if Ch 18's prose still covers null routes (18:50 does). | S4 | No change needed; recheck after the Ch 18 edit settles. |

### Consistency checks that passed

- Appendix D sublayer names and data types match the style guide's locked table and Chapter 5.
- Appendix D header diagram and field order match Chapter 6 and style guide section 6.
- Appendix A and Appendix B Chapter numbers (16 to 23, 35 to 40) are correct.
- Glossary chapter pointers checked for every Part V to VII term; all correct.
- Appendix B Chart 4 matches Chapter 39's compensating control vs exception logic and Chapter 40's "broken rule" tests.

### Navigability during a meeting

Appendix A is the only tool that works mid-meeting, and it's four tables deep before "Choosing an approach." Suggest moving "Never" and "Before anything else" to the top as a box, and the layer tables after the approach table. Appendix C needs the index (MC-067). Appendix B's Chart 1 is the right size for a meeting; Chart 2 is too abstract to use live without the worksheet.

### Standalone downloads (all generatable from existing text)

| Item | Source | Form |
|---|---|---|
| Survival Kit | Appendix A | One double-sided PDF card |
| Command Codex | Appendix C via the fixed script | Plain-text `.txt` CLI reference plus the index table |
| Field Kit worksheet | Appendix E plus MC-008, MC-069, MC-070 | Fillable Markdown and DOCX |
| Triage and rule charts | Appendix B Charts 1 and 4 | SVG/PNG posters (Mermaid renders directly) |
| Full stack and header | Appendix D | One-page poster |
| Where it usually goes | Ch 40:64 escalation table | Wallet card |
| Decision memo | Ch 40 six rules and Tomás's example | One-page template |
| Exception register | Ch 39 PCI worksheet fields plus expiry | Spreadsheet template |
| Incident comms standard | Ch 42 (comms lead, 20-minute cadence, leadership template) | One-page template |
| Decision trace | Ch 37 five-field table | Spreadsheet template |

---

## Counts

| Severity | Count |
|---|---|
| S1 | 0 |
| S2 | 21 |
| S3 | 36 |
| S4 | 21 |
| Total | 78 |

Note: other edits landed in the repo while this review was running (the script, Ch 13, Ch 18, Ch 40 at least). Line numbers and quotes are from my read of each file. Re-verify any finding whose quote no longer matches before acting on it.
