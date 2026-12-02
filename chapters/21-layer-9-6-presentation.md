# 9.6 Presentation: Invasion of the Culture Snatchers

*Culture and Interpretation*

After a bad outage, two teams read the same postmortem.

One team reads it as a record of what happened and what everyone learned. The other reads it as a list of who got blamed, and notices that their team's name appears four times and the other team's appears once. The first team thinks the review went well. The second team stops volunteering information in reviews.

Same document. Same words. Two completely different messages, because each team decoded it with what it already believed about how this org treats people when things go wrong.

That's 9.6. The org doesn't just transmit events. It interprets them, and the interpretation depends on the culture it lands in.

## What lives at this layer

- **Norms.** The unwritten rules about how things are done here: how fast, how formal, how direct.
- **Values and assumptions.** What the org says it believes, and what it actually behaves as if it believes.
- **Blame vs learning.** What happens when something goes wrong, and to whom.
- **Psychological safety.** Whether people feel safe admitting mistakes, asking questions, and disagreeing.
- **Subcultures.** Different teams, functions, and sites with their own local norms and their own way of reading the same events.

## Who owns this layer

- **Leadership** sets the tone, mostly through what it does rather than what it says, and especially through how it reacts to bad news.
- **Team leads** run a local culture. Research on psychological safety finds it varies a lot between teams in the same organization, which means the team lead has real influence.
- **Everyone** reproduces the culture every day by what they reward, laugh at, and stay quiet about.

This is the sublayer where readers have the most influence over their own patch. You can't change the org's culture alone. You can change your team's.

## The networking analogy

### Docs, config, and firmware

Edgar Schein, whose work defined how most people think about organizational culture, described three levels (Schein & Schein, 2017):

- **Artifacts:** what you can see. Tools, rituals, how meetings run, what's on the walls.
- **Espoused values:** what the org says it believes. Mission statements, values posters, the slide deck from the all-hands.
- **Basic underlying assumptions:** the beliefs so deeply taken for granted that nobody states them. "Mistakes get punished." "Speed matters more than process." "Senior people's ideas win."

That maps neatly onto a network device:

- Artifacts are the **running config**. You can `show` it.
- Espoused values are the **documentation**. They describe what the device is supposed to do, and they may or may not match what it does.
- Basic assumptions are the **firmware**. You can't read it directly, everything runs on top of it, and you only see it through behavior. It's also the hardest thing to change.

**What this predicts:**

1. **Updating the documentation doesn't update the firmware.** A new values statement changes the espoused values. It doesn't change what happens to the next person who reports a mistake.
2. **To find the real culture, diff behavior against the docs.** Where the org's actions consistently don't match its stated values, you've found an underlying assumption.
3. **Firmware changes are slow and need a reboot.** Real culture change usually needs leaders to behave differently, repeatedly, over a long time, often triggered by something that makes the old assumption impossible to keep.

### What happens to the alert sender?

Every network engineer has lived with an alerting system that pages people at 3 a.m. for things that don't matter. The predictable result is alert fatigue: people mute alerts, raise thresholds, or start ignoring pages. The monitoring system trained its own operators to stop listening.

Now flip it around. In an org, people are the alert senders. When someone reports a problem (a risk, a mistake, a missed deadline, an outage they caused), the org's reaction trains everyone watching. If the sender gets thanked and the problem gets fixed, people send more alerts. If the sender gets blamed, questioned in a hostile way, or quietly sidelined, everyone learns to stop sending. Problems don't stop happening. They stop being reported, until they're too big to hide.

**What this predicts:** to read a culture, watch what happens to the next person who reports bad news, especially bad news about themselves. That one reaction tells you more than any survey. And if you want more alerts, the fix is on the receiving end: change how bad news gets received.

### Team code pages

At 8.6 (Chapter 13), each person decoded messages with their own character set, so the same bytes could mean different things to different people. At Layer 9, whole teams share a code page. It's learned from their history: what happened the last time leadership asked a question like that, what "please document your changes" meant the last time someone said it. A team that's been burned reads a neutral message as an accusation, consistently, because that's what its code page says.

