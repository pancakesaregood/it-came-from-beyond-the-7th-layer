# 9.5 Session: The Committee That Would Not Decide

*Governance and Decision Rights*

Two people walk out of the same meeting. One of them is sure a decision was made. The other is sure it's still under discussion. A week later, one has started the work, the other finds out, and the conversation that follows is the angriest either of them has had all year.

Neither of them was lying. Neither of them misheard. The meeting just never established who had the authority to decide, so one person heard a decision and the other heard a recommendation. The session was never properly set up, so it couldn't be properly closed.

That's 9.5. It's where work gets authorized, where decisions get made, and where many of the most bitter conflicts in IT start, because two people both believe the final call is theirs.

## What lives at this layer

- **Governance.** CAB, steering committees, architecture review boards, security reviews: the formal bodies that approve things.
- **Approvals.** Who has to sign off on what, in what order.
- **Decision rights.** Who actually gets the final say on a given kind of decision. Often unwritten.
- **Process lifecycle.** How work gets opened, tracked, and closed, including how projects get killed.
- **Change types.** Which changes need full review, which are pre-approved, and what happens in an emergency.

## Who owns this layer

- **Process owners** own specific processes, like change management or project intake.
- **The CAB chair** or equivalent owns how change approval actually runs.
- **Leadership** owns decision rights: who gets to decide what. When decision rights are unclear, it's almost always because nobody above the people in conflict has said.

A lot of 9.5 problems sit in the gap between process owners, who own *how* things get approved, and leadership, who own *who* approves them.

## The networking analogy

### Half-open sessions

A TCP connection starts with a three-way handshake: SYN, SYN-ACK, ACK. Between the second and third step, the server holds the connection in a half-open state, using memory in its connection table while it waits. Normally that lasts milliseconds. In a SYN flood, an attacker sends a huge number of SYNs and never completes them. The server's table fills up with half-open connections, and legitimate connections start getting refused.

Orgs get SYN-flooded by their own undecided requests. Every proposal, change request, or question that's been raised but not answered is a half-open session sitting in someone's table. It takes up attention, gets brought up in meetings, generates follow-ups, and blocks the work that depends on it. When enough of them pile up, approvers stop being able to process anything new. The queue is full of requests nobody ever closed, and most of them were fine.

**What this predicts:**

1. **Every request needs a timeout.** Servers time out half-open connections. Org requests should have a decision date.
2. **Silence needs a defined meaning.** In some orgs, no answer means no. In others, it means proceed. Both can work, but only if everyone knows which one applies. "If there are no objections by Friday, this goes ahead" turns silence into a decision.
3. **Closing is a decision too.** "No," "not now, revisit in Q3," and "yes" all close the session. "Still being looked at" doesn't.

### Control plane and data plane

A router's control plane runs the routing protocols and makes decisions. The data plane forwards packets. If too much traffic gets punted to the control plane, the CPU saturates, routing protocols start to flap, and forwarding suffers even for traffic that never needed the CPU. That's why routers use **control plane policing**: only the traffic that actually needs the control plane gets there, and the rest is switched in hardware.

Governance is the org's control plane. It's essential, and it's also expensive and slow. If every change, however routine, gets punted to CAB, the CAB saturates, meetings run long, approvals take weeks, and the work that actually needs careful review gets the same rushed five minutes as a routine patch.

**What this predicts:** keep routine decisions off the control plane. **Standard changes**, ones that are low-risk, well understood, and done the same way every time, should be pre-approved and handled in the fast path. Full review is for changes that are new, risky, or unusual. A CAB that reviews fewer things can review them better.

### CLOSE_WAIT: the project that never ended

When the remote end of a TCP connection closes, the local side goes into CLOSE_WAIT, and it stays there until the local application calls close. If the application never does, the socket just sits in CLOSE_WAIT, holding resources forever. A server with thousands of them is leaking, and nobody notices until something runs out.

Orgs are full of projects in CLOSE_WAIT. The business stopped caring months ago. The sponsor moved on. But nobody formally closed the project, so it still has people assigned, still shows up in status reports, and still has a meeting every other week. It's holding resources that other work needs, and because nobody ever made the decision to end it, nobody feels able to.

**What this predicts:** projects need explicit endings. Killing a project is a decision someone with authority has to make and announce. Until they do, it'll keep holding its share of the PoE budget (9.1).

> **Where the analogy breaks:** TCP has a spec. Everyone agrees what SYN, ACK, and FIN mean. Orgs don't, which is exactly the problem: the same meeting can be a decision to one person and a discussion to another. Governance also exists partly for reasons a router never has, like accountability, auditability, and making sure the right people were asked. A process can look inefficient and still be doing its real job, which is often to make sure someone can show later that the decision was made properly.

## The theory behind it

### Who has the D?

Paul Rogers and Marcia Blenko at Bain studied decision-making in large companies and found that a lot of organizational dysfunction came from unclear decision roles (Rogers & Blenko, 2006). Their framework, RAPID, separates who **recommends** a decision, who has to **agree** (a veto, usually for legal or regulatory reasons), who **performs** it, who gives **input**, and, most importantly, who **decides**. Their central point is in the title of their article: before you argue about a decision, find out who has the D.

