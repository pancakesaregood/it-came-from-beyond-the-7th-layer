# 8.2 Data Link: Attack of the Broadcast Storm

*Error Detection and Broadcast Storms*

You're 40 minutes into an incident. You've already ruled out the network twice, with evidence, and posted the evidence in the channel. Then someone who just joined the bridge unmutes and asks, "Has anyone checked whether it's the network?"

You feel it before you think it. Heat in your face. Jaw tight. Your hands are already on the keyboard. In the next 90 seconds you type something sharp, maybe something true, definitely something you'll be explaining to your manager tomorrow.

Here's what's worth noticing about those 90 seconds: none of the layers that usually make you good at your job were involved. You didn't weigh the person's intent. You didn't think about the relationship. You didn't consider what they actually needed. A signal came in, something in your body fired, and the output went straight to the wire without passing through anything that could have checked it.

That's a Data Link failure. Something went out corrupted, and nobody ran the check before forwarding it.

## What lives at this layer

8.2 is the link between the body (8.1) and everything above it. It's where raw physical state turns into emotional signal, and where that signal either gets checked or gets passed straight up and out.

Three things live here:

- **The threat response.** Fight, flight, and freeze. Your body's fast, automatic reaction to something it reads as a threat. At work the threat is almost never physical, but your nervous system doesn't care much about the difference between a tiger and a VP asking why the change failed.
- **Flooding.** The point where arousal gets high enough that you can't process new information well. You can still talk. You just can't really listen, and you can't think flexibly.
- **Regulation.** What you do with the signal once it arrives. Notice it, check it, change how you're reading the situation, or let it through unfiltered.

**Emotions aren't the error.** Anger, fear, and embarrassment are data, and they often carry real information ("this matters to me," "I'm about to get blamed"). Data Link doesn't stop traffic from arriving. It checks it before it gets forwarded.

## The networking analogy

Layer 2 has a simple, unglamorous job: take bits from the wire, assemble them into frames, check that each frame arrived intact, and only pass good frames up the stack. A bad frame gets dropped right there, before it can confuse anything above.

That gives us two analogies, and each one predicts a fix.

### Cut-through vs store-and-forward

Every Ethernet frame ends with a frame check sequence, a 32-bit CRC the receiver recalculates (IEEE, 2022). The question is when the check happens. Switches can forward frames two ways:

- **Store-and-forward** switches receive the entire frame, check the FCS, and only then forward it. Slightly slower, but corrupted frames get dropped.
- **Cut-through** switches start forwarding as soon as they've read the destination address, before the rest of the frame (including the FCS) has even arrived. Faster, but they forward corrupted frames, because by the time they could check, the frame's already gone.

Under stress, people switch to cut-through mode. You read the first line of the email and start composing the reply. You hear the first half of the question and start answering. By the time the end of the message arrives, the one that would have told you it wasn't an attack, your response is already on the wire.

Emotional regulation starts with the same check. "I'm angry right now" is an FCS check: it doesn't fix anything, but it's the moment something gets flagged instead of forwarded.

**What this predicts:** the fix isn't "be less angry." It's "switch to store-and-forward." Read the whole email. Let the person finish. Then check. The latency is worth it.

### Flooding is a broadcast storm

Ethernet has no TTL. If you build a Layer 2 loop and nothing blocks it, broadcast frames circle forever, multiplying at every switch. Within seconds the links saturate, CPUs peg, and MAC tables flap. Everything on that segment fails, including **management traffic**. You often can't even SSH in to fix it.

Flooding works the same way. Once arousal crosses a threshold, the same channel you'd use to reason your way out (attention, working memory, flexible thinking) is saturated. You can't troubleshoot from inside the storm.

And notice what makes a storm: **a loop**. It takes at least two links. In conflict, the loop is usually two people. My sharp reply raises your arousal, your sharper reply raises mine, and the traffic multiplies with every pass.

**What this predicts:** you don't fix a broadcast storm by sending better packets into it. You break the loop. Pull a cable, shut a port, let the storm die and the tables settle, and then bring the link back up carefully. In a conversation, that means stopping. Not winning the next exchange. Stopping.

### Storm control and err-disabled ports

**Storm control** sets a threshold for broadcast traffic, and an action when it's exceeded, and you configure it **in advance**. Nobody sets thresholds during a storm.

When a port violates a protection like port security or BPDU guard, a Cisco switch can put it into **err-disabled** state: the port shuts itself down to protect the network. That's freeze. The system goes quiet, not because it's fine, but because it's protecting itself.

And on Cisco switches, recovery isn't automatic: err-disable recovery has to be enabled for each cause, and when it is, there's a timer, 300 seconds by default (Cisco Systems, n.d.-b).

