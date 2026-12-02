# Case File: Showdown at the Change Board

*The Change Request Standoff*

**Year one. Method: top-down, then decapsulation. Direction: down, from Layer 10 to Layer 8.**

Halvorsen is moving its warehouse management system to a vendor's hosted platform. The vendor contract has a firm cutover date, with penalties if Halvorsen misses it, and Marcus Webb owns the network side. The hosted application needs to reach an on-premises database that holds order and billing data, so Marcus submits a firewall change allowing the vendor's address ranges into that database segment.

Kenji Sato, the security engineer, rejects it at the change advisory board: "Scope is too broad." Marcus narrows it to the vendor's application servers and resubmits. Rejected again: "Doesn't meet requirements for third-party access to this segment." Marcus asks which requirements. Kenji says the access needs to meet the standard for that segment, and the proposal doesn't.

At the third CAB, four weeks before cutover, Marcus says in front of the whole board, "Security just says no to everything. Nobody can actually tell me what would get a yes." Kenji says, flatly, "It's not my job to design your network." Dana Kowalski, chairing that week, ends the item and books a meeting with both of them.

## The wrong first guess

It looks like a classic 8.5 problem: two people in competing mode, each pushing harder every round, getting personal. Dana's first plan is to work on how they talk to each other. Each of them, meanwhile, believes the other is the problem: Kenji is obstructive, or Marcus is cutting corners. Both guesses lead to a conversation about behavior. Neither would change the firewall rule.

## Choosing an approach

Dana chooses top-down. The conflict is about one decision: one rule, one segment, one deadline. Marcus and Kenji have worked together for years and normally get along. Nobody's flooded outside CAB. So the substance is the likely fault. She meets each of them for 15 minutes and asks the same question: what are you trying to accomplish, and what are you worried about?

## Capture summary

| No. | Time | Layer | Src | Dst | Type | Info |
|---|---|---|---|---|---|---|
| 1 | Last year | 10 | Auditors | Halvorsen | Finding | Third parties with inbound access to the billing-data segment, no compensating controls |
| 2 | Last year | 9 | Security | Security team | Standard | New third-party access needs private connectivity or a signed risk acceptance |
| 3 | Week 1 | 8 | Marcus | CAB | Request | Firewall rule from vendor ranges to the database |
| 4 | Week 1 | 8 | Kenji | Marcus | Reject | "Scope is too broad" |
| 5 | Week 2 | 8 | Kenji | Marcus | Reject | "Doesn't meet requirements" |
| 6 | Week 3 | 8 | Marcus | CAB | Message | "Security just says no to everything" |

## Frame details

```
Frame 5: Reject, Kenji -> Marcus (at CAB)
    Src: Kenji Sato
    Via: [stripped, should be: internal standard <- audit finding
          <- audit finding on third-party access]
    Type: Reject [no reason code]
    Flags: CONF (the audit report's distribution is restricted)
    Payload: "Doesn't meet requirements for third-party access."
```

```
Frame 6: Message, Marcus -> CAB
    Type: Observation [decoded by Kenji as: accusation about his team]
    Payload: "Security just says no to everything."
```

## Expert info

| Severity | Frame | Finding |
|---|---|---|
| Error | 5 | A reject with the reason code stripped. Kenji was enforcing a requirement he felt he couldn't explain, because the audit report was confidential (8.4) |
| Error | 3, 5 | Marcus retransmitted variations of the same change into a path that kept dropping it, without changing the encoding |
| Warning | 4 to 6 | Every exchange happened at CAB: a public, time-boxed venue that's bad for design work and pushes both sides into defending positions (8.5) |
| Warning | 6 | Routes degrading on both sides: "security says no to everything," and "network tries to get around controls" (8.3) |
| Note | 1 | The real constraint was at Layer 10, an ACL neither engineer controls |

## Follow stream

Top-down finds it in the first two conversations. Marcus's interests: hit the cutover date, get a clear answer about what's acceptable so he can design to it, and not look like he's sneaking something risky past security. Kenji's interests: last year's audit produced a formal finding about this exact segment, which holds billing data. The auditors found third parties with inbound access and no documented compensating controls, with remediation due before the next audit. Since then, any new third-party access to that segment needs either private connectivity with restricted endpoints, or a documented risk acceptance signed by the director, with an expiry.

Marcus had never heard of the finding. Nobody told the network team. So the conflict wasn't Marcus against Kenji. Both wanted a rule that met the requirement. Only one of them knew what it was.

## Diagnosis and fix

Dana gets them together for an hour, off the CAB agenda, and opens by stating both sets of interests out loud before anyone states a position. Then she asks Kenji one question: "Is there a version of the audit finding you can share with Marcus?" Kenji checks with the compliance lead and gets permission to share a summary of the finding and the two acceptable patterns. It takes 20 minutes. He's a little embarrassed he hadn't asked before. He'd assumed the answer was no.

With the requirement on the table, they stop arguing about whether and start designing how. A risk acceptance would be fast but would put the risk on Linda's signature and solve nothing. An API layer would be cleanest but would take months. The vendor offers a site-to-site VPN with fixed endpoints, which, combined with a rule restricted to those endpoints and the database port, meets the first acceptable pattern in about two weeks.

Two weeks is still tight against the cutover date. That's a Layer 9 problem, so Dana takes it: she calls the vendor's project manager, explains the compliance requirement, and negotiates a one-week extension. It costs a small change fee, which Linda approves as cheaper than the penalty.

Before they leave, Marcus says, "Sorry about the 'security says no to everything' thing. That wasn't fair." Kenji says, "I could've told you what I needed a lot sooner." Two repair attempts. Both mostly take.

## Verification

The revised change goes through CAB in one meeting, with Kenji recommending approval, and the cutover happens on the extended date. At the next audit, the finding closes with no repeat. And Kenji starts including a requirement reference in every rejection, such as "doesn't meet requirement 3 of the third-party access standard; see the summary on the security wiki." It costs him a minute per review and saves everyone a resubmission cycle.

The lesson that stuck for Kenji: when you're enforcing a constraint you can't fully explain, find the part you *can* explain. "I can't share the audit report" was true. "I can't tell you anything about what would pass" wasn't.

## Stack trace

| Frame | Layer | Field | Fault | Fix |
|---|---|---|---|---|
| 1 | 10 | Payload | Audit finding created a hard requirement | Treated as a fixed constraint; designed to it |
| 5 | 8.4 | Via, Type | Rejects with no reason code | Shareable summary; requirement references in every reject |
| 3, 5 | 8.6 | Type | Rejects decoded as obstruction, resubmits as corner-cutting | Requirement made visible to both |
| 4 to 6 | 8.5 | Conversation | Public, time-boxed CAB as the only venue | A dedicated working session |
| 6 | 8.3 | Bid | Routes degrading on both sides | Repair attempts |
| 3 | 9.1 | Allocation | Vendor date with no slack for compliance | Manager negotiated an extension |
