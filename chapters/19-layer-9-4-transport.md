# 9.4 Transport: Escalation From Beyond

*Channels and Escalation Paths*

The ticket says the change is Thursday. The Teams thread says it moved to Friday. The email from the operations director says "ASAP." The notes from Monday's meeting say "pending CAB." Four channels, four answers, and three teams each acting confidently on a different one.

When it goes wrong on Thursday night, nobody will say "our channels gave conflicting answers." They'll say "the network team didn't tell us," and "operations doesn't read their email," and "apps never updates the ticket." Three people problems, all built on one transport problem.

Chapter 8 covered one person choosing the wrong medium for one conversation (8.1). This is the org version: what channels exist, which one counts, how urgency gets signaled, and whether the escalation path actually works when someone needs it.

## What lives at this layer

- **Channels.** Meetings, email, chat, tickets, phone, shared documents, status pages. Each one carries a different kind of traffic, with different speed and reliability.
- **The system of record.** The channel that's authoritative for a given kind of information. Often undeclared.
- **Priority signals.** How the org marks something as urgent: P1 tickets, "URGENT" in a subject line, a call from a VP.
- **Intake.** Where requests come in, and whether anyone's watching.
- **Escalation paths.** The route a problem takes when the normal path isn't working, especially after hours.

## Who owns this layer

Usually nobody. Channels grow by accident: someone set up a chat workspace, someone else started a shared mailbox, a third team made their own request form. Nobody designed the whole.

- **Service management or IT operations** typically owns the ticketing system and the priority definitions.
- **Team leads** own their team's intake: where requests to them should go and who watches it.
- **Leadership** owns the escalation policy, and should own the rule for what counts as urgent.

This is a layer where team leads and IT ops can fix a lot without asking permission, and where the fixes tend to stick.

## The networking analogy

### Which answer is authoritative?

DNS has an elegant answer to "which answer is true?" For any zone, there's an **authoritative** server. Everyone else is a resolver with a cache. A cached answer might be current, or it might be stale, depending on the TTL and when it was fetched. When two resolvers disagree, you don't argue about which one is right. You ask the authoritative server.

Most orgs have no authoritative server for anything. The ticket, the chat thread, the email, and the meeting notes are all caches, holding whatever was true when someone last wrote to them, with no TTL and no indication of which one is the source. When they disagree, people pick whichever one they saw last, and then argue about who failed to communicate.

**What this predicts:** declare a system of record for each kind of information. Requests live in the ticket. Changes live on the change calendar. Incident status lives on the status page or the incident channel. When something changes in a chat conversation, someone updates the authoritative source, and everyone else points to it rather than restating it. Conflicts about "who said what" mostly disappear, because there's one place to check.

### When everything is marked EF

QoS depends on most traffic **not** being priority. Voice gets marked EF and goes into the priority queue because it's a small share of the traffic and it's sensitive to delay. If every application marks its traffic EF, the priority queue fills up, the policer on the priority queue starts dropping, and voice ends up worse off than if nobody had marked anything.

That's why networks set a **trust boundary**. Instead of believing whatever markings the endpoints send, the network re-marks traffic at the edge based on what it actually is.

Orgs have priority inflation for the same reason networks would without a trust boundary. If marking your request P1 gets it handled faster, everyone learns to mark everything P1. Soon most tickets are "critical," the real emergencies wait in line with everything else, and the helpdesk starts triaging by who yells loudest, which is a priority scheme that rewards yelling.

**What this predicts:**

1. **Priority has to be defined by what the problem is, not by how the requester feels about it.** The usual definition combines impact (how many people or how much business is affected) and urgency (how fast it gets worse).
2. **Someone has to own the trust boundary.** Requesters can say what's wrong. The team receiving the request should set the priority, using the definition.
3. **Police the priority queue.** If more than a small fraction of requests are marked top priority, the definitions aren't being applied.

### Syslog to a server that doesn't exist

Every network engineer has found a device sending syslog to a logging host that was decommissioned years ago. The device is dutifully sending messages. They're UDP, so there's no acknowledgment. Nobody receiving them knows they're missing, and nobody sending them knows they're going nowhere.