**What this predicts:** plan your thresholds and your recovery path before you need them. Know what pushes you over, and how you'll take a break and come back. A break without a recovery timer looks like a port that went down and never came back, which the other person will reasonably read as avoidance.

> **Where the analogy breaks:** An err-disabled port has no memory of why it went down. Bounce it and it comes back clean. People remember. A storm in a conversation leaves residue: hurt, embarrassment, a mental note about who said what. That residue gets stored at 8.3, which is why a five-minute flood can cost a month of goodwill.

## The theory behind it

### Fight, flight, and freeze

Walter Cannon described the "fight or flight" response more than a century ago (Cannon, 1915): a fast, automatic mobilization of the body to deal with threat. Heart rate up, breathing faster, blood moving toward the big muscles. Later research added **freeze**, a state of stillness and heightened vigilance that shows up across species, including humans (Roelofs, 2017).

At work, fight looks like arguing, sarcasm, and CCing someone's manager. Flight looks like leaving the call or suddenly having another meeting. Freeze looks like going blank, over-apologizing, or the camera going off.

The useful finding for us is what stress does to thinking. Under acute stress, the prefrontal cortex, the part that handles working memory and flexible reasoning, gets weaker, while older, more habitual responses get stronger (Arnsten, 2009). In plain terms: **under stress, you revert to your defaults.** Whatever your device profile ships with is what runs. That's why the person who's usually thoughtful turns sharp in an outage, and why the quiet person goes silent. They aren't choosing it. Their running config just fell back to startup config.

### Flooding

John Gottman spent decades studying couples in conflict, including measuring their physiology during arguments. He used the term **flooding** for the state where someone becomes so physiologically overwhelmed that they can no longer take in what their partner is saying, and he found it was strongly linked to how badly conflicts went (Gottman, 1994; Gottman & Silver, 1999). His practical advice was to take a real break when flooded, long enough for the body to calm down: at least 20 minutes, and spent on something genuinely calming rather than rehearsing the argument (The Gottman Institute, n.d.).

> **Evidence check:** Gottman's work comes from couples, not coworkers. The underlying physiology (arousal impairs processing) is consistent with broader stress research, so it's reasonable to apply it at work, but the specific numbers come from a different context. Treat the 20-minute figure as a starting point, not a spec. "Amygdala hijack" (Goleman, 1995) is a handy popular label for the same idea, but it's a metaphor, not a description of how the brain works.

### Gross's process model: five places to intervene

The most useful framework for this layer comes from James Gross, whose **process model of emotion regulation** is one of the best-supported ideas in the field (Gross, 1998). It says you can regulate at five points, in order, as an emotion develops:

| Stage | What it means | Network equivalent |
|---|---|---|
| 1. Situation selection | Choosing which situations you walk into | Path selection: don't route through the congested link |
| 2. Situation modification | Changing the situation once you're in it | Changing the link: move from email to a call, add a third party |
| 3. Attentional deployment | Choosing what you focus on | Capture filters: what you're actually looking at |
| 4. Cognitive change | Changing how you interpret it (reappraisal) | Re-decoding with the right character set |
| 5. Response modulation | Managing the reaction once it's already fired | Rate-limiting the output |

The key insight is that **earlier is cheaper**. It's the same principle as dropping bad traffic at the edge with an ingress ACL instead of letting it into the core. By the time you're at stage 5, the emotion is fully running and you're spending effort to contain it. At stages 1 and 2, you sometimes avoid generating it at all. That doesn't mean avoiding hard conversations. It means not scheduling one at 4:55 on a Friday after a failed change.

### Suppression is `clear counters`

Gross's research also compared two common strategies. **Reappraisal** means changing how you interpret the situation ("he's not attacking me, he's worried about the SLA"). **Suppression** means keeping a straight face while the feeling runs underneath.

Suppression looks fine from outside, but people who habitually suppress tend to have worse well-being and relationships than people who reappraise (Gross & John, 2003). It uses up mental resources, so suppressors remember less of what was said (Richards & Gross, 2000), and the other person can tell: their blood pressure goes up and they feel less connected (Butler et al., 2003).

The network version is `clear counters`. The errors are still happening. The cable's still bad. You've just stopped looking at the number, and you're spending CPU pretending everything's fine. Meanwhile you're missing what's being said, because the cycles you'd use to listen are busy holding the lid down.

### Name it: logging with a real error code

One simple, well-studied tool: put a name on the feeling. In brain imaging studies, labeling an emotion ("angry," "afraid") reduced amygdala activity compared with just looking at it (Lieberman et al., 2007). It's logging with a specific error code: "I'm embarrassed because I promised a fix and it failed" points at a cause you can work on, and "I'm mad" doesn't.

