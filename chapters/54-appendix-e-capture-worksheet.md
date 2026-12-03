# Appendix E: The Field Kit

*Capture Worksheet*

A worksheet for running the method from Chapter 35 on a real situation, in the capture format from Chapter 38. Copy it into a document, fill it in before you talk to anyone, and bring it to the conversation. It works best when it's mostly facts: exact words, dates, and documents.

## 1. The situation

- **What happened, in one sentence:**
- **Which direction is the PDU traveling?** Down (Rule to Directive to Message), in (you're decapsulating), up (a signal climbing), or more than one?
- **Swap, recurrence, spread:** would it carry on with different people? Has it happened before? Does it happen elsewhere?
- **What outcome do you need?**

| What I observed | What I think it means | What else it could mean |
|--------------------------|--------------------------|--------------------------|
| | | |
| | | |
| | | |

## 2. Capture summary

List every artifact in order: emails, tickets, documents, meeting notes, contract clauses, and conversations, with the exact words as best you can.

| No. | Date and time | Layer | Src | Dst | Type | Info (exact words or document) |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |

## 3. Frame details

Pick the three to five frames where you suspect something changed. Fill in what you know, and mark what you don't.

```
Frame __: [Message / Directive / Rule], [layer] ([who] -> [who])
    Src:
    Dst:
    Via:
    Type:
    DSCP:          (stated)  /          (resourced)
    Hop limit:
    Flags:
    Seq:
    Cache TTL:
    Trace ID:
    Checksum:      [matches original?  yes / no / unknown]
    Payload:
```

## 4. Expert info

| Severity | Frame | Finding |
|---|---|---|
| Error | | Something definitely changed or broke |
| Warning | | Something likely contributed |
| Note | | Something that worked, or that you should know |

**Checks to run:**

- [ ] Is the Via field complete back to the original source?
- [ ] Did the Type change at any hop?
- [ ] Do the three readings (8.6, 9.6, 10.6) match?
- [ ] Was the priority re-marked anywhere, and was that said out loud?
- [ ] Is there an Allocation behind the Directive?
- [ ] Is anyone acting on a cached, older version?
- [ ] If the stated issue were solved, would the conflict end? If not, look for a tunnel.
- [ ] Did I capture my own frames too?

## 5. Follow stream

Write the whole exchange as a short paragraph, end to end, as the people involved experienced it. Keep it fair to every hop.

## 6. Diagnosis and fix

- **Hypotheses still standing, with what fits and what doesn't:**
- **Working hypothesis, and how sure (low, medium, high):**
- **Contributing factors:**
- **Payload or header?**
- **Where you'll intervene, and whether it's yours:**
- **Who it's held for, and could you justify it to them?** (`show protected-interest`, Chapter 30)
- **Fix, reaching each layer that broke:**
  - Layer 8:
  - Layer 9:
  - Layer 10:
- **Tried so far, and what happened:**
- **Wrong if:** (the result that would send you back to step 5)
- **Escalate if, and to whom:**
- **Who to talk to, and in what order:**

## 7. End-to-end verification

- **Original source to check with:**
- **What you'll read back to them:**
- **How you'll know the outcome happened, not just the paperwork:**

## 8. Stack trace

| Frame | Layer | Field | Fault | Fix |
|---|---|---|---|---|
| | | | | |
| | | | | |

> **Above your pay grade:** If filling this in turns up harassment, threats, a safety concern, a possible breach, a legal demand, or suspected wrongdoing, stop and escalate in writing to HR, your EAP, legal, compliance, or your ethics channel. This worksheet is for understanding a problem. If you need to document misconduct, follow HR's or legal's guidance on how.
