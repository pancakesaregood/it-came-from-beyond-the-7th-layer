# I Was a Teenage Default Config

*show version: Personality as Default Config*

The core switch at the main distribution center goes down at 10:15 on a Wednesday morning. Within a minute, Marcus Webb has his laptop open, is on the bridge, and is already talking: what he thinks it is, what he's checking, what he wants everyone else to check. Priya Nair, sitting across the room, goes quiet. She doesn't join the bridge for six minutes. When she does, she has the syslog from the last hour, sorted, and a timeline.

Same outage. Same skills. Almost opposite reactions.

Neither of them chose that in the moment. It's just what they do. If you've worked with them for a while, you could have predicted it. And if you're Marcus, Priya's six minutes of silence looks like checking out. If you're Priya, Marcus's instant narration looks like guessing out loud.

That's the device profile. It's not a layer. It's the platform the whole stack runs on.

## show version

When you walk up to an unfamiliar switch, one of the first things you run is `show version`. It tells you the platform, the software, and the uptime: what this box is, what it's capable of, and what it'll do if nobody's changed the defaults.

People have something similar. Psychologists call it **personality**: relatively stable patterns in how someone tends to think, feel, and act across situations. It's not the whole story of what a person will do in a given moment (we'll get to that), but it's a decent prediction of their defaults.

The reason it's not one of the sublayers is that it shows up at every sublayer. Someone's default emotional reactivity affects 8.2. Their default warmth and willingness to yield affects 8.5. Their default curiosity affects 8.6. Putting personality at any one layer would hide the most useful thing about it: it's the reason the same conflict plays out differently with different people. Each layer in this book has a tool like this. The org profile does the same job for organizations (Chapter 15), and the rule-source table does it for rules (Chapter 23).

## The Big Five in plain language

There are a lot of personality models. The one with by far the strongest research behind it is the **Big Five**, also called the five-factor model.

It came from an unusual place. Researchers started from the idea that if a personality difference matters, people will have invented words for it. So they collected thousands of trait adjectives from the dictionary and used statistics to find out which ones clustered together. In English, and in many other languages, five broad clusters kept showing up (Goldberg, 1990), although some languages yield a sixth (Ashton et al., 2004). Later work built standardized measures around those five (Costa & McCrae, 1992).

Here they are, in network terms.

| Trait | High end | Low end | Think of it as |
|---|---|---|---|
| **Openness** | Curious, likes new ideas, comfortable with ambiguity | Practical, prefers the proven, likes things concrete | Appetite for new features vs preference for the stable train |
| **Conscientiousness** | Organized, plans ahead, follows through | Flexible, spontaneous, less bound by plans | How strictly change management is enforced |
| **Extraversion** | Energized by people, talks to think, quick to engage | Energized by solitude, thinks before talking, slower to engage | Chatty protocol vs one that only speaks when it has something to say |
| **Agreeableness** | Warm, cooperative, avoids friction | Direct, skeptical, comfortable with friction | Default trust posture: permit-by-default or deny-by-default |
| **Neuroticism** | Reacts strongly to stress, worries, feels negative emotion intensely | Steady under pressure, recovers quickly | Storm control threshold: low and sensitive, or high and tolerant |

The low end of Neuroticism is often called **Emotional Stability**. It's the same dimension seen from the other side, and in a workplace book it's often the friendlier way to say it.

Three things to get right about these traits:

1. **They're dials, not switches.** Every trait is a continuum, and most people land somewhere in the middle. "Introvert" and "extravert" are shorthand for the ends of a range, not two kinds of people.
2. **Neither end is better.** Low Agreeableness is a liability in a customer-facing role and an asset when someone needs to tell a vendor their design won't work. High Openness is great for architecture and can be exhausting during a freeze window. Every setting has tradeoffs.
3. **They're about tendencies, not certainties.** Someone high in Extraversion will usually talk first. Not always.

> **Evidence check (E1):** The Big Five is the best-supported model of personality we have. The traits show up across cultures, they're reasonably stable over time, and they predict real outcomes. Conscientiousness, for example, predicts job performance modestly but consistently across a wide range of occupations (Barrick & Mount, 1991). A large replication effort found that most published links between Big Five traits and life outcomes replicated, though often with somewhat smaller effects than originally reported (Soto, 2019). That's a lot better than most of psychology manages.

