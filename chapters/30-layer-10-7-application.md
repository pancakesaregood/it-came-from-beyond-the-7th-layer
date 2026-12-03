# 10.7 Application: What the Rule Was Trying to Save

*Intent and Public Interest*

Dana Kowalski has a good idea, and she's excited about it.

Halvorsen Clinical Logistics now has eight months of specimen-tracking data: every pickup, every drop-off, every delay, across all of Kestrel Ridge's sites. Dana's operations team wants to use it to optimize routes. Which clinics generate the most pickups, and when? Which runs are always late? Where could one driver cover two stops? It's exactly the kind of analysis that would cut costs and get specimens to the lab faster, which is good for patients too.

She asks Priya Nair to set up a copy of the tracking database for the analytics team.

Nadia Rahman sees the request and says no.

Dana's frustrated, and she says so in the next meeting. "It's our data. We collected it. We're using it to make the service better for the hospital. What exactly is the problem?"

Nadia's answer starts with "the privacy rules don't allow it," and that's where the meeting stalls. Dana hears a rule standing in the way of a good outcome. Nadia hears someone who wants to use patient information for something the patients never agreed to. They're both arguing about positions. Neither of them has said out loud what they're actually trying to protect.

## What lives at this layer

10.7 is the top of the stack: the purpose. Every rule at Layer 10 exists to protect something or someone, and knowing what that is changes how you work with the rule.

Things that live here:

- **The intent of a rule.** The specific harm it's trying to prevent, or the outcome it's trying to produce.
- **The public interest.** The broader reasons societies make rules at all: protecting people from risks they can't see or control, keeping markets and shared systems trustworthy, and balancing competing needs.
- **Mission and ethics.** Your organization's purpose, and the professional obligations of the people who work there, which sit beside the law and sometimes ask for more.

This is the layer where the conversation with compliance stops being about "can we?" and starts being about "how do we do this in a way that protects what the rule protects?"

## The networking analogy

### Reading the RFC, not just the keywords

Network people know RFC 2119, the document that defines what MUST, SHOULD, and MAY mean in specifications. Those keywords are essential. They tell an implementer exactly what's required. But anyone who's implemented a protocol from an RFC knows the keywords aren't the whole document. Good RFCs explain *why*: the problem being solved, the design rationale, and the security considerations. When the keywords leave a situation uncovered, the rationale is how you figure out what the authors would have wanted.

Rules work the same way. The literal requirement is the MUST. The intent is the rationale. If you only read the keywords, every situation the authors didn't foresee turns into an argument. If you read the rationale too, you can often find an answer both sides agree serves the rule's purpose.

**What this predicts:** before you argue about whether something is allowed, read the rationale. Find what the rule is protecting. That turns "can we?" into "how can we do this without causing the harm the rule is about?"

### Payload vs headers

The second analogy is simpler. Everything below 10.7 is headers: jurisdiction, roles, institutions, delivery, assurance, interpretation. They're essential for getting the requirement to you intact. But the payload is the purpose, and if the headers arrive perfectly and the payload is missing, you've delivered nothing useful.

At 8.7 (Chapter 14), this was the XY problem: someone wants X, decides Y is the way to get it, and asks about Y without ever mentioning X. Fisher and Ury's positions and interests are the same idea. At Layer 10, the rule's text is often the position, and its intent is the interest. Dana's "give us the database" is a position too.

> **Where the analogy breaks:** RFCs usually have a single authoring group and a rationale written down in one place. Rules often have many authors over many years, and their intent can be contested, even among the people who wrote them. And unlike an RFC, knowing a rule's intent never gives you permission to ignore its text. Intent helps you meet the rule well and helps you talk to compliance. It doesn't replace the requirement.

## The framework behind it

### Where intent is written down

Intent isn't a mystery. Many rules state it outright, if you know where to look.

- **Purpose clauses.** Many Canadian statutes open with a section stating their purpose. PIPEDA's purpose section describes balancing two things: individuals' right of privacy in their personal information, and organizations' need to collect, use, and disclose it for purposes a reasonable person would consider appropriate (PIPEDA, s. 3). Ontario's PHIPA lists its purposes, which include protecting the confidentiality of personal health information and individuals' privacy while facilitating the effective provision of health care (PHIPA, s. 1(a)).
- **Recitals.** EU regulations begin with recitals that explain the reasons behind the articles. The GDPR has 173 of them, and they're often the best place to understand what an article is for.
- **Regulator guidance.** Regulators publish guidance, decisions, and FAQs that explain how they read the rules and what they're concerned about.
- **Objective statements in standards.** PCI DSS v4.0's customized approach gives many requirements a stated objective, so organizations can design alternative controls that meet it. That's a standards body writing its rationale into the requirement.

### Why societies regulate

Knowing why rules exist in general helps you read any specific one. Textbooks on regulation describe common reasons governments step in (Baldwin et al., 2012), and a few matter constantly in IT:

