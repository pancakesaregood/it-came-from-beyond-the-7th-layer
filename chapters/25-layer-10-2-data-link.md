# 10.2 Data Link: Who Goes There?

*Legal Roles and Boundaries*

The clinic portal goes down at 7:40 on a Monday morning, which is when clinics start booking specimen pickups for the day. By 8:15, there are three companies on the bridge: Halvorsen, Corvid Managed Services (which runs the portal's hosting and load balancers), and the payment processor whose hosted payment form lets clinics pay their invoices.

The outage itself is fixed by 9:00. A certificate on the load balancer had expired. Corvid replaced it, and while they were in there, one of their engineers fixed a long-standing annoyance: the payment form, which loads from the processor's domain, had been throwing browser warnings on some clinic machines. The engineer configured the load balancer to proxy the payment form's path through the portal's own domain. Warnings gone. Everyone's happy.

Until Thursday, when Kenji Sato reviews the change and goes pale. The payment form used to send card data straight from the clinic's browser to the processor. Now it flows through Halvorsen's load balancer, which Corvid manages. Card data is passing through systems that were deliberately kept out of PCI DSS scope.

By the next meeting, nobody's talking about load balancers. They're arguing about whose problem this is. Corvid says they made the change Halvorsen's ticket asked for. Halvorsen says nobody asked Corvid to touch the payment path. The processor says their form was fine, and what customers do in front of it is the customer's responsibility. Everyone's pointing at a line, and nobody can agree where the line is.

That line is what 10.2 is about.

## What lives at this layer

10.2 is about boundaries: where your organization's legal responsibility ends and someone else's begins. Three things live here:

- **Legal roles.** Laws assign different obligations to different roles. The organization that decides why personal data is processed has different duties from the vendor that processes it on its behalf. Your role decides which parts of a law are yours.
- **Contracts.** Agreements with customers, vendors, and partners: service agreements, SLAs, data sharing agreements, processor agreements, business associate agreements, and security schedules. They allocate responsibility, and they often add obligations on top of the law.
- **Shared responsibility.** In cloud and managed services, responsibility for security is split between the provider and the customer, and the split moves depending on the service.

Funding conditions live here too. When an organization accepts public funding or a research grant, the agreement often comes with conditions about data handling, reporting, and record keeping. Those are contractual obligations that arrived with the money.

## The networking analogy

### The demarc

Every network engineer who's dealt with a carrier knows the **demarc**: the demarcation point where the carrier's responsibility ends and the customer's begins. In US telecom regulation, the demarcation point is a defined concept (47 C.F.R. § 68.105), and in practice it's often a physical box on the wall, a smart jack or NID. Everything on the carrier's side is theirs to fix. Everything on your side is yours.

The demarc is useful because it settles arguments before they start. When the circuit's down, the first question is "which side of the demarc is the fault on?", and the answer decides who gets a truck roll.

Legal roles are demarcs. They decide which side of a boundary a given obligation falls on. And like a physical demarc, they only settle arguments if everyone agrees where they are before something breaks.

**What this predicts:** the time to find the demarc is before the outage. If you only start asking "whose responsibility is this?" during an incident, every answer will be shaped by who wants to avoid the blame.

### Shared responsibility: a demarc that moves

Cloud providers publish shared responsibility models that describe how security duties split between provider and customer. The pattern is consistent: with infrastructure as a service, the provider handles the physical facilities and the virtualization layer, and the customer handles nearly everything above. With platform services, the provider takes on more. With software as a service, the provider handles most of the stack, and the customer is left with things like identity, access, configuration, and the data itself.

It's a demarc, but one that moves depending on the service model, and the most common failure is assuming it's somewhere it isn't. Teams assume a managed database is backed up the way they want because it's managed. They assume a SaaS vendor reviews who has admin access because it's the vendor's platform. The provider's model usually says otherwise, in writing.

### Flow-down as route redistribution

Obligations don't just sit on one boundary. They travel. A customer's contract puts requirements on you, and you push the same requirements onto your vendors, who push them onto theirs. That's called flow-down, and it works like **route redistribution**.

When you redistribute routes from one protocol into another, the attributes don't carry over automatically. You have to set metrics, tags, and filters deliberately, or the receiving protocol gets the prefixes without the context. Redistribution without filtering can also cause loops and suboptimal paths.

**What this predicts:** when obligations flow down, check that the details came with them. If your customer requires "storage and access in Canada" and your vendor contract only says "storage in Canada," the redistribution dropped an attribute. That gap is invisible until something goes wrong, at which point you're responsible for a promise you can't pass along.

> **Where the analogy breaks:** A demarc is physical and obvious. You can see the box. A legal boundary lives in contract language most IT people have never read, and its exact position can depend on interpretation. Also, a carrier demarc is a single point. Legal responsibility often overlaps: two organizations can both have duties about the same data at the same time, and some laws make several parties answerable for the same failure. Treat the demarc as a starting point for the conversation, not a ruling.

## The framework behind it

### Three role systems, side by side

Privacy and health laws in different jurisdictions assign roles in similar but not identical ways. Here are three systems the book uses throughout. They're *similar*, and it's tempting to treat them as equivalent. They aren't.

**GDPR: controller and processor.** A **controller** determines the purposes and means of processing personal data. A **processor** processes personal data on behalf of a controller (GDPR, art. 4(7) and 4(8)). Two or more organizations that jointly decide purposes and means are **joint controllers** (art. 26). The processor relationship has to be governed by a contract that covers specific matters, including that the processor acts only on the controller's documented instructions, keeps the data secure, and only engages sub-processors with the controller's authorization (art. 28).

**Ontario's PHIPA: custodian and agent.** A **health information custodian** is, broadly, a person or organization that has custody or control of personal health information as a result of its work in health care, such as a hospital. An **agent** acts for or on behalf of a custodian in respect of personal health information, for the custodian's purposes and not its own (PHIPA, s. 2). The custodian remains responsible for personal health information in its custody or control, and may only permit agents to handle it on its behalf under conditions the act sets out (s. 17(1)). PHIPA also has a provision for anyone who supplies goods or services that let a custodian handle personal health information electronically (s. 10(4)).

**HIPAA: covered entity and business associate.** **Covered entities** are health plans, health care clearinghouses, and health care providers that conduct certain transactions electronically. A **business associate** creates, receives, maintains, or transmits protected health information on behalf of a covered entity, for specific functions (45 C.F.R. § 160.103). Covered entities need written agreements with their business associates that meet specific requirements (45 C.F.R. § 164.504(e)), and business associates are themselves directly responsible for complying with parts of the HIPAA rules.

For Halvorsen, that means one company, three role systems. It's acting on Kestrel Ridge's behalf under PHIPA, as a business associate to Bramblewood under HIPAA, and as a controller for its own employee and customer records in the Netherlands under the GDPR, among other roles. Each role puts the demarc in a slightly different place.

> **Not legal advice:** Which role your organization plays under any of these laws depends on the facts and is a question for privacy and legal. The same organization can be a controller for some data and a processor for other data, sometimes in the same system.

### Flow-down is sometimes required by law

Flow-down isn't just a contracting habit. Some laws require it. Under the GDPR, when a processor engages a sub-processor, the same data protection obligations set out in the controller-processor contract have to be imposed on the sub-processor (art. 28(4)). Under HIPAA, business associates have to obtain similar assurances from subcontractors that handle protected health information on their behalf. When a contract you're asked to sign has a long flow-down clause, it's often implementing a legal requirement, not just a customer's preference.

### PCI DSS and third-party service providers

PCI DSS has its own version of the demarc. Organizations have to manage the third-party service providers they share account data with or who could affect its security, including keeping a list of them and maintaining information about which PCI DSS requirements each provider handles and which the organization handles itself (PCI DSS v4.0.1, requirement 12.8). That's a written demarc, and it exists because "we thought the provider did that" is one of the most common ways scope gets out of control.

### Funding conditions

Public funding agreements and research grants often come with data obligations. In Canada, for example, the federal research funding agencies have a research data management policy that sets expectations for data management plans (Tri-Agency, 2021). In the US, federal awards are governed by uniform rules that include record retention and reporting requirements (2 C.F.R. part 200). If your org runs on grants, some of your Layer 10 obligations arrived as conditions of funding, and the funder is a party whose requirements route to you, which is a 10.3 topic.

## In the packet

At 10.2, a Rule picks up its **Obligation**: which role it lands on, and where the demarc sits. The same privacy law puts different duties on the organization responsible for the data and on the vendor acting for it. In header terms, Obligation refines **Dst**, and it's the field most often lost when a Rule is passed down.

The most common cross-layer failure that starts here is an obligation that changes owner in transit. A duty that legally belongs to the customer arrives at Halvorsen through a contract, gets restated internally without the contract reference, and reaches the engineer as "the law requires us to." The Via field has been stripped, and with it the information about who can actually negotiate. Chapter 33 covers that kind of address translation across layers.

## Failure symptoms

| Symptom | What's probably happening |
|---|---|
| "Whose responsibility is that?" asked for the first time during an incident | Demarc never agreed |
| "It's a managed service, so they handle security" | Shared responsibility model unread |
| A customer contract promises more than your vendor contract delivers | Flow-down dropped an attribute |
| Nobody in IT has seen the contract that governs the system they run | Boundary invisible to the people who operate it |
| A vendor makes a change that moves data across a scope boundary | Responsibility split doesn't cover changes |
| Legal roles described loosely ("they're like our processor") | Roles from different laws treated as equivalent |
| A new vendor is onboarded without privacy or security review | Boundary added without anyone checking where it sits |

## Show commands

```
layer10# show demarc
! For this system or data, where does our responsibility end?
! Where does the vendor's begin? Where's that written down?
! What does the provider's shared responsibility model actually say?
```

```
layer10# show legal-role <party>
! What role does this party play for this data: controller, processor,
!   custodian, agent, covered entity, business associate, something else?
! What role do we play? Is it the same for every dataset in the system?
! Who confirmed this, and when?
```

```
layer10# show flow-down
! What did our customer contracts require of us for this system?
! Did those requirements make it into our vendor contracts?
! Which attributes got dropped in the redistribution?
```

## Fixes

### What you control

- **Ask to see the contract.** Not the whole thing, just the security and data schedules for the systems you run. Most IT teams have never seen them, and the people holding them are usually happy to share the relevant parts.
- **Keep a responsibility matrix for your systems.** For each managed or cloud service: what the provider handles, what you handle, and where that's written down. If you're in PCI DSS scope, you probably need one anyway.
- **Put boundaries into change control.** Any change that could move data across a scope or responsibility boundary, such as new proxies, integrations, log destinations, or vendor access, should trigger a review. That's a checkbox, not a meeting.

### What to escalate

- **Flow-down gaps.** When a customer obligation isn't reflected in a vendor contract, take it to whoever owns the contracts, with the specific clauses side by side.
- **Unclear roles.** If nobody can say whether a vendor is acting on your behalf or independently for a given dataset, that's a question for privacy before the next change, not after the next incident.
- **Demarc disputes.** If you and a vendor genuinely disagree about where responsibility sits, escalate to the contract owners on both sides rather than settling it engineer to engineer.

### Who to bring in

- **Privacy and legal** to confirm legal roles and contract interpretation.
- **Procurement or vendor management** for contract gaps and renegotiation.
- **Your QSA or assessor** for any change that might affect PCI DSS scope.
- **The vendor's account team**, through the channel the contract specifies, when the boundary itself needs to move.

## Scenario

Back to the payment form and the three companies pointing at each other.

**The wrong first guess:** The meeting starts as a fight about fault. Kenji thinks Corvid acted outside its change scope. Ray Dufresne from Corvid points out that Halvorsen's ticket said "fix the portal certificate and resolve related browser errors," and the payment form warning was a browser error. The processor's representative reads a line from their terms about merchant responsibility and drops off the call. Everyone's arguing at 10.2, but without a map of where the demarcs are.

**`show demarc`:** Priya Nair stops the blame conversation with a simple question: "Before we decide whose fault it is, can we write down whose responsibility each piece is supposed to be?" She pulls up the three documents that actually define the boundaries:

- **The processor's integration guide:** with the hosted payment form, card data goes directly from the customer's browser to the processor, and merchants who use it unmodified keep the payment path out of their environment.
- **Halvorsen's PCI DSS responsibility matrix:** it lists Corvid as responsible for "hosting infrastructure and load balancers" and Halvorsen as responsible for "application configuration." It doesn't mention the payment path at all.
- **Corvid's managed services agreement:** it says Corvid performs changes "as requested by the customer," and that changes affecting security scope require customer approval.

**`show flow-down`:** Put next to each other, the gap is obvious. Halvorsen's scoping depended on the payment path never touching its systems. That assumption lived in Kenji's head and in an architecture diagram. It never made it into the responsibility matrix, and it never made it into Corvid's change process. Corvid's engineer had no way to know the payment path was a boundary, because nobody had told Corvid it was one.

**The fix:**

- **What Halvorsen controls:** Kenji has the proxy configuration reverted that day, with Corvid's help, and the original direct path restored. The browser warnings come back, and Grace Okafor's team traces them to the portal's own content security policy, which some stricter browsers enforced in a way that clashed with the processor's form. They fix the policy, and the form loads cleanly without being proxied.
- **What gets escalated:** Nadia Rahman treats the four days of proxied traffic as a potential security incident. She works with the processor and Halvorsen's QSA to assess whether card data was stored or logged anywhere along the way. The load balancer's logs show headers only, not request bodies, and that finding is documented.
- **Who they bring in:** The QSA confirms what evidence they'll need to see for the next assessment. Linda Park and Corvid's account lead agree to a contract amendment: changes to any path listed as a scope boundary need written approval from Halvorsen security.

**Verification:** The responsibility matrix gets a new row, "payment form path: must remain direct from browser to processor; no proxying, inspection, or caching by Halvorsen or Corvid," with Kenji as the owner. Corvid adds the payment path to its change checklist for the Halvorsen account. Three weeks later, a Corvid engineer working on an unrelated ticket stops and asks before touching anything on that path. The demarc is on the wall now, where everyone can see it.

## Key takeaways

- Legal roles are demarcs: they decide which side of a boundary an obligation falls on. Agree where they are before something breaks.
- Controller and processor, custodian and agent, covered entity and business associate are similar, not equivalent. Use each system's own terms.
- Shared responsibility models describe a demarc that moves with the service model. Read the one for the service you actually use.
- Flow-down is route redistribution. Check that the attributes made it across, or you'll be responsible for promises you can't pass along.
- Put scope and responsibility boundaries into change control, so the people making changes know where the demarcs are.
