# Appendix C: The Command Codex

*Show Commands*

Every show command in the book, in the order it first appears, grouped by part. The prompt tells you the layer: `layer8#` for the person, `layer9#` for the organization, `layer10#` for the environment, and `stack#` for commands that cross layers. Most of the questions are ones you ask yourself first.

## Part I: The Experiment Begins (the model)

### Chapter 1: They Live Above Layer 7

```
stack# show layer
! Where did this conflict surface, and where might it actually live?
! Would this carry on if I swapped the people? (Chapter 15)
! Has it happened before with others? Does it happen elsewhere?
! Is there a Directive inside this Message? A Rule inside the Directive?
! What's the lowest sublayer I haven't checked yet?
```

### Chapter 5: The Payload Within

```
stack# show pdu <thing>
! Is this a Message, a Directive, or a Rule?
! Is there a Directive inside this Message? A Rule inside that Directive?
! How was it delivered: broadcast, multicast, or unicast?
```

```
stack# show pdu detail <thing>
! What did this look like at each sublayer on the way down?
! Which step added the header that's causing trouble?
! Which of the three readings (8.6, 9.6, 10.6) disagree?
```

### Chapter 6: Invasion of the Header Fields

```
stack# show header <pdu>
! Src and Dst: who's it really from, and who's it really for?
! Type: fact, feeling, request, decision? Statute or contract?
! Via: who did it pass through, starting from the original source?
! DSCP: what priority does it claim, and what's actually resourced?
! Checksum: does what arrived match what the source meant?
```

```
stack# decode-as <type> <pdu>
! Re-read this as a different type. What if it was a fact, not criticism?
! What if it was an FYI, not a request? Does the conflict survive?
```

## Part II: Strange Signals From Layer 8 (the person)

### Chapter 7: I Was a Teenage Default Config

```
layer8# show version self
! Under stress, do I tend to talk first or go quiet first?
! Do I lean toward keeping the peace or saying the hard thing?
! How fast do I recover after a bad call: minutes, hours, days?
! What do I value most in how work gets done?
```

```
layer8# show running-config defaults
! Am I running my defaults right now, or working against them?
! How long have I been running against them today?
! Is the other person's behavior a choice, or just their default under load?
```

### Chapter 8: 8.1 Physical: Night of the Living On-Call

```
layer8# show environment self
! How many hours did I sleep last night? The last three nights?
! When did I last eat something real?
! How long have I been running hot: today, this week, this quarter?
! Am I hungry, angry, lonely, or tired right now?
```

```
layer8# show environment peer
! What time is it for them, and how long have they been up?
! Have they been on this incident as long as I have?
! Is this person running hot for weeks, not just today?
```

```
layer8# show media-type
! What channel is this conversation on?
! Is the message simple, or is it loaded?
! Is the error rate climbing with each reply?
! Would this go better as a call?
```

### Chapter 9: 8.2 Data Link: Attack of the Broadcast Storm

```
layer8# show interface status
! Am I up, down, or err-disabled right now?
! Could I take in new information if someone handed it to me?
! Am I reading to understand, or reading to reply?
```

```
layer8# show logging
! What exactly triggered this? The actual words, not my summary.
! When did my reaction start, and what happened right before?
! If I had to name the feeling with one specific word, what is it?
```

```
layer8# show storm-control
! What usually pushes me over? (Being interrupted? Being blamed? Being ignored?)
! How close am I to that threshold right now?
! What's my plan when I hit it, and how will I come back?
```

### Chapter 10: 8.3 Network: Revenge of the Routing Table

```
layer8# show ip route <person>
! What's my entry for this person? Good route, bad route, or none?
! Where did I learn it? Direct experience, or something I heard?
! How old is it? Has anything changed since?
```

```
layer8# show bgp neighbors
! What's the state of my key working relationships? Established, idle, or flapping?
! Have I dropped anything with this person recently?
! Am I relying on a relationship I haven't maintained?
```

```
layer8# traceroute <message>
! Who did this message, opinion, or complaint pass through before it reached me?
! Did it change along the way?
! Who might have a route to me that I don't know about?
```

### Chapter 11: 8.4 Transport: The Message That Never Arrived

```
layer8# ping <person>
! A quick, low-stakes check: did my last message land?
! "Hey, did that make sense, or should I explain it differently?"
```

