# 10.5 Session: Night of the Living Audit

*The Assurance Lifecycle*

Bramblewood Health System's vendor risk team sends Halvorsen its contract renewal checklist in March. Most of it is routine. One line isn't: "Vendor to provide a current SOC 2 Type 2 report covering the services in scope."

Dana Kowalski gets the checklist from the account manager and replies the same afternoon. "No problem. We're starting SOC 2 with Calder Assurance next month. We'll have the report to you in April."

Two weeks later, Halvorsen's kickoff call with Calder starts. Mei Lin Zhao, the lead auditor, walks through the plan, and about ten minutes in, she says something that makes Dana stop taking notes.

"For a Type 2, we test whether your controls operated effectively over a period of time. We'll need to agree on that period. There's no fixed minimum, but first reports usually cover somewhere between three and twelve months, and three is about as short as anyone will rely on. The report covers that whole window, so we can't issue it until the window's over."

Dana does the math. If the period starts now and runs even three months, the report can't exist until summer. She's promised it for April. The contract renews in May.

Nobody lied, and nobody was careless. Dana treated a SOC 2 report like a certificate you go and get. It's more like a session you establish and then keep alive, and the session has rules about time.

## What lives at this layer

10.5 is about the ongoing relationship between your organization and the people who check your work: auditors, certifiers, assessors, and the assurance teams of customers who rely on those checks. It's also about procurement, which is a session with formal rules of its own.

Things that live here:

- **Certification.** A third party certifies that your management system conforms to a standard, like ISO/IEC 27001. Certifications are issued for a period and maintained through regular audits.
- **Attestation.** An independent auditor reports an opinion on your controls against a set of criteria, like a SOC 2 report.
- **Assessments.** Like PCI DSS assessments, which validate compliance with a standard on an annual cycle.
- **Customer assurance.** Questionnaires, evidence requests, and right-to-audit clauses.
- **Procurement.** RFPs and tenders, especially in the public sector, where the process itself is governed by rules.

## The networking analogy

### TLS certificates

The best analogy for assurance is something every network engineer already manages, usually with some resentment: **TLS certificates.**

A certificate authority validates something about you, issues a certificate, and that certificate is valid for a fixed period. Relying parties check it and trust you on that basis. It can be revoked if something goes wrong. When it expires, trust ends, no matter how secure your server actually is. And the industry trend is toward shorter lifetimes. The CA/Browser Forum agreed in 2025 to cut maximum validity for publicly trusted TLS certificates from 398 days to 200 days in March 2026, 100 days in March 2027, and 47 days in March 2029 (Ballot SC-081), which pushes everyone toward automated, continuous renewal instead of an annual scramble.

Assurance works the same way:

- **Validation before issuance.** An initial certification audit, or the testing period for an attestation.
- **A fixed validity period.** Certifications have cycles. Reports cover specific dates.
- **Relying parties.** Customers and partners who trust you because of the report or certificate.
- **Expiry.** When the period lapses, you can't keep relying on the old report, even if nothing changed.
- **A trend toward continuous assurance.** Shorter cycles and more frequent checks.

**What this predicts:** treat assurance like certificate management. Know what you hold, when each one expires, and how long renewal takes. Start renewing well before expiry. And never promise a relying party a certificate you haven't started validating.

### Session establishment, keepalives, and teardown

The session-layer view adds the lifecycle. Initial certification is session establishment: the most work, done once. Surveillance audits are keepalives: lighter, regular checks that keep the session up. A lapsed certification is a session teardown, and re-establishing it is much more expensive than keeping it alive.

**What this predicts:** the cost of assurance is mostly in keeping it up, not in getting it the first time. Teams that treat each audit as a one-off project burn out. Teams that treat it as a session, with controls that produce evidence as a side effect of normal work, find each keepalive easier than the last.

> **Where the analogy breaks:** A certificate authority validates one narrow thing, such as that you control a domain. An auditor's opinion covers a whole set of controls, with scope, exceptions, and judgment calls. A certificate is either valid or not. A SOC 2 report can be "qualified," with exceptions noted, and relying parties read those details closely. And nobody revokes an audit report through an OCSP responder. Trust is lost more slowly and more messily than that.

## The framework behind it

### Certification vs attestation

These two words get used interchangeably, and they shouldn't be.

**Certification** means an accredited certification body has audited your management system and certified that it conforms to a standard. ISO/IEC 27001 is the best-known example in information security. Certification bodies operate under their own international standard, ISO/IEC 17021-1, and are accredited by national accreditation bodies (ISO/IEC 17021-1:2015). A typical ISO/IEC 27001 certification runs on a three-year cycle: an initial audit in two stages, surveillance audits in the intervening years, and a recertification audit before the certificate expires.

