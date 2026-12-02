# 10.3 Network: They Came From the Regulator

*Institutions and Stakeholders*

Linda Park forwards the email to Kenji Sato with one line on top: "Need this done before renewal. Can you scope it?"

The email is from Halvorsen's insurance broker. Halvorsen's cyber insurance policy renews in two months, and the broker has "flagged some requirements from the underwriter." Item one: Halvorsen needs to deploy a specific endpoint detection and response product, named by brand, on all endpoints and servers before renewal.

Kenji reads it twice. Halvorsen already runs an EDR product, a different one, on almost everything. It's been in place for two years. It works. Replacing it would take months, cost real money, and leave a gap during the cutover. He replies to Linda: "Are we sure the insurer requires that specific product? That would be unusual."

Linda doesn't know. The broker said "requirements from the underwriter." The underwriter is a big insurance company in another city. Nobody at Halvorsen has ever talked to them. The requirement arrived the way most Layer 10 requirements arrive: second-hand, through an intermediary, with the source a few hops away.

To figure out what the insurer actually wants, Kenji needs to understand how requirements route to Halvorsen in the first place.

## What lives at this layer

10.3 is about the institutions that can place requirements on your organization, and the paths those requirements take to reach you.

Here's a partial list of who's out there:

- **Legislators**, who pass the laws.
- **Regulators**, who make rules, publish guidance, investigate, and enforce. In this book's three jurisdictions, that includes bodies like the Office of the Privacy Commissioner of Canada, Ontario's Information and Privacy Commissioner, the US Department of Health and Human Services' Office for Civil Rights (which enforces HIPAA's privacy and security rules), the Dutch data protection authority (Autoriteit Persoonsgegevens), and, coordinating the national authorities and issuing EU-wide guidance, the European Data Protection Board.
- **Standards bodies**, like ISO and IEC, NIST, and the PCI Security Standards Council.
- **Auditors and certifiers**, who assess you against requirements.
- **Card brands and payment processors**, who enforce payment security through contracts.
- **Insurers**, who set conditions for coverage.
- **Funders**, who attach conditions to grants and public funding.
- **Customers**, especially large ones, who push requirements down through contracts.
- **Employee representatives**, such as unions under collective agreements and, in some countries, works councils with legal rights to be consulted on certain workplace systems.
- **Professional bodies**, whose codes and licensing rules govern professionals on your staff.
- **The public and the media**, who don't issue requirements but whose expectations shape what everyone else does.

Most of these institutions will never contact your IT team directly. Their requirements reach you through intermediaries: your compliance team, legal, procurement, a broker, a customer's security team, an auditor's findings. The path matters, because every intermediary is a hop, and as 10.4 (Chapter 27) explains, every hop translates.

## The networking analogy

### BGP: routes learned second-hand

BGP is the right analogy here because it's how the internet handles reachability information that originates far away and arrives through other networks.

A route in BGP originates in one autonomous system and propagates from AS to AS. By the time it reaches you, it carries an **AS path**: the list of networks it passed through. You almost never peer with the originating AS directly. You learn its routes through your upstream providers and peers, each of which may have applied its own policy along the way: filtering some routes, preferring others, changing attributes.

Requirements work the same way. A regulator originates a rule. It propagates through guidance, industry associations, auditors, contracts, and your own compliance team. By the time it reaches you, it has an AS path, whether anyone wrote it down or not.

**What this predicts:** when a requirement seems strange, look at its AS path. Which institution originated it, and which intermediaries did it pass through? The intermediary that changed it is usually the one you can talk to.

### Peering vs transit

In BGP, a **transit** provider carries your traffic to the whole internet and gives you everyone's routes. A **peer** exchanges routes for its own networks and its customers, usually with no money changing hands.

Your compliance and privacy teams are your transit provider for Layer 10. They carry the full routing table from regulators, standards bodies, and legal developments to the rest of your org. A few direct peering relationships make sense too: your security team might participate directly in an industry information-sharing group, or your privacy officer might attend a regulator's consultations. But for most IT people, nearly every Layer 10 route arrives via transit.

**What this predicts:** invest in the transit relationship. If your relationship with compliance is bad, you'll still get routes, just fewer, with less detail, and later.

### Communities: the tags that don't always get forwarded

BGP communities are tags attached to routes that tell downstream networks how to treat them: don't export this, prefer this, this route is from a customer. They're incredibly useful, with one notorious catch. On common platforms, a router doesn't send communities to its neighbors unless you configure it to (on Cisco IOS, for example, that's `neighbor ... send-community`). Forget that line, and the route arrives with its tags stripped.

Requirements carry tags too: "this is required," "this is recommended," "this is one example of an acceptable control," "this only applies to systems handling payment data." And just like communities, those tags often get stripped somewhere along the path. A recommendation arrives as a requirement. An example arrives as the only acceptable option. A narrow requirement arrives as a broad one.

**What this predicts:** when a requirement arrives without its tags, ask for them. "Is this required, or recommended? Is that product an example, or the only option?" Those questions recover the communities that got stripped.