**What this predicts:** when a message lands badly with a whole team, don't just look at the wording. Look at the team's history with that kind of message.

> **Where the analogy breaks:** Firmware doesn't have feelings about being upgraded. Culture does. People defend the assumptions they work by, often for good reasons: the "process is everything" culture may have come from an outage that nearly sank the company. Also, an org doesn't run one firmware image. Every team, site, and function runs its own variant, and they interoperate badly.

## The theory behind it

### Three subcultures in every IT org

Schein also described three subcultures that show up in almost every organization: **operators**, who run the day-to-day and value teamwork and practical know-how; **engineers**, who design systems and value elegant, reliable solutions with as little human error as possible; and **executives**, who focus on financial survival and see the org from a distance (Schein, 1996). Each group has a different idea of what a good outcome looks like.

IT people will recognize all three. The ops team that knows the workarounds, the engineers who want to automate the humans out, and the executives looking at a cost line. A lot of cross-team conflict is these subcultures decoding the same event with different code pages.

### Westrum: culture is information flow

Ron Westrum studied safety in organizations and described three types of culture defined by how information moves (Westrum, 2004):

| | Pathological | Bureaucratic | Generative |
|---|---|---|---|
| Oriented around | Power | Rules | Performance |
| Cooperation | Low | Modest | High |
| Messengers | Shot | Neglected | Trained |
| Responsibility and risk | Shirked | Narrow | Risks shared |
| Bridging between teams | Discouraged | Tolerated | Encouraged |
| Failure leads to | Scapegoating | Justice | Inquiry |
| New ideas | Get crushed | Lead to problems | Get implemented |

The DORA research found that teams in more generative cultures had better software delivery and organizational performance (Forsgren et al., 2018). That's what makes Westrum useful for IT: it's not just a nice idea about culture, it's connected to outcomes engineers care about.

### Psychological safety

Amy Edmondson defined psychological safety as a shared belief that the team is safe for interpersonal risk-taking (Edmondson, 1999). In her study of work teams in a manufacturing company, teams with higher psychological safety showed more learning behavior, like asking for help, talking about errors, and seeking feedback, and that learning behavior was linked to better performance.

Two things about it are often misunderstood. It's a property of the **team**, not the individual, and it varies a lot between teams in the same organization (Edmondson, 2018). And it isn't the same as everyone being nice. A psychologically safe team can have sharp disagreements. What makes it safe is that disagreeing, or admitting a mistake, doesn't cost you.

Google's internal Project Aristotle reportedly reached the same conclusion (Duhigg, 2016), but it's a company study reported by a journalist, not peer-reviewed research, so treat it as a famous example, not evidence.

### Blameless isn't consequence-free

Blameless postmortems, popularized in web operations, are built on the idea that people who give honest accounts of their mistakes shouldn't be punished for them, because otherwise nobody gives honest accounts and the org stops learning (Allspaw, 2012). Sidney Dekker's work on just culture adds the nuance: blameless doesn't mean nobody's accountable, and the line between an honest mistake and reckless behavior isn't obvious, so what matters is who draws it and how. The point is to draw that line deliberately, and fairly, rather than defaulting to blame whenever something goes wrong (Dekker, 2007).

> **Evidence check (E2, E3):** Psychological safety has a large and consistent research base, mostly survey-based and correlational. Westrum's typology is supported mainly through the DORA research program, which is large-scale survey work. Schein's model is enormously influential but comes mostly from qualitative case work, so treat it as a way to see culture, not a measurement. Blameless postmortems are a practitioner approach, consistent with the research on safety and learning.

## In the packet

At 9.6, a Directive picks up its **House reading**: how the org's culture decodes it, and therefore how it gets encoded on the way down. It's the middle member of the reading family. Below it is each person's Reading (8.6, Chapter 13). Above it is a profession's or jurisdiction's Prevailing reading (10.6, Chapter 29). In header terms, the House reading mostly writes the **Type** field: whether a request arrives as a suggestion, a mandate, or an accusation.