**Attestation** means an independent auditor gives an opinion, in a report, about your controls. A SOC 2 report is an attestation performed by a CPA firm against the AICPA's Trust Services Criteria. Those criteria cover security (always included), plus availability, processing integrity, confidentiality, and privacy, which an organization can choose to include (AICPA, 2017 Trust Services Criteria, with points of focus revised in 2022). There's no "SOC 2 certificate." There's a report, usually shared under a non-disclosure agreement, that a reader has to actually read.

SOC 2 reports come in two types:

- **Type 1** reports on whether controls are suitably designed and in place at a point in time.
- **Type 2** reports on whether controls are suitably designed and operated effectively over a period of time.

That's what caught Dana. A Type 1 is a snapshot. A Type 2 is a recording, and you can't produce a recording of something that hasn't happened yet.

When a Type 2 report's period ends and the next report isn't ready yet, organizations often give customers a **bridge letter**: a statement from the organization's management (not the auditor) saying whether anything material has changed since the period ended.

### PCI DSS validation

PCI DSS has its own assessment cycle. Depending on transaction volume and the card brands' and acquirers' rules, an organization validates its compliance annually, either through a **Report on Compliance** prepared by a Qualified Security Assessor or through a **Self-Assessment Questionnaire**, along with an **Attestation of Compliance**. Which path applies is set by the card brands and the acquirer, not by the organization. It's another session with fixed rules about timing.

### Procurement: a session with formal rules

Procurement belongs at this layer because it's a structured session between an organization and the market, with rules about how it opens, how it runs, and how it closes. Those rules are much stricter in the public sector, for a reason: public money is being spent, and the process has to treat all bidders fairly and transparently.

- In the **EU**, public procurement above certain thresholds follows Directive 2014/24/EU, which requires contracting authorities to treat economic operators equally and act transparently (art. 18).
- In **Canada**, trade agreements such as the Canadian Free Trade Agreement set procurement rules for covered public bodies above thresholds, and provinces have their own requirements. Ontario hospitals, for example, are among the designated broader public sector organizations subject to the province's Broader Public Sector Procurement Directive, issued under the *Broader Public Sector Accountability Act, 2010*.
- In the **US**, federal procurement is governed by the Federal Acquisition Regulation, and states and other public bodies have their own rules.

The practical upshot for IT: once a public tender is issued, the buyer usually can't just negotiate with the vendor they like best, change the requirements partway through, or let one bidder fix a mistake that others didn't get a chance to fix. That can feel like inflexibility. It's actually the fairness rule that protects every bidder, including the one you prefer. (Case study 20 is about exactly this.)

### The critique: audit as ritual

It would be dishonest to talk about assurance without mentioning its critics. In *The Audit Society* (1997), Michael Power argued that audits can become "rituals of verification," producing comfort for outsiders while pushing organizations to make themselves auditable rather than better. Many IT people will recognize the feeling: controls designed to generate evidence, not to reduce risk.

The other side is just as real. Assurance exists because relying parties can't inspect your systems themselves. A hospital can't send its security team to audit every vendor, and a card brand can't inspect every merchant. Independent assurance is how trust scales between organizations that don't know each other. Skip the debate about whether audits are good. Ask whether your controls would still exist if nobody checked. If the answer is yes, the audit is a keepalive on something real.

> **Evidence check:** Power's critique is influential and widely discussed in accounting and governance research. It's an argument about tendencies in audit-heavy systems, not proof that any particular audit is pointless.

## In the packet

At 10.5, a Rule carries its **Criterion**: how compliance will be checked. Strictly, it's a header field rather than a step, because assurance runs alongside a Rule's delivery instead of happening before it. But it shapes everything below it, because what auditors test is what orgs tend to do.

That's the most common cross-layer failure that starts here. The Criterion becomes the org's Objective at 9.7 (Chapter 22), the Objective becomes a metric, and the org starts optimizing for passing the test instead of meeting the Rule's purpose. It's Goodhart's Law with an audit trail. Evidence also flows back up at this layer, as telemetry and advertisements to the auditor and the customer, and Chapter 32 covers how that upstream signaling works and what it can't tell anyone.

## Failure symptoms