> **Evidence check:** The process model and the reappraisal findings are strong and widely replicated. Affect labeling is well supported in the lab. Breathing techniques (below) have promising but younger evidence.

## In the packet

At 8.2, a Message picks up its **Affect**: the emotional state around it, and whether that state was checked before the Message went out. It's the last error check before the wire. In header terms, Affect mostly writes the **DSCP** field. A flooded sender marks everything urgent, and a flooded receiver reads everything as urgent, whatever the original marking said.

The most common cross-layer failure that starts here is a storm that doesn't stay in one layer. One person's flooded reply-all becomes a team's panic, the team's panic becomes an all-staff email, and the all-staff email becomes an emergency policy that outlives the incident by years. It started at 8.2, and it ended as a Directive. Chapter 34 follows storms across layers.

## Failure symptoms

8.2 failures are usually easy to spot in other people and surprisingly hard to spot in yourself. A few common ones:

| Symptom | Likely state | Network equivalent |
|---|---|---|
| Replying within seconds to a message that deserved thought | Cut-through forwarding | Forwarding before the FCS arrives |
| "Always," "never," all caps, sarcasm | Fight | Errors hitting the wire |
| Repeating the same point louder | Fight, flooding | Retransmitting into congestion |
| Going quiet mid-call, camera off, "fine" | Freeze or flight | Err-disabled port |
| Can't remember what the other person just said | Flooding or suppression | Input queue drops |
| Heat in the face, tight jaw, pounding heart, tunnel vision | Arousal climbing | Utilization climbing toward the storm threshold |

Before you go after an 8.2 problem, **check 8.1 first.** Climbing CRC errors are usually a Layer 1 problem, and someone who's been up for 20 hours has a sleep problem wearing a Data Link costume.

## Show commands

These work on yourself first. You can ask gentler versions of them about another person, but remember: you're observing, not diagnosing.

```
layer8# show interface status
! Am I up, down, or err-disabled right now?
! Could I take in new information if someone handed it to me?
! Am I reading to understand, or reading to reply?
```

```
layer8# show logging
! What exactly triggered this? The actual words, not my summary.
! When did my reaction start, and what happened right before?
! If I had to name the feeling with one specific word, what is it?
```

```
layer8# show storm-control
! What usually pushes me over? (Being interrupted? Being blamed? Being ignored?)
! How close am I to that threshold right now?
! What's my plan when I hit it, and how will I come back?
```

## Fixes

### Before: configure storm control

- **Know your triggers.** Being talked over, having your expertise questioned, being blamed in front of others. Write yours down. You can't set a threshold you don't know.
- **Choose the situation.** Not when either of you is exhausted, rushed, or mid-incident. It's Gross's stage 1, and the cheapest fix in the book.
- **Choose the medium.** Some conversations will flood over text and stay fine over a call. If a thread's getting hotter with every reply, change the link (8.1, Chapter 8).

### During: switch to store-and-forward

When you feel it starting:

1. **Receive the whole message.** Finish reading. Let the person finish the sentence. Don't start composing until it's all in.
2. **Name it.** Silently, specifically. "I'm feeling accused." That alone takes some pressure off.
3. **Buffer the output.** Write the reply if you want to. Don't send it. Your drafts folder is a buffer.
4. **Breathe, deliberately.** A few minutes a day of slow breathing with long exhales reduced arousal and improved mood in one recent study (Balban et al., 2023). It's free, and nobody on the bridge can tell.

### When you're flooded: break the loop, with a recovery timer

If you're past the threshold, stop. But stop well:

- **Say you're pausing.** "I want to get this right and I'm not thinking clearly right now."
- **Set the recovery timer out loud.** "Can I call you back at 3:15?" This is the part people skip, and it's the part that matters. A break with a time attached is errdisable recovery. A break without one is a dead port.
- **Use the break for recovery, not rehearsal.** Rehearsing your best comeback keeps the storm running on a different link.
- **Come back when you said you would.** Silence after a promised return reads as flight.

### When the other person is flooded

- **Don't argue the facts.** Your facts are fine. They're going into a storm.
- **Lower the load.** Slower, shorter, fewer points. Their receive window has shrunk (8.4, Chapter 11).
- **Never say "calm down."** It's sending more broadcasts into a storm to ask it to stop.
- **Offer the break, with a recovery path.** "This matters, and I want to get it right. Want to pick this up at two?"

### After: reappraise and resume

Once the storm's over, go back up the stack. Re-decode what happened with the whole message in hand (Gross's stage 4). Was it really an attack, or was it someone scared about a deadline? Then resume the session properly, which is 8.5's job.

### If it doesn't work

Sometimes the other person ignores the timer. You ask to call back at 3:15, and the messages keep coming, maybe in a channel other people can see. A switch would drop the excess frames. You feel every one. So have a fail-closed plan ready.

