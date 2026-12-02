# Caught on Capture

*Packet Capture for Humans*

Step 1 of the method is "capture first," and it's the hardest step, because the PDU that brings you to a problem usually arrives with an outer header that demands a reaction. This chapter is about doing it anyway: observing what's actually happening without contaminating it with what you've already decided is happening, and writing it down in a form you can troubleshoot from. It's also the format the eight cases in Part VII use.

## What a capture is for

When you open a capture in Wireshark, you see two things side by side: the raw bytes, exactly as they crossed the wire, and the **dissector output**, Wireshark's interpretation of what those bytes mean. Most of the time the dissector is right. But traffic on a non-standard port can get dissected as the wrong protocol entirely, and if you only read the dissector pane, you'll trust a decode that's nonsense. That's why there's a "Decode As" option.

Your brain is a dissector that runs automatically, and it doesn't show you the raw bytes. It shows you its interpretation, presented as if it were the data. "She ignored my message" feels like an observation. It's actually a decode. The raw capture might be "I sent a message at 10 a.m. and haven't had a reply as of 3 p.m." The discipline of packet capture is looking at the raw bytes before you trust the dissector.

### The ladder of inference

Chris Argyris described how fast people climb from data to conclusions, and Peter Senge and colleagues later popularized it as the **ladder of inference** (Argyris, 1990; Senge et al., 1994): observable data, then the data you selected, then the meaning you added, your assumptions, your conclusions, your beliefs, and finally your actions. It all happens in seconds, and the beliefs at the top then shape which data you notice at the bottom next time. That's a feedback loop. Once you believe a coworker is dismissive, or a team is obstructive, or "compliance" says no to everything, you keep noticing the evidence that fits.

### Capture filters vs display filters

Wireshark offers two kinds of filters, and the difference is a lesson in bias. A **display filter** hides packets from view but keeps them; change it later and everything's still there. A **capture filter** discards packets before they're saved, and once they're gone, they're gone.

Confirmation bias is a capture filter. When you already believe something about a person or a team, you don't just interpret new evidence through that belief. You stop recording the evidence that doesn't fit, and later, when you review what happened, the contradicting data isn't there. **What this predicts:** capture broadly and filter later. Write down what happened before you decide what it means, including the things that don't fit your theory.

### Observation vs evaluation

Marshall Rosenberg's Nonviolent Communication makes a distinction that's exactly the raw-bytes-versus-dissector split. An **observation** is what a camera would record. An **evaluation** mixes in judgment (Rosenberg, 2003).

| Evaluation (dissector output) | Observation (raw capture) |
|---|---|
| "You're always late." | "You joined the last three standups 10 to 15 minutes after they started." |
| "He doesn't respect my team." | "He assigned four tickets directly to my techs in two weeks without telling me." |
| "Security is stonewalling the change." | "The change has been in review for nine days with no comments." |
| "Compliance won't allow it." | "The internal standard, section 4.2, says X. It cites no external source." |

Observations are less satisfying to say. They're also much harder to argue with, much easier to troubleshoot, and much less likely to start a fight when you say them out loud.

> **Evidence check:** The ladder of inference is a practitioner model, not a research finding, though it's consistent with research on attribution and confirmation bias. Nonviolent Communication is widely used, and the observation and evaluation distinction is useful, but rigorous research on NVC as a whole is limited. Use both as tools.

## How to take a capture

1. **Write down exact words.** Quote the message, the clause, the Directive. Not your summary.
2. **Timestamp everything.** Timing often tells you more than content.
3. **Use three columns:** what I observed, what I think it means, and what else it could mean. Filling in the third column is the point.
4. **Capture both ends.** Record what you did and said too. Half the capture is your own interface.
5. **Capture over time.** One frame tells you very little. A pattern across two weeks tells you a lot.
6. **Capture broadly.** Record the times things went fine, not just the bad ones. Those are the frames your capture filter wants to drop.

