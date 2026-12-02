# 10.4 Transport: The Law That Took Years to Land

*How Rules Are Made and Delivered*

The email arrives on a Monday morning, forwarded three times. At the top, your manager has written one line: "Can we get this done by Friday?"

Below that, a director's note: "Per the new regulatory requirements, please ensure all legacy protocols are disabled across the environment."

Below that, a message from someone in security: "Heads up, the new standard requires us to retire weak protocols. Details to follow."

Below that, nothing. The details never followed.

So you start asking. Which regulation? Nobody's sure. One person thinks it's a privacy rule, another thinks it's the card payment standard. Which protocols count as legacy? Telnet, obviously. But SNMPv2c on the management network? The cleartext syslog feed the SIEM depends on? And "across the environment" includes the out-of-band network that only exists so you can fix things when everything else is broken?

That's a transport problem. Somewhere upstream, someone sent a requirement. By the time it reached you, it had been forwarded, summarized, reinterpreted, and stripped of its headers. Your job is to work out what the original said.

## What lives at this layer

10.4 is about how rules travel: how they get made, and how they get delivered from the place they're written to the place they're configured.

Every requirement you deal with passed through a chain of hops on its way to you. The full chain usually looks something like this:

1. **Statute.** A legislature passes an act.
2. **Regulation.** A government or agency makes detailed rules under the act's authority.
3. **Regulator guidance.** The regulator explains how it reads the rules.
4. **Standard or contract.** An industry standard, a certification framework, or a customer contract turns the requirement into something more specific (and sometimes adds requirements of its own).
5. **Internal policy.** Your org writes a high-level policy that commits to meeting it.
6. **Internal standard.** Someone writes the specific technical rules: which protocols, which key lengths, which systems.
7. **Procedure.** Someone writes the runbook.
8. **Configuration.** Someone types the commands.

Not every requirement passes through every hop, but every hop translates. Two things live at this layer: **translation loss**, what happens to a requirement's meaning from hop to hop, and **latency**, the gap between a rule being written and being configured.

## The networking analogy

### Every hop rewrites the packet

In a well-behaved network, routers forward packets without changing the payload. They decrement TTL, rewrite the Layer 2 header, and send it on. The data that arrives is the data that left.

Rules don't travel like that. Every hop in the chain rewrites the payload. The closest network equivalent is a path where **every router runs NAT with an application-layer gateway**: each hop doesn't just forward the requirement, it reads it, reinterprets it, and rewrites it in its own terms before sending it on. A statute says "reasonable safeguards." The regulator's guidance describes what it looks for. The customer contract says "encrypt in transit." The internal policy says "all data shall be protected using approved cryptography." The internal standard lists approved ciphers and banned protocols. The procedure says "disable all unencrypted protocols." By the last hop, the payload has been rewritten six times, and each rewrite was reasonable on its own.

**What this predicts:** when a requirement seems strange, don't argue with the version that reached you. Traceroute it. Find the hop where it changed shape, because that's the hop whose owner can fix it.

### Fragmentation: pieces that lose their headers

Here's a less obvious one. When an IPv4 packet is too big for a link's MTU, it can get fragmented. The detail that matters: **only the first fragment carries the transport header.** The later fragments have the IP header but no TCP or UDP port numbers. A firewall looking at fragment three has no idea which application it belongs to. That's why fragments cause so much trouble for ACLs and stateful inspection.

Big rules get fragmented the same way. A regulation with a scope section, definitions, exceptions, and a purpose clause gets broken into pieces as it moves down the chain. The procedure that reaches your team is fragment seven. It has a requirement in it ("disable unencrypted protocols") but not the header that said which data it applied to, which systems were in scope, or what risk it was meant to address.

**What this predicts:** when a requirement arrives without its scope, it isn't safe to assume it covers everything. Reassemble it. Go back to the first fragment, which is where the scope, definitions, and purpose live, before you decide what's covered.

Two more network behaviors show up here. **Convergence:** after a topology change, routers briefly disagree, and orgs converge on a new rule the same way, with some teams enforcing last year's version for months. That's normal, not proof of carelessness, so plan for it. **Silent drops:** the guidance that clarified scope was published but never forwarded, or the exception a customer agreed to lives in the inbox of someone who left. If a requirement seems to have no context, assume some was dropped, and deliver rule changes like TCP, to named owners who acknowledge them, not like UDP to a distribution list (8.4, Chapter 11).