- **Say the timer once more, then hold it.** "I want to give this the attention it deserves, and I can't do that over chat. I'm stepping away until 3:15, and I'll call you then." Then mute the thread. Every reply before 3:15 resets the timer, like a port that flaps before it can recover.
- **Get off the broadcast segment.** In a group channel: "Let's take this to a call. I'll post the outcome here." Then do both.
- **Fire the timer you set.** Call at 3:15, even if it's gone quiet. A timer that never fires teaches people to ignore the next one.
- **If they're still flooded at 3:15,** reset once, shorter, and show you heard them: "Sounds like the outage hit your team hardest. Tomorrow at nine?"

If it turns into threats or harassment, stop managing the storm and use the escalation note at the end of this chapter.

> **Check your own stack:** If everyone around you seems to be overreacting, check your own output. Sometimes you're the loop.

## Scenario

It's the last Thursday of the month at Halvorsen Freight, and Beverly Shaw's invoice approval add-in has failed again. It's the third time this month the same ticket has been reopened. Month-end close is tomorrow, and if invoices aren't approved, vendors don't get paid on time.

Beverly calls the helpdesk directly. Sam Ortiz, four months into his first IT job, picks up.

"This is the third time," Beverly says. "Does anyone over there actually know what they're doing?"

Sam freezes. He apologizes, then apologizes again. He can't find the ticket number, even though it's on his screen. Beverly asks when it'll be fixed, and Sam hears himself say, "Today, definitely." He has no idea whether that's true. The call ends.

Then the delayed storm hits. In the team chat, Sam types fast: *She's impossible. I didn't even touch this ticket before. Why am I getting yelled at for someone else's fix?* He starts drafting an email to Beverly that begins "With respect," which everyone knows is never with respect.

**The wrong first guess:** Sam's read is that this is about Beverly: she's rude, and he should defend himself. If Tomás Herrera, the helpdesk lead, accepts that, he'll either back Sam against Beverly or tell Sam to toughen up. Both are fixes at the wrong layer.

**What Tomás actually does:** He sees the chat, walks over, and doesn't touch the facts at all.

1. **`show interface status`.** "Hey. Walk with me to get a coffee?" He's checking whether Sam's link is up.
2. **Break the loop.** On the way, Tomás says, "Don't send that email yet. Leave it in drafts. We'll look at it in 20 minutes." The draft stays in the buffer.
3. **`show logging`.** Back at the desk, Tomás asks what Beverly actually said, word for word. Hearing it out loud, Sam realizes she never insulted him personally. Asked to name what he's feeling, he says: "Embarrassed. And scared I'll get blamed when it breaks again."
4. **Reappraise.** Beverly has a deadline she doesn't control and a tool that's failed three times. She may have been close to flooded herself, which doesn't excuse her tone but rules out an argument as the fix.
5. **Find the expensive sentence.** Tomás points to the one thing on the call that actually needs fixing: "Today, definitely." That was Sam's freeze talking, a promise made to make the pressure stop. If it doesn't happen, the next call will be worse.

Sam calls Beverly back. He doesn't defend himself or relitigate the call. He says: "I want to correct something I said. I don't know yet if this will be fixed today. Here's what I do know: the ticket's been escalated to the apps team, and I'll update you by 3 p.m. either way."

**Verification:** At 3 p.m., Sam calls with a real update. Beverly's reply is short but civil, and she doesn't CC anyone. The link's up and passing traffic.

The root cause of the ticket, and why it keeps coming back, isn't an 8.2 problem at all. We'll find it at 8.7 (Chapter 14), and the full story is the case in Chapter 41.

> **Above your pay grade:** Normal anger and anxiety at work are what this chapter is for. Some things aren't. If someone's anger turns into threats, intimidation, or anything that makes people feel unsafe, involve your manager, HR, or security right away, and emergency services if there's immediate danger. If you or a coworker are having panic attacks, can't function after conflicts, or seem overwhelmed for weeks rather than minutes, that's a job for your Employee Assistance Program or a licensed professional. You don't need to figure out what's going on. You just need to escalate to someone who can.

## Key takeaways

- 8.2 is where body state turns into emotional signal. Emotions aren't errors. Forwarding them unchecked is.
- Under stress, people switch to cut-through forwarding. The fix is store-and-forward: take in the whole message before you respond.
- Flooding is a broadcast storm. You can't troubleshoot from inside it. Break the loop first, and always set a recovery timer.
- Regulate early. Choosing the situation and the medium beats managing a reaction that's already running.
- Suppression is `clear counters`. It hides the errors, costs you CPU, and the other person can tell. Reappraisal and naming the feeling work better.
