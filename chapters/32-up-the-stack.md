# The Signal From Below

*Up the Stack: Punts, Telemetry, and Advertisements*

In February of year three, Tomás Herrera notices that the helpdesk's ticket reopen rate has crept up from about 4% to 11%. He's fairly sure he knows why: the user-confirmation sample was quietly dropped after the Northway integration, and since then his team's been measured hard on time to close, and two of his techs have started closing tickets the moment a workaround works, without checking that the fault is fixed.

He mentions it to Dana in their weekly one-on-one. Dana's had six escalations that week, two of them from the COO's office. She nods, says it's worth looking at, and writes it at the bottom of a long list.

In May, two of Tomás's best techs resign within a month of each other. In June, Victor Lindqvist, the COO, sees the quarterly people report: helpdesk attrition is up sharply. He asks Linda what's going on. Linda asks Dana. Dana remembers a conversation in February.

None of that traffic was encapsulation. Nobody wrapped a Rule into a Directive into a Message. These were signals traveling **up** the stack, from people to the org, and from the org to the outside world, and they travel by a completely different mechanism. Network people know it well. It's the control plane.

## People to the org: punts and telemetry

### The networking behavior

A router has a **data plane** that forwards packets fast, in hardware, without looking at them much, and a **control plane** that runs the routing protocols and makes decisions on a much slower general-purpose CPU. Most traffic never touches the control plane. But some packets can't be handled in hardware, and those get **punted** up to the CPU.

Punts are expensive, and a flood of them can take a router down. So routers protect the CPU with **control plane policing** (CoPP): rate limits on punted traffic, by class. Routing protocol traffic gets a high limit and everything else gets less, and when a limit is exceeded, punts get dropped. That keeps the router alive. It also means some legitimate punts never arrive.

The people running the network also need to know what the data plane is doing without examining every packet. So they get **telemetry**: interface counters that count everything but only as totals, and flow records that are often sampled, one packet in a thousand (Phaal et al., 2001; Claise et al., 2013). They see aggregates and samples, never the whole stream.

### Across the layers

An organization's day-to-day work is its data plane, flowing through people and teams without leadership looking at most of it. Leadership is the control plane: slower, with far less capacity, and responsible for direction and resources.

**A punt is voice.** Albert Hirschman's classic analysis of how people respond when an organization they belong to is declining named two basic options: **voice**, trying to change things from inside by speaking up, and **exit**, leaving (Hirschman, 1970). Tomás's February conversation was a punt: expensive for him to send, and expensive for Dana to process.

**CoPP is why punts get dropped.** Dana didn't decide to ignore Tomás. Her control plane was rate-limited, like anyone's, and his punt landed in a lower class than escalations from the COO's office. Here's the cross-layer failure: **the punts most likely to be dropped are the early, quiet, low-priority ones**, and those are often the ones that would have prevented the expensive ones later. A reopen-rate concern in February is cheap. Two resignations in May aren't.

**Telemetry is what the org sees instead,** and it has every limitation network people already know. It's **aggregated**: the quarterly report showed attrition, not the conversation in February. It's **sampled**: an engagement survey captures what was asked, of whoever answered, on the day they answered. It **lags**: attrition is exit, and exit usually comes after voice has failed. And it **measures what's countable**, which is 9.7's lesson (Chapter 22): time to close was measurable, and "did the fix work?" wasn't, until the reopen rate made it visible.

**Silence in the telemetry is a null, not a zero.** That quarter, most of the helpdesk skipped the survey's free-text questions, and the summary read that as "no major concerns." Research on organizational silence describes how people hold back concerns they believe won't be acted on, or that could cost them (Morrison & Milliken, 2000), and how many carry unspoken beliefs about when speaking up is risky (Detert & Edmondson, 2011). A blank comment box after a dropped punt is about the clearest null there is: people learned it wasn't worth it.

