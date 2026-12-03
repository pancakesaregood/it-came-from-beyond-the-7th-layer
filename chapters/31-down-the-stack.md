# It Came Down the Stack

*Down the Stack: From Rule to Message*

In March of year three, Halvorsen's PCI DSS assessment comes back with a finding nobody expected. The standard requires that audit log history be kept for at least 12 months, with the most recent three months immediately available for analysis (PCI DSS v4.0.1, requirement 10.5.1). For the clinic payment portal's servers, Halvorsen has four months.

Everyone's confused, because Halvorsen has a policy that says exactly the right thing. Hélène approved it a year earlier. It was announced at an all-hands. There's a ticket. Nobody ignored anything.

What happened is that a Rule was wrapped into a Directive with every header filled in except one. Then the Directive was wrapped into Messages that arrived very differently depending on who delivered them. Parts II to IV looked at each layer from the inside. This chapter follows one PDU down through all of them, so you can see where each header gets added and how a PDU can look complete at every hop and still do nothing.

## Rule to Directive: the walk from 9.7 to 9.1

When a Rule enters an organization, it arrives at 9.7 as a payload, and each Layer 9 sublayer adds a header on the way down. Here's the log retention Rule going through Halvorsen.

| Sublayer | Header added | What it was | Healthy? |
|---|---|---|---|
| 9.7 | Objective | "Pass the annual assessment with zero findings" | Looks it |
| 9.6 | House reading | "Keep all logs, for everything, for 12 months, hot" | Looks it (stricter than required) |
| 9.5 | Decision | Approved by the CISO at the security steering committee | Yes |
| 9.4 | Notice | An all-hands slide, and a ticket to a shared infrastructure queue | Looks it |
| 9.3 | Mandate | The CISO's, strong on policy | Yes, for policy |
| 9.2 | Assignment | Split three ways: servers, network devices, applications | Looks it |
| 9.1 | Allocation | **Nothing** | **No** |

Look at what each one did.

- **The Objective** measured "no findings," not "logs retained." That's Goodhart's Law from 9.7 (Chapter 22): it rewards the appearance of compliance on assessment day, not the condition the Rule describes.
- **The House reading** was stricter than the Rule. That's a legitimate choice (Chapter 23 calls it a longest-match route the org configured), but nobody costed it, and keeping everything hot for a year is a lot of storage.
- **The Decision** was real and properly made, by someone who controls policy but not storage budgets.
- **The Notice** had no acknowledgment. The ticket was closed by someone who set the retention value on the log platform and moved on. "Configured as requested" is a hop-by-hop check.
- **The Mandate** reached the security side and stopped. Hélène reports to the CFO, and the log platform's storage is in IT's budget, which runs through Linda and the COO.
- **The Assignment** created a seam. Each team configured its own log sources and assumed the platform team would handle retention. Retention is a property of the platform, not of any one source, which belonged to everyone and no one.
- **The Allocation** was empty. No storage was bought. The platform kept its existing disks, and when they filled up, in about four months at the "keep everything" volume, it did what log platforms do: it started deleting the oldest data. Silently.

Six of seven headers look perfect. Audit the paperwork, and you'd find a well-formed, properly approved policy with clear owners. That's an interface with no carrier: the config is perfect, the VLAN's right, the routing's right, and the cable's unplugged. Every line of the running config looks right, and nothing gets through.

**What this predicts:** when a Directive "should be working" and isn't, check 9.1 first. It's the sublayer least likely to show up in the paperwork, and the one where unfunded Directives quietly die. This is the implementation research from 10.4 (Chapter 27), extended: Pressman and Wildavsky's chain of decision points doesn't end at the org's front door. Every Layer 9 sublayer is another hop.

### The fix, by sublayer

