# 9.2 Data Link: The Thing in the Handoff

*Boundaries and Handoffs*

The ticket has been reassigned four times.

The systems team built a new server and opened a ticket for the network team: "New server needs network connectivity." The network team kicked it back: "Missing info. Which VLAN? How many NICs? Bonded?" Systems filled in the VLAN and sent it back. Network kicked it back again: "Need rack and port location." Systems added the rack. Network asked whether the NICs should be in an LACP bundle. By then, the systems engineer had stopped replying, and the network engineer had started telling people that systems "never gives us what we need."

Nobody in that thread was lazy. Each team had a complete, sensible idea of what a finished request looks like. They just didn't have the same idea, and nobody had ever written either one down.

That's 9.2. The work is fine on both sides. It gets dropped at the boundary.

## What lives at this layer

9.2 is where teams meet. It covers how the org is divided up, and how work crosses those divisions.

- **Team boundaries.** Who's on which team, and what each team owns.
- **Reporting lines.** The org chart, including the dotted lines.
- **Ownership seams.** The places where one team's responsibility ends and the next one's begins, and the work that falls in the gap.
- **Handoffs.** Every point where work leaves one team and enters another.
- **Interaction modes.** How two teams are supposed to work together: closely, through a defined service, or not much at all.

## Who owns this layer

- **Directors** and whoever draws the org chart own the boundaries.
- **Team leads** own their side of each handoff: what they send, what they'll accept, and how fast they respond.
- **The seams themselves are usually unowned.** Work that sits between two teams belongs to neither by default, which is why it's where conflict collects.

Team leads have more control at this layer than almost anywhere else in the stack. You can't move the boundary, but you can define your side of every handoff, today, without anyone's permission.

## The networking analogy

### Teams are broadcast domains

Inside a VLAN, every broadcast reaches every host. Across a VLAN boundary, nothing crosses unless something routes it.

Teams work the same way. Inside a team, information spreads almost for free: the standup, the team chat, overheard conversations, the shared on-call channel. Everyone just knows things. Across a team boundary, none of that happens. A decision announced in your team's chat doesn't reach the team next door unless someone deliberately forwards it.

**What this predicts:** a lot of cross-team conflict is one team assuming the other knows something that was only ever broadcast inside their own VLAN. "We told everyone" usually means "we told everyone in our broadcast domain." The fix is a router: someone whose job it is to forward the right updates across the boundary.

### Stuck in EXSTART: the MTU mismatch

Here's a fault every OSPF engineer has met at least once. Two routers see each other's hellos. They reach 2-WAY. They start exchanging database descriptions to build a full adjacency, and then they get stuck. `show ip ospf neighbor` shows the neighbor sitting in EXSTART or EXCHANGE, retrying, never reaching FULL. No routes ever get exchanged.

The usual cause is an MTU mismatch. Each side's database description packets announce its interface MTU, a router refuses a neighbor claiming a bigger MTU than its own, and the exchange can never finish. Everything else is configured correctly. The routers are perfectly willing. They just have different ideas about how big a frame is allowed to be.

That's the ticket at the top of this chapter. Systems and network can see each other. They're in the same meetings, they're friendly enough, they even report to the same manager now. But every handoff gets stuck partway, because each team has a different definition of a complete request. The exchange retries, and retries, and never reaches FULL.

**What this predicts:**

1. **More hellos won't fix it.** Team-building, more meetings, and "just talk to each other" are hello packets. These teams already see each other. The adjacency is failing at a later stage.
2. **You have to match the MTU.** Both sides need to agree, in writing, on what a complete handoff contains.
3. **Watch out for `ip ospf mtu-ignore`.** There's a command that tells OSPF to ignore the mismatch and form the adjacency anyway. It works, until a big packet comes along and gets silently dropped. The org version is one team quietly absorbing incomplete handoffs, filling in the gaps themselves, and never saying so. It looks like it's working. It's actually hiding the mismatch until the day the person who's been compensating goes on vacation.