Orgs have intake channels like that everywhere. The shared mailbox nobody's watched since the person who set it up left. The request form that emails a distribution list with no members. The chat channel where the team used to take requests before they moved to tickets. People send things, hear nothing back, and conclude that the team on the other end doesn't care.

**What this predicts:** when a team "never responds," check whether anyone's listening on the channel the requests are arriving on. Every intake needs an owner who watches it, and dead channels need to be closed, or at least set up to auto-reply with where to go instead.

### Escalation paths are untested failover

You can configure HSRP or VRRP with a standby router that's never actually taken over. Then the day the primary fails, you find out the standby's config is stale, or the interface tracking was never set up, or nobody knows the failover takes 30 seconds longer than expected.

Escalation paths are standby routers. Most orgs have a documented one: who to call when the normal process isn't working, especially after hours. Most of them have never been tested. At 2 a.m., the on-call manager's number is wrong, the escalation contact for the vendor left last year, and the person who's supposed to approve an emergency change isn't sure they're allowed to.

**What this predicts:** test the escalation path before you need it. Walk through it with the people on it. Check the numbers. Run it in a tabletop exercise. The first time it gets used shouldn't be the night of the outage.

> **Where the analogy breaks:** Networks don't choose which channel to read. People do, and they often pick the one that's most convenient for them rather than the one that's authoritative. Channels also carry tone and relationship (8.1 and 8.6, Chapters 8 and 13, cover that), so moving a conversation from chat to a ticket can feel like a cold shoulder even when it's the right move. Explain why when you redirect people, or the redirect itself becomes the conflict.

## The theory behind it

### Channels carry different things

Richard Daft and Robert Lengel's media richness theory says channels differ in how much they can carry: face-to-face conversation carries tone, expression, and immediate feedback, while a written memo carries far less (Daft & Lengel, 1986). At 8.1, it explained why a single Teams message can start a week-long feud. At org scale, the lesson is that different kinds of work need different channels. Complex, ambiguous, or emotional issues need rich channels. Routine requests and status updates need reliable, searchable ones. A lot of org conflict comes from using one channel for everything.

### Interruptions are expensive

Gloria Mark and her colleagues found that when people were interrupted, they compensated by working faster, but at the cost of more stress, frustration, and effort (Mark et al., 2008). Leslie Perlow studied a team of software engineers who were constantly interrupted, a pattern she called a "time famine," and found that setting aside protected quiet time improved how much they got done (Perlow, 1999).

For 9.4, this means channel choice has a cost on the receiving end. Chat feels free to the sender. For the receiver, every message is an interrupt. Orgs where every request arrives by direct message end up with engineers who never get uninterrupted time and who start to resent the people sending them.

### Meetings as a channel

Steven Rogelberg's research on meetings found that a lot of meeting time is poorly spent, and that the quality of meetings is linked to how people feel about their jobs (Rogelberg, 2019). A common org failure is using meetings as the only reliable channel, because nothing written gets read. That turns every coordination problem into another meeting.

### Incident communication

Site reliability engineering practice separates the people fixing an incident from the person communicating about it, so engineers aren't constantly interrupted for status updates and stakeholders get regular, predictable updates through one channel (Beyer et al., 2016). It's a transport fix for one of the most conflict-heavy moments in IT.

### Priority definitions

ITIL defines priority using impact and urgency (AXELOS, 2019). Whatever framework your org uses, the principle is the same: priority is a property of the problem, assessed against shared criteria, not a feeling the requester attaches to it.

> **Evidence check:** The interruption research and media richness theory are well established. Rogelberg's meeting research is solid. SRE incident roles and ITIL priority definitions are practitioner frameworks, widely used and sensible, rather than research findings.

## In the packet

At 9.4, a Directive picks up its **Notice**: the channel it travels on, and whether delivery is confirmed. In header terms, this is where **Seq** gets lost. Seq is order: TCP numbers every byte so the receiver can put segments back together correctly, whatever order they arrive in. Human PDUs don't come with sequence numbers. A Directive that goes out on three channels at once arrives in three different orders to three different people, and none of the channels carries one.

