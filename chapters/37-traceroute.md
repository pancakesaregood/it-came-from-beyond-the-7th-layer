# Trace It to Its Lair

*Traceroute: People, Decisions, and Rules*

When a packet doesn't arrive, you don't stare at the source and guess. You run traceroute. It shows you every hop between you and a destination, the round trip from you to each one, and where the path went somewhere you didn't expect.

Step 4 of the method is the same move, pointed at things that travel between people: a message, a decision, a requirement. Each one took a path. It reached some people and not others, waited somewhere, got rewritten somewhere, and sometimes stopped. This chapter covers how to trace all three, and how to map the topology they travel over.

## Reading a traceroute, and its traps

Before porting it, remember what experienced engineers know about reading traceroute output, because every lesson carries over.

- **Asterisks don't always mean the path is broken.** A hop showing `* * *` may just be rate-limiting or filtering its replies, and traffic passes through it fine. A silent hop isn't necessarily a blocking hop.
- **One slow hop isn't proof.** Each time is a round trip from you, not that hop's share of the delay. Routers are often slow to answer probes and fast to forward traffic. Worry when the delay carries through to every hop after it.
- **The return path may be different.** Traceroute shows the forward path. The reply can come back another way (Chapter 33).
- **The path can change between runs.** Trace again tomorrow and you might see different hops.

## Tracing a message

Messages travel through hops, and most of the damage happens in transit. Forwarded emails lose the thread that gave them context. Hallway retellings compress a nuanced concern into a one-line complaint. Managers paraphrasing for their own managers turn "I'm worried about X" into "they're blocking X." Meeting summaries keep the decision and drop the reasoning. Every hop is a NAT device (8.6, Chapter 13).

When you hear something secondhand that upsets you, trace it before you react. Where did I hear it? Where did they hear it? What did the original actually say, word for word? Which hop changed it? And who should have received it and didn't? That last question matters as much as the others, because paths have **dropped hops**, and a lot of conflict comes from one person acting on information another never received.

Here's what Tomás found when he traced his problem with Dana. He started with a low-stakes ping in their next one-on-one, as an observation, not an accusation: "I noticed a few urgent tickets from finance and dispatch going straight to the techs with a four-hour target. Is something going on that I should know about?" Dana looked surprised. "The new SLA. You know about the new SLA."

He didn't. Here's the path, once they traced it together:

1. **Two months ago,** the CFO complained to Linda about slow IT response during month-end close. (That's Beverly's month-end, the story Chapter 41 tells.)
2. **Linda,** in a hallway conversation, told Dana that response times for business-critical tickets were a problem, and mentioned a four-hour target.
3. **Dana** announced the target at the next IT staff meeting.
4. **Tomás was on vacation that week,** and nobody followed up. That's the dropped hop.
5. **Dana,** under pressure and assuming Tomás knew, started routing urgent tickets to whoever was free, to help the helpdesk hit a target it knew about.

The trace found no sign of disrespect. The main fault was a Directive with one dropped hop, and Tomás's layer hypothesis from Chapter 36 held up.

```
stack# traceroute <message>
! Who did this pass through before it reached me?
! What did the original say, word for word? Which hop changed it?
! Who should have received it and didn't?
```

## Tracing a decision

Decisions take paths through orgs too, and a decision that went wrong, or never happened, can be traced the same way.

**Pick one decision.** Not "why nothing ever gets approved here," but one specific request: the monitoring platform, extending helpdesk hours to cover the Northway depots.

**Walk it hop by hop,** asking the person at each hop rather than relying on what the previous hop thought happened. Capture five things per hop:

| Field | What to capture |
|---|---|
| Reached | Who or what it reached: a person, a meeting, a list, a queue |
| Latency | How long it sat there |
| Became | What it was turned into for the next audience |
| Could decide? | Whether that hop had the authority to say yes |
| Response | What came back, if anything |

The "became" column matters more than it looks. A two-page proposal becomes a paragraph, becomes a line in a spreadsheet, becomes "Priya's tool thing" in a meeting.

**Handle the silent hops.** When someone neither says yes nor no, don't assume they're blocking you. They may not have the authority and not want to say so, they may be one of 40 requests in a queue, or they may be waiting on something you can't see. Change the probe. Instead of "any update?", ask "Is this something you can decide, or should it go to someone else?" or "What would you need to be able to say yes?"

**Watch the hop limit.** Budget cycles close, sponsors move on, quotes expire. A request with too many hops can die before it reaches anyone who can decide, so when you see a long path and a short deadline, shorten the path.

**Find the real decision point:** the first hop with the authority to decide. That's where the decision actually sits, whatever the org chart says, which Paul Rogers and Marcia Blenko call finding out who has the "D" (Rogers & Blenko, 2006).

In year two, Northway's depots start their shifts at 5 a.m., and Halvorsen's helpdesk opens at 7. For three months, depot staff have had no IT support for two hours. Joe asked Dana, Dana asked Linda, Linda sent it to HR, and HR went silent. So Dana changed the probe and asked the HR partner directly, "What would you need from us to make a decision?" The answer came back the same day. HR had replied nine weeks earlier, asking for a formal proposal, to a general IT inbox that nobody watched. There was also a deadline: shift changes for the next fiscal year had to be approved within three weeks. Tomás wrote the proposal, one early tech on a rotating 5 a.m. shift with the premium costed, and Dana sent it straight to HR. It was approved in time.

