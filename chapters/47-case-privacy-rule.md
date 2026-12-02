# Case File: The Privacy Rule That Attacked the Firewall

*The Privacy Rule That Became a Firewall Fight*

**Year three. Method: decapsulation and the full capture. Direction: down the stack, from Layer 10 to Layer 8, plus one punt back up.**

The change review is going fine until item seven. Item seven is a change request from IT operations: enable full packet capture on the clinical VLAN, retain everything for 13 months. Marcus Webb, who'll have to build it, has left a comment on the ticket. It's polite, mostly. It points out that capturing every packet on that segment means storing patient data for 13 months on a box that was never designed to hold it, and asks whether that's really what anyone wants.

Kenji Sato, from security, doesn't look up from his laptop. "It's a regulatory requirement. We're not relitigating it."

Marcus says, "Every time security wants something, we just eat it."

Kenji looks up. Someone brings up the firewall change from last spring. The chair moves the item to next week, and two people walk out each convinced the other one is the problem.

## The wrong first guess

The Layer 8 diagnosis is right there, and it's even true: Marcus forwarded his reaction unchecked (8.2), Kenji opened hard (8.5), and history is routing every exchange (8.3). But the fault is about six headers further in.

The next morning, Priya Nair, who'd watched the whole thing, decided to do what she'd do with any intermittent fault: stop guessing and get a capture.

She collected every artifact in the chain (the contract, Nadia Rahman's summary, the CISO's Directive, the ticket, her meeting notes) and laid them out in order, like frames in a trace.

**Direction:** down the stack. A Rule from Layer 10 encapsulated into a Directive at Layer 9, delivered as Messages at Layer 8, plus one upstream punt at the end. **Where it broke:** 9.6, then again at 8.6.

## Capture summary

| No. | Time | Layer | Src | Dst | Type | Info |
|---|-----|-----|--------|--------|--------|------------------------|
| 1 | Day 0 | L10.4 | Ontario legislature | Custodians | Statute | PHIPA s. 12(1): reasonable steps to protect PHI |
| 2 | Day 0 | L10.2 | Kestrel Ridge | Halvorsen | Contract | Sched. B 4.3: log access to PHI, 12 months |
| 3 | Day 12 | L9.7 | Nadia | Hélène | Summary | Contract requires access logging on clinical systems |
| 4 | Day 14 | L9.5 | Hélène | Dana | Policy | Full pcap on clinical VLANs, retain 13 months |
| 5 | Day 15 | L9.2 | Dana | Marcus | Ticket | CHG: full pcap on VLAN 240 by month end |
| 6 | Day 19 | L8.4 | Marcus | CAB | Comment | pcap would store PHI payloads for 13 months |
| 7 | Day 21 | L8.4 | Kenji | Marcus | Utterance | "Regulatory requirement. Not relitigating it." |
| 8 | Day 21 | L8.2 | Marcus | Kenji | Utterance | "Every time security wants something..." |
| 9 | Day 21 | L9.4 | Kenji | Hélène | Punt | "Network team is blocking compliance" |
| 10 | Day 22 | L9.4 | Priya | Nadia | Request | Can I see the original requirement? |
| 11 | Day 23 | L10.7 | Owen | Nadia | Reply | Purpose: tell a patient who viewed their record |
| 12 | Day 26 | L9.5 | Hélène | Dana | Policy | Revised: app access logs to SIEM, 12 months |

## Frame details

### Frame 2: the Rule

```
Frame 2: Rule, 10.2 -> Halvorsen (unicast)
    Src: Kestrel Ridge Health (Owen Tremblay, contract owner)
    Dst: Halvorsen Clinical Logistics, as agent
    Via: none (original)
    Type: Contract obligation
    DSCP: AF31 (stated) / AF31 (resourced: none needed yet)
    Hop limit: 4
    Flags: CONF
    Cache TTL: term of contract
    Checksum: 0x9a07
    Payload: "Vendor shall maintain logs sufficient to identify
              each access to Hospital PHI in systems Vendor
              operates, retain them for no less than 12 months,
              and provide them to the Hospital on request."
```

