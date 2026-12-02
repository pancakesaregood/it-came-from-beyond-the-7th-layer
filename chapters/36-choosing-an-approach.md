# Choose Your Weapon

*Choosing an Approach*

Every network troubleshooting course teaches the same three core approaches, and every experienced engineer has a favorite. Some always start at Layer 1: check the cable, check the lights, work up. Some start at the application: what's the error, work down. Some start in the middle with a ping and go whichever way the result points.

None of them is always right. The skill is choosing the one that fits the symptoms. The same is true above Layer 7, with one addition: when a problem crosses layers, there's a fourth approach, and it's the one this book has been building toward. Decapsulation.

## Bottom-up

**In networking:** start at Layer 1 and work up.

**Above Layer 7:** start at the .1 sublayer of whichever layer you suspect. At Layer 8, that's body state and medium: is anyone exhausted, hungry, or arguing over chat? At Layer 9, it's capacity: does the team actually have the people and time? At Layer 10, it's applicability: does this rule even apply to this data in this jurisdiction?

**When to use it:** symptoms are vague or scattered ("everything's tense lately"), several things seem wrong at once, it's during or right after an incident, or you don't have much information yet. Bottom-up checks the cheap, common causes first, and in my experience a lot of friction lives at the .1 and .2 sublayers. Its weakness is speed: if the problem really is a values conflict at 8.7, you'll spend a while confirming everyone slept.

## Top-down

**In networking:** start at the application and work down.

**Above Layer 7:** start at the .7 sublayer. What does each person want (8.7)? What is each team actually measured on (9.7)? What is the rule trying to protect (10.7)?

**When to use it:** the conflict is clearly about a specific goal, decision, or resource, the people involved are calm, and the relationship is basically healthy. It's the fastest route when the problem is substantive. Its weakness is the reverse of bottom-up's: if a lower layer is broken, you'll try to negotiate interests with someone too flooded, distrustful, or overloaded to engage, and conclude the conflict is about values when it isn't.

## Divide and conquer

**In networking:** start in the middle, usually with a ping at Layer 3, and go up or down from the result.

**Above Layer 7:** start at the .4 or .5 sublayer and ask one question: **can we have a working conversation, or a working process, about this at all?**

- If yes (messages are landing, the session holds, the process runs), the lower sublayers are good enough. Go up, to interpretation and purpose.
- If no (every attempt to talk goes sideways, or requests vanish into the process), go down.

**When to use it:** you're not sure, and you want to halve the search space quickly. Read the result honestly, though. A conversation that seems to work because one person is accommodating isn't actually a working session.

## Two quick tests from the same kit

**Spot the differences.** When one device works and a nearly identical one doesn't, compare them line by line. Above Layer 7: compare the troubled connection with a healthy one. Dana routes work around Tomás. Does she route around the other team leads too? If she doesn't, look at what's different about Tomás's team. If she does, it probably isn't about Tomás.

**Move the problem.** Swap a suspect cable to a known-good port. If the fault moves with the cable, the cable's bad. That's the swap test from Chapter 15: does the problem follow the person, or stay with the role? If it stays with the role, it's Layer 9.

## Decapsulation: the cross-layer approach

The three classic approaches all assume the problem lives inside one stack. When a conflict crosses layers, there's a fourth: **unwrap the PDU, outermost header first, and see which layer's header is wrong.** That's steps 5 and 6 of the method in Chapter 35.

A receiving host strips headers in order. Each layer reads only its own header, and a layer can drop the whole thing on its header alone: if the Ethernet frame fails its check, the IP packet inside never gets read, even if it was perfect. People do the same. They react to the outer header (tone, timing, history) and drop the Message before the payload is ever read.

### Stripping the Layer 8 header

Nadia Rahman opens her email at 7:50 on a Wednesday and finds this from Owen Tremblay at Kestrel Ridge: "Nadia, this is the third time I'm asking. We need Halvorsen's access log export format confirmed by Friday, or I'll have to escalate this to our privacy office."

Her first reaction is physical: a jolt, heat in the face. Her second is a draft reply that starts "With respect." She doesn't send it. She decapsulates instead, using the Layer 8 sublayers in receive order:

- **8.1 and 8.2: check your own link first.** She names the reaction: "I feel accused." (Chapter 9.)
- **8.3: note the relationship, then set it aside.** They have a decent working relationship, and his tone doesn't match it. That mismatch is information.
- **8.4: find the actual utterance.** Strip the adjectives: "Confirm the access log export format by Friday."
- **8.5: what session is this part of?** She finds one earlier request, six weeks ago, which she answered "will confirm shortly," and then didn't. There's no second one.
- **8.6 and 8.7: generate readings, and find the interest.** "Owen's hostile" is one reading. "Owen's under pressure from his own privacy office" is another. What he needs is a confirmed format by a date that matters to him.

Then she checks two header fields. **Via:** she replies, owning the delay and asking whether there was a second request she missed. There was. It went to Halvorsen's general support inbox, a black hole nobody routed to her, and Friday matters because Kestrel Ridge's privacy office asked Owen for it. **Type:** run `decode-as` on "or I'll have to escalate." Read as information, it's a fact about his deadline, not a threat. She confirms the format by Thursday, and gets the support inbox fixed.

### Stripping the Layer 9 header