**Punts get NAT'd on the way up, too.** "Two techs raised concerns about the migration timeline" becomes "IT is pushing back on the project." Each translation makes the punt easier for the control plane to classify, and less accurate. When you punt something up, keep the Via field: say who it came from and exactly what they said.

> **Evidence check (E2):** Hirschman's framework is a classic in economics and organization studies. The silence research is well established in management studies. Neither is a precise model of any one team, so use them as lenses.

### Rebuilding the telemetry

After the resignations, Linda and Dana changed what their control plane could see. Reopen rate went back onto Dana's weekly dashboard, next to time to close, because together they show whether fast closes are real closes. Dana started skip-level coffees, one helpdesk tech a week, with one question: "What's slowing you down that I don't know about?" That's sampled telemetry, with a far richer record per sample than a survey score. She told her team leads that concerns about how a metric is changing behavior now go to the top of her list, which is a CoPP policy change: early signals about the system get a higher limit than late signals about a symptom. And the next survey summary flagged blank sections as "no data," with a note asking managers to follow up. Two follow-ups turned up issues nobody had written down.

None of it was expensive. It was about deciding, on purpose, which signals the control plane would see.

## The org to Layer 10: route advertisements

Every spring, Halvorsen produces a SOC 2 report. Every quarter, Nadia sends Kestrel Ridge a short attestation that access controls are still operating. Halvorsen Europe is registered with the Dutch national cyber security authority under NIS2. And twice a year, Linda sits on an industry working group drafting guidance for logistics providers in health care.

None of that is Halvorsen following a Rule. It's Halvorsen talking back to Layer 10, and the networking analogy for it is BGP.

### The networking behavior

Your network **advertises** its prefixes to upstream providers and peers. A well-run upstream doesn't accept just any advertisement: it checks that you're entitled to the prefix, using prefix lists and increasingly RPKI, signed authorizations that say which network may originate which prefix (Lepinski & Kent, 2012). Advertise a prefix you can't actually deliver traffic to, and you've created a black hole. Many specific routes can be **aggregated** into one summary, which keeps the table manageable and hides detail. And advertisements travel fast and get recorded: you can withdraw a bad one, but route collectors already have a copy.

### Across the layers

**Assurance reports are signed advertisements.** A SOC 2 report or an ISO/IEC 27001 certificate is the org saying "here's what our controls do," with a third-party check attached, like an RPKI signature (10.5, Chapter 28). Customers read an auditor's opinion instead of taking Halvorsen's word. **What this predicts:** advertisements backed by independent evidence get accepted, and unbacked ones get filtered. And the black-hole rule applies: an org that claims controls it doesn't operate, in a questionnaire or a sales pitch, is announcing a prefix it can't deliver. It works until an auditor samples the evidence or an incident tests the control.

**Incident reports are advertisements with strict timers.** NIS2, for example, sets staged reporting for significant incidents: an early warning within 24 hours of becoming aware, a notification within 72 hours, and a final report within a month of that notification (NIS2, art. 23). The cross-layer point is that the timer starts at Layer 10 but the information has to come all the way up from Layer 8: someone on the data plane has to notice the incident and punt it, fast, through every layer, to the person who can report it. A punt that sits at the bottom of a manager's list for a week can turn a 24-hour obligation into a missed one.

> **Regulatory snapshot (as of 2026):** These NIS2 timelines come from the directive itself. National transposing laws set the details. Check your own jurisdiction's version with your compliance team.

**Participation shapes the Rules themselves.** Consultation responses to proposed rules, comments on draft standards, and positions taken by industry associations are the slowest, most global advertisements. An association's position is route aggregation: the regulator sees the summary, not the members inside it. Participating in rule-making is a normal, legitimate part of how these systems are designed to work, whatever anyone's view of a particular rule.

