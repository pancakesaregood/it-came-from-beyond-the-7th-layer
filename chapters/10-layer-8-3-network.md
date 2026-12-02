# 8.3 Network: Revenge of the Routing Table

*Trust, Reputation, and Routing*

Send the exact same request, word for word, to two people on another team. "Can you check the DNS records for the new portal before the cutover?"

One of them does it within the hour and sends you a screenshot. The other one doesn't reply. When you follow up two days later, they say they've been swamped, and somehow it still doesn't get done until you ask their manager.

Same words. Same request. Same day. Different result.

You'll probably explain it as personality: one's helpful, one's not. Sometimes that's true. But more often the difference is that the first person has a good route to you and the second one doesn't. Somewhere in their head there's an entry for your name, built from every interaction you've ever had and everything they've heard about you, and that entry decided what happened to your request before they'd finished reading it.

That's 8.3. Every person keeps a routing table, and you're in all of them.

## What lives at this layer

8.3 is about the relationship between two people as it exists over time. It answers the question "when this person sends me something, what do I do with it?"

- **Trust.** How willing you are to depend on someone, and what you base that on.
- **History.** Every past interaction, especially the bad ones.
- **Reputation.** What you've heard about someone, which arrives before they do.
- **Informal networks.** Who actually talks to whom, which is rarely what the org chart says.
- **Attachment tendencies.** How people tend to handle closeness and distance in relationships, which affects how often they need to hear from you and what they do when things get tense.

8.3 is also where everything from the layers below gets stored. A flooded moment at 8.2 doesn't stay at 8.2. It gets written into the routing table as "that person blows up," and it shapes every interaction after it.

## The networking analogy

### Reputation is a routing table

A router doesn't think hard about every packet. It does a fast lookup against a table it built earlier. The table was built from directly connected networks, static entries, and routes learned from neighbors, and once it's built, forwarding decisions are nearly instant.

People route requests the same way. When a message comes in from you, the receiver doesn't evaluate you fresh. They look you up. The lookup says "reliable, prioritize," or "flaky, deprioritize," or "no route to host," and they act on it before they've consciously thought about it.

**What this predicts:** most of the work at this layer happens *before* the request. You can't fix a bad route by writing a better request. You fix it by changing what's in the table.

### Administrative distance: where did you learn that route?

When a router learns the same route from several sources, it picks the one with the lowest **administrative distance**, a ranking of how much it trusts each source. On Cisco gear, a directly connected network has an administrative distance of 0, a static route is 1, eBGP is 20, OSPF is 110, and RIP is 120 (Cisco Systems, n.d.-c). Something you can see directly beats something a neighbor told you.

People are supposed to work like that. What you saw yourself should beat what someone told you about a person. In practice, we often let hearsay win. If a coworker tells you the new engineer is "kind of difficult," that route lands in your table before you've had a single direct interaction, and it gets treated as if it were connected.

**What this predicts:** when you have a strong opinion about someone, check where you learned it. `show ip route` tells you the source of every route. Ask yourself the same thing: did I see this, or did I hear it?

### Route flapping and dampening

When a BGP route keeps going up and down, it causes churn across the internet. So BGP has **route flap dampening** (Villamizar et al., 1998). Each flap adds a penalty to the route. When the penalty crosses a suppress limit, the route gets suppressed: the router stops using it, even if it's currently up. The penalty then decays over time, with a configurable half-life, and once it drops below a reuse limit, the route comes back.

That's how trust works after inconsistency. If you're reliable sometimes and not other times, people stop routing through you, even on the days you're reliable. Your route is suppressed.

**What this predicts three things:**

1. **One flap doesn't suppress you.** Everyone drops a ball occasionally, and a single failure rarely ruins a relationship.
2. **Repeated flaps do.** It's the pattern, not the incident.
3. **You can't argue your way out of suppression.** A suppressed route doesn't come back because it announces that it's stable now. It comes back after enough time passes without new flaps. After you've broken trust, the fix is a stretch of boring, consistent behavior. Promises make it worse, because each broken promise is a new flap.

### Hello and dead timers

OSPF neighbors send hello packets to confirm they're still there. If a router doesn't hear a hello within the dead interval, it declares the neighbor down. And here's the important detail: **two OSPF routers with mismatched hello or dead timers won't form an adjacency at all.**

