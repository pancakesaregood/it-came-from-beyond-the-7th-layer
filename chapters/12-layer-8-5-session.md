# 8.5 Session: The Conversation Nobody Dared to Open

*Opening, Holding, and Closing Hard Conversations*

Think of the conversation you've been avoiding. There's probably one. Maybe it's with a coworker who keeps dropping things on you, or a manager who keeps changing priorities, or a vendor who isn't delivering. You've rehearsed it in the shower. You've drafted the opening line. You've decided three times to have it this week.

It hasn't happened, and the longer it doesn't, the bigger it gets in your head.

Or think of the opposite: the conversation that happened too fast. Someone stopped you in the hallway with "Hey, we need to talk about your change from last night," and before you'd even put your coffee down, you were in a fight. Nobody agreed to have that conversation. It just started.

Both of those are session failures. One never opened. The other opened without a handshake. And a lot of hard conversations that go badly fail at this layer: not because of what's said, but because of how the conversation was opened, held, and closed.

## What lives at this layer

8.5 manages the conversation itself, as a thing with a beginning, a middle, and an end.

- **Opening:** how a hard conversation starts, and whether both people agreed to have it.
- **Conflict modes:** the stance each person takes once it starts. Push, yield, problem-solve, split the difference, or step away.
- **Holding:** keeping the conversation together when it gets tense.
- **Closing:** ending it with something agreed, instead of just stopping.
- **Resuming:** picking it back up later without starting from zero.

The lower layers decide whether a conversation *can* work. 8.5 decides whether it *does*.

## The networking analogy

### The three-way handshake

TCP doesn't start sending data until both sides have agreed to talk. SYN, SYN-ACK, ACK. Each side confirms the other is there and ready, and they agree on starting parameters.

Hard conversations need the same thing:

- **SYN:** "Do you have 20 minutes this afternoon to talk about the migration timeline?"
- **SYN-ACK:** "Sure, how about 2:30?"
- **ACK:** "Great. I want to figure out how we hit the date without burning out your team."

Compare that to the hallway ambush. That's sending data with no handshake. The other side wasn't ready, didn't know what was coming, and had no chance to bring their own state up. The usual response is a RST: defensiveness, a curt answer, a fight.

**What this predicts:** asking for the conversation is part of the conversation. Name the topic, agree on a time, and give the other person a chance to show up ready.

### Capability negotiation

When two BGP routers open a session, they exchange capabilities in their OPEN messages, and the session can only use features both sides support. If they can't agree on what's required, the session doesn't come up.

In conflict, each person shows up proposing a mode. One wants to decide fast. One wants to explore options. One wants to avoid the topic entirely. If those don't line up, the conversation never really establishes. One person pushes, the other retreats, and you end up with a "decision" that won't survive the week.

**What this predicts:** say your mode out loud. "I need to make a call on this today" and "I just want to brainstorm, no decisions yet" set very different session parameters. Stating them up front prevents half the fights about how to have the conversation.

### Keepalives and the hold timer

BGP peers send keepalives to confirm the session is still up. If the hold timer expires without one, the session drops. On Cisco gear, the defaults are a 60-second keepalive and a 180-second hold time (Cisco Systems, n.d.-a).

In a tense conversation, keepalives are the small signals that the relationship is still intact while you disagree about the substance. "I appreciate you raising this." "I want to figure this out with you." "I'm not trying to win here." They don't carry content. They keep the session up.

Without them, the hold timer expires. One person decides the other is an adversary, and the conversation turns into a contest.

### FIN vs RST

TCP can close a connection two ways. A **FIN** is graceful: each side signals it's done, acknowledges the other, and the connection closes cleanly with nothing lost. A **RST** is abrupt: tear it down, now, whatever was in flight.

Most hard conversations end in a RST. Someone says "Fine, whatever," and leaves. Someone closes the laptop. The meeting time runs out mid-sentence. Nothing was agreed, nothing was summarized, and each person walks away with their own version of what happened.

A FIN sounds like: "Okay, here's what I think we agreed. You'll get me the test results by Wednesday, and I'll hold the change until I see them. Did I get that right?"

TCP even supports a **half-close**: one side says it's done sending but keeps receiving. That's a useful move in conversation too: "I've said my piece. I want to hear the rest of yours before we decide anything."

### Session resumption

