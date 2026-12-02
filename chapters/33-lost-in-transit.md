# Vanished in Transit

*Lost in Transit*

Part V so far has followed PDUs that arrived. This chapter is about four ways they don't, or arrive wrong: the source gets hidden, the payload's too big to land, the pieces arrive out of order, or the answer comes back by a path nobody's watching. Each has a networking behavior you already troubleshoot, and each looks completely different once it crosses a layer boundary.

## "It came from above": address translation

Sam Ortiz finds out on a Friday that the helpdesk's weekend coverage is changing: from next month, a tech will be on site at the main dispatch center every Saturday and Sunday. Sam asks Tomás why. Tomás says, "Leadership decided." Sam asks who in leadership. Tomás isn't sure. Dana told him, and Dana said it came from above.

Sam has a reasonable question: does the Saturday tech need to cover Northway's old depot too, 40 minutes away? But there's nobody to ask. "Leadership" isn't a person. It's an address a lot of people are hiding behind.

### The networking behavior

Port address translation, which most people call PAT or "NAT overload," maps many private addresses to one public address, telling them apart by port (RFC 3022). Two properties matter. **The original source is hidden:** a server on the internet sees one address and can't tell which of hundreds of hosts behind it sent the request. And **inbound connections don't work by default:** the NAT device only knows where to send return traffic for connections that started inside. To make a specific inside host reachable, you need an explicit port forward.

### Across the layers

At 8.6 (Chapter 13), NAT rewrote a Message as it passed between people, and at 10.4 (Chapter 27) it rewrote a Rule at each hop. The cross-layer version is **PAT at the layer boundaries**, where a real source gets replaced by a shared address. "Leadership decided" hides which leader and why. "Compliance requires" hides which Rule from which source, which is exactly what decides who can change it (Chapter 23). "The business wants" hides which team, with which deadline. And the second property follows: **the receiver can't open a conversation with the original source.** Sam's question had an answer and a person who could give it. There was just no port forward.

Tomás restores the Via field instead of guessing. Dana asks Linda, and the chain comes back: Victor approved it, because Darren Liu's applications team asked for on-site weekend support, because dispatch's new routing software has a hardware component that can't be fixed remotely, because Bramblewood's contract has a service level for weekend specimen pickups and two were missed last quarter. Darren's team owns the requirement, and the answer is simple: Bramblewood pickups only run from the main center, so the Northway depot isn't in scope. Sam gets his answer in one email, because the address resolved to a person.

PAT happens for ordinary reasons. "Leadership decided" is shorter than a three-hop chain, a shared address sounds more final than one person's reading, and sometimes the relay doesn't want the pushback aimed at a colleague. Allport and Postman's lab studies found that retold stories get shorter and lose detail, which they called **leveling** (Allport & Postman, 1947). In my experience, the source is one of the first details to go.

That gives the header its **Hop limit**: how many times a PDU can be retold before you should stop trusting it and go back to the source. Network people will recognize the mechanism. RFC 791 defined IP's TTL field in seconds, but in practice every router decrements it by one and drops the packet at zero, which is why IPv6 renamed it Hop Limit (RFC 8200). Every human hop costs fidelity the same way, and "leadership decided" is what a Directive looks like after four of them.

Sometimes generalizing a source is the right call. When the helpdesk got a new rule for calls from Kestrel Ridge clinics, the trigger was one complaint about one tech. Dana passed it on as "this came from customer feedback at Kestrel Ridge," not "this is because of a complaint about Sam." That's PAT used deliberately: it hides one detail that would do harm and keeps the rest, including who to ask. The test is whether a receiver with a real question can still reach someone who can answer it.

**The fix:** restore Via by asking each hop in turn until you reach a name. For recurring Directives, like security policies and schedule changes, publish a named owner people can ask. That's a port forward: a static mapping from the shared address to a real inside host. And don't PAT on your own hop.

For Directives built from a Rule, carry a **Trace ID**, the header's last field. In software, a request that passes through dozens of services carries a shared identifier so it can be followed end to end (the W3C's Trace Context recommendation standardizes it). A requirement ID that travels from the contract clause to the policy to the change ticket does the same job. Without it, nobody can tell that ticket CHG-4471 exists because of clause 4.3 in a customer contract, and every PAT along the way becomes permanent.

## Too big to land: path MTU

