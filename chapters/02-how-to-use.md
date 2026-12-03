# Read This Before the Lights Go Out

*How to Use This Book*

This is the README. It's short, and like most READMEs, you'll get more out of everything else if you actually read it.

## Three ways to read it

**Straight through.** Read Part I first. It's short, and it builds the model everything else uses. Then the three layer parts in order: the person (Part II), the organization (Part III), and the environment (Part IV). Each builds on the one before, the same way OSI layers do. Part V follows conflicts across the layers, Part VI turns it all into one method, and Part VII runs eight cases through the whole stack.

**By symptom.** Once you know the model, jump around. If someone keeps going silent in meetings, start at 8.2 and 8.5. If the same fight keeps happening with different people, start with the swap test in Chapter 15. If a project stalls on "compliance," start with Chapter 23. Appendix A maps common symptoms to layers on one page.

**In the middle of a fire.** Go to Appendix B (the flowcharts) and Appendix C (the show commands). They're built to be usable at 2 a.m. with a bridge call in one ear. Come back for the theory when it's quiet.

## Reading a show command

Each sublayer comes with a few **show commands**: diagnostic questions written as CLI, because that's how you already think about checking state.

```
layer8# show environment self
! When did I last sleep a full night?
! When did I last eat something that wasn't coffee?
```

The prompt tells you the layer: `layer8#` for the person, `layer9#` for the organization, `layer10#` for the environment, and `stack#` for commands that cross layers. The command names what you're checking. The lines starting with `!` are the actual questions. Most are questions you ask yourself, because your end of the connection is the one you can see clearly and the one you can change.

The verbs mean what they mean on a router. **show** checks current state. **debug** looks deeper, and should be used as sparingly as it is in production. **ping** is a quick, low-stakes check-in. **traceroute** follows something back to its source, whether that's a rumor, a decision, or a requirement. **test** runs a deliberate check, like the swap test. **diff** compares what's documented with what actually happens. **decap** strips one layer's header to see what's inside. Appendix C collects every command in the book.

## Callouts

You'll see a few recurring boxes:

- **Where the analogy breaks:** in every sublayer chapter. People, orgs, and laws aren't routers, and knowing where the model fails is part of using it well.
- **Evidence check:** how strong the research is behind an idea, by class (E1 to E5, below).
- **Swap test:** at Layers 9 and 10, whether the problem would survive a change of people.
- **Check your own stack** (or team, or hop): a reminder to look at your end first.
- **Above your pay grade:** when to stop and escalate.
- **Not legal advice:** wherever a chapter talks about what a specific rule says.
- **Regulatory snapshot:** time-sensitive facts about a rule, dated so they're easy to check.
- **Field note:** a short story from my own career.

## Evidence classes

This book leans on real research, and that research isn't all equally strong. I'll be upfront about which is which. Every **Evidence check** callout carries a class, like this: (E2). A callout that covers several ideas carries several.

| Class | What it means | Examples | How to treat it |
|---|---------|-------------|---------|
| E1 | Strong empirical evidence or scientific consensus | Big Five traits, emotion regulation, sleep research | Solid enough to build on |
| E2 | Published research with real limits | Psychological safety, trust repair, attachment at work, French and Raven's bases of power, DORA | Useful, with limits you should know |
| E3 | Established professional practice | Interest-based negotiation, ITIL, blameless postmortems, Thomas-Kilmann modes as vocabulary | Established in practice; empirical support varies |
| E4 | This book's own heuristic or analogy | The sublayer map, the PDU model, every networking analogy | A lens to test, not a finding |
| E5 | Contested or weakly supported | National culture dimensions, Maslow's strict hierarchy, MBTI, DISC, and Enneagram as measurement | Use the idea and the critique together |

Laws, regulations, standards, and contracts are a different kind of source. Their own text is the authority on what they say, not evidence about whether they work, so an Evidence check names them as primary texts instead of giving them a class. How a rule is read, applied, or enforced gets a class like anything else, and a regulator's authority doesn't make every reading of its rules correct.

The classes are categories, not a ranking: a good E3 practice can be more useful at work than an E1 finding. And E4 covers the frame this whole book hangs on. Nobody has tested whether the layer model helps people diagnose conflict, so treat it as a tool you check against your own results. Your team probably uses at least one E5 tool, and it can be a useful way to start a conversation. Just don't treat a four-letter code as a spec sheet.

## Not legal advice

