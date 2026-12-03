# It Lurks Above the Stack

*The Stack Above the Stack*

Chapter 1 opened with three meetings: the bridge call that ran two hours past the fix, the firewall fight that survived a change of cast, and the project stopped cold by "compliance won't allow it."

All three felt like people problems. Everyone left each meeting with a theory about someone else's attitude. But they live at three different layers. The first one really is about people: tired bodies, a bad medium, a message nobody confirmed. The second is about the organization, and you can tell because the fight survived a complete change of cast. The third is about the world outside the organization, a rule that arrived through so many hands that nobody could see it anymore.

This chapter builds the map that tells them apart.

## Three layers, seven sublayers each

The old joke gives us Layer 8 (the user), Layer 9 (the organization), and Layer 10 (government, regulation, and everything else above the org). This book takes all three seriously, and gives each one the same treatment OSI gives the network: seven sublayers, each with one job.

| Sublayer | Layer 8: the person | Layer 9: the organization | Layer 10: the environment |
|---|---|---|---|
| .7 Application | Needs, interests, and values | Strategy, metrics, and incentives | Intent and public interest |
| .6 Presentation | Encoding, decoding, and bias | Culture and interpretation | Interpretation and culture |
| .5 Session | Opening, holding, and closing hard conversations | Governance and decision rights | The assurance lifecycle |
| .4 Transport | Reliable delivery of meaning | Channels and escalation paths | How rules are made and delivered |
| .3 Network | Trust, reputation, and routing | Power and influence | Institutions and stakeholders |
| .2 Data Link | Emotional regulation | Boundaries and handoffs | Legal roles and boundaries |
| .1 Physical | Body state and medium | Capacity and placement | Location and jurisdiction |
| Cross-cutting | Device profile | Org profile | Rule-source table |

Under each layer sits a cross-cutting tool, the equivalent of `show version`. It doesn't live at one sublayer because it shapes all of them. A person's **device profile** is their personality defaults (Chapter 7). An organization's **org profile** is the kind of org it is: its size, sector, funding, and stage of life (Chapter 15). And at Layer 10, the **rule-source table** tells you what kind of rule you're looking at, because a statute, a contract clause, and a habit with a compliance badge all look the same until you ask where they came from (Chapter 23).

### Why the same seven at every layer

You could fairly ask whether three different things really break into the same seven pieces, or whether we've forced them to. The best answer is to read the table across instead of down. Each row is doing the same job at a different scale.

- **.1 Physical** is what physically exists and where it sits. A person's body and the medium they're talking over. A team's headcount, budget, and location. The jurisdiction your data lives in. If any of these is wrong, nothing above it works, the same way a bad cable makes the routing protocol irrelevant.
- **.2 Data Link** is the boundary and what checks traffic crossing it. Inside a person, that's emotional regulation: noticing a reaction before you forward it. Inside an org, it's team boundaries and handoffs. Outside it, it's legal roles: where your responsibility ends and someone else's begins.
- **.3 Network** is routing: whose input actually gets through. Trust between two people, power and influence inside the org, and the institutions whose requirements route to you through others.
- **.4 Transport** is delivery. Did the meaning arrive between two people? Did the request arrive through the right channel? Did the rule arrive intact after passing through regulation, guidance, contract, and policy?
- **.5 Session** is the managed exchange with a beginning and an end. A hard conversation, a governance process, an audit cycle.
- **.6 Presentation** is interpretation. A person's decoder, an org's culture, and a profession's or country's way of reading the same rule.
- **.7 Application** is purpose. What the person needs, what the org is actually optimizing for, and what the rule exists to protect.

That's not proof the model is right. It's a decent sign it isn't arbitrary, and it pays off in a practical way: once you know what a row is for, you know roughly what to check at every layer. A delivery problem at 8.4 and a delivery problem at 10.4 call for the same instinct, which is to find out what was sent and compare it with what arrived.

