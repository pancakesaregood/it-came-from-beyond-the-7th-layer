# Case File: The Ticket That Wouldn't Close

*The Helpdesk Ticket That Turns Personal*

**Year one. Method: packet capture. Direction: up, from Layer 8 to Layer 9.**

You've seen pieces of this already. Sam froze on a call with Beverly at 8.2 (Chapter 9). Beverly's request for admin rights became an interests conversation at 8.7 (Chapter 14). The CFO's complaint about month-end set off the dropped hop Tomás traced in Chapter 37. This is the whole trace, and it's the clearest example in the book of a conflict that felt personal to everyone in it and wasn't.

On the 3rd of the month, Beverly Shaw, the accounts payable supervisor, opens a ticket: the invoice approval add-in in her finance application won't load. A tech re-registers it and closes the ticket in two hours. It's reopened on the 9th and the 17th, fixed the same way each time. On the 27th, the day before month-end close, it fails again, and Beverly calls. On the 28th it fails before 9 a.m., and she emails Tomás Herrera with the subject line "Fourth time," copying Linda Park, the director of IT. Her controller mentions it to the CFO, who mentions it to Linda.

Tomás replies to everyone within ten minutes: "This is on me. My team should have caught this. I'll personally make sure it's resolved." He spends most of that day, and part of Saturday, keeping the add-in alive through close. Meanwhile, Sam Ortiz has decided Beverly hates him, and in the helpdesk chat the consensus has hardened: Beverly is "the AP nightmare."

## The wrong first guess

Everyone has a character theory. The helpdesk's: Beverly is impossible and escalates everything. Beverly's: the helpdesk doesn't know what it's doing and doesn't care. Sam's: she singled him out. Tomás's: he failed his team and his customer, and it's his job to absorb it. Each points to a different wrong fix: avoid Beverly, replace the staff, shield Sam, or have Tomás work harder.

## Capture summary

Tomás chooses packet capture, partly because he's too close to trust his own read. He's exhausted, he feels responsible, and he's heard the team's opinion of Beverly so often it's hard to separate from the data. On Monday he reads the whole ticket history and email thread, start to finish.

| No. | Time | Layer | Src | Dst | Type | Info |
|---|---|---|---|---|---|---|
| 1 | 3rd | 8 | Beverly | Helpdesk | Request | Ticket: add-in won't load. Polite, screenshot attached |
| 2 | 3rd | 9 | Tech | Beverly | Closure | "Re-registered add-in, confirmed working" |
| 3 | 9th | 8 | Beverly | Helpdesk | Request | Reopen: "Same issue as last week" |
| 4 | 17th | 9 | Tech | Beverly | Closure | Template reply, same fix |
| 5 | 27th | 8 | Sam | Beverly | Commitment | Phone call: "Today, definitely" |
| 6 | 28th | 8 | Beverly | Tomás, cc Linda | Escalation | "Fourth time. Affecting month-end close" |
| 7 | 28th | 8 | Tomás | All | Statement | "This is on me" |
| 8 | 29th | 9 | CFO | Linda | Punt | Slow IT response during close |

## Frame details

```
Frame 4: Closure, helpdesk -> Beverly
    Src: Helpdesk tech (third different tech in the thread)
    Type: Closure [should be: problem investigation; recurrence not noticed]
    Payload: "We sincerely apologize for the inconvenience. A technician has
              resolved the issue. Please let us know if you need further
              assistance."
    Checksum: [hop-by-hop only: add-in loads now; root cause never checked]
```

```
Frame 6: Escalation, Beverly -> Tomás (cc Linda)
    Src: Beverly Shaw
    DSCP: EF (stated) [re-marked on arrival as hostility]
    Type: Status report [decoded as: complaint about people]
    Payload: "Fourth time. This is now affecting month-end close."
```

```
Frame 7: Statement, Tomás -> Beverly, Linda, team
    Src: Tomás Herrera
    Type: Admission of fault [incorrect: sent before diagnosis]
    Via: [none: no root cause known yet]
    Payload: "This is on me. My team should have caught this."
```

## Expert info

| Severity | Frame | Finding |
|---|---|---|
| Error | 2, 4 | Every closure restored service and none asked why it kept breaking. The closures scored well on time to close, every time |
| Error | 7 | A fault accepted on behalf of the team before anyone knew what the fault was. It confirmed to leadership that the helpdesk was the problem, and it protected the metric causing it |
| Warning | 1 to 6 | Every contact except one was email or ticket comments. Nobody called Beverly to ask what was going on (8.1) |
| Warning | 5 | A promise made from a freeze, to make the pressure stop (8.2) |
| Warning | 3 to 6 | Beverly's emails were her retransmits, getting louder because nothing acknowledged the actual problem ("this keeps coming back") (8.4) |
| Note | 8 | The upstream punt reached the CFO NAT'd as "slow IT response," and became the new urgent-ticket target that Tomás never heard about (Chapter 37) |