> **Where the analogy breaks:** BGP routes carry their AS path automatically, in the protocol. Requirements don't. Nobody stamps "originated by the regulator, modified by the broker" on an email. You have to reconstruct the path by asking. Also, BGP routes are all the same kind of thing. Requirements from different institutions carry very different authority, which is why you need the rule-source table (Chapter 23) alongside the routing map.

## The framework behind it

### Stakeholders and salience

Management researchers have spent decades studying how organizations deal with the many groups that affect them or are affected by them. R. Edward Freeman's work made the term "stakeholder" mainstream in strategic management (Freeman, 1984). The more practical question, which stakeholders actually get attention, was addressed by Ronald Mitchell, Bradley Agle, and Donna Wood, who proposed that a stakeholder's **salience** depends on three attributes (Mitchell et al., 1997):

- **Power:** can they make the organization do something it otherwise wouldn't?
- **Legitimacy:** is their claim seen as proper and appropriate?
- **Urgency:** does their claim demand immediate attention?

Stakeholders with all three get attention right away. Stakeholders with only one or two can wait for years.

That explains a lot of IT life. A regulator with an open investigation has power, legitimacy, and urgency, and everything else stops. The same regulator's guidance, published three years ago and never enforced against you, has power and legitimacy but no urgency, so it sits in a backlog. An insurer two months before renewal has urgency and power (it can decline coverage) and a fairly legitimate claim, so its broker's email jumps the queue.

**What this predicts:** the order requirements get worked on reflects salience, not just importance. If something important keeps getting deprioritized, it's probably missing urgency, and the fix might be to make the urgency visible ("this guidance is what auditors will test in six months") rather than to argue it's important.

### Why everyone ends up with the same controls

If you've worked in more than one hospital, bank, or university, you've noticed they look alike. Same frameworks, same policies, same audit findings, sometimes the same paragraphs in their security policies. Paul DiMaggio and Walter Powell explained why organizations in the same field come to resemble one another, a process they called **institutional isomorphism** (DiMaggio & Powell, 1983). They described three mechanisms:

- **Coercive:** pressure from institutions that organizations depend on, such as regulators, powerful customers, and funders. "We do this because we're required to."
- **Mimetic:** copying under uncertainty. When nobody knows the right answer, organizations copy peers that seem successful. "We do this because everyone else does."
- **Normative:** shared professional norms, spread through training, certifications, and professional networks. "We do this because that's what professionals do."

All three are rational. But they're very different sources, and only the first one is actually a requirement. When a control exists because "every other hospital has it," that's mimetic, and it can be revisited in a way a coercive requirement can't. Being able to tell them apart is the 10.3 version of `show rule-source`.

> **Evidence check (E2):** Stakeholder theory and institutional theory are both well established and widely cited in management research. They're lenses for understanding behavior, not measuring tools. Use them to ask better questions, not to score your stakeholders.

### Employee representatives

One institution IT people often forget is employee representation. In many places, unions and collective agreements can include provisions about workplace monitoring, technology changes, or data about employees. In the Netherlands, works councils have a legal right to approve certain decisions, including the introduction of systems that can monitor employees' attendance, behavior, or performance (Works Councils Act, art. 27(1)(l)). A security tool that logs user activity can fall into that category.

You don't have to take a side on labor relations. You do need to know that these institutions exist, that their rights come from law or contract, and that a technical rollout can need their involvement. Finding out after deployment is expensive for everyone.

### Insurers as a source of requirements

Cyber insurers have become a noticeable source of security requirements for many organizations. It's common for insurance applications and renewals to ask detailed questions about specific controls, such as multi-factor authentication, backups, and endpoint protection, and for coverage or premiums to depend on the answers.

People see this trend differently. Some security practitioners welcome it, because it puts financial weight behind controls they've been asking for. Others worry that questionnaires reward having a control on paper more than operating it well, or that they push organizations toward particular products. Either way, the important point for troubleshooting is the rule source: an insurer's condition is a contract term between your org and the insurer. It isn't a law, and its exact wording matters.

## In the packet

At 10.3, a Rule picks up its **Claim**: which institution is asserting it, and with what weight. In header terms, this is the start of the **Via** field, the Rule's AS path. A requirement asserted by a regulator, then restated by a customer, then by a broker, carries three hops of Via before it ever reaches your org.

Traffic also flows the other way at this layer. Organizations signal upward to institutions through audit evidence, consultation responses, industry groups, and incident reports, and those signals work like BGP route advertisements: you advertise to your upstream, under rules about what you're allowed to advertise. The most common cross-layer failure is forgetting that channel exists, and treating every Rule as something that only ever flows down. Chapter 32 covers how orgs signal Layer 10.

## Failure symptoms

| Symptom | What's probably happening |
|---|---|
| "The insurer requires..." / "The auditor requires..." with no document | AS path unknown. Requirement learned second-hand. |
| A product name where you'd expect a capability | A community stripped, or an intermediary's preference added |
| "Every other hospital does it" offered as a requirement | Mimetic pressure mistaken for coercive |
| Important guidance sits in the backlog for years | Low urgency, not low importance |
| A rollout gets stopped by a group nobody consulted | An institution missing from the routing map |
| IT only hears about regulators through rumor | Poor transit relationship with compliance |

