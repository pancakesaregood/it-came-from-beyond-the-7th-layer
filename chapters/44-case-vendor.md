# Case File: The Untouchable Vendor

*The Vendor Nobody's Allowed to Criticize*

**Years one and two. Method: follow the path, then write it up. Direction: sideways across an org boundary, then up.**

Corvid Managed Services shows up in this book a lot, and this case is why Halvorsen and Corvid can still talk. It happens in two rounds, a year apart, and the first made the second possible.

## Round one: "supports" became "will configure"

In year one, Corvid is rolling out SD-WAN across Halvorsen's three distribution centers, and the second site has slipped three times. When Halvorsen asks about local internet breakout at site 2, Ray Dufresne, Corvid's account engineer, replies: "Local breakout configuration is outside the scope defined in section 4.2 of the SOW." Everyone remembers Corvid saying breakout was included, and the team channel fills with "Ray's hiding behind the contract again." Someone forwards the thread to Linda, who emails Corvid's account manager asking why her team is getting the runaround. Ray hears about it from his own manager, and his replies get even more formal.

Priya Nair, the day-to-day contact, follows the path. Three teammates say breakout was promised at the project kickoff. The kickoff notes, written by a Halvorsen coordinator, say "Corvid will configure local breakout at each site." The coordinator wrote that after a pre-sales call with a Corvid sales engineer, not Ray, whose follow-up email said: "Our platform supports local breakout at each site, and we can scope it into the engagement if needed." **"Supports" became "will configure" in one hop**, and nobody downstream ever saw the original. Ray joined the account after the sale and had never seen either document. The slipped dates traced too: Ray had given each one verbally, before Corvid's engineering scheduling confirmed it.

Priya called Ray, apologized for the secondhand escalation, and walked him through the path. Breakout became a change order, which Linda approved with a note acknowledging the confusion started on Halvorsen's side. Dates went in writing only once engineering confirmed them, in a shared action log. Site 2 cut over on the first written date.

That's the route this case runs on.

## Round two: the contract that didn't grow

Three years earlier, Victor Lindqvist, the COO, had moved Halvorsen's after-hours network monitoring to Corvid. It was his initiative, it saved money, and he'd presented it to the board as a success. In year two, after the Northway integration adds six sites, Corvid's after-hours response starts slipping. Twice in two months, a depot WAN link is down overnight for more than three hours before anyone from Corvid engages, and the depot managers end up calling Dana's team at 4 a.m.

Everybody in IT knows Corvid is struggling. Nobody says so where it counts. Linda's monthly report to Victor describes vendor performance as "broadly on track, with some challenges at new sites." The engineers complain about Ray in team meetings, but not to Ray.

### The wrong first guess

The engineers' read is Layer 8: Ray hides behind the contract, and Linda is too political to tell Victor the truth. Ray's read is that Halvorsen keeps asking for things that aren't in the contract.

### Capture summary

| No. | Time | Layer | Src | Dst | Type | Info |
|---|---|---|---|---|---|---|
| 1 | 3 years ago | 9 | Victor | Board | Decision | Corvid contract for 22 named sites; Victor sponsors it |
| 2 | Year two | 9 | Integration | Corvid | Notice | Six Northway sites added to monitoring by email |
| 3 | Overnight, twice | 10 | Corvid | Depots | SLA event | Alert acknowledged in under a minute; no human for 3+ hours |
| 4 | Monthly | 9 | Linda | Victor | Report | "Broadly on track, some challenges at new sites" |
| 5 | Ongoing | 8 | Engineers | Each other | Complaint | About Ray, not to Ray |

```
Frame 4: Report, Linda -> Victor
    Src: Linda Park
    DSCP: [re-marked from: overnight outages at six sites
           to: "some challenges"]
    Flags: POL (the contract is Victor's initiative)
    Checksum: [incorrect: the report and the data disagree]
```

### Expert info

