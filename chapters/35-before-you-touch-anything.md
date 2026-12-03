# Don't Touch It Yet!

*Before You Touch Anything*

Parts I to V gave you a map. Part VI is about how to use it.

If you've been through any formal network troubleshooting training, you know some version of the structured process: define the problem, gather information, analyze it, eliminate possibilities, form a hypothesis, test it, fix it, and document what you did (Wallace, 2010). You also know that, under pressure, almost nobody follows it. We jump straight from "something's wrong" to "I bet it's the firewall" and start changing things.

People problems get the same treatment, only worse. "Something's wrong" jumps straight to "she's being difficult," and the first change is usually a sharp email. Organizational and regulatory problems get it too: "the process is broken," "compliance is blocking us."

This chapter covers what comes before any method: the opening moves that keep you from making things worse. Then it lays out the method itself, in eight steps, which the rest of Part VI fills in.

## Move 1: Make it safe

Electricians use **lockout/tagout** before working on equipment: isolate the energy, lock it, tag it, and confirm it's dead before anyone puts their hands inside. It's not a sign that you don't trust your skills. It's what professionals do first.

The people version is a quick check before you start troubleshooting anything:

- **Is anyone at risk?** Threats, harassment, or someone who seems to be in crisis are escalation problems. You don't troubleshoot them.
- **Is this above my pay grade?** A possible breach or reportable incident, a legal question, a request from a regulator, discrimination, or a pattern involving someone with power over you: don't troubleshoot those on your own. Chapter 2 has the full list.
- **Am I the right person?** Sometimes you're too close to it, or part of it in a way that'll make your involvement worse.

Most of the time the answer is "no risk, not above my pay grade, I'm fine to work on this." Ask anyway, every time, because the cases where the answer is yes are exactly the ones where well-meaning troubleshooting does damage.

## Move 2: Check your own hop

You've seen this rule in every part of the book. It's here again because it's the move people skip most often. Before you investigate anyone else's stack, run the quick checks on your own:

```
layer8# show environment self
layer8# show interface status
! Am I tired, hungry, or running hot?
! Am I regulated right now, or still in the storm?
```

```
layer9# show running-config my-team
layer10# show rule-source
! Is my team's config part of this? Our metrics, our handoffs, our habits?
! Is the "rule" I'm defending one my own org wrote?
```

Either your hop is fine, and you can troubleshoot with a clear head, or it isn't, and you've just found the first thing to fix.

## Move 3: Write a problem statement

A bad ticket says "the internet is down." A good one says "users on VLAN 30 at the north distribution center can't reach the ERP application since about 9:15. Other VLANs and other applications are fine." The second has done half the troubleshooting already.

Conflict needs the same discipline, and the statement should describe the **connection**, not the person:

- **What's happening?** Observable behavior, not interpretation.
- **Between whom?** Two people, two teams, your org and a customer?
- **Since when, and how often?** Was it always like this, or did something change?
- **What's the impact?** What's actually going wrong because of this?
- **What's working?** Where does the connection seem fine?

Here's the example we'll follow through Part VI. Tomás Herrera, the helpdesk lead, is frustrated with Dana Kowalski, the operations manager he reports to. His first-draft problem statement is "Dana doesn't respect me." After the questions, it becomes:

> "For about the last two months, Dana has been assigning urgent work directly to my helpdesk techs without going through me, maybe twice a week. My techs end up with conflicting priorities, and I find out after the fact. Our one-on-ones are still fine, and she backs me up in front of other teams."

That second version is something you can troubleshoot, and it already has a clue in it: "for about the last two months." Something changed.

## Move 4: Know the baseline

You can't spot abnormal without knowing normal. That's why every serious monitoring setup collects weeks of utilization and error rates before anyone trusts an alert. People, teams, and orgs have baselines too, and they're different for each. A quiet tech being quiet isn't a symptom. A chatty one going quiet might be. A team that's always been formal isn't damaged because it's formal. A lot of misdiagnosis comes from comparing someone to *your* baseline instead of theirs.

```
layer8# show baseline <relationship>
! What does this connection normally look like?
! Is this a change, or just how this person or team usually operates?
! When did it change? What else changed around the same time?
```

For Tomás and Dana, the baseline is a good working relationship. Dana has always been direct and quick. Assigning work around him is new, so it's a real anomaly, and its timing is worth looking into.

## Move 5: Decide whether to troubleshoot at all

A busy syslog server fills with messages that don't need action, and part of being a good tech is knowing which ones to ignore. Some friction is just friction. Before you invest real effort, ask: is this a pattern or a one-off, is it causing real impact, and will it get worse if I leave it? If it's a one-off with no impact, letting it go isn't avoiding. It's triage. Tomás's situation passes: it's a pattern, it's causing conflicting priorities, and it's getting worse.

## Move 6: Ask which layer, roughly

You don't need the answer yet. You need a first guess, so you know which tools to pick up.

```
stack# show layer
! Where did this conflict surface, and where might it actually live?
! Would this carry on if I swapped the people? (Chapter 15)
! Has it happened before with others? Does it happen elsewhere?
! Is there a Directive inside this Message? A Rule inside the Directive?
! What's the lowest sublayer I haven't checked yet?
```

