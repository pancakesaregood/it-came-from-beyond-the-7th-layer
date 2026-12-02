# Case File: The Bridge Call That Never Ended

*The Micromanager on the Bridge*

**Year one. Method: divide and conquer, then change management. Direction: down, then up.**

At 10:20 on a Tuesday, a carrier fiber cut takes out the primary WAN circuit to Halvorsen's second distribution center. The site fails over to its backup circuit, as designed, but the QoS policy on the backup was never updated after the last dispatch upgrade. Dispatch traffic lands in the wrong queue, and the dispatch screens time out every few minutes. Marcus Webb takes incident lead. Priya Nair starts working through the policy map. The carrier's estimate is four to six hours.

At 10:31, Dana Kowalski messages Marcus: "What's the ETA?" At 10:35: "Any update?" At 10:38 she joins the bridge and asks for a summary. At 10:42 she messages Priya directly. By 11:15, she's asked for an update 11 times, across the bridge, the incident channel, and direct messages to three engineers. Priya has stopped twice in the middle of editing a policy map to write status.

At 11:20, Dana asks for an ETA again. Marcus, unmuted, says: "If you keep asking, it's going to take longer." The bridge goes silent. Dana drops off the call and doesn't message anyone for 40 minutes. Priya finishes the QoS fix at 11:48, and dispatch stabilizes.

## The wrong first guess

The engineers' read: Dana's a micromanager who doesn't trust them. Dana's, as she'd describe it later: Marcus was rude to her in front of the whole bridge, and the team doesn't understand the pressure she's under. The obvious fix is to tell Dana to back off during incidents and tell Marcus to watch his tone. Both might help a little. Neither touches why it happened.

## Choosing an approach

Priya suggests divide and conquer. Can Dana and Marcus have a working conversation at all? On a normal day, yes: their one-on-ones are productive, and they disagree and resolve things regularly. So the baseline is healthy, and something specific to the incident pushed the connection off it. That points two ways at once: down, to what the incident did to everyone's state, and up, to what was driving Dana.

## Capture summary

| No. | Time | Layer | Src | Dst | Type | Info |
|---|---|---|---|---|---|---|
| 1 | 10:20 | 1 | Carrier | Halvorsen | Event | Fiber cut; failover to a mis-queued backup |
| 2 | 10:25 | 9 | CFO's office | Linda | Poll | First of four requests for status in the hour |
| 3 | 10:30 | 9 | Linda | Dana | Poll | Every 10 minutes from here on |
| 4 | 10:31 | 8 | Dana | Marcus | Poll | "What's the ETA?" (first of 11) |
| 5 | 10:42 | 8 | Dana | Priya | Poll | Direct message mid-fix |
| 6 | 11:20 | 8 | Marcus | Dana | Message | "If you keep asking, it's going to take longer" |
| 7 | 11:20 | 8 | Dana | Bridge | Null | Drops off; 40 minutes of silence |
| 8 | 11:48 | 2 | Priya | Network | Fix | QoS policy corrected; dispatch stable |

## Frame details

```
Frame 4: Poll, Dana -> Marcus (first of 11)
    Src: Dana Kowalski [carrying: Linda <- CFO's office]
    Via: [stripped: the pressure from above isn't visible to Marcus]
    Type: Request [decoded by Marcus as: distrust]
    DSCP: EF (stated), every 3 to 4 minutes
    Payload: "What's the ETA?"
```

```
Frame 6: Message, Marcus -> Dana, on an open bridge
    Affect: [interrupted 11 times; not checked before forwarding]
    Signal: unmuted, in front of 20 people
    Payload: "If you keep asking, it's going to take longer."
```

```
Frame 7: Null, Dana -> bridge
    Payload: [none]
    Type: [decoded by the engineers as: sulking]
          [actual: flight; she felt humiliated]
```

## Expert info

| Severity | Frame | Finding |
|---|---|---|
| Error | 2 to 5 | A polling cascade. Each level polled the one below faster than it was being polled, so the load landed hardest on the people doing the fix |
| Error | 4, 5 | No agreed status cadence. With no traps, Dana had no reason to believe she'd hear about a change unless she asked (8.4, 9.4) |
| Warning | 4 | Dana had no action available. Asking for updates was her only release valve for the anxiety of waiting (8.2) |
| Warning | 6 | A frame forwarded without checking, on a public channel (8.2) |
| Note | 7 | Silence read as a value. It was a null (Chapter 6) |

## Follow stream

When Priya asks Dana about it a few days later, Dana describes the morning plainly. She felt completely out of control. A fiber cut is in the carrier's hands, and the QoS fix was in Priya's. Dana had nothing to do except wait, and waiting while dispatch was degraded felt intolerable. And above her, the CFO's office had messaged Linda four times in the first hour, and Linda had messaged Dana every ten minutes, so Dana polled her engineers every few minutes to always have something fresher than Linda's last update. Marcus wasn't really snapping at Dana. He was snapping at the CFO's office, four hops upstream, through her.

This is a problem network monitoring already solved. Poll a device's SNMP counters too aggressively, and the polling itself loads the CPU, and a busy device gets busier. The fix is to stop polling and have the device send **traps**: push notifications when something changes, plus a predictable cadence for routine data.

## Root cause and fix

**The in-the-moment fix,** used at the next significant incident a month later: in the first ten minutes, Priya posts in the incident channel, "Dana, I'll be your single point of contact for status. I'll post an update here every 20 minutes, whether or not anything's changed, and immediately if anything big happens. Next update at 2:40." That's a trap. It gives Dana something reliable, so she has no reason to poll, and something to forward to Linda on a schedule, which breaks the cascade one level up.

**The follow-up conversation,** run as a normal change, two days after the fiber cut, in Dana's office. Marcus opens: "What I said on the bridge was out of line, especially in front of everyone. I'm sorry." Dana says, honestly, that the 11 messages were about her own anxiety, not doubt about the team. Their interests are compatible: Dana needs to tell Linda something accurate and recent, and the engineers need uninterrupted time to fix things. Together they draft an incident communication standard: an incident lead who coordinates the fix, a comms lead who handles all status, updates on a fixed 20-minute cadence and immediately on any big change, and a one-paragraph leadership template. Leadership gets status from the comms lead's updates, not from direct messages to engineers.

**The Layer 9 piece:** Dana takes the standard to Linda, who agrees to forward the comms lead's updates to the CFO's office directly, on the same cadence. One stream of traps replaces the whole cascade. They agree to trial it for three incidents and review it.

## Verification

At the next significant incident, Priya is comms lead. Dana sends zero direct messages to engineers, and Linda forwards three updates to the CFO's office and gets no follow-up questions. After three incidents, the team makes one change: the comms lead can be anyone on the team, not just a senior engineer, because it turns out to be a good way for newer engineers to learn how incidents run. And at a later one-on-one, Dana mentions she's been working on the waiting part of incidents, and Marcus mentions he's been working on not unmuting when he's annoyed.

## Stack trace

| Frame | Layer | Field | Fault | Fix |
|---|---|---|---|---|
| 2, 3 | 9 | DSCP | Polling cascade from the CFO's office down | Leadership gets the comms stream directly |
| 4, 5 | 8.4, 9.4 | Notice | No agreed cadence, so polling | Comms lead, fixed cadence, push updates |
| 4 | 8.2 | Affect | Anxiety with no available action | A reliable trap removes the trigger |
| 6 | 8.2 | Affect | Snap on an open bridge | Specific apology in the follow-up |
| 7 | 8.6 | Type | Silence decoded as sulking | Honest explanation on both sides |