The most common cross-layer failure that starts here is a house reading that widens a Rule. A cautious culture reads a narrow contract clause as a broad mandate, writes the broad version into policy, and the people at the bottom of the stack experience the widened Directive as overreach from "compliance." Nobody downstream can see that the Rule was narrower. Chapter 31 follows a Rule through its house reading and shows where the scope changes.

## Failure symptoms

| Symptom | Likely fault | Network equivalent |
|---|---|---|
| People find out about problems late, when they're already big | Messengers get punished | Operators muting alerts after too many bad pages |
| The values poster says "transparency" and nobody shares bad news | Docs and firmware disagree | Documentation that doesn't match the device |
| A neutral message gets read as an accusation by a whole team | Team history | Team code page |
| Postmortems are quiet, short, and suspiciously blame-free | People hiding their part | Logging suppressed |
| "Who made the change?" is the first question after any incident | Blame orientation | Pathological culture |
| New ideas get "that won't work here" | Assumptions protecting the status quo | Firmware that rejects new config |
| Ops, engineering, and leadership each describe the same incident differently | Subculture gap | Three code pages |

## Show commands

```
layer9# show alert-handling
! What happened to the last person who reported bad news?
! What happened to the last person who admitted a mistake?
! Would I report my own mistake here, quickly, to everyone?
```

```
layer9# diff espoused-values actual-behavior
! What does this org say it values?
! What does it reward, tolerate, and punish in practice?
! Where those don't match, what's the real assumption?
```

```
layer9# show logging postmortem <incident>
! What was the first question asked after the last incident?
! Did the review find a system cause, or a person?
! Would the people involved describe it the same way leadership would?
```

## Fixes

### What you can do

**Run your team's culture on purpose.** You can't change the org's firmware, but your team runs its own local image. What you reward, how you react to mistakes, and what you laugh at are the config.

**Thank the messenger, every time.** When someone on your team reports a problem, especially one they caused, thank them before you do anything else. It's one of the most useful habits at this layer. People watch what happens to the first person who speaks up.

**Go first.** Admit your own mistakes, out loud, early. If the most senior person on the team says "I think my change caused this," everyone else learns it's safe to say it too.

**Run blameless reviews within your team.** Your team's internal reviews can be blameless even if the org's aren't. Start with "what made this look like the right call at the time?" rather than "who did this?"

**Separate accountability from blame.** Accountability means owning the follow-up: fixing it, sharing what you learned, changing the process. Blame means punishment. Be explicit about which one you're asking for.

**Decode before you react.** When a message from leadership or another team lands badly, ask what the sender likely meant, and ask about the history behind your team's reading. Then, if it's still unclear, ask the sender.

**Explain the why when you send.** If you're sending something that could be read as criticism, say why you're sending it and what it isn't. "This is for the audit, not because of anything that went wrong" costs one sentence.

> **Check your own team:** Ask yourself honestly: would someone on your team tell you about their mistake within the first five minutes of an outage? If you're not sure, the answer is no.

### What to escalate

- **A postmortem process that hunts for names.** If the org's incident reviews consistently focus on who rather than what, escalate it as a learning problem: point out what the org isn't finding out, and suggest a format change.
- **Leadership reactions that punish messengers.** This is the hardest escalation in the book, because the person you'd escalate to may be the one doing it. Frame it in their terms: problems are being reported late, and late problems cost more. Bring specific examples where earlier reporting would have mattered.
- **Retaliation.** If someone is being punished for raising a legitimate concern, that's above your pay grade. See the callout below.

> **Swap test:** In the scenario below, would a different network team have read Linda's message as an accusation? If they'd been through the same Northway incident and the same postmortem, probably yes. The reading came from the team's recent history, not from anyone's personality.

## Scenario