> **Where the analogy breaks:** Routers don't have opinions about packets. Every hop in a rule's delivery chain does: a lawyer's caution, an auditor's past experience, an engineer's preference for a simple rule. Some of those rewrites add real value, like turning "reasonable" into something you can configure. Some translation is unavoidable. The goal is translation you can trace. Also, packets don't change in flight. Rules do: regulations get amended and standards get new versions while your org is still converging on the last one.

## The framework behind it

### How rules get made

The mechanisms differ by jurisdiction, but the pattern is similar: a legislature passes an act, and detailed rules get made under it, usually with a chance for public comment.

- **United States (federal).** Agencies make regulations through notice-and-comment rulemaking: a proposed rule in the Federal Register, public comment, then a final rule, generally at least 30 days before it takes effect (5 U.S.C. § 553). HIPAA's Privacy and Security Rules were made this way.
- **Canada.** Proposed federal regulations are usually published in Part I of the *Canada Gazette* for comment before final regulations appear in Part II. Provinces have their own processes; Ontario's PHIPA is a provincial statute with its own regulations.
- **European Union.** Most EU law is adopted through the ordinary legislative procedure (TFEU, art. 294). A **regulation** applies directly in every member state. A **directive** sets a result each member state achieves through its own national law (TFEU, art. 288). The GDPR is a regulation. NIS2 is a directive.

That's a transport detail worth remembering: a directive adds a hop. Between the EU text and your config sits a national law in each member state, and they aren't identical, so one directive can reach a multi-country org as several slightly different requirements.

> **Not legal advice:** These are simplified descriptions of how rules get made, meant to help you read where a requirement came from. Whether a particular law or regulation applies to your organization, and what it requires, is a question for your legal and compliance teams.

### Two clocks

Every rule has two clocks running.

The first is the **rule's clock**: when it was adopted, when it takes effect, and any transition periods along the way. The second is **your org's clock**: when your org actually changes what it does. The gap between them is where most Layer 10 pain lives, and a lot of that gap is designed in on purpose, because nobody can change overnight.

> **Regulatory snapshot (as of 2026):**
> - The **GDPR** was adopted in 2016 and applied from 25 May 2018 (GDPR, art. 99). That's a two-year transition built into the rule.
> - **NIS2** is a directive. Member states had to transpose it into national law by 17 October 2024 (NIS2, art. 41). Many didn't meet that date, and national laws arrived on different timelines. The Netherlands' law, for example, took effect on 15 August 2026. By late 2026, most member states had national laws in force, a few still didn't, and the Commission had started infringement proceedings against the stragglers. Check the current status for any country you operate in.
> - **PCI DSS v4.0** was published in 2022, with a set of new requirements treated as best practice until 31 March 2025, after which they became mandatory for assessments. The previous version, v3.2.1, was retired on 31 March 2024. A minor revision, v4.0.1, followed in 2024.
>
> Check the current status of anything here against the primary source before relying on it.

The practical lesson: whenever someone says "the new rule requires," ask which clock they mean. Has it been adopted, or is it in force? Is there a transition period? If it's a directive, has your member state's law arrived yet? A requirement that's real but not yet in force needs a plan. A requirement that's in force needs action. Treating one like the other causes either panic or neglect.

### Why rules change shape: implementation research

Jeffrey Pressman and Aaron Wildavsky's *Implementation* (1973) followed a federal program from Washington to the city where it was supposed to happen, and showed how it stalled. Their key point works like path availability: when something has to pass through many decision points, high odds at each multiply into poor odds overall. Illustratively, eight hops at 95% each gives about 66% end to end. Michael Lipsky's *Street-Level Bureaucracy* (1980) added that the people at the last hop make many small judgment calls that effectively become the policy. The engineer who decides whether "all unencrypted protocols" includes the out-of-band network is making policy too, so make those calls deliberately and write them down.

> **Evidence check:** Both books are widely cited classics about government programs, not IT departments. They describe tendencies, not laws. The 95% figure is hypothetical, not from either book.

### The internal hops: policy, standard, procedure

The last few hops happen inside your org, and that's where translation loss is most common and easiest to fix. Most orgs end up with a policy (what we commit to, owned by leadership), standards (the specific rules, often owned by security), and procedures (how to do it, owned by the team doing the work), and each should point upward to the one it implements (Chapter 23). When they don't, you can't traceroute a requirement, and the hop that added "on all networks" becomes impossible to find.