Parts of this book describe real laws, regulations, standards, and contracts, because you can't troubleshoot Layer 10 without them. But this book explains how rules work, where they come from, how they travel, and who can answer questions about them. **It doesn't tell you what any law requires of your organization.** That depends on facts I don't have and judgment I'm not qualified to give. Real decisions belong with your legal, privacy, and compliance teams. Where a chapter describes what a specific rule says, it's cited and dated, and it's there to show how a mechanism works, not to settle your question.

## Meet Halvorsen Freight

The examples follow one fictional company over about three years, so you can watch the same people run into each layer in turn.

**Year one (Part II).** Halvorsen Freight is a regional logistics company with about 2,000 employees, three distribution centers, and a dispatch floor that runs 24/7. When dispatch goes down, trucks stop moving, so every outage has an audience. The IT department is about 40 people. Its managed services provider is Corvid.

**Year two (Part III).** After an audit, Halvorsen creates a CISO role that reports to the CFO, not to IT. The director of IT consolidates network, systems, and helpdesk under one operations manager, formalizing what Dana had been doing informally. And Halvorsen buys Northway Transport, a smaller carrier with a six-person IT team that runs everything on handshakes.

**Year three (Part IV).** Halvorsen launches a clinical logistics division that moves lab specimens and medications for hospitals. That brings a contract with Kestrel Ridge Health, a hospital network in Ontario; another with Bramblewood Health System in the US; a subsidiary in Rotterdam, Halvorsen Europe; a customer portal that takes card payments; and customers who want audit reports.

The people you'll see most:

- **The IT team:** Marcus Webb (senior network specialist, steady in an outage, quick to fix first and explain later), Priya Nair (network specialist, documents everything, avoids open conflict), Grace Okafor (systems lead, runs a clean change window, pushes back), Kenji Sato (security analyst, spots risk early, says no a lot), Tomás Herrera (helpdesk lead, great with angry users, absorbs too much), and Sam Ortiz (junior helpdesk tech, curious, quick to take things personally).
- **IT leadership:** Dana Kowalski (IT operations manager, protective of her team, grabs control when anxious) and Linda Park (director of IT, sees the political picture, sometimes waits too long to decide).
- **The wider company:** Beverly Shaw (accounts payable supervisor, escalates fast when ignored), Victor Lindqvist (COO, treats IT as a cost in budget season, decides fast when given real options), Farah Siddiqui (finance business partner for IT), Hélène Gagnon (the new CISO), Darren Liu (applications manager), and Rosa Delgado (dispatch floor supervisor, builds her own tools when IT is too slow).
- **From the acquisitions:** Joe Tremblay (Northway's IT manager) and Joost de Vries (IT lead at Halvorsen Europe in Rotterdam).
- **For the clinical division:** Nadia Rahman (Halvorsen's privacy and compliance lead), and at Kestrel Ridge, Dr. Elena Marsh (director of laboratory medicine), Owen Tremblay (IT security manager), and Carla Mendes (procurement officer). Joe and Owen aren't related, so they always go by first names.
- **Outside:** Ray Dufresne (account tech at Corvid) and Mei Lin Zhao (lead auditor at an audit firm).

Everyone in the cast is right sometimes and wrong sometimes. There's no villain, and no role (manager, security, compliance, auditor, user) is ever cast as the problem. That's deliberate. In most workplace conflicts there isn't one, and when someone really is acting in bad faith, the list below is where to start. All the companies, people, and incidents are fictional. The laws, regulators, standards, and protocols are real.

## When to put the book down

This is the most important section in the chapter, so here it is plainly.

> **Above your pay grade:** This book is for ordinary friction between people, structural conflict inside organizations, and rules you need to understand. It isn't equipped for:
>
> - harassment, discrimination, bullying, or retaliation
> - threats, intimidation, or anything that makes someone feel unsafe
> - signs that someone is in a mental health crisis, struggling with substance use, or might hurt themselves
> - a possible security breach or reportable incident (these often have legal clocks attached)
> - a request from law enforcement, a regulator, or a court
> - any decision about whether a law applies to your organization, or what it requires
> - suspected fraud, a deliberate violation, or being pressured to bypass a control
> - a pattern that keeps coming back after reasonable fixes, especially where there's a power difference
>
> When you hit one of these, open a TAC case. That means your manager, HR, your Employee Assistance Program, legal, your privacy officer or compliance team, an ethics or whistleblower channel, a union representative if you have one, or a licensed professional. If anyone is in immediate danger, call emergency services. Write down what happened. You don't need to diagnose the problem first. You just need to hand it to someone with the right tools.

Later chapters point back here when they get close to these lines. Escalating isn't failing to troubleshoot. Sometimes it's the correct result of troubleshooting.