People have hello timers too. Some people need regular check-ins to feel the relationship is up. If they don't hear from you for a while, they start to assume something's wrong. Other people run long timers. They're perfectly comfortable going weeks without contact, and frequent check-ins can feel like pressure. Under stress, they may stop sending hellos entirely.

Put a short-timer person and a long-timer person together, and you get a predictable failure. One feels ignored. The other feels smothered. Neither is wrong. Their timers don't match.

**What this predicts:** make the timers explicit. "I'll send you a status every Friday" or "ping me if you haven't heard from me by Wednesday" sets the hello interval out loud, so nobody has to guess.

### Backdoor links

The org chart is the documented topology. The way work actually flows is different. There's always a backdoor link: the systems engineer who'll do your network team a favor because you helped them once, the person in finance who actually knows how procurement works. Those informal links carry a huge share of real traffic.

**What this predicts:** if you only use the documented paths, you'll be slow. If you only use the backdoor links, you'll create conflict with the people who own the official ones. Know both.

> **Where the analogy breaks:** On a router, you can run `clear ip route *` and rebuild the table from scratch. People can't. Old entries stick around, especially bad ones, and they don't age out on a timer. A route can also be "suppressed" in someone's head without them being aware of it. They just find themselves not quite getting to your requests. And unlike a routing protocol, people don't always share the same metrics. What makes you trustworthy in one person's table may barely register in another's.

## The theory behind it

### What trust is made of

The most widely used model of workplace trust comes from Roger Mayer, James Davis, and David Schoorman (1995). They define trust as a willingness to be vulnerable to someone else, to depend on them when you can't fully control what they'll do. And they break trustworthiness into three components:

- **Ability:** Can they actually do it? Do they have the skills and knowledge?
- **Benevolence:** Do they care about my interests, not just their own?
- **Integrity:** Do they stick to principles I find acceptable? Do they do what they say?

Think of it as a composite metric, like EIGRP's, which combines bandwidth and delay (and optionally load and reliability) into one number. A route can look good on one component and terrible on another. You might completely trust a senior engineer's ability and not trust them at all to have your back in a postmortem.

The model also includes a person's **propensity to trust**: their general starting assumption about other people. That's a device profile setting. Some people's default is permit-any and they adjust down. Others start at deny-all and need evidence.

Trust matters for real outcomes. A large meta-analysis found that trust in leaders was linked to better job performance, more willingness to go beyond the job description, and higher commitment and satisfaction (Dirks & Ferrin, 2002).

### Different breaks, different repairs

Not all trust failures are equal. Research on trust repair found that people respond differently depending on whether a violation looks like a failure of **competence** or of **integrity** (Kim et al., 2004). For competence failures, an apology tended to work better: owning the mistake signals you'll learn from it. Integrity failures were harder to repair, because people treat a single integrity violation as strong evidence about someone's character.

In network terms: a competence failure is a link that went down. It happens, and if you fix it and it stays up, people move on. An integrity failure is a router that advertised a route it didn't have. That's much harder to forget, because it means nothing it advertises can be fully trusted.

### Unwritten promises

People don't just track explicit promises. They track the ones they think were implied. Sandra Robinson's research on **psychological contracts** found that when employees believed their employer had broken an implicit promise, their trust dropped, along with their performance and their intention to stay (Robinson, 1996).

This happens between coworkers constantly. "I covered your on-call last month" turns into an implied promise you'd do the same. "We always loop each other in on changes" becomes a rule nobody wrote down. Break one of those and you take a trust hit you may not even know about.

### Attachment tendencies

Attachment theory started with John Bowlby's work on how children bond with caregivers (Bowlby, 1969). In the 1980s, Cindy Hazan and Phillip Shaver applied it to adult relationships, describing broad patterns: **secure** (comfortable with closeness and with independence), **anxious** (worried about whether others will be there, needing reassurance), and **avoidant** (uncomfortable depending on others, preferring distance) (Hazan & Shaver, 1987). Researchers have since looked at how these patterns show up at work, in how people relate to managers, handle feedback, and respond to stress (Harms, 2011).

