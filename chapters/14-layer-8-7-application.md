# 8.7 Application: The Secret Behind the Request

*Needs, Interests, and Values*

Every helpdesk has seen this ticket:

> "Please open port 3389 on the firewall to my desktop. Thanks."

The answer is no. Exposing RDP to the internet is how you end up in an incident report. So the ticket gets rejected, the user escalates, their manager gets involved, and now there's a meeting about why IT is "blocking the business."

But the user doesn't actually want port 3389 open. They don't know what port 3389 is. They found a forum post. What they want is to finish the quarterly report from home on Sunday without driving in. That's a completely solvable problem, and it has nothing to do with the firewall.

The ticket asked for a solution. The person needed something else. That's 8.7, and it's where most of the arguments that seem impossible turn out to have an answer.

## What lives at this layer

8.7 is the actual content of a conflict: what each person wants, and why.

- **Positions:** what someone says they want. "Open the port." "No changes this week." "I need admin rights."
- **Interests:** why they want it. The underlying needs, worries, and goals that the position is meant to serve.
- **Needs:** deeper and more universal: feeling in control of your work, feeling competent, feeling connected to the people you work with.
- **Values:** what someone believes is important or right. Security, speed, fairness, process, autonomy.

Everything below this layer is about getting a message delivered and understood. This layer is about the message itself. And it's the layer most people jump to first, which is a problem, because if the lower layers aren't working, 8.7 conversations don't go anywhere.

## The networking analogy

### The XY problem

Anyone who's spent time on technical forums knows the **XY problem**. Someone wants to do X. They decide Y is the way to do it. Y doesn't work, so they ask for help with Y, without ever mentioning X. Everyone spends an hour helping with Y, when the real answer to X was something else entirely.

"How do I get the last three characters of a filename?" (They want the file extension, and extensions aren't always three characters.)

Positions are Y. Interests are X. Most conflicts are two people arguing about their Ys.

**What this predicts:** when you hit a hard "no," stop arguing about the Y and ask about the X. "What are you trying to accomplish?" is the single most useful question at this layer.

### Headers and payload

A router only looks at headers. It doesn't care what's inside the packet. It reads the destination, makes a decision, and moves on.

Most conflict gets handled the same way. Everyone reacts to the headers (the stated position, the demand, the tone) and nobody opens the payload. The payload is where the actual need is.

**What this predicts:** to resolve something at 8.7, you need deep packet inspection. You have to look past what someone's asking for and into what they need.

### Infrastructure services

Every network depends on a few core services that nobody thinks about until they break: DNS, DHCP, time sync. When one of them fails, the symptoms rarely point at it. DNS breaks and people report "the internet is down" or "email isn't working." The error shows up everywhere except where the fault is.

People have a few core needs that work the same way. When one is threatened, the conflict shows up as something else. An argument about a ticketing process might really be about someone feeling their judgment isn't trusted. A fight about who owns a project might really be about feeling sidelined. The argument is the symptom. The threatened need is the fault.

**What this predicts:** when an argument seems out of proportion to its topic, check the infrastructure services. Something more basic is probably broken.

### Two applications, one port

Two services on the same IP can't both bind to port 443. One gets it, one fails. That's a real conflict, and no amount of good communication changes it.

But network engineers solve this all the time without picking a loser. A reverse proxy can put both services behind 443 and route by hostname. Or you give them separate IP addresses. The conflict was real, but only on one field. Route on a different field and both services run.

Some value conflicts are like that. Security and speed really do pull against each other. But "security vs speed" across the board is rarely the actual conflict. It's usually security vs speed on one specific change, at one time, for one system. Split on a different field (scope, time, risk level) and both can often be served.

**What this predicts:** when values truly clash, don't try to merge them. Look for a different field to route on.

> **Where the analogy breaks:** A packet's payload is fixed. It is what it is. People's interests aren't always fully formed, and sometimes the person doesn't know their own X until someone asks. Interests also shift during a conversation: being listened to can change what someone wants. And some value conflicts really are one port with no proxy. When that happens, the answer is a policy decision, and it belongs to Layer 9.

## The theory behind it

### Positions and interests

The core framework for this layer comes from Roger Fisher and William Ury's *Getting to Yes*, the product of the Harvard Negotiation Project (Fisher et al., 2011). Its approach, often called **principled negotiation** or interest-based negotiation, rests on four ideas:

1. **Separate the people from the problem.** Deal with the relationship (8.3 through 8.6) and the substance (8.7) as separate things.
2. **Focus on interests, not positions.** Positions are often incompatible. The interests behind them often aren't.
3. **Invent options for mutual gain.** Brainstorm before you decide. Don't assume the pie is fixed. (Two applications, one port: look for the proxy before you pick a loser.)
4. **Insist on objective criteria.** Settle disagreements by reference to something both sides accept as fair: vendor documentation, policy, data, precedent. Not by who pushes harder. (Query the authoritative server, not the loudest cache.)

*Getting to Yes* tells an old story that Fisher and Ury credit, in their acknowledgments, to the management writer Mary Parker Follett. In her original 1925 version, she was in a small reading room at the Harvard Library. Someone wanted the window open. She wanted it shut. The positions were incompatible: a window can't be open and shut. But the interests weren't. The other person wanted fresh air. Follett didn't want a cold draft blowing on her. So they opened the window in the empty room next door: fresh air, no draft (Follett, 1941). Neither position was satisfied. Both interests were.

Fisher and Ury also gave us the **BATNA**: your Best Alternative To a Negotiated Agreement. It's what you'll do if this conversation doesn't produce a deal. Knowing yours keeps you from accepting a bad deal or rejecting a good one. Knowing theirs helps you understand why they're holding firm.

William Ury's follow-up, *Getting Past No* (Ury, 1991), focuses on difficult counterparts. Two ideas from it are especially useful. "Go to the balcony" means stepping back mentally before reacting (that's the 8.2 fix, in negotiation language). "Build a golden bridge" means making it easy for the other person to say yes without losing face.