Grace Okafor has a Directive that arrived cleanly: "All new server builds must use the hardened base image, with disk encryption enabled and USB storage disabled. Exceptions require CISO approval." Her problem is that six new lab-integration servers need the instrument vendor's license dongle, which is USB.

She could ask the CISO for an exception. First she decapsulates further: **is there a Rule inside, and what's it protecting?** Kenji, who owns the standard, pulls the trace. Disk encryption implements contract requirements to protect patient information. That payload is a Rule, with external owners. The USB control is Kenji's own decision, made after a malware incident, with no Layer 10 source. So the Directive is carrying two payloads with different inner headers.

For each, Grace keeps going to the purpose. Disk encryption protects patient data if hardware is stolen, and that applies fully, so no change. The USB control is there to stop removable storage bringing in malware or carrying data out. A license dongle isn't removable storage. She proposes blocking USB mass storage as intended and allowing the one dongle by device ID. Kenji agrees in a day. If she'd stopped at the Directive, she'd have asked for an exception to everything, encryption included. If she'd stopped at "there's a Rule in here," she'd have treated the USB control as untouchable.

### Payload or header?

Decapsulation leads to the question that settles many cross-layer arguments: **is this conflict about the payload, or about a header?** If people agree about the payload once they see it, and the fight was over tone, source, priority, or scope added at one hop, then fixing the header ends it. If they really do disagree about the payload, it's a real disagreement, and it gets solved at the layer where the payload lives. And if solving the stated payload wouldn't end it, look for a tunnel (Chapter 34).

## Choosing

| If you see... | Start with | Because |
|---|---|---|
| Vague tension, lots of small problems | Bottom-up | Scattered symptoms usually mean a low-layer cause |
| It's during or after a long incident | Bottom-up | 8.1 and 8.2 are likely involved |
| A clear disagreement about a decision, in a healthy relationship | Top-down | The substance is the likely fault |
| You honestly don't know | Divide and conquer | One test halves the search |
| A sharp Message, a Directive "from above," or "compliance says" | Decapsulation | The fault may be a header, not the payload |
| It happens with everyone in a role | The swap test | Probably Layer 9 |

## The most common wrong-layer fixes

Each of these is a real fix aimed at the wrong place:

- **Arguing values with someone who hasn't slept** (8.1 treated as 8.7).
- **Explaining your reasoning to someone who's flooded** (8.2 treated as 8.4).
- **Rewording the email to someone who doesn't trust you** (8.3 treated as 8.4).
- **Treating a misread message as a values conflict** (8.6 treated as 8.7).
- **Coaching two people who are each following opposite incentives** (Layer 9 treated as Layer 8).
- **Arguing with an engineer about a scope that was widened two hops upstream** (Layer 9 treated as Layer 8).
- **Asking for an exception to a "regulation" that's really an internal standard** (Layer 9 treated as Layer 10).

## One conflict, three approaches

Back to Tomás and Dana.

**Bottom-up:** Dana's been online late most nights for two months (8.1). Her direct assignments are short and urgent, maybe anxious (8.2). Their trust route looks healthy (8.3). Tomás has never told her the assignments cause conflicts (8.4), and they've never actually talked about it (8.5). That finds two real faults, but not *why* it started two months ago.

**Top-down:** what does Dana want when she assigns work directly? Speed, on urgent tickets. Maybe she sees going through Tomás as a delay, not a slight. That gets to the right question, "why does she suddenly need more speed?", but Tomás can't answer it from where he sits.

**Divide and conquer, plus the quick tests:** Tomás and Dana can have a working conversation; their one-on-ones are fine. So go up. Spot the differences: Tomás asks the other team leads, and Dana's been going direct to their teams too. Move the problem: it started two months ago and spans teams. That points above Layer 8.

Divide and conquer gets furthest fastest, and Tomás now has a layer hypothesis: **something changed for Dana about two months ago, probably a Directive from above, that made speed on urgent tickets matter much more, and she doesn't know what her workaround is costing.** That's an 8.7 interest driven by a Layer 9 change, plus an 8.4 delivery gap. He hasn't tested it yet. That takes a traceroute.

> **Where the analogy breaks:** Network layers are independent enough to test one at a time. People's layers aren't. Asking someone about their interests (8.7) can make them feel heard (8.4) and change how they see you (8.3) all at once. That's mostly good news, since well-run troubleshooting tends to improve several layers together, but your test results won't be as clean as a ping. And unlike a NIC, people can't just discard an outer header once it's read. Sometimes the tone is the payload, and needs its own answer.

## Show commands

```
stack# show pdu detail <thing>
! What did this look like at each sublayer?
! Which header is causing the trouble: tone, source, priority, scope?
```

```
stack# decap <pdu>
! Strip the outer header. What's the Directive inside?
! Strip that. Is there a Rule inside, or several payloads with different sources?
! What's the innermost purpose, and does everyone actually agree with it?
```

## Key takeaways

- Bottom-up fits vague or scattered symptoms and anything during or after an incident. Top-down fits clear disagreements in healthy relationships. Divide and conquer fits when you're not sure.
- When a problem crosses layers, decapsulate: strip the outer header first, then find out whether there's a Rule inside, then find its purpose.
- Ask whether the conflict is about the payload or a header. In my experience, most cross-layer fights turn out to be about headers.
- The most common mistake is a real fix at the wrong layer.
