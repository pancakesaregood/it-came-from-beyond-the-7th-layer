# 10.6 Presentation: Same Rule, Different Planet

*Interpretation and Culture*

Halvorsen's group security policy has a sentence that's been there for years: "Multi-factor authentication is required for remote access."

Nobody in Canada ever thought twice about it. Staff connecting to the VPN use MFA. Done.

Then Joost de Vries, the IT lead at Halvorsen Europe, sends Kenji Sato a polite but pointed email after his first full review of the group policies. Halvorsen Europe has now enabled MFA on every remote path into its environment, including the support tunnels that vendors use to reach the warehouse management system. He'd like to know when the Canadian side will do the same, because, as far as he can tell, Corvid's engineers connect to Halvorsen's Canadian systems through a jump host with a password and nothing else.

Kenji's first reaction is defensive. "Remote access" has always meant staff VPN. Everybody knows that. Joost's reply, two days later, is that nobody in Rotterdam knew that, and the policy doesn't say it.

Both of them are being reasonable, and both of them have read the same sentence. They decoded it differently.

## What lives at this layer

10.6 is about interpretation: how the same rule gets read differently by different people, organizations, professions, and countries. Chapter 13 covered this at the level of individuals (8.6): people decode messages through their own history and biases, and Chapter 21 covered it for organizations (9.6). Layer 10 has the same problem at the scale of institutions and cultures.

Three sources of different readings live here:

- **The way the rule is written.** Some rules are written as broad principles that have to be interpreted. Others are written as specific prescriptions that leave less room. The more interpretation a rule needs, the more readings you'll get.
- **National and regional culture.** Societies differ in how strictly they expect rules to be followed, how directly they communicate, and how much they rely on context.
- **Professional culture.** Clinicians, lawyers, auditors, engineers, and executives each bring their own working definitions of words like "risk," "urgent," and "secure."

None of these makes one reading right and another wrong. They make the differences predictable, which means they can be troubleshot.

## The networking analogy

### Strict vs liberal parsers

In 1980, Jon Postel wrote a line into the TCP specification that became one of the most quoted ideas in networking: "be conservative in what you do, be liberal in what you accept from others" (RFC 761). It's known as the robustness principle. A **liberal** parser accepts slightly malformed input and makes a reasonable guess about what the sender meant. A **strict** parser rejects anything that doesn't match the specification exactly.

For decades, liberal parsing made the internet more forgiving. But in 2023, the IETF published a document arguing that the principle has a long-term cost (RFC 9413). When receivers tolerate sloppy input, senders never get told their output is wrong. The sloppiness spreads, new implementations have to accept it too, and the real protocol drifts away from the written one. Eventually, interoperability depends on unwritten knowledge about what everyone tolerates.

Rule cultures work exactly like this. Some organizations, professions, and countries read rules liberally: they look for the intent, tolerate imprecise wording, and fill gaps with context. Others read them strictly: the text says what it says, and if the text is imprecise, that's the author's problem.

Halvorsen Canada had been parsing its own policy liberally for years. "Remote access" was imprecise, but everyone filled in the gap the same way, so nobody noticed. Halvorsen Europe parses strictly. The moment a strict parser read the policy, the gap became visible.

**What this predicts:** when a strict reader and a liberal reader disagree about a rule, fix the specification instead of picking a winner. RFC 9413's advice for protocols applies to policies too: make the text precise enough that a strict parser and a liberal parser produce the same result. Every gap that "everyone knows how to fill" is a future interoperability failure.

> **Where the analogy breaks:** Parsers don't have reasons for being strict or liberal. They're just coded that way. People and cultures do have reasons: legal systems, history, the cost of getting it wrong in their field. And a protocol specification can eventually be made fully precise. Rules can't, always. Some rules are deliberately written as principles because their authors wanted judgment applied, and no amount of tightening the text will remove the need to interpret.

## The framework behind it

### Principles vs prescriptions

Regulators choose how to write rules, and the choice shapes how much interpretation happens downstream. Julia Black, a leading scholar of regulation, has written about the trade-offs of **principles-based** regulation (Black, 2008). Principles are flexible and adapt to new technology without amendments, but they're open to different readings. Prescriptive rules are clearer and easier to check, but they can go out of date and can encourage people to meet the letter while missing the point.

You can see both styles in the standards IT people deal with:

- **Principles-based:** The GDPR requires controllers and processors to implement "appropriate technical and organisational measures to ensure a level of security appropriate to the risk," taking into account things like the state of the art, implementation costs, and the risks involved (GDPR, art. 32(1)). That sentence has to be decoded. What's "appropriate"? For which risks?
- **Prescriptive:** PCI DSS requires that the primary account number be rendered unreadable anywhere it's stored, and lists acceptable methods (PCI DSS v4.0.1, requirement 3.5.1). That leaves much less room.