```
layer8# show tcp window <person>
! How much can they take in right now?
! Are they in the middle of something else?
! How many points am I about to send? Can I cut it to three?
```

```
layer8# show retransmits
! Have I said this more than twice?
! Did I change how I said it, or just say it louder?
! Did I ever confirm what they actually heard?
```

### Chapter 12: 8.5 Session: The Conversation Nobody Dared to Open

```
layer8# show session mode self
! What mode am I in right now? Competing, collaborating, compromising, avoiding, accommodating?
! Is that the right mode for this situation, or just my default?
! What mode is the other person in?
```

```
layer8# show session state
! Did we both agree to have this conversation, or did one of us start it?
! Is the session still up, or has one of us mentally checked out?
! Have I sent any keepalives, or has it all been content?
```

```
layer8# debug session negotiation
! What does each of us want out of this conversation: a decision, a brainstorm, to vent?
! Have we said that out loud?
! Are we disagreeing about the work, or has it become about us?
```

### Chapter 13: 8.6 Presentation: The Meaning That Mutated

```
layer8# show ip nat translations
! What were the exact words? Not my summary, the words.
! What did I translate them into?
! Did this reach me directly, or through someone else?
```

```
layer8# debug decode <message>
! Which of the four fields did I react to: fact, self-revelation, relationship, or appeal?
! What are three other things this message could mean?
! If I'd sent this exact message, what would I have meant?
```

```
layer8# show alerts false-positive
! Does this match a signature from a past bad experience?
! What situation might the sender be in that would explain this?
! Am I explaining their behavior with their character and skipping their situation?
```

### Chapter 14: 8.7 Application: The Secret Behind the Request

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

## Part III: It Came From the Org Chart (Layer 9, the organization)

### Chapter 15: The Org That Wore a Human Face

```
layer9# test swap <person>
! If this person left and someone equally good replaced them,
!   would this conflict stop?
! What would the replacement inherit: the goals, the scorecard,
!   the approval loop, the boss?
! Would I be in this same fight if I were in their seat?
```

```
layer9# show history <conflict>
! When did this first come up? Who was involved then?
! Has it come back after people changed?
! What did we fix last time, and why didn't it hold?
```

```
layer9# show version org
! Sector: public, private, nonprofit, regulated?
! Size: how many people, how many layers of management?
! How is IT funded: cost center, profit center, chargeback?
! Lifecycle: growing, steady, cutting, merging?
! Structure: which of Mintzberg's configurations does this look like?
```

### Chapter 16: 9.1 Physical: The Incredible Shrinking Headcount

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

### Chapter 17: 9.2 Data Link: The Thing in the Handoff

```
layer9# show vlan brief
! Who's actually on which team, as opposed to the org chart?
! What does each team own? Is anything owned by no one?
! What gets broadcast inside my team that the next team needs?
```

```
layer9# show ip ospf neighbor
! Which teams do we hand work to, and receive work from?
! Which of those handoffs reliably complete, and which keep bouncing?
! What mode are we supposed to be in with each team? Do they agree?
```

```
layer9# diff handoff-spec <team-a> <team-b>
! What does my team think a complete request looks like?
! What does their team think? Has anyone ever written either down?
! Who's quietly filling in the gaps?
```

### Chapter 18: 9.3 Network: The Invisible Org Chart

```
layer9# show ip route decision <topic>
! Who actually decides this kind of thing? Not who's supposed to. Who does?
! When two people disagree about it, whose view wins: title, expertise,
!   budget, or relationships?
! How did the last decision like this actually get made?
```

```
layer9# diff org-chart actual-paths
! Who do people go to for advice on this, regardless of title?
! Who has to be "okay with it" without being on any approval list?
! Who's in every important conversation but nowhere on the chart?
```

```
layer9# show ip route | include Null0
! Which proposals in the last year disappeared without a no?
! What did they have in common? Same budget line? No sponsor?
!   Same team's sign-off?
```

### Chapter 19: 9.4 Transport: Escalation From Beyond

```
layer9# show authoritative-source <topic>
! Where's the single source of truth for this? Ticket, calendar, document?
! If the channels disagree, which one wins? Does everyone know that?
! When something changes in chat, who updates the source?
```