Then ask why it's broken: by accident, by structure, by incentive, or on purpose. Test them in that order, on evidence.

Tomás's first instinct is Layer 8: Dana's attitude. But the timing (two months) and the behavior (routing work around a lead) could just as easily be a Layer 9 change he hasn't heard about. He holds both possibilities open.

## The method, in eight steps

Every part of this book has used the same discipline, and it fits in eight steps. You already know all of them from networking. The only new part is running them across Layers 8 to 10.

1. **Capture first.** Before you react, write down the exact PDU: the words, the document, the time, who sent it, who else got it. Not your summary (Chapter 38).
2. **Identify the PDU.** Is it a Message, a Directive, or a Rule? What Type is it: a fact, a request, a decision, a statute, a contract (Chapters 5 and 6)?
3. **Read the headers.** Src, Dst, Via, Type, DSCP, Hop limit, Flags, Seq, Cache TTL, Trace ID, Checksum. The fields you can't fill in are your next questions (Chapter 6).
4. **Follow the path.** Trace it back through Via, hop by hop, toward its source (Chapter 37).
5. **Find the corrupted layers.** Where did it change shape? Keep two or three hypotheses alive until a test rules one out. Usually a reading mismatch, a stripped or rewritten header, a missing lower layer, or a stale cache (Chapter 36).
6. **Check headers against payload.** Is this conflict about the payload, or about a header? If people agree once they see the payload, fixing the header ends it. If they don't, it's a real disagreement (Chapter 36).
7. **Fix so it reaches every layer that broke,** acting from wherever you can (Chapters 39 and 40).
8. **Verify end to end** with the original source, not the last hop (Chapter 39).

```mermaid
%%{init: {"themeVariables": {"fontSize": "26px"}, "flowchart": {"wrappingWidth": 260, "nodeSpacing": 20, "rankSpacing": 22, "padding": 6}}}%%
flowchart TD
    A[1. Capture the PDU] --> B[2. Identify: Message, Directive, Rule?]
    B --> C[3. Read the headers]
    C --> D[4. Follow the path]
    D --> E{{5. Where did it change?}}
    E --> F{{6. Payload or header?}}
    F -- Payload --> G[Real disagreement: solve where the payload lives]
    F -- Header --> H[Fix the header]
    F -- Neither --> I[Look for a tunnel]
    G --> J[7. Fix so it reaches each layer that broke]
    H --> J
    I --> J
    J --> K([8. Verify end to end])
```

Nobody runs all eight steps on every annoying email, and you shouldn't. Most PDUs arrive intact, and most friction is small. The steps are for the ones that matter.

### Hypotheses are layer hypotheses

The most important discipline in the whole method is in step 5. When you form a hypothesis about a person, your first one will usually be a character judgment: "she doesn't respect me," "he's lazy," "that team is territorial," "compliance just says no." That's the fundamental attribution error (8.6, Chapter 13), and it makes a terrible hypothesis, because there's no good way to test it and no clear fix.

Replace it with a **layer hypothesis**. Instead of "Dana doesn't respect me," try:

- "Dana's under new pressure from above and is grabbing control when anxious." (8.2, with a Layer 9 cause.)
- "Dana doesn't know her direct assignments are causing conflicts." (8.4: the message never got delivered.)
- "Something changed at Layer 9 two months ago that I never heard about." (A Directive that skipped a hop.)
- "Dana and I want different things about how the helpdesk is run." (8.7.)
- "Someone benefits from this staying the way it is." (A 9.7 incentive, maybe deliberate. Test it last, on behavior, never on motive.)
- "This is right for us and wrong for the people we serve." (9.7 against 10.7. Test it on the record with `show protected-interest`: could we justify it to the people it affects, and is it proportionate? Chapter 30.)

Each is testable, and each points to a different fix. That's the whole point of the model. Rank them, say how sure you are, and name the result that would prove each one wrong.

```
stack# show diagnosis detail <problem>
! What did I observe, and what am I only inferring?
! Which hypotheses are still standing? What fits each, and what doesn't?
! Which is my working hypothesis, and how sure am I: low, medium, or high?
! What's contributing, even if it isn't the main fault?
! Where will I intervene? Is that the layer of the fault, or just one I can reach?
! What result would tell me I'm wrong, and when will I check?
! At what point does this stop being mine, and who gets it then?
```

Confidence is a word, not a number. "Medium" is honest. "73%" is a guess in a lab coat.

> **Where the analogy breaks:** A network doesn't notice you troubleshooting it. People do, and so do teams. Asking questions changes the situation, and a badly handled "investigation" can make someone feel watched or accused. Keep your gathering and testing light, and remember that the other end is running its own stack the whole time, possibly troubleshooting you.

## Key takeaways

- Before any method, make it safe, and check your own hop: your state, your team's config, and your own org's readings.
- Write a problem statement about the connection, not the person, and compare it with the connection's own baseline.
- Not every friction needs troubleshooting. Decide on purpose.
- The method is eight steps: capture, identify, read the headers, follow the path, find the corrupted layer, check headers against payload, fix so it reaches the layer that broke, and verify end to end.
- Replace character hypotheses with layer hypotheses. They're testable, and they point to fixes.