### Three needs that sit under almost everything

**Self-Determination Theory**, developed by Edward Deci and Richard Ryan, proposes that people have three basic psychological needs (Deci & Ryan, 2000; Ryan & Deci, 2000):

- **Autonomy:** feeling that you have some control over your own work and choices.
- **Competence:** feeling effective and capable at what you do.
- **Relatedness:** feeling connected to and respected by the people around you.

Research in workplaces backs this up. A large review found that satisfying these three needs is consistently linked to better well-being and motivation at work, and more modestly to performance, and that frustrating them is linked to the opposite (Van den Broeck et al., 2016).

These are the infrastructure services. Plenty of IT conflicts make more sense once you see which need is under threat:

- A change approval process that requires sign-off for everything threatens **autonomy**.
- A user told "you don't understand, just let us handle it" has their **competence** threatened.
- A team that's excluded from a decision that affects them feels their **relatedness** threatened.

The person won't say "my need for autonomy is being frustrated." They'll argue about the process.

> **Evidence check (E1, E3, E5):** Self-Determination Theory is well supported, including in workplace research. You may know Maslow's hierarchy of needs better. It's a famous pyramid, but when researchers tested it, they found little support for the strict ranking it proposes (Wahba & Bridwell, 1976). It's fine as a poster. Use SDT for troubleshooting. You may also run into **SCARF** (Status, Certainty, Autonomy, Relatedness, Fairness), a popular model from the leadership consulting world (Rock, 2008). It's a decent checklist, but its neuroscience framing goes well beyond the evidence. Treat it as a conversation tool.

### Values

Shalom Schwartz's research on values, first across 20 countries and later many more, found a consistent set of basic values and, importantly, consistent **tensions** between them (Schwartz, 1992). Some values naturally pull against each other: valuing security, conformity, and tradition tends to conflict with valuing self-direction and stimulation.

IT lives on that fault line. Security and change control sit on one side. Innovation, speed, and autonomy sit on the other. When Kenji and Marcus argue about a firewall change, each of them is often standing on a value the other one is pushing against, and the change is just where they meet.

That's not a problem to fix. Both values are legitimate, and an organization needs both. It's a tension to manage, by being clear about which value wins in which situation. That usually means a Layer 9 decision: a policy that says what risk level needs which approval.

## In the packet

At 8.7, a Directive arriving from the organization becomes someone's **Interest**: "I need this done." That's the handoff point between Layer 9 and Layer 8, and it's where two things that look identical get confused. A person's interest and the org's Objective (9.7, Chapter 22) often travel together, but they aren't the same, and a position at 8.7 is sometimes a Directive's payload in disguise. When Kenji won't budge on a firewall rule, the position may be his, the interest may be his team's metric, and the purpose may be a Rule two layers further down.

That's why the XY question, "what are you trying to accomplish?", sometimes needs asking more than once. The first answer is a person's interest. Ask again and you may reach a Directive. Ask once more and you may reach a Rule and the harm it exists to prevent. Chapter 36 turns that into a method: decapsulating all the way to the purpose.