One more detail at these hops is worth knowing about, because it trips people up constantly: **requirement keywords**. RFC 2119 gave network people MUST, SHOULD, and MAY. Rules have their own versions, and they don't always mean what you'd guess. The HIPAA Security Rule is a good example. It splits implementation specifications into "required" and "addressable" (45 C.F.R. § 164.306(d)). Addressable doesn't mean optional. It means the organization has to assess whether the specification is reasonable and appropriate, and if it decides not to implement it, it has to document why and implement an equivalent alternative where that's reasonable. Encryption of data in transmission is one of the addressable specifications (45 C.F.R. § 164.312(e)(2)(ii)). It's very easy for "addressable" to turn into "optional" or "mandatory everywhere" a couple of hops later, and both are translation errors.

> **Regulatory snapshot (as of 2026):** HHS proposed changes to the HIPAA Security Rule in early 2025, including removing the required and addressable distinction. As of late 2026, it hadn't been published as a final rule. Check the Federal Register for its current status.

## In the packet

At 10.4, a Rule picks up its **Instrument**: the actual text, with its effective dates. In header terms, this sets the Rule's **Cache TTL** (when it takes effect, when it's reviewed, when transition periods end) and its **Checksum**, the one copy every later version can be compared against end to end.

The most common cross-layer failure that starts here is a cached Directive that outlives its Instrument. The Rule changes, but the internal policy written from the old version stays cached at Layer 9, and the people trained on the old policy keep acting on it at Layer 8. Every hop checks itself against the hop before it, and every check passes, while the whole chain is enforcing a text that no longer exists. Chapter 34 covers stale caches at every layer.

## Failure symptoms

| Symptom | What's probably happening | Network equivalent |
|---|---|---|
| "Per the new regulation" with no name, number, or section | The header got stripped somewhere along the path | Fragment without the transport header |
| A requirement much broader than any outside source would plausibly require | A hop added scope | NAT rewriting the payload |
| Two teams enforcing different versions of the same rule | The org hasn't converged | Inconsistent routing tables during convergence |
| Panic about a rule that isn't in force yet, or calm about one that is | Mixing up the two clocks | Acting on a route that hasn't been installed, or ignoring one that has |

## Show commands

```
layer10# traceroute <requirement>
! What's the exact text of the requirement as it reached me?
! Which document did it come from, and what does that document point to?
! Keep going: policy, contract, standard, guidance, regulation, statute.
! At which hop did it change shape? Who owns that hop?
```

```
layer10# show rule-clock
! Has this rule been adopted, or is it in force? When?
! Is there a transition period or future-dated requirement?
! If it's an EU directive, has the national law arrived where we operate?
! What's our org's own deadline, and who set it?
```

```
layer10# show translation-loss
! What did the source say, and what does our version say?
! What's in scope at the source? What's in scope in our version?
! Did anything get added (scope, strictness) or dropped (exceptions, purpose)?
! Is the difference a deliberate choice, and is it written down?
```

## Fixes

### What you control

- **Ask for the source, every time.** "Which document does this come from?" is a normal professional question. Ask it neutrally, without implying anyone made a mistake.
- **Reassemble before you implement.** Get the first fragment, the scope and definitions, before you configure anything. If a requirement arrives without scope, write down the scope you're assuming and send it upstream to be confirmed.
- **Make your own hop traceable.** Link each procedure to the standard it implements. When you make a judgment call, write it down with the reasoning. You're a hop too. Be a good one.
- **Deliver changes with ACKs.** Send rule changes to named owners and get confirmation.

### What to escalate

- **Scope added at an internal hop.** If an internal standard is broader than its source, raise it with the standard's owner. Bring the source text and your traceroute. Keep it about the scope, not the person who wrote it.
- **Conflicting versions.** If two teams are enforcing different readings, escalate to whoever owns the rule so there's one answer. Don't settle it between the two teams.
- **Unrealistic deadlines.** If an internal deadline is tighter than the rule's own clock, ask who set it and why. Sometimes there's a good reason (an audit date, a contract renewal). Sometimes the deadline just got compressed as it was forwarded.

### Who to bring in

- **Your compliance or privacy team** to confirm what the external source actually requires, and whether a stricter internal reading was deliberate.
- **Legal** when the question is about what a law or contract means, or whether it applies to you at all.
- **The policy or standard owner** for anything added at an internal hop.
- **The customer's security or compliance contact** when a requirement came in through a contract, because they can tell you what they meant.

> **Above your pay grade:** If a rule change has a legal deadline and nobody can tell you whether your org is in scope, don't settle it yourself, and don't let it sit. Escalate to legal or compliance in writing, with the date, and ask who owns the answer.

## Scenario

