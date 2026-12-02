# 9.1 Physical: The Incredible Shrinking Headcount

*Capacity and Placement*

Two managers are in your director's office, and it's getting tense. One needs the team's two contractors for a migration that's due in four weeks. The other needs the same two contractors for a refresh that's already slipped once. Each one has a good case. Each one is starting to sound a little sharp. Afterwards, both of them will tell their teams the other one is impossible to work with.

Here's what nobody in that room said out loud: there are two contractors and three contractors' worth of work. Somebody was always going to lose. The only open question was whether that got decided on purpose, or got decided by whoever argued harder.

That's 9.1. Before anything else in the org can work, there has to be enough power on the wire.

## What lives at this layer

9.1 is the physical substrate of the org: the stuff that gets counted and budgeted.

- **Headcount.** How many people, with which skills, on which teams.
- **Budget.** Money for staff, contractors, tools, and hardware.
- **Time.** Calendars, change windows, on-call rotations, and the hours in a week.
- **Tools.** The platforms and access people need to do the work.
- **Placement.** Where people sit: on-site, remote, hybrid, and which site.
- **Load.** How much work is being pushed through all of the above.

The common thread is that everything here is finite. Every conflict at 9.1 comes back to the same thing: more demand than supply, and no clear rule for who gets what.

## Who owns this layer

- **Finance and senior leadership** own the totals: headcount approvals, budgets, and the capital plan.
- **Directors** usually decide how those totals get split between teams.
- **Team leads and managers** own how their slice gets spent, and they're the ones who can see when it's running out.

The usual gap: the people who can see the shortage aren't the people who can fix it, and the people who can fix it often can't see it. Much of the work in this chapter is making capacity visible to the people who own the totals.

## The networking analogy

### The PoE budget

A PoE switch has a power budget, a fixed number of watts it can deliver across all its ports. Plug in phones, access points, and cameras, and each one draws its share. As long as the total stays under the budget, everything works and nobody notices.

When demand exceeds the budget, the switch has to choose. Many platforms let you set a priority for each port, so that when power runs short, the lowest-priority devices get shed first. If nobody configured priorities, the switch falls back to a default, often something like port order, which means the device that loses power is the one that happens to be plugged into the wrong port.

Orgs run power budgets constantly. Headcount and money get allocated across projects, and everything works until the total demand exceeds the budget. Then something gets shed. If leadership has set priorities, the shedding is predictable and people can plan around it. If they haven't, it's decided by the org's default, which is usually some mix of who escalated first, who argued hardest, and whose sponsor is more senior.

**What this predicts:**

1. **Two teams fighting over the same resource are often a PoE budget with no priorities set.** It feels personal because the default shedding rule is "whoever pushes harder wins," which makes everyone push harder.
2. **The fix is a priority decision,** made by whoever owns the budget, before the power runs out. A better argument won't do it.
3. **The decision will disappoint someone.** That's not a sign it was the wrong decision. It's a sign the budget was oversubscribed.

### Oversubscription

Access switches are almost always oversubscribed. Forty-eight 1 Gbps ports feeding two 10 Gbps uplinks is 48 Gbps of possible demand on 20 Gbps of uplink, a 2.4:1 ratio. That's fine, because not everyone transmits at full rate at the same time.

Shared IT teams run oversubscribed too. The network team, the helpdesk, and the security reviewer are each serving many more people than they could serve simultaneously, on the assumption that demand will spread out. Usually it does.

Then something causes **correlated demand**: month-end, a merger, a major outage, an audit, the start of a school year. Everyone transmits at once. The uplink saturates, queues build, and suddenly every team is fighting for the same shared people.

**What this predicts:** conflict at 9.1 spikes at predictable times. If your org has a month-end crunch, a fiscal year-end, or a big integration coming, you can predict the fights. Plan capacity, or at least priorities, for the peak, not the average.

### Utilization and the queue

Every network engineer knows that a link at 95% utilization isn't "efficiently used." It's a link with deep queues, high latency, and drops. Latency doesn't climb steadily with load. It stays low for a long time and then goes vertical.

Queueing theory explains why. In a simple queue, the expected wait time grows roughly in proportion to utilization divided by idle capacity (Kingman, 1961). The practitioner version, popularized for IT in *The Phoenix Project*, is that wait time is roughly the percentage busy divided by the percentage idle (Kim et al., 2013). At 50% busy, that ratio is 1. At 80%, it's 4. At 90%, it's 9. At 95%, it's 19.

So a team running at 95% utilization doesn't take a little longer than a team at 80%. Requests wait about five times as long. And in an org, long waits turn into escalations, escalations turn into pressure, and pressure turns into conflict.

**What this predicts:** a team that's "fully utilized" has a queue that's about to become everyone's problem. Slack isn't waste. It's the headroom that keeps latency down.

> **Where the analogy breaks:** People aren't watts, and an overloaded team doesn't just drop packets. People get exhausted (8.1, Chapter 8), make mistakes, and eventually leave, which cuts the budget further. Shedding work is also messier than shedding a PoE port: half-finished projects leave debris. And slack is much harder to defend in an org than on a link, because on a spreadsheet, idle capacity looks exactly like waste.