Notices also carry **Flags**, the header's last control field. This book uses four. Two are real and two are invented, and it's worth being honest about which is which.

- **URG (real).** TCP's urgent flag was implemented so inconsistently that RFC 6093 recommended new applications not use it at all. That's an accurate description of "URGENT" in a subject line, and of an escalation path where everything is marked urgent.
- **DF (real).** Don't fragment. If a DF packet is too big for a link, the router drops it and sends back an ICMP message so the sender can shrink it (RFC 1191). If something blocks that ICMP message, large packets just vanish (RFC 2923). The human version is a big change marked "must land as a whole, no discussion," sent down a path where nobody feels able to say "this is too much at once" (Chapter 33).
- **CONF (invented):** confidential, not for forwarding.
- **POL (invented):** political, meaning that how this one routes depends on who's backing it (9.3, Chapter 18). It never means party politics.

The most common cross-layer failure that starts here is the rumor that arrives first. When the official channel is slow and the informal one is fast, people receive the hallway version before the announcement, build their understanding on it, and then read the real announcement through it. That's out-of-order delivery, and the people who built state on the early segment don't throw it away just because a later one disagrees. Chapter 33 covers loss, jitter, and order across layers.

## Failure symptoms

| Symptom | Likely fault | Network equivalent |
|---|---|---|
| "Nobody told us" when someone definitely did, somewhere | No system of record | Stale cached DNS answers |
| Most tickets are P1, real emergencies wait | Priority inflation | Every app marking EF |
| The helpdesk triages by who yells loudest | No trust boundary | Trusting endpoint markings |
| A team "never responds" | Requests arriving on an unwatched channel | Syslog to a decommissioned host |
| A reply-all thread with 40 people that nobody can stop | Broadcast channel for a unicast conversation | Broadcast storm |
| Engineers stop working during incidents to give updates | No incident comms role | Control plane traffic starving the data plane |
| The escalation path fails the first time it's used | Untested escalation | Standby router with stale config |
| Every decision needs a meeting | No reliable async channel | Using a synchronous protocol for everything |

## Show commands

```
layer9# show authoritative-source <topic>
! Where's the single source of truth for this? Ticket, calendar, document?
! If the channels disagree, which one wins? Does everyone know that?
! When something changes in chat, who updates the source?
```

```
layer9# show qos markings
! How many of the requests in our queue are marked urgent right now?
! Who sets priority: the requester, or us?
! Is there a written definition of each priority level?
```

```
layer9# show escalation-path <issue>
! If the normal process fails for this at 2 a.m., who gets called?
! Are the names and numbers current?
! Does the person at each step know they're on the path, and what they're allowed to decide?
```

```
layer9# test failover escalation
! When did we last walk through this path for real?
! What broke when we did?
```

## Fixes

### What you can do

**Declare your team's systems of record.** Tell everyone you work with, in writing, where requests to your team go, where your changes are scheduled, and where your status lives. Then be disciplined about it: when something gets agreed in chat, update the ticket and say so in the thread ("Updated the ticket, that's the source of truth").

**Own your intake.** Make sure every channel that requests can arrive on has someone watching it. Close or redirect the dead ones.

**Publish your priority definitions.** Write down what each priority level means for your team in terms of impact and urgency. Then set priority on incoming requests yourselves. Requesters can tell you how bad it is. You decide where it goes in the queue, and you explain why.

**Pick channels by what they're carrying.** Routine requests go in tickets. Quick questions go in chat. Ambiguous or tense issues get a call. Decisions go in writing. Incident status goes in one place, on a predictable schedule.

**Protect focus time.** Agree with your team on blocks where chat can wait. Perlow's quiet time worked because it was a team agreement, not one person ignoring messages.

**Set up an incident comms role.** On any significant incident, one person (not the person fixing it) owns updates to stakeholders, on a set cadence. If your org doesn't do this formally, your team can still do it.

**Test your escalation path.** Walk your team's after-hours escalation path once a quarter. Fix what's broken.

> **Check your own team:** How many channels does your team accept requests on? If the answer is more than two, some of them aren't being watched as closely as the requesters think.

