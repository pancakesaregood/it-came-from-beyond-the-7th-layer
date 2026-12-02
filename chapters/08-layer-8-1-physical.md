# 8.1 Physical: Night of the Living On-Call

*Power, Cabling, and Media*

Go find a message you sent at 2 a.m. during an outage. Read it now, rested, with coffee.

It's probably fine. Mostly. But there's a good chance it's shorter than you'd normally write, a little sharper, missing the "thanks" you'd usually add, and carrying a tone you didn't intend and couldn't hear at the time. If you were lucky, whoever got it was also up at 2 a.m. and decoded it generously. If you weren't, they read it the next morning, rested, and wondered what they'd done to annoy you.

Nothing about the content of that message was wrong. The fault was underneath it: a tired body sending text over a link that strips out tone. That's 8.1. If the cable's bad, it doesn't matter how good the packet is.

## What lives at this layer

Two things live at 8.1, and they map onto the two halves of the real Physical layer: the hardware, and the medium the signal travels over.

**The body.** Sleep, hunger, physical stress, illness, and the long-term wear we call burnout. This is the power and environmentals of the human device. When it's degraded, everything above it gets less reliable.

**The medium.** The channel the conversation actually travels over: face to face, video, phone, chat, email, ticket comments. At the real Physical layer, the cable *is* the medium. Choosing between Slack and a phone call is a Physical layer decision, and it affects everything above it.

These two halves interact. A tired person on a lean medium is the worst combination there is, and it's also the default state of most incident communication.

## The networking analogy

### Power and environmentals

When a power supply starts failing, it rarely just dies. It browns out. Voltages sag under load, and you get weird, intermittent faults at every layer: interfaces flapping, processes crashing, CRC errors, routing adjacencies dropping. If you didn't know the PSU was bad, you'd chase symptoms all over the stack.

Sleep loss and hunger work the same way. They don't show up as "I'm tired." They show up as a short temper (8.2), a dropped commitment (8.3), a misheard instruction (8.4), a conversation opened badly (8.5), and an innocent message read as an attack (8.6).

**What this predicts:** when you see faults scattered across several layers at once, check power first. One cause at 8.1 can explain a whole page of symptoms above it.

### Thermal throttling

Run a CPU hot for long enough and it protects itself by throttling: it drops its clock speed to stay alive. Performance falls, but the device is still up, so nobody notices until everything's slow.

That's **burnout**. It comes from months of running hot, not one bad night, and the result is a person who's still showing up and still answering tickets, but running at a fraction of their capacity, with less patience and less margin for anything else.

**What this predicts:** you can't fix thermal throttling by commanding the CPU to go faster. You fix the cooling. If someone's burned out, pushing harder or "having a conversation about their attitude" is a command to go faster. The fix is reducing the load.

### Text is a lossy, low-bandwidth link

Face to face, you're getting a lot of channels at once: words, tone of voice, facial expression, posture, timing, and the ability to interrupt and correct in real time. Text strips almost all of that out and sends just the words.

Here's the catch. The receiver doesn't experience the missing information as missing. Their brain fills in the gaps with its own error correction, and under stress, that error correction tends to fill in the worst reading. "Ok." becomes annoyed. "Per my last email" becomes hostile. No emoji becomes cold.

**What this predicts:** the more emotionally loaded the message, the more the medium matters. When a text thread's error rate starts climbing, upgrade the link.

> **Where the analogy breaks:** You can swap a failing PSU in five minutes, and the switch comes back at full strength. People can't be hot-swapped. Recovering from serious sleep debt takes days, and recovering from burnout can take months. There's a sneakier problem too: people are bad at reading their own environmentals. A tired brain is like a failing temperature sensor that keeps reporting normal.

## The theory behind it

### Sleep: the cheapest performance fix there is

