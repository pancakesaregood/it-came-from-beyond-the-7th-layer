# Case File: Two Worlds, One Ward

*Clinical vs IT*

**Year three. Method: compensating controls. Direction: two Rules colliding at one workstation.**

Kestrel Ridge's main lab receives specimens around the clock. Halvorsen's drivers bring them to the accessioning area, where lab staff scan each one into the lab information system, check it against the requisition, and route it to the right bench. Some of them are stat: a physician is waiting on the result to decide on treatment.

Kestrel Ridge's IT security policy requires individual logins on clinical workstations, and an automatic lock after five minutes of inactivity. On the accessioning workstations, nobody follows it. Staff log in once at the start of a shift with a shared account and leave it running. Owen Tremblay's team finds out during an internal privacy audit: the lab system's access logs show hundreds of patient record lookups a day from the shared account, with no way to tell who made them.

Owen's team schedules a change: individual logins and five-minute locks, enforced, in two weeks. Dr. Elena Marsh, director of laboratory medicine, refuses. In writing, to the hospital's chief medical officer, copied to Owen's director.

## The wrong first guess

Owen's read is that the lab doesn't take privacy seriously. Dr. Marsh's is that IT doesn't understand that people's lives depend on these specimens. Each side brings in more senior people, and within a week it's a standoff between the medical and IT leadership. Marcus Webb, on site integrating Halvorsen's scanners with the lab system, gets pulled in because his integration touches the accessioning stations. He's the one person in the dispute who's spent hours standing at them.

## Capture summary

| No. | Time | Layer | Src | Dst | Type | Info |
|---|---|---|---|---|---|---|
| 1 | Standing | 10 | PHIPA, s. 12(1) | Kestrel Ridge | Statute | Reasonable steps to protect personal health information |
| 2 | Standing | 10 | Lab accreditation, clinical standards | Lab | Standard | Specimen handling and integrity |
| 3 | Standing | 9 | Owen's director | Clinical staff | Policy | Individual logins, five-minute lock |
| 4 | Audit | 9 | Privacy audit | Owen | Finding | Shared-account lookups, no individual accountability |
| 5 | Week 1 | 9 | Owen's team | Lab | Change | Enforce the policy in two weeks |
| 6 | Week 1 | 8 | Dr. Marsh | CMO, cc Owen's director | Memo | Refusal, with a patient story |
| 7 | Week 1 | 8 | Owen | Dr. Marsh's leadership | Memo | Reply, with a different patient story |

```
Frame 6: Memo, Dr. Marsh -> CMO
    Type: Refusal [decoded by IT as: lab doesn't care about privacy]
    Payload: "Last winter a stat specimen sat on the bench for six minutes
              because a new hire couldn't remember her password and the
              workstation had locked. I will not accept a change that makes
              that more likely."
```

```
Frame 7: Memo, Owen -> leadership
    Type: Rebuttal [decoded by the lab as: IT doesn't care about patients]
    Payload: "In the last quarter, the shared account looked up the records
              of 14 patients who had no specimens in the lab that day. If one
              of those was a staff member looking up a neighbor, we'd have no
              way to know."
```

## Expert info

| Severity | Frame | Finding |
|---|---|---|
| Error | 6, 7 | Each side has a specific story about a patient, and neither has read the other's. Both memos went up the chain instead of across it (8.4) |
| Warning | 1, 2 | Two real Rules, not a rule against a habit. `show rule-source` (Chapter 23) confirms both are legitimate and external |
| Warning | 6, 7 | Two professional cultures decoding the same words differently (10.6) |
| Note | 1, 2 | The Purpose is the same on both sides: patients. One side is protecting them from clinical harm, the other from privacy harm (10.7) |

## Follow stream

Marcus suggests something simple: each side explains, specifically, what it means by the words it keeps using. When Dr. Marsh says "urgent," she means seconds: a tech scanning a critical specimen with a tray in one hand can't spend 20 seconds typing a password. When Owen says "secure," he means individual accountability: every lookup tied to a person. Both are right. They're decoding the same situation with different character sets, and each side had assumed the other didn't care about patients.

