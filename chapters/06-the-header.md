# Invasion of the Header Fields

*The Header*

The most useful thing Wireshark ever taught me is that the payload is usually the least interesting part of a packet. When something's broken, it's usually in the headers: the wrong source, a priority nobody honored, a checksum that doesn't match. You learn to read headers first, because that's where the network writes down what it thinks is going on.

People and organizations write headers too. They're just invisible. Nobody stamps "originally from the customer, forwarded twice, marked urgent but unfunded" on an email. But those fields are there, implicitly, on every Rule, Directive, and Message, and they're where most cross-layer faults live.

This chapter makes them explicit: one header format, the same at every layer, so you can run the same checks everywhere.

## The format

```
+-------------------------------+-------------------------------+
|  Src (who it's really from)   |  Dst (who it's really for)    |
+-------------------------------+-------------------------------+
|  Via (every hop it passed through, original source first)     |
+-------------------------------+-------------------------------+
|  Type (fact, request, policy, statute...)                     |
+-------------------------------+-------------------------------+
|  DSCP (stated priority)  |  resourced priority                |
+-------------------------------+-------------------------------+
|  Checksum (meant vs received; end to end, not hop by hop)     |
+---------------------------------------------------------------+
|  Payload (usually the smallest part)                          |
+---------------------------------------------------------------+
```

Six fields, and you'll use all of them in the next few chapters. Don't memorize the diagram. Each chapter brings back the fields it uses, and five more (Flags, Seq, Cache TTL, Hop limit, and Trace ID) arrive later, in the chapters where they first earn their place. Appendix D has the full header on one page when you want it.

## Src, Dst, and Via

**Src and Dst** are who it's really from and who it's really for. Not who sent the email, but who originated the content. Not who's on the To line, but who has to act on it. For a Rule, Src is the institution that issued it. For a Directive, it's the decision owner. For a Message, it's the person actually speaking.

**Via** is the field you'll use most. When web traffic passes through a proxy, the server sees the proxy's address, not the client's. The web worked around that with the X-Forwarded-For header, and later standardized a Forwarded header that records the original client and each proxy along the way (RFC 7239). Without it, the server can't tell who it's really talking to.

Via is that field for Layers 8 to 10: the original source, then every hop. "It came from above" is a Message with Via stripped. So is "per regulatory requirements" on a Directive whose real source is a customer contract.

**What this predicts:** if you can't fill in Via, you can't verify anything. The first question for any PDU that's causing trouble is "who did this really come from, and who forwarded it to me?"

## Type

Every Ethernet frame carries an EtherType that tells the receiver how to parse the payload: IPv4, IPv6, ARP. Without it, the receiver would have to guess.

Every PDU in this stack has a type too, and it's almost always implicit. A Rule might be a statute, a regulation, guidance, a contract obligation, a standard, or a norm (the rule-source table in Chapter 23 is a full type list for Rules). A Directive might be a policy, a decision, a priority, a request, or an FYI. A Message might be a fact, a feeling, a request, a decision, or a bid for connection.

Most human communication leaves the Type field blank, and the receiver fills it in. Watzlawick, Beavin, and Jackson's point that the relationship aspect of a message classifies its content (Chapter 5) is exactly this: the type travels in the outer header, in tone and relationship, and it's the part most likely to be misread.

Programmers have a precise vocabulary for what goes wrong, and it's worth borrowing even if you don't write code. In a programming language, every value has a type (a number, some text, true or false), and the language has rules about what happens when you hand it the wrong one.

- **Type mismatch** is sending one type where the receiver expected another. A manager asks "Are we going ahead with the cutover?" and gets "I'm really worried about it": a feeling where a decision was expected. An engineer says "That outage was brutal" and gets back "Root cause was a failed optic": a fact where an acknowledgment was needed.
- **Implicit coercion** is the receiver converting a value without being asked, the way some languages decide the text `"0"` equals the number zero. "The change window ran over" arrives as "you ran over the change window." Nobody decided to convert it. It happened in the parser, and it tends to follow predictable paths: personal bias (8.6, Chapter 13) and an org's culture (9.6, Chapter 21) both push neutral facts toward "accusation."
- **Null** is the absence of a value, and receivers almost never treat it as "no data." No reply gets read as "they're ignoring me." No announcement about a rumored reorg gets read as confirmation. Don't confuse it with a `Null0` route (Chapter 18), which is the opposite failure: there, the sender's request dies in a black hole. With a null value, nothing was sent, and the receiver invents a payload anyway.
- **A schema** is a shared definition of what a message should contain. Ticket templates, change request forms, and incident reports are schemas, and they're underrated, because a schema with a required "source" field is what keeps Via from getting stripped.

Types also shift at layer boundaries. A Rule of type "guidance" becomes a Directive of type "policy," then a Message of type "order." Each change is one small relabeling, and by the end, advice has become a mandate.

## DSCP

The DSCP field marks a packet's priority (RFC 2474). The sender sets it, but devices at a **trust boundary** decide whether to honor the marking or re-mark it. An IP phone can mark its traffic for expedited forwarding, and a switch port that doesn't trust the phone will reset it.

Every PDU carries a stated priority, and every boundary decides whether to honor it. A Rule arrives marked critical by a regulator, and the org's risk appetite re-marks it. A Directive arrives marked top priority by an executive, and each manager with a queue to protect re-marks it. So this book always separates **stated** priority (the marking) from **resourced** priority (what actually gets staffed and queued). The gap between them is one of the most reliable sources of conflict in the stack.

