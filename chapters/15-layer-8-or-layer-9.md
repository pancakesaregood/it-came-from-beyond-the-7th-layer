# The Org That Wore a Human Face

*show version org: Layer 8 or Layer 9?*

Every troubleshooting effort starts with the same question: where's the fault? Once you're above Layer 8, there's a question before that one: is it in the people, or in the structure they're working inside?

Get it wrong in one direction, and you spend months coaching, mediating, and eventually replacing people, while the structure keeps producing the same conflict with whoever's next. Get it wrong in the other, and you build a new process around a problem that was really one person's behavior, and everybody pays for it.

This chapter opens Part III, because the first question at Layer 9 is whether you're at Layer 9 at all. It gives you three tests for that, and then the organization's equivalent of `show version`: the org profile, which sets the defaults for everything in this part of the book.

## Why we guess wrong

We have a strong, well-documented habit: when we explain someone else's behavior, we overrate their character and underrate their situation (Ross, 1977). That's the fundamental attribution error from 8.6 (Chapter 13). He's lazy, she's territorial, that team doesn't care.

At Layer 9, the situation is even harder to see than usual. You can see the person across the table. You can't see the scorecard they're working to, the approval loop they're stuck in, the budget that was cut, or the reporting line pulling them two ways. So the people explanation wins by default.

Safety researchers have names for both sides of this. James Reason contrasted the **person approach** to error, which looks for the careless or incompetent individual, with the **system approach**, which asks what conditions made the error likely (Reason, 2000). The person approach assigns blame neatly and misses most of what can actually be fixed. Sidney Dekker calls it the "bad apple" theory: the belief that the system is fine and the problems come from a few unreliable people in it (Dekker, 2014).

The cost runs both ways. **Treat a structural fault as personal**, and two good people get coached, mediated, and eventually moved, and their replacements end up in the same fight. It's the RMA loop: replacing hardware that was never faulty while the design keeps killing it. **Treat a personal fault as structural**, and you get the policy written for one person: a rule that makes no sense for 40 people because it was written to contain one of them. Everyone pays the overhead, and the one person often finds a way around it anyway.

## The three tests

### 1. The swap test

> If you swapped the people involved for other reasonably competent people, would the conflict carry on?

You met this in Chapter 4. You usually can't actually swap anyone, so run it as an honest thought experiment. Picture someone you respect in each role, with the same goals, constraints, scorecard, and boss. Would they be in the same fight?

```
layer9# test swap <person>
! If this person left and someone equally good replaced them,
!   would this conflict stop?
! What would the replacement inherit: the goals, the scorecard,
!   the approval loop, the boss?
! Would I be in this same fight if I were in their seat?
```

The last question is the most useful one. If you'd be fighting the same fight from their seat, it isn't about them.

### 2. The recurrence test

> Has this conflict happened before, with different people?

Ask the people who've been around longest. "Was this the same fight before Grace joined?" A conflict with a history that predates the current people is very likely structural. In ITIL terms, it's the difference between incident management, which restores service, and problem management, which looks for the cause of incidents that keep coming back (AXELOS, 2019). One recurrence might be coincidence. Three is a problem record.

```
layer9# show history <conflict>
! When did this first come up? Who was involved then?
! Has it come back after people changed?
! What did we fix last time, and why didn't it hold?
```

### 3. The spread test

> Does the same conflict show up in other places that are set up the same way?

If the network and systems teams fight about change windows, do the apps and database teams fight about release windows? When the same fight shows up wherever the same structure exists, the structure is producing it.

### Reading the results

| Swap | Recurrence | Spread | Likely layer |
|---|---|---|---|
| Would carry on | Has happened before | Happens elsewhere | Layer 9. Troubleshoot the structure |
| Would carry on | New | Isolated | Probably Layer 9, recently introduced. Look for what changed: a reorg, a new metric, a new process |
| Would stop | New | Isolated | Probably Layer 8. Part II is the right tool |
| Would stop | Always with this one person | Isolated | Layer 8, a pattern. Handle the behavior directly, and check whether it's above your pay grade |
| Mixed | | | Probably both. Split it |