This is the source of the hello timer analogy. People with more anxious tendencies tend to run shorter timers. People with more avoidant tendencies tend to run longer ones, and may stop sending hellos under stress.

> **Evidence check:** The trust model is strong and widely used. The research on competence vs integrity repair is solid. Attachment theory is well established for close relationships, and applying it at work is a younger, moderate-strength area. Use it as a lens for understanding mismatched check-in needs. Don't use it to label people. "She's anxiously attached" is a diagnosis, and you're not qualified to make it. "She seems to want more frequent updates than I give" is an observation you can act on.

### Informal networks

The idea that real work flows through informal relationships isn't new. David Krackhardt and Jeffrey Hanson described how mapping the actual advice and trust networks in a company reveals a very different structure from the org chart, and how those hidden networks explain a lot of what goes right and wrong (Krackhardt & Hanson, 1993).

## In the packet

At 8.3, a Message becomes a **Bid**: an attempt to reach someone that travels through a relationship, and that the receiver can turn toward or away from. The relationship decides whether it routes at all. In header terms, this is where receivers read **Src** and **Via**. The same Directive, delivered by someone with a good route to you and by someone with a dampened one, arrives as two different Messages.

The most common cross-layer failure that starts here is a negative cache entry that outlives the fix. A bad interaction gets cached at 8.3 as a grudge, and the grudge keeps routing traffic long after the original fault is gone. Worse, the same incident often gets cached at Layer 9 too, as a policy written in response, and the two caches keep each other alive. Chapter 34 covers caches, grudges, and how to clear them.

## Failure symptoms

| Symptom | Likely cause | Network equivalent |
|---|---|---|
| Your requests to one person always sink, even simple ones | Poor route in their table | Low-preference route |
| Someone has a strong opinion of you before you've worked together | Reputation arrived first | Route learned from a neighbor |
| People stop relying on you even when you're doing fine | Past inconsistency | Route suppressed by dampening |
| "You never tell me anything" vs "you're always checking up on me" | Different check-in needs | Hello timer mismatch |
| One bad interaction colors everything after it | Unrepaired trust break | Bad entry that never aged out |
| Work only moves when it goes through one specific person | Reliance on informal paths | Backdoor link carrying all traffic |
| A coworker cools on you and you don't know why | Broken unwritten promise | Silent route withdrawal |

## Show commands

```
layer8# show ip route <person>
! What's my entry for this person? Good route, bad route, or none?
! Where did I learn it? Direct experience, or something I heard?
! How old is it? Has anything changed since?
```

```
layer8# show bgp neighbors
! What's the state of my key working relationships? Established, idle, or flapping?
! Have I dropped anything with this person recently?
! Am I relying on a relationship I haven't maintained?
```

```
layer8# traceroute <message>
! Who did this message, opinion, or complaint pass through before it reached me?
! Did it change along the way?
! Who might have a route to me that I don't know about?
```

## Fixes

### Check the route source

Before you act on an opinion about someone, find out where it came from. If it's hearsay, give it a high administrative distance and go get some direct experience. One straightforward conversation can replace a bad learned route with a good connected one.

### Stop flapping

If people have stopped relying on you, the fix is consistency, not reassurance. Make smaller commitments and keep every one of them. Under-promise. Each kept promise lets the penalty decay a little. Each broken one resets the clock.

### Repair by type

- **Competence failure** (you dropped the ball, made a technical mistake): own it quickly and specifically, fix it, and say what you'll do differently. Then do that.
- **Integrity failure** (you said one thing and did another, or someone believes you did): an apology helps, but it won't be enough by itself. Expect repair to take time. Be boringly consistent, and be transparent about what you're doing.
- **Broken unwritten promise:** if someone cools on you and you don't know why, ask. "I feel like something shifted between us. Did I drop something?" You might find out about a promise you didn't know you'd made.

### Build routes before you need them

The worst time to meet the systems team lead is during an outage. Peer before the incident. Have coffee with people on teams you depend on. Help them when it's cheap. When the bad day comes, you'll have a route.

### Advertise your routes

If you've taken on new work, a new role, or a project from someone else, tell people. Don't let them route to you based on stale information. "I own this now, here's how I work, here's how to reach me" is a route advertisement.

### Set hello timers out loud