## The theory behind it

### Queueing and slack

The queueing result above is math, and it applies to any system where work arrives at variable times and takes variable time to serve: routers, call centers, hospital emergency rooms, and IT teams (Kingman, 1961). The more variable the work, the worse the effect at high utilization. IT work is very variable.

Tom DeMarco made the management case in a book called *Slack*: organizations that drive everyone to full utilization lose the ability to respond to change, because nobody has time to do anything that wasn't already planned (DeMarco, 2001). For IT, "anything that wasn't already planned" includes incidents, which is to say a large part of the job.

### Adding people takes time

Fred Brooks observed that adding people to a late software project makes it later (Brooks, 1975). New people need to be trained by the people who are already overloaded, and every new person adds communication paths. With *n* people, there are *n(n-1)/2* possible pairs. Five people have 10 paths. Ten have 45.

The general lesson for 9.1: headcount relief has latency. Approving a new hire doesn't add capacity this month. It usually reduces it for a while. Conflicts that need relief now can't wait for hiring.

### Distance changes who talks to whom

Thomas Allen studied engineering organizations in the 1970s and found that how often people communicated dropped off sharply with physical distance, even across short distances within a building (Allen, 1977). People on the same floor talked. People two buildings away mostly didn't.

Remote work changes the shape of that rather than removing it. A large study of Microsoft employees during the shift to firm-wide remote work found that collaboration networks became more static and more siloed, with fewer connections across groups, and that communication shifted toward asynchronous channels (Yang et al., 2022).

For conflict, the important part is the cross-group ties. Those weak ties are the backdoor links that smooth over friction between teams (8.3, Chapter 10, covers how much informal links carry). When placement changes, they're the first thing to go, and seams that used to be fine start to grind.

> **Evidence check:** The queueing math is solid; how closely real teams follow it varies, but the shape of the curve holds. Brooks's law is an observation from experience, widely accepted in software. Allen's work is old but well replicated in spirit, and the Yang et al. study is large and recent, though it covers one company during an unusual period.

## In the packet

At 9.1, the last step before a Directive reaches a person, it picks up its **Allocation**: the people, hours, budget, and tools actually committed. In header terms, this is where **DSCP** gets settled. Every header above 9.1 can mark a Directive as critical, and 9.1 decides what's actually resourced. When the two don't match, the stated priority is a marking nobody honors.

The most common cross-layer failure that starts here is the unfunded Directive. It has an Objective, a Decision, an owner, and a channel. It looks complete in every log. And it arrives at Layer 8 with no Allocation, so a person has to carry it out of time they don't have, which is how a Layer 9 fault turns into an 8.1 one: exhaustion, dropped balls, and eventually a Layer 8 conflict about who's not pulling their weight. Chapter 31 follows a Directive down the stack and shows where this happens.

## Failure symptoms

| Symptom | Likely fault | Network equivalent |
|---|---|---|
| Two managers fighting over the same people | Oversubscribed budget, no priorities | PoE budget exceeded, no port priority |
| Conflict spikes at month-end, year-end, or during a project | Correlated demand | Everyone transmitting at once on an oversubscribed uplink |
| Requests wait weeks for "a quick five-minute job" | Team near full utilization | Deep queues at 95% |
| Everything's urgent, nothing gets planned | No slack | No headroom for bursts |
| Cross-team friction got worse after a move to remote or a new site | Lost weak ties | Backdoor links removed |
| New hires made things slower for a while | Onboarding load | Adding links that need configuring before they carry traffic |
| People are quietly burning out | Chronic overload | Thermal throttling |

## Show commands

```
layer9# show power inline
! What's the budget for this team, in people, money, and hours?
! Who's drawing more than they were allocated?
! When it runs out, who gets shed first? Has anyone actually decided?
```

```
layer9# show interface utilization <team>
! Roughly how busy is this team? Is there any slack at all?
! How long do requests wait before anyone starts them?
! When are the predictable peaks?
```

```
layer9# show inventory
! What tools, access, and skills does the work actually need?
! What's missing, and who's working around it?
! Where do people sit, and which cross-team links does that cut?
```

## Fixes

### What you can do

**Make the queue visible.** Most capacity conflicts are invisible to the people who could fix them. A simple list of what your team is working on, what's waiting, and how long things are waiting does more than any complaint. A board, a shared list, a ticket report: anything that turns "we're swamped" into a number.

**Say no with options.** "We can't do that" starts a fight. "We can do A or B by the 15th, not both. Which one matters more?" moves the decision to the person who should make it. It also changes the conversation from your willingness to the org's capacity.

**Push the priority decision up, not sideways.** When two teams compete for the same resource, the worst outcome is the two of them fighting it out. Go together to the person who owns both budgets, with the demand, the capacity, and the options. That's setting PoE priorities: you can't set them yourself, but you can make sure the person who can doesn't get to skip it.