```
layer9# show qos markings
! How many of the requests in our queue are marked urgent right now?
! Who sets priority: the requester, or us?
! Is there a written definition of each priority level?
```

```
layer9# show escalation-path <issue>
! If the normal process fails for this at 2 a.m., who gets called?
! Are the names and numbers current?
! Does the person at each step know they're on the path, and what they're allowed to decide?
```

```
layer9# test failover escalation
! When did we last walk through this path for real?
! What broke when we did?
```

### Chapter 20: 9.5 Session: The Committee That Would Not Decide

```
layer9# show decision-rights <topic>
! Who gets the final say on this? Is that written down anywhere?
! Who has to agree, who gives input, who just needs to know?
! Is this a one-way door or a two-way door?
```

```
layer9# show sessions half-open
! What decisions are we waiting on right now?
! How long has each one been open? Does it have a decision date?
! What does silence mean here: no, or go ahead?
```

```
layer9# show change-approvals pending
! What's waiting for approval, and from whom?
! Which of these changes are routine enough to be standard changes?
! Is any approval waiting on another approval that's waiting on this one?
```

### Chapter 21: 9.6 Presentation: Invasion of the Culture Snatchers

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

### Chapter 22: 9.7 Application: The Metric That Ate the Mission

```
layer9# show policy-map
! What won the last time two priorities competed for the same people or money?
! What got cut first in the last budget squeeze?
! Does that match what leadership says matters most?
```

```
layer9# diff metrics outcomes
! What is each team in this conflict measured on?
! If every team hits its targets, does the thing the business needs actually happen?
! Who owns the end-to-end result?
```

```
layer9# debug incentives <team>
! What gets this team praised, promoted, or paid?
! What would someone do to hit this number without doing the work it's meant to measure?
! Is that already happening?
```

## Part IV: The Rules From Outer Space (Layer 10, the environment)

### Chapter 23: The Rule From Nowhere

```
layer10# show rule-source
! Where does this requirement actually come from?
! Statute, regulation, guidance, contract, standard, policy, procedure, or habit?
! Can I see the actual text? Does it say what we've been told it says?
```

```
layer10# show rule-source detail
! Who wrote it, and who owns it now?
! When was it last reviewed? Which version, which audit, which system?
! Who can grant an exception?
! Is it stricter than the source it implements? If so, was that deliberate?
```

### Chapter 24: 10.1 Physical: The Data That Crossed the Border

```
layer10# show regulatory-domain
! Which jurisdictions do we operate in? Where are our offices, staff, and customers?
! Whose data is this? Where are those people?
! Which organization controls this data, and where is it established?
```

```
layer10# show data-location
! Where is this data stored? Primary, replicas, backups, archives?
! Where is it processed? Where are the people who can access it?
! Which vendors and sub-processors touch it, and where are they?
```

```
layer10# traceroute <dataset>
! Follow the underlay: logs, monitoring, support tickets, analytics, exports, sync jobs.
! Where does a copy of this data go that isn't on the diagram?
! Who added that path, and does privacy know it exists?
```

### Chapter 25: 10.2 Data Link: Who Goes There?

```
layer10# show demarc
! For this system or data, where does our responsibility end?
! Where does the vendor's begin? Where's that written down?
! What does the provider's shared responsibility model actually say?
```

```
layer10# show legal-role <party>
! What role does this party play for this data: controller, processor,
!   custodian, agent, covered entity, business associate, something else?
! What role do we play? Is it the same for every dataset in the system?
! Who confirmed this, and when?
```

```
layer10# show flow-down
! What did our customer contracts require of us for this system?
! Did those requirements make it into our vendor contracts?
! Which attributes got dropped in the redistribution?
```

### Chapter 26: 10.3 Network: They Came From the Regulator

```
layer10# show bgp neighbors
! Which institutions can place requirements on us?
! Which ones do we hear from directly, and which only through intermediaries?
! Who's our transit provider for each one?
```

```
layer10# show route-origin <requirement>
! Which institution originated this requirement?
! What's the AS path: who did it pass through on the way to us?
! Did any hop add, remove, or change something?
! Which tags got stripped: required vs recommended, example vs only option?
```

```
layer10# show stakeholder salience
! Does this institution have power over us here? Legitimacy? Urgency?
! Is this requirement coercive, mimetic, or normative?
! If it's important but stalled, what's missing?
```