| Symptom | What's probably happening |
|---|---|
| "We'll get our SOC 2 next month" | Attestation treated as a certificate you can just go and get |
| "We're SOC 2 certified" | Certification and attestation confused |
| Audit prep is a six-week panic every year | Session torn down and re-established each time instead of kept alive |
| Nobody knows when the ISO certificate or SOC 2 period expires | Expiry not monitored |
| A customer receives a report that doesn't cover the services they buy | Scope mismatch |
| Controls that only exist during audit season | Ritual, not a keepalive |
| Frustration that the hospital "won't just negotiate" during an RFP | Public procurement rules unknown |

## Show commands

```
layer10# show assurance-sessions
! Which certifications, attestations, and assessments do we hold or need?
! Who are the relying parties for each?
! What's in scope, and does that match what customers actually buy?
```

```
layer10# show certificate expiry
! When does each certificate expire, or each report period end?
! How long does renewal take, end to end?
! What have we promised relying parties, and when?
```

```
layer10# debug procurement-requirements
! Is this a public tender? Which procurement rules govern it?
! What's mandatory, and what's rated?
! What can the buyer still clarify, and what's locked?
```

## Fixes

### What you control

- **Make evidence a side effect.** Design controls so normal work produces evidence: tickets that capture approvals, automated access reviews, configuration exports, logged changes. Evidence you have to recreate during audit season is a sign the session wasn't kept alive.
- **Track assurance like certificates.** A simple calendar: what you hold, its period, its expiry, and the lead time to renew.
- **Don't promise reports.** If a customer asks when they'll get a report or certificate, the answer comes from compliance and the auditor, not from your best guess.

### What to escalate

- **Commitments that don't fit the assurance timeline.** If a contract or a promise requires a report that can't exist in time, escalate to the account owner and compliance immediately, with the timeline. Early bad news is negotiable. Late bad news isn't.
- **Scope gaps.** If what a customer buys isn't covered by the report you have, raise it before they find out.

### Who to bring in

- **Compliance** to own the assurance calendar and customer commitments.
- **The auditor or certification body** to explain options and timing. They can't tell you how to pass, but they can explain how their process works.
- **Procurement** for anything involving tenders, on either side.

## Scenario

Back to Dana and the Type 2 report that can't exist yet.

**The wrong first guess:** Dana's first reaction is to ask Mei Lin whether Calder can "speed it up." Mei Lin's answer is kind but firm: the period is the period. An auditor who issued a Type 2 report covering a period that hadn't happened would be issuing a report with no basis, and no relying party should trust it. Dana's second reaction is to assume the contract renewal is lost. Neither reaction asks what Bramblewood actually needs.

**`show assurance-sessions`:** Nadia Rahman takes over the conversation. She asks three questions. What does Bramblewood's vendor risk team need the report *for*? What do they accept from vendors who are partway through? And what can Halvorsen honestly provide now?

**`show certificate expiry`:** Nadia and Mei Lin lay out a realistic timeline. Calder can do a readiness assessment now to find gaps. Halvorsen can get a **Type 1** report in about two months, covering the design of its controls at a point in time. The **Type 2** observation period can start right after that and run for an initial period, with the first Type 2 report available afterward.

**The fix:**

- **What Dana controls:** She calls Bramblewood's account contact the same week, before the renewal date gets close, and corrects her commitment. She doesn't spin it. She explains what a Type 2 report is, why it covers a period, and what Halvorsen can provide when.
- **What gets escalated:** Linda Park and Nadia talk to Bramblewood's vendor risk team directly. It turns out Bramblewood's policy, like many organizations' policies, allows vendors to provide a Type 1 report plus a plan and a date for the Type 2, along with answers to Bramblewood's own security questionnaire in the meantime. The contract renews with a clause requiring the Type 2 report by a specific date.
- **Who they bring in:** Calder runs the readiness assessment. Priya Nair leads the evidence work. Her first priority is making evidence a side effect of normal work, so the Type 2 period doesn't turn into nine months of screenshots.

**Verification:** The Type 1 report arrives on schedule. The Type 2 observation period starts the following week, and Priya's automated evidence collection runs throughout. Nadia adds every assurance session Halvorsen holds to a single calendar with expiry dates, owners, and the lead time for each renewal. The next time anyone asks when a report will be ready, the answer is already written down.

## Key takeaways

- Assurance works like TLS certificate management: validation first, a fixed validity period, relying parties, and expiry. Track it the same way.
- Certification and attestation are different. ISO/IEC 27001 is a certification. A SOC 2 report is an attestation, and you have to read it.
- A SOC 2 Type 2 report covers a period of time. You can't produce it faster than the period runs.
- The real cost is in keeping the session alive. Design controls so evidence is a side effect of normal work.
- Public procurement is a session with fairness rules. What feels like inflexibility is usually what protects every bidder.