Tomás ran a two-week capture before his conversation with Dana (Chapter 37). His three-column notes showed four direct assignments, all urgent tickets from finance or dispatch, all within an hour of the ticket being opened, and all including a variation of "need this resolved within four hours." He also noticed something his first theory had filtered out: Dana had copied him on one of the four, which doesn't fit "she's going around me on purpose."

## The capture format

For the problems that cross layers, it helps to write the capture the way you'd write up a real trace, so you can see exactly which hop broke the PDU. The cases in Part VII use this format, and Appendix E has a blank worksheet.

**Capture summary.** A frame list, five to twelve frames, one line each. Inside a capture, a **frame** is a numbered event in the trace, exactly as Wireshark uses the word. It's the one exception to this book's rule that human data never gets called a frame, packet, or segment.

| No. | Time | Layer | Src | Dst | Type | Info |
|---|---|---|---|---|---|---|
| 1 | Mar 4 | 10 | Kestrel Ridge | Halvorsen | Contract | Access logging clause |
| 2 | Mar 11 | 9 | CISO | IT Ops | Policy | "Full capture, 13 months" |
| 3 | Mar 20 | 8 | Kenji | Marcus | Message | "Not relitigating it" |

**Frame details.** Three to five frames expanded field by field, in header order, with bad fields marked the way Wireshark marks them:

```
Frame 2: Directive, 9.5 -> 9.2 (CISO -> IT Ops)
    Src: Hélène Gagnon (CISO)
    Via: [stripped, should be: Nadia <- Kestrel Ridge contract, sched. B]
    Type: Policy
    DSCP: EF (stated) / AF11 (resourced)
    Checksum: [incorrect: scope widened at 9.6]
    Payload: "Full packet capture on the clinical VLAN, retained 13 months"
```

**Expert info.** Findings grouped as Error, Warning, and Note, each pointing to a frame. Errors are where the PDU broke. Warnings are where it was at risk. Notes are context.

**Follow stream.** The exchange read end to end, in prose, as the people involved experienced it. This is where you put the frames back together and see the conversation the way each endpoint saw it.

**Root cause and fix.** Which layer and which header broke, what fixed it, and how it was verified end to end.

**Stack trace.** A one-table summary: frame, layer, field, fault, and fix.

You won't write a formal capture for every disagreement. But writing one for the conflict that's cost you the most this year is the fastest way to learn to see headers.

## Capture ethics

A capture is for understanding, not ammunition.

- **Don't record people without their knowledge.** That's a legal question in a lot of places, and a trust-destroyer everywhere.
- **Don't build a dossier.** If your notes start to look like a case file against someone, stop and ask what you're actually trying to do. If the honest answer is "win," you're not troubleshooting anymore.
- **Keep it private.** Your capture is for your own thinking, or for one trusted person helping you think.

> **Above your pay grade:** There's one situation where detailed documentation is exactly right: harassment, discrimination, retaliation, threats, or anything you may need to report formally. Then follow HR's guidance on what to document and how, and get it to the right people. That's not troubleshooting a connection. It's an escalation.

> **Where the analogy breaks:** A packet capture records every byte without opinion. A human capture is written by one of the endpoints, from memory, usually after the fact, and the act of writing it changes how you remember the event. Capture as soon as you can, quote rather than paraphrase, and treat your own capture as one witness's account, not the wire.

## Show commands

```
stack# monitor capture start
! What exactly happened? Words, times, who was there, who else got it.
! What did I do and say?
! What do I think it means, and what else could it mean?
! What happened that doesn't fit my theory?
```

## Key takeaways

- Your brain is a dissector that presents its decode as data. Look at the raw capture first.
- Confirmation bias is a capture filter: it throws away the evidence that doesn't fit. Capture broadly and filter later.
- Write observations, not evaluations: exact words, timestamps, both ends, over time.
- For problems that cross layers, write the capture as a trace: frame list, frame details, expert info, follow stream, root cause, stack trace.
- A capture is for understanding, not ammunition. If it starts to look like a dossier, stop.