- **Information gaps.** People often can't see how their data is handled, or judge whether a vendor's security is any good. Rules requiring disclosure, notification, and minimum safeguards address that.
- **Costs that fall on others.** When an organization's security fails, much of the harm can land on people who had no say: customers, patients, the public. Rules can push some of that cost back.
- **Shared systems that depend on trust.** Payment networks, health systems, and critical infrastructure only work if everyone can trust that participants meet a baseline.
- **Balancing competing needs.** Many rules exist less to forbid things than to set the terms on which something useful can happen, like using health information to deliver care while protecting patients' privacy.

People disagree, sometimes strongly, about how much regulation is right in any given area. Some argue that more rules protect people better. Others argue that rules can impose costs, slow useful innovation, or fail to achieve their aims. Those debates are real and legitimate, and this book doesn't take a side in them. For troubleshooting, the point is simpler: once you know which of these purposes a rule serves, you know what a good solution has to protect.

### Professional ethics

Professionals have obligations that sit beside the law. The ACM's Code of Ethics and Professional Conduct, for example, asks computing professionals to contribute to society and human well-being, avoid harm, respect privacy, and design systems that are robustly and usably secure (ACM, 2018). Clinicians, lawyers, and accountants have their own codes.

Those codes rarely tell you what to configure. But they're a useful check at 10.7, because they ask the same question the rules ask, from the inside: who could this hurt, and have we done what we reasonably can to prevent it?

### Decisions held in trust

Some decisions are made for people who can't see them: who reads patient records, how tax money is spent, what Halvorsen does with data a hospital entrusted to it, what an admin does with keys to systems a region depends on. The people those decisions serve usually can't check them, challenge them, or take their business elsewhere. That's what it means to hold something **in trust**, and it's where the public interest stops being the reason behind someone else's rule and becomes part of your own decision.

Two things follow. First, Purpose has a second half. A rule prevents a harm, and it protects someone: patients, citizens, customers, the people downstream of a shared system. Name them when you run `show intent`, because a design that suits everyone in the meeting can still fail the people who weren't in it. Second, a trust decision widens the transparency test in Chapter 40. That one asks whether you'd be comfortable if everyone involved knew what you did. The trust test asks it of the people who weren't in the room: would the people the decision is held for accept it if they could see it, and would the record let them? Public bodies build that second half into how they work (Chapter 15).

Acceptance is where the test starts, not where it ends. A necessary security control can be unpopular, a popular shortcut can still be wrong, and the people affected often want different things. So the fuller test is about stewardship: could you justify the decision to them, or to the people who speak for them? Is it lawful, necessary, and proportionate to the harm it prevents? Can the people it affects challenge it? And who, independent of you, checks that you acted properly? Transparency doesn't mean telling everyone everything. Some decisions rest on confidential information, and then accountability means review by someone authorized and independent: an auditor, a privacy officer, a regulator, a court.

> **Evidence check (E3, E4):** Duties owed to people who depend on your judgment are old and well established in law and professional practice, as fiduciary duties, custodians' duties (PHIPA, s. 17, is one), and public office. Treating "who it's held for" as part of a rule's Purpose, and the trust test itself, are this book's synthesis. Holding something in trust in this sense doesn't make every decision a legal fiduciary duty; whether one exists depends on the law and the relationship.

> **Not legal advice:** Knowing a rule's intent helps you design better solutions and have better conversations with compliance. It doesn't change what the rule requires. Whether a design meets a legal requirement is a decision for your privacy, compliance, and legal teams.

## In the packet

At 10.7, a Rule's innermost payload is its **Purpose**: the harm it exists to prevent, and the people it protects. It's the most abstract data in the whole stack, and so it sits deepest. Every header added at every layer below wraps around it, and the Message that finally reaches a person is often six headers away from it.

That's why the most common cross-layer failure involving 10.7 isn't a fault at 10.7 at all. It's a receiver who stops unwrapping too early. People react to the Message's outer header, argue about the Directive's scope, and never reach the Purpose, which is usually the one thing both sides agree on. Chapter 36 turns this into a method: decapsulating all the way down, and bringing the purpose back up to the conversation where it was lost.

## Failure symptoms

| Symptom | What's probably happening |
|---|---|
| "The rules don't allow it," with no explanation of why | Position without the interest |
| "It's our data, so we can use it" | Purpose limits not understood, or the rule's intent unknown |
| A design that meets the letter of a rule and obviously misses its point | Keywords read, rationale skipped |
| Endless argument about whether something is technically allowed | Nobody has asked what the rule protects |
| Compliance seen as blocking good outcomes | IT and compliance arguing positions, not interests |
| Someone proposes skipping a requirement because "the intent is met anyway" | Intent misused as a loophole |

## Show commands

```
layer10# show intent <rule>
! What does this rule say it's for? Purpose clause, recitals, guidance, objective?
! Which harm is it trying to prevent?
! Who does it protect, and could they see or check what we do with it?
```

