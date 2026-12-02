# Case File: The Grudge That Would Not Die

*The Grudge That Outlived the Fix*

**Year three, with roots in year one. Method: the full method, with a cache-clearing strategy at each layer. Direction: all three layers.**

Two years ago, before Halvorsen acquired it, Northway Transport had a malware infection. A driver plugged a USB stick into a depot workstation, and the malware spread to two dispatch PCs before Northway's small IT team caught it. Nobody's data was stolen, and Northway cleaned it up in a week. It's also why Halvorsen's hardened server image blocks USB storage (Chapter 36), because Kenji was reading the due diligence reports during the acquisition.

Since then, Northway's network has been rebuilt: segmented, monitored, and brought onto Halvorsen's endpoint protection. Joe Tremblay's team did most of the work, carefully, over a year.

And yet every change Joe's team proposes still takes twice as long as anyone else's. It's not one thing. It's three negative cache entries, at three layers, all written after the same incident, all still being served long after the cause was fixed.

**Direction:** all three layers, in parallel. **Where it broke:** nowhere in the transit path. The PDUs were delivered fine. The problem is stale cached values at each layer's receivers.

## Capture summary

This capture follows one change request from Joe's team (a firewall rule for a new depot scanner integration) and the three cached values it hit.

| No. | Time | Layer | Src | Dst | Type | Info |
|---|-----|-----|--------|--------|--------|------------------------|
| 1 | Year 1 | L8 | Incident | Kenji | Event | Northway USB malware |
| 2 | Year 2 | L10.3 | Halvorsen | Insurer | Disclosure | Acquisition target had a malware incident |
| 3 | Year 2 | L10.3 | Insurer | Halvorsen | Condition | Acquired networks segmented and separately reviewed |
| 4 | Year 2 | L9.5 | Hélène | Change process | Policy | All Northway-site changes need extra security review |
| 5 | Week 0 | L9.4 | Joe | CAB | Change request | Firewall rule for depot scanner integration |
| 6 | Week 1 | L8.6 | Kenji | Joe | Review | Asks for full packet captures and a test plan |
| 7 | Week 3 | L8.4 | Joe | Tomás | Utterance | "Security will never trust us. Why bother?" |
| 8 | Week 4 | L9.4 | Tomás | Priya | Request | Can you look at why Northway changes stall? |
| 9 | Week 5 | L10.5 | Priya | Nadia | Query | Is the insurer condition still current? |
| 10 | Week 8 | L9.5 | Hélène | Change process | Policy | Extra review retired for remediated sites |

## Frame details

### Frame 3: the Layer 10 cache entry

```
Frame 3: Rule, 10.3 (insurer -> Halvorsen, unicast condition)
    Src: Cyber insurer
    Type: Contract condition
    Cache TTL: [none set; renewed annually without review]
    Payload: "Networks of acquired entities to be segmented from
              the corporate network and subject to separate
              security review until remediation is verified."
    [Expert: condition contains its own expiry ("until
             remediation is verified"); nobody ever sent the
             verification]
```

The insurer's condition had a perfectly good expiry built into it: "until remediation is verified." But nobody ever sent the verification. Each year at renewal, Halvorsen's answer repeated the existing controls, and the condition stayed on the policy. It's a negative cache entry at Layer 10, waiting for a positive record that nobody published (Chapter 34).

### Frame 4: the Layer 9 cache entry

```
Frame 4: Directive, 9.5 (Hélène -> change process)
    Src: Hélène Gagnon
    Via: insurer condition (frame 3) <- incident (frame 1)
    Type: Policy
    Cache TTL: [none set]
    Payload: "All changes affecting Northway sites require
              additional security review."
```

Hélène's policy implemented the insurer's condition, sensibly, at the time. It had no TTL of its own, and it was tied to "Northway sites," not to "sites pending remediation." So when remediation finished, nothing about the policy changed.

### Frame 6: the Layer 8 cache entry

```
Frame 6: Message, 8.6 (Kenji -> Joe, change review)
    Src: Kenji Sato
    Cache: "Northway network = compromised" (written in year two, during due diligence)
    Type: Review request
    Payload: "Please provide full packet captures of the scanner
              traffic and a detailed test plan before approval."
    [Expert: review depth exceeds what the same change gets at
             other sites; driven by cached value, not current
             state]
```

