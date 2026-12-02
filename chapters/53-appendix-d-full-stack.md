# Appendix D: The Full Stack, Exposed

*The Full Stack*

The whole model on one page: the seven OSI layers you already know, and the 21 sublayers above them, with the data type a PDU takes at each step on its way down.

## Sublayers and data types

| Row | Layer 8: the person | Layer 9: the organization | Layer 10: the environment |
|---|---|---|---|
| .7 Application | Needs, interests, values. Data type: **Interest** | Strategy, metrics, incentives. **Objective** | Intent and public interest. **Purpose** (the harm, and who it protects) |
| .6 Presentation | Encoding, decoding, bias. **Reading** | Culture and interpretation. **House reading** | Interpretation and culture. **Prevailing reading** |
| .5 Session | Hard conversations. **Conversation** | Governance and decision rights. **Decision** | The assurance lifecycle. **Criterion** (a header field) |
| .4 Transport | Reliable delivery of meaning. **Utterance** | Channels and escalation paths. **Notice** | How rules are made and delivered. **Instrument** |
| .3 Network | Trust, reputation, routing. **Bid** | Power and influence. **Mandate** (a routing attribute) | Institutions and stakeholders. **Claim** |
| .2 Data Link | Emotional regulation. **Affect** | Boundaries and handoffs. **Assignment** | Legal roles and boundaries. **Obligation** |
| .1 Physical | Body state and medium. **Signal** | Capacity and placement. **Allocation** | Location and jurisdiction. **Applicability** (a gate) |
| Cross-cutting | Device profile (Ch. 7) | Org profile (Ch. 15) | Rule-source table (Ch. 23) |

Below all of it sit OSI's seven layers: Physical, Data Link, Network, Transport, Session, Presentation, Application. The Message leaving 8.1 is the only part of the whole stack that touches them.

## Reading across the rows

Each row does the same job at a different scale, which is why the same instinct works at every layer (Chapter 4).

- **.1** is what physically exists: a body and a medium, people and money, a jurisdiction.
- **.2** is the boundary and what checks traffic crossing it.
- **.3** is routing: whose input actually gets through.
- **.4** is delivery: did it arrive intact?
- **.5** is the managed exchange with a beginning and an end.
- **.6** is interpretation: the reading family.
- **.7** is purpose.

## The nesting

Encapsulation runs top-down inside each layer (x.7 to x.1), and the PDU leaving one layer's .1 becomes the payload entering the next layer's .7: a Rule finished at 10.1 enters the org at 9.7, and a Directive finished at 9.1 reaches a person at 8.7.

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

## The full header

Every PDU carries the same header. Chapter 6 introduces the six core fields; the rest arrive where they're first needed.

```
+-------------------------------+-------------------------------+
|  Src (who it's really from)   |  Dst (who it's really for)    |
+-------------------------------+-------------------------------+
|  Via (every hop it passed through, original source first)     |
+---------------+---------------+---------------+---------------+
|  Type         |  DSCP         |  Hop limit    |  Flags        |
|               |  (stated)     |               |  URG DF CONF  |
|               |               |               |  POL          |
+---------------+---------------+---------------+---------------+
|  Cache TTL (how long receivers keep it)  |  Seq | Trace ID    |
+-------------------------------------------------+-------------+
|  Checksum (meant vs received; end to end, not hop by hop)     |
+---------------------------------------------------------------+
|  Payload (usually the smallest part)                          |
+---------------------------------------------------------------+
```

| Field | What it asks | Introduced |
|---|---|---|
| Src, Dst, Via | Who it's really from, who has to act on it, and every hop between | Chapter 6 |
| Type | What kind of thing it is, so the receiver knows how to parse it | Chapter 6 |
| DSCP | Stated priority, always compared with resourced priority | Chapter 6 |
| Checksum | Whether what arrived matches what was meant, end to end | Chapter 6 |
| Payload | The actual content | Chapter 6 |
| Seq, Flags | Order of arrival; URG, DF, CONF, POL | 9.4, Chapter 19 |
| Cache TTL | How long receivers keep acting on it | 9.5, Chapter 20 |
| Hop limit, Trace ID | How many retellings; the ID that ties a ticket back to its Rule | Chapter 33 |

## Three directions of traffic

| Direction | What happens | Chapters |
|---|---|---|
| Down (encapsulation) | A Rule is wrapped into a Directive, which is wrapped into a Message | 5, 31 |
| In (decapsulation) | The receiver strips headers, outermost first, to reach the payload and its purpose | 36 |
| Up (control plane) | Punts and telemetry from people to the org; route advertisements from the org to Layer 10 | 32 |