```
layer10# show protected-interest
! In this specific situation, what could go wrong for the people the rule protects?
! Does our design prevent that? Could another design prevent it better?
! Who entrusted us with this, and who carries the cost if we're wrong?
! Could we justify it to the people affected, or to whoever speaks for them?
! Is it lawful, necessary, and proportionate to the harm it prevents?
! Can they challenge it, and who independently checks that we acted properly?
```

```
layer10# show positions
! What is each side asking for?
layer10# show interests
! Why? What does each side actually need?
! Is there a design that meets both needs and the rule's intent?
```

## Fixes

### What you control

- **Lead with the need, not the request.** When you ask compliance for something, describe the outcome you need ("route planning based on pickup volumes and times") before the method ("a copy of the database"). It's the XY problem in reverse.
- **Look up the intent yourself.** Read the purpose clause, the recitals, or the guidance before the meeting. You'll ask better questions, and compliance will notice.
- **Propose designs that protect the interest.** Minimize data, aggregate it, de-identify it, restrict access, shorten retention. Often the design that best protects the rule's purpose also meets your actual need.

### What to escalate

- **Valuable uses the rules may not allow.** Bring them to privacy or compliance as a question: "Here's what we're trying to achieve, and here's how we'd protect the people the rule protects. Is there a way?"
- **Requirements whose intent nobody can explain.** If no one can say what a rule protects, ask the owner. If the answer is "nothing anymore," that's a candidate for the escalation process in Chapter 40.

### Who to bring in

- **Privacy and compliance** as partners in designing the solution, not just approvers at the end.
- **The customer or data owner**, when the data belongs to someone else's relationship with the people it describes.
- **Legal**, when the question is what a rule permits.

## Scenario

Back to Dana, Nadia, and the specimen data.

**The wrong first guess:** The meeting stalls on positions. Dana wants the database copy. Nadia says the rules don't allow it. Linda Park, chairing, is about to ask Nadia for a formal opinion, which will take weeks and probably come back as "no."

**`show interests`:** Priya, asked to build the copy, asks a different question: "What does the analytics team actually need to see?" Pickup times, drop-off times, locations, run IDs, delays, volumes by site and hour. Do they need patient identifiers? No. Do they need specimen barcodes? Not really, just a count. Do they need individual records at all? Probably not, as long as they can see patterns.

Then Priya asks Nadia the mirror question. "What's the rule protecting here?"

**`show intent <rule>`:** Nadia walks through it. Halvorsen holds this data because Kestrel Ridge, a health information custodian, engaged it to move specimens. Halvorsen is acting on Kestrel Ridge's behalf, and it can only use patient information as Kestrel Ridge permits, for the purpose it was entrusted with (PHIPA, s. 17(1) and (2)). PHIPA's purposes include protecting the confidentiality of patients' health information while still allowing it to be used to deliver care. The harm the rule is aimed at is patient information being used for purposes patients and the hospital never expected, by people who don't need it. And it protects patients, who will never see the analytics feed and have no practical way to object to it, so the design has to be one they'd accept if they could, and one Kestrel Ridge's privacy office can check on their behalf.

Put that way, Dana's goal and the rule's purpose aren't in conflict at all. The analytics team doesn't need patient information. They need operational patterns.

**The fix:**

- **What Priya controls:** She designs an aggregated operations feed instead of a database copy: pickups and deliveries by site, hour, and run, with counts and timings, and no patient identifiers or barcodes. Small cells, such as a site with only one or two pickups in an hour, get rolled up so they can't be tied back to individual patients.
- **What gets escalated:** Nadia reviews the design. Because the source data came to Halvorsen under its agreement with Kestrel Ridge, she doesn't decide alone whether the aggregated feed is acceptable. She takes it to Kestrel Ridge.
- **Who they bring in:** Owen Tremblay and Kestrel Ridge's privacy office review the proposal. Faster specimen delivery helps them too. They agree in writing to Halvorsen using the aggregated, de-identified feed for route planning, with conditions on retention and on not attempting to re-identify the data. Nadia files the agreement with the contract.

**Verification:** The analytics team gets its feed. Two months later, Dana's team consolidates three routes and cuts average specimen transit time. Kestrel Ridge's lab director mentions it in a quarterly review. Nadia adds a line to Halvorsen's data handling standard: proposed secondary uses of customer data start with the question "what's the protected interest?", not "can we?"

The rule didn't block a good outcome. It shaped it into one that put nobody at risk.

## Key takeaways

- Every rule protects something or someone. Find out what, and the conversation changes from "can we?" to "how do we do this safely?"
- Intent is usually written down: purpose clauses, recitals, regulator guidance, and objective statements in standards.
- The rule's text is the position, and its intent is the interest. Your request is a position too. Lead with the need.
- Knowing the intent helps you design better solutions. It never gives you permission to skip the literal requirement.
- Some decisions are held in trust for people who can't see them. Name who a rule protects. Ask whether they'd accept your decision if they could see it, then whether you could justify it, whether it's proportionate, and who checks you.
- People reasonably disagree about how much regulation is right. You don't need to settle that to protect what a rule protects.