Linda took the 9.1 gap to Farah Siddiqui in finance and put it in Farah's currency: tiered storage against a repeat finding and the risk to the portal's payment arrangements. Farah found the budget. Kenji and Nadia rewrote the House reading to match the Rule more closely, with 12 months for systems in PCI scope (three hot, the rest in cheap archive storage) and a shorter retention for everything else. Retention got one owner, Grace's team, with a low-space alert, and the new Directive went to named owners who acknowledged it. And the Objective became "retention verified monthly," not "zero findings once a year."

## Directive to Message: the walk from 8.7 to 8.1

Then Dana Kowalski had to deliver the revised Directive to two people: Grace Okafor, who owns the log platform, and Marcus Webb, whose network devices produce a third of the log volume.

She tells Grace on Tuesday, in their regular one-on-one. They go through what changed, why, what the new budget covers, and what Grace thinks the risks are. Grace leaves with a plan.

She tells Marcus on Wednesday, at the end of a standup that's already run long because of an overnight outage. "Oh, and log retention's changed, Hélène's whole thing, you'll need to redo the forwarding on the core switches, there's a doc somewhere." Marcus, who's been up since 3 a.m., hears "security's dumping more work on us," and doesn't open the doc for two weeks.

Same Directive, same payload, same manager, consecutive days. Two completely different Messages:

| Sublayer | To Grace | To Marcus |
|---|---|---|
| 8.7 Interest | Own it, and warn me early | Get it done |
| 8.6 Reading | Reasonable, funded | Defensive, attributed to someone else |
| 8.5 Conversation | Opened on purpose, closed with a plan | The tail end of a tense standup |
| 8.4 Utterance | A discussion, acknowledged | One sentence, no acknowledgment |
| 8.3 Bid | A trusted route | Routed through a bad entry from two earlier rollouts |
| 8.2 Affect | Calm | Tired and braced, on both sides |
| 8.1 Signal | Face to face, private | Across a room, with a link to a doc |
| Payload | Redo log retention | Redo log retention |

Notice 8.6. Dana was braced for Marcus's reaction, so she encoded the Directive defensively: quick, minimizing, attributed to someone else. That was a choice made to avoid a fight, and it stripped the Via field and handed Marcus a reason to resent the work.

Send the same IP packet over two links, a clean wired connection and a congested Wi-Fi link with a weak signal, and the packet's identical while the delivery isn't. **What this predicts:** the outer header isn't packaging. It decides whether the payload arrives. And the sender chose the link. Media richness (Chapter 8) says equivocal messages need rich channels, and a Directive that changes someone's work and might be resented is about as equivocal as it gets. The cross-layer catch is that the person choosing the link is usually a middle hop, wrapping someone else's Directive, and they choose based on their own day rather than the Directive's needs.

Two weeks later, Grace mentions that the switch logs still aren't forwarding. Dana does the thing that's hardest for a middle hop: she re-sends, properly. She books 20 minutes with Marcus and brings the Via chain: the PCI finding, Hélène's revised policy, the budget Farah found. Marcus says he needs a maintenance window and is still annoyed about the last two rollouts. She says that's fair, and this one's funded, with a window approved. The switches are done by the end of the week. Nothing about the Directive changed. Dana changed the outer header.

Marcus had a move available too: a retransmit request. "Can you send me the doc on the retention change, and where it came from? I want to do the switches right." That's a TCP receiver noticing a gap and asking for the missing segment, and on Dana's team, "send me the source" is now a standard reply to any Directive delivered verbally.

## Header-to-payload ratio

The same walk explains the most common complaint about process. Kenji needed one firewall rule changed to allow a new monitoring server's address. It took 11 days: a 22-field change template, a risk assessment that waited three days for a signature, a CISO review because the segment was in PCI scope, and a wait for the next maintenance window. Marcus made the change in four minutes.

Every layer adds a header, and headers take bytes. On a full-sized packet, the overhead is a small fraction. On a tiny payload, it's most of the packet, which is why protocols compress headers for voice and why Nagle's algorithm batches small TCP segments. Network people know two things about overhead that matter here: **it's a ratio**, cheap on a big payload and expensive on a small one, and **headers aren't waste**. Strip the TCP header to save 20 bytes and you lose reliable delivery.