Northway's integration had one go-live date for everything. On "Day 1," in year two, Northway's six-person IT team would switch from shared spreadsheets to Halvorsen's ticketing system, join the on-call rotation, start using change approval, and move remote access to the VPN with MFA. Dana's slide said "one cutover, no half measures." Four weeks later, Grace noticed Northway's site still had almost no tickets in the system. Joe Tremblay's team was busy and fixing things. They'd just quietly gone back to the spreadsheet, and nobody had said a word.

### The networking behavior

A path's MTU is the smallest MTU of any link along it. **Path MTU Discovery** avoids fragmentation: the sender sets the Don't Fragment (DF) bit, and a router that can't forward a too-big packet drops it and sends back an ICMP "fragmentation needed" message so the sender can shrink it (RFC 1191). It works as long as the ICMP gets back. If a firewall filters it, the sender never learns its packets are too big. Small ones get through, large ones vanish, and the connection hangs in confusing ways: a **PMTUD black hole** (RFC 2923). IPv6 routers never fragment, so blocking ICMPv6 Packet Too Big breaks things even faster. The standard workaround is **MSS clamping**: rewriting the segment size at the edge so the endpoints never send anything too big for the path.

### Across the layers

**The smallest MTU is usually at Layer 8.** A Rule can be a 60-page standard. An org can absorb a lot at once, because it has many people to spread it across. But every Directive eventually lands on individual people, and people have a small MTU: working memory is limited (8.4, Chapter 11; Sweller, 1988), and stress shrinks it (Arnsten, 2009). Northway's Day 1 was sized for Halvorsen's 40-person department, and delivered to six people who'd run on handshakes for a decade.

"One cutover, no half measures" was the DF bit, and it was a reasonable choice. Running two ticketing systems in parallel is messy. But DF only works if the "too big" message can get back, and at Northway it couldn't. Joe's team had an informal culture (a different org profile, Chapter 15) and didn't use Halvorsen's escalation paths, which were new to them and felt like complaining to strangers. Joe didn't want to be the new manager who couldn't handle the merger. The ICMP was filtered at the boundary between two cultures. The small, visible things got through, and the big ones silently didn't. From Halvorsen's side, there were no complaints, just a site that had gone quiet.

**The fix:** Grace asked Joe, privately and without blame, how Day 1 had gone, and set up a weekly informal half hour for what wasn't working. That unblocked the ICMP. Dana stopped sending changes at full size: the ticketing system and the change process were reintroduced separately, weeks apart, each with a Halvorsen engineer sitting with Northway's team for the first week. That's MSS clamping. And for the next big change, moving the Rotterdam warehouse systems onto group tooling, Joost probed the path first, asking each team lead what else they were carrying, how much new process they'd ever taken on at once, and what they'd need to tell him if this was too much. That last question is the ICMP path, opened before the change.

## Rumors arrive first: loss, jitter, and order

Three weeks before Halvorsen announces its MFA rollout to drivers and dispatch staff in year three, the rumor's everywhere: "They're going to make us install an app on our personal phones." When the real announcement arrives (company-issued hardware tokens for anyone who doesn't want an app on their own phone), half the dispatch floor has already decided they're against it, and two drivers have asked their union steward about it. The announcement was clear and reasonable. It just arrived second.

### The networking behavior

TCP numbers every byte so the receiver can reassemble segments in order. Real-time traffic can't wait for retransmissions, and it's sensitive to **jitter**, the variation in arrival time, which receivers smooth with a **jitter buffer** (RTP measures it, RFC 3550). A packet that misses the buffer is treated as lost, and the receiver **conceals** the gap by guessing at what was missing.

### Across the layers

**Human PDUs have no sequence numbers, and people don't buffer.** They build state on whatever arrives first. The MFA rumor started with a real fact: the security team had piloted an authenticator app with IT staff on their personal phones. A driver heard about it from a relative in IT, a Layer 8 route the org chart doesn't show, and assumed that's what everyone would get. That was an out-of-order segment, a Message about a Directive that escaped before the Directive's own Notice. Rumors spread most when a topic is important and the facts are ambiguous (Allport & Postman, 1947), and later research describes them as a way groups make sense of uncertain, threatening situations together (DiFonzo & Bordia, 2007).

**Jitter** made it worse. MFA was mentioned at one all-hands, then not at all for two months, then announced with a three-week deadline. When communication arrives at an uneven pace, people fill the gaps with guesses. **Loss** finished it: the announcement went to the all-staff email list at 2 p.m., and the dispatch night shift, about 40 people on shared terminals with no company email, never got it. The delivery report looked fine. They heard about MFA secondhand at shift change, from the day shift, and concealed the gap with the rumor.