The Rule is clean. It's unicast: a contract between two parties, so the exception owner is Kestrel Ridge, not a regulator. It asks for **access** logs ("each access to Hospital PHI"), not traffic. It says 12 months. And it sits on top of frame 1: Kestrel Ridge is a health information custodian, it has to take reasonable steps to protect personal health information (PHIPA, s. 12(1)), and it uses contracts to push part of that duty down to the agents acting on its behalf.

> **Regulatory snapshot (as of 2026):** PHIPA was amended in 2020 to add an electronic audit log requirement for custodians (s. 10.1), not yet proclaimed in force. Kestrel Ridge's clause doesn't depend on it.

### Frame 4: the Directive

```
Frame 4: Directive, 9.5 -> 9.2 (Hélène -> Dana)
    Src: Hélène Gagnon (CISO)
    Dst: IT Operations (Dana Kowalski)
    Via: [stripped, should be: Nadia Rahman <- Kestrel Ridge
          contract, Sched. B 4.3]
    Type: Policy ("per regulatory requirements")
          [incorrect, should be: contract obligation]
    DSCP: EF (stated) / BE (resourced: no storage budget)
    Hop limit: 3
    Flags: URG, CONF
    Cache TTL: until next audit
    Checksum: 0x51c2 [incorrect, should be 0x9a07:
              scope widened at 9.6]
    Payload: "Implement full packet capture on clinical network
              segments, retain 13 months."
```

This is the frame where the PDU broke, and it broke in four places at once.

- **Via stripped.** "Per regulatory requirements" replaced the actual source, so nobody downstream thinks to ask the customer anything.
- **Type wrong.** A contract obligation got relabeled as a regulation. The two have different exception owners and change processes (the rule-source table, Chapter 23, which classifies every rule by its source).
- **Payload changed at 9.6, the House reading.** Since a painful audit last year, Halvorsen's culture reads "logging" as "capture everything." That turned "log each access to PHI" into "capture every packet," and 12 months into 13 to match an internal standard.
- **No Allocation.** Marked EF, resourced best effort: no storage budget. A Directive with no Allocation is a frame with no carrier. Every header above it looks healthy, and nothing happens (Chapter 31).

### Frame 7 and frame 8: the Messages

```
Frame 7: Message, 8.4 (Kenji -> Marcus, change review)
    Src: Kenji Sato
    Via: Hélène Gagnon [truncated; original source unknown
         to sender]
    Type: Rule ("regulatory requirement")
    DSCP: EF
    Flags: DF ("not relitigating it")
    Checksum: matches frame 4 [hop-by-hop only]
    Payload: "It's a regulatory requirement. We're not
              relitigating it."

Frame 8: Message, 8.2 (Marcus -> Kenji)
    Src: Marcus Webb
    Type: Affect [coerced from: objection (frame 6)]
    Tunnel: GRE, inner payload = firewall change dispute,
            previous spring (see Expert info)
    Flags: none
    Payload: "Every time security wants something, we just
              eat it."
```

Frame 7 is a correct relay of a corrupted Directive. Kenji's checksum matches frame 4, which proves he passed on what he received and nothing about frame 2: a hop-by-hop check doing its job and still failing end to end. He also set DF: don't break this into pieces, don't discuss it.

Frame 8 is where Layer 8 takes over. Marcus's comment in frame 6 was a fact: storing patient payloads for 13 months creates a bigger privacy risk. Kenji's frame 7 decoded it as obstruction, which is implicit type coercion: a neutral objection cast to "blocking" on receipt. Marcus, hearing his fact dismissed, answered with Affect. And frame 8 has a tunnel in it: the inner payload is a firewall argument the two of them had last spring and never closed. At 8.5 (Chapter 12), that's a conversation that ended in a RST instead of a FIN, so it keeps coming back. The CAB could only see the outer header, so it moderated the wrong conversation.

## Expert info