So the useful question isn't "how do we get rid of overhead?" It's "which headers are doing a job for this payload?" Kenji's CISO review was doing one: PCI DSS really does expect changes to in-scope systems to be controlled. Four of the 22 template fields weren't. They were added years ago after a different audit, for a different standard.

Organizational research has a name for headers that are just riding along. John Meyer and Brian Rowan argued that organizations often adopt formal structures because they signal legitimacy to regulators, customers, and auditors, and that those structures drift apart, or "decouple," from how the work actually gets done (Meyer & Rowan, 1977). Martha Feldman and James March observed that organizations routinely gather more information than they use, partly because gathering it signals care (Feldman & March, 1981). Call these **ceremonial headers**: there so the PDU looks right, loosely coupled to whether it arrives.

The cross-layer twist is that a header that looks ceremonial at Layer 9 may be load-bearing for a Rule at Layer 10. Before you cut one, run `show rule-source` on it (Chapter 23).

After Kenji's 11 days, Priya and Grace sorted six months of change requests by payload size and found that a large share were small, low-risk, and repetitive. They proposed a **standard change** path for those: pre-approved, with a short template, a defined test, and a rollback step, keeping the headers that did real work (a record of what and why, and a notification to Hélène's team for anything in PCI scope). The CAB tried it for three months. Kenji's next monitoring rule took two days, most of it waiting for the window.

> **Evidence check (E2):** The implementation and organization-theory papers cited here are classics, heavily cited, and describe tendencies rather than laws. None of them says formal structure is useless. Many formal steps do real work, which is exactly why you have to look at each one.

> **Where the analogy breaks:** A cable is either plugged in or it isn't. An Allocation can be partial: some budget, some people, some of the time, so the Directive works for a while and then fails, like a link that flaps. And a link doesn't care what it carries, while a person wrapping a Directive does: their own reading leaks into every header they add. Header bytes cost only bandwidth. Org headers cost time and goodwill, and some of them also build the trust that lets a skeptical team accept a change at all. Cut carefully.

## Case in miniature: The Title That Came From Layer 10

This book has a capture of its own. Its first public versions carried the subtitle *A Network Engineer's Guide to People, Politics, and Policy*. I'm a network analyst, not a licensed engineer, in Ontario, where "engineer" is more than a word (Chapter 1). The first fix took one commit, and it wasn't the last (Chapter 39). The trace is the useful part.

**The Rule.** Ontario's *Professional Engineers Act* makes it an offence for someone without a license to use the title "engineer" in a way that will lead people to believe they may practice professional engineering, and, in a prosecution, puts the burden of showing it won't on the person using it (s. 40(2)(a.1), (2.1)). A broader clause covers any term or description with the same effect (s. 40(2)(b)). The **Purpose** is that the public can rely on anyone calling themselves an engineer being licensed and accountable for the work. The **Prevailing reading** is the regulator's, and it's broader than the text: Professional Engineers Ontario says the title is restricted to license holders, with a small number of established exceptions, such as sound engineer and flight engineer, and treats unlicensed "software engineer" as a violation (PEO, n.d.). **Applicability**: an Ontario author, describing their own work on a public book. Whether a subtitle crossed the line is a legal question I can't answer. I didn't need to answer it to act.

**The Directive.** The publishing project is one person and a build pipeline, but it still carries Layer 9 headers. The **Objective** was a book readers could trust about rules. The **Decision** and the **Assignment** were both mine. The **Allocation** it needed was small and already on hand, which is part of why acting was easy.

**The Message.** The **Utterance** said engineer. My **Interest** was "a network person's guide." The **Reading** that mattered was someone else's: a reader deciding whether to trust the book, or anyone deciding whether its author was claiming a license. My experience didn't change. Its description did.

**Layers 1 to 7.** One commit changed eight files: the cover source, the title page, the book's metadata, the web page, the README, the contributor guide, the audiobook's credits, and the changelog. The cover subtitle went from 13.5 to 12 points to fit.