Then Marcus takes a capture. He spends an hour in the accessioning area with a stopwatch and a notepad. Staff move between three workstations constantly, often with gloved hands, and a typical login with a password takes about 25 seconds. A five-minute lock would trigger dozens of times a shift. He also notices something nobody in the dispute had mentioned: the accessioning area is behind a badge-controlled door, and every tech carries a proximity badge and taps it a dozen times a shift just to move between rooms. The building already knows who's in the room. The workstations don't.

At the next meeting, Marcus asks Owen and Dr. Marsh to read each other's memos out loud. It's a slightly awkward request, and it works anyway. Owen hears about the stat specimen for the first time. Dr. Marsh hears about the 14 lookups for the first time. The tone of the meeting changes within ten minutes, and the question changes from "whose rule wins?" to "what protects patients from both harms?"

## Diagnosis and fix

Kestrel Ridge's policy, as written, couldn't coexist with the lab's workflow, and neither external Rule required that exact policy. A compensating control (Chapter 39) that met both intents could. The first move was separating two problems that had been fused: individual accountability (who did what) and session security (an unattended screen) need different controls. With both Owen and Dr. Marsh in the room, they designed:

- **Badge-tap login.** Kestrel Ridge already uses proximity badges for doors. Tap-to-login on the accessioning stations lets staff switch users in about two seconds, with a PIN once per shift, and every lookup is tied to an individual.
- **Lock on walk-away, not on a timer.** The session ends when the next person taps in, or after a longer inactivity period inside the physically secured area, instead of five minutes.
- **Retiring the shared account** for patient record access.
- **Privacy monitoring** on the access logs, once they show individuals.

The design was the easy part, and none of it was Marcus's to approve or pay for. The policy, the budget, and the decision all belonged to Kestrel Ridge. Owen's director and Dr. Marsh backed it, the privacy office confirmed it met its accountability needs, and lab techs tested a demo unit, which moved the reader on two stations. Then the funding request for badge readers missed the capital cycle by three weeks. The full design went into next year's plan, with the chief medical officer as sponsor, and Kestrel Ridge put interim controls in place:

- The shared account was restricted to accessioning lookups, so it can't open a full chart.
- The privacy office reviews the shared account's access log daily.
- Inside the badge-controlled room, the lock moved to 15 minutes, under a documented exception with an owner and an expiry date tied to the badge rollout.

Marcus's job was to hand over a clean write-up, not to win. It went to Owen and Dr. Marsh together, with the stopwatch numbers attached. In Chapter 40's terms, Kestrel Ridge chose to absorb, with a date and a boundary.

## Verification

Verification measures the interim, not the end state. After a month, the daily review had flagged two lookups worth asking about, both explained, and no stat specimen had waited on a locked screen. That isn't the result anyone wanted. It's a smaller risk, owned, with a date on the rest. At the last joint meeting before the budget cycle, Dr. Marsh said she'd assumed IT would never accept anything other than the five-minute rule. Owen said he'd assumed the lab would never accept anything at all. They'd both been decoding the other with the wrong character set.

> **Not legal advice:** Whether a particular control satisfies a privacy statute or an accreditation standard is for the organization's privacy, compliance, and clinical quality teams to decide. This case shows how two obligations can be met together, not what either one requires.

## Stack trace

| Frame | Layer | Field | Fault | Fix |
|---|---|---|---|---|
| 1, 2 | Rule source | Type | Two real obligations treated as one side ignoring rules | Both traced and accepted as legitimate |
| 6, 7 | 8.4 | Utterance | Memos sent up the chain, never across it | Each side read the other's memo aloud |
| 6, 7 | 10.6 | Prevailing reading | "Urgent" and "secure" decoded with different professional character sets | Each side defined its words |
| 1, 2 | 10.7 | Purpose | Shared purpose never stated | "Protect patients from both harms" |
| 3, 5 | 9.1, 10.5 | Allocation, Criterion | A control that couldn't work at the workstation | Badge-tap design agreed; interim controls and a dated exception until it's funded |