## Show commands

```
layer10# show bgp neighbors
! Which institutions can place requirements on us?
! Which ones do we hear from directly, and which only through intermediaries?
! Who's our transit provider for each one?
```

```
layer10# show route-origin <requirement>
! Which institution originated this requirement?
! What's the AS path: who did it pass through on the way to us?
! Did any hop add, remove, or change something?
! Which tags got stripped: required vs recommended, example vs only option?
```

```
layer10# show stakeholder salience
! Does this institution have power over us here? Legitimacy? Urgency?
! Is this requirement coercive, mimetic, or normative?
! If it's important but stalled, what's missing?
```

## Fixes

### What you control

- **Ask for the original.** Before you scope any work, ask for the document the requirement came from: the questionnaire, the guidance, the finding, the contract clause. Forwarded summaries are where communities get stripped.
- **Translate products back into capabilities.** When a requirement names a product, ask what capability it's after. Most institutions care about outcomes ("endpoint detection and response on all endpoints"), not brands.
- **Build your routing map.** Keep a simple list of the institutions that can place requirements on your systems, and who your contact is for each. It's the 10.3 version of a network diagram.

### What to escalate

- **Requirements with no traceable origin.** If nobody can produce the original, escalate to whoever owns the relationship with that institution (compliance for regulators, the broker relationship owner for insurers, the contract owner for customers).
- **Missing institutions.** If a project affects employees, customers, or regulated data, ask whether any institution needs to be consulted before rollout, not after.

### Who to bring in

- **Compliance or privacy** as your transit provider for regulators and standards bodies.
- **Legal** for anything involving works councils, unions, or other legal consultation rights.
- **Whoever owns the relationship** with the insurer, funder, or customer, to get the original text and ask clarifying questions through the right channel.

## Scenario

Back to the EDR requirement.

**The wrong first guess:** Kenji's first instinct is that the insurer is being unreasonable. Linda's is that renewal is two months out and they'd better comply. Both of them are treating the broker's email as the insurer's requirement, and neither has seen the insurer's actual words.

**`show route-origin <requirement>`:** Kenji asks for the insurer's actual renewal application, which takes the broker a week to send. The AS path turns out to be:

1. **The insurer** asks, in the renewal questionnaire: "Is endpoint detection and response (EDR) deployed on all endpoints and servers? If not, describe the coverage gaps and your remediation plan."
2. **The broker** summarizes this for Halvorsen and, trying to be helpful, adds a recommendation for an EDR product the broker has seen other clients use. In the summary, the recommendation and the requirement end up in the same bullet point.
3. **Linda** forwards the summary to Kenji.

The insurer's requirement is a capability, not a product. The product name was added at the broker hop, and the "recommendation" community got stripped when the two ideas were merged into one bullet.

**`show stakeholder salience`:** The capability requirement is real, though, with power and urgency behind it, so Kenji checks coverage instead of arguing. Halvorsen's existing EDR covers every endpoint in Canada and the US. It doesn't cover Halvorsen Europe's servers in Rotterdam, which were inherited in the acquisition and still run the old company's antivirus. That's a real gap, and the questionnaire asks about it directly.

**The fix:**

- **What Kenji controls:** He drafts an accurate answer, with deployment numbers: EDR on all endpoints and servers in Canada and the US, Rotterdam on a dated remediation plan.
- **What gets escalated:** The Rotterdam rollout turns out to need more than a deployment ticket. Joost de Vries points out that the EDR product logs user activity on the servers, and in the Netherlands, systems that can monitor employees may need works council approval under the Works Councils Act. Kenji escalates that to Nadia Rahman and Halvorsen Europe's management rather than pushing ahead.
- **Who they bring in:** Nadia brings in Dutch employment counsel, who confirms the consultation process. Halvorsen Europe's management presents the rollout to the works council with a clear description of what the tool logs, who can see it, and what it's used for. Linda asks the broker to separate requirements from recommendations in future summaries.

**Verification:** The renewal application goes in with an accurate answer and a remediation date. The insurer accepts the plan. The works council approves the rollout with an agreed limit on how the logs can be used, and the Rotterdam servers are covered six weeks later. Kenji adds the insurer, the broker, and the works council to Halvorsen's routing map, with a contact for each.

Nobody was wrong, exactly. The broker was trying to help, and the route arrived with the wrong communities.

## Key takeaways

- Most Layer 10 requirements reach you second-hand. Reconstruct the AS path: who originated it, and who it passed through.
- Your compliance and privacy teams are your transit provider. Invest in that relationship before you need it.
- Requirements carry tags (required vs recommended, example vs only option) that often get stripped in transit. Ask for them back.
- Salience (power, legitimacy, urgency) explains which requirements get worked on first. Important but stalled usually means missing urgency.
- Not every shared practice is a requirement. Coercive, mimetic, and normative pressures look alike from inside, but only one of them is mandatory.