TLS can resume a previous session without a full handshake, as long as both sides kept the session state. It's faster and cheaper than starting over.

Follow-up conversations work the same way, if you kept the state. A short written summary after a hard conversation is your session ticket. Without it, the next conversation starts from scratch, and probably relitigates things you thought were settled.

> **Where the analogy breaks:** A TCP session that ends in a RST leaves no residue. The next connection starts clean. A conversation that ends in a RST leaves plenty: frustration, a story about what the other person meant, an entry in the 8.3 routing table. And unlike BGP, people don't announce their capabilities. You often have to infer someone's mode from their behavior, mid-conversation, while you're also trying to have it.

## The theory behind it

### The five conflict modes

Building on Blake and Mouton's managerial grid (Blake & Mouton, 1964), Kenneth Thomas and Ralph Kilmann built the most widely used model of conflict styles. It describes behavior in conflict along two dimensions: **assertiveness** (how much you're trying to satisfy your own concerns) and **cooperativeness** (how much you're trying to satisfy the other person's). Those two dimensions give five modes (Thomas, 1976; Thomas & Kilmann, 1974):

| Mode | Assertive | Cooperative | What it sounds like |
|---|---|---|---|
| Competing | High | Low | "We're doing it my way." |
| Collaborating | High | High | "Let's find something that works for both of us." |
| Compromising | Medium | Medium | "Let's meet in the middle." |
| Avoiding | Low | Low | "Let's talk about this later." (and later never comes) |
| Accommodating | Low | High | "Fine, we'll do it your way." |

The key idea in this model, and the one people most often miss: **every mode is right in some situations.** The trouble starts when you use one by default, whatever the situation.

- **Competing** is right in an emergency, when a fast decision matters more than consensus. During an outage, someone needs to call it. It's wrong as your default in every disagreement.
- **Collaborating** is right when both sides' concerns are too important to trade off and you need real buy-in. It's slow, so it's wrong for small decisions.
- **Compromising** is right when time's short, the stakes are moderate, and both sides have similar power. It's wrong when splitting the difference gives you a solution that doesn't actually work for either side.
- **Avoiding** is right when the issue is trivial, when you need more information, or when people need to cool down first. (That's the 8.2 break, and it's a legitimate use of avoiding, as long as you come back.) It's wrong when the issue matters and avoidance just lets it grow.
- **Accommodating** is right when you realize you're wrong, when the issue matters much more to them than to you, or when you want to build goodwill. (That's an 8.3 deposit.) It's wrong when you do it every time and quietly resent it.

People do tend to have default modes, and those defaults connect back to the device profile. But defaults aren't destiny. The goal is to choose the mode on purpose.

> **Evidence check (E2, E3):** The Thomas-Kilmann model is widely used and the two-dimension framework is reasonable and useful. The Thomas-Kilmann Instrument itself is a self-report questionnaire that forces choices between paired statements (Kilmann & Thomas, 1977), so it tells you how people see their own preferences, which isn't always how they behave. Use the five modes as a vocabulary for choosing behavior, not as a personality test.

### Task conflict and relationship conflict

Researchers separate **task conflict** (disagreements about the work: the design, the timeline, the approach) from **relationship conflict** (personal friction: annoyance, dislike, tension between people) (Jehn, 1995).

For a while, the popular belief was that task conflict was healthy and only relationship conflict hurt. A large meta-analysis challenged that: on average, both kinds were associated with worse team performance and satisfaction (De Dreu & Weingart, 2003). A later meta-analysis found a more nuanced picture: task conflict wasn't consistently harmful, and it was more likely to help when it **didn't come with relationship conflict** attached (de Wit et al., 2012).

That gives a clear practical rule. Disagreeing about the work is fine, even useful. The danger is when it leaks into the relationship.

Think of task traffic and relationship traffic as two VLANs. They should stay separate. When a disagreement about a firewall design turns into "you always do this," the VLANs have leaked. Now you're fighting on both at once.

### How it starts predicts how it ends

John Gottman's research found that the way a conflict discussion starts predicts how it goes. He called a hostile, critical opening a **harsh startup**. In one study of 124 newlywed couples, the first three minutes of a conflict discussion predicted which ones divorced within six years (Carrère & Gottman, 1999), though the model wasn't tested on a fresh sample. The same work highlights **repair attempts**: small moves during conflict, like a bit of humor or "okay, let me try that again," that keep things from escalating (Gottman & Silver, 1999).

