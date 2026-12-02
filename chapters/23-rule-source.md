# The Rule From Nowhere

*show rule-source: Is This Really a Rule?*

It's year three, and the announcement goes out on a Tuesday. Dana Kowalski has been told the new clinic portal's admin accounts need to meet "compliance requirements," and she's been handed a list. Item four: all portal passwords must be changed every 90 days.

The helpdesk groans. The portal admins groan louder. Half of them already use a password manager, and they know what forced rotation produces: people pick `Winter2026!`, then `Spring2026!`, then call the helpdesk when they forget which season it is.

Priya Nair asks the question nobody else wants to ask in a meeting with a director present: "Which compliance requirement is that?"

Dana doesn't know. Neither does anyone else in the room. It's on the list, and the list came from somewhere official.

That question, "which requirement?", is the most useful question in this part of the book. It gets its own chapter, before any of the Layer 10 sublayers, because it applies to all of them.

## What lives here

Every rule comes from somewhere, and where it comes from decides almost everything that matters about it: who wrote it, who can change it, who can grant an exception, and how much weight it carries when it conflicts with something else. Here's the table.

| Rule source | Example | Who can grant an exception | How it changes |
|---|---|---|---|
| Statute | An act passed by a legislature | Only what the act itself allows | New legislation |
| Regulation | Detailed rules made under an act | The regulator, if the regulation allows it | Regulatory amendment |
| Regulator guidance | Published interpretations, FAQs, decisions | Not binding the same way, but it shows how the regulator reads the rules | The regulator updates it |
| Contract | A data sharing agreement, a customer's security schedule | The other party | Renegotiation |
| Certification or attestation standard | ISO/IEC 27001, the criteria behind a SOC 2 report, PCI DSS | The standard's own process | A new version of the standard |
| Internal policy | Your information security policy | The policy owner | Policy review |
| Procedure | A runbook or work instruction | The procedure owner | Usually just an edit |
| Habit | "We've always done it this way" | Anyone willing to ask | A conversation |

Three notes on reading it:

- **The order is by authority, not importance.** A procedure can matter enormously in practice, since it's what people actually do. But it carries less authority than the policy it implements, which carries less than the external obligation it exists to meet.
- **Some sources only bind you through another source.** PCI DSS isn't law in most places. It binds merchants mostly through contracts with the card brands and the banks that process their payments, and the PCI Security Standards Council says plainly that it doesn't enforce compliance itself (PCI SSC, FAQ 1212). Some jurisdictions do reference it in law: Nevada requires data collectors that accept payment cards to comply with it (NRS 603A.215). So "what kind of rule is PCI DSS?" can have more than one answer.
- **The exception column is the one people forget.** Asking the wrong person for an exception is a common way to waste a month at Layer 10.

In header terms, the rule-source table is the **Type** field for Rules (Chapter 6). Every Rule has one, and it's usually missing by the time the Rule reaches you.

## The networking analogy

### Administrative distance, and longest match

When a router learns about the same destination from more than one source, it doesn't compare the routes on merit first. It compares where they came from, using administrative distance: lower wins. You met it at 8.3 (Chapter 10), ranking what you saw yourself against what someone told you, and at 9.3 (Chapter 18), ranking sources of authority in an org. At Layer 10, it ranks rule sources. When two rules about the same thing disagree, don't argue about which is smarter. Find out where each came from, because the source decides which one wins.

Here's the detail that makes the analogy really useful. Administrative distance only breaks ties between routes to the exact same prefix. Different prefixes all get installed, and when a packet arrives, **longest prefix match** picks the most specific one, regardless of source. If you have a /24 from OSPF and a /16 static route covering the same address, traffic follows the /24, even though the static route has the better administrative distance.

Rules work the same way. A more specific internal rule can legitimately be stricter than the law. If the law says "reasonable safeguards" and your internal standard says "AES-256 for all data at rest," that's not a conflict. It's a more specific route, and inside your org, it wins. But notice what kind of route it is: a static route your own org configured. It wins because it's more specific, not because it carries the law's authority. And static routes can be removed by whoever configured them.

**What this predicts:** when you hit a rule you think is wrong, your first move is `show rule-source`. The merits can wait. If it's a statute, you'll comply, and the conversation is about how. If it's an internal procedure, the conversation is with its owner, and it might take five minutes. And when an internal rule is stricter than its source, that's a choice your org made, and choices have owners.

### Spoofed sources and reverse-path checks

Most requirements described as compliance are real. But some are something else wearing a compliance badge, and they come in three common disguises:

