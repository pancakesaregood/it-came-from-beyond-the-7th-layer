# The Conflict That Grew

*Stuck and Amplified*

Chapter 33 was about PDUs that get lost. This one is about PDUs that get stuck, or get bigger as they go: a conflict carried inside another conflict, a Directive that outlives the Rule it came from, a priority that gets quietly overwritten at every boundary, and a storm that starts with one anxious person and ends with a policy.

## Conflicts inside conflicts: tunnels

Grace Okafor and Darren Liu have been arguing about patch windows for six weeks. Grace's systems team wants a standing Sunday-morning window for the ERP servers. Darren's applications team says Sunday morning is when Northway's old dispatch reports run. Three meetings and a long email thread later, each meeting still ends with the same two positions and a promise to "look at options."

Priya, pulled into one meeting to talk about network dependencies, notices something odd. Every time someone proposes a compromise on the timing, the conversation slides somewhere else: who approves ERP changes, whose budget pays for a test environment, who the vendor calls when something breaks. The patch window is just what the argument is traveling inside.

### The networking behavior

A tunnel carries one packet inside another. GRE wraps any packet in a new outer header and sends it across a network that only reads the outer one (RFC 2784). The routers in the middle forward by the outer header and can't see the inner source, destination, or payload. So troubleshooting from the middle shows you the tunnel, not the traffic, and **only the endpoints know what's really inside.**

### Across the layers

At 8.5 (Chapter 12), you saw that a conversation can carry another one. The cross-layer version is common: the outer conflict is visible and discussable, and the inner one is at a different layer. A Layer 9 ownership question rides inside a Layer 8 technical argument. A Layer 9 budget fight rides inside a Layer 10 compliance debate. A Layer 8 grudge rides inside a Layer 9 process argument. Research separates **task conflict** (about the work) from **relationship conflict** (interpersonal friction) and finds the second tends to harm teams more (Jehn, 1995). The tunnel view explains why solving the task often doesn't end the argument: the outer packet was task conflict, and the inner one was something else.

Most tunnels aren't deliberate, which is why this book avoids "hidden agenda." People often can't quite say why they feel strongly about the patch window, or they know the inner issue but don't think it's legitimate to raise directly, so it comes out wrapped in something that is. Treat a tunnel as deception and it stays sealed. Treat it as normal, and people can usually tell you what's inside.

Priya runs the **tunnel test**, privately, with each of them: "If we found a patch window that worked for both teams tomorrow, would this be over?" Both hesitate. Grace's inner payload: since the merger, the ERP servers that used to be fully hers are shared, and Darren's team has been changing them without going through her. The patch window is the one place she can still assert ownership (9.2, Chapter 17). Darren's: his team was told to support Northway's reports with no extra people, and every Sunday outage lands on him (9.1, Chapter 16). Priya suggests the ownership question go to Linda as its own item. Once ownership of each ERP component is agreed, the patch window takes 15 minutes.

Tunnels through Layer 10 are especially sturdy, because a compliance argument is hard to question. When Kenji spent a month blocking Darren's team from running its own cloud monitoring tool, pending a review against the Bramblewood contract's security schedule, the concern was real. The inner payload, which Kenji told Priya privately, was that Darren's team had started buying tools on its own and security had found three of them after the fact. The fix was an agreement that new tools touching customer data get a security review before purchase. With that in place, the contract review took a week, and passed. The compliance concern was real, which is exactly what made it a good carrier. It just wasn't the whole packet.

## Grudges and stale policy: caches

Two years ago, a Friday-afternoon change to a core switch took down dispatch for three hours. Within a week, Halvorsen had a new rule: no network changes on Fridays, and any change to core devices needs director approval. Since then, Halvorsen has rebuilt its change process, added automated pre-checks and rollback, and gone 18 months without a change-related outage. The rule's still there. Every core change waits for Linda's signature, and Linda approves them in batches every couple of weeks. When Marcus asks why, the answer is "because of the outage."

### The networking behavior

DNS answers come with a time to live. A resolver caches an answer and keeps serving it until the TTL runs out, without asking the source again, and nobody can reach into someone else's resolver and flush it. Two practices matter. Operators **lower the TTL before a planned change**, so caches expire quickly when it happens. And resolvers cache failures too: **negative caching** keeps serving "this name doesn't exist" for a period set by the zone (RFC 2308), even after the name is created.

### Across the layers

Every Rule and Directive gets cached by the people and teams who act on it, and the failure is when the source changes and the cache doesn't. The cross-layer part is that **cache TTLs compound**. A Rule has its review cycle. The Directive built on it has another, often longer or nonexistent. Each person's memory of the Directive has a third. When the 90-day password rule from Chapter 23 was finally fixed, the standard changed in an afternoon, and people kept changing their passwords on a 90-day schedule out of habit for months, because the help desk's old reminder emails were still in their inboxes. A change at Layer 10, absorbed at Layer 9 in an afternoon, was still working its way through Layer 8 a quarter later.