Couples aren't coworkers, and this hasn't been tested at work, but it's a fair bet: openings set the session parameters, and repair attempts are keepalives.

### Practitioner frameworks

Two widely read practitioner books are useful at this layer. *Difficult Conversations* (Stone et al., 1999) suggests opening from "the third story," a description of the problem that a neutral observer would agree with, instead of from your own version. *Crucial Conversations* (Patterson et al., 2002) focuses on keeping the conversation feeling safe enough that people keep talking. Both are grounded in practice more than controlled research, so treat them as good tools, not proven laws.

## In the packet

At 8.5, a Message is wrapped in a **Conversation**: the session it lives in, with an opening, a mode, and a close. Sessions can carry other sessions. A conversation that looks like it's about a firewall design can be carrying a budget fight inside it, or a turf war, or a two-year-old grudge, and only the endpoints know what's really in the tunnel.

That's the most common cross-layer failure that starts here: a conflict tunneled inside another one. Everyone in the room can only see the outer header, so they troubleshoot the visible conversation while the real one passes through untouched. Picking the right mode, and closing with a FIN, won't help if you're negotiating the wrong session. Chapter 34 covers how to find the tunnel.

## Failure symptoms

| Symptom | Likely cause | Network equivalent |
|---|---|---|
| A conversation you've needed to have for weeks | Session never opened | SYN never sent |
| Hallway ambush, instant defensiveness | No handshake | Data sent without SYN, peer replies RST |
| One person pushes, the other goes quiet and agrees | Mode mismatch | Capability negotiation failure |
| "Decisions" that unravel within a week | Agreement without buy-in | Session up, but on unsupported parameters |
| Disagreement about work turns personal | Task conflict leaked into relationship | VLAN leakage |
| Conversation ends with "fine" or a walkout | Abrupt teardown | RST |
| Every follow-up starts from scratch | No record of what was agreed | No session ticket, full handshake every time |
| Same argument, third time | Never closed properly | Session keeps resetting |

## Show commands

```
layer8# show session mode self
! What mode am I in right now? Competing, collaborating, compromising, avoiding, accommodating?
! Is that the right mode for this situation, or just my default?
! What mode is the other person in?
```

```
layer8# show session state
! Did we both agree to have this conversation, or did one of us start it?
! Is the session still up, or has one of us mentally checked out?
! Have I sent any keepalives, or has it all been content?
```

```
layer8# debug session negotiation
! What does each of us want out of this conversation: a decision, a brainstorm, to vent?
! Have we said that out loud?
! Are we disagreeing about the work, or has it become about us?
```

## Fixes

### Open with a handshake