1. **"We've always done it this way."** A Layer 9 habit with a policy number attached. The reason faded and the practice stayed, and eventually someone wrote it into a procedure that now gets cited as "the rule." It may still be a good idea, but its authority is internal.
2. **"I'm not comfortable with that."** A Layer 8 worry phrased as a rule, because "compliance won't allow it" is more persuasive than "I'm nervous about this." Don't dismiss it. The worry often points at a real risk. But it needs to be discussed as a risk, not defended as a requirement, because nobody can produce the rule.
3. **"The auditor said so."** An old audit finding, about a different system under an older standard, that outlived its remediation and spread. It came from a real Layer 10 source. It's just stale.

Networks defend against spoofed packets with **unicast reverse path forwarding**: when a packet arrives, the router checks whether there's a valid route back to the claimed source. If there isn't, the packet is dropped. Disguised rules are spoofed packets. They claim a source ("the regulator," "the auditor," "the law") they didn't come from.

**What this predicts:** run a reverse-path check. Take the claimed source and look for a path back to its text. If you find one, the rule is real. If there's no path, the source is probably spoofed. It may still be sensible practice, but it doesn't have the authority it claims. And check the route's age: when was the finding issued, against which version of the standard, about which system? Old findings behave like static routes that never age out.

The check has to work in both directions. Real requirements get dismissed as "just compliance" too, and breach notification deadlines, contract clauses, and legal holds are expensive to discover the hard way. "Is this really a rule?" is as useful for confirming a rule as for finding one that isn't.

> **Where the analogy breaks:** Routing tables are flat lists with clean numbers. Legal authority is messier. A contract can't override a law, but it can add obligations on top of one. Guidance isn't binding the way a regulation is, but ignoring it is a reliable way to end up on the wrong side of the regulator. Two laws from different jurisdictions can both apply to the same data and point different ways, and no administrative distance settles that. And a disguised rule usually isn't malicious, the way a spoofed packet is. The person passing it along usually believes it.

## The framework behind it

**Statutes, regulations, and guidance.** The details differ by jurisdiction, but most legal systems share a basic structure: legislatures pass statutes, statutes authorize agencies to make more detailed rules, and regulators publish guidance about how they read and enforce them. The EU adds a wrinkle. A **regulation** applies directly in every member state. A **directive** binds member states as to the result, and each state chooses how to achieve it in national law (TFEU, art. 288). That's an extra hop between the EU text and you, which 10.4 (Chapter 27) covers.

**Contracts** are where much of Layer 10 actually reaches IT: a customer's security schedule, a data sharing agreement, a business associate agreement. Two consequences get forgotten. A contract requirement can look exactly like a regulatory one ("data must stay in Canada" might come from a statute or from a hospital's contract, with very different exception owners). And contracts can be renegotiated, not easily and not by you directly, but statutes can't be at all.

**Standards and frameworks** are mostly voluntary until something makes them binding: a law that references them, a contract that requires them, or a certification your org chose to pursue. Two mix-ups come up constantly. **SOC 2 isn't a certification.** It's an attestation: an independent auditor reports an opinion on your controls against criteria published by the AICPA. ISO/IEC 27001, by contrast, is a standard you can be certified against. And **a framework isn't a mandate by default**: the NIST Cybersecurity Framework is voluntary for most organizations unless something else requires it.

**Internal policy, procedure, and habit** live inside your org. They're Layer 9 artifacts, even when they exist to meet Layer 10 obligations, and most frameworks expect them to form a chain: ISO/IEC 27001:2022, for example, requires an information security policy set by top management (clause 5.2), with more specific policies and procedures under it. When the chain is intact, every procedure can point to the policy it implements, and every policy to the obligations it meets. When it's broken, you get rules nobody can trace, and those are the ones that turn into habits.

## Failure symptoms

| Symptom | What's probably happening |
|---|---|
| "Compliance requires it," with no document name | Rule source unknown. Nobody's checked |
| An internal standard described as "the regulation" | A Layer 9 rule borrowing Layer 10 authority |
| PCI DSS called "the law," or a SOC 2 report called "our certification" | The rule's type is misunderstood, so exceptions go to the wrong place |
| A vendor questionnaire or insurer's form treated as a legal requirement | A contract-stage request mistaken for an external mandate |
| A rule stricter than its source, defended as "required" | A legitimate internal choice presented as an obligation |
| Nobody can say when a rule was last reviewed | A static route that never aged out |

## Show commands