## Where each trait shows up in the stack

This is where the device profile earns its place in the model. Each trait sets a default that matters most at one or two sublayers. The placements are this book's, not the research's.

**Neuroticism shows up at 8.2.** People higher in Neuroticism tend to react more strongly to everyday stressors and take longer to come back down (Suls & Martin, 2005). In network terms, their storm control threshold is set lower. That's not a defect. It often comes with being the first to notice that something's wrong. But it means the same sharp comment on a bridge call costs them more.

**Agreeableness shows up at 8.5.** It shapes someone's default conflict mode. In one study of students and managers, people higher in Agreeableness leaned toward avoiding, and also toward collaborative problem-solving, while people lower in it were more comfortable with a dominating, competing style (Antonioni, 1998). Neither is wrong, but a high-Agreeableness engineer and a low-Agreeableness one will often misread each other: one sees bluntness as aggression, the other sees diplomacy as evasion.

**Openness shows up at 8.6.** It affects how someone takes in an unfamiliar idea or an unexpected message. Higher Openness tends to mean more willingness to consider another interpretation. Lower Openness tends to mean a stronger pull toward the familiar reading. This matters a lot when a conflict hinges on how someone decoded something.

**Conscientiousness shows up at 8.7 and Layer 9.** It shapes what people value at work: process, reliability, follow-through. A lot of IT conflict is two people with different Conscientiousness settings fighting about change control. One sees a skipped step as recklessness. The other sees the step as bureaucracy.

**Extraversion shows up at 8.4 and 8.5.** It shapes how someone processes in real time. High Extraversion often means thinking out loud: the first thing said is a draft, not a position. Lower Extraversion often means thinking first and talking when there's something worth saying. Put Marcus and Priya on the same bridge and you get exactly the opening of this chapter. Marcus's drafts sound like conclusions to Priya. Priya's silence sounds like absence to Marcus.

## Defaults, not destiny

Here's where the analogy gets useful, and where people tend to misuse the model.

### Default config vs running config

The device profile is the **startup config**: what someone does when nothing in the situation pushes them otherwise. But people constantly adjust their running config. The quiet engineer can run a meeting. The blunt one can be gentle with a new hire. The worrier can be calm for a customer.

One useful finding: when researchers track people's behavior many times a day, they find that most people show a wide range of behavior over a week. A trait describes where someone's behavior usually centers, not every moment (Fleeson, 2001). Your quiet coworker is extraverted some of the time. Your blunt coworker is agreeable some of the time.

Think of a trait as the five-minute utilization average on an interface. It tells you a lot about the link. It doesn't tell you what's happening in this exact second.

### Changing the running config costs CPU

People can act against their defaults, but there's a cost. Brian Little's free trait theory suggests that people regularly act "out of character" for things they care about, like an introverted engineer giving a great presentation because the project matters, and that doing it for long stretches may be tiring and need recovery time afterward (Little, 2008). That cost hasn't been tested much, but it's a reasonable bet.

That predicts something useful. When someone has been running against their defaults all day (the introvert who's been on calls since 8 a.m., the blunt engineer who's been diplomatic with a vendor for three hours), their reserves are low. That's a good time to expect them to fall back to defaults, and a bad time to start a hard conversation. Stress makes it worse, as we'll see at 8.2.

### Defaults change slowly over a lifetime

Personality is stable, but not frozen. On average, people tend to become more conscientious, more emotionally stable, and more agreeable as they move through adulthood (Roberts et al., 2006). The person you clashed with ten years ago might not be running the same config now. Neither are you.

## Vendor datasheets: MBTI, DISC, and Enneagram

Your team has probably done at least one of these. Maybe there's a laminated DISC chart on someone's cubicle wall, or a team offsite where everyone found out their four-letter type. Let's talk about them honestly.

Think of them as **vendor datasheets**. A datasheet is genuinely useful. It gives you a shared vocabulary, a rough idea of what the product's for, and a starting point for a conversation. But nobody serious makes a purchasing decision on the datasheet alone. You want independent benchmarks. These tools are datasheets without much in the way of benchmarks.