Here's the most useful analogy in Part V: **a grudge is a negative cache entry.** One bad interaction gets cached as "this person, or this team, can't be trusted with this," and the cached failure keeps being served after the cause is fixed. The Friday rule is the same thing at **Layer 9**: an org rule written in response to one failure, still served long after the failure's cause was fixed. It usually sits on top of negative cache entries at **Layer 8** (Linda's memory of the outage, Marcus's memory of being blamed for it), and sometimes at **Layer 10**, as an old audit finding that keeps getting cited. Chapter 48 follows a grudge cached at all three.

`clear ip dns cache` works on your own resolver and nobody else's. You can't make someone stop caching a failure by telling them to, and the cache owner usually has a reason: the cached value protected them once. What works, in DNS and in organizations, is a **positive record**: a new, visible answer showing the cause is fixed. Marcus pulled 18 months of change records, with zero change-related outages and the rollback stats, and brought them to Linda with a proposal: core changes need director approval only if they fail the automated pre-checks. Linda agreed to a three-month trial with a review date. The negative cache entry got a TTL.

One more field from Chapter 6 belongs here: the **hop limit**. Every retelling costs fidelity, and past a couple of hops, the copy you have shouldn't be trusted. Go back to the source.

## Everything is urgent: re-marking

Bramblewood Health's contract with Halvorsen requires critical security vulnerabilities on systems handling Bramblewood's data to be remediated within 14 days. To Bramblewood, that's marked as high as it goes. By the time it reaches Grace's team, it's one line in a patching queue behind a dozen other "critical" items, and the clock on two Bramblewood servers is at day 22. Nobody ignored it. It was re-marked three times on the way down.

### The networking behavior

DSCP marks each packet with a class (RFC 2474). The sender sets it, but at a **trust boundary** the network decides whether to honor it, police it, or **re-mark** it to match its own policy. Re-marking is necessary: without it, every application would mark itself urgent. But the priority a packet arrives with can have little to do with the priority it was sent with.

### Across the layers

At 9.4 (Chapter 19), markings inflated inside one org. The cross-layer version happens at the trust boundaries **between** layers. At the first, Layer 10 to 9, Halvorsen's vulnerability standard, written before the contract, said 30 days for criticals, and nobody reconciled the two, so the Rule's 14 days got re-marked to the org default. At the second, inside Layer 9, the patching queue didn't distinguish Bramblewood servers from any others. At the third, Layer 9 to 8, an engineer busy with an outage follow-up re-marked the queue as background work. Each re-marking was reasonable. The result was a contractual commitment treated as best effort.

You can usually spot re-marking by the gap between **stated** priority (the marking) and **resourced** priority (what actually got staffed and queued). And re-marking isn't the enemy. Halvorsen's 30-day default exists because 14 days for every critical on every system wasn't achievable. The failure is **accidental** re-marking: a default policy overwriting a marking that should have been honored.

Markings get re-marked on the way up, too. Rosa Delgado, the dispatch supervisor, tells Tomás the dispatch terminals freeze for a few seconds several times a shift, which at the wrong moment means a missed pickup. Tomás logs it as medium priority, because the terminals recover. Dana's weekly report rolls it up as "minor dispatch performance issues." By the time it reaches Linda, it's a green line in a status report. Then the freezes cause a missed Bramblewood pickup and a contract penalty, and everyone above Rosa is surprised.

**The fix:** carry the original marking with the PDU. Nadia's quarterly contract review flagged the 14-versus-30 gap, and Kenji added a class in the vulnerability scanner for systems under shorter contractual deadlines, so those findings land in their own queue with the contract's clock. Tomás now records the business impact Rosa reports alongside the technical priority, and Dana's summaries keep both values.

## When a storm crosses layers

On a Tuesday morning, a news story breaks: a hospital network in another province has had a ransomware attack, and early reports say it started with an infected USB drive. By 9:15, a Halvorsen operations manager has forwarded it to an all-staff list: "Is this going to happen to us??" By 9:40, there are 31 replies-all. By 10:30, a director outside IT has emailed Hélène asking why USB ports aren't already disabled. By noon, an emergency Directive is out: all USB ports disabled on all devices, effective immediately. By 2 p.m., the dispatch packing stations can't use their USB barcode scanners, and the lab-instrument dongles on the clinical servers have stopped working. Grace's team spends the afternoon reversing it one device type at a time.

### The networking behavior

