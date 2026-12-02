# 9.7 Application: The Metric That Ate the Mission

*Strategy, Metrics, and Incentives*

Last quarter, every IT team at Halvorsen hit its targets. The network team's uptime was 99.95%. The systems team had fewer unplanned outages than ever. The helpdesk's time to close was its best in two years. The apps team delivered every release on its scheduled date.

The dispatch floor had its worst quarter in years.

Nobody lied. Every number was real. Each team measured its own piece and hit its own target, and the thing the company actually needed, trucks leaving on time, fell into the gaps between the scorecards.

That's 9.7. It's where the org decides what it's optimizing for, and it's often not what it says.

## What lives at this layer

- **Strategy.** What the org says it's trying to achieve, and what it actually prioritizes when it can't have everything.
- **Goals and metrics.** OKRs, KPIs, SLAs, scorecards: the numbers each team gets judged by.
- **Incentives.** Bonuses, promotions, recognition, and the quieter rewards, like which teams get praised in the all-hands.
- **Budgets.** Where the money goes is the strategy, whatever the slide says.
- **Competing priorities.** What happens when two goals both matter and there isn't room for both.

At 8.7 (Chapter 14), people's interests sat underneath their positions. Teams have interests too. They're usually written in their scorecards.

## Who owns this layer

- **Senior leadership** owns strategy and the big priority calls.
- **Whoever writes the scorecards** owns the incentives. That's often finance or HR, working with leadership, and sometimes it's a manager setting team goals.
- **You** own how your team uses its metrics day to day: whether a number is used to learn or to judge.

The common gap here: the people who set metrics are far from the work, and the people doing the work can see exactly how the metric will be gamed but have no say in it.

## The networking analogy

### Strategy is the QoS policy-map

A common way to describe incentives is as routing policy: the route-map that decides which path effort takes, whatever the protocol would choose on its own. At the level of the whole org, there's a sharper version.

When a link isn't congested, QoS doesn't matter. Everything gets through. QoS only does anything when there's more traffic than capacity, and then the policy-map decides what gets priority, what gets a guaranteed share, and what gets dropped first.

An org's real strategy works the same way. When there's enough of everything, every stated priority looks like it's being served. The real strategy shows up under congestion: when the budget gets cut, when two projects need the same people, when the quarter's ending and something has to give. Whatever wins then is the strategy. The mission statement is the marketing brochure. The policy-map is what the router actually does.

**What this predicts:**

1. **To find the real strategy, watch what wins under congestion.** Look at the last budget cut, the last crunch, the last time two priorities collided.
2. **A gap between stated and revealed strategy produces conflict.** People who follow the revealed strategy get accused of ignoring the stated one, and people who follow the stated one get surprised when it loses.
3. **Most of the time, nobody did this on purpose.** The policy-map was never written down. It accumulated, one decision at a time.

### Green dashboards over a red service

A classic monitoring failure: every component's health check passes. The switch ports are up, the servers respond to ping, the database is accepting connections, the load balancer reports its pool as healthy. And the application is broken for users, because the failure is in how those pieces work together, which no individual check tests.

That's why mature monitoring adds **synthetic transactions**: a probe that logs in and does what a user does, end to end. It measures the thing that actually matters.

The Halvorsen quarter at the top of this chapter is a green dashboard over a red service. Each team measured its own component. Nobody measured "trucks leave on time" across the whole chain, so nobody owned it.

**What this predicts:** when every team hits its targets and the service still fails, the metrics are per-hop. You need at least one end-to-end measure that several teams share, so that the gaps between them belong to someone.

### Marking your SLA probes as priority traffic

Here's a quiet way to make a network look great. Your SLA probes measure latency and loss between sites, and the reports go to leadership. If you put the probe traffic into the priority queue, the probes sail through even when the link is congested. The reports show excellent latency. Real application traffic, sitting in the default queue, suffers. Every number on the report is accurate. It just stopped measuring what it was meant to measure.

Nobody has to be dishonest for this to happen. Someone might mark the probes as priority for a perfectly good reason, like making sure monitoring survives congestion. But once those probes become the number people are judged on, there's every incentive to leave it that way.

**What this predicts:** any metric that becomes a target will eventually start measuring how well people hit the target, rather than what it was meant to measure. Expect it, design for it, and check your metrics against reality now and then.

> **Where the analogy breaks:** Routers execute policy exactly. Orgs don't. People can see the policy, argue with it, work around it, and sometimes deliberately serve the stated strategy at their own cost. Metrics also shape behavior in ways a QoS policy never could: people change what they pay attention to, what they report, and eventually what they think their job is. And unlike a policy-map, an org's real priorities are rarely written down anywhere, so you have to infer them from behavior.

## The theory behind it

### Rewarding A while hoping for B

Steven Kerr's 1975 paper, "On the folly of rewarding A, while hoping for B," is one of the most-cited papers in management, mostly because its title describes almost every organization (Kerr, 1975). His examples come from government, medicine, universities, and business, and the pattern is always the same: the org says it wants one thing, rewards something else, and is then surprised to get what it rewarded.

