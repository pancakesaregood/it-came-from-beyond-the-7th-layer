# Call In the Authorities

*When the Fix Isn't Yours*

Most of the faults in this book can be fixed by the people involved. Some can't, at least not from your seat. The capacity isn't yours to allocate, the decision right belongs to someone else, the Rule was written by a legislature, or the person who owns the layer just hasn't acted. Network people deal with this constantly. When the fault is on the ISP's edge, you don't argue with the router. You open a case with the owner and bring good data.

This chapter is about that: influencing people you don't manage, writing it up so the owner acts, working with auditors and with broken rules, opening a TAC case for the things that need specialists, and the honest options when, after all of that, the fault still isn't going to get fixed.

## Influence without authority

Almost everything you need at Layers 9 and 10 depends on people you don't manage. That's not a special handicap. It's how most work in most orgs gets done.

The internet runs on **settlement-free peering**: two independent networks agree to exchange traffic because both get value. Nobody has authority over anybody. Influence across teams works the same way. **What this predicts:** before you ask another team for something, ask what they get out of the relationship. If the honest answer is "nothing lately," expect your request to be treated that way.

Allan Cohen and David Bradford built the best-known model of influence without authority around reciprocity: people trade in different **currencies**, such as inspiration (a worthwhile goal), task help (resources, information, getting something done), position (visibility, recognition), relationship (being heard and supported), and personal (gratitude, ownership) (Cohen & Bradford, 2017). The common mistake is paying in your own currency. A network person pitches every proposal on technical correctness, which does almost nothing for a finance partner who trades in risk and money.

A team's interests are usually written in its scorecard (9.7, Chapter 22). Kenji wanted the apps team to involve security early, and he had no authority over them. Instead of escalating, he read Darren's scorecard: the apps team was judged on delivery dates, and its most common cause of late slips was a security finding raised in final review. So Kenji offered a trade: 30 minutes in each project's design review, early, to flag anything that would fail final review while it was still cheap to change. Neither of the first two projects had a late security finding, and by the next quarter, Darren was asking Kenji to join.

Two more habits. **Advertise your routes:** good work nobody knows about isn't in anyone's routing table, so share outcomes, not effort, and credit others in the same message. And **find a sponsor** for things bigger than any exchange you can offer, with a clear, small ask and a reason it serves their goals (9.3, Chapter 18).

None of this is scheming if it passes the **transparency test**: would you be comfortable if everyone involved knew exactly what you did and why? And never trade away a control. No exchange is worth skipping a security review or an audit requirement. Expect the same from the other side: if a counterpart keeps moving the goalposts after agreeing, stop trading and put the history in writing to whoever owns the relationship.

## Writing it up so the owner acts

When the fault belongs to someone above you, you'll usually have to write it down, and this is where a lot of good diagnosis dies. The write-up is too technical, too long, reads as a complaint, or never asks for anything. You already know what a good escalation looks like, because you've opened TAC cases: a clear problem statement, impact, enough context for someone who doesn't know your network, evidence, what you've already tried, and severity.

Six rules make it work for a leadership reader:

1. **Lead with the answer.** Barbara Minto's pyramid principle says to start with the main point, then the few arguments that support it, then the detail (Minto, 2009). Someone who reads only the first paragraph should be able to decide.
2. **Speak the reader's currency:** risk, money, customers, and time. Not "the distribution switches are past end of support," but "three of our four distribution centers run on switches the vendor no longer patches, and if one fails, dispatch there stops."
3. **Bring options, not complaints,** usually two or three, one of them "do nothing," with its cost stated honestly.
4. **Frame it structurally.** Name the fault, not the person.
5. **Use the org's own numbers,** and show your working.
6. **Make the ask specific:** what decision, from whom, by when.

If raising it could cost you, talk to someone you trust first, and know your formal channels before you need them. Keep it to a page, and pre-wire it: let the other teams involved see a draft before it goes up. When Tomás needed leadership to back a new ticket-priority scheme, his first draft started "the helpdesk has been under enormous pressure from operations, who mark everything as P1." Every word was true, and it would have gone nowhere: a complaint with no ask. The version that went to Linda started "Decision needed: helpdesk priority definitions, by the end of the month," followed by a one-sentence recommendation, the problem in business terms, and two options. It got a decision in a week.

## Working with auditors

At Layer 10, the people checking your work are often auditors, and working with them well is mostly about one distinction: **a dashboard is a claim, and a record is evidence.**

When an evidence request asked Priya to show, for a sample of changes, that each was authorized before it was implemented, her first response was a screenshot of the change dashboard showing 98% of changes approved. Mei Lin Zhao, the lead auditor, sent it back politely: for this test, she needed each sampled change's approval with its timestamp, and its implementation with its timestamp. It's the same as a vendor dispute about a disputed outage. Send a screenshot of your monitoring dashboard showing the link was "up," and they'll ask for logs. Send the capture, and the conversation's over.