You met this at 8.2 (Chapter 9): Ethernet has no hop limit, so a loop with nothing to break it floods broadcasts until everything on the segment fails, management traffic included. **Spanning tree** blocks redundant paths so there's one active path and no loop. **Storm control** caps broadcast traffic on a port. And the fix for an active storm is always the same: break the loop first.

### Across the layers

At 8.2, the storm was inside one person. This one started at one layer and flooded the others. One person's anxiety went out as a broadcast. Thirty-one replies-all were the loop, each raising the next reader's anxiety. The storm reached Layer 9 as a punt from a director (Chapter 32), and an emergency Directive was written inside the storm and broadcast to every device. The Directive broke the dispatch floor, which sent a new wave of panic back down to Layer 8. The loop ran through two layers: anxiety produced a Directive, and the Directive produced more anxiety. The news story wasn't an overreaction, and neither were any rules about ransomware. The storm was Halvorsen's own response, which is why Halvorsen could fix it.

**The fixes are the network fixes.** Spanning tree is an incident communication plan that names one source and one channel, so there's one authoritative stream instead of a loop. Storm control is restricting who can send to all-staff lists, or making replies go only to the sender. And breaking the loop is a one-line message early: "We've seen the news. We're assessing. Next update by noon. Please don't reply-all." Then the actual USB decision gets made after the storm, with the people who know which devices depend on USB. Two weeks later, Hélène and Linda put all three in place, and the USB question was decided properly the following week: storage blocked, known devices like scanners and dongles allowed.

Smaller storms have the same shape. An alert fires in a busy channel, five people post that they're looking, a manager sees a dozen messages in two minutes and pages the on-call engineer, who was already fixing it and now has to stop and explain. The network team's fix was a convention: the first person to pick up an alert says so with a time for the next update ("I've got this, update in 15"), and everyone else stays quiet unless they have new information. That's a designated root, per incident, with a keepalive.

## Symptoms

| Symptom | Likely failure |
|---|---|
| An argument keeps coming back after it's been "resolved," and compromises don't stick | A tunnel: the real conflict is inside |
| Rules nobody can explain except by an old incident | A negative cache entry with no TTL |
| Teams acting on an old version of a Directive after it changed | Compounding cache TTLs |
| High stated priority, no change in resourcing | Re-marking at a trust boundary |
| Emergency Directives issued within hours of a news event, then partly reversed | A storm that crossed layers |

## Show commands

```
stack# show tunnel endpoints <conflict>
! If the stated issue were solved tomorrow, would this be over?
! What's the inner payload, and at which layer?
```

```
stack# show cache <pdu>
! When was this cached, and has the source changed since?
! Is it a negative cache entry: a rule or belief written after one failure?
! Does it have a review date? What positive record could I publish?
```

```
stack# show qos remarking <pdu>
! What marking did this leave the source with?
! What was it re-marked to at each trust boundary, and was that deliberate?
```

```
stack# show storm-control <channel>
! Who can broadcast here? Do replies re-flood?
! Is there a designated root? Was the last emergency Directive written inside a storm?
```

## Fixes

### What you control

- **Run the tunnel test privately,** and treat the inner payload as legitimate. Then route it to the layer it belongs to, and solve the outer conflict last.
- **Give every Directive a review date when you write it,** especially ones written after an incident. To overwrite someone's negative cache, publish a positive record and deliver it to them.
- **Carry original markings,** and re-mark deliberately, never by default. Give contractual and regulatory deadlines their own class.
- **Send the loop-breaker early,** and don't write Directives inside a storm.

### What to escalate

- **Inner payloads that need an owner,** like team boundaries or budgets, to whoever can decide them.
- **Policies written after incidents with no review date,** with the evidence of what's changed since.
- **Conflicts between contract or regulatory deadlines and internal standards,** to compliance and the standard's owner.
- **Broadcast lists with no controls, and the lack of an incident communications owner,** to whoever runs internal communications.

> **Where the analogy breaks:** A GRE tunnel is configured on purpose. Human tunnels form on their own, and the endpoints sometimes don't know what's inside until someone asks. DNS caches expire on schedule, while human negative caches get refreshed every time the old incident is retold, which is why grudges can outlast everyone who was there. DSCP values are a fixed published set, while "ASAP" means different things on different teams. And a broadcast storm ends the instant the loop is broken, while an org's storm leaves residue: the Directive that got reversed costs some trust in the next one.

## Key takeaways

- Conflicts often carry other conflicts inside them, frequently at a different layer. Only the endpoints know what's inside, so ask them, without blame.
- Cache TTLs compound across layers, and a grudge or a post-incident policy is a negative cache entry. You can't flush someone else's cache, but you can publish a positive record and set a review date.
- Every layer boundary is a trust boundary where priority gets re-marked. Look for the gap between stated and resourced priority.
- A storm can start at one layer and flood the others. Name a root, configure storm control, and break the loop before you decide anything.