And here's the cross-layer catch: an org's upstream advertisements are only as accurate as the punts and telemetry that reached the person writing them. When Linda's working group drafted guidance recommending MFA on every login, including drivers' shared truck tablets, she asked Tomás and Joe Tremblay first. Joe's answer was specific: drivers wear gloves half the year, the tablets are shared across shifts, and per-login MFA had produced a workaround at Northway within a week, a code taped to the back of the tablet. Linda's comment recommended MFA tied to the driver's badge at shift start, plus device controls, and the final guidance included an alternative along those lines. That was a punt from Layer 8 that made it all the way to Layer 10.

### A questionnaire, read as a route advertisement

Vendor security questionnaires are the advertisements IT people actually touch. When a new hospital customer sent a 140-question questionnaire, Nadia split it across five people, and the first drafts described the policy, not the practice. "Are privileged accounts reviewed quarterly?" Yes, because the policy says so, but Priya knew the last review was five months ago. "Is data encrypted at rest on all systems?" Yes, because the standard says so, but Grace knew about two legacy servers on a documented exception.

Nadia's rule for the final version was the BGP rule: advertise what you can deliver. Every "yes" had to be one an auditor could sample and confirm, and where practice didn't match policy, the answer said so, with the exception and the plan. The customer came back with two follow-up questions, both about the exceptions, and accepted the answers. An honest advertisement with two documented exceptions gets accepted. A clean-looking one that fails its first sample costs credibility on every other answer.

> **Where the analogy breaks:** A router can't learn that its CoPP policy is wrong unless someone reconfigures it. People can, and so can the people who punt: they notice when they're dropped, and most stop after two or three, which is how organizational silence gets built. And BGP advertisements are machine-checked, while advertisements to Layer 10 involve judgment at every step. An audit report is an informed professional opinion, valuable for exactly that reason, and still an opinion.

## Show commands

```
layer9# show punt-path <issue>
! When someone on my team raises this, where does it go?
! What class does it land in? How many like it were dropped last quarter?
```

```
layer9# show telemetry <team>
! What does leadership actually see about this team?
! What's lagging? What's missing? Where are the nulls?
! Which metric would have shown this problem three months earlier?
```

```
layer10# show advertisements
! What has our org told Layer 10 recently: reports, questionnaires, comments?
! Which are backed by independent evidence?
! Is there anything we're advertising that we can't actually deliver?
```

## Fixes

### What you control

- **Punt with Via and Type.** Say exactly what you've seen, from whom, and whether you're asking for action or putting it on record.
- **If you're a manager, set your own CoPP on purpose.** Early, quiet signals about how your team's work is going belong near the top.
- **Read nulls as missing data,** and pair telemetry with sampling: skip-levels and retros catch what counters miss.
- **Don't advertise what you can't deliver.** In questionnaires and sales answers, describe the controls that actually operate.
- **Know the reporting timers,** and who to punt a possible incident to.

### What to escalate

- **Metrics that reward the wrong thing,** to whoever owns the metric (Chapter 22).
- **Dropped punts that turned into exits.** Say so in writing, so the control plane learns the cost of its rate limits.
- **Gaps between advertised and actual controls,** to compliance, before an auditor finds them.

> **Above your pay grade:** Reports of harassment, discrimination, safety concerns, or wrongdoing aren't telemetry, and shouldn't be rate-limited like ordinary escalations. They have their own channels, such as HR and ethics lines. If you receive one, route it there, and don't summarize it on the way. And whether an incident triggers a legal reporting obligation is a decision for legal and compliance, so escalate immediately and let them decide.

## Key takeaways

- Signals going up the stack don't travel by encapsulation. They travel through something like a control plane: punts, telemetry, and route advertisements.
- Punts get rate-limited, and the early, quiet ones are dropped first, even though they're often the most valuable.
- Telemetry is aggregated, sampled, lagging, and limited to what's countable, and silence in it is a null, not a zero.
- Orgs advertise to Layer 10 through assurance reports, incident reports, and participation. Backed advertisements get accepted, and false ones become black holes.
- An org's upstream advertisements are only as good as the signals that reached the people writing them.
