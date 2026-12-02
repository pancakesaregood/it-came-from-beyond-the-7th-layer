# The Payload Within

*Rules, Directives, and Messages*

Here's a requirement that ends up as a sentence at 2 a.m.

Somewhere above Halvorsen, there's a rule that breaches of personal information have to be reported quickly. By the time it reaches Sam Ortiz on the overnight helpdesk shift, it's a sticky note on his monitor: "Anything that looks like a data leak: call Nadia, any hour, don't wait." Sam has never read the rule. He doesn't need to. But between the rule and the sticky note, a lot of people made a lot of decisions, and if any one of them had got it wrong, Sam's sticky note would be wrong too.

Chapter 4 introduced the three units that travel between Layers 8, 9, and 10. This chapter opens them up: what each one is, how it's delivered, and what it looks like at every one of the 21 sublayers on its way from the purpose of a rule to the words on Sam's monitor.

## Three PDUs

A protocol data unit is just the thing a layer handles. At Layer 2 it's a frame, at Layer 3 a packet, at Layer 4 a segment. Each layer takes the PDU from the layer above, treats it as an opaque payload, and wraps its own header around it. Layers 8 to 10 work the same way.

**The Rule (Layer 10)** is a requirement from outside the organization, as it applies to that organization: a statute, a regulation, a standard, a contract obligation, a regulator's order, an industry norm. Rules tend to be big, slow, and long-lived, and they're written by people who'll never meet the engineer who carries them out.

**The Directive (Layer 9)** is what the organization does with a Rule, or with its own priorities: a policy, a decision, a process, a ticket, a deadline. It carries the Rule (if there is one) as its payload, and adds org headers: who owns it, when it's due, what budget it has, and how the org reads it.

**The Message (Layer 8)** is what one person actually says or does to another: a sentence in a meeting, a ticket comment, an email, a sigh. It carries a Directive (if there is one) as its payload, and adds personal headers: tone, relationship, mood, timing, history.

Not every Message carries a Directive, and not every Directive carries a Rule. "Want to grab lunch?" is a Message with nothing deeper. A reorg announcement is a Directive with no Rule inside. That's fine. Plenty of Ethernet frames carry ARP instead of IP. Most PDUs aren't three layers deep, but when one is, you can find each layer.

### Content and relationship

The research arrived at the same structure from a different direction. Paul Watzlawick, Janet Beavin, and Don Jackson argued in 1967 that every communication has a **content** aspect and a **relationship** aspect, and that the relationship aspect classifies the content: it tells the receiver how to take what's being said (Watzlawick et al., 1967). "Could you get this done by Friday?" means different things from your manager, your peer, and someone you argued with last week.

In this book's terms, the relationship aspect is the Layer 8 header and the content is the payload. Their point about classification becomes the header's Type field, in Chapter 6.

> **Evidence check (E2):** Watzlawick, Beavin, and Jackson's book is a classic of communication theory, still widely cited. It's a theoretical framework built from clinical observation rather than controlled experiments, so treat it as a strong way of seeing communication, not as measured fact.

## Delivery modes

PDUs are delivered three ways, and Rules show it best.

**Broadcast.** Statutes and regulations reach everyone in a jurisdiction that the law's scope covers. You don't subscribe, and you can't unsubscribe. On a network, you leave a broadcast domain only by moving to a different one. For a Rule, it's changing jurisdiction: moving data, operations, or legal entities, which is possible but rarely cheap.

**Multicast.** Standards and certifications reach the organizations that joined the group. Nobody makes you pursue ISO/IEC 27001 certification or publish a SOC 2 report. You joined because customers wanted it. PCI DSS reaches you when you start taking cards. On a network, a host joins a multicast group with an IGMP membership report, and it can leave again. So can an org: drop the certification, stop taking cards. It just costs whatever you joined for.

**Unicast.** Contracts, data sharing agreements, regulator orders, and audit findings are addressed to your organization specifically. There's a counterparty with a name and, usually, a phone number.

**What this predicts:** the delivery mode tells you your options before you've read a word of the payload.

| Delivery | Example | Your options | Who you talk to |
|---|---|---|---|
| Broadcast | A privacy statute | Comply, or change jurisdiction | Legal and compliance |
| Multicast | A certification standard | Comply, or leave the group at a cost | Compliance, the certifier, the customers who asked |
| Unicast | A customer contract clause | Comply, or renegotiate | The counterparty |

Directives and Messages have delivery modes too. An all-staff email is a broadcast. A Directive to "all team leads" is multicast. A conversation in a one-on-one is unicast. In every case, the mode tells you who else got it and who you can talk to about it.

## Which PDU is this?

It's year three at Halvorsen. Grace Okafor, the systems lead, gets three things in one morning, and all three say roughly the same thing: old TLS versions have to go.

**The first** is a comment from Marcus in the team chat: "We should really kill TLS 1.0 on the old file servers, it's embarrassing." That's a **Message** with nothing deeper. Marcus has an opinion, and a good one. Grace can agree, disagree, or put it on the backlog, and the only person she needs to talk to is Marcus.