**MBTI (Myers-Briggs Type Indicator).** Sorts people into 16 types across four either-or splits. The problems are well documented. Many people get a different type when they retake it, even weeks later (Pittenger, 2005), because the underlying scores aren't split into two groups. Most people score near the middle, and a small shift in answers flips the letter. When researchers compared MBTI to the Big Five, four of its scales lined up reasonably with four of the Big Five traits, and the model has no equivalent for the fifth, Neuroticism (McCrae & Costa, 1989). So MBTI is roughly four Big Five dials, forced into switches, with emotional reactivity left out.

**DISC.** Sorts people into four styles (Dominance, Influence, Steadiness, Conscientiousness), loosely based on ideas from William Marston (1928). Modern DISC assessments are mostly commercial products from different vendors, with limited independent, peer-reviewed validation.

**Enneagram.** Nine types, with roots in spiritual traditions rather than empirical research. It's popular and people often find it meaningful, but peer-reviewed evidence for its validity is limited.

### Using them anyway

None of this means you should roll your eyes when someone mentions their type. These tools can still help, as long as you use them the way you'd use a datasheet.

- **As a vocabulary.** "I'm an introvert, I need to think before I answer" is useful information, whatever test it came from. The words matter more than the score.
- **As a conversation starter.** "My type says I hate surprises. Is that true for you too?" opens a real conversation about working styles.
- **Not as a measurement.** Don't make decisions based on someone's type. Don't assign work by type. Don't assume a type tells you what someone will do.
- **Never as a weapon.** "That's such a D thing to say" isn't insight. It's a label, and it stops troubleshooting.

> **Evidence check (E1, E3, E5):** Big Five: strong. MBTI: the four letters often flip on retest, and the either-or types don't match how the traits are actually distributed. DISC and Enneagram: limited independent evidence. All three: fine as conversation tools, not as measurements.

## How to use profiles without weaponizing them

The device profile is the part of this model that's easiest to misuse, because personality labels feel like explanations. "She's just negative." "He's an extravert, he can't help it." Those sentences end the troubleshooting. They take a temporary state and turn it into a permanent label, which is exactly what Rule 6 warns against.

So here's how to use it properly.

**Use it to predict, not to judge.** If you know someone tends to go quiet under stress, you can plan for it: send the agenda ahead, ask them directly instead of waiting for them to jump in. That's using the profile. Deciding they don't care is misusing it.

**Use it to explain mismatches, not faults.** A lot of conflict is two people with different defaults each assuming the other is running theirs. Marcus isn't reckless and Priya isn't disengaged. Their defaults don't interoperate well under pressure, and once both of them know that, it's a solvable problem.

**Start with your own.** What are your defaults? When do they help you and when do they hurt you? You don't need a test. Ask a few people who've worked with you through a bad outage.

**Don't guess other people's scores.** You can notice behavior. You can't see someone's personality, and you're probably wrong more often than you think.

## Show commands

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

> **Where the analogy breaks:** A switch is one model number running one image. People are not. Behavior depends heavily on the situation, the relationship, and the day, and a single person can look very different at work and at home, or with one manager and another. Personality also isn't fully "shipped." It's shaped by experience and keeps changing. And unlike a datasheet, nobody's personality is printed on the box. You're always inferring it, and inference is where bias creeps in.

> **Above your pay grade:** Don't give your coworkers personality tests, and don't use profiles to make decisions about people's jobs. Using assessments in hiring, promotion, or team assignments raises fairness and legal questions that belong with HR. And personality traits aren't mental health conditions. If you're starting to think a coworker's behavior goes beyond "personality," that's not yours to diagnose. See the escalation guidance in Chapter 2.

## Key takeaways

- Personality is the device profile: the default config a person ships with. It shapes every sublayer, which is why it isn't one of them.
- The Big Five (Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism) is the best-supported model. Each trait is a dial, and neither end is better.
- Traits are averages, not certainties. People adjust their running config constantly, but running against your defaults costs energy, and stress pushes everyone back to startup config.
- MBTI, DISC, and Enneagram are vendor datasheets: useful shared vocabulary, weak measurement.
- Use profiles to predict and explain mismatches. Never use them as labels.