If you and someone else keep clashing about how often you talk, make it explicit. Agree on a cadence. It takes the guessing out, and it stops both sides from reading meaning into silence.

### If it doesn't work

You've been reliable for a month and the route still isn't back. Requests to that person still stall.

- **Expect dampening.** A suppressed route comes back only after its penalty decays, and asking "are we good?" every week counts as another flap. Keep being consistent and stop checking on it.
- **Settle for reachability.** You don't need a warm relationship. You need your requests to arrive and get worked. Put them in writing, make each one complete, and use the channel their team actually works from.
- **Add a static route, in the open.** If the work can't wait, route through someone they already trust, like a shared lead, and say so: "I've asked our team lead to sit in, so nothing gets lost between us." Be honest about it. Done quietly, it's a backdoor, and it costs you more trust.
- **If it's blocking real work,** it's a Layer 9 problem now: an assignment or an escalation path (9.2 and 9.4, Chapters 17 and 19). Take it there as a work problem, with dates and tickets, and keep the relationship out of the complaint.

> **Check your own stack:** Run `show ip route` on your opinions of the people you clash with most. How many of those routes did you learn directly? How many came from someone else?

## Scenario

Six months ago, Halvorsen's network team had an engineer, Derek, who made several changes that took down systems team servers without warning. He left the company. Nobody on the systems team was sorry.

Priya Nair inherits Derek's unfinished project: migrating the data center server VLANs to a new pair of switches. It needs the systems team's cooperation for every cutover window.

Priya does what she always does. She writes a clean, detailed change request and sends it to Grace Okafor's team for review. It sits for a week. She follows up. Another week. When a review finally comes back, it's full of questions that feel hostile, including one asking whether "the network team has considered the impact on production this time."

**The wrong first guess:** Priya decides the systems team is obstructive. Maybe Grace doesn't respect her. Her instinct, as someone who avoids open conflict, is to keep quietly sending better-documented requests and hope something changes. Her manager's instinct is to escalate to Grace's director. Both treat it as a process problem or a people problem.

**The actual fault:** Run `traceroute` on the hostility. It comes from the systems team's history with this project, not with Priya. Their routing table has an entry for "the VLAN migration project" learned from Derek, and it's heavily dampened. Priya's requests are arriving with Derek's project name on them, and nobody told the systems team that the owner had changed or that the approach would be different. Priya never advertised the new route.

There's also the phrase "this time," which points to an unrepaired integrity breach. In the systems team's table, the network team said changes were safe and then took servers down. That's a router advertising a route it didn't have.

**The fix:** Priya asks Grace for 30 minutes in person. She's nervous. It's not her natural mode. But she starts plainly:

"I've taken over the VLAN migration from Derek. I know it has history with your team. I want to tell you how I'm planning to run it, and I want to hear what went wrong last time so I don't repeat it."

Grace is surprised. Nobody's ever asked. She talks for 15 minutes about the changes that went in without notice and the weekend her team spent rebuilding a cluster. Priya listens, takes notes, and asks two follow-up questions.

Then Priya makes a small, specific commitment: every cutover will have a systems team engineer on the call, and nothing moves without their go. She also sets a hello timer: a short written update every Friday, whether there's news or not.

**Verification:** The first cutover goes smoothly, with Grace's engineer on the call. Priya sends her Friday update, every Friday, including the boring ones. By the third cutover, the change reviews take two days instead of two weeks, and the "this time" language is gone. The penalty decayed because there were no new flaps. The route came back.

> **Above your pay grade:** Damaged trust between coworkers is normal and fixable. Some things that look like trust problems aren't. If someone is retaliating against you for raising a concern, deliberately sabotaging your work, spreading false information about you, or consistently denying things you know happened, that goes beyond a bad route. Document what you see and take it to your manager or HR. See Chapter 2.

## Key takeaways

- Everyone keeps a routing table of the people they work with. It decides what happens to your requests before anyone consciously thinks about them.
- Check where your routes came from. Direct experience should beat hearsay, but often doesn't.
- Trust has three components (ability, benevolence, integrity), and they break and repair differently. Competence failures are easier to fix than integrity failures.
- Inconsistency gets you dampened. The way back is a stretch of boring reliability, not reassurance.
- Mismatched check-in needs are like mismatched hello timers. Make them explicit.