Even PCI DSS has moved partway toward principles. Version 4.0 introduced a **customized approach**, which lets organizations meet some requirements with their own controls if they can show they achieve the stated objective. That's a deliberate trade: more flexibility, more interpretation, more evidence required.

**What this means for you:** when a rule is principles-based, different readings are expected, and the fix is a documented interpretation your org can defend. When a rule is prescriptive, different readings usually mean someone hasn't read the actual text.

### Tight and loose cultures

Michele Gelfand and colleagues studied 33 nations and found that societies differ in how strong their social norms are and how much deviation they tolerate, which they called **tightness** and **looseness** (Gelfand et al., 2011). Tight cultures have stronger norms and less tolerance for deviation. Loose cultures have weaker norms and more tolerance. Both have strengths: tighter cultures tend toward more order and coordination, looser ones toward more openness and flexibility.

The parser analogy maps onto this directly. Tight cultures tend toward strict parsing of rules. Loose cultures tend toward liberal parsing. Neither is better. They're different defaults, and trouble comes from assuming everyone shares yours.

### National culture models, and their critics

Two models of national culture come up often in business settings, and you'll probably run into both.

**Hofstede's cultural dimensions** came from large surveys of employees across many countries and describe national cultures along several dimensions, including how societies handle uncertainty ("uncertainty avoidance") and how they view inequality in power ("power distance") (Hofstede, 2001). Uncertainty avoidance is particularly relevant to rules: it describes how comfortable a society is with ambiguity, and so how much it wants rules to remove it.

The model has well-known critics. Brendan McSweeney, among others, argued that it treats nations as if they had a single uniform culture, and questioned whether survey data from one company's employees can describe whole countries (McSweeney, 2002). Both views are worth knowing. The dimensions are a useful vocabulary, but they describe averages, not the person you're emailing.

**Erin Meyer's *The Culture Map*** is a practitioner model built from work with international business teams (Meyer, 2014). It describes cultures along scales like how explicitly people communicate, how directly they give negative feedback, and how they make decisions. It draws on Edward Hall's older distinction between **low-context** communication, where meaning is in the words, and **high-context** communication, where meaning depends heavily on shared context (Hall, 1976). Meyer's model is widely used in business and is practical for teams, but it's a practitioner framework, not a research instrument.

> **Evidence check:** Gelfand's tight-loose research is published, peer-reviewed, and replicated across many countries. Hofstede's dimensions are influential and heavily criticized, so present them with the critique. Meyer's model is practitioner guidance: useful for conversations, not for measurement. None of them should be used to predict how a specific person will behave.

### Professional cultures

Culture isn't only national. Edgar Schein described three distinct cultures inside organizations: the **operators** who run the day-to-day work, the **engineers** who design systems, and the **executives** who manage the organization's finances and survival (Schein, 1996). Each has its own assumptions, and many organizational problems come from those assumptions clashing.

In regulated environments, more professional cultures join in, and they decode the same words very differently:

- To a **clinician**, "risk" often means risk to the patient right now, and "urgent" is measured in minutes.
- To a **lawyer**, "risk" often means legal exposure, and precision in wording matters a great deal.
- To an **auditor**, "risk" means a control failing, and the question is always "what's the evidence?"
- To a **security engineer**, "risk" means threats and vulnerabilities, and "secure" means hard to attack.
- To an **executive**, "risk" is often financial and strategic, weighed against cost.

None of them is wrong. They're decoding with different character sets. (Case study 22, on clinical vs IT priorities, is built around this.)

> **Not legal advice:** When a law is principles-based, how your organization interprets it is a decision for your compliance and legal teams. This chapter helps you see where interpretations differ. It doesn't tell you which one to adopt.

## In the packet

At 10.6, a Rule picks up its **Prevailing reading**: how a jurisdiction, profession, or industry reads the wording. It's the top member of the reading family. Below it are the org's House reading (9.6, Chapter 21) and each person's Reading (8.6, Chapter 13). In header terms, the Prevailing reading sets the Rule's **Type**: principle or prescription, floor or ceiling, intent to be met or text to be matched.

The most common cross-layer failure that starts here is a parser mismatch at a boundary. A loosely typed reading lands in a strict org, or a strict one lands in a culture that runs on intent, and nobody converts explicitly. The strict side implements the narrowest literal reading and the loose side the broadest intent, and each thinks the other is careless. Chapter 6 covers types and coercion; Chapter 31 shows where each reading gets added on the way down.

## Failure symptoms

| Symptom | What's probably happening |
|---|---|
| "Everybody knows that's what it means" | A gap the liberal parsers have been filling. A strict parser hasn't read it yet. |
| Two sites follow the same policy and do different things | Different parse modes, imprecise text |
| One team calls another "careless," and the other calls the first "rigid" | Tight and loose readings clashing, framed as character |
| The same word ("urgent," "secure," "risk") causes repeated arguments between departments | Professional cultures decoding differently |
| A principles-based rule is applied with no documented interpretation | Each reader inventing their own |
| A national culture model is used to explain one person's behavior | A tool for averages used on an individual |