- **Ask for the conversation.** "Can we find 20 minutes to talk about X?" Name the topic so nobody walks in blind.
- **Pick the time well.** Not mid-incident, not at 4:55 on a Friday. (That's 8.1 and 8.2 working together.)
- **Start soft.** Open with the third story, the version a neutral observer would agree with. "We've had three changes slip this month, and I think we see the reasons differently" lands very differently from "Your team keeps blocking my changes."

### Negotiate the mode

- **Say what you want from the conversation.** A decision, ideas, or just to be heard.
- **Choose the mode on purpose.** Ask: how important is this to me? How important is it to them? How much time is there? Then pick. If you default to accommodating, check whether this one is worth standing your ground on. If you default to competing, check whether this is actually an emergency.

### Hold the session

- **Send keepalives.** Short, honest signals that you're still on the same side. "I know this is frustrating. I want us to sort it out."
- **Keep the VLANs separate.** If it starts getting personal, name it and pull it back. "I think we're drifting from the design into how we feel about each other's teams. Can we stay on the design for now?"
- **Use repair attempts.** "That came out wrong, let me try again" is one of the most useful sentences in any conflict.
- **Take the break if you need it.** That's a legitimate avoid, with a recovery timer (see 8.2).

### Close with a FIN

- **Summarize.** What did we agree? Who does what? By when?
- **Confirm it.** "Did I get that right?" (That's the 8.4 checksum, used at session close.)
- **Name what's still open.** "We didn't settle the rollback question. Can we pick that up Thursday?"
- **Write it down.** A two-line follow-up message is your session ticket for next time.

### If it doesn't work

You planned the FIN and got a RST. "Whatever, do what you want," and they're gone. Now the session is torn down, and you're not sure what was agreed.

- **Don't retransmit down the hallway.** Chasing someone mid-reset turns one RST into two.
- **Write your own session ticket within a day.** "Since we ended quickly, here's where I think we landed: X. I'll do Y on Tuesday unless you tell me otherwise by Monday. If I've got it wrong, tell me what I missed." It records the state, sets a default, and leaves the door open, without blame.
- **Reopen with a handshake, not a retry.** Propose a time and one line of agenda instead of walking back in with the same opening.
- **If it ends in a RST every time,** add a session broker: a third person in the room whose only job is to summarize at the end. If the RSTs happen because nobody can actually say yes, the problem is decision rights (9.5, Chapter 20), and no closing technique will fix that.

> **Check your own stack:** Which mode do you fall into when you're tired or stressed? That's your default. Most of the fixes at this layer come down to noticing it and choosing something else when the situation calls for it.

## Scenario

Kenji Sato, Halvorsen's security engineer, needs every network device moved to the new MFA-backed TACACS servers by the end of the quarter. It's an audit commitment. Priya Nair owns most of the devices.

They've had three conversations about it, all the same. Kenji brings it up at the end of an unrelated meeting, lists what's behind schedule, and asks when it'll be done. Priya, caught off guard, says "Soon, I'm working on it." Kenji says "Fine, just get it done," and leaves. Priya goes back to her desk feeling steamrolled, and the work slips, because every time she thinks about it, she thinks about those conversations.

**The wrong first guess:** Kenji thinks Priya doesn't take security seriously (8.7). Priya thinks Kenji doesn't respect her workload or her (8.3). Their manager's guess is that it's a priority problem and the fix is to escalate it.

**The actual fault:** Look at the session itself.

- **No handshake.** Every conversation started as an ambush at the end of another meeting. Priya never had a chance to bring her own state up.
- **Mode mismatch.** Kenji was competing: he needed a commitment. Priya was avoiding, and then accommodating with a vague "soon" to make the pressure stop. The session never established on shared parameters.
- **VLAN leakage.** The task question (when can these devices move?) had turned into a relationship question (does he respect me?).
- **RST every time.** "Fine, just get it done" isn't a close. Nothing was agreed, so the next conversation started from the same place.

**The fix:** Priya decides to open the session herself, properly. She messages Kenji: "Can we take 30 minutes Thursday to plan the TACACS migration? I want to get you a real date instead of 'soon.'"

On Thursday, she names the mode: "I want to collaborate on this, not just get a deadline. I've got two other projects with hard dates, and I want to figure out a plan that actually works."

That changes Kenji's posture. He explains the audit properly for the first time, and it turns out only the devices in scope for the payment systems audit, about a third, have a quarter-end deadline. The rest can follow next quarter.

Halfway through, Priya says, "Honestly, the last few times we talked about this, I felt pretty steamrolled." Kenji says he'd been feeling stonewalled, and they both laugh a little. That's a repair attempt, and it works: the VLANs separate again.

They close with a FIN. Priya summarizes: in-scope devices done in six weeks, Kenji's team handles the TACACS server-side testing, and they meet for 15 minutes every other Friday. She sends it as a short message afterward.

**Verification:** The biweekly check-ins happen. The in-scope devices are done a week early. The fourth conversation about TACACS never needs to happen.

> **Above your pay grade:** Most hard conversations are between peers, and this chapter is for those. Some conversations shouldn't be held one-on-one. If the topic involves harassment, discrimination, threats, or anything with legal exposure, don't try to manage the session yourself. HR, or your manager, should be part of it. And if you feel unsafe having a conversation with someone, that's reason enough to escalate. See Chapter 2.

## Key takeaways

- Many hard conversations fail at 8.5: no handshake, mismatched modes, no clean close.
- Ask for the conversation. Name the topic. Start soft.
- All five Thomas-Kilmann modes are useful. The problem is defaulting to one regardless of the situation. Choose on purpose.
- Keep task conflict and relationship conflict on separate VLANs. Disagreeing about the work is fine. Letting it leak into the relationship isn't.
- Close with a FIN, not a RST. Summarize, confirm, and write it down.