### What to escalate

- **Org-wide priority definitions.** If priority means different things in different departments, or if senior people routinely bypass the definitions, leadership has to back the trust boundary. Without that, the helpdesk will lose every argument with a director.
- **Escalation policy.** Who can approve emergency changes after hours, and who gets called when, is a leadership decision. If it's unclear, escalate it before the incident, not during.
- **Channel sprawl across the org.** Decisions about which tools the org uses belong to whoever owns those tools. Bring examples of what's been lost between channels.
- **Conflicting systems of record between departments.** If two departments each insist their system is authoritative for the same thing, that needs someone with authority over both.

> **Swap test:** In the scenario below, would a different helpdesk lead with a different team have fallen into triage-by-volume? Almost certainly. Without a definition of priority and someone backing the trust boundary, any helpdesk ends up serving the loudest caller. The people aren't the fault. The marking scheme is.

## Scenario

Tomás Herrera's helpdesk has a priority problem. Since the Northway integration started, almost every request from operations comes in marked P1. The dispatch floor marks everything P1. So do some of the operations directors, often by phone. Out of habit, so do a few managers who've learned it works.

Tomás's team has done what any helpdesk would do: they triage by volume. Whoever calls most, escalates fastest, or has the most senior name attached gets served first. The teams that put in a ticket and wait politely, like accounts payable and HR, have started to notice they're always last. Beverly Shaw has started calling Linda directly, which only proves the point.

Sam Ortiz, a year into the job, says it out loud in a team meeting: "We're not really prioritizing. We're just going in order of who's angriest."

**The wrong first guess:** The helpdesk's read is that operations is entitled and pushy. Operations' read is that the helpdesk is slow. Linda's read, after the third call from Beverly, is that Tomás needs to manage his team's response times better.

**Swap test:** Tomás pulls the numbers. Over the last month, more than 40% of tickets were marked P1. Most of those, on any reasonable definition, weren't. When the dispatch floor at the second distribution center actually went down for an hour, its ticket sat behind a dozen "P1" password resets. Different requesters, different helpdesk staff, same result. It's a QoS scheme where every application marks EF, and no one's enforcing a trust boundary.

**The fix:** Tomás drafts a one-page priority definition using impact and urgency:

- **P1:** a site or a critical service is down, or a whole team can't work. Phone call to the on-call engineer, not just a ticket.
- **P2:** a critical function is degraded or a single user can't do a time-critical task (like Beverly at month-end).
- **P3:** one person is affected and there's a workaround.
- **P4:** requests and questions.

The key change: the helpdesk sets priority. Requesters describe the problem and its impact. The helpdesk classifies it against the definition and tells the requester which level it is and why.

Tomás knows he can't enforce that on his own. The first time the helpdesk tells an operations director their request is a P3, the director will call Linda. So he takes it to Dana, and Dana takes it to Linda with Tomás's numbers, including the hour the real outage waited in line.

**What gets escalated:** Linda knows the trust boundary will only hold if someone above the operations directors backs it. She brings it to Victor, framed in his terms: real dispatch outages are waiting behind password resets, and that costs trucks on the road. Victor sends a short note to the operations directors endorsing the definitions. That's the 9.3 move that makes the 9.4 fix stick.

**Verification:** Two months later, P1s are down to a small fraction of tickets, and genuine dispatch outages get an engineer on the phone within minutes. Rosa Delgado, the dispatch floor supervisor, was annoyed at first when her printer jam came back as a P3. She changed her mind the week a dispatch terminal failure got handled in 15 minutes. Beverly's month-end tickets now come in as P2s, and she's stopped calling Linda.

## Key takeaways

- Most "nobody told us" conflicts are a missing system of record. Declare one for each kind of information and point everyone to it.
- When everything is marked urgent, nothing is. Priority needs a definition based on impact and urgency, and a trust boundary where the receiving team sets it.
- A team that "never responds" may be receiving on a dead channel. Every intake needs an owner who's actually listening.
- Escalation paths are standby routers. Test them before the night you need them.
- Channel choice has a cost for the receiver. Match the channel to what it's carrying, and protect focus time.
