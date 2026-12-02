# 8.4 Transport: The Message That Never Arrived

*Reliable Delivery of Meaning*

"I told them."

"You never told us."

You've heard both sides of this argument, probably in the same week. And the frustrating part is that both people are usually telling the truth. The message was sent. It was in the email, or the channel, or the meeting. It just never arrived, or it arrived in pieces, or it arrived and got read as something else.

Network engineers have a word for "I sent it" that doesn't care whether it arrived. We call it UDP. And we know exactly when it's appropriate, which is never for anything that matters.

Most "communication problems" are transport problems. The message left the sender. Nobody confirmed it arrived intact. That's 8.4.

## What lives at this layer

8.4 is about getting meaning from one head to another reliably. Not getting the words there: getting the meaning there.

- **Listening,** and showing that you heard.
- **Confirming understanding,** both as the sender and the receiver.
- **Repeating** when something didn't land, and doing it in a way that actually helps.
- **Pacing:** how much someone can take in at once, and how fast.
- **Turn-taking:** who's talking, who's listening, and whether those roles are clear.

It's the layer where most everyday friction lives, and the good news is that it's one of the easiest layers to fix. Most 8.4 problems need technique, not a change of heart.

## The networking analogy

TCP has a hard job: deliver a stream of bytes reliably across a network that loses, reorders, and corrupts packets. It solves that with a few simple mechanisms, and every one of them has a human equivalent.

### ACKs are listening signals

TCP doesn't assume anything arrived. The receiver sends acknowledgments, and the sender keeps track of what's been confirmed. Anything that isn't acknowledged in time gets sent again.

In conversation, the ACK is what the listener sends back to show they received the message: a nod, an "okay," a question that shows they followed. Good listeners send frequent, meaningful ACKs. Bad listeners either send none (so the speaker keeps talking, unsure anything landed) or send empty ones ("mm-hmm" while looking at their phone).

### Checksums are paraphrasing

TCP includes a checksum so the receiver can verify the data wasn't corrupted. In conversation, the checksum is **paraphrasing**: the receiver says back what they understood, and the sender compares it to what they meant.

"So you need the firewall rule in by Thursday, but only for the test subnet for now?" That's a checksum. If it matches, great. If it doesn't, you just caught a corrupted segment before anyone acted on it.

**What this predicts:** a lot of conflict is two people acting on different versions of the same conversation. A ten-second checksum at the end of a meeting prevents most of it.

### Retransmits aren't volume

When TCP doesn't get an ACK, it retransmits. But notice what it doesn't do: it doesn't send the same data at a higher rate. TCP treats loss as a sign of congestion and **slows down**. Retransmission timers back off exponentially (Paxson et al., 2011), and congestion control cuts the sending rate.

People do the opposite. When a message isn't landing, we repeat it louder, longer, and more often. That's not a retransmit. That's congestion collapse: more traffic into a link that's already dropping it.

**What this predicts:** when someone isn't getting it, send less, more slowly. And change the encoding. If the explanation didn't work the first time, the same explanation louder won't either. Try a diagram, an example, or a different starting point.

### Windowing is cognitive load

TCP's receiver advertises a **window**: how much data it can accept before it needs to process what it already has. If the buffer's full, it advertises a **zero window**, and the sender has to stop and wait, sending only small probes to check when there's room again.

People have a receive window too, and it's smaller than most senders think. Working memory can hold only a few chunks of information at once (Cowan, 2001), and as we saw at 8.2, stress shrinks it further. When you dump a 14-point plan on someone mid-incident, most of it falls on the floor. They advertised a zero window. You didn't notice.

**What this predicts:** watch for zero-window signals (glazed eyes, "sorry, can you say that again?", a reply that only addresses your first point) and stop sending. Probe instead: "Is now a good time, or should I send this later?"

### Slow start

A new TCP connection doesn't open at full speed. It starts with a small congestion window and grows it as ACKs come back. Only when the path proves it can handle more does the sender ramp up.