**Plan for the peaks.** If you know month-end or the merger is coming, say so early, and agree priorities before the crunch. It's far easier to decide who gets shed before the budget runs out than during.

**Protect some slack.** Team leads can often hold back a little capacity for unplanned work and incidents without asking anyone. Call it what it is: incident headroom. A team at 85% planned utilization will deliver more than a team at 100%, because the unplanned work will happen either way.

**Rebuild cross-team links on purpose.** If your team went remote or moved sites, the informal links to neighboring teams won't rebuild themselves. Set up a regular short sync with the teams you hand work to, before you need it.

> **Check your own team:** Is your team the oversubscribed uplink for someone else? If other teams keep escalating to you, run `show interface utilization` on yourselves before you decide they're pushy.

### What to escalate

- **Unresolved priority conflicts.** Go to the lowest manager who owns both sides. Bring a one-page summary: the demands, the capacity, the options, and what each option costs.
- **Chronic understaffing.** One bad month is a peak. Six bad months is a budget problem. Escalate it with data on wait times and utilization over time, and with the business impact (what isn't getting done, what risk that carries), not just "we're tired."
- **Unsafe workloads.** On-call rotations that break labor rules or fatigue limits, or staffing levels that put safety or critical services at risk, aren't a capacity tradeoff. They go to your manager and HR, in writing.

> **Swap test:** In the scenario below, would any two managers with these two projects have clashed over the same contractors? Yes. The contractor budget was fixed, both projects were legitimate, and nobody had set a priority. Swap Dana and Darren for anyone else, and you get the same fight.

## Scenario

It's the first month of the Northway integration, and Halvorsen IT has two big pieces of work landing at once.

Darren Liu, the applications manager, has to get the dispatch application live at the Northway site. Victor has promised the board it'll happen this quarter. Darren needs network and infrastructure work done to make it happen, and he's counting on Halvorsen's two infrastructure contractors from Corvid.

Dana Kowalski, the IT operations manager, has her own priority: phase two of the network refresh, which has already slipped once and carries end-of-support risk. Her plan depends on the same two contractors.

Neither of them knew about the other's plan until both put in contractor requests the same week.

The conversation in Linda's office goes badly. Darren says the merger is the company's top priority. Dana says she's been planning the refresh for a year and the end-of-support dates aren't optional. Afterward, Darren tells his team that infrastructure always protects its own projects. Dana tells hers that apps thinks it can commandeer anyone it wants.

**The wrong first guess:** Linda reads it as a personality clash. Darren's pushy, Dana's territorial. She considers telling them to work it out between themselves.

**Swap test:** Linda runs it in her head and doesn't like the answer. Any two managers with these two projects would have collided, because there are two contractors and about three contractors' worth of work over the next eight weeks, and no one, including her, has said which project comes first. It's a PoE budget with no port priorities. The default shedding rule is "whoever argues harder," and both of them are arguing as hard as they can.

**The fix:** Linda asks Dana and Darren to come back the next day with one page, together: both projects, the contractor hours each needs, the hours available, and three options. They're both annoyed at having to do it jointly, and then both slightly surprised by how quickly the page comes together once they're filling in the same table.

The options:

1. Northway first, and the refresh slips six weeks.
2. Refresh first, and the Northway go-live slips past the quarter.
3. Both on schedule, with a third contractor for two months.

Linda takes it to Farah, who asks what each slip costs. Darren has the answer for Northway: dispatch at the new site running on manual workarounds. Dana has the answer for the refresh: three months more on unsupported switches, with a quote for extended support. Farah finds enough budget for a third contractor for one month, not two.

Linda makes the call: Northway gets priority, the third contractor covers part of the gap, and the refresh slips four weeks instead of six. She tells both teams why, in the same message.

**Verification:** The Northway VLAN request gets a named owner and a date within a week. Dana isn't thrilled about the slip, but her irritation is with the budget, not with Darren, and when the refresh restarts, the two of them coordinate contractor schedules without anyone asking. The next time two projects compete for people, Linda asks for the one-page comparison before anyone's in her office.

> **Above your pay grade:** Capacity tradeoffs are normal. Unsafe ones aren't. If staffing levels or on-call rotations are breaking employment rules, causing dangerous fatigue, or putting critical services or people at risk, that's not a priority call to argue about. Put it in writing to your manager and HR, and if you're unionized, involve your representative. See Chapter 2.

## Key takeaways

- Everything at 9.1 is finite. Most conflict here is more demand than supply with no clear rule for who gets what.
- Two teams fighting over the same resource are often a PoE budget with no priorities set. The fix is a priority decision by whoever owns the budget, not a better argument.
- Shared teams are oversubscribed by design. Conflict spikes when demand correlates, and those peaks are predictable.
- Wait times explode as utilization approaches 100%. A fully utilized team is a team whose queue is about to become everyone's problem. Slack is headroom.
- Placement changes cut the informal cross-team links first. Rebuild them on purpose.