### Chapter 27: 10.4 Transport: The Law That Took Years to Land

```
layer10# traceroute <requirement>
! What's the exact text of the requirement as it reached me?
! Which document did it come from, and what does that document point to?
! Keep going: policy, contract, standard, guidance, regulation, statute.
! At which hop did it change shape? Who owns that hop?
```

```
layer10# show rule-clock
! Has this rule been adopted, or is it in force? When?
! Is there a transition period or future-dated requirement?
! If it's an EU directive, has the national law arrived where we operate?
! What's our org's own deadline, and who set it?
```

```
layer10# show translation-loss
! What did the source say, and what does our version say?
! What's in scope at the source? What's in scope in our version?
! Did anything get added (scope, strictness) or dropped (exceptions, purpose)?
! Is the difference a deliberate choice, and is it written down?
```

### Chapter 28: 10.5 Session: Night of the Living Audit

```
layer10# show assurance-sessions
! Which certifications, attestations, and assessments do we hold or need?
! Who are the relying parties for each?
! What's in scope, and does that match what customers actually buy?
```

```
layer10# show certificate expiry
! When does each certificate expire, or each report period end?
! How long does renewal take, end to end?
! What have we promised relying parties, and when?
```

```
layer10# debug procurement-requirements
! Is this a public tender? Which procurement rules govern it?
! What's mandatory, and what's rated?
! What can the buyer still clarify, and what's locked?
```

### Chapter 29: 10.6 Presentation: Same Rule, Different Planet

```
layer10# show parser-mode
! Is this rule written as a principle or a prescription?
! Are we reading it strictly or liberally? Is the other party?
! What gaps have we been filling with "everyone knows"?
```

```
layer10# debug decode <rule>
! What does each party think this rule requires, in specific terms?
! Which words are carrying the disagreement?
! Is there a documented interpretation? Who owns it?
```

```
layer10# show culture-profile
! What professional or regional cultures are involved here?
! What does "risk," "urgent," or "required" mean to each of them?
! (A conversation tool, not a measurement. Never apply it to one person.)
```

### Chapter 30: 10.7 Application: What the Rule Was Trying to Save

```
layer10# show intent <rule>
! What does this rule say it's for? Purpose clause, recitals, guidance, objective?
! Which harm is it trying to prevent?
! Who does it protect, and could they see or check what we do with it?
```

```
layer10# show protected-interest
! In this specific situation, what could go wrong for the people the rule protects?
! Does our design prevent that? Could another design prevent it better?
! Who entrusted us with this, and who carries the cost if we're wrong?
! Could we justify it to the people affected, or to whoever speaks for them?
! Is it lawful, necessary, and proportionate to the harm it prevents?
! Can they challenge it, and who independently checks that we acted properly?
```

```
layer10# show positions
! What is each side asking for?
layer10# show interests
! Why? What does each side actually need?
! Is there a design that meets both needs and the rule's intent?
```

## Part V: It Spreads (across the stack)

### Chapter 31: It Came Down the Stack

```
layer9# show directive build <rule>
! For each sublayer, 9.7 to 9.1: what header got added, and by whom?
! Objective: is it measuring the condition, or the appearance?
! House reading: stricter than the Rule? Was that costed?
! Allocation: what's actually committed, and for how long?
```

```
stack# show overhead <pdu>
! How big is the payload? How much header did it pick up at each layer?
! For each header: what job is it doing for THIS payload?
! Which headers are load-bearing for a Rule, and which are ceremonial?
```

### Chapter 32: The Signal From Below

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

### Chapter 33: Vanished in Transit

```
stack# show ip nat translations
! Which shared addresses am I seeing: "leadership," "compliance," "the business"?
! For each one: what real source is behind it, and can I reach it?
```

```
stack# show path-mtu <change>
! What's the smallest interface on the path: which person or team?
! Is DF set? Can a "too big" message get back to the sender?
```

```
stack# show seq <topic>
! What did people hear first, and from whom?
! Who's not on the channel at all?
```

```
stack# show conn <request>
! Who's holding state for this request?
! Did the answer pass through them, and does it reference the request?
```

### Chapter 34: The Conflict That Grew