### Dual reporting is a native VLAN mismatch

On an 802.1Q trunk, traffic for the native VLAN travels untagged. If the two ends of the trunk disagree about which VLAN is native, untagged traffic from one VLAN comes out the other end in a different one. Things leak between VLANs, nothing obviously breaks, and the switches may log a native VLAN mismatch that nobody reads.

Dual reporting lines work like that. Someone with a solid line to one manager and a dotted line to another gets work from both. Explicit requests are like tagged traffic: everyone knows which line they belong to. But a lot of work arrives untagged: "can you just look at this," "it'd be great if," "when you get a minute." Each manager quietly assumes their untagged requests are the native ones, the ones that take priority by default. The person in the middle gets traffic leaking between their two jobs and absorbs the conflict.

**What this predicts:** tag everything. Any work that could belong to either line should say which line it's on. And the two managers need to agree on the default, explicitly, together, so the person in the middle isn't the one deciding which of their bosses to disappoint.

> **Where the analogy breaks:** Network boundaries are crisp. Team boundaries are fuzzy: people belong to several groups at once, work spans teams, and "who owns this" is often a matter of opinion. Teams also have feelings about their boundaries. Move a VLAN and nobody minds. Move a team boundary and people grieve, defend territory, and remember. Finally, a native VLAN mismatch hurts the network. A dual reporting mismatch hurts a person, which is a much bigger deal.

## The theory behind it

### Conway's Law

In 1968, Melvin Conway argued that any organization that designs a system will produce a design whose structure copies the organization's communication structure (Conway, 1968). His own example: five people built a COBOL compiler with five phases, and three built an ALGOL compiler with three.

Researchers have tested this as the **mirroring hypothesis**. A study comparing pairs of similar software products found that products built by loosely coupled organizations, like distributed open-source communities, tended to be more modular than products built by tightly coupled commercial teams (MacCormack et al., 2012). A later review found support for mirroring in most of the studies it looked at, with some interesting exceptions (Colfer & Baldwin, 2016).

For 9.2, here's my extension, not Conway's: **teams tend to fight along the seams of the org chart.** The friction concentrates exactly where one team's work meets another's. If you want to know where the next fight will be, look at where the handoffs are.

### Types of interdependence

James Thompson described three ways that units in an organization can depend on each other, each harder to coordinate than the last (Thompson, 1967):

| Type | What it means | IT example | Coordinates best by |
|---|---|---|---|
| Pooled | Units share a resource but don't otherwise interact | Two teams drawing from the same budget | Standard rules (and that's mostly 9.1) |
| Sequential | One unit's output is the next unit's input | Systems builds the server, network connects it | A plan and a clear handoff spec |
| Reciprocal | Work goes back and forth repeatedly | Designing a new data center network with the systems team | Mutual adjustment: people working it out together |

The useful insight is that each type needs a different kind of coordination, and conflict shows up when the coordination doesn't match the dependency. A sequential dependency run by mutual adjustment ("just ping me when you need something") ends up in endless back-and-forth. A reciprocal dependency run by tickets ("submit a request and we'll get to it") ends up with nobody able to design anything.

### Team Topologies

Matthew Skelton and Manuel Pais built a practical vocabulary for this in *Team Topologies* (Skelton & Pais, 2019). They describe four types of team (stream-aligned, enabling, complicated-subsystem, and platform) and three ways teams can interact:

- **Collaboration:** two teams working closely together for a period, usually to discover something new. High bandwidth, high cost.
- **X-as-a-Service:** one team provides something to another through a clear interface, with minimal back-and-forth.
- **Facilitating:** one team helps another build a capability, then steps back.

Two of their ideas are especially useful for conflict. First, the interaction mode should be **explicit**: both teams should know which mode they're in. A lot of friction comes from one team thinking it's in collaboration mode while the other thinks it's providing a service. Second, collaboration is expensive and should usually be **temporary**. Two teams collaborating indefinitely is often a sign that the boundary is in the wrong place.