## Failure symptoms

| Symptom | Likely cause | Network equivalent |
|---|---|---|
| Both sides repeating the same demand | Arguing positions | Two hosts stuck on the same rejected request |
| A request for a specific technical solution from a non-technical person | Solution offered instead of need | The XY problem |
| An argument out of proportion to its topic | Threatened core need | DNS failure showing up as "email's broken" |
| "You just don't get it" from both sides | Different values | Two applications on one port |
| Agreement that satisfies nobody | Split the positions, ignored the interests | Compromise on the wrong field |
| A deal that collapses later | One side's interest was never surfaced | Payload never inspected |
| Someone holding firm against a reasonable offer | Their BATNA is better than you think | They have another route |

## Show commands

```
layer8# show positions
! What exactly is each side asking for?
! Is that a goal, or someone's idea of how to reach a goal?
```

```
layer8# show interests
! Why do they want that? What would it let them do?
! What are they worried will happen if they don't get it?
! What do I actually need, underneath what I'm asking for?
! Which core need might be under threat: autonomy, competence, or relatedness?
```

```
layer8# show policy-map
! What does each side value most here: security, speed, control, fairness?
! Is this a values tension that needs a policy decision instead of a negotiation?
! What's my BATNA? What's theirs?
```

## Fixes

### Ask about the X

When someone hands you a position, ask about the interest behind it. The phrasing matters. "Why?" can sound like a challenge. These work better:

- "What are you trying to get done?"
- "What would that let you do?"
- "What's the worry if we don't?"
- "Help me understand what's driving the deadline."

### Share your own X

Interests work both ways. If you're the one saying no, say why in terms of your interest, not your position. "Policy says no" is a position. "If this server gets compromised, it can reach the payment system, and that's an audit finding we can't afford" is an interest, and it invites problem-solving instead of escalation.

### Design before you choose

Once both sides' interests are on the table, treat it as a design problem: two applications want one port. Before anyone evaluates anything, list every architecture that could carry both. A reverse proxy is one service fronting both, like a shared intake for two teams' requests. Split routing sends the change through one path and the emergency fix through another. A separate address means the pilot gets its own segment. A schedule-based ACL means one team gets the window weeknights and the other gets it weekends.

Write the designs down before you rank them. Separating "what could work" from "which one" keeps people from killing a design before it's drawn, which is what Fisher and Ury mean by inventing options before deciding. Compromise sounds like losing. A design with two services up sounds like engineering. And remember the window in the next room: the best design often changes a field nobody was arguing about.

### Query the authoritative source

When two people quote different answers, they're usually reading two caches. In DNS you'd settle it by querying the zone's authoritative server directly, not whichever resolver answered first. Do the same: agree on the authoritative source before you look at the answer. "Can we agree the vendor's support matrix decides this, whichever way it comes out?" Then go read it together.

Good authoritative sources are the vendor documentation, the security policy, the SLA, the monitoring data, the RFC, or what similar organizations do. Fisher and Ury call these objective criteria. Agreeing on the source first matters, because once someone has seen the answer, they'll argue about which server counts. It moves the argument from "my opinion vs yours" to two engineers reading the same record.

### Check the infrastructure services

If the argument seems too big for its topic, ask yourself which core need might be threatened. Then address that directly. Sometimes giving someone a real choice in how something gets done (autonomy), acknowledging their expertise (competence), or including them in the decision (relatedness) dissolves a conflict that looked like it was about something else.

### Let them announce the route

A good failover is graceful: traffic moves to the new path without anyone seeing a drop. Give the other person the same thing. Make it easy to say yes without it looking like losing. Credit their concern, build their idea into the design, and let them announce the solution to their team. Ury calls it building a golden bridge. In routing terms, the best path wins faster when its owner gets to advertise it.

### If it doesn't work

Sometimes every design fails one side's interest. It's one port, there's no proxy, and the two of you have stopped making progress.

- **Know your backup route.** Before the meeting, know what happens if there's no agreement. That's your BATNA, and it's a floating static route: you don't use it unless the dynamic path fails, but it keeps you from accepting a bad deal just to end the argument.
- **Escalate together.** Don't escalate against each other. "We've got two designs, and each one protects something real. Let's take both to Linda, with what each one costs." A joint escalation with both interests stated fairly gets decided on the merits. A race to the manager's office gets decided on who arrived first.
- **Hand values clashes to policy.** If the same fight comes back every month, the next section applies.