That's the right way to deliver hard news, and the right way to start a new working relationship. Don't open with everything. Start small, check that it landed, and build.

### Duplex mismatch

When one end of a link runs full duplex and the other runs half duplex, the link comes up. Lights are green. But performance falls apart. The half-duplex side sees collisions and backs off, and the full-duplex side keeps talking and records errors. Everything's technically "working," and almost nothing's getting through.

You've been in this meeting. Two people talking at the same time, both convinced they're being interrupted, neither receiving anything. The meeting is "up." Nothing's crossing it.

**What this predicts:** agree on turn-taking. Someone has the floor, someone listens, and the roles switch on purpose.

### UDP vs TCP

UDP is fire and forget. No ACKs, no retransmits, no guarantee. It's perfect for traffic where an occasional loss doesn't matter.

"I posted it in the channel" is UDP multicast. Fine for "the coffee machine is fixed." Not fine for "the on-call rules have changed." If it matters, use TCP: ask for confirmation.

> **Where the analogy breaks:** TCP never acknowledges data it didn't receive. People do it constantly. They nod, say "got it," and walk away with a completely different understanding. A human ACK only means "I heard sounds," not "I understood," which is why the checksum (paraphrasing) matters more in conversation than it does in TCP. Also, TCP has sequence numbers, so the receiver knows when a segment is missing. People don't. You can't tell what you didn't hear.

## The theory behind it

### Active listening

The term **active listening** comes from Carl Rogers and Richard Farson, who described it in the 1950s as a way of listening that tries to grasp the speaker's full meaning, including the feelings behind the words, and to reflect it back (Rogers & Farson, 1957). It's been taught and rebranded many times since, but the core is unchanged: listen to understand, not to reply, and show what you understood.

It has measurable effects on the speaker, not just the listener. In experiments where people talked with either a good listener or a distracted one, people with good listeners felt less anxious and defensive, and they expressed more nuanced, less one-sided views of the topic they were discussing (Itzchakov et al., 2017). Being listened to properly makes people less entrenched. That makes listening one of the most effective conflict tools there is, and it costs nothing.

### Working memory and cognitive load

Older pop-science says working memory holds "seven plus or minus two" items. Later research suggests the real number is closer to about four meaningful chunks (Cowan, 2001). Cognitive load research shows that when you overload that capacity, learning and understanding fall apart (Sweller, 1988).

In practice: if your message has more than three or four key points, the receiver will lose some of them, and you won't get to choose which ones.

### Why experts are the worst senders

Two related effects explain why the people who understand something best often explain it worst.

The **illusion of transparency** is our tendency to overestimate how clearly our internal states and intentions come through to others (Gilovich et al., 1998). You know what you meant, so it feels obvious.

The **curse of knowledge** is the difficulty of imagining what it's like not to know something once you do (Camerer et al., 1989). You can't easily unknow the context, so you leave it out.

There's a famous demonstration of this from Elizabeth Newton's doctoral research at Stanford: people tapped out the rhythm of well-known songs and predicted how often listeners would recognize them. Tappers expected listeners to get about half. Listeners got only a handful. The tappers could hear the melody in their heads. The listeners heard only knocking (Newton, 1990; popularized by Heath & Heath, 2007).

For IT people, this is a big deal. We carry a lot of context. When we explain something to a non-specialist, or to a specialist from a different area, we skip steps that feel obvious and are anything but.

> **Evidence check:** Active listening's effects are well supported. Working memory limits and cognitive load are strong findings. The illusion of transparency and curse of knowledge are well established. The tapping study is real, but it's an unpublished dissertation, and retellings disagree on the exact counts, so I've left the numbers out. The gap between "about half" and "a handful" is the point.

## In the packet