They also talk about a team's **API**: what the team offers, how to request it, and what the team needs from you. That's the written MTU.

### Handoffs lose information

Mary and Tom Poppendieck, writing about lean software development, described handoffs as a source of waste, because every handoff loses some of the knowledge that the sending team had and never wrote down (Poppendieck & Poppendieck, 2003). The receiving team gets the request, not the context.

> **Evidence check (E2, E3, E4):** Conway's Law and the mirroring hypothesis have decent empirical support, with known exceptions, notably open-source projects. Reading it as a map of where conflict collects is my extension. Thompson's interdependence types are a classic, widely used framework. Team Topologies is a practitioner framework: built from experience rather than controlled studies, widely adopted, and consistent with the research above.

## In the packet

At 9.2, a Directive picks up its **Assignment**: which team owns it, and what has to cross each boundary for the work to happen. In header terms, this writes **Dst**, who actually has to act. A Directive with the wrong Dst is like a frame sent to the wrong MAC address on a shared segment: everyone sees it, and nobody picks it up.

The most common cross-layer failure that starts here is the answer that comes back by a different path. A request crosses the boundary one way, through a ticket, and the reply comes back another, through a manager or a hallway conversation, and lands with someone who never saw the request and has no state for it. Stateful devices drop traffic like that, and so do people. Chapter 33 covers asymmetric routing across layers.

## Failure symptoms

| Symptom | Likely fault | Network equivalent |
|---|---|---|
| Tickets bounce between teams for "missing info" | Different definitions of a complete handoff | OSPF stuck in EXSTART on an MTU mismatch |
| "We told everyone" and the other team never heard | Information broadcast within one team only | Broadcast that never crosses the VLAN boundary |
| Work that nobody owns sits for weeks | Unowned seam | Traffic to a subnet with no route |
| One person quietly fixes every incomplete request | One team absorbing the mismatch | `ip ospf mtu-ignore` |
| Someone with two bosses is always in trouble with one of them | Untagged work on a dual reporting line | Native VLAN mismatch |
| Two teams "collaborating" forever on routine work | Wrong interaction mode | Running a full mesh where a hub would do |
| Fights always happen between the same two teams, whoever's on them | Seam in the org chart | Conway's Law |

## Show commands

```
layer9# show vlan brief
! Who's actually on which team, as opposed to the org chart?
! What does each team own? Is anything owned by no one?
! What gets broadcast inside my team that the next team needs?
```

```
layer9# show ip ospf neighbor
! Which teams do we hand work to, and receive work from?
! Which of those handoffs reliably complete, and which keep bouncing?
! What mode are we supposed to be in with each team? Do they agree?
```

```
layer9# diff handoff-spec <team-a> <team-b>
! What does my team think a complete request looks like?
! What does their team think? Has anyone ever written either down?
! Who's quietly filling in the gaps?
```

## Fixes

### What you can do

**Write your team's API.** One page: what your team provides, how to ask for it, what information you need in a request, and how long it usually takes. You don't need permission, and once it exists, point people to it. In my experience, it's the most effective fix at this layer.

**Agree on "ready" with each neighbor.** For your busiest handoffs, sit down with the other team and agree on what a complete handoff contains. Then turn it into a ticket template with required fields. You're matching the MTU.

**Name the interaction mode.** Ask the neighboring team directly: "Are we collaborating on this, or are you providing it to us as a service?" If it's collaboration, agree on how long. If it's a service, agree on the interface.

**Route across the boundary on purpose.** Decide who on your team is responsible for forwarding relevant updates to which neighboring teams. Changes, outages, decisions: if they affect the team next door, someone forwards them.

**Stop running `mtu-ignore`.** If someone on your team is silently fixing every incomplete request, thank them, and then make the mismatch visible. Their work is valuable, but it's hiding a fault that will surface the day they're out.

**Tag dual-line work.** If you have two bosses, ask each request which line it's on. If you manage someone with two bosses, agree the defaults with the other manager directly, and tell the person in the middle what you agreed.