### Route values conflicts to policy

If it really is a values clash, stop negotiating it case by case. Push for a clear rule at Layer 9: what kind of change needs what kind of review, what risk level is acceptable, who decides. It takes the fight out of each individual decision.

> **Check your own stack:** Next time you're about to say no, ask yourself: am I protecting an interest, or defending a position? Can I say the interest out loud?

## Scenario

It's the week after a rough month-end close at Halvorsen Freight (the one where Sam froze on the call back at 8.2). Beverly Shaw, the accounts payable supervisor, sends a request to the helpdesk:

> "I need local admin rights on my laptop. Please make this happen before the next month-end."

Tomás Herrera escalates it to Kenji Sato in security, and Kenji's answer is fast: no. Local admin rights for business users are against policy, full stop. Beverly replies to the thread and CCs her director, the controller.

Now there's a meeting on the calendar, and everyone's walking in with a position.

**The wrong first guess:** It looks like a values clash. Security vs the business. Kenji will defend the policy, Beverly will argue she's blocked from doing her job, and the controller will want IT to explain itself. Best case, someone compromises: maybe temporary admin rights for month-end week, which satisfies nobody and creates an audit problem.

**The actual fault:** Tomás asks for 15 minutes with Beverly before the meeting, and he asks the X question: "Walk me through what goes wrong at month-end. What would admin rights let you do?"

It turns out the invoice approval add-in, the one that kept failing last month, updates itself automatically. The update needs admin rights, fails silently on her laptop, and leaves the add-in half-updated and broken. That's why the ticket kept getting reopened: most fixes got undone by the next auto-update. Beverly had worked out on her own that if she had admin rights, the update would succeed. She's not wrong.

Her interests, once they're on the table:

- Month-end close can't fail. She's accountable to the controller for it.
- She lost most of a day last month and doesn't want it to happen again.
- She's good at her job, and being told "no" by IT without any explanation made her feel like she was being treated as the problem. That's competence.

Kenji's interests, which Tomás asks him about separately:

- Local admin rights on finance laptops would be flagged in the annual audit. That's a Layer 10 constraint, not a preference.
- Finance laptops are high-value targets. Admin rights would make a phishing compromise much worse.

None of these interests conflict. The positions did.

**The fix:** In the meeting, Tomás opens by stating both sides' interests, out loud, before anyone states a position. Kenji explains the audit requirement as an objective criterion, not "because policy." Beverly explains the add-in failures, which Kenji had never heard about.

Then they invent options:

- Package the add-in so it updates through the company's software deployment tool, with admin rights handled centrally. That takes the update out of Beverly's hands entirely.
- Pin the add-in version during the last week of each month, so nothing updates during close.
- Have the helpdesk run a quick readiness check on the finance team's add-ins on the 25th of every month.
- Give Beverly a direct line to Tomás during close week.

They do all four. Kenji gets no admin rights and no audit finding. Beverly gets a close that won't break on the add-in, and the direct line and readiness check take care of relatedness and competence. She has a partner in IT now, not a ticket queue.

The golden bridge: Kenji makes a point of saying in the meeting, in front of the controller, that Beverly figured out the auto-update problem before IT did. That's true, and it lets her walk out having won something.

**Verification:** Within two closes, month-end goes through without a single add-in ticket (Chapter 41 explains the extra month). Beverly sends Tomás a two-line thank-you email and CCs the controller.

(How the original ticket got to this point, and why it took four reopens and a director's CC to get here, is its own story, and it goes all the way up to Layer 9. Chapter 41 traces it.)

> **Above your pay grade:** Interest-based negotiation works for workplace disagreements about resources, process, and priorities. Some conflicts at this layer involve ethics or law: being asked to bypass a control you're responsible for, to falsify a record, to hide an incident, or to do something you believe is unsafe. Those aren't negotiations. Take them to your manager, compliance, legal, or HR, and if your organization has an ethics hotline, that's what it's for. See Chapter 2.

## Key takeaways

- Positions are what people ask for. Interests are why. Positions often conflict when interests don't.
- Most hard requests are XY problems. Ask what the person is trying to accomplish.
- Three core needs sit under a lot of conflict: autonomy, competence, and relatedness. When one is threatened, the argument shows up somewhere else.
- Use objective criteria to move from "my opinion vs yours" to "what does the standard say?"
- Some values really do clash. Don't merge them. Route on a different field, or push the decision to policy.