## Checksum

At 8.4 (Chapter 11), a checksum is paraphrasing back what you heard to confirm it arrived intact. Across several hops, there's a catch.

The IPv4 header checksum is recalculated at every router, because every router decrements the TTL. So a valid header checksum proves only that each hop got a clean copy of the header from the previous one. It proves nothing about whether what arrived matches what the original sender sent. Jerome Saltzer, David Reed, and David Clark made the general argument in a famous 1984 paper: some functions, like checking that data arrived correctly, can only be done completely by the endpoints (Saltzer et al., 1984).

**What this predicts:** a chain of managers each saying "got it" is a series of hop-by-hop checksums. Every one can be valid, and the engineer at the bottom can still be building the wrong thing. The only check that works is end to end: go back to the original source and confirm.

## Payload

The **Payload** is the actual content. In a well-designed packet, it's most of the bytes. In a Message carrying a Directive carrying a Rule, the payload (the Rule's purpose) is often one sentence under everything else (Chapter 31).

## Reading the headers on a real Directive

In year three, Tomás Herrera finds this in his inbox on a Monday:

> "Starting next week, all vendor remote access sessions must be reviewed and approved by a manager before they're opened. No exceptions. Thanks, Dana."

Here's the header, reconstructed from what arrived:

```
Directive (as received)
    Src: Dana Kowalski
    Dst: IT team leads (multicast)
    Via: [empty]
    Type: [implicit: policy? request?]
    DSCP: EF ("No exceptions")
    Checksum: [not checked]
    Payload: "All vendor remote sessions need manager approval
              before they open."
```

Every question Tomás has is a missing field. Who decided this? Why? Is it permanent? What about the overnight vendor support calls, when no manager is awake to approve? He asks Dana, who points him to Kenji, who points him to a cyber insurer's renewal questionnaire and a recent audit finding. Here's the same Directive with the header filled in:

```
Directive (reconstructed)
    Src: Hélène Gagnon (CISO), relayed by Dana
    Dst: IT team leads
    Via: audit finding 2.4 (vendor access not reviewed)
         <- insurer renewal questionnaire, question 11
         <- Hélène <- Dana
    Type: Policy (temporary, until the access broker
          goes live in Q3)
    DSCP: stated EF; resourced: no extra on-call
    Checksum: the finding asks for "evidence of review,"
              not "approval before every session"
    Payload: "Vendor remote sessions must be reviewed; we're
              doing it with pre-approval until the tool is in."
```

The reconstruction changes almost everything. The policy isn't permanent. The priority was stated as expedited but not resourced, so overnight sessions will just get stuck. And the end-to-end checksum shows a gap: the auditor asked for evidence that vendor access is reviewed, which could mean reviewing session logs the next morning rather than pre-approving every session at 2 a.m.

So Tomás goes back to Hélène with one specific proposal: pre-approval during business hours and next-morning review of overnight sessions, until the access broker is live. Hélène checks it against the finding with Nadia and says yes.

That's what the header is for. It doesn't tell you the answer. It tells you which questions you're missing.

> **Where the analogy breaks:** Real headers are written down. These mostly aren't. Nobody fills in a Via field on a hallway conversation, and the Type of a Message usually lives in tone of voice. That's the whole difficulty: you have to reconstruct the headers after the fact, by asking. And people aren't compilers: the same sentence can legitimately be two types at once ("that outage was brutal" is both a fact and a bid). The format's value is that it tells you which questions to ask.

## Show commands

```
stack# show header <pdu>
! Src and Dst: who's it really from, and who's it really for?
! Type: fact, feeling, request, decision? Statute or contract?
! Via: who did it pass through, starting from the original source?
! DSCP: what priority does it claim, and what's actually resourced?
! Checksum: does what arrived match what the source meant?
```

```
stack# decode-as <type> <pdu>
! Re-read this as a different type. What if it was a fact, not criticism?
! What if it was an FYI, not a request? Does the conflict survive?
```

## Fixes

### What you control

- **Fill in your own headers when you forward something.** Say where it came from, what type it is, and what priority it really has. Most of us strip the same three fields every time: Via, Type, and the difference between stated and resourced priority. One sentence puts them back.
- **Type your own messages.** "Just an FYI," "I need a decision," "for the log." One phrase saves a round trip.
- **Run `decode-as` before you reply.** If a message stings, try reading it as a different type. If the sting goes away, you may have coerced it.
- **Treat silence as "no data," and ask.** Don't fill a null with your worst guess.
- **Check end to end.** For anything that matters, confirm with the original source, not just the last hop.

### What to escalate

- **Directives with stripped Via fields.** If a Directive cites "requirements" with no source, ask its owner for the source (Chapter 37 has the full method).
- **Channels with no schema** for things that matter. Propose a template with Source and Type as required fields.

## Key takeaways

- Every PDU carries the same header. Six fields do most of the work: Src, Dst, Via, Type, DSCP, and Checksum, around the Payload. Five more arrive later, where they're needed.
- Via is the X-Forwarded-For field. Stripping it is how "it came from above" happens.
- Most messages don't declare their Type, so receivers guess, and type mismatch, coercion, and null explain many arguments that seem to be about content.
- Stated and resourced priority diverge at trust boundaries.
- Hop-by-hop checks can all pass while the end-to-end result is wrong. Verify with the original source.