```
layer9# traceroute <decision>
! Who has this reached? Where did it wait, and what did it turn into?
! Which hop has gone quiet, and what probe would get an answer?
! Who actually has the authority to decide?
```

## Mapping the real topology

You can't trace a decision through an org you can't see, and the org chart is a network diagram about as current as most network diagrams. So run discovery.

LLDP and CDP work because every device announces itself to whatever's plugged into it and keeps a table of who it heard. Walk those tables and the map builds itself one hop at a time. People will read you their neighbor tables, if you ask the right questions. David Krackhardt and Jeffrey Hanson showed that an org's informal structure is several networks, not one: who people go to for **advice**, who they **trust**, and who they **talk to** about work, and the three can look very different (Krackhardt & Hanson, 1993). For IT, the advice network matters most: "Who do you go to when this breaks?" "Who would you ask before changing this?"

One of the most revealing questions is one people answer without thinking: **"Who else should I talk to about this?"** Every answer is a neighbor advertisement, and when the same name comes up from three directions, you've found a central connector (9.3, Chapter 18).

Then draw two diagrams, the documented one and the one you discovered, and diff them. The diff is where the findings are: people who matter but aren't on the chart, links that depend on one person, and stub networks nobody has a route to.

When Priya planned the network cutover for Northway's first two depots, she spent her first visit asking one question: "If something IT-related breaks here at 6 a.m., who fixes it?" At one depot, almost everyone named Lucie, a senior dispatcher who wasn't in IT and wasn't on any list. The cutover plan didn't mention her. Priya added her, with Joe's agreement, and Lucie walked her through four undocumented dependencies in an afternoon. Two would have broken dispatch on Monday morning.

**Map the work, not the people.** Who people go to for advice about firewall changes is fair to understand. Who they're friends with outside work isn't your business. Use the map to understand and to include people, never to bypass owners. If you'd be uncomfortable with someone seeing what you wrote about them, rewrite it.

```
layer9# diff org-chart actual-paths
! Who do people actually go to about this, regardless of title?
! Who's in every important conversation and nowhere on the chart?
! Which links depend on one person?
```

## Tracing a requirement

Requirements take the longest paths of all. Early in year three, before the PCI finding in Chapter 31, Grace's storage budget is on fire: log volume has tripled since the clinical division launched, and an old line in Halvorsen's logging standard, older than the 12-month policy Hélène approved the year before, says to keep all system and security logs for seven years. Kenji inherited the standard and isn't sure where the seven years came from. HIPAA, maybe, or the Bramblewood contract, or something financial.

Tracing a requirement is traceroute run from the inside out:

1. **Start at the closest hop:** what's actually configured, which isn't always what any document says.
2. **Probe outward, one hop at a time:** procedure, internal standard, policy, control framework, contract, external standard, guidance, regulation, statute. At each hop, ask what the document says (quote it) and what it points to.
3. **Read control mappings carefully.** Frameworks that map one internal control to several external requirements are pre-built routes, but a mapping says a control is *related to* a requirement, not that it's equivalent to it.
4. **Check external hops against a looking glass.** When you need to know how the internet sees a prefix, you use another network's public looking glass, not your own router's view. For rules, the looking glasses are the official sources: legislation databases, the regulator's own site, the standard's published text. Not an internal summary, a vendor blog, or a training slide.
5. **Mark where it changed shape,** and **handle silent hops** by working inward from the candidate sources. A hop with no owner is a Layer 9 problem worth escalating on its own.

Priya traced the seven years. The standard cited "regulatory requirements" and nothing else, a silent hop, so she worked from candidate sources. HIPAA's Security Rule requires certain documentation, like policies and records of required actions, to be retained for six years (45 C.F.R. § 164.316(b)(2)), which is about documentation, not all system logs. PCI DSS requires 12 months of audit log history for in-scope systems (Chapter 31). The Bramblewood agreement pointed back to HIPAA. And some financial records really do have multi-year retention periods. Someone, years ago, had taken the longest period anyone mentioned, applied it to every log, and rounded up. Kenji revised the standard with Nadia's help so that retention is set by class, and storage growth flattened.

> **Not legal advice:** Retention periods depend on your jurisdictions, data, contracts, and legal obligations, including litigation holds. The figures above illustrate a trace, not a retention schedule. Those decisions belong with legal and compliance.

```
layer10# traceroute <requirement>
! What's actually configured? What does each document say, and point to?
! Have I checked the external hop against the official source?
! At which hop did it change shape, and who owns that hop?
```

## Publish the trace

Whatever you traced, write it up as a table, hop by hop, with quotes and sources, and give it to the owner of every hop that needs to change. Then put it where the next person will find it. A trace that lives in your notes gets run again from scratch next year.

> **Where the analogy breaks:** Traceroute shows the path packets actually took. A trace through people, decisions, or documents shows a path reconstructed from memory and paperwork, and two people tracing the same thing can come back with different routes. Be honest about which hops you confirmed directly and which you inferred. And unlike a router, a person you probe knows they're being traced, so ask as someone trying to understand, not someone building a case.

## Key takeaways

- Messages, decisions, and requirements all travel hop by hop, and most damage happens in transit. Trace before you react.
- Look for dropped hops: people who should have received something and didn't.
- When tracing a decision, capture latency, what it became, and whether each hop could decide. Change the probe when a hop goes silent.
- Map the real topology by asking "who else should I talk to?", and map the work, never people's private lives.
- Trace requirements from the inside out, check external hops against official sources, and publish the trace.