Halvorsen Clinical Logistics has just signed its anchor contract with Kestrel Ridge Health. Halvorsen will move lab specimens between Kestrel Ridge's sites, and to do that, its tracking system will hold some personal health information: patient identifiers tied to specimen barcodes.

The contract's security schedule includes this sentence: "The Vendor shall encrypt all Personal Health Information in transit."

Kenji Sato, Halvorsen's security engineer, owns the control framework. He turns the contract schedule into an update to Halvorsen's network security standard. To keep it simple and auditable, he writes: "Unencrypted protocols are prohibited on Halvorsen networks." It's clean, it's easy to test, and it's a fair security goal in general.

The standard goes out by email. Marcus Webb's team writes a procedure from it and starts working through the environment. Telnet goes. HTTP management interfaces go. Then, on a Thursday night change window, the team blocks cleartext traffic on the out-of-band management network, which is where the cold-storage temperature sensors talk Modbus TCP to their controllers.

The sensors lose contact with their controllers. The controllers stop sending temperature data to the dispatch monitoring dashboard. For four hours overnight, nobody can see the temperature of the freezers holding specimens. Nothing warms up, and no specimens are lost, but it was close.

**The wrong first guess:** By 9 a.m. the hallway story is "compliance broke the freezers." Marcus blames Kenji, Kenji blames Marcus's team for not asking about edge cases, and Dana wants to roll back the whole standard. All three treat it as a fight between people or a bad rule. Neither is the fault.

**`traceroute <requirement>`:** Priya Nair takes the incident review. Instead of asking who's to blame, she traces the requirement hop by hop:

| Hop | What it says | Owner |
|---|---|---|
| Configuration | Cleartext blocked on all segments, including out-of-band | Network team |
| Procedure | "Disable all unencrypted protocols on all networks" | Marcus's team |
| Internal standard | "Unencrypted protocols are prohibited on Halvorsen networks" | Kenji |
| Contract | "The Vendor shall encrypt all Personal Health Information in transit" | Kestrel Ridge and Halvorsen |
| Kestrel Ridge's obligations | As a health information custodian, Kestrel Ridge has to take reasonable steps to protect personal health information, and it pushes requirements down to vendors through contracts | Kestrel Ridge (PHIPA, ss. 12(1) and 17) |

**`show translation-loss`:** Put next to each other, the hops tell the story. The contract was about **personal health information**. The standard was about **all protocols on all networks**. The scope got widened at one hop, the internal standard, and it was widened for a good reason: a simple rule is easier to apply and audit. But the temperature telemetry contains no personal health information at all. It's unit IDs and temperatures. The header that said "this is about PHI" was in the first fragment, and it didn't make it to the procedure.

There's a second fault, too. The standard went out by email to a distribution list. Nobody asked the team that owns the sensor network to confirm what it would affect. That's UDP delivery for a change that needed TCP.

**The fix:**

- **What Marcus's team controls:** They restore the Modbus traffic on the out-of-band segment that night, document exactly what they changed and why, and add a check to their procedure: before blocking a protocol, confirm with the owner of each affected segment.
- **What gets escalated:** Priya brings the traceroute to Kenji, not to Dana, because Kenji owns the hop where the scope changed. Kenji doesn't drop the standard. He revises it: unencrypted protocols are prohibited on any segment carrying personal health information or customer data, and any other segment that uses cleartext protocols needs a documented exception and isolation controls. He links the standard back to the contract clause it implements, so the next person can trace it.
- **Who they bring in:** Nadia Rahman, the privacy and compliance lead, confirms with Kestrel Ridge's IT security manager, Owen Tremblay, that the contract clause is about PHI. Owen's answer is short: yes, that's what it's for, and he'd rather the freezer monitoring stayed up. Nadia files the confirmation with the contract so the context doesn't get dropped again.

**Verification:** The next change under the revised standard goes out as a tracked change with named owners for each affected segment, and every owner acknowledges it before the window. The sensor network gets an exception record with an owner, a reason, the isolation controls, and a review date.

The rule didn't break the freezers. A translation did.

## Key takeaways

- Rules travel a long path, from statute to regulation, guidance, contract or standard, policy, procedure, and config. Every hop rewrites the payload.
- Requirements get fragmented, and the scope, definitions, and purpose usually stay with the first fragment. Reassemble before you implement.
- Every rule has two clocks: when it takes effect, and when your org actually changes. Always ask which one someone means.
- The last hops are inside your org, and that's where most translation loss happens and where it's easiest to fix. Your team is a hop too.
- When a requirement seems wrong, traceroute it and take it to the owner of the hop where it changed shape.