The research here is about as clear as psychology gets. Sleep loss degrades attention, working memory, and judgment (Killgore, 2010). It also hits emotional control specifically. In one brain imaging study, people kept awake for about 35 hours showed much stronger amygdala responses to negative images and weaker connections between the amygdala and the prefrontal regions that normally help regulate it (Yoo et al., 2007). In plain terms: tired brains react harder and have less ability to put the brakes on.

At work, that shows up in behavior. Studies of employees have linked short sleep with lower self-control and more unethical behavior on the job (Barnes et al., 2011).

The finding that matters most for troubleshooting is the one about self-assessment. In a sleep restriction study, people limited to six hours a night for two weeks kept getting worse on performance tests, but their own sense of how sleepy they were leveled off after a few days (Van Dongen et al., 2003). They felt about the same while their performance kept sliding. That's the failing sensor. **You cannot trust your own read on how tired you are.** Count the hours instead.

### Hunger

"Hangry" is a real thing, but it's subtler than the memes. In lab studies, hunger seems to make people more likely to interpret ambiguous situations negatively, especially when they're not paying attention to their own body state (MacCormack & Lindquist, 2019). That's 8.1 bleeding into 8.6: the hunger doesn't create anger out of nothing, it tilts the decoder.

> **Evidence check:** You've probably heard about the "hungry judges" study, which found that parole judges granted far fewer favorable rulings right before meal breaks (Danziger et al., 2011). It's a great story and it gets cited constantly. It's also been seriously challenged. Critics pointed out that the order of cases wasn't random, and that harder cases may have been scheduled later in each session (Weinshall-Margel & Shapard, 2011). Use it as a conversation starter, not as evidence. The lab research on hunger and interpretation is more modest and more trustworthy.

### HALT

HALT stands for Hungry, Angry, Lonely, Tired. It comes from addiction recovery communities, where it's used as a quick self-check: before you make a decision you might regret, check whether you're any of those four things. It's a useful checklist, and it maps cleanly onto 8.1 and 8.2. But it's a practical tool, not a research finding. Use it like a pre-flight checklist, not a diagnosis.

### Burnout

Burnout is the most researched form of long-term workplace wear. Christina Maslach's work describes it with three dimensions: **exhaustion**, **cynicism** (a distant, negative attitude toward the job and the people in it), and a reduced sense of **effectiveness** (Maslach & Leiter, 2016). The World Health Organization classifies burnout as an occupational phenomenon resulting from chronic workplace stress that hasn't been successfully managed, not as a medical condition (World Health Organization, 2019).

The cynicism dimension is the one that matters most for conflict. A burned-out person isn't just tired. They've often started decoding everything through a negative filter: every request is an imposition, every question is a criticism. That looks like an 8.6 problem, and it is one, but the root cause sits at 8.1.

### Media richness

Back in the 1980s, Richard Daft and Robert Lengel proposed **media richness theory**: communication channels vary in how much information they can carry (feedback speed, multiple cues, tone, personal focus), and the best channel depends on the message (Daft & Lengel, 1986). Simple, clear messages do fine over lean media. Ambiguous, emotional, or high-stakes messages need rich media.

Later research showed just how lossy text is for tone. In a set of experiments on email, senders consistently overestimated how well their tone (like sarcasm or seriousness) would come across, and receivers were much less accurate than senders expected (Kruger et al., 2005). The senders could hear their own tone in their heads. The receivers couldn't.

Think of it as QoS. You don't send voice over a best-effort, high-loss link and expect it to sound good. Match the traffic class to the link.

## In the packet

At 8.1, a Message becomes a **Signal**: the voice, face, screen, or medium that actually carries it. This is the last step before the wire, and it's where the medium decides which header fields survive. Text strips most of the Type field (tone, the thing that tells the receiver whether this is a joke, a complaint, or an order), so the receiver fills it in. That's why a lean medium is so dangerous for anything with a Directive or a Rule inside it.