**The second** is an email from Dana Kowalski: "Per Hélène, all servers must support only TLS 1.2 or higher by end of quarter. Please plan." That's a **Message carrying a Directive**. The outer header is Dana's: short, a bit rushed, sent at 7:40 a.m. Inside is a Directive from the CISO, with an owner, a deadline, and a scope (all servers). Dana's a hop. If Grace wants to discuss scope, she needs the Directive's owner.

**The third** is a calendar invite from Nadia Rahman, the privacy and compliance lead, for a contract renewal review with Bramblewood Health. Clause 7 of the security schedule requires that "all connections carrying Customer PHI use TLS 1.2 or higher." That's a **Rule**: a unicast contract obligation. It's probably the payload inside Hélène's Directive, although Dana's email didn't say so.

Now Grace can see something none of the three senders could. The Directive says **all servers**. The Rule says **connections carrying customer PHI**. Somewhere between them, the scope got wider. That might be deliberate (the org is allowed to be stricter than the contract) or accidental. Either way, Grace knows exactly who to ask, and it isn't Marcus or Dana.

```
stack# show pdu "Per Hélène, all servers must support only TLS 1.2"
! Message (Dana -> Grace), carrying:
!   Directive (Hélène -> IT Ops: all servers, end of quarter), carrying:
!     Rule? Probably Bramblewood contract clause 7 (PHI connections only).
! Talk to: Hélène about scope; Nadia to confirm the source.
```

Grace asks Hélène one question by email: "Is the all-servers scope deliberate, or should it match the Bramblewood clause?" The answer comes back in an hour: deliberate. Tracking which servers ever carry PHI is harder than fixing all of them, so Halvorsen's own standard is stricter on purpose. That's a legitimate Layer 9 choice, and now Grace can plan it without wondering whether she's being asked to do more than she needs to. Without the model, she'd have answered all three by arguing with whoever sent them.

## Sublayers are encapsulation steps

Now open the PDUs up. When a host sends data, it passes down through every OSI layer, 7 to 1, and each adds a header. The receiver reverses it.

The seven sublayers inside each of Layers 8 to 10 are the same thing: encapsulation steps. A Rule passes through 10.7 to 10.1 on its way to an organization. A Directive passes through 9.7 to 9.1 on its way to a person. A Message passes through 8.7 to 8.1 on its way out of someone's mouth. And the layers chain together: **the PDU leaving the bottom of one layer becomes the payload entering the top of the next.** A Rule finished at 10.1 enters Layer 9 at 9.7. A Directive finished at 9.1 enters Layer 8 at 8.7. So there's one continuous path, from 10.7 down to 8.1.

At each step, the PDU has a different shape, and each shape has a name. None of them are frames, packets, or segments, because those words only ever mean the real thing.

| Sublayer | Layer 10: the Rule | Layer 9: the Directive | Layer 8: the Message |
|---|---|---|---|
| .7 | **Purpose:** the harm to prevent, and who it protects | **Objective:** the org's goal and its metric | **Interest:** what the sender actually needs |
| .6 | **Prevailing reading:** how this jurisdiction or profession reads it | **House reading:** how the org's culture reads it | **Reading:** how one person encodes or decodes it |
| .5 | **Criterion:** how compliance will be checked | **Decision:** who approved it, under what authority | **Conversation:** the session it lives in |
| .4 | **Instrument:** the actual text, with dates | **Notice:** the channel, and whether delivery is confirmed | **Utterance:** what's actually said or written |
| .3 | **Claim:** which institution asserts it | **Mandate:** whose weight is behind it | **Bid:** the relationship it travels through |
| .2 | **Obligation:** which role it lands on | **Assignment:** which team owns it | **Affect:** the emotional state around it |
| .1 | **Applicability:** whether it applies here at all | **Allocation:** the people, time, and budget committed | **Signal:** the voice, screen, or medium that carries it |

A few of these names come from research. **Interest** is Fisher and Ury's term for what someone needs underneath the position they're arguing (Fisher et al., 2011). **Bid** is John Gottman's term for an attempt to connect, which the other person can turn toward or away from (Gottman & DeClaire, 2001).

Three of the mappings are weaker than the rest, and it's better to say so:

- **10.5 Criterion is really a header field, not a step.** Assurance runs alongside a Rule's delivery rather than happening before it. Read it as "here's how this will be checked," which still matters, because what auditors test shapes what orgs actually do.
- **9.3 Mandate is really a routing attribute.** It doesn't change what a Directive says. It decides how far it can reach (Chapter 18).
- **8.2 Affect is the closest to a stretch.** It wraps everything above it the way Data Link does, and it's where errors get caught before forwarding. Just never call it a frame: "framing" means something else entirely in psychology.