## Follow stream

Read in order, Beverly's emails are polite and factual at first, then "same issue as last week," then "this needs a permanent fix before month-end," then "fourth time." Her tone tracked the fault, not the person she was writing to, and every escalation came right after a reopen. The helpdesk's side is three template replies from three different techs, each containing no new information. Each side decoded the other through character: Beverly's urgency as hostility, the templates as indifference.

## Diagnosis and fix

There were two technical faults, and the first fix found only one. What kept both alive was at Layer 9. The helpdesk was measured on time to close and first-contact resolution, and re-registering the add-in scored well on both, every time. There was no process for noticing a ticket reopened three times, and no practice of handing recurring incidents to someone whose job was to find the underlying cause. In ITIL terms, there was incident management and no problem management. The org was rewarding the behavior that kept the problem alive. Underneath that, at 8.7, Beverly's interest was a month-end close that doesn't break, and "resolve the ticket" had shrunk to "the add-in loads now."

Tomás opens a problem record and writes the diagnosis the way Chapter 35 asks for it, with what he doesn't know left visible:

```
stack# show diagnosis detail "Beverly's add-in, month-end"
Observed:   5 failures in 25 days, each "fixed" by re-registering
Missing:    [vendor update history; Beverly's side of the 27th call]
H1  Vendor auto-update fails without admin rights      confidence: medium
      for: Beverly's own theory (Ch. 14)       unknown: [release notes not checked yet]
H2  Metric rewards closing over fixing (9.7)           confidence: high
      role: contributing; keeps H1 alive whatever H1 turns out to be
H3  Beverly escalates everything (8.6)                 dropped
      against: her tone rose only after each reopen
H4  Profile or cache problem on her laptop                untested
Working:    H1, kept alive by H2
Intervene:  9.7 first; version pin for H1; admin rights: not mine (Kenji)
Wrong if:   a failure with no update before it -> reopen H4
Escalate:   if the next close fails, to Linda, with this output
```

- **The first fault.** Tomás gives a senior tech protected time to work the problem record. The tech correlates the failure dates with the vendor's release notes: four of the five failures followed an automatic update of the add-in, which needs admin rights it doesn't have and fails silently. The following week, Beverly's admin-rights request (Chapter 14) gets the four-part fix: centrally deployed updates, a version pin during close week, a readiness check on the 25th, and a direct line to Tomás.
- **Tomás stops absorbing.** He sends Linda a follow-up replacing "this is on me" with what the capture showed: a vendor update problem, a metric that rewarded closing over fixing, and the fixes underway. He asks Dana to add a **reopen rate** to the helpdesk metrics. Then he takes a day off.
- **Sam.** Tomás shows him Beverly's emails in a row. "She's not mad at me. She's mad that it keeps breaking." That's the 8.2 reappraisal, done with real data.
- **The channel.** If a ticket is reopened, the next contact is a phone call, and any reply has to contain at least one new piece of information.

## Verification

The first check fails. The add-in breaks again on the 26th of the next month, with no update anywhere near it. That's the "wrong if" line, so nobody reaches for the re-register button: the tech reopens H4. Five re-registrations had left a stale entry in Beverly's profile that the update fix couldn't touch. H1 was real, and it had hidden a second fault. Rebuilding the profile clears it, and the close after that has zero add-in tickets. The reopen rate flags two other recurring problems within two months, and Beverly starts asking for Sam by name for the readiness check. (A year later, the reopen rate itself becomes a target, which is its own story at 9.7, Chapter 22.)

## Stack trace

| Frame | Layer | Field | Fault | Fix |
|---|---|---|---|---|
| 1 to 6 | 8.1 | Signal | Everything by email | Phone call on any reopen |
| 5 | 8.2 | Affect | Freeze, and a promise made to stop the pressure | Correct the promise; reappraise with the real thread |
| 4 | 8.4 | Payload | Template replies with no new information | Every reply adds information |
| 6 | 8.6 | Type | Urgency decoded as hostility | Capture showed tone tracked the fault |
| 2, 4 | 8.7 | Payload | "Resolved" meant restored, not fixed | Problem record; interests conversation |
| 7 | 8 | Src, Type | Fault accepted before diagnosis | Replace with what the capture showed |
| 2, 4 | 9.7 | DSCP | Metric rewarded closing over fixing | Reopen rate; problem management |
| Next month, 26th | Host (1 to 7) | Profile | Stale profile entry left by the re-registers, masked by the first fix | Profile rebuilt after the "wrong if" test fired |
