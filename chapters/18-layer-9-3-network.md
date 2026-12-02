# 9.3 Network: The Invisible Org Chart

*Power and Influence*

Your proposal went well. Your manager liked it. The meeting nodded along. Someone said, "This makes a lot of sense." You walked out feeling like it was done.

Three weeks later, it's not done. It's not rejected either. It's just not happening. When you ask, you get "it's still being looked at" or "timing isn't right." Nobody said no. Nobody seems to know who would.

A month after that, you find out by accident that the real decision was made in a five-minute hallway conversation between two people who weren't in your meeting. One of them isn't even in your reporting chain.

The org chart told you where the decision lived. The org chart was wrong. Or, more precisely, the org chart was one routing table, and the org was running another.

That's 9.3.

## What lives at this layer

9.3 is about how influence and decisions actually travel through the organization. It answers one question: when something needs deciding, where does it go, and whose answer wins?

- **Formal authority:** titles, reporting lines, and approval limits. The documented routes.
- **Informal influence:** expertise, relationships, reputation, and control of information. The learned routes.
- **Sponsors, blockers, and connectors:** the people who carry a proposal, the people who can stop it, and the people everything passes through.
- **Decision paths:** the actual route a decision takes, hop by hop.

You've met a routing table already, at 8.3 (Chapter 10). There, it lived in one person's head: their record of you, deciding what happens to your requests. At Layer 9, the routing table is **distributed**. Every manager, lead, and long-tenured engineer holds a piece of it, nobody holds the whole thing, and a decision has to route through several pieces to get made.

## Who owns this layer

Nobody fully, and that's most of the problem. Senior leadership owns formal authority: reporting lines, approval limits, budgets. Informal influence is earned by individuals and owned by no one. You own your own advertisements: who knows what you're working on. So most fixes in this chapter are things you do yourself, and the escalations are about getting formal authority to match reality where the gap is causing harm.

## The networking analogy

### The org chart is a floating static route

Most networks learn their paths dynamically, from neighbors, and adjust as things change. Sometimes you also configure a **floating static route**: a static route with a deliberately high administrative distance, so it loses to anything the dynamic protocol learns. It sits in the config doing nothing until the dynamic routes disappear. Then it gets installed and carries traffic until they come back.

In a lot of organizations, the org chart works exactly like that. Day to day, decisions route dynamically, through expertise, relationships, and who people trust. The formal hierarchy sits underneath as a backup, and it only gets installed when the dynamic routes fail, usually because people disagree and can't settle it themselves. That's when someone says, "Let's take this to the director."

And when several sources advertise a route to the same decision, the org installs the one with the lowest administrative distance. At 8.3, administrative distance was about where you learned something about a person. Here, it's about **which source of authority wins**. Say you want to replace the monitoring platform. Your manager is for it, the senior architect thinks the current one is fine, and finance's cost model says it isn't a priority. Three routes to one decision. The catch is that the ranking is **local config, not the org chart**, and it usually differs by kind of decision: money routes one way, technical design another, security risk a third.

**What this predicts:**

