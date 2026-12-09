# 10.5 Session: Night of the Living Audit

*The Assurance Lifecycle*

Bramblewood Health System's vendor risk team sends Halvorsen its contract renewal checklist in March. Most of it is routine. One line isn't: "Vendor to provide a current SOC 2 Type 2 report covering the services in scope."

Dana Kowalski gets the checklist from the account manager and replies the same afternoon. "No problem. We're starting SOC 2 with Calder Assurance next month. We'll have the report to you in April."

Two weeks later, Halvorsen's kickoff call with Calder starts. Mei Lin Zhao, the lead auditor, walks through the plan, and about ten minutes in, she says something that makes Dana stop taking notes.

"For a Type 2, we test whether your controls operated effectively over a period of time. We'll need to agree on that period. There's no fixed minimum, but first reports usually cover somewhere between three and twelve months, and three is about as short as anyone will rely on. The report covers that whole window, so we can't issue it until the window's over."

Dana does the math. If the period starts now and runs even three months, the report can't exist until summer. She's promised it for April. The contract renews in May.

Nobody lied, and nobody was careless. Dana treated a SOC 2 report like a certificate you go and get. It's more like a session you establish and then keep alive, and the session has rules about time.

## What lives at this layer

In 8.5 the session was a conversation, and in 9.5 it was a decision. Here it's trust between organizations that can't inspect each other, kept up by the people who check your work: auditors, certifiers, assessors, and the assurance teams of customers who rely on those checks. Procurement lives here too, as a session with formal rules of its own.

Things that live here:

- **Certification.** A third party certifies that your management system conforms to a standard, like ISO/IEC 27001. Certifications are issued for a period and maintained through regular audits.
- **Attestation.** An independent auditor reports an opinion on your controls against a set of criteria, like a SOC 2 report.
- **Assessments.** Like PCI DSS assessments, which validate compliance with a standard on an annual cycle.
- **Customer assurance.** Questionnaires, evidence requests, and right-to-audit clauses.
- **Procurement.** RFPs and tenders, especially in the public sector, where the process itself is governed by rules.

## The networking analogy

### TLS certificates

The best analogy for assurance is something every network person already manages, usually with some resentment: **TLS certificates.**

A certificate authority validates something about you, issues a certificate, and that certificate is valid for a fixed period. Relying parties check it and trust you on that basis. It can be revoked if something goes wrong. When it expires, trust ends, no matter how secure your server actually is. And the industry trend is toward shorter lifetimes. The CA/Browser Forum agreed in 2025 to cut maximum validity for publicly trusted TLS certificates from 398 days to 200 days in March 2026, 100 days in March 2027, and 47 days in March 2029 (Ballot SC-081), which pushes everyone toward automated, continuous renewal instead of an annual scramble.

Assurance works the same way:

- **Validation before issuance.** An initial certification audit, or the testing period for an attestation.
- **A fixed validity period.** Certifications have cycles. Reports cover specific dates.
- **Relying parties.** Customers and partners who trust you because of the report or certificate.
- **Expiry.** When the period lapses, you can't keep relying on the old report, even if nothing changed.
- **A trend toward continuous assurance.** Shorter cycles and more frequent checks.

**What this predicts:** treat assurance like certificate management. Know what you hold, when each one expires, and how long renewal takes. Start renewing well before expiry. And never promise a relying party a certificate you haven't started validating.

### Keeping the session up

The lifecycle from 8.5 maps straight across. Initial certification is the handshake, surveillance audits are keepalives, and a lapse is a teardown that costs far more to re-establish than it would have cost to keep alive.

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

In Canada, trade agreements such as the Canadian Free Trade Agreement set procurement rules for covered public bodies above thresholds, and provinces add their own: Ontario hospitals, for example, fall under the province's Broader Public Sector Procurement Directive, issued under the *Broader Public Sector Accountability Act, 2010*. The EU (Directive 2014/24/EU, which requires equal treatment and transparency, art. 18) and US federal procurement (the Federal Acquisition Regulation) work on the same principle.