A month after a change at the Northway site caused a two-hour outage at one of its depots, Linda sends a short message to all of IT: "Going forward, please document all changes in the ticket before implementation. Thanks."

She means it as routine hygiene: the auditors asked for better change records, and more people are making changes in more places.

Three teams decode it three ways.

**The network team** reads it as an accusation. The Northway outage was a network change, made by one of Northway's engineers under time pressure, and it wasn't in a ticket. When the postmortem reached leadership, the first question was who made the change. So the network team decodes Linda's message as "this is about you." Marcus says so, loudly, in the team chat.

**The helpdesk** reads it as more paperwork. They make very few changes and aren't sure it applies to them, so they start documenting password resets as "changes" just in case.

**Joe Tremblay's Northway team** reads it as Halvorsen bureaucracy arriving. They've never put changes in a ticket. Joe's reply to Dana is polite and short: "Understood."

**The wrong first guess:** Linda hears about Marcus's reaction secondhand and concludes he's being defensive. Dana, hearing all three reactions, thinks it's a communication problem with a simple fix: Linda should have been clearer.

**Swap test:** Dana runs it. If a different network team had been through that outage and that postmortem, would they have read the message the same way? Yes. The reading came from the team's code page, and the code page was written in the postmortem. Joe's team would read anything from Halvorsen this way at this point in the merger. The helpdesk's confusion came from a message that didn't say who it applied to.

Then Dana runs `show alert-handling` and doesn't love the result. During the outage, the Northway engineer who made the change admitted it within minutes, before anyone had worked it out. When the postmortem summary reached leadership, the first question was from Victor, asking for his name, and the name went into the report to the board. Nobody on Joe's team has volunteered anything in a meeting since.

**What Dana and Linda can do:** Linda reissues the message, with the why: "This comes from the audit findings. It isn't about any particular incident or team. It applies to changes to production systems and network devices, not to routine helpdesk requests. Questions to Dana." Three sentences, and most of the decoding problem goes away.

Inside the network team, Marcus, who was loudest about the accusation, does something more useful once he's cooled down. He starts documenting every one of his own changes in the ticket, visibly, and at the next team meeting he says he skipped it on a change last year and got lucky. He's the most senior engineer on the team. People notice.

Dana calls the Northway engineer who made the change and thanks him for owning it so quickly in the postmortem. She tells him the review should have started with what made the change look safe at the time. It's a small thing, and he mentions it to Joe.

**What gets escalated:** Dana takes one point to Linda: the postmortem format. The first question at the last review was about a name, and the org has stopped hearing from the people closest to the problems. Linda agrees, and rewrites the postmortem template so its first question is "what made this change look safe at the time?" instead of "whose change was it?" The harder part, that the person who asked for the name was her boss, she takes to Victor herself, framed around what the org has stopped hearing.

**Verification:** Over the next month, change documentation goes up across all three teams, including Northway. Marcus stops saying the message was about him. And at the next incident review, one of Joe's engineers speaks up in the first ten minutes.

> **Above your pay grade:** A blame culture is something you can push against. Retaliation is different. If someone is being demoted, excluded, threatened, or pushed out for reporting a problem, raising a safety or security concern, or reporting misconduct, that may be illegal, depending on where you are and what they reported. Document what happened and take it to HR, your ethics or compliance hotline, or your union representative if you have one. See Chapter 2.

## Key takeaways

- The same event gets decoded differently depending on the culture it lands in. Teams share code pages, written by their history.
- Culture has three levels: what you can see, what the org says, and the underlying assumptions everything runs on. Updating the docs doesn't update the firmware. Diff behavior against stated values to find the real assumptions.
- How the org treats the person who reports bad news trains everyone watching. Thank the messenger, every time.
- Psychological safety is a team property, it varies a lot between teams, and team leads have real influence over it.
- Blameless doesn't mean consequence-free. It means drawing the line between honest mistakes and reckless behavior deliberately, rather than defaulting to blame.
