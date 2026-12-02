# 8.6 Presentation: The Meaning That Mutated

*Encoding, Decoding, and Bias*

Your manager sends you a message at 4:45 p.m.: "Can you call me when you get a sec?"

Seven words. No punctuation problems, no hostile phrasing. And yet, if you're like most people, your stomach drops. You start reviewing everything you've done this week. Was it the change last Tuesday? The email to the vendor? By the time you dial, you've built a complete theory of what you did wrong.

Then she answers and asks if you can cover a training session next month.

The message didn't change. The bytes were the same the whole time. What changed was the decoder: your history, your mood, the time of day, and the part of your brain that's always running threat detection. You decoded seven neutral words as an incident.

That's 8.6. Same input, different output, depending on who's reading it.

## What lives at this layer

8.6 is where messages get interpreted. Everything below it is about getting a message to someone intact. This layer is about what they think it means once it arrives.

- **Encoding:** how the sender packs meaning into words, tone, and timing.
- **Decoding:** how the receiver unpacks it, using their own experience, assumptions, and mood.
- **Bias:** the systematic ways decoding goes wrong, especially about other people's motives.
- **Perspective:** the deep belief that the way you see a situation is just how it is.

The device profile matters a lot here. People higher in Openness tend to entertain more possible readings. Culture (Layer 10) sets a lot of the default character sets. And 8.1 and 8.2 tilt the decoder hard: tired, hungry, or stressed people decode more things as threats.

## The networking analogy

### Character set mismatch

Take the word "café" encoded in UTF-8 and decode it as Windows-1252. You get "cafÃ©". Every byte arrived perfectly. No packet loss, no corruption, checksums all pass. The receiver just used a different character set to interpret the bytes, and the result is garbage.

This is the single most useful idea at this layer. **A message can arrive perfectly intact and still be decoded wrong.** And just like mojibake, the person who decoded it usually blames the sender: "Why did they send me this garbage?"

**What this predicts:** when a message looks hostile, garbled, or absurd, check the decoder before you blame the encoder. And when you're sending something that could be read more than one way, declare your encoding, the way an HTTP response declares its charset in the Content-Type header. "Asking literally, no subtext: is the report done?" tells the receiver which character set to use.

### Four header fields

Friedemann Schulz von Thun, a German communication psychologist, described every message as carrying four things at once. His book has never been translated into English, but the model, sometimes called the "four ears," is widely taught in German-speaking workplaces (Schulz von Thun, 1981):

| Field | What it carries | Example: "The build server's down again." |
|---|---|---|
| Factual content | The information | The server isn't running. |
| Self-revelation | Something about the sender | I'm frustrated. |
| Relationship | What the sender thinks of the receiver | You should have fixed this already. |
| Appeal | What the sender wants done | Please look at it. |

Think of these as four header fields on every message. The sender may only mean to fill in one or two. The receiver decodes all four anyway, and different people listen hardest to different fields.

Under stress, most people decode the **relationship** field loudest. "The build server's down again" was meant as a fact, and it gets received as "you're incompetent."

**What this predicts:** when a message lands badly, ask which field you decoded. Often the sender filled in the factual field and you read a relationship field they left blank.

### NAT translations

NAT rewrites addresses in transit. The packet leaves with one source address and arrives with another. It works, but the receiver never sees what the sender actually sent.

Messages get NATed all the time. Grace says "I'm worried the design won't scale past the second site." By the time it's reached you through two people, it's "Grace says your design won't work." Every hop rewrote it slightly, and the version you got is much harsher than the original.

You also NAT messages yourself, inside your own head. You hear the words and immediately translate them into what you think they mean, and then you remember the translation, not the original.

**What this predicts:** check the translation table. What was actually said, word for word, versus what you've translated it into?

### IDS false positives

An intrusion detection system matches traffic against signatures. When the signatures are tuned too aggressively, it flags normal traffic as an attack. And after a real incident, the usual reaction is to tighten every signature, which floods the console with false positives.

People's threat detection works the same way. If you've been burned before, by a manager who used "can you call me" as the opening for bad news, your signature for that phrase is now very sensitive. Everything that pattern-matches gets flagged as hostile, including all the times it's completely benign.

**What this predicts:** a strong reaction doesn't prove a real threat. It proves a signature matched. Verify before you block.

> **Where the analogy breaks:** Character sets are documented. There's an RFC for UTF-8, and you can look up exactly how every byte should be decoded. There's no RFC for meaning. Two people can both be "decoding correctly" by their own standards and still disagree. And unlike a decoder, you can't easily swap yours out. You can only notice that it's yours, not the standard.

## The theory behind it

### The fundamental attribution error

The most important bias at this layer has a grand name. The **fundamental attribution error** is our tendency to explain other people's behavior by their character while underweighting the situation they're in (Ross, 1977).

When someone else misses a deadline, we tend to think "they're unreliable." When we miss one, we think "it was a crazy week." Same event, different explanation, depending on whose it is.