| Severity | Frame | Finding |
|------|----|------------------------------|
| Error | 4 | Via stripped: original source (contract) replaced with "regulatory requirements" |
| Error | 4 | Type mislabeled: contract obligation presented as regulation |
| Error | 4 | Checksum mismatch: payload widened from access logs to full pcap at 9.6 (House reading) |
| Error | 4 | No Allocation: stated EF, resourced best effort |
| Warning | 7 | DF set on a PDU too large for the receiving path (no discussion allowed) |
| Warning | 7 | Hop-by-hop checksum only; no end-to-end verification |
| Warning | 8 | Implicit type coercion: objection (frame 6) received as obstruction |
| Warning | 8 | Tunnel: unresolved prior dispute carried inside the current one |
| Note | 9 | Upstream punt with NAT: two engineers' disagreement reported as "network team blocking compliance" |
| Note | 6 | Correct payload objection, correctly typed, decoded wrong downstream |

## Follow stream

A hospital asked its vendor, in a contract, for access logs so it could tell patients who'd viewed their records. Halvorsen's privacy lead summarized that accurately. Between her summary and the CISO's policy, the source became "regulatory requirements," the scope grew to match a culture still smarting from last year's audit, and nobody funded the result. The engineer who'd have to build it saw that it would create the very privacy risk it was meant to prevent, and said so. The security engineer, holding what he believed was a regulation, read that as resistance. The network engineer, dismissed by someone he'd clashed with before, said something sharp. And "the network team is blocking compliance" went back up the stack with one more translation on it.

## Root cause and fix

**Where it broke:** Layer 9, frame 4. The Via field was stripped at 9.5 and the payload was widened at 9.6, so every Layer 8 exchange after that was arguing about a Directive that didn't match its own Rule.

**How Priya fixed it:**

1. **Captured first,** before talking to anyone, so the conversation started from documents, not memories.
2. **Restored Via.** She asked Nadia for the original requirement (frame 10). Nadia sent the contract clause and her own summary, both of which said "access logs," not "packet capture."
3. **Decapsulated to the purpose.** Nadia asked Owen Tremblay at Kestrel Ridge, through the contract's channel, what the clause was for. His answer (frame 11): the hospital needs to be able to tell a patient who viewed their record. Packet captures can't answer it well, and they store far more patient data than the hospital wants anyone to keep.
4. **Checksummed end to end.** Nadia read the proposed design back to Owen before anyone built it: the tracking platform's own access audit log, exported to the SIEM, retained 12 months, with network flow metadata (no payloads) for security monitoring. Owen confirmed it matched the clause.
5. **Fixed at the layer that broke.** Hélène issued a revised Directive (frame 12) with the Via field filled in, the Type corrected to "contract obligation," the payload matching the contract, and storage for 12 months of logs actually funded.
6. **Repaired Layer 8 separately.** Priya showed Marcus and Kenji the capture together. Kenji saw he'd faithfully relayed a corrupted Directive, and Marcus saw that frame 6 had been right and frame 8 hadn't helped. Last spring's firewall dispute got its own meeting.

**Verified:** Two months later, Kestrel Ridge requested access logs for a patient complaint. Halvorsen produced them the same day.

> **Not legal advice:** This is a fictional case. Whether a particular law or contract requires a particular kind of logging is a question for your privacy and legal teams. What the capture shows is how a requirement changed on its way to the people who had to build it.

## Stack trace

| Frame | Layer | Field | Fault | Fix |
|-----|-----|------|----------------|----------------|
| 4 | 9.5 | Via | Source replaced with "regulatory requirements" | Restored from Nadia's summary and the contract |
| 4 | 9.6 | Payload | Access logs widened to full pcap; 12 months to 13 | Decapsulated to the purpose with the customer |
| 4 | 9.1 | Allocation | Marked EF, resourced best effort | Storage funded in revised Directive |
| 7 | 8.4 | Checksum | Hop-by-hop only | End-to-end check with Owen |
| 8 | 8.2, 8.6 | Type, tunnel | Objection coerced to obstruction; old dispute tunneled in | Shown the capture; old dispute handled separately |
| 9 | 9.4 | Src | Punt NAT'd to "network team blocking compliance" | Corrected by the revised Directive |