1. **If you're invoking formal authority, your dynamic routes are probably down.** Escalating through the hierarchy works, but it's slower and cruder, and it tells everyone the relationship routes failed.
2. **The org chart matters most in a crisis.** Conflicts, outages, and reorgs are exactly when the floating static route gets installed.
3. **Before you pitch anything, find the lowest-AD source for this kind of decision.** A great proposal advertised by a high-AD source usually loses to a mediocre one advertised by a low-AD source. (In some orgs, like a military unit, the static route wins every time. That's part of the org profile, Chapter 15.)

### Null routes: where proposals go to die

A static route pointing at `Null0` sends matching traffic into a black hole. If the interface has `no ip unreachables` configured, the router doesn't even send an ICMP message back. The sender never hears anything, and from their side, it looks exactly like a slow network.

Some proposals hit null routes. Nobody rejects them, because rejecting would mean someone owning the "no." They vanish into "still being looked at." Often it isn't deliberate. The proposal reached a hop that didn't have the authority to approve it and didn't want to be the one to kill it, so it sat there.

**What this predicts:** a proposal that disappears without a no isn't slow. It's blackholed. Resending it louder doesn't help, any more than retransmitting into a null route does. You have to find the hop where it's being dropped, which means tracing the path (Chapter 37).

> **Where the analogy breaks:** Routing tables don't hold grudges, and they don't decide whether they like you. People do both. And you can view a router's whole table with one command. In an org, the people with the most influence often don't fully know they have it, and the people who think they have it are sometimes wrong. You're always working from a partial, out-of-date copy of the table.

## The theory behind it

### Where power comes from

The classic framework comes from John French and Bertram Raven, who described five bases of social power (French & Raven, 1959). Raven later added a sixth (Raven, 1965). Each base is a different reason someone's opinion counts.

| Base | What it is | IT example |
|---|---|---|
| Legitimate | Authority from a role or title | The director who can approve the budget |
| Reward | Control over things people want | The manager who decides training budgets and on-call swaps |
| Coercive | The ability to impose costs | The CAB chair who can push your change to next week |
| Expert | Knowledge others depend on | The only engineer who understands the storage platform |
| Referent | Respect people want to be associated with | The senior engineer everyone listens to because they've earned it |
| Informational | A reason or evidence that changes minds on its own merits | The engineer whose packet capture settles the argument |

The useful insight for most IT people is that **legitimate power is only one of six.** Individual contributors often hold a lot of expert and informational power, and some build referent power over years. That's why a senior engineer with no direct reports can effectively veto a director's technical decision.

> **Evidence check (E2):** French and Raven's framework is one of the most widely cited in organizational behavior, and it holds up well as a way to think about where influence comes from. Measuring the bases precisely has been harder, and early field studies had real methodological problems (Podsakoff & Schriesheim, 1985). Use it as a lens, not a measurement tool. The informal network research below is on firmer ground.

### Powerlessness corrupts too

Rosabeth Moss Kanter made an argument in 1979 that's especially useful for techs who are frustrated with their managers. She described power as the ability to get things done, and argued, from her research inside large companies, that managers without real power often become controlling and rules-bound, focused on small details, because the small details are the only things they can control (Kanter, 1979). She called it a power failure in management circuits, which is a phrase any network engineer can appreciate.

That changes how you read a lot of manager behavior. The manager who scrutinizes every change request may not distrust you. They may have no upstream route: no budget authority, no seat in the meeting where priorities get set, no real way to deliver what their team needs. So they filter locally, because it's the only lever they have.

**What this predicts:** when a manager seems obstructive, check their routing table before you judge them. Sometimes the most useful thing you can do is help them get an upstream route, by giving them the data and the write-up they need to make the case above them (Chapter 40).

### The networks behind the chart

David Krackhardt and Jeffrey Hanson showed that mapping who people actually turn to reveals a structure very different from the org chart. They distinguished an **advice network** (who people go to for help), a **trust network** (who they confide in), and a **communication network** (who talks to whom about work) (Krackhardt & Hanson, 1993). For 9.3, the advice network matters most: when a decision needs expertise, it routes through the advice network, and the person at its center often has more say than anyone with a title.

Rob Cross and Andrew Parker found that a small number of central connectors carry a large share of an organization's information flow, and they're often not senior: a long-tenured engineer, an executive assistant, a lead who's worked in three departments (Cross & Parker, 2004). If a connector doesn't know what you're working on, much of the org won't either.

## In the packet

At 9.3, a Directive picks up its **Mandate**: whose weight is behind it. Strictly, a Mandate doesn't change what the Directive says. It works more like a route attribute, deciding how far the Directive can reach. A security policy with the CISO's name on it routes easily through the security team and may stall at the edge of a budget she doesn't control.

The header field that shows it is **Via**: who the Directive really came from, and who it passed through on the way. Sponsors work like policy-based routing. A Directive that matches a senior leader's policy skips the normal lookup, the normal queue, and sometimes the normal review. That's not corruption. It's how most significant things get done in most orgs. But it means that when a decision ignores the usual process, the first thing to look for is the policy match: whose name is in the Via field?

The most common cross-layer failure that starts here is the Via field getting stripped. "Leadership decided" and "the business wants this" are what a Directive looks like after many sources have been hidden behind one address, the way PAT hides many hosts behind one IP. You can't reply to a source you can't see. Chapter 33 covers how that breaks things, and how to restore the field.

## Failure symptoms

| Symptom | Likely fault | Network equivalent |
|---|---|---|
| Approved in the meeting, never happens | The real decision point is somewhere else | Route installed on one router, never propagated |
| Nobody says no, nothing moves | The proposal reached a hop that won't own the decision | Null route with unreachables off |
| Your manager's yes doesn't mean anything | Formal authority is the backup path here | Floating static route |
| Decisions stall when one person is out | Too much routes through one connector | Single point of failure on the path |
| Someone's pet project jumps the queue | A sponsor's Mandate | Policy-based routing |
| The same idea succeeds or fails depending on who suggests it | Different administrative distance by source | Lowest AD wins |
| A manager controls tiny details and won't delegate | Possible powerlessness | A router with no upstream route, filtering locally |

## Show commands

```
layer9# show ip route decision <topic>
! Who actually decides this kind of thing? Not who's supposed to. Who does?
! When two people disagree about it, whose view wins: title, expertise,
!   budget, or relationships?
! How did the last decision like this actually get made?
```

```
layer9# diff org-chart actual-paths
! Who do people go to for advice on this, regardless of title?
! Who has to be "okay with it" without being on any approval list?
! Who's in every important conversation but nowhere on the chart?
```

```
layer9# show ip route | include Null0
! Which proposals in the last year disappeared without a no?
! What did they have in common? Same budget line? No sponsor?
!   Same team's sign-off?
```

## Fixes

### What you can do

**Map before you pitch.** One of the most useful questions in this chapter is one you can ask your manager: "Who else should I talk to before this goes forward?" Most managers know the answer. Most people never ask.

**Pre-wire the decision.** Talk to the low-AD sources one on one, before the meeting. People rarely support a proposal they first see in front of an audience, especially one that affects their team. A meeting where everyone has already seen the proposal and been heard confirms a decision. A meeting where it's a surprise defers one.

**Use the power you actually have.** Most readers have more expert and informational power than they use. Share what you know, keep the connectors current, and be the person whose data is always right. Referent power comes later, from a long run of being reliable: 8.3's route dampening, scaled up.

**Find a sponsor for things that matter.** If your work keeps losing in the normal queue, someone with legitimate or reward power needs to carry it. Ask directly, and be open with everyone about who's backing what. A sponsor isn't a backdoor. It's a policy route everyone can see.

**Treat blockers as people with interests.** A blocker is usually protecting something: their team's workload, a past bad experience, an audit finding, a budget. Find out what (8.7, Chapter 14, covers interests and positions). A blocker whose interest you address often becomes your strongest supporter.

**Don't build shadow routes.** Going around a decision's owners creates exactly the conflict this book is trying to fix, even when it works. Use the informal paths to understand and to pre-wire. Don't use them to bypass owners.

> **Check your own team:** Run `show ip route | include Null0` on the requests that come *to* your team. Requests your team never formally rejects, but never quite gets to, are someone else's black hole.

### What to escalate

- **Informal vetoes that should be formal.** If one person or team has to bless every decision of a certain kind but isn't on any approval list, that's a missing decision right (9.5, Chapter 20). Escalate to make it formal. It's fairer to them, too: they get a predictable seat instead of an exhausting, invisible one.
- **Managers without upstream routes.** If your manager can't deliver because they've no real authority over what they're accountable for, that's a structural fault. Help them write it up.
- **Decisions routing around required controls.** If the real decision path skips an approval that exists for a reason, like a security review or a financial control, that's not a political quirk. It's a risk, and it goes to whoever owns the control.

Frame these structurally, never personally. "Decisions about monitoring tools keep stalling because the systems team has to approve them informally but isn't in the formal review" will get a hearing. "Grace has too much influence" won't, and it shouldn't.

> **Swap test:** In the scenario below, imagine Grace left and someone equally good replaced her. Would network proposals that touch the servers still need the systems team's informal blessing? Almost certainly. Her team carries the impact, and after past incidents, it has earned the right to be asked. So Grace's influence is a symptom. The fault is a decision right that exists in practice and nowhere on paper. Informal power usually fills a gap in formal power.

## Scenario

It's year two at Halvorsen. Priya Nair has wanted a proper network monitoring platform for two years. The current setup is SNMP polling and a few scripts, and in the last major outage, it took 40 minutes to work out which link had failed. She writes it up: a platform at about $40,000 a year, with better visibility, faster troubleshooting, and fewer blind spots.

Dana Kowalski, her manager, likes it. "Put it in for the budget review." Priya does. It doesn't make the cut: "deferred to next cycle." The next cycle, she submits it again with more detail: "not this year." Nobody ever says no, and nobody explains why.

**The wrong first guess:** Priya's first read is Layer 8: maybe Dana isn't really backing her. She considers going around Dana to Linda Park, the director, which would damage the one route she definitely has.

**The swap test:** Priya asks around and finds she isn't alone. Two other engineers' tool requests died the same quiet death over the last two years, while the applications team's tool requests get approved regularly. Different people, same pattern. That's Layer 9.

**Tracing the path:** Instead of resubmitting, Priya asks Dana the question she should have asked first: "How does the budget review actually work, and who else should I talk to?"

Dana explains. She submits a ranked list to Linda. Linda builds the IT capital plan with Farah Siddiqui, the finance business partner. Dana doesn't attend that meeting. Her yes was real, but it was one line on a list in a room she isn't in. (Kanter would recognize it: Dana is accountable for her team's tools and has very little say over whether they get funded.)

Priya books 20 minutes with Farah, framed as "I'd like to understand how you evaluate requests so I can submit better ones." Farah is glad to explain. Her model ranks requests by what they reduce, whether cost, risk, or downtime, with a number attached. "Better visibility" scores close to zero. She isn't against monitoring. She has nothing to put in the column. That's the null route.

Then Tomás Herrera, who's been at Halvorsen longer than almost anyone and talks to every team, mentions something in passing. Whenever a request touches the servers, Linda asks Grace Okafor, the systems lead, "Is this going to cause us problems?" Grace isn't on any approval list. But after some bad experiences with network changes, her answer is effectively a veto. Priya's platform would put agents on every server, and Grace has never heard of it.

**The fix:** Priya pre-wires, starting with the lowest-AD source for anything that touches servers.

She meets Grace first and asks what would make a monitoring platform useful or dangerous for the systems team. Grace's interest is specific: during outages, her team gets blamed while they wait for the network team to rule things out, and they have no visibility of their own. Priya makes the design agentless where possible, with shared dashboards for the systems team, and Grace goes from unaware to interested.

Then Priya rewrites the proposal in Farah's currency: outage hours from two years of postmortems, the average time spent identifying the failed component, and what that cost in dispatch downtime and after-hours staffing. Every number comes from Halvorsen's own records, with her working shown, and a phased rollout cuts the first year's cost.

Dana submits it, noting that the systems team supports it. Linda asks Grace the usual question, and this time Grace says, "We want this."

**What Priya escalates:** She and Dana take one structural point to Linda. Any tool that touches the servers needs the systems team's approval in practice, but they aren't part of the review, so they get asked at the last minute and everyone else gets an unpredictable veto. Linda adds the systems team as a formal "consulted" party for infrastructure tool reviews. An informal veto becomes a predictable step.

**Verification:** Phase one is approved in the next cycle. Farah asks Priya to walk her through the next infrastructure request before it's submitted, a route Priya never had before.

> **Above your pay grade:** Reading and working with power is normal. Abuse of power isn't. If you're being pressured to bypass a control, threatened for raising a concern, offered something in exchange for a decision, or retaliated against for disagreeing with someone senior, that's not a routing problem. Write down what happened, when, and who was involved, and take it to HR, your ethics or compliance hotline, or another formal reporting channel. If your org has a union, your representative can help too. Chapter 2 has the full list.

## Key takeaways

- The org chart is one routing table, and the org runs another. In many orgs, formal authority is a floating static route that only takes over when the dynamic routes fail.
- Sources of authority have different administrative distances, and the ranking changes by kind of decision. Find out who wins for *this* kind before you pitch.
- Proposals that vanish without a no are blackholed, not slow. Trace the path instead of resending.
- A Directive's Mandate decides how far it can reach. When something skips the normal process, look at the Via field for the sponsor.
- Informal power usually fills a gap in formal decision rights. When it's causing harm, escalate to make it formal, and frame it structurally, never personally.