Most IT orgs use RACI instead (responsible, accountable, consulted, informed). It's a useful conversation tool, with one rule that matters more than the rest: **exactly one person is accountable.** A RACI with two A's on the same row is a decision rights conflict written down in advance.

### Change approval and performance

ITIL treats change management, which it now calls change enablement, as balancing risk against speed. It distinguishes **standard changes** (pre-authorized, low-risk, repeatable), **normal changes** (assessed and authorized case by case), and **emergency changes** (authorized quickly when there's urgent need), and it lets orgs assign different change authorities for different types (AXELOS, 2019).

The DORA research program, summarized in *Accelerate*, looked at this from the outside. In large-scale surveys of technology teams, approval by an external body like a CAB was associated with worse software delivery performance (longer lead times, less frequent deployment, slower recovery) and wasn't associated with a lower change failure rate (Forsgren et al., 2018). Peer review and lightweight approval within the team did better.

That doesn't mean "get rid of CAB." It means heavyweight approval of every change isn't buying the stability it's supposed to, and that keeping routine changes on the fast path is supported by the evidence.

### Two kinds of decision

Jeff Bezos, in a letter to Amazon shareholders, described two kinds of decision. Some are **one-way doors**: consequential and hard to reverse, so they deserve slow, careful process. Most are **two-way doors**: if you get them wrong, you can walk back through. Those should be made quickly, by individuals or small groups, and his warning was that big organizations tend to apply the heavy one-way-door process to everything (Bezos, 2016).

It's a corporate letter, not research, but it's a useful sorting question for governance. A core switch replacement is a one-way door. A new VLAN on an access switch usually isn't.

> **Evidence check:** DORA's findings come from large-scale survey research. It's strong and widely replicated, but it's correlational and self-reported, so treat it as good evidence of a pattern, not proof of cause. RAPID and RACI are practitioner tools. ITIL is a practitioner framework. The one-way and two-way door idea is a heuristic from one executive.

## In the packet

At 9.5, a Directive picks up its **Decision**: who approved it, and under what authority. In header terms, this writes **Src**. It's the field people most need when they want to question a Directive, and the one most often stripped on the way down ("it's been decided").

Decisions also carry a **Cache TTL**: how long receivers keep acting on a PDU. Network people know this mechanism from DNS records and ARP entries, which have lifetimes in seconds. A resolver keeps using a cached answer until it expires, whether or not the source has changed. A Rule's Cache TTL might be its review date. A Directive's is however long the decision stays valid. A Message's is how long the receiver remembers it, which can be a very long time when the Message was a bad one.

Don't confuse it with IP's TTL field, which despite the name is a hop count. That one has its own field here, Hop limit, in Chapter 33. This book never uses bare "TTL."

The most common cross-layer failure that starts here is a decision that outlives the conditions that justified it. An emergency approval rule written after a bad outage stays in force for years after the risk has changed. Because it's Layer 9 policy, people treat it as permanent, and because it was written in a crisis, it often encodes a grudge. Chapter 34 covers stale caches at every layer, and how to expire them.

## Failure symptoms

| Symptom | Likely fault | Network equivalent |
|---|---|---|
| Two people both sure they had the final say | Undefined decision rights | HSRP split-brain: both routers active |
| Requests "still being looked at" for months | No timeout, no close | Half-open sessions filling the table |
| CAB meetings run long and approve everything anyway | Routine changes on the control plane | Everything punted to the CPU |
| Approvers waiting on each other | Circular approval dependency | A deadlock |
| A project nobody believes in still has a weekly meeting | No explicit ending | Socket stuck in CLOSE_WAIT |
| Same change type takes three days one month, three weeks the next | No standard change path | No fast path |
| A RACI with two A's on one row | Disputed accountability | Duplicate router IDs |

## Show commands

```
layer9# show decision-rights <topic>
! Who gets the final say on this? Is that written down anywhere?
! Who has to agree, who gives input, who just needs to know?
! Is this a one-way door or a two-way door?
```

```
layer9# show sessions half-open
! What decisions are we waiting on right now?
! How long has each one been open? Does it have a decision date?
! What does silence mean here: no, or go ahead?
```

```
layer9# show change-approvals pending
! What's waiting for approval, and from whom?
! Which of these changes are routine enough to be standard changes?
! Is any approval waiting on another approval that's waiting on this one?
```

## Fixes

### What you can do

**Ask "who decides?" first.** At the start of any meeting where something needs deciding, ask who's making the call. It feels awkward the first time. It saves enormous pain later. If nobody knows, that's your finding: you've just found a missing decision right before it caused a fight.

**Close sessions explicitly.** End decision meetings by stating the decision, who made it, and what happens next, and send it in writing. For your own requests, set a decision date: "I'd like a decision by the 20th. If I don't hear objections by then, I'll go ahead."

**Keep a decision log.** A simple running record of decisions, who made them, when, and why. When the "I thought we decided" argument starts, you have the record.

**Propose standard changes.** If your team keeps taking the same low-risk change to CAB, gather the evidence (how many times you've done it, how many failed) and propose it as a standard change. You're moving it to the fast path with data, which is how CAB members want to be asked.

**Sort one-way from two-way doors.** When you propose something, say which kind it is. "This is easy to reverse, so I'd suggest we just try it" is a different request from "this will be hard to undo, so let's get it right."

**Close your own dead projects.** If something on your team's list is in CLOSE_WAIT, say so to whoever can end it. Bring a recommendation: "Nobody's asked about this in four months. I suggest we close it and free up Priya's time."

> **Check your own team:** How many half-open sessions are sitting with your team, waiting on you? Your team's undecided items are someone else's blocked work.

### What to escalate

- **Overlapping approval authorities.** When two bodies both have to approve something and their processes don't fit together, only someone above both can fix the sequence.
- **Missing decision rights.** When the same "who decides" fight keeps happening, leadership needs to assign the D. Bring the examples, and suggest who should have it.
- **Governance as the bottleneck.** If approval times are causing real harm, escalate with data: lead times, how many changes are routine, what's waiting. Frame it as protecting governance for the changes that need it.
- **Zombie projects.** Projects can usually only be killed by whoever sponsored them.

> **Swap test:** In the scenario below, if Kenji left and someone else took his role, would the change still have sat for three weeks? Yes. The delay came from two approval processes that each waited for the other, and anyone in Kenji's seat would have been stuck in the middle of them.

## Scenario

Halvorsen needs a site-to-site connection to Northway's main office, which means new firewall rules on Halvorsen's edge. Marcus writes the change request and submits it to CAB.

Since the audit, any change to firewall rules also needs a security review from Hélène Gagnon's team. Kenji Sato, the security engineer, sits in both worlds: he reports to Dana, with a dotted line to Hélène. He's the one who'd do the review.

The change sits for three weeks.

Marcus's view: Kenji's stalling. Every time Marcus asks, Kenji says it's "in the queue." Marcus has started saying, in meetings, that security is where changes go to die.

Kenji's view: he can't start the review, because Hélène's process says security reviews **scheduled** changes, and it isn't scheduled. Meanwhile, the CAB won't schedule it, because CAB's rule since the audit is that firewall changes need security sign-off before they get a slot. Kenji's caught between two bosses' processes, and he's tired of being the face of the delay.

**The wrong first guess:** Marcus thinks Kenji is the bottleneck. Dana, who manages them both, is starting to wonder whether Kenji is overloaded or disengaged.

**Swap test:** Kenji pulls the last five firewall changes since the audit. Every one of them sat for two to four weeks, and the delays didn't depend on who submitted the change or who reviewed it. Different people, same wait. Something structural is holding the session half-open.

**Tracing the path:** Kenji and Marcus sit down with both processes side by side.

- CAB: firewall changes need security sign-off before CAB will schedule them.
- Security: reviews start once a change is scheduled.

Each process is waiting on the other. It's a deadlock, and it's been resolving itself, slowly, only because someone eventually gets frustrated enough to call someone senior, who quietly breaks the loop for that one change. Nobody ever fixed the loop itself.

**What they can do:** Marcus apologizes to Kenji for the "where changes go to die" comment, which is a Layer 8 repair (8.3, Chapter 10, covers trust repair after an unfair accusation). Then the two of them write up the deadlock on one page, with the last five changes, how long each one waited, and a proposed fix.

**What gets escalated:** Kenji brings it to Dana and Hélène together, which matters, because they own the two halves of the loop. The fix they agree on:

- Security review happens **first**, as soon as a firewall change is submitted, with a target of three business days.
- CAB treats the security sign-off as an input, and schedules as soon as it arrives.
- Kenji and Marcus draft a short list of routine rule types (like opening a standard port between two known internal application tiers) that can be pre-approved as standard changes. Hélène signs off on the list.

Who's ultimately accountable for firewall rules in general, Marcus's team, Kenji, or Hélène, is a bigger question, and it stays unsettled for now.

**Verification:** The next three firewall changes clear security and CAB in under a week. Two of the following month's rule requests go through as standard changes without touching CAB at all. Marcus stops making jokes about security in meetings, and Kenji notices.

> **Above your pay grade:** Some governance exists because a law, a regulator, an auditor, or a contract requires it. Those controls are Layer 10 constraints, and the fix is never to route around them, however slow they are. If you're being pressured to skip a required control, or you see others doing it, raise it with your manager or with compliance. You can push to make a required process faster. You can't make it optional.

## Key takeaways

- Many bitter IT conflicts are decision rights faults: two people who both believe the final call is theirs. Ask "who decides?" before you argue about what to decide.
- Undecided requests are half-open sessions. Give them decision dates, define what silence means, and close them explicitly.
- Governance is the control plane. Keep routine, low-risk changes on a pre-approved fast path so review time goes where it matters.
- The research suggests heavyweight external approval of every change doesn't buy stability.
- Projects need explicit endings. A project nobody's closed keeps holding people.