```
stack# show diagnosis detail "Book subtitle"
Observed:   subtitle reads "A Network Engineer's Guide"; author is a
            network analyst in Ontario
Missing:    [whether the old subtitle actually broke s. 40(2)]
H1  Could read as claiming a protected title       confidence: medium
      for: PEA s. 40(2)(a.1), (b); PEO guidance
H2  Only describes the intended readers            confidence: low
      against: it's on the cover, next to my name
Working:    a real chance of ambiguity justifies a cheap, reversible fix
Intervene:  8.4, the wording (decided at 9.5); nothing at 10.x is mine
Wrong if:   a qualified legal opinion finds no title concern (H1 weakens;
            the new wording stays, because it fits the readers better),
            or any page, file, or download still shows the old wording
            (the fix didn't propagate)
Escalate:   if anyone asks, to a lawyer; the book makes no legal finding
```

Three questions hide in that block, and they have different answers. Did the old subtitle create a real title problem? Unknown, and a lawyer's to settle. Was changing it a reasonable precaution? Yes, because it was cheap, reversible, and a better description anyway. Did the change reach everything? That one can be checked, and Chapter 39 checks it. Acting sensibly on a hypothesis doesn't prove it. The fix was the smallest one that met the constraint: the model stayed, and so did the argument. Later I went further and took the word out of the book's own prose altogether. That couldn't be a search-and-replace either. Marcus became a network specialist, Kenji a security analyst, the people in Perlow's study software developers, and every "network engineer" reading this a network person, one line at a time. The statute's name, the regulator's, and the old subtitle in this story stayed, because they're somebody else's words. Changing the sources also didn't prove the fix had reached everything, which is Chapter 39's half of the story.

I wrote a book about the strange things that happen above Layer 7. Then I found Layer 10 on my own cover.

## Show commands

```
layer9# show directive build <rule>
! For each sublayer, 9.7 to 9.1: what header got added, and by whom?
! Objective: is it measuring the condition, or the appearance?
! House reading: stricter than the Rule? Was that costed?
! Allocation: what's actually committed, and for how long?
```

```
stack# show overhead <pdu>
! How big is the payload? How much header did it pick up at each layer?
! For each header: what job is it doing for THIS payload?
! Which headers are load-bearing for a Rule, and which are ceremonial?
```

## Fixes

### What you control

- **Check your own Directive before you send it.** Ask each sublayer one question: Am I measuring the condition or the appearance (9.7)? Is my reading stricter than the Rule, and have I costed it (9.6)? Does the approver control the resources (9.5)? Will the people who act on it acknowledge it (9.4)? Does the sponsor's reach cover the budgets involved (9.3)? Is there a property of the whole system no single team owns (9.2)? What's actually committed, and does it last as long as the Directive (9.1)? The last question is the one people skip, and often the one that decides whether the Directive does anything.
- **Pick the link for the payload.** Anything that changes someone's work and might be resented goes face to face or on a call, with the written version and its Via attached. Never deliver it at the end of an unrelated meeting.
- **Ask for a retransmit** when a Directive reaches you without its source. Make "send me the source" an ordinary reply.
- **Close tickets with conditions, not configs.** "Verified 12 months retained" is closer to end to end than "configured as requested."

### What to escalate

- **Unfunded Directives,** to whoever owns 9.1 for that work, in that owner's currency: cost, risk, and time.
- **Ceremonial headers left over from Rules that no longer apply,** to the process owner, with the trace.

## Key takeaways

- A Rule entering an org picks up a header at each Layer 9 sublayer, and a Directive reaching a person picks up one at each Layer 8 sublayer. Every hop is a chance for the PDU to change.
- A Directive with every header but Allocation looks perfect and does nothing. Check 9.1 first.
- The same Directive arrives as very different Messages depending on who wraps it and how. The outer header decides whether the payload arrives.
- Overhead is a ratio, and headers do real work. Find the ceremonial ones, but check Layer 10 before you cut them.