```
stack# show tunnel endpoints <conflict>
! If the stated issue were solved tomorrow, would this be over?
! What's the inner payload, and at which layer?
```

```
stack# show cache <pdu>
! When was this cached, and has the source changed since?
! Is it a negative cache entry: a rule or belief written after one failure?
! Does it have a review date? What positive record could I publish?
```

```
stack# show qos remarking <pdu>
! What marking did this leave the source with?
! What was it re-marked to at each trust boundary, and was that deliberate?
```

```
stack# show storm-control <channel>
! Who can broadcast here? Do replies re-flood?
! Is there a designated root? Was the last emergency Directive written inside a storm?
```

## Part VI: How to Stop It (one method)

### Chapter 35: Don't Touch It Yet!

```
layer9# show running-config my-team
layer10# show rule-source
! Is my team's config part of this? Our metrics, our handoffs, our habits?
! Is the "rule" I'm defending one my own org wrote?
```

```
layer8# show baseline <relationship>
! What does this connection normally look like?
! Is this a change, or just how this person or team usually operates?
! When did it change? What else changed around the same time?
```

```
stack# show diagnosis detail <problem>
! What did I observe, and what am I only inferring?
! Which hypotheses are still standing? What fits each, and what doesn't?
! Which is my working hypothesis, and how sure am I: low, medium, or high?
! What's contributing, even if it isn't the main fault?
! Where will I intervene? Is that the layer of the fault, or just one I can reach?
! What result would tell me I'm wrong, and when will I check?
! At what point does this stop being mine, and who gets it then?
```

### Chapter 36: Choose Your Weapon

```
stack# decap <pdu>
! Strip the outer header. What's the Directive inside?
! Strip that. Is there a Rule inside, or several payloads with different sources?
! What's the innermost purpose, and does everyone actually agree with it?
```

### Chapter 37: Trace It to Its Lair

```
stack# traceroute <message>
! Who did this pass through before it reached me?
! What did the original say, word for word? Which hop changed it?
! Who should have received it and didn't?
```

```
layer9# traceroute <decision>
! Who has this reached? Where did it wait, and what did it turn into?
! Which hop has gone quiet, and what probe would get an answer?
! Who actually has the authority to decide?
```

### Chapter 38: Caught on Capture

```
stack# monitor capture start
! What exactly happened? Words, times, who was there, who else got it.
! What did I do and say?
! What do I think it means, and what else could it mean?
! What happened that doesn't fit my theory?
```

### Chapter 39: Make Sure It Stays Dead

```
layer8# copy running-config startup-config
! What did we agree to? Who's doing what, by when?
! How will we know it's working, and what do we do if it isn't?
```

```
layer10# show exceptions
! Which requirements aren't being met as written, and why?
! Is each one a compensating control or an exception? Who accepted the risk?
! When does each one expire, and who's watching the date?
```

### Chapter 40: Call In the Authorities

```
layer9# show ip bgp neighbors <stakeholder> advertised-routes
! Who knows about my work, and what I need?
! What does the other team get from working with mine?
! Am I paying in my currency or theirs?
```

```
stack# show tech-support
! Problem statement, impact, evidence, what I've tried, severity, the ask.
! Who owns the layer this belongs to?
! Absorb (with a date), escalate (to the owner), or exit? Which, and why?
```

## Index

Every command, alphabetically by what follows the prompt, with the chapter where it's explained.

