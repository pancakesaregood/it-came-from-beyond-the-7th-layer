# Make Sure It Stays Dead

*Fixes That Stick*

You've found the fault. Now comes the part where most network outages actually happen: the fix.

Every tech has a story about the change that was supposed to fix one thing and broke three others. Pushed at 2 p.m. on a Tuesday without telling anyone. Applied to every switch at once without testing one first. No rollback plan, made by someone who was sure it would work. Change management exists because good techs with correct diagnoses still cause outages, and the same is true above Layer 7. You can diagnose a conflict, a structural fault, or a broken requirement perfectly and still make it worse with a badly handled fix.

This chapter covers steps 7 and 8 of the method: fixing so the change reaches the layer that broke, and making sure it holds.

## Treat fixes like changes

ITIL sorts changes into three broad types: **standard** (low risk, pre-approved, routine), **normal** (assessed and approved before they happen), and **emergency** (made fast when something's broken, and reviewed afterward) (AXELOS, 2019). Fixes at every layer fit the same buckets.

- **Standard changes** are routine maintenance: a weekly status update, a quick check-in, saying thanks. Just do them.
- **Normal changes** alter how people or teams work together: a new agreement, a new process, a revised standard. They need planning, and the people affected need to be involved.
- **Emergency changes** are in-the-moment moves, like breaking the loop when someone's flooded (8.2, Chapter 9). Make them, then review them: "Sorry I cut the call short yesterday. Can we pick it back up?"

For a normal change, answer the questions a good change request answers. What will be different, and which layer's fault does it fix? Who else needs to know? When is a good window (not mid-incident, not 4:55 on a Friday, not during month-end close)? Is everyone's stack in a state to do this? What's the rollback plan? And how will you know it worked?

Two habits do most of the work. **Change one thing at a time,** the one that tests your working hypothesis, so you know what worked. And **use a trial period.** "Let's try this for two weeks, then check how it's going" is easier to agree to, lowers the stakes for both sides, and builds verification into the plan.

## Org changes can't be rolled back

At Layer 9, the fix is often itself an org change: a new process, a new owner, a reorg. Those deserve at least the discipline you'd give a core switch replacement, and arguably more, for three reasons.

**You can't roll back.** A switch config can be restored from backup. A reorg can be reversed on paper, but people have already reacted: some updated their résumés, some lost a role they cared about. Treat it as a one-way door, and test before you commit. A **pilot** is a canary deployment: try the change with one team or one site, watch what happens, and expand only if it's healthy.

**The change and the transition happen at different speeds.** William Bridges distinguished the **change**, the external event (the new org chart, the new tool, on a date), from the **transition**, the internal process people go through to let go of the old way and work in the new one, over months (Bridges, 1991). Most org changes plan the first and forget the second. Name what's ending, out loud. People lose real things: a manager they liked, autonomy, a team identity. Acknowledging it costs nothing.

**The outage is quiet.** When a network change fails, things stop. When an org change fails, things slow down and good people leave six months later, and the connection is hard to see. So define success before you start, and measure it.

When Halvorsen redid Northway's move into the on-call rotation after Day 1 (Chapter 33), Dana's first draft was an email: Northway joins the rotation on the 1st. She stopped and wrote a method of procedure instead: a one-month pilot with Northway's network issues paging Halvorsen's on-call and Joe's team shadowing, the old phone tree kept live as a fallback, and a review at the end. The pilot surfaced two problems before cutover: depot managers didn't know the new number, and one site's alerts weren't reaching the paging system at all.

## At Layer 10: read the intent, then fix to it

At Layer 10, the fix is rarely changing the Rule. It's usually meeting it better, and that starts with knowing what it's for.

### The design guide, not just the command reference

Network vendors publish two kinds of documentation. The **command reference** tells you exactly what each command does. The **design guide** tells you why you'd use it and which problem it solves. When the command reference leaves you stuck between two valid options, you read the design guide.

Rules have both, and most people only read the command reference: the literal text. The design guide is the intent: purpose clauses, recitals, regulator guidance and decisions, and, for contracts and internal policies, the people who wrote them (10.7, Chapter 30). And intent can point either way. Sometimes it shows a rule is narrower than its text. Sometimes it's broader.

In year three, Kestrel Ridge's contract said "The Vendor shall not store Personal Health Information on removable media." Halvorsen's drivers carry handheld scanners that cache pickups offline in rural areas. Read literally, the clause didn't apply to scanners, and Marcus could have written "not applicable." Instead he asked what the clause was for. It sat in a schedule titled "Protection of PHI on portable and mobile devices," and Owen confirmed it was added after another hospital lost a USB drive: the concern was any portable device. So Marcus and Nadia went back to Owen with a proposal, not a waiver request: an encrypted scanner cache, keys managed centrally, and only the minimum data needed to sync. Owen agreed in writing that it met the clause's intent.

Bring intent as a **question, not a loophole**. "The clause only says removable media, so it doesn't apply" uses the text to dodge the purpose, and teaches your compliance team to stop trusting you. "I think the risk this clause is aimed at applies to the scanners too, and here's how we'd address it" works in both directions, including when intent points to a narrower reading.

### Compensating controls and exceptions

When you can't meet a requirement as written, there are two legitimate tools, and they're often confused. A **compensating control** meets the requirement's intent another way: the risk is still managed, just differently. An **exception** (or waiver, or risk acceptance) formally acknowledges that the requirement isn't being met, and that someone with the authority has accepted the remaining risk, for a defined period. One says "we're managing this differently," the other "we're carrying this risk, knowingly, for now." Both are legitimate. Pretending one is the other isn't. And some requirements allow neither: an internal exception doesn't change what a law or contract requires (Chapter 23).

Think of them as static routes in your compliance routing table. Documented, with a description of what they're for, who added them, and why, they're healthy. Undocumented, they look exactly like a failure to the next auditor, tech, or incident. And exceptions should work like a time-based ACL, with an expiry date built in. An exception with no expiry isn't an exception. It's a permanent policy change made without the policy owner's review.

PCI DSS has one of the most structured approaches, worth borrowing even if you never touch card data. A compensating control has to meet the intent and rigor of the original requirement, provide a similar level of defense, go beyond what other requirements already demand, and be proportionate to the risk, and the standard provides a worksheet for documenting the constraint, the objective, the risk, the control, its validation, and its maintenance (PCI DSS v4.0.1, Appendices B and C). That's a good record for any framework.

Halvorsen Europe's warehouse system couldn't do MFA, and it was due for replacement in 18 months, while Halvorsen's own policy required MFA for all remote access. Joost and Kenji designed controls to the intent (stopping a stolen password from getting in remotely): access only through the VPN, which does require MFA, restricted to the supervisor group, with alerts on failed logins. Kenji tested and approved it as policy owner, and Linda signed off on the remaining risk, with a 12-month expiry tied to the replacement project. Eleven months later, the register flagged it. The project had slipped, and the exception was renewed once, for three months, with the reason written down.

> **Not legal advice:** Whether a compensating control is acceptable under a regulation or contract is for compliance, the assessor, and sometimes the counterparty to decide. Internal approval doesn't change an external requirement.

## copy run start

On a router, changes go into the running config immediately, and if you don't save them to the startup config, they're gone on the next reload. Agreements live in the running config too. They're active right after the conversation. But reloads happen constantly: someone goes on vacation, a reorg happens, a new person joins, three months pass and everyone remembers it differently. Agreements that weren't written down get lost, and then you have the same argument again, plus a new one about what you agreed.

Keep the write-up short, and end it with a request to confirm: "Here's what I took away. Did I miss anything?" That makes it a checksum, not a declaration. Put team agreements where the process lives, in the runbook or the wiki. If a fix depends on someone remembering to do something every time, a checklist or template is more reliable than good intentions (Gawande, 2009). And for bigger conflicts, a short blameless review helps: what happened, what made it seem reasonable at the time, which layers failed, and what would catch it earlier (Beyer et al., 2016).

## Verify end to end

The last step is the one people skip. "My manager confirmed it" and "the ticket's closed" are hop-by-hop checksums. They're useful, and they aren't verification. Confirm with the original source ("is this what you meant?"), and then verify the outcome, not the paperwork: the log is actually retained, the change actually goes through in normal time, the person actually stops routing around you.

Changing the source isn't the same as verifying the output. When this book changed its subtitle (Chapter 31), the commit fixed every file I knew about. A search across the whole repository afterward found two more: the license file still carried the old subtitle, and the style guide described the book's voice as "a senior engineer." A check of everything outside the files found a third: the repository's description on GitHub still called it "a free book for network engineers." All three are fixed now. The earlier releases and their tags still hold the old text, and they stay, because rewriting a published release would break what people downloaded. Search the whole system, read the rendered output, and write down what you left on purpose.

## Tomás and Dana: the fix

Back to the running example. The fault was a four-hour target for urgent tickets that never reached Tomás, plus Dana's workaround, which she didn't know was causing conflicts. It needs a well-run normal change, not an escalation.

They pick their next one-on-one as the window. They agree on one change, as a two-week trial: urgent tickets from finance and dispatch go to Tomás's queue lead, with a 30-minute assignment target so the four-hour SLA has room, and Dana stops assigning directly except in a real emergency, when she copies Tomás. The rollback plan: if any urgent ticket misses the target during the trial, they meet the next day. Tomás sends a summary ending "Let me know if I missed anything," and Dana adds one thing, a weekly count of response times she can report to Linda. The assignment target goes into the helpdesk runbook.

There's a Layer 9 fix too. Dana raises the dropped hop with Linda, and they agree that any change to a service target gets added to the service catalog and announced in writing, not just at a staff meeting. That closes the whole class of fault, not just this instance.

Two weeks later, every urgent ticket has met the target, and Dana hasn't needed to assign one directly. They make it permanent. Tomás says later that the most useful part was finding out that "Dana doesn't respect me" didn't survive the evidence.

> **Where the analogy breaks:** A config change does exactly what it says, every time. A change to how people work together depends on everyone choosing to keep doing it, so verification becomes a habit of checking in until the new behavior is just how things work.

## Show commands

```
layer8# copy running-config startup-config
! What did we agree to? Who's doing what, by when?
! How will we know it's working, and what do we do if it isn't?
```

```
layer10# show exceptions
! Which requirements aren't being met as written, and why?
! Is each one a compensating control or an exception? Who accepted the risk?
! When does each one expire, and who's watching the date?
```

## Key takeaways

- Treat fixes like changes at every layer: plan them, pick the window, change one thing at a time, use trial periods, and have a rollback plan.
- Org changes can't be rolled back, and the transition takes longer than the change. Pilot first, and name what's ending.
- At Layer 10, read the intent before you decide something doesn't apply, and bring it as a question, not a loophole.
- A compensating control manages a risk differently; an exception carries it knowingly. Document both, and give every exception an expiry date.
- Write down what you agreed, and verify end to end, with the original source and the actual outcome.