The most common cross-layer failure that starts here is a big payload sent over a small link. A Directive with a Rule inside, with all its context, scope, and purpose, gets delivered as a one-line chat at 4:50 on a Friday to someone who's been up since six. It's a large packet hitting the smallest MTU on the path, which is usually one tired person. Chapter 33 covers what happens next: it either gets fragmented into something that loses its meaning, or it silently fails to land.

## Failure symptoms

| Symptom | Likely cause | Network equivalent |
|---|---|---|
| Faults scattered across many layers at once | Sleep loss, hunger, illness | Power supply browning out |
| Short, clipped messages from someone who's usually warm | Fatigue | Reduced voltage, lower signal |
| Cynicism about everything, not just one issue | Burnout | Thermal throttling |
| "I'm fine" from someone who's clearly not | Bad self-assessment | Failing sensor reporting normal |
| A text thread where each reply is longer and hotter | Lean medium, rising error rate | CRC errors climbing on a bad link |
| A message read as hostile when it wasn't meant that way | Missing tone | Lossy link plus aggressive error correction |
| Hard conversations always happening at the worst times | No attention to timing | Maintenance at peak hours |

## Show commands

```
layer8# show environment self
! How many hours did I sleep last night? The last three nights?
! When did I last eat something real?
! How long have I been running hot: today, this week, this quarter?
! Am I hungry, angry, lonely, or tired right now?
```

```
layer8# show environment peer
! What time is it for them, and how long have they been up?
! Have they been on this incident as long as I have?
! Is this person running hot for weeks, not just today?
```

```
layer8# show media-type
! What channel is this conversation on?
! Is the message simple, or is it loaded?
! Is the error rate climbing with each reply?
! Would this go better as a call?
```

## Fixes

### Fix power first

- **Count the hours, don't trust the feeling.** If you've been up 18 hours, you're impaired whether you feel it or not.
- **Don't make relationship decisions on a brown-out.** No hard conversations, no "let's talk about how you handled that," no strongly worded emails when you or the other person is running on fumes. Note the issue and pick it up when everyone has slept.
- **Eat.** It sounds stupid in a technical book. It isn't. Incident bridges are full of people who haven't eaten since breakfast and are decoding every message at their worst.
- **Rotate people off long incidents.** A fresh engineer will make better calls than an exhausted one, even if the exhausted one knows more. (Building that into on-call practice is a Layer 9 fix.)

### Fix the cooling, not the clock speed

If burnout's the issue, the answer is reducing load, not demanding more. For yourself, that might mean saying no, taking real time off, or talking to your manager about workload. For someone on your team, it means taking something off their plate before having any conversation about performance or attitude.

### Upgrade the link

A simple rule: **when a text thread gets two exchanges deep and the replies are getting longer or sharper, stop typing and call.** You'll resolve in five minutes what would have taken a dozen messages and a week of residue.

A few more:

- **Loaded messages go on rich media.** Feedback, bad news, disagreements, and anything you'd be nervous to say out loud belong on a call or face to face.
- **Lean media is fine for simple traffic.** Status updates, facts, links, confirmations.
- **Use a call for meaning and text for the record.** After a hard call, send a short written summary. That gives you the richness of voice and the durability of text.
- **Sometimes downgrade on purpose.** Some people process better in writing, especially those who need time to think before they respond. If a live conversation keeps going badly, offering to continue in writing can help. The point is to choose the medium deliberately.

### Watch timing

Physical layer problems include *when* a message arrives. A message at 9:40 p.m. reads differently than the same message at 10 a.m. If something can wait, schedule it to send in the morning.

### If it doesn't work

Sometimes you can't fix the power. It's your on-call week, the baby is three weeks old, and the meeting can't move. Then the fix is to change what the session is allowed to do.

- **Downgrade the session, not the decision.** "I'm running on four hours of sleep. I can listen now and decide tomorrow." Hold anything hard to reverse until you're back on clean power (one-way doors, 9.5, Chapter 20).
- **If the other person won't upgrade the link,** add a second one. "Text is losing too much here. Two minutes on a call?" If they still want it in chat, write the risky part slowly, and say which parts you're unsure of.
- **If it keeps happening to the same person or team,** you're looking at a capacity problem. Nobody's character caused it. Take it to whoever owns staffing and on-call load (9.1, Chapter 16).