| Severity | Frame | Finding |
|---|---|---|
| Error | 2 | The six sites were added by email, never by contract amendment (10.2) |
| Error | 3 | The SLA measured acknowledgement, which Corvid met, and not engagement, which is where the gap was. Green on the one number in the contract, red at the depots (9.7) |
| Error | 4 | Bad news re-marked at every hop on the way up, because criticizing Corvid looked like criticizing Victor's decision. The route to the one person who could fix it was effectively null-routed (9.3, 9.6) |
| Warning | 1, 4 | The contract's sponsor was also the person receiving its performance reports, a conflict of interest nobody named (9.3) |
| Warning | 5 | Complaints traveled sideways instead of to the endpoint |

### Diagnosis and fix

The swap test suggested structure: most account engineers in Ray's seat would lean on the SOW, and any director in Linda's seat would hesitate to tell a COO his signature project was failing. When Priya finally read the contract properly, it covered the original 22 sites by name, and the six new ones had never been added. Asked privately, Ray told her what he couldn't say on a call: Corvid's night team was sized for 22 sites. He needed a contract change to get more people.

On this point, Ray's interest and Halvorsen's lined up. A bigger contract was also Corvid's interest, so Priya checked his numbers against Halvorsen's own monitoring before she put her name next to his. Then she treated him as an ally, which is the first step of influence without authority (Chapter 40), and they reviewed every after-hours incident at the six sites over two months: alert, acknowledgement, first human engagement, resolution. Acknowledgement averaged under a minute. First human engagement averaged over two hours.

They wrote it up together, which mattered. A complaint from IT about the vendor would have read as a complaint about Victor's decision. A joint finding that the contract no longer fit the estate was something else. And they built what William Ury calls a **golden bridge**, a way to change position without losing face (Ury, 1991):

> The Corvid model has worked well for three years. The Northway integration has grown the estate by about a quarter, and the contract hasn't grown with it. The current SLA measures acknowledgement, which Corvid meets, but not engagement, which is where the gap is.

That framing was also true. The original decision had been sound. The org had changed underneath it.

Linda took it to Victor with three options: do nothing, with 4 a.m. calls continuing; amend the contract to add the six sites and an engagement SLA of 30 minutes, at a higher monthly fee; or bring Northway site monitoring in-house, at two hires and a platform. Pricing option 3 showed how locked in Halvorsen was: Corvid held the only copy of the depot runbooks. She also told Victor she'd been describing vendor performance more gently than the data supported, and that her report would carry the vendor's numbers in a table from now on. That was the hardest sentence of the meeting.

Victor's first answer was "let's give it another quarter." Linda put a date on it and kept the table going. Five weeks later a depot link went down overnight for four hours again, and the next morning Victor picked option 2, with a clause giving Halvorsen its own copy of the runbooks. He asked why it had taken a year to reach him, and Linda told him, honestly, that people had been reluctant to criticize something he'd championed. He was quiet for a moment, then asked for a quarterly vendor review of all major contracts, with the same kind of table.

## Verification

The amendment was signed within a month, and Corvid added staff to the night team. First human engagement at the Northway sites dropped under 30 minutes in the first quarter, and Dana's team stopped getting 4 a.m. calls. Ray said the joint write-up was what got the headcount approved inside Corvid. In the first quarterly vendor review, Linda's table showed one other vendor below target, and it got fixed without anyone treating it as a verdict on anyone's judgment.

## Stack trace

| Frame | Layer | Field | Fault | Fix |
|---|---|---|---|---|
| Round one | 8.3, 8.4 | Via, Checksum | "Supports" became "will configure"; verbal dates never confirmed | Traced to source; dates in writing; shared log |
| 1 | 10.2 | Obligation | Lock-in never priced: Corvid held the only runbooks | Runbook copy written into the amendment |
| 2 | 10.2 | Obligation | Six sites added by email, never by contract | Formal amendment |
| 3 | 9.7 | Objective | SLA measured acknowledgement, not engagement | Engagement SLA |
| 4 | 9.3 | Mandate | Sponsor's project couldn't be criticized, and the sponsor also received its reports | Joint finding with a golden bridge; escalated twice |
| 4 | 9.6 | DSCP | Bad news softened at every hop | Vendor numbers in the report; quarterly reviews |
| 5 | 8.3 | Bid | Complaints about Ray, not to him | Priya went to the endpoint |