> **Evidence check (E4):** The order of the sublayers is a teaching device, not a research finding. There's good research behind what lives at each sublayer, and the chapters that follow cite it. Nobody has shown that culture "sits above" decision rights, or that people process conflict in exactly this sequence. The order is useful because it puts the things that are cheapest to check and most likely to break everything else at the bottom, which is where a good troubleshooter starts anyway.

## The ground rules

The model is only a diagram until you add the rules for using it. There are six, and the rest of the book leans on every one.

### 1. Every conflict is between at least two stacks

OSI describes two hosts talking. So does this model. Between two people, there's your stack and theirs. Between two teams, each runs its own local Layer 9 config: its own metrics, channels, handoff rules, and culture. Between your org and a regulator, there's your org's reading of a rule and the regulator's. A conflict is a fault in a connection, and a connection has two ends.

### 2. Peer layers talk to peer layers

Find the layer of the fault, fix from wherever you can reach, and verify the fix arrives. Where the fault starts and where you can act are often different places, and that's fine as long as the fix gets there. If two people want different things (8.7), better listening (8.4) will help them have the conversation, but it won't make their goals line up. If two teams are measured on opposite metrics (9.7), no amount of coaching the people on those teams will fix it. If a rule really does apply to your data (10.1), arguing about the auditor's tone won't change that.

The most common mistake in this whole book is applying a real fix at the wrong layer. It's like replacing a cable to fix a routing loop: a perfectly good action, aimed at the wrong place.

### 3. Lower layers gate upper layers

Within each layer, find the lowest broken sublayer first. Someone who's slept three hours and is mid-panic (8.1, 8.2) is in poor shape to evaluate your well-reasoned proposal (8.7). A team at 100% utilization (9.1) can't follow the best-designed process (9.5). An argument about a rule's intent (10.7) is premature if nobody has checked that it applies to this data in this jurisdiction (10.1).

Lower sublayers are also cheaper to check, and faults there cause symptoms everywhere above. That's why so many long arguments end the moment someone asks a lower-layer question: "Wait, how long has he been up?" or "Hang on, is this data even in scope?"

### 4. Everything surfaces at Layer 8

This is the rule that makes the whole stack necessary. Organizational and environmental faults almost never show up as organizational or environmental. They show up as people who "can't get along," a manager who "doesn't listen," a security analyst who "says no to everything." People are what you can see, and we tend to explain behavior with character rather than circumstance (that's the fundamental attribution error, which we'll meet properly at 8.6).

So Layer 9 and Layer 10 problems wear Layer 8 costumes. The diagnostic that sees through the costume is the **swap test**: if you swapped the people and the conflict would carry on, it isn't a Layer 8 problem. It's the hardware swap you already know. Replace the device, and if the fault persists, it wasn't the device. Chapter 15 adds two more tests, but the swap test is the one you'll use most.

### 5. Check your own hop first

Before you troubleshoot the far end, check your own interface. You'd do this with any network problem: verify your own NIC, your own IP config, your own default gateway, before you call the ISP.

At every layer, that means something slightly different. At Layer 8, it's your own state: are you rested, regulated, and reading this fairly? At Layer 9, it's your own team's config, because your team is somebody else's Layer 9. At Layer 10, it's your own org's reading of the rule, because a lot of what feels like "the regulator" is your organization's interpretation of the regulator, written by people you can talk to.

And across all three, you're a hop. Every message you receive, you'll pass on to someone, with your own headers added. Check what you added before you blame what arrived.

### 6. Diagnose configuration, never character

The model describes the state of a connection, a configuration, or a path, at a moment in time. It says "the link was flooded on Tuesday's call," "the two teams' handoff specs don't match," or "the internal standard is stricter than the contract." It never says "Marcus is an 8.2 problem," "that's a toxic team," or "the regulator is unreasonable."