> **Check your own stack:** Before you decide someone is being difficult, run `show environment self`. A lot of "they're being impossible" turns out to be "I haven't eaten since six."

## Scenario

It's hour 19 of a storage outage at Halvorsen Freight. Dispatch is limping along on a workaround, and Marcus Webb has been on the bridge since 3 p.m. yesterday. The fix is ready, and the team is about to fail back to the primary array.

Grace Okafor, the systems team lead, joined the incident that morning after a full night's sleep. She posts in the incident channel, where 30 people can see it:

> "Before we fail back, can someone confirm the rollback plan was tested?"

Marcus replies in about four seconds:

> "It was tested. Like I said at 2 a.m."

Grace reads it twice. To her, rested and on her first coffee, it looks like a public put-down in front of her team and his. She replies formally, "Understood. Please attach the test results to the change record," and from that moment on, everything between them is formal. For the next week, every one of Marcus's change requests gets detailed written questions from Grace. Marcus decides she's obstructing him on purpose.

**The wrong first guess:** Both of them think this is about the other person. Marcus thinks Grace is a process obsessive who doesn't trust him (8.3, 8.7). Grace thinks Marcus is arrogant and dismissive (8.6). If their manager tried to fix it as a values clash about change control, they'd have a long, painful meeting about process that would solve nothing.

**The actual fault:** Start at the bottom.

- **Marcus's environment:** 19 hours awake, two vending machine snacks, and in cut-through mode. His message came from a tired brain forwarding before the check ran.
- **Grace's environment:** rested, and that matters too. She read the message in the full clarity of a fresh morning without the context of the night that produced it.
- **The medium:** a public text channel. No tone. A big audience, which made the sting worse. And the "like I said at 2 a.m." referred to a message Grace had never seen.

Grace's question was a good one. Asking whether a rollback was tested before a fail-back is exactly what a systems lead should do. Marcus's answer was true. Neither message's content was the fault. The fault was at 8.1.

**The fix:** Priya Nair notices the chill a few days later and asks Marcus, privately, what happened. When he explains, she asks one question: "How long had you been up?" He does the math and winces.

Marcus calls Grace. Not a message, a call. It takes three minutes:

"Hey. That message I sent during the fail-back, the 'like I said at 2 a.m.' one. I'd been up for 19 hours and it came out a lot sharper than I meant. Your question was the right question to ask. Sorry it landed like that."

Grace is quiet for a second, then says she'd assumed he was annoyed with her specifically. They talk for a couple more minutes about the outage, and she mentions she'd never seen the 2 a.m. message at all.

**Verification:** Marcus's next change request gets the normal review, one question long. The following month, Grace suggests adding a "people on the bridge more than 12 hours rotate off" line to the incident process. That's a Layer 9 fix, and it came out of an 8.1 fault.

> **Above your pay grade:** Fatigue and hunger are things you can fix with a nap and a sandwich. Some 8.1 problems aren't. Persistent exhaustion that doesn't improve with rest, ongoing sleep problems, health issues, and burnout that's lasted weeks or months belong with a doctor or your Employee Assistance Program. If you're a manager and someone on your team seems to be running on empty for a long time, your job is to reduce their load and point them toward support, not to diagnose what's wrong. See Chapter 2.

## Key takeaways

- 8.1 covers two things: the body (sleep, hunger, stress, burnout) and the medium (the channel the conversation travels over).
- Body state problems look like faults at every layer at once. When symptoms are scattered, check power first.
- You can't trust your own read on how tired you are. Count the hours.
- Burnout is thermal throttling. The fix is reducing load, not demanding more speed.
- Text is a lossy link that strips tone, and receivers fill the gaps with the worst reading. When the error rate climbs, upgrade the link to a call.