```
layer10# show rule-source
! Where does this requirement actually come from?
! Statute, regulation, guidance, contract, standard, policy, procedure, or habit?
! Can I see the actual text? Does it say what we've been told it says?
```

```
layer10# show rule-source detail
! Who wrote it, and who owns it now?
! When was it last reviewed? Which version, which audit, which system?
! Who can grant an exception?
! Is it stricter than the source it implements? If so, was that deliberate?
```

## Fixes

### What you control

- **Ask the question, neutrally.** "I want to build this the right way. Do you know which policy or standard that's from, so I can read the details?" or "Is that from a regulation or our internal standard? It changes who I'd go to with questions." Ask about the rule, never about the person. They were passing along what they'd been told, which is what everyone does.
- **Write down the answer** where the next person will find it: the ticket, the design doc, the team wiki. Especially when the rule turns out to be real, because that's the answer people need most.
- **Keep the distinction straight in your own writing.** Say "internal standard" when you mean internal standard, and "contract" when you mean contract. You're a hop too.

### What to escalate

- **Untraceable rules.** Raise them with the owner of the policy or standard they appear in. An untraceable rule should either get a source or get reviewed.
- **Internal rules stricter than their source that cause real problems.** Take it to the owner with the source text and the impact. The question is "was this deliberate, and is it still worth it?", not "this isn't required."
- **Real rules being dismissed.** Raise them with compliance, in writing, with the source.

### Who to bring in

- **Compliance or privacy** to confirm what the external source actually requires.
- **Legal** when the question is whether a law or contract applies, or when two sources genuinely conflict.
- **The policy owner** for anything that turns out to be internal.

> **Not legal advice:** The rule-source table is a way to organize questions, not to answer them. Whether a law applies to your org, or what a contract obliges you to do, is legal's call.

## Scenario

Back to the 90-day passwords.

**The wrong first guess:** The helpdesk assumes it's another rule from "the regulators." The portal admins assume it's Kenji being Kenji. Dana assumes that if it's on a compliance list, it's required. Nobody has traced it.

**`show rule-source`:** Priya offers to find out. The list cites Halvorsen's internal **access control standard**. The standard, last revised several years ago, says passwords must be changed every 90 days, citing "industry best practice" and no specific source.

Priya checks with Nadia Rahman, the privacy and compliance lead, who points her to the two external sources that actually matter for the portal. The first is NIST's authentication guidance, whose 2025 revision says verifiers shall not require periodic password changes, but shall force a change when there's evidence of compromise (NIST SP 800-63B-4, sec. 3.1.1.2). The second is PCI DSS, since the portal takes card payments. PCI DSS does include a 90-day change option, but only where a password is the *only* authentication factor, and even then dynamic risk analysis is an alternative (PCI DSS v4.0.1, requirement 8.3.9; PCI SSC, FAQ 1590). The portal's admin accounts already use multi-factor authentication.

**What it turns out to be:** an internal standard that predates current guidance, with a longest-match route nobody remembered configuring. No regulator involved.

**The fix:** Priya writes the trace up on one page: the requirement, each hop, and the source text, with no editorializing. She and Nadia take it to Kenji, who owns the access control standard. Kenji doesn't love being told one of his standards is stale, but the trace makes it easy to see, and the change makes the standard stronger, not weaker. He revises it: MFA required for all portal admin accounts, password changes on evidence of compromise, and, for systems outside the card environment that can't do MFA, a single-factor fallback built on PCI DSS's rules for single-factor accounts. Nadia confirms the new wording with the portal's PCI assessor before the next assessment rather than during it.

**Verification:** Dana's list gets a source column. Every item now names the document it comes from. Two other items turn out to be untraceable too, and they go to their owners for review.

Nobody lied about the 90-day rule, and nobody was being difficult. It was a static route someone configured years ago, for reasons that made sense then, and it never got a description.

## Key takeaways

- Before you argue with any rule, ask what kind of rule it is. The source decides who wrote it, who can change it, and who can grant an exception.
- When rule sources disagree, the more authoritative one wins, but a more specific internal rule can legitimately be stricter. It's a route your own org configured, and its owner can reconsider it.
- Watch for disguised rules: habits, worries, and stale findings wearing a compliance badge. Run a reverse-path check back to the source text, and check its age.
- Watch for the classic mix-ups: PCI DSS as law, SOC 2 as a certification, guidance as statute, and questionnaires as regulation.
- "Which document is that from?" is a normal question. Ask it every time, about the rule and never about the person, and write down the answer.