Two steps are worth flagging for the opposite reason. **10.1 is a gate:** if a Rule doesn't apply here, nothing above it matters, the way nothing above Layer 1 matters without a carrier. And **9.1 is where unfunded Directives die.** A Directive with no Allocation has an objective, a decision, an owner, and a channel, and nothing happens, because nothing physical was committed. It's a frame with no carrier, and every log above it looks healthy.

## One requirement, 21 steps

Back to Sam's sticky note. Here's how it got there.

**The Rule.** The **Purpose**: people whose personal information is exposed should find out in time to protect themselves. The **Prevailing reading** in Ontario health care treats "at the first reasonable opportunity" as fast. The **Criterion**: Kestrel Ridge's privacy office will ask how quickly Halvorsen told them. The **Instrument** is Ontario's health privacy statute, which requires the organization responsible for the information to notify affected individuals of theft, loss, or unauthorized use or disclosure at the first reasonable opportunity (PHIPA, s. 12(2)), plus Kestrel Ridge's contract with Halvorsen. The **Claim** is asserted by the province and by Kestrel Ridge as the customer. The **Obligation**: the duty to notify patients sits with Kestrel Ridge, and Halvorsen, acting on its behalf, has to tell Kestrel Ridge at the first reasonable opportunity, under both the act (PHIPA, s. 17(4)(b)) and the contract. **Applicability**: Halvorsen holds Kestrel Ridge's patient information in Ontario, so yes.

**The Directive.** The **Objective**: notify Kestrel Ridge of any suspected privacy incident within hours, not days. The **House reading**, after last year's audit: when in doubt, report. The **Decision**: Hélène approved the incident procedure, and Nadia owns it. The **Notice**: published in the incident runbook and briefed at the helpdesk team meeting. The **Mandate**: the CISO's name is on it, and the COO signed the contract. The **Assignment**: the helpdesk sees most incidents first, so it owns detection and escalation. The **Allocation**: Nadia carries an on-call phone, which is the commitment that makes the rest work.

**The Message.** Tomás Herrera, the helpdesk lead, passes it to Sam. His **Interest**: Sam escalates fast and doesn't try to handle it himself. His **Reading**: Sam tends to worry about bothering people, so Tomás encodes it to remove that worry. The **Conversation**: a quiet one-on-one, not a team meeting. The **Utterance**: "Anything that looks like a data leak, call Nadia, any hour. Don't wait." The **Bid**: Tomás has backed Sam before, so the trust route is good. The **Affect**: calm, not alarming. The **Signal**: said in person, then written on a sticky note.

Every step worked. That's the point of the example: when every hop does its job, a statute ends up as a sticky note that's exactly right. The rest of this book is mostly about what happens when one hop doesn't.

> **Not legal advice:** The privacy example above shows how a requirement travels. It doesn't describe what Ontario's law requires of any particular organization, which depends on facts and roles that only your legal and privacy teams can assess.

## The reading family

Look at the .6 row again. Reading, House reading, and Prevailing reading do the same job at three scales: decoding. One person decodes a Message (8.6, Chapter 13). An org's culture decodes a Directive (9.6, Chapter 21). A jurisdiction, profession, or industry decodes a Rule (10.6, Chapter 29).

Here's a claim you can test against the cases in Part VII: **most cross-layer conflicts are a mismatch between two of these three readings.** The prevailing reading says one thing, the house reading widens it, and a person's reading turns it into an accusation. Karl Weick's work on sensemaking describes how organizations construct meaning from ambiguous signals, and how those constructions then shape what people do (Weick, 1995). The House reading is sensemaking, captured as a data type.

> **Where the analogy breaks:** OSI layers are defined precisely, and every implementation adds the same headers in the same order. These steps are real but fuzzy. Nobody consciously moves from Interest to Reading to Conversation. Several steps happen at once and some get skipped, and unlike a router, every hop rewrites part of the payload. Use the 21 steps to check a PDU after the fact, not as a description of how anyone thinks in the moment.

## Show commands

```
stack# show pdu <thing>
! Is this a Message, a Directive, or a Rule?
! Is there a Directive inside this Message? A Rule inside that Directive?
! How was it delivered: broadcast, multicast, or unicast?
```

```
stack# show pdu detail <thing>
! What did this look like at each sublayer on the way down?
! Which step added the header that's causing trouble?
! Which of the three readings (8.6, 9.6, 10.6) disagree?
```

## Key takeaways

- Each layer has a PDU: the Rule (Layer 10), the Directive (Layer 9), and the Message (Layer 8). Not every PDU is three layers deep, but when one is, you can find each layer.
- The delivery mode (broadcast, multicast, unicast) tells you your options and who to talk to before you've read the payload.
- The 21 sublayers are encapsulation steps, each with its own data type, and each layer's output is the next layer's payload.
- A Directive with no Allocation looks perfect and does nothing.
- Reading, House reading, and Prevailing reading are one family at three scales, and many cross-layer conflicts look like mismatches between them (a claim to test, not a finding).