> **Evidence check (E1, E5):** The tendency to over-explain others' behavior by character is well established. A related idea, that we explain our own behavior by situation and other people's by character, turned out to be much weaker than people assumed when it was tested across many studies (Malle, 2006). So don't assume you'd be more generous to yourself. Just assume your first explanation of someone else is too much about them and not enough about their circumstances.

### When it's both

Most real conflicts have a structural part and a personal part. The structure creates the pressure, someone under pressure says something that hurts, and now there are two faults. Split them and fix each at its own layer: name the structural part and fix or escalate it at Layer 9, then repair the personal part at Layer 8. And don't let one excuse the other. "The process was broken" doesn't excuse a cutting remark in front of the team, and "she was rude" doesn't mean the process wasn't broken.

## show version org

Before you troubleshoot any device, you check what it is. Half of "why won't this work" turns out to be "this platform doesn't do that." Orgs are the same. A hospital, a startup, a city government, and a freight company can all have a change advisory board, and they'll run it differently for good reasons. The **org profile** is the organization's device profile: not one sublayer, but the defaults for all of them.

```
layer9# show version org
! Sector: public, private, nonprofit, regulated?
! Size: how many people, how many layers of management?
! How is IT funded: cost center, profit center, chargeback?
! Lifecycle: growing, steady, cutting, merging?
! Structure: which of Mintzberg's configurations does this look like?
```

**Sector.** Public organizations answer to more stakeholders, have goals that are harder to measure, and work under more external constraints on how managers can act (Rainey, 2014). Healthcare adds patient safety and clinical hours. Banks add regulators. Unionized workplaces add collective agreements. None of these is a dysfunction. They're Layer 10 constraints baked into the profile. Public bodies also decide in the public trust (Chapter 30): access-to-information laws, auditors general, open procurement, and public comment let the people they serve, or someone independent on their behalf, look at their decisions. Some of their slowness is that accountability at work, not a defect.

**Size.** At 50 people, decisions happen in a hallway. At 2,000, they can't. More teams means more seams, more seams means more handoffs, and more handoffs means more process.

**Funding model.** If IT is a **cost center**, every request is a cost, and the default question is "can we avoid spending this?" If IT **charges back** to business units, the units that pay get a louder voice. A lot of IT people take cost-center treatment personally. It's usually just the funding model.

**Lifecycle.** Larry Greiner described organizations growing through long steady stretches broken by crises, each caused by the solution to the previous one (Greiner, 1972). A company grows on creativity until it needs real management, grows under central direction until people need autonomy, delegates until it loses control, and then adds coordination (processes, reviews, central planning) until that becomes what Greiner called a "crisis of red tape." That pattern explains a lot of IT conflict. The change process that feels like pointless paperwork was usually the fix for a real crisis, often an outage nobody wants to repeat. The people who were there remember why it exists. People who arrived later just see the paperwork.

**Structure.** Henry Mintzberg described common configurations, each built around a different way of coordinating work (Mintzberg, 1979, 1983). Four show up constantly in IT:

| Configuration | Coordinates by | In IT | Typical conflict |
|---|---|---|---|
| Simple structure | The boss, directly | Small shop, one IT manager knows everything | Everything depends on one person |
| Machine bureaucracy | Standard processes | ITIL, CAB, strict change windows | Process vs speed |
| Professional bureaucracy | Standard skills | Hospitals, universities: the professionals hold the power | IT standards vs professional autonomy |
| Adhocracy | Mutual adjustment | Startups, DevOps teams | Speed vs stability, unclear ownership |

> **Evidence check (E3):** Greiner's phases are a descriptive model, not a law, and Mintzberg's configurations are ideal types. Real orgs are mixtures, and different parts of one org can look like different types. Use them as vocabulary, not boxes.