Auditors usually test a **sample**, so every instance of a control is in scope even though only some get picked. A control that works 98% of the time doesn't pass 98% of the test. It produces exceptions whenever the sample lands on the 2%. And they need **independence**. The Institute of Internal Auditors' Three Lines Model separates the people who own and operate controls (that's you), the people who advise on and oversee risk (compliance and security), and internal audit, which gives independent assurance (IIA, 2020). That's why an auditor will explain what they need to see but won't tell you how to pass: they'd be auditing their own work.

Priya matched implementation times from system logs for each sampled change, and disclosed the three she couldn't confirm rather than guessing. One couldn't be confirmed either way and became an exception, which was a design gap, not a people problem: the change workflow had no "implemented at" field. She and Grace added one, filled automatically. If you disagree with a finding, disagree with evidence, through compliance, in the management response.

> **Above your pay grade:** Never alter, backdate, or create evidence after the fact to make a control look like it operated when it didn't. If you're asked to, don't, and take it to compliance or your ethics channel.

## Escalating a rule that's actually broken

Sometimes, after the rule-source check (Chapter 23) and the trace (Chapter 37), the rule really is the problem. Kestrel Ridge's contract required Halvorsen to notify the hospital of "any security event affecting systems that process Hospital data within one hour of detection." Halvorsen's monitoring detects thousands of security events a day: blocked scans, failed logins, malware caught by the endpoint agent. Nobody could comply, so Halvorsen was in breach every day, both sides knew it, and nobody said anything.

Rules break in recognizable ways: **impossible as written**, **outdated**, **contradictory** with another rule, or **counterproductive**, defeating their own purpose. Inconvenient or expensive rules aren't on the list. Those are rules you don't like, and the honest move is to say that rather than call them broken.

When a published RFC has an error, the RFC Editor's **errata** process lets anyone report it, and most errors are fixed with a clarification rather than a new standard. Most broken rules are errata too: a missing definition, a scope too broad, a number that made sense once. Size the escalation to the problem, and send it to the owner the rule-source table names: the procedure owner, the policy owner, the contract owner through legal, a standards body's comment process, or, for laws, the public consultation process, usually through your org's legal team or an industry association (Chapter 32).

Kenji's write-up was one page: the clause, quoted; the problem, impossible as written; a week's count of events and the few that would meet a sensible incident definition; the clause's intent, which was fast notice of anything that could actually affect patient data; and a proposed fix that kept the one-hour clock for real incidents and moved everything else to a monthly summary. Nadia and legal took it to Kestrel Ridge. Owen was relieved: his team had dreaded thousands of notifications if Halvorsen ever complied literally. The amendment was signed the next quarter.

## Opening a TAC case

Some problems need tools, access, or authority you don't have, and escalating them is the correct result of troubleshooting. Open a case when anything from Chapter 2's list is involved, when two reasonable fixes have failed, or a deadline you can't move will arrive before your next test, when there's a power imbalance that makes fixing it one-on-one unsafe or unrealistic, or when you're too close to it to troubleshoot fairly.

| Situation | Where it usually goes |
|---|---|
| Workload, priorities, team process, a stuck peer conflict | Your manager |
| Harassment, discrimination, retaliation, policy violations | HR |
| Stress, burnout, wanting confidential support | Your Employee Assistance Program, or a licensed professional |
| A conflict both sides want help with | A neutral third party: a skip-level manager, HR, or a mediator |
| Whether a law applies, a breach, a regulator's request | Legal, privacy, or compliance |
| Suspected fraud or wrongdoing | Your ethics or whistleblower channel |
| Anyone in immediate danger | Emergency services, then security and your manager |

Escalate like a good TAC case: a problem statement about the connection, your capture (observations, not evaluations), what you've tried, the impact, the severity, and a specific ask. And don't diagnose. "I think he's a narcissist" will hurt your case. "In the last month, he's taken credit in meetings for work I did, on these three dates" will help it.

## Absorb, escalate, or exit

And sometimes, after you've diagnosed, influenced, written it up, and escalated, the fault still isn't going to get fixed. The budget isn't there, the sponsor moved on, or the owner has decided to live with it. Most books about workplace conflict skip this part. It's worth being honest about.

Albert Hirschman described two basic responses when an organization you belong to declines: **voice**, trying to change it from inside, and **exit**, leaving (Hirschman, 1970). Later researchers added the one people drift into without deciding: **neglect**, staying but disengaging (Rusbult et al., 1988). Picture a provider link that keeps flapping. Voice is opening a case and pushing. Absorbing is keeping the link and working around it, deliberately. Exit is changing providers. Neglect is ignoring the alarms. Three of those are reasonable technical decisions in the right circumstances. One is how outages happen.

**Absorbing well** is a decision with a date: "I'll live with the approval delays until the March review, then look again." Draw a boundary around what you'll carry and what you won't (you'll live with the slow process, and you won't skip the security review to get around it). Log what it costs, so you have evidence if things change. Protect your team without becoming a sponge: a lead who absorbs everything ends up protecting the fault, the way Tomás's "this is on me" protected a broken metric (Chapter 41). And watch the cost to you. If you're sleeping badly or snapping at people who don't deserve it, that's your own 8.1 and 8.2 telling you something.

**Escalating again** works more often than people expect, especially after a change in circumstances. Problems leadership wouldn't fund last quarter often get funded the week after they cause an outage. That's not cynical. It's the floating static route from 9.3: formal attention arrives when the dynamic routes fail.

**Exiting well** is a legitimate result of troubleshooting too. If you go, hand over properly, don't burn routes on the way out, and give structural feedback, framed as configuration rather than blame, so the next person has a better chance.

> **Above your pay grade:** Absorbing is never the right choice when something crosses a legal, safety, or ethical line. Fraud, safety violations, regulatory breaches, falsified records, discrimination, harassment, and retaliation aren't faults to work around. Use the formal channels, and get independent advice if you need it.

> **Where the analogy breaks:** A TAC tech has no stake in your network beyond fixing it. The people you escalate to do. Your manager has their own pressures, HR has obligations to the organization, and a counterparty has its own interests in a contract. That doesn't make escalation a bad idea. It means you should be clear about what you're asking for, and expect that the outcome may involve tradeoffs you don't control.

## When the public interest and your org's part ways

Sometimes the fault isn't a broken rule or an unfunded fix. It's that what's good for your organization and what's owed to the people it serves have come apart: a breach the business would rather not report, a known safety risk on a dispatch system, a security claim a customer is relying on that you know is false.

The method still runs in order. Check your own hop first: are you sure of the facts, and is this really the public's interest, or your own preference wearing its badge? `show protected-interest` (Chapter 30) is a good test of which. Then raise it with the owner, in writing, with the evidence and the harm, and use the formal channels: compliance, legal, your ethics line. In my experience it often ends there, because most organizations would rather hear it from you than from a regulator. Not all of them.

When it doesn't end there, exit isn't the only option left. Think of it as out-of-band management: a separate path for when the normal one fails, with its own access rules, and easy to lock yourself out of if you use it carelessly. In the EU, the whistleblower directive requires member states to protect people who report breaches of the EU laws listed in its annex, in areas that include public health, transport safety, privacy and personal data, and network security, if they had reasonable grounds to believe the report was true and in scope. Protection comes through each country's own law, some of it late, and it covers internal and external reports; going public is protected only in narrower cases (Directive (EU) 2019/1937, arts. 2, 6, and 15). In Canada, the federal *Public Servants Disclosure Protection Act* lets federal public servants report wrongdoing, including misuse of public funds and substantial and specific dangers to life, health, or safety, to a supervisor, a designated senior officer, or the Public Sector Integrity Commissioner (ss. 8, 12, 13). It doesn't reach the private sector or provincial bodies. Those have narrower protections tied to particular laws: in Ontario, for example, PHIPA bars retaliation against anyone who, in good faith, reports a contravention of the act to the Information and Privacy Commissioner (PHIPA, s. 70). Many workplaces have nothing beyond their own policy.

> **Not legal advice:** Whistleblower protection depends on where you are, who you work for, what you're reporting, and which channel you use, in what order. Before you take a concern outside your organization, get independent legal advice. Keep your own notes, dated, and never take data you aren't entitled to. Deadlines can be short: a federal reprisal complaint must be filed within 60 days (PSDPA, s. 19.1).

## Show commands

```
layer9# show ip bgp neighbors <stakeholder> advertised-routes
! Who knows about my work, and what I need?
! What does the other team get from working with mine?
! Am I paying in my currency or theirs?
```

```
stack# show tech-support
! Problem statement, impact, evidence, what I've tried, severity, the ask.
! Who owns the layer this belongs to?
! Absorb (with a date), escalate (to the owner), or exit? Which, and why?
```

## Key takeaways

- Influence across teams works like peering: voluntary exchange that lasts when both sides get value. Pay in the other team's currency, and never trade away a control.
- A good escalation is a good TAC case: lead with the answer, speak the reader's currency, bring options, and make a specific ask.
- To an auditor, a dashboard is a claim and a record is evidence. Answer the request that was asked, with records, and never alter evidence.
- Broken rules are impossible, outdated, contradictory, or counterproductive, not just inconvenient. Size the escalation, and take it to the owner the rule-source table names.
- When the fault still won't get fixed, the options are voice, absorb (deliberately, with a date and a boundary), or exit. Neglect is the one to avoid.
- When your org's interest and the public's part ways, raise it in order and in writing, and get legal advice before you take it outside.