That's not just politeness. It's accuracy. Configurations change. A port that's err-disabled now can be up in five minutes, a handoff can be rewritten, and a policy can be reviewed. Turn a temporary state into a permanent label and you've stopped troubleshooting.

## One request, all three layers

Here's how the three layers show up in a single ordinary request. It's year three at Halvorsen Freight, and the company now moves lab specimens for Kestrel Ridge Health, a hospital network in Ontario.

At 4:50 on a Friday, Marcus Webb, a senior network specialist, gets a chat message from his manager, Dana Kowalski:

> "Need the specimen-tracking VLAN locked down before the Kestrel Ridge review. Monday?"

Marcus reads it once and types, "Another Friday fire drill. Sure." He spends his Saturday rebuilding the VLAN's firewall policy from scratch. On Monday, the review finds a gap anyway, and Marcus decides compliance will never be satisfied.

Now pull the message apart, the way you'd pull apart a packet in Wireshark. It has layers.

**The Message (Layer 8)** is what actually crossed the wire between Dana and Marcus.

- **8.1:** chat, at 4:50 on a Friday, from someone who'd been in meetings since 8.
- **8.2:** Dana was anxious. She'd just found out about the review.
- **8.3:** Marcus's route to Dana carries some history. Her last "quick" Friday ask turned into a weekend.
- **8.4:** fourteen words, no context, no request to confirm what "locked down" means.
- **8.6:** Marcus decodes it as "you dropped this, fix it," which isn't what Dana meant.

**The Directive (Layer 9)** is what the org was actually asking for, wrapped inside that Message.

- **9.7:** the security team is measured on passing customer reviews, so "pass Monday" became the objective.
- **9.5:** a change to a production VLAN needs CAB approval, which nobody had scheduled.
- **9.4:** the request arrived as a chat, not a ticket, so it existed in no queue and nobody's capacity plan.
- **9.1:** nobody allocated time for it. It landed on top of Marcus's existing week.

**The Rule (Layer 10)** is the innermost payload.

- **10.2:** Halvorsen handles specimen data on Kestrel Ridge's behalf, and its contract requires that access to that data be restricted to the people who need it, and logged.
- **10.5:** Kestrel Ridge's review checks whether that's true and whether there's evidence.
- **10.7:** the purpose underneath all of it is that patients shouldn't be harmed because their health information was exposed.

Marcus reacted to the outermost header: tone, timing, and history. That's what everyone does, because the outer header is the only part that touches the wire. He never got to the payload, and neither did Dana's message, because nobody had written it down. The actual requirement was narrower than a rebuild: restrict access to three application servers, and turn on logging. Done properly, it was a two-hour change with a clean audit trail. Done as a Saturday fire drill, it was a full redesign that still missed the logging, because nobody told Marcus that logging was half the point.

Run the stack and the faults are clear. At Layer 8, a loaded message went over a lean medium with no checksum. At Layer 9, the request skipped the channel and the capacity plan. At Layer 10, nothing was broken at all. The rule was reasonable and the contract was clear. But it arrived three wrappers deep, and nobody unwrapped it.

That's the pattern this book keeps coming back to. **The fault usually isn't where the conflict surfaces.** It surfaces at Layer 8, because that's where people are. It often lives a layer or two down in the packet.

## Rules, Directives, and Messages

That walk used three words you'll see constantly from here on, so here's the short version. The next two chapters give the long one.

| Layer | Its PDU | What it is |
|---|---|---|
| 10 | **Rule** | A law, regulation, standard, contract obligation, or norm, as it applies to an organization |
| 9 | **Directive** | A policy, decision, process, priority, or assignment, as it reaches a team or a person |
| 8 | **Message** | What one person actually says or does to another |

They nest the way OSI's PDUs do. In OSI, the most abstract data (the application's) is the innermost payload, and each lower layer wraps it in its own header. Here, the Rule is the innermost payload. The org wraps it into a Directive. A person wraps that into a Message. And **only the Message ever touches the wire** between two people.