### Platforms ship with different defaults

Different switch platforms ship with different spanning-tree defaults. Plug two vendors' switches together without configuring them, and the topology can converge oddly. Neither switch is broken. Each is running its own defaults, and nobody reconciled them.

**What this predicts:** when two groups keep clashing over "how things should be done," check their profiles before their personalities. The fix is reconciling the defaults explicitly, not proving one side wrong. And some changes just aren't available on some platforms: a public agency can't hire in two weeks, and a unionized workplace can't reassign on-call by email. If the platform doesn't support it, you're not fighting a person. You're fighting a profile, and the conversation should be about the best option within its limits.

> **Where the analogy breaks:** Switches don't change platforms. Orgs do, slowly and sometimes suddenly: an acquisition, a new CEO, or a regulation can shift the profile within a year. And the profile isn't uniform. Your infrastructure team might run like a machine bureaucracy while the developers down the hall run like an adhocracy.

### Halvorsen's profile, in year two

- **Sector:** private, but dependent on regulated customers and carriers, with a recent audit that created a CISO role reporting to the CFO.
- **Size:** about 2,000 people, an IT department of about 40, several layers of management.
- **Funding:** IT is a cost center reporting into operations. That's why the COO, Victor Lindqvist, is Linda's boss, and why every budget conversation starts with "what does this cost?"
- **Lifecycle:** steady growth, now merging. Greiner would say well into the coordination phase, with process weight starting to show.
- **Structure:** mostly a machine bureaucracy in IT.

Northway Transport, the company Halvorsen is buying, is about as different as it gets: under 300 people, six in IT, and a simple structure in which Joe Tremblay knows where everything is and approves everything himself. Two platforms with different defaults, about to be plugged together. Chapter 45 shows how that goes.

## A worked example

Darren Liu's applications team and Grace Okafor's systems team are fighting about patching. Darren says Grace's team schedules OS patches during business hours with almost no notice and breaks his applications. Grace says Darren's team never tests against new patches and then blames systems. In the last meeting, Darren said, "Maybe if systems spent less time on paperwork and more time testing, we wouldn't be here." Grace's team heard about it within the hour.

**Swap test:** Grace pictures someone she respects in Darren's seat: measured on application availability during business hours, with a release calendar full of Northway work and no test environment that matches production. Would they push back on patch windows? Yes. Darren pictures a good systems lead in Grace's seat: measured on patch compliance, with an audit finding about overdue patches. Would they push patches through? Yes.

**Recurrence test:** Tomás, who's been at Halvorsen longest, says this exact fight happened with the previous systems lead three years ago, and stopped only when a test environment got built. That environment has since drifted from production.

**Spread test:** the network and apps teams have the same argument about switch firmware.

**Result:** Layer 9, mostly. Conflicting scorecards (9.7: patch compliance vs business-hours availability), no agreed maintenance window policy (9.5), and a test environment nobody owns anymore (9.1 and 9.2). That goes to Dana and Linda as a structural problem, with all three findings.

**And the personal part:** Darren's comment about paperwork was a remark made in front of people about another team, and it landed. No org chart made him say it. No maintenance window policy will repair it. Darren calls Grace, says the comment was out of line and that he knows her team is under real pressure from the audit, and asks whether they can take the patching problem to Dana together. They do.

## Key takeaways

- Before you troubleshoot a conflict, decide whether it's in the people or the structure. The default is to blame people, so test deliberately.
- Three tests: would it carry on if you swapped the people, has it happened before with others, and does it happen elsewhere in similar setups?
- Treating structure as personal burns good people and keeps the fault alive. Treating personal behavior as structural produces policies written for one person. Most conflicts are both, so split them.
- The org profile (sector, size, funding, lifecycle, and structure) sets the defaults for every Layer 9 sublayer. Don't judge one profile by another's defaults.