The practical upshot for IT: once a public tender is issued, the buyer usually can't just negotiate with the vendor they like best, change the requirements partway through, or let one bidder fix a mistake that others didn't get a chance to fix. That can feel like inflexibility. It's actually the fairness rule that protects every bidder, including the one you prefer.

### The critique: audit as ritual

It would be dishonest to talk about assurance without mentioning its critics. In *The Audit Society* (1997), Michael Power argued that audits can become "rituals of verification," producing comfort for outsiders while pushing organizations to make themselves auditable rather than better. Many IT people will recognize the feeling: controls designed to generate evidence, not to reduce risk.

The other side is just as real. Assurance exists because relying parties can't inspect your systems themselves. A hospital can't send its security team to audit every vendor, and a card brand can't inspect every merchant. Independent assurance is how trust scales between organizations that don't know each other. Skip the debate about whether audits are good. Ask whether your controls would still exist if nobody checked. If the answer is yes, the audit is a keepalive on something real.

The pull toward ritual has a mechanism. In the header model, a Rule's **Criterion** is how compliance will be checked, and what auditors test is what orgs tend to do. The Criterion becomes the org's Objective at 9.7 (Chapter 22), the Objective becomes a metric, and the org starts optimizing for passing the test instead of meeting the Rule's purpose. It's Goodhart's Law with an audit trail. Evidence also flows back up from here, to the auditor and the customer, and Chapter 32 covers what that upstream signal can and can't tell anyone.

> **Evidence check (E2):** Power's critique is influential and widely discussed in accounting and governance research. It's an argument about tendencies in audit-heavy systems, not proof that any particular audit is pointless.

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

The scenario below uses two of this layer's commands: `show assurance-sessions` (what do we hold, for whom, and does the scope match what customers buy?) and `show certificate expiry` (when does each lapse, and how long does renewal take?). A third, `debug procurement-requirements`, is for tenders. Appendix C has all three in full.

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

Dana has promised a report that can't exist yet, to a customer whose contract renews in May.

**The wrong first guess:** Her first reaction is to ask Mei Lin whether Calder can "speed it up." Mei Lin's answer is kind but firm: the period is the period. A Type 2 report covering a period that hadn't happened would have no basis, and no relying party should trust it. Dana's second reaction is to assume the contract renewal is lost. Neither reaction asks what Bramblewood actually needs.

**`show assurance-sessions`:** Nadia Rahman takes over with three questions. What does Bramblewood's vendor risk team need the report *for*? What do they accept from vendors who are partway through? And what can Halvorsen honestly provide now?

**`show certificate expiry`:** Nadia and Mei Lin lay out a realistic timeline. Calder can do a readiness assessment now to find gaps. Halvorsen can get a **Type 1** report in about two months, covering the design of its controls at a point in time. The **Type 2** observation period can start right after that and run for an initial period, with the first Type 2 report available afterward.

**The fix:**

- **What Dana controls:** She calls Bramblewood's account contact the same week and corrects her commitment without spin: what a Type 2 report is, why it covers a period, and what Halvorsen can provide when.
- **What gets escalated:** Linda Park and Nadia talk to Bramblewood's vendor risk team directly. Bramblewood's policy, like many, allows vendors to provide a Type 1 report plus a plan and a date for the Type 2, along with answers to Bramblewood's own security questionnaire in the meantime. The contract renews with a clause requiring the Type 2 report by a specific date.
- **Who they bring in:** Calder runs the readiness assessment. Priya Nair leads the evidence work. Her first priority is making evidence a side effect of normal work, so the Type 2 period doesn't turn into nine months of screenshots.

**Verification:** The Type 1 report arrives on schedule. The Type 2 observation period starts the following week, and Priya's automated evidence collection runs throughout. Nadia adds every assurance session Halvorsen holds to a single calendar with expiry dates, owners, and the lead time for each renewal. The next time anyone asks when a report will be ready, the answer is already written down.

## Key takeaways

- Treat assurance like certificate management: know what you hold, when it expires, and how long renewal takes, and never promise a report you haven't started earning.
- A SOC 2 report is an attestation, not a certificate, and a Type 2 covers a period. You can't produce it faster than the period runs.
- The real cost is keeping the session alive. Design controls so evidence is a side effect of normal work.
