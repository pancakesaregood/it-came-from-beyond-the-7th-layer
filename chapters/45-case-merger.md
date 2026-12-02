# Case File: When Two Networks Collide

*Two IT Departments, One Network*

**Year two. Method: the swap test, then absorb, escalate, or exit. Direction: everywhere at once, rooted in the org profile.**

Six months after the acquisition, the Northway integration is officially on track. The depots are on Halvorsen's network, Northway's on-call is in Halvorsen's rotation (Chapter 39), and Northway's changes go through Halvorsen's change calendar.

Inside IT, it isn't on track. Joe Tremblay and his team of five, now called "Northway IT," is miserable. A printer VLAN change at a depot, something Joe's team used to do in ten minutes, now takes a week, because it waits for CAB. Two of Joe's engineers have started making small changes outside the calendar to keep the depots running, and Grace's team has caught them. Halvorsen people have started saying "cowboys." Northway people have started saying "paperwork department."

Joe himself has changed. At Northway, he approved everything and knew where everything was. Now he reports to Dana, has no budget, can't approve a change, and spends most of his day in meetings he didn't ask for.

Meanwhile, a reorg made things worse. Three months into the integration, Linda split the network team in two: a platform team for the core, data centers, and WAN, led by Marcus, and a site services team for the distribution centers and depots, led by Priya. It was announced by email on a Thursday, effective Monday. Within a month, Marcus and Priya, who'd worked side by side for five years, had more or less stopped talking, and depot cutovers were slipping.

## The wrong first guess

Halvorsen's read: Joe is resisting the integration, his team doesn't respect process, and maybe they "aren't a fit." Northway's read: Halvorsen is arrogant, slow, and determined to make them feel stupid. And inside the network team, everyone read Marcus and Priya as a falling-out, especially after Marcus called site services "the junior team" in a meeting.

## The swap test

Tomás, who's been at Halvorsen longest, remembers the last acquisition, a small carrier eight years earlier. Its three IT staff had all left within a year, and the reasons given at the time sound a lot like Joe's team's complaints now. And he remembers a split, years ago, between a "LAN team" and a "WAN team" that produced exactly the Marcus and Priya friction and was reversed after a year. Different people, same fights. Probably Layer 9, though two stories make a hypothesis, not a proof.

## Capture summary

| No. | Time | Layer | Src | Dst | Type | Info |
|---|---|---|---|---|---|---|
| 1 | Day 1 | 9 | Halvorsen | Northway IT | Directive | Every process at once (Chapter 33) |
| 2 | Month 3 | 9 | Linda | Network team | Directive | Reorg by email: platform and site services, effective Monday |
| 3 | Month 4 | 8 | Marcus | Meeting | Message | "The junior team" |
| 4 | Month 5 | 9 | Depot | CAB | Change | Printer VLAN: a week in the queue |
| 5 | Month 5 | 8 | Joe's engineers | Depots | Workaround | Small changes outside the calendar |
| 6 | Month 6 | 8 | Halvorsen staff | Each other | Message | "Cowboys" |

```
Frame 2: Directive, Linda -> network team
    Type: Reorg [no MOP, no pilot, no definition of success]
    Allocation: [site services: 2 people, 6 sites to cut over;
                 platform: the stable core]
    Payload: "Two teams, effective Monday. Thanks for your flexibility."
```

```
Frame 4: Change, depot -> CAB
    Type: Normal change [should be: standard; nobody reviewed
          Northway's routine work for the standard list]
    Hop limit: 5 [one week of hops for a ten-minute task]
```

## Expert info

| Severity | Frame | Finding |
|---|---|---|
| Error | 1, 4 | Two org profiles with different defaults, plugged together without reconciling them. A simple structure coordinated by Joe met a machine bureaucracy coordinated by process (Chapter 15) |
| Error | 4 | Halvorsen's standard change list covered Halvorsen's routine work. Every trivial depot change went to CAB, which made the process feel like punishment, which drove the workarounds (9.5) |
| Error | 2 | The reorg split reciprocal work (core and sites depend on each other, back and forth) across a new boundary with no interaction mode, and gave the site team most of the work with a fraction of the people (9.1, 9.2) |
| Warning | 2 | Opposing metrics: platform measured on zero core outages, site services on the cutover schedule. Every core change site services needed was a risk to Marcus's number (9.7) |
| Warning | 3, 6 | Two code pages. To Halvorsen, process meant safety, written after outages. To Northway, it meant being distrusted (9.6) |
| Warning | 1 | Joe went from full legitimate power to almost none overnight, while keeping huge expert and referent power that Halvorsen wasn't using (9.3) |
| Note | 2 | The change happened on a date. The transition was still in its neutral zone six months later, and nobody had said out loud what had ended (Chapter 39) |