> **Check your own team:** Pull the last ten tickets your team kicked back to another team. How many were kicked back for information your team never asked for in writing?

### What to escalate

- **Unowned seams.** Work that consistently falls between teams needs someone with authority over both to assign it. Bring examples and the cost of the delays.
- **Dual reporting conflicts.** If the two managers can't agree on defaults, it goes to whoever they both report to, or to whoever designed the dual line.
- **Boundaries in the wrong place.** If two teams are permanently in collaboration mode on routine work, or a reciprocal dependency is split across two teams with different managers and metrics, that's a structural question for the director. Bring the evidence: the bounce rate, the delays, the incidents.

> **Swap test:** Before the consolidation, the network and systems teams had separate managers, and the server build handoff bounced constantly. After it, with one manager over both, it still bounced. The Northway engineers, brought in new, hit the same bounces within a week. Different people, same failure. The fault was a handoff spec that had never been written. Not the people, and not the reporting line.

## Scenario

When Linda consolidated network, systems, and helpdesk under Dana, part of the pitch was ending the server build fights. One manager, one team, no more "network vs systems." Dana believed it.

Six months later, server builds for the Northway integration are bouncing worse than ever. A typical ticket goes back and forth four times before anyone touches a switch. The systems engineers think the network team is hiding behind process. Marcus thinks the systems team sends half-finished requests and expects the network team to guess the rest.

**The wrong first guess:** Dana reads it as residual friction between Marcus and Grace, the old rivalry from before the consolidation. She's planning a team-building session. More hellos.

**Swap test:** Priya points out that the two new Northway engineers, who don't know any of the history, are hitting the same bounces. And when she looks back at tickets from before the consolidation, the bounce rate was about the same. Different people, different reporting line, same fault.

**`diff handoff-spec`:** Priya and Ana, a senior systems engineer on Grace's team, sit down for half an hour and each write what their team considers a complete server connectivity request.

The systems list: server name, location, VLAN, "needs network." That's what they've always sent, because in their heads, the network team knows which ports are free and how the racks are wired.

The network list: server name, rack and U position, number of NICs, speed, bonded or not, LACP mode, VLANs per NIC, IP addressing, whether it needs anything at the firewall, and the target date.

Neither list is unreasonable. They just don't match: an MTU mismatch that's been there for years. For most of that time, it was hidden by Derek, the network engineer who left in year one (his legacy turns up at 8.3, Chapter 10). He used to walk over to the server room and work out the missing details himself. He was running `mtu-ignore`, and when he left, the mismatch surfaced.

**The fix:** Priya and Ana turn the network list into a ticket template with required fields, and add a short "why we need this" note under each one, so the systems team understands what the fields are for. They agree a turnaround: network responds within two business days of a complete request.

For the bigger builds, the ones where the design isn't settled yet, they agree something different. Those are reciprocal work, not sequential, so they get a 20-minute joint design call before anyone opens a ticket. That's collaboration mode, used on purpose and time-boxed.

**What gets escalated:** Dana makes the template mandatory, and gets the ticketing admin to enforce the required fields. Priya and Ana couldn't do that themselves.

**Verification:** Over the next two months, Priya tracks the bounce rate. It drops from an average of four reassignments per server build to under one. Dana cancels the team-building session. Marcus and Grace never had the conversation she'd planned for them, and didn't need it.

## Key takeaways

- Teams are broadcast domains. What's common knowledge inside one is unknown next door, unless someone deliberately routes it across.
- Handoffs that keep bouncing are usually an MTU mismatch: two teams with different definitions of "complete." More meetings won't fix it. A written spec will.
- Someone silently absorbing incomplete handoffs is running `mtu-ignore`. It hides the fault until they're gone.
- Match the coordination to the dependency: specs for sequential work, working together for reciprocal work, and make the interaction mode explicit.
- Dual reporting lines leak untagged work. Tag the work, and get the two managers to agree on defaults.