At 8.4, a Message becomes an **Utterance**: the chunk that's actually said or written, and whether anyone acknowledges it. This is where the **Checksum** field lives. Paraphrasing back is a checksum, and the important question is whether it's hop-by-hop or end-to-end. "Got it" from the person you told is a hop-by-hop check. It says nothing about whether what you told them matches what the original sender meant.

The most common cross-layer failure that starts here is path MTU. A Rule-sized change, with its scope, exceptions, and purpose, gets pushed down a path that ends at one person's receive window. The smallest MTU on that path is almost always at Layer 8, and when the "this is too much at once" signal can't make it back up, large changes just vanish. Chapter 33 covers that black hole.

## Failure symptoms

| Symptom | Likely cause | Network equivalent |
|---|---|---|
| "I told you" vs "you never told me" | No confirmation of receipt | UDP where TCP was needed |
| Two people act on different versions of the same meeting | No paraphrase check | Corrupted segment, no checksum |
| Repeating yourself louder and louder | Message not landing | Congestion collapse |
| Reply only addresses your first point | Receiver overloaded | Zero window, rest of the data dropped |
| Both people talking, neither listening | No turn-taking | Duplex mismatch |
| "Got it" followed by the wrong action | Empty acknowledgment | ACK without delivery |
| Expert's explanation leaves everyone more confused | Curse of knowledge | Sender assumes receiver has state it doesn't |

## Show commands

```
layer8# ping <person>
! A quick, low-stakes check: did my last message land?
! "Hey, did that make sense, or should I explain it differently?"
```

```
layer8# show tcp window <person>
! How much can they take in right now?
! Are they in the middle of something else?
! How many points am I about to send? Can I cut it to three?
```

```
layer8# show retransmits
! Have I said this more than twice?
! Did I change how I said it, or just say it louder?
! Did I ever confirm what they actually heard?
```

## Fixes

### As the sender

- **Lead with the point.** Put the bottom line first, then the details. If the receiver's window closes halfway through, they'll still have the most important part.
- **Three points, max.** If you have more, prioritize, or split it into more than one message.
- **Ask for a checksum, and own the burden.** "Can you repeat that back?" sounds like a test. "I want to make sure I explained that clearly. What are you taking away from it?" puts the burden on your explanation, where it belongs.
- **Use TCP for anything that matters.** If it affects what someone needs to do, get explicit confirmation. A thumbs-up reaction is an ACK. Silence isn't.
- **When it doesn't land, change the encoding.** A diagram, an example, a different starting point. Not the same thing louder.
- **Use slow start for hard news.** Lead with the headline, check how it landed, then add detail as the person can take it.

### As the receiver

- **Send real ACKs.** Ask a question, summarize what you heard, react to the content. Show the sender it arrived.
- **Run the checksum yourself.** "Let me make sure I've got this: you need X by Thursday, and Y can wait?" It catches errors and makes the other person feel heard at the same time.
- **Advertise your window honestly.** "I've got about five minutes of brain left today. Can we pick this up tomorrow?" is a zero-window advertisement, and it's far better than nodding through a conversation you won't remember.
- **Listen to understand, not to reply.** If you're composing your response while they're still talking, you're not receiving. You're buffering your own transmit queue.

### For the conversation

- **Fix duplex mismatches.** If you're both talking at once, stop and hand over the floor. "Go ahead, I'll listen, then I want two minutes."
- **Close the loop in writing.** After an important conversation, send a short summary: what was decided, who's doing what, by when. It's the final ACK.

### If it doesn't work

You paraphrased, they said "yes, exactly," and they still built something else. Or you've asked twice and got no reply.

- **Change the transport, not the volume.** If speech isn't landing, write it. If writing isn't landing, draw it. Saying the same thing louder is congestion collapse.
- **Ask for their checksum instead of resending yours.** "Before we hang up, what's your version of what we agreed?" A mismatch now costs one minute. Finding it next week costs the work.
- **If you get no ACK, set a timeout with a default.** "If I don't hear back by Thursday noon, I'll go ahead with option B." That's a retransmit timer with defined behavior, and it keeps silence from blocking you. Pick a default you'd be comfortable defending.
- **If one channel keeps dropping things,** like a shared inbox nobody watches or a chat nobody reads, it's a channel problem. Take it to whoever owns the channel (9.4, Chapter 19).