In conflict, this does enormous damage. It turns every fault into a character flaw. "He didn't reply" becomes "he doesn't respect me," when the situation (he's in back-to-back meetings, his kid is sick, he didn't see it) would explain it just as well.

> **Evidence check:** The fundamental attribution error is one of the best-known findings in social psychology. A related idea, that people explain *their own* behavior situationally and *others'* dispositionally (the "actor-observer asymmetry"), turned out to be much weaker than once believed when it was tested across many studies (Malle, 2006). The safest version of the claim is the core one: when you explain someone else's behavior, you probably underweight their situation.

### Naive realism: my decoder is the reference implementation

Lee Ross and Andrew Ward described **naive realism**: the belief that we see the world as it actually is, objectively (Ross & Ward, 1996). The catch is what follows from that belief. If I see things as they are, then anyone who sees them differently must be uninformed, irrational, or biased.

It's like believing your own decoder is the reference implementation and everyone else's is buggy. And everyone believes that about their own decoder.

A classic study shows how deep this runs. After a rough 1951 football game between Princeton and Dartmouth, researchers showed students from both schools the same film. They saw different games. Princeton students counted far more Dartmouth infractions than Dartmouth students did (Hastorf & Cantril, 1954). Same film. Different decoders.

### More decoder bugs

A few more biases show up constantly in IT conflict:

- **False consensus:** overestimating how many people share your views or would make your choices (Ross et al., 1977). "Everyone knows you don't make changes on Fridays." Not everyone does.
- **Bias blind spot:** seeing bias in others much more readily than in yourself (Pronin et al., 2002). You've probably already thought of several coworkers who do the things in this chapter.
- **Fast and slow thinking:** Daniel Kahneman's work describes a fast, automatic mode of thinking that does most of our interpretation, and a slower, effortful mode we use less than we think (Kahneman, 2011). Decoding happens in the fast mode. Catching your own decoding errors takes the slow one, and the slow mode is exactly what stress and fatigue knock out.

### Noise

Shannon and Weaver's model of communication included a **noise** source between sender and receiver (Shannon & Weaver, 1949). In their model, noise is physical interference. At 8.6, the noise is mostly inside the receiver: assumptions, history, mood. And unlike line noise, it doesn't look like noise from the inside. It looks like what the message obviously meant.

## In the packet

At 8.6, a Message picks up a **Reading**: how the sender encodes it and how the receiver decodes it. In header terms, this is the **Type** field, and it's where implicit coercion happens: a neutral fact silently cast to "criticism" on the way in (Chapter 6).

Reading has two relatives higher up the stack. An organization decodes things through its culture, the **House reading** at 9.6 (Chapter 21). A profession, industry, or country decodes rules through its **Prevailing reading** at 10.6 (Chapter 29). The most common cross-layer failure that starts here is a mismatch between them. A Rule gets a cautious prevailing reading, the org's house reading widens it, and by the time it reaches you, your own reading turns the widened version into an accusation. Chapter 31 follows a PDU down the stack and shows where each reading gets added.

## Failure symptoms

| Symptom | Likely cause | Network equivalent |
|---|---|---|
| A neutral message triggers a strong reaction | Sensitive threat signature | IDS false positive |
| "What's that supposed to mean?" | Decoding the relationship field | Reading a header the sender left blank |
| Someone else's mistake explained by their character | Fundamental attribution error | Blaming the far end without checking the path |
| The secondhand version is much worse than the original | Translation across hops | NAT rewriting the source |
| "Anyone reasonable would see it my way" | Naive realism | Treating your decoder as the reference |
| Both sides sure the other is being unreasonable | Two decoders, both "correct" | Charset mismatch on both ends |
| "Everyone knows that" | False consensus | Assuming the far end shares your config |

## Show commands

```
layer8# show ip nat translations
! What were the exact words? Not my summary, the words.
! What did I translate them into?
! Did this reach me directly, or through someone else?
```

```
layer8# debug decode <message>
! Which of the four fields did I react to: fact, self-revelation, relationship, or appeal?
! What are three other things this message could mean?
! If I'd sent this exact message, what would I have meant?
```

```
layer8# show alerts false-positive
! Does this match a signature from a past bad experience?
! What situation might the sender be in that would explain this?
! Am I explaining their behavior with their character and mine with my situation?
```

## Fixes

### Check the decoder before blaming the encoder

When a message lands badly, pause and ask: is this what they sent, or what I decoded? Most of the time you won't know yet, which is exactly the point. Not knowing is the honest starting position.

### Generate alternatives

Make yourself come up with three possible meanings before you react. "Can you call me when you get a sec?" could mean trouble. It could also mean a quick question, a new project, or that typing is annoying her. Just producing alternatives loosens the grip of the first decode.

### Ask about the encoding

The most direct fix is to ask the sender what they meant, without accusation. "When you said it won't work, did you mean the approach, or something specific I can fix?" That's a request for the charset. Most people answer it gladly, because most people didn't mean the worst version.