Kenji's request wasn't hostile. He genuinely believed the Northway network was higher risk, because the last thing he'd learned about it in detail was the malware incident. His cached value was two years old. Joe's team had rebuilt the network since, but Kenji had never been shown the result as a whole. So he applied review depth that matched the cache, not the network.

### Frame 7: Joe's cache entry

```
Frame 7: Message, 8.4 (Joe -> Tomás)
    Src: Joe Tremblay
    Cache: "Halvorsen security = will never trust Northway"
    Type: Feeling
    Payload: "Security will never trust us. Why bother?"
```

And there's a fourth cache entry, at Layer 8 on Joe's side: a negative cache about Halvorsen's security team, written over a year of slow approvals. Grudges are usually mutual. Each side's cached value makes the other side's look justified.

## Expert info

| Severity | Frame | Finding |
|------|----|------------------------------|
| Error | 3 | Layer 10 condition contains an expiry trigger; the verification was never sent |
| Error | 4 | Layer 9 policy has no Cache TTL; scoped by site name, not by remediation status |
| Warning | 6 | Layer 8 review depth driven by a two-year-old cached value |
| Warning | 7 | Mutual negative cache: Northway's team caching distrust of security |
| Note | 1 | Original incident handled well |
| Note | 8 | Correct punt from Tomás |

## Follow stream

A malware incident at a company that hadn't yet been acquired led to three reasonable responses: an insurer's condition, a security policy, and a security engineer's careful memory. The incident was cleaned up and the network rebuilt. But the condition was waiting for a verification nobody sent, the policy had no end date, and the engineer's last detailed look at the network was two years old. Meanwhile, the team that did the rebuilding learned, one slow approval at a time, that their work didn't seem to count. When their lead finally said "why bother?", the helpdesk lead asked someone to look at it.

## Diagnosis and fix

**Where it broke:** In the caches. Three negative cache entries (Layer 10, Layer 9, Layer 8), all written in response to one incident, none with a working expiry, plus a mutual one forming on the other side.

You can't flush someone else's cache. So the fix was three positive records, one per layer, each delivered to the cache owner.

1. **Layer 10: send the verification.** Priya asked Nadia whether the insurer's condition was still current (frame 9). Nadia found the "until remediation is verified" language and assembled the evidence: the segmentation design, a year of monitoring data, endpoint protection coverage, and an assessment the network team had commissioned during the rebuild. At the next renewal, the insurer declined. It wanted a fresh assessment that nobody at Halvorsen had commissioned, and the next assessment window fell after renewal. Nadia escalated through the broker with the evidence and a date: the assessment is booked for spring, and the condition comes up for review then.
2. **Layer 9: give the policy a TTL and the right scope.** Hélène retired the Northway-specific review (frame 10) and replaced it with a general rule: sites with security remediation still open on Halvorsen's own evidence get extra review until it's verified closed. That's scoped to the condition, not the name, and it expires by design. Northway's remediation is closed on that evidence, so until the insurer lifts its condition, Northway sites keep only one light, documented check to honor it. The rest of the extra review is gone.
3. **Layer 8: publish the positive record to the person holding the cache.** Priya set up an hour for Joe's team to walk Kenji through the rebuilt Northway network. Kenji hadn't seen most of it. By the end, he was asking how they'd done the segmentation, because it was cleaner than some of Halvorsen's own sites. He approved the scanner change that week, with the same review depth as any other site.
4. **And on Joe's side:** the walkthrough was a positive record too. It was the first time Joe's team had heard security say their work was good. Joe's "why bother?" didn't disappear overnight, but the next two change requests went through in normal time, and that did more than any conversation.

**Verified, in part:** Over the next quarter, Northway-site changes took about the same median time as the rest of Halvorsen's. The Layer 10 entry is still cached, with a date on it, and what it costs now is a premium line and a review clause. You can publish a positive record, but the cache owner decides when the entry expires.

## Stack trace

| Frame | Layer | Field | Fault | Fix |
|-----|-----|------|----------------|----------------|
| 3 | 10.3 | Cache TTL | Expiry trigger never sent | Evidence sent; insurer wants a fresh assessment; escalated through the broker, review booked for spring |
| 4 | 9.5 | Cache TTL, scope | No TTL; scoped by name | Rescoped to remediation status |
| 6 | 8.6 | Cache | Two-year-old negative cache | Walkthrough of the rebuilt network |
| 7 | 8.4 | Cache | Mutual negative cache | Recognition, then normal approvals |