## Diagnosis and fix

Dana, who'd learned a lot over the past year, didn't start with anyone's attitude. She started with the stack, and wrote the method of procedure for the reorg after the fact.

**What Dana could do herself:**

- **Reconciled the 9.5 defaults.** She asked Joe's team to bring the last 50 Northway changes, and with Kenji and the CAB chair, reviewed which were routine, low-risk, and repeatable. Eleven change types went onto the standard change list. The printer VLAN became a two-hour job again, inside the process.
- **Used Joe's real power.** She made Joe the formal owner of depot operations support, with decision rights over depot-level standard changes and a CAB seat for anything touching the depots. That gave him a route upstream again.
- **Gave each team a purpose and an interface.** Northway IT became Depot Operations, with a written description of what it owns and how to request it. Between platform and site services, standard site work became a service with a ticket, and new designs got a weekly time-boxed design session where both teams worked together.
- **Credited the knowledge.** The undocumented depot dependencies Lucie had shown Priya (Chapter 37) were written up by Joe's team, with Lucie, and credited to her.
- **Named what had ended.** Dana told Joe's team plainly that Northway had been their company, that they'd built it, and that a lot of what they were proud of had been swept away in six months without anyone acknowledging it.

**What she escalated:** site services' capacity, with three options in decision-memo format, and Joe's new role, which needed a title, a small depot hardware budget, and a depot satisfaction measure on the IT scorecard. Linda borrowed a contractor for site services through the cutovers, approved Joe's role and the measure, and gave him a smaller budget than he'd asked for. She also renamed the two network teams Core Network and Site Network. It was a small thing, and it helped.

**The Layer 8 piece:** Marcus called Priya and said the "junior team" comment was wrong, and that he knew site services had the harder job. Priya accepted it, and told him she'd been angry for a week.

## Joe's decision

Joe now faced absorb, escalate, or exit (Chapter 40). His role was real, but smaller than the one he'd had, and Halvorsen would never run like Northway. He'd used voice, well, and it had partly worked. So he chose to absorb, deliberately, with a boundary and a review date: he'd stay a year in the new role and decide again after the next budget cycle. He told Dana, which surprised her, and told his team honestly that things would be better than the last six months, it still wasn't Northway, and he'd understand if that wasn't enough for some of them.

For one of them, it wasn't. An engineer who'd been with Joe for ten years left, cleanly: he handed over, documented the depot systems he'd built, and in his exit interview described, structurally, what had gone wrong. Dana used it in the plan for Halvorsen's next acquisition. That was a legitimate result too.

## Verification

Changes outside the calendar stopped within a month, because there was no longer a reason to make them. Northway changes were still slower than anyone else's, for a reason nobody had traced yet (Chapter 48). Joe's team had the best depot satisfaction numbers in IT by the end of the quarter, which surprised nobody at the depots. The weekly design sessions produced the first three depot designs in four weeks with no "unbuildable" rejections. "Cowboys" and "paperwork department" faded, slowly. Joe's review date is still ahead.

## Stack trace

| Frame | Layer | Field | Fault | Fix |
|---|---|---|---|---|
| 1, 4 | Profile | Defaults | Simple structure merged into a machine bureaucracy, unreconciled | Routine Northway work reviewed into the process |
| 4 | 9.5 | Decision | Standard change list didn't cover depot work | Eleven new standard change types |
| 2 | 9.1 | Allocation | Site team given most of the work with a fraction of the people | Contractor through the cutovers |
| 2 | 9.2 | Assignment | Reciprocal work split with no interaction mode | Service mode plus weekly design sessions |
| 2 | 9.7 | Objective | Opposing team metrics | Shared cutover goal |
| 1 | 9.3 | Mandate | Joe's expert power unused | Formal depot ownership and a CAB seat |
| 3, 6 | 9.6, 8 | Type, Affect | Two code pages; a cutting remark | Named what ended; Marcus's apology |