**The fix:** send sequence numbers early ("we'll announce how MFA works for drivers by the 15th; nothing's decided yet"), which gives receivers a place to put early segments. Keep a steady cadence, because a keepalive is better than silence, and silence is a null receivers fill in (Chapter 6). Find the links that never get the Notice, like shift workers and remote sites, and retransmit over a link that suits them: the night supervisor read the announcement at the start of three shifts, and a copy went on the break room wall. And when a rumor has already been processed, correct it specifically. Tomás and Dana did a short session with each shift, with the actual hardware token on the table, and the objections dropped once people could hold the alternative.

## The answer took a different path: asymmetric routing

Sam is at a Kestrel Ridge clinic, trying to fix a specimen label printer that keeps dropping off the network. The vendor's engineer wants a small diagnostic utility on the clinic's shared workstation, and Sam isn't sure he's allowed to install software on a customer's machine. He asks Tomás, who asks Dana, who asks Nadia, because it's a customer site.

Three days later, Nadia writes the answer as a general note to the whole team: "Reminder: installing any software on customer-owned devices requires written approval from the customer's IT contact. Contact Owen Tremblay's team for Kestrel Ridge sites." Sam sees the email and doesn't connect it to his question. As far as he knows, his request is still pending. Meanwhile, the clinic has started printing labels by hand.

### The networking behavior

Asymmetric routing means the request and reply take different paths, which is normal and harmless to routers. **Stateful firewalls** are another matter. A firewall that sees a connection go out creates a state entry and allows the matching replies. A reply that arrives at a firewall that never saw the request has no matching state, looks unsolicited, and gets dropped.

### Across the layers

**People are stateful.** Someone who asked a question is holding state for it. An answer that arrives without a reference to their request doesn't look like an answer. It looks like a policy reminder, and it gets the treatment unsolicited traffic gets. Sam's request went up three hops and touched a Rule (Kestrel Ridge's contract requires its approval for software on its devices). The answer came back down as a broadcast with no reference to the request, and Sam's own state entry stayed open until he timed it out and assumed nobody cared.

Nobody did anything wrong. Nadia saw a question others would have too and answered it for everyone. But a broadcast answer to a unicast question breaks state at the asker's end. The same thing happens upstream: when Joe raised a concern about Northway's on-call load with Dana, the answer came back as a slide at the next all-hands: "On-call rotations will be rebalanced across all sites next quarter." Joe was in the room and didn't connect the slide to his question.

**The fix:** when you turn a question into a broadcast, send a unicast too. Dana forwarded Nadia's note to Sam with one line on top: "This is the answer to your label printer question. Ask Owen's team to approve that specific utility." Owen's team approved it the same day. And after the all-hands, one sentence to Joe ("That rotation change on the slide was your point from last month") changed how his team saw the whole integration. Carry the state: answers should reference the request, which is the Trace ID from earlier in this chapter.

## Symptoms

| Symptom | Likely failure |
|---|---|
| Directives attributed to "leadership," "compliance," or "the business," and nobody can say who to ask | Address translation at a layer boundary |
| A big change seems to land, the small parts get adopted, and the big ones quietly don't | Path MTU black hole |
| People object to things an announcement doesn't say | An out-of-order segment got processed first |
| Some shifts, sites, or teams consistently "didn't hear" | Loss on a link nobody's checking |
| People still "waiting to hear back" on things answered weeks ago | Asymmetric reply with no state |

## Show commands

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

> **Where the analogy breaks:** A NAT device keeps a precise translation table, and people in a chain don't, so the mapping has to be rebuilt by asking. A packet that doesn't fit is dropped cleanly, while a change that doesn't fit is usually partly adopted, which is harder to see, and a person's MTU shrinks under stress and grows with support. TCP can reorder segments perfectly once they arrive, but once someone's built state on a rumor, the correct version has to compete with it. And human state is fuzzy, so asymmetric answers sometimes get through anyway. You just can't count on it.

## Key takeaways

- PAT at layer boundaries replaces real sources with shared addresses. Restore Via, and publish named owners so people can ask.
- A change's path MTU is set by the smallest interface on the path, usually a person or small team. When the "too big" signal is filtered, big changes vanish silently, so clamp the size and open the feedback path first.
- Human PDUs have no sequence numbers. Send early, keep a steady cadence, and find the links that never get the Notice.
- People are stateful. An answer that doesn't reference the request doesn't look like an answer, so close the loop with the asker.
