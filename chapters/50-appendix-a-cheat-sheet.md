# Appendix A: The Survival Kit

*Cheat Sheet*

Print it, pin it near your desk, or keep it open during your next incident.

## Before anything else

**Is anyone at risk, or is this above your pay grade?** Harassment, threats, a crisis, a possible breach or reportable incident, a legal request, a question about whether a law applies, or suspected wrongdoing: stop troubleshooting and escalate (Chapters 2 and 40). Deliberate misconduct isn't a character diagnosis. It's a report. When your org's interest and the public's part ways, Chapter 40 has the route.

## The ground rules

1. Every conflict is between at least two stacks.
2. Peer layers talk to peer layers. Find the layer of the fault, fix from wherever you can reach, and verify the fix arrives.
3. Lower layers gate upper layers. Find the lowest broken sublayer first.
4. Everything surfaces at Layer 8. Run the swap test before you blame a person.
5. Check your own hop first.
6. Diagnose configuration, never character.

## The method

Capture, identify the PDU, read the headers, follow the path, find the corrupted layer, check headers against payload, fix so it reaches the layer that broke, verify end to end (Chapter 35).

## Layer 8: the person

| Sublayer | Core symptom | First command | First fix |
|---|---|---|---|
| Device profile | Two people reacting oppositely to the same situation | `show version self` | Treat it as mismatched defaults, not a fault |
| 8.1 Physical | Faults everywhere at once; a text thread getting hotter | `show environment self` | Sleep, eat, or upgrade the link to a call |
| 8.2 Data Link | Instant sharp replies; going silent; repeating louder | `show interface status` | Store-and-forward; break the loop, with a recovery timer |
| 8.3 Network | Requests to one person always sink | `show ip route <person>` | Check the route source; be boringly consistent |
| 8.4 Transport | "I told you" vs "you never told me" | `show tcp window <person>` | Lead with the point, three max, ask for a checksum |
| 8.5 Session | Ambushes, walkouts, the same argument three times | `show session state` | Ask for the conversation; name your mode; close with a FIN |
| 8.6 Presentation | Neutral messages landing as attacks | `show ip nat translations` | Exact words; three readings; ask what they meant |
| 8.7 Application | Both sides repeating the same demand | `show interests` | "What are you trying to accomplish?" |

## Layer 9: the organization

Start with the swap test. If swapping the people would stop it, go back to Layer 8.

| Sublayer | Core symptom | Usual owner | First command | First fix |
|---|---|---|---|---|
| Org profile | "How we do things" clashes between groups | Rarely changeable | `show version org` | Find the reason behind the default first |
| 9.1 Physical | Two teams fighting over the same people or money | Finance, leadership | `show power inline` | Make the queue visible; offer options |
| 9.2 Data Link | Work bouncing between teams | Directors, team leads | `diff handoff-spec` | Agree what "ready" means with each neighbor |
| 9.3 Network | Proposals that vanish without a no | Nobody, fully | `show ip route decision` | Ask "who else should I talk to?"; pre-wire |
| 9.4 Transport | "Nobody told us"; everything's urgent | IT ops, team leads | `show authoritative-source` | Declare systems of record |
| 9.5 Session | Two people both sure they own the decision | Process owners | `show decision-rights` | Ask "who decides?"; close sessions explicitly |
| 9.6 Presentation | Bad news arrives late; neutral messages read as blame | Leadership, leads | `show alert-handling` | Thank the messenger; go first on your own mistakes |
| 9.7 Application | Every team hits its target and the service still fails | Whoever writes scorecards | `diff metrics outcomes` | Read the other team's scorecard |

## Layer 10: the environment

First, always: `show rule-source`. Statute, regulation, guidance, contract, standard, policy, procedure, or habit? Can I see the text? Who can grant an exception?

| Sublayer | Core symptom | First command | First fix | Bring in |
|---|---|---|---|---|
| 10.1 Physical | "The data's in Canada, so we're fine" | `show data-location` | Map logs, support access, and backups too | Privacy, legal |
| 10.2 Data Link | "Whose responsibility is that?" during an incident | `show demarc` | Write the responsibility matrix | Legal, procurement |
| 10.3 Network | "The insurer requires..." with no document | `show route-origin` | Get the original | Compliance |
| 10.4 Transport | A requirement much broader than its source | `traceroute <requirement>` | Find the hop where it changed shape | That hop's owner |
| 10.5 Session | "We'll have the report next month" | `show certificate expiry` | Track assurance like certificates | Compliance, auditor |
| 10.6 Presentation | Two sites follow one policy differently | `show parser-mode` | Fix the specification, not the reader | Policy owner |
| 10.7 Application | "The rules don't allow it," no reason given | `show intent <rule>` | Design for the protected interest | Privacy, compliance |

## Across the stack

| PDU | Layer | Wrapped in | Delivery |
|---|---|---|---|
| Rule | 10 | Jurisdiction, role, source, scope | Broadcast (statute), multicast (standard you joined), unicast (contract) |
| Directive | 9 | Owner, deadline, budget, house reading | Mostly unicast and multicast inside the org |
| Message | 8 | Tone, relationship, mood, history | Unicast, sometimes broadcast |

| Header field | The question to ask |
|---|---|
| Src, Dst | Who's it really from, and who actually has to act? |
| Via | Who forwarded it to me, and who did they get it from? |
| Type | What kind of thing is this: fact, request, decision, statute, contract? |
| DSCP | What's marked, and what's actually staffed or funded? |
| Hop limit | How many times has this been retold? |
| Flags | Urgent, must land whole, confidential, political? |
| Cache TTL | How old is this, and is anyone acting on an older version? |
| Checksum | Has anyone checked with the original source? |

## Choosing an approach

| If... | Use | Chapter |
|---|---|---|
| Symptoms are vague, or it's during or after an incident | Bottom-up | 36 |
| A clear disagreement about a decision, in a healthy relationship | Top-down | 36 |
| You're not sure | Divide and conquer: "can we have a working conversation at all?" | 36 |
| A sharp Message, a Directive "from above," or "compliance says" | Decapsulation | 36 |
| A message, decision, or requirement got distorted along the way | Traceroute | 37 |
| Everyone has a theory about everyone | Packet capture | 38 |
| You can't meet a requirement as written | Compensating control or exception | 39 |
| It needs someone else to act | Influence, write it up, or open a TAC case | 40 |

## Never

- Never route around a legal, safety, security, or audit control.
- Never frame a structural fault as one person's character.
- Never trade away a control to get something done.
- Never alter or backdate evidence.
- Never absorb a fault so quietly that its owner doesn't know it exists.

## After the fix

Summarize what you agreed, and ask the other end to confirm. Write it down where it'll survive a reload. Check in when you said you would. Verify that it held, end to end.
