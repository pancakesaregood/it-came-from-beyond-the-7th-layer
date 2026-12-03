# Appendix B: Escape Routes

*Flowcharts*

Three charts and a table. The first is triage: whether this is something to troubleshoot at all, whether it's yours, and roughly which layer it lives at. The second is the method itself. The third, a table, walks Layer 9 from the bottom up, and the fourth is for "we can't do that because compliance." If you're in the middle of something heated, the first chart is the one that matters.

## Chart 1: Triage

```mermaid
%%{init: {"themeVariables": {"fontSize": "26px"}, "flowchart": {"wrappingWidth": 260, "nodeSpacing": 20, "rankSpacing": 22, "padding": 6}}}%%
flowchart TD
    Start([Something's wrong]) --> Safe{{Risk, or above my pay grade?}}
    Safe -- Yes --> TAC[Open a TAC case]
    Safe -- No --> Self{{My own hop OK?}}
    Self -- No --> FixSelf[Fix my own stack first]
    FixSelf --> Self
    Self -- Yes --> PS[Problem statement about the connection]
    PS --> Need{{Pattern with impact?}}
    Need -- No --> Let[Let it go]
    Need -- Yes --> Swap{{Survives new people?}}
    Swap -- No --> L8[Start at Layer 8]
    Swap -- Yes --> PDU{{Rule inside?}}
    Swap -- Partly --> Both[Split it: work each part at its layer]
    Both --> Next
    PDU -- No --> L9[Start at Layer 9]
    PDU -- Yes --> L10[Start at the rule source]
    L8 --> Next([Chart 2])
    L9 --> Next
    L10 --> Next
```

## Chart 2: The method

```mermaid
%%{init: {"themeVariables": {"fontSize": "26px"}, "flowchart": {"wrappingWidth": 260, "nodeSpacing": 20, "rankSpacing": 22, "padding": 6}}}%%
flowchart TD
    A[1. Capture the PDU] --> B[2. Identify: Message, Directive, Rule?]
    B --> C[3. Read the headers]
    C --> D[4. Follow the path]
    D --> E{{5. Where did it change?}}
    E --> F{{6. Payload or header?}}
    F -- Payload --> G[Solve where the payload lives]
    F -- Header --> H[Fix the header]
    F -- Neither --> I[Look for a tunnel]
    G --> J[7. Fix so it reaches each layer that broke]
    H --> J
    I --> J
    J --> K[8. Verify end to end] --> V{{Held?}}
    V -- Yes --> Save([copy run start])
    V -- No --> R{{Tried enough?}}
    R -- No --> E
    R -- Yes --> T[Absorb, escalate, or exit]
```

## Chart 3: Walking Layer 9, bottom-up

Stop at the first "no." That's your lowest broken sublayer, and the place to start.

| Order | Check | If no, start here | Chapter |
|---|---|---|---|
| 1 | Is there enough capacity for this work? | Make the queue visible; push the priority decision up | 16 |
| 2 | Do handoffs between the teams complete? | Agree what "ready" means with each neighbor | 17 |
| 3 | Is the request reaching the person who really decides? | Map the topology; trace the decision | 18, 37 |
| 4 | Is it on the right channel, with a real priority? | Declare a system of record; define priorities | 19 |
| 5 | Is it clear who has the final say? | Ask who decides; escalate to assign it | 20 |
| 6 | Is it safe to report bad news here? | Thank messengers; fix the postmortem format | 21 |
| 7 | Are the teams' metrics pulling the same way? | Read scorecards; add a shared end-to-end measure | 22 |
| 8 | All yes? | Check the org profile, and Layer 10 | 15, 23 |

## Chart 4: Is this really a rule?

```mermaid
%%{init: {"themeVariables": {"fontSize": "26px"}, "flowchart": {"wrappingWidth": 260, "nodeSpacing": 20, "rankSpacing": 22, "padding": 6}}}%%
flowchart TD
    A(["Compliance won't allow it"]) --> S{{Breach, legal demand, or wrongdoing?}}
    S -- Yes --> ESC[Escalate now]
    S -- No --> B{{Source named?}}
    B -- No --> C[Traceroute from candidate sources]
    C --> D{{Found one?}}
    D -- No --> H[Habit or worry: discuss as a risk]
    D -- Yes --> E
    B -- Yes --> E[Classify it with the rule-source table]
    E --> I{{Says what we were told?}}
    I -- No --> J[Fix the hop that changed it]
    I -- Yes --> K[Read the intent]
    K --> L{{Can we meet it as written?}}
    L -- Yes --> M[Comply, designed to the intent]
    L -- No --> N{{Another control meets the intent?}}
    N -- Yes --> O[Compensating control, documented]
    N -- No --> Q{{Rule broken?}}
    Q -- No --> R[Exception with owner and expiry]
    Q -- Yes --> T[Escalate a fix to the rule's owner]
```

## Reading the charts

**The first two checks are never optional.** Safety and your own hop come before any method, because a well-run process aimed at the wrong thing, or run while you're flooded, makes things worse.

**"Let it go" is a legitimate exit.** Some friction doesn't need fixing, and choosing not to troubleshoot it is triage, not avoidance.

**Hypotheses must be layer hypotheses.** "She doesn't respect me" can't be tested. "She doesn't know her direct assignments are causing conflicts" can.

**The loop back is normal.** Your first hypothesis will often be wrong, the same as with a network fault.

**At Layer 10, the source decides the path.** Some external requirements allow no exceptions at all, and internal approval never changes what a law or contract requires. When a box says "escalate," hand it to the people with the authority to answer (Chapter 40).