| Command | Chapter |
|---|---|
| `layer8# copy running-config startup-config` | 39 |
| `layer8# debug decode <message>` | 13 |
| `layer10# debug decode <rule>` | 29 |
| `layer9# debug incentives <team>` | 22 |
| `layer10# debug procurement-requirements` | 28 |
| `layer8# debug session negotiation` | 12 |
| `stack# decap <pdu>` | 36 |
| `stack# decode-as <type> <pdu>` | 6 |
| `layer9# diff espoused-values actual-behavior` | 21 |
| `layer9# diff handoff-spec <team-a> <team-b>` | 17 |
| `layer9# diff metrics outcomes` | 22 |
| `layer9# diff org-chart actual-paths` | 18 |
| `stack# monitor capture start` | 38 |
| `layer8# ping <person>` | 11 |
| `layer10# show advertisements` | 32 |
| `layer9# show alert-handling` | 21 |
| `layer8# show alerts false-positive` | 13 |
| `layer10# show assurance-sessions` | 28 |
| `layer9# show authoritative-source <topic>` | 19 |
| `layer8# show baseline <relationship>` | 35 |
| `layer10# show bgp neighbors` | 26 |
| `layer8# show bgp neighbors` | 10 |
| `stack# show cache <pdu>` | 34 |
| `layer10# show certificate expiry` | 28 |
| `layer9# show change-approvals pending` | 20 |
| `stack# show conn <request>` | 33 |
| `layer10# show culture-profile` | 29 |
| `layer10# show data-location` | 24 |
| `layer9# show decision-rights <topic>` | 20 |
| `layer10# show demarc` | 25 |
| `stack# show diagnosis detail <problem>` | 35 |
| `layer9# show directive build <rule>` | 31 |
| `layer8# show environment peer` | 8 |
| `layer8# show environment self` | 8 |
| `layer9# show escalation-path <issue>` | 19 |
| `layer10# show exceptions` | 39 |
| `layer10# show flow-down` | 25 |
| `stack# show header <pdu>` | 6 |
| `layer9# show history <conflict>` | 15 |
| `layer10# show intent <rule>` | 30 |
| `layer10# show interests` | 30 |
| `layer8# show interests` | 14 |
| `layer8# show interface status` | 9 |
| `layer9# show interface utilization <team>` | 16 |
| `layer9# show inventory` | 16 |
| `layer9# show ip bgp neighbors <stakeholder> advertised-routes` | 40 |
| `layer8# show ip nat translations` | 13 |
| `stack# show ip nat translations` | 33 |
| `layer9# show ip ospf neighbor` | 17 |
| `layer8# show ip route <person>` | 10 |
| `layer9# show ip route decision <topic>` | 18 |
| `layer9# show ip route` \| `include Null0` | 18 |
| `stack# show layer` | 1 |
| `layer10# show legal-role <party>` | 25 |
| `layer8# show logging` | 9 |
| `layer9# show logging postmortem <incident>` | 21 |
| `layer8# show media-type` | 8 |
| `stack# show overhead <pdu>` | 31 |
| `layer10# show parser-mode` | 29 |
| `stack# show path-mtu <change>` | 33 |
| `stack# show pdu <thing>` | 5 |
| `stack# show pdu detail <thing>` | 5 |
| `layer8# show policy-map` | 14 |
| `layer9# show policy-map` | 22 |
| `layer10# show positions` | 30 |
| `layer8# show positions` | 14 |
| `layer9# show power inline` | 16 |
| `layer10# show protected-interest` | 30 |
| `layer9# show punt-path <issue>` | 32 |
| `layer9# show qos markings` | 19 |
| `stack# show qos remarking <pdu>` | 34 |
| `layer10# show regulatory-domain` | 24 |
| `layer8# show retransmits` | 11 |
| `layer10# show route-origin <requirement>` | 26 |
| `layer10# show rule-clock` | 27 |
| `layer10# show rule-source` | 23, 35 |
| `layer10# show rule-source detail` | 23 |
| `layer8# show running-config defaults` | 7 |
| `layer9# show running-config my-team` | 35 |
| `stack# show seq <topic>` | 33 |
| `layer8# show session mode self` | 12 |
| `layer8# show session state` | 12 |
| `layer9# show sessions half-open` | 20 |
| `layer10# show stakeholder salience` | 26 |
| `layer8# show storm-control` | 9 |
| `stack# show storm-control <channel>` | 34 |
| `layer8# show tcp window <person>` | 11 |
| `stack# show tech-support` | 40 |
| `layer9# show telemetry <team>` | 32 |
| `layer10# show translation-loss` | 27 |
| `stack# show tunnel endpoints <conflict>` | 34 |
| `layer9# show version org` | 15 |
| `layer8# show version self` | 7 |
| `layer9# show vlan brief` | 17 |
| `layer9# test failover escalation` | 19 |
| `layer9# test swap <person>` | 15 |
| `layer10# traceroute <dataset>` | 24 |
| `layer9# traceroute <decision>` | 37 |
| `layer8# traceroute <message>` | 10 |
| `stack# traceroute <message>` | 37 |
| `layer10# traceroute <requirement>` | 27 |