```mermaid
flowchart LR
    subgraph MSG["Message (Layer 8, on the wire)"]
        direction LR
        H8["Layer 8 header:<br>tone, timing,<br>relationship, mood"]
        subgraph DIR["Directive (Layer 9)"]
            direction LR
            H9["Layer 9 header:<br>owner, deadline,<br>channel, metric"]
            subgraph RULE["Rule (Layer 10)"]
                direction LR
                H10["Layer 10 header:<br>jurisdiction,<br>role, source"]
                P["Payload:<br>the purpose"]
            end
        end
    end
    H8 ~~~ DIR
    H9 ~~~ RULE
    H10 ~~~ P
```

Two consequences shape the rest of the book:

1. **Receivers react to the outer header first.** A switch only reads the outer header, and so do most people, most of the time. Tone, timing, and history get read before the payload, and often instead of it.
2. **Every hop can change the payload.** A router doesn't rewrite the packets it forwards. People and orgs do it constantly. That's why Chapter 6 gives every PDU a header with a field for who it really came from.

> **Where the analogy breaks:** Network layers have clean boundaries enforced by headers. People and organizations don't. A strong emotion changes how you read a Directive. An org's culture shapes which Rules it even notices. A flooded nervous system can take several sublayers down at once, more like a power failure than one bad cable. And unlike a router, every hop in this stack rewrites the payload a little. Use the layers as a map of where to look, not as a claim about how minds or companies are wired.

## Show commands

Every layer has its own diagnostic commands, written as CLI blocks, and you'll meet them chapter by chapter. Each layer has its own prompt (`layer8#`, `layer9#`, `layer10#`), and the commands that cross layers use `stack#`. This is the first one, and you'll use it more than any other:

```
stack# show layer
! Where did this conflict surface, and where might it actually live?
! Would it carry on if you swapped the people? (If yes, look above Layer 8.)
! Is there a Directive inside this Message? A Rule inside the Directive?
! What's the lowest sublayer I haven't checked yet?
```

## The map

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 320, "nodeSpacing": 30, "rankSpacing": 40}}}%%
flowchart TB
    L10["Layer 10: the environment<br>10.1 to 10.7, rule-source table"]
    L9["Layer 9: the organization<br>9.1 to 9.7, org profile"]
    L8["Layer 8: the person<br>8.1 to 8.7, device profile"]
    OSI["Layers 1 to 7:<br>the network you already know"]
    L10 -->|"Rule, wrapped by the org"| L9
    L9 -->|"Directive, wrapped by a person"| L8
    L8 -->|"Message, on the wire"| OSI
```

Here's where we're going:

- **Chapters 5 and 6** finish the model: the three PDUs and their sublayer data types, and the header every PDU carries.
- **Part II, Layer 8,** is the person: the device profile, then 8.1 through 8.7.
- **Part III, Layer 9,** is the organization: the org profile and the swap test, then 9.1 through 9.7.
- **Part IV, Layer 10,** is the environment: the rule-source table, then 10.1 through 10.7.
- **Part V** follows PDUs across the layers: how a Rule becomes a Message, how signals climb back up, and what breaks in transit.
- **Part VI** turns everything into one method, and **Part VII** runs eight real-feeling cases through the whole stack.

## Key takeaways

- The stack above the stack has three layers, the person, the organization, and the environment, and each has seven sublayers that mirror OSI and do the same job at a different scale.
- Six ground rules: two stacks, peers talk to peers, lower gates upper, everything surfaces at Layer 8, check your own hop, and diagnose configuration rather than character.
- The swap test tells a Layer 8 problem from one above it: if the conflict would survive a change of people, look higher.
- A Rule gets wrapped into a Directive, which gets wrapped into a Message. Only the Message touches the wire, so the outer header gets read first.
- The fault usually isn't where the conflict surfaces. Unwrap before you react.