### Declare your own encoding

When you send something that could be read more than one way, add the Content-Type header. A few words do it:

- "Genuine question, not a criticism: why are we using the old VLAN?"
- "No rush on this."
- "Factual note: the license expires Friday."

It feels unnecessary when you write it, because you already know what you mean. That's the illusion of transparency from 8.4. The receiver doesn't.

### Flip the attribution

When you catch yourself explaining someone's behavior with their character, ask what situation would make you do the same thing. "What would have to be going on for me to send a one-line reply like that?" Usually the answer comes quickly: busy, rushed, on a phone, between meetings.

### Go to the source

If you heard it secondhand, go get the original. Ask the person directly, or read the actual message. NAT is lossy.

### If it doesn't work

You've explained what you meant, and they still read it the bad way. Or you've tried to generate alternatives, and you still read them the bad way.

- **Restate once, and own the encoding.** "That's not what I meant, and I can see how it read that way. What I meant was this." Then stop. Arguing about the decoding sends more traffic through the same broken decoder.
- **Let the pattern do the work.** Once a reading is stored at 8.3, one explanation won't overwrite it. A run of messages that decode cleanly will (Chapter 10).
- **If it's your decoder that won't budge,** get a second parser: ask someone with no stake to read the message cold and tell you what it says.
- **If the gap follows a team, profession, or country,** it's a house reading, not a personal flaw (9.6, Chapter 21). Name the difference out loud, then agree on one written definition for the words that keep misfiring.

> **Check your own stack:** Who on your team do you most often decode badly? Pick one recent message from them and run `debug decode` on it. Write down three alternative readings. If you couldn't come up with any, your signature for that person may be tuned too tight.

## Scenario

Sam Ortiz has been at Halvorsen for six months, and he's proud of something. He's written a PowerShell script that automates the password expiry reminder emails the helpdesk used to send by hand. It'll save the team a couple of hours a week. Tomás encourages him to submit it to the systems team for review, so it can run on a scheduled task server.

Grace Okafor reviews it the next morning. Her entire comment is:

> "This won't work."

Sam reads it four times. He decodes it as: *You're a helpdesk tech, you shouldn't be writing scripts, and this was a waste of my time.* He closes the ticket himself, deletes the script from the shared drive, and tells Tomás it "wasn't really needed anyway."

**The wrong first guess:** If Sam tells the story to the rest of the helpdesk, they'll hear that Grace is dismissive and cold to junior people (a character judgment). If someone tells Grace that Sam got upset, she might conclude he's too sensitive for IT (another one). Both are fundamental attribution errors, and both would get written into the 8.3 routing tables on each side.

**The actual fault:** Tomás notices the deleted script and asks Sam what happened. Sam shows him the comment. Tomás has worked with Grace for five years and decodes her very differently, so he walks Sam through it.

- **`show ip nat translations`:** The words were "This won't work." That's it. Sam had translated them into a statement about his competence, his role, and his worth. None of that was in the message.
- **`debug decode`:** Which field did Sam react to? Relationship, entirely. Which field did Grace probably fill in? Factual. Tomás asks for three alternative readings. Sam manages two: "Maybe something specific is broken" and "Maybe she was in a hurry."
- **`show alerts false-positive`:** Sam admits he's been nervous since starting that the "real" IT people think the helpdesk is beneath them. That's a sensitive signature, and Grace's message matched it.
- **The other end:** Grace reviews about 30 change requests a day. Her encoding is literal and short, and her team is used to it. She's not trying to be warm or cold. She's describing the code.

**The fix:** Tomás suggests Sam ask about the encoding. Sam reopens the ticket and writes:

> "Thanks for looking at this. When you say it won't work, is it something in the script I can fix?"

Grace replies within the hour:

> "Yes. It uses the ActiveDirectory module, which isn't installed on the task server. Either we install RSAT there or you rewrite it to use the API. Honestly the API is better. Nice idea, by the way. We've wanted this for ages."

Sam rewrites it to use the API. It runs in production two weeks later.

There's a second fix, on Grace's end. When Tomás mentions (with Sam's permission) how close the script came to being deleted, Grace is surprised. She hadn't thought about how her comments read to someone outside her team. She starts adding one line of context to reviews for people from other teams: what's wrong, and whether it's fixable. It's a Content-Type header, and it costs her ten seconds a review.

**Verification:** Sam submits two more scripts that year. Neither one gets deleted.

## Key takeaways

- A message can arrive intact and still be decoded wrong. Check the decoder before you blame the encoder.
- Every message carries four fields: fact, self-revelation, relationship, and appeal. Under stress, people decode the relationship field loudest, even when the sender left it blank.
- We explain other people's behavior with their character and underweight their situation. Flip the attribution: what situation would make you do the same thing?
- Everyone thinks their own decoder is the reference implementation. It isn't, and neither is theirs.
- When it matters, declare your encoding, and when you're unsure, ask about theirs.