## Show commands

```
layer10# show parser-mode
! Is this rule written as a principle or a prescription?
! Are we reading it strictly or liberally? Is the other party?
! What gaps have we been filling with "everyone knows"?
```

```
layer10# debug decode <rule>
! What does each party think this rule requires, in specific terms?
! Which words are carrying the disagreement?
! Is there a documented interpretation? Who owns it?
```

```
layer10# show culture-profile
! What professional or regional cultures are involved here?
! What does "risk," "urgent," or "required" mean to each of them?
! (A conversation tool, not a measurement. Never apply it to one person.)
```

## Fixes

### What you control

- **Make your own writing parse strictly.** When you write a standard, a procedure, or a change request, define the terms that matter. "Remote access means any connection into Halvorsen systems from outside Halvorsen's networks, including staff, vendors, and automated integrations" can be parsed only one way.
- **Ask for the decode, not the verdict.** When a reading surprises you, ask what the other person thinks the rule requires and why, in specific terms. You'll often find you disagree about one word.
- **Don't treat a parse mode as a character trait.** "They're rigid" and "they're careless" are both ways of not fixing the spec.

### What to escalate

- **Imprecise policy text.** Take it to the policy owner with both readings written out and the impact of each. Ask for a precise definition, not a ruling about who was right.
- **Undocumented interpretations of principles-based rules.** If your org relies on a reading of "appropriate measures" that exists only in people's heads, ask compliance to write it down.

### Who to bring in

- **The policy owner**, to fix the specification.
- **Compliance or legal**, when the rule being interpreted is external and principles-based.
- **People from each culture involved**, when writing or revising a policy that will be read across sites, professions, or countries. Have a strict reader review it before it's published.

## Scenario

Back to Kenji and Joost and the two readings of "remote access."

**The wrong first guess:** Kenji's first draft reply to Joost explains, a little impatiently, that "remote access" has always meant staff VPN, and that Halvorsen Europe has over-applied the policy. Before sending it, he forwards the draft to Priya Nair for a sanity check. Priya's response is one line: "Does the policy actually say that anywhere?"

It doesn't.

**`debug decode <rule>`:** Kenji and Joost get on a call, with Priya, and Kenji asks Joost to walk through his reading instead of defending his own. Joost's reasoning is straightforward. The policy says "remote access." Vendor support tunnels are access, and they're remote. If the authors had meant staff VPN only, they'd have written that. In his experience in the Netherlands, that's how a policy gets read, by the people who write them as well as the people who follow them.

Kenji explains the Canadian reading: the sentence was written when the VPN was the only remote path, and everyone has filled the gap the same way since.

**`show parser-mode`:** Laid out side by side, both readers are reasonable, and the text is the problem. Canada has been parsing liberally and filling the gap with history. Rotterdam parses strictly and fills nothing. And the strict reading exposed something real: vendor access to the Canadian systems, through Corvid's jump host, is protected by a password and nothing else.

**The fix:**

- **What Kenji controls:** He rewrites the policy sentence so it parses one way: "Multi-factor authentication is required for all remote access, meaning any interactive connection into Halvorsen systems from outside Halvorsen networks, including staff, contractors, and vendors." He adds a definitions section to the policy for terms that have been causing different readings.
- **What gets escalated:** The vendor access gap goes to Linda Park as a risk item, with a remediation plan. Corvid's engineers will need MFA on the jump host, which requires a change on Corvid's side and a small contract amendment.
- **Who they bring in:** Kenji asks Joost to review the revised policy before it's published, specifically as a strict reader. Joost finds two more terms that Canada has been reading liberally ("sensitive data" and "promptly"), and both get definitions.

**Verification:** MFA goes live on Corvid's jump host a month later. The revised policy is published with its new definitions, and Kenji adds a step to the policy review process: every revision gets read by someone from a different site before it goes out.

Joost's reading wasn't rigid, and Canada's wasn't careless. The spec was ambiguous, and it took a strict parser to show it.

## Key takeaways

- The same rule gets decoded differently depending on how it's written and who's reading it. That's predictable, so it's troubleshootable.
- Strict and liberal readers are like strict and liberal parsers. When they disagree, fix the specification instead of declaring a winner.
- Principles-based rules invite interpretation by design. Document your org's interpretation. Prescriptive rules leave less room, so different readings usually mean someone hasn't read the text.
- Tight and loose cultures, and models like Hofstede's and Meyer's, describe tendencies. Use them for conversations, never to predict one person.
- Professional cultures decode words like "risk" and "urgent" differently. Ask what each word means to each party before you argue about the answer.