IT is full of examples. Orgs hope for stability and reward heroics during outages. They hope for knowledge sharing and promote the person nobody else can replace. They hope for problem prevention and measure how fast tickets close.

### When a measure becomes a target

The economist Charles Goodhart observed, in a paper about monetary policy, that a statistical relationship tends to break down once it's used for control (Goodhart, 1975). The popular version, "When a measure becomes a target, it ceases to be a good measure," is actually the anthropologist Marilyn Strathern's restatement (Strathern, 1997). Around the same time as Goodhart, the social scientist Donald Campbell made a similar point about social programs: the more a number is used to make decisions about people, the more pressure there is to corrupt it, and the more it ends up distorting the work it was supposed to measure (Campbell, 1979).

### Information vs motivation

Robert Austin's work on measurement in organizations adds the most practical distinction in this chapter. Measurement used for **information**, to understand what's happening and improve, tends to be fairly safe. Measurement used for **motivation**, tied to rewards, rankings, or punishment, invites distortion, especially when the measure can't capture everything that matters about the work (Austin, 1996). Jerry Muller's survey of metric fixation across healthcare, education, policing, and business reaches a similar conclusion: metrics work best as tools for the people doing the work, and worst as tools for judging them from a distance (Muller, 2018).

### Paired metrics

The DORA research program offers a useful pattern for IT. It measures software delivery with four metrics that are meant to be read together: two about speed (deployment frequency and lead time for changes) and two about stability (change failure rate and time to restore service) (Forsgren et al., 2018). Pushing one up at the expense of the others shows up immediately. Pairing a speed metric with a stability metric is one of the simplest defenses against gaming.

> **Evidence check:** Goodhart's Law and Campbell's Law are well-known observations backed by many real examples, not controlled studies. Kerr's paper is an argument built from cases. Austin's distinction between informational and motivational measurement is well reasoned and widely accepted. The DORA metrics come from large-scale survey research.

## In the packet

At 9.7, a Rule arriving from outside the org becomes an **Objective**: the org's goal for it, and the metric it'll be judged on. This is the handoff point between Layer 10 and Layer 9. In header terms, 9.7 sets the org's stated **DSCP**, and every trust boundary below it gets to re-mark it.

The most common cross-layer failure that starts here is re-marking. A regulator marks a Rule as critical. The org's risk appetite re-marks it at 9.7. Each manager with a queue to protect re-marks it again. By the time it reaches an engineer, the stated priority says "critical" and the resourced priority says "whenever you get to it." Goodhart's Law adds a twist: when the Objective is a metric, the org starts optimizing the number instead of the Rule's purpose. Chapter 34 covers re-marking across trust boundaries.

## Failure symptoms

| Symptom | Likely fault | Network equivalent |
|---|---|---|
| Every team hits its target, the service still fails | Per-hop metrics, nobody owns end to end | Green component checks over a broken application |
| The mission statement says one thing, budget cuts say another | Stated vs revealed strategy | Brochure vs policy-map |
| A metric keeps improving while the work it measures gets worse | Goodhart | SLA probes in the priority queue |
| Two teams fight, and both are doing exactly what they're scored on | Conflicting objectives | Two route-maps pulling traffic opposite ways |
| People hide problems that would hurt their numbers | Measurement tied to punishment | Suppressed logging |
| Heroics get praised, prevention doesn't | Rewarding A while hoping for B | Graphing outages fixed, not outages avoided |

## Show commands

```
layer9# show policy-map
! What won the last time two priorities competed for the same people or money?
! What got cut first in the last budget squeeze?
! Does that match what leadership says matters most?
```

```
layer9# diff metrics outcomes
! What is each team in this conflict measured on?
! If every team hits its targets, does the thing the business needs actually happen?
! Who owns the end-to-end result?
```

```
layer9# debug incentives <team>
! What gets this team praised, promoted, or paid?
! What would someone do to hit this number without doing the work it's meant to measure?
! Is that already happening?
```

## Fixes

### What you can do

**Read the other team's scorecard.** Before your next fight with another team, find out what they're measured on. It's often the fastest way to understand a position that makes no sense from your side. Their interests are written in their KPIs (8.7, Chapter 14, covers interests and positions).

**Ask the gaming question before adopting a metric.** For any new metric on your team, ask: "What's the easiest way to hit this number without doing the real work?" If there's an easy answer, someone will find it, probably without meaning to.

**Pair your metrics.** Never measure speed alone or stability alone. Pair time to close with reopen rate, or deployment frequency with change failure rate, so improving one at the expense of the other shows up.

**Use metrics for learning inside your team.** Even if the org uses numbers to judge, your team can use them to ask questions. Review the numbers together, ask what they're telling you, and say out loud when a number looks good for the wrong reason.

**Add an end-to-end view.** If you depend on other teams to deliver a service, propose one shared measure of the whole service. Even an informal one, like a weekly check of whether dispatch had any IT-caused delays, gives the gaps an owner.