> **Check your own stack:** Next time you're about to say "I already told them," ask yourself whether you told them over UDP or TCP.

## Scenario

Dana Kowalski has spent two weeks redesigning Halvorsen's on-call rotation. The old one burned people out, and the new one adds a secondary on-call engineer to share the load. She's proud of it.

At 4:30 on a Friday, she posts the details in the team channel: a single message with 14 bullet points covering primary and secondary duties, response times, swap rules, escalation paths, and compensation. It starts Monday. She gets six thumbs-up reactions and heads home.

The first weekend, a storage alert fires at 2:10 a.m. on Saturday. The primary, a newer engineer, is on a flight with no Wi-Fi. The page escalates to Marcus Webb, the secondary. Marcus sees it, figures the primary will handle it (in his last job, the secondary was only a backup for escalations), and goes back to sleep. Nobody responds for 40 minutes. Dispatch is degraded the whole time.

Monday morning, Dana is furious. Marcus is defensive. "I was the secondary. Nobody said I had to take the first page if the primary didn't answer."

"It's in the message," Dana says. "Bullet nine."

**The wrong first guess:** Dana's first read is that Marcus didn't care enough to read the message (an 8.3 or 8.7 problem: he's not committed). Marcus's first read is that Dana's blaming him for her unclear rules (8.6: he hears an accusation). Either framing leads to an argument about who's at fault.

**The actual fault:** Walk 8.4 from end to end.

- **UDP multicast.** The message went to a channel. Six thumbs-up reactions confirmed that six people saw it. Not that they read it, and definitely not that they understood bullet nine.
- **Window overflow.** Fourteen points, at 4:30 on a Friday, when everyone's receive window is close to zero. Most of the team remembered the first three bullets and the part about compensation.
- **Curse of knowledge.** Dana had spent two weeks on the design. To her, "secondary responds within 15 minutes if primary doesn't acknowledge" was obvious. To Marcus, "secondary" already had a meaning from his last job, and nothing in the message overrode it.
- **No checksum.** Nobody ever said back what they'd do if paged.

Nobody was careless. The protocol was wrong.

**The fix:** Dana takes a breath and starts with her own end. At Monday's standup she says: "The weekend miss was on my message, not on anyone's commitment. It was too long and nobody had a chance to ask questions. Let's fix that."

She runs a 15-minute walkthrough on a call. She cuts the 14 bullets down to the three that matter most:

1. Primary takes the page.
2. If primary doesn't acknowledge in 15 minutes, secondary owns it, fully.
3. Swaps go in the calendar, not in chat.

Then she runs a checksum, framed as testing the rules rather than the people: "Let's try it. Marcus, it's 2 a.m., you're secondary, and the page escalates to you. What do you do?" Marcus answers. Two other engineers answer different scenarios. One answer reveals a second ambiguity (what if the primary acknowledges but then goes silent?), and they fix that rule too.

Dana turns the result into a one-page runbook and asks everyone to confirm, individually, that they've read it.

**Verification:** Two weekends later, a page escalates to the secondary at 3 a.m. She acknowledges in four minutes. Marcus and Dana never have to talk about bullet nine again.

## Key takeaways

- Most communication problems are transport problems: the message was sent, but nobody confirmed it arrived intact.
- Listening is ACKs. Paraphrasing is the checksum. Use both, especially for anything that matters.
- When a message isn't landing, send less, more slowly, and in a different form. Repeating louder is congestion, not retransmission.
- People have small receive windows, and stress makes them smaller. Lead with the point and cap it at three.
- "I posted it in the channel" is UDP. If it matters, get a real ACK.