**Name the gap between stated and revealed strategy, carefully.** "We say customer experience is the top priority, but in the last two budget cycles, cost reduction won every time. Which one should we plan around?" is a fair question. Asked respectfully, it helps leaders who may not have noticed.

> **Check your own team:** What does your team praise? If the answer is the person who stayed up all night fixing the outage, and never the person whose work meant there wasn't one, your team is rewarding A while hoping for B.

### What to escalate

- **Conflicting objectives between teams.** If two teams are measured on things that put them in direct conflict, only whoever set both scorecards can fix it. A shared objective is often the fix.
- **Metrics tied to pay that are driving gaming.** Changes to bonuses and formal scorecards belong to leadership and HR. Bring evidence of the distortion and a proposed alternative.
- **Strategy conflicts at the top.** When two executives have set incompatible priorities, the people below them will fight forever. The escalation has to reach someone above both.
- **Pressure to falsify.** See the callout below.

> **Swap test:** In the scenario below, would a different set of helpdesk techs have found the same workaround? Yes. The scorecard rewarded a low reopen rate, opening a new ticket was faster and perfectly allowed, and nobody was checking for duplicates. Any team scored this way would have drifted the same direction.

## Scenario

A year ago, after Beverly Shaw's invoice approval add-in failed four times in one month, Tomás Herrera added a **reopen rate** metric to the helpdesk's scorecard, so a problem that kept coming back would show up as a problem instead of as four quick wins. (Chapter 41 tells that story.) It worked. In the first two months, the reopen rate flagged two other recurring problems.

Then Dana's quarterly team recognition started including it. The techs with the lowest reopen rates got called out at the IT all-hands, and it became part of how helpdesk performance was discussed in reviews.

A year later, the helpdesk's reopen rate is excellent. It's almost zero.

Sam Ortiz notices something odd while working a ticket. A user in the warehouse has a scanner that drops off Wi-Fi. Sam finds three earlier tickets from the same user, about the same scanner, each one opened fresh, each one closed with "reconnected device, working." None of them is a reopen. They're new tickets.

**The wrong first guess:** Sam's first read is Layer 8, and integrity at that: some of his colleagues are gaming the metric on purpose. He's uncomfortable, and he isn't sure whether to tell Tomás or keep quiet.

**Swap test:** Sam tells Tomás, carefully. Tomás pulls a report: same user, same symptom, within 30 days. The pattern isn't one or two people. Almost every tech on the team does it, including Sam, twice, without noticing. When a user calls back about something, opening a new ticket is faster than finding the old one, nothing in the process says not to, and a new ticket doesn't hurt your reopen rate. Some of the techs genuinely believe a new occurrence is a new ticket. Nobody decided to cheat. The metric became a target, and the work drifted to fit it.

That's Goodhart, and it's also Greiner (Chapter 15): the fix for last year's problem became this year's.

**What Tomás can do:** He sets up the duplicate report as an **information** metric, reviewed by the team every two weeks, not tied to anyone's recognition. In the first review, it surfaces three recurring problems that had been hiding as fresh tickets, including the warehouse scanners, which turn out to be on an old firmware version with a known roaming bug. He also changes the helpdesk guidance: if a user is calling about something they've called about before, link it to the earlier ticket, even if that counts as a reopen. He says, at the team meeting, that a reopen caught honestly is a good thing.

**What gets escalated:** The recognition and review criteria belong to Dana. Tomás brings her the duplicate report, the three hidden problems, and a proposal: keep the reopen rate as information, pair time to close with a small monthly sample of users confirming the fix actually worked, and stop ranking individuals on either one. Dana's first reaction is that the reopen rate was a good idea. Tomás agrees: it was, until it was a target. She takes the proposal to Linda, who approves it for the next quarter.

**Verification:** Over the next two months, the reopen rate goes up, which Tomás had warned Dana it would. The number of recurring problems found and fixed goes up too. The warehouse scanner tickets stop after the firmware update. And Sam, who was worried he'd be seen as the person who reported his colleagues, gets thanked at the team meeting for spotting a pattern, which is how the helpdesk's local culture (9.6) learns that noticing a bad number is a good thing.

> **Above your pay grade:** Metrics pressure is normal. Pressure to falsify isn't. If you're being asked to change records, misreport incidents, backdate tickets, hide outages from customers or auditors, or skip safety or compliance steps to make a number look right, that's not a metric design problem. Don't do it, write down what you were asked and by whom, and take it to HR, compliance, or your ethics hotline. See Chapter 2.

## Key takeaways

- An org's real strategy is its QoS policy-map: what wins under congestion. Watch the last budget cut or crunch to find it.
- When every team hits its targets and the service still fails, the metrics are per-hop. Add a shared end-to-end measure so the gaps belong to someone.
- When a measure becomes a target, it stops measuring what it was meant to. Ask the gaming question before adopting any metric, and pair speed with stability.
- Measurement used for information is fairly safe. Measurement tied to rewards and rankings invites distortion.
- Teams' interests are written in their scorecards. Read the other team's before you fight.
