# 10.1 Physical: The Data That Crossed the Border

*Location and Jurisdiction*

The vendor's sales deck had a map on slide six. A single pin, right in the middle of Canada, labeled "Your data stays here." Everyone at Halvorsen liked that slide. Kestrel Ridge's security team liked it even more.

Three months after go-live, Marcus Webb is chasing a performance problem on the specimen-tracking platform. He's watching traffic from the integration server, and something catches his eye: a steady trickle of outbound HTTPS to an address that doesn't belong to the hosting region. He looks it up. It's the vendor's support ticketing system. He pulls a sample of what's being sent and finds application error logs, automatically attached to support tickets. Some of those logs include specimen barcodes, and a few include the patient identifiers the barcodes are linked to.

He checks the vendor's support page. Their support team works "around the clock," from offices in three countries.

The data does stay in Canada. Most of it. The databases, the backups, the application servers are all exactly where the pin said they'd be. But data isn't a server. It moves, it gets copied into logs, and people in other places look at it. Slide six showed where the data was stored. It didn't show where the data went.

That's a 10.1 problem, and it's the most physical problem in this book.

## What lives at this layer

10.1 is about the physical and legal facts that decide which rules apply to you before anything else happens. Before anyone can talk about legal roles, audits, or intent, someone has to answer a basic question: which jurisdictions are we in?

The common assumption is that the answer depends only on where the data is stored. It doesn't. There are three triggers, and any one of them can bring a jurisdiction's rules into play:

- **Where the data and systems are.** The physical location of storage, processing, and backups. This is what residency and localization rules care about.
- **Whose data it is.** Some laws follow the people the data is about. The GDPR, for example, can apply to an organization outside the EU if it offers goods or services to people in the EU or monitors their behavior there (GDPR, art. 3(2)).
- **Who controls it.** Some laws reach data based on which organization has control of it, wherever the data sits. A provider subject to one country's laws may be required to produce data it controls even when that data is stored somewhere else.

Three related terms get mixed up constantly, so let's separate them:

- **Data residency** is where data is physically stored. It's a fact about your architecture.
- **Data localization** is a legal requirement that data stay in a particular place. It's a rule, and most jurisdictions only impose it in specific situations.
- **Data sovereignty** is the broader question of whose laws apply to data. It depends on location, but also on whose data it is and who controls it.

"The data's in Canada" is a residency statement. It answers part of the sovereignty question. It doesn't automatically answer all of it.

## The networking analogy

### Wi-Fi regulatory domains

Every Wi-Fi radio has to know where it is.

The same 802.11 hardware may use different channels and power levels depending on the country. In the 2.4 GHz band, North American deployments typically use channels 1 through 11, while much of the rest of the world also allows channels 12 and 13. In the 5 GHz band, some channels require dynamic frequency selection (DFS): the radio listens for radar and moves off the channel if it hears any, under rules that vary by region. That's why every enterprise access point has a country code, and why 802.11d exists: so an access point can advertise its regulatory domain and clients can adjust to match.

An access point with the wrong country code might work perfectly. Clients associate, traffic flows, and nobody complains. It's still out of compliance, because the rules it's following belong to somewhere else.

**What this predicts:** jurisdiction comes first, before design. You set the country code before you do the channel plan, because the country code decides which channels exist. At Layer 10, you establish which jurisdictions apply before you design data flows, choose vendors, or argue about controls, because jurisdiction decides which rules exist for you.

### Overlay vs underlay

The second analogy is about the gap between where something seems to be and where it actually is. In an overlay network like VXLAN, a workload can sit in one logical segment while the packets that carry its traffic travel across a physical underlay that spans racks, buildings, or data centers. The logical view says "this VM is on segment 5010." The physical view says "its traffic just crossed three switches and a DCI link."

Data has an overlay and an underlay too. The overlay is the architecture diagram: databases here, backups there, everything in one region. The underlay is everywhere the data actually goes: logs shipped to a monitoring service, support tickets with attachments, analytics feeds, remote administrators connecting from other countries, a sync job someone set up for a migration and never turned off.

**What this predicts:** don't trust the overlay for jurisdiction questions. Map the underlay. Follow the data, not the diagram.

> **Where the analogy breaks:** An access point knows its country code because someone configured it, and a client can read it from the beacon. Data doesn't know where it is. Nothing in a database row says "I'm Canadian" or "I'm about an EU resident." Someone has to know, and keep knowing as the data moves. Also, radio rules are relatively stable and published in one place per country. Jurisdictional rules about data change, overlap, and sometimes conflict, and figuring out which ones apply is a legal question, not a lookup.

## The framework behind it

### Territorial scope: when a law reaches you

Laws have rules about their own reach. The GDPR is the most-discussed example. Under article 3, it applies to:

- organizations established in the EU, for processing in the context of that establishment, wherever the processing actually happens; and
- organizations outside the EU that offer goods or services to people in the EU, or monitor their behavior in the EU.

The European Data Protection Board has published detailed guidance on how it reads these tests (EDPB, Guidelines 3/2018). The practical point for IT people: being outside the EU doesn't settle whether the GDPR applies. Halvorsen Europe B.V., established in the Netherlands, is clearly in. Whether Halvorsen's Canadian operations are in depends on what they do and for whom, which is exactly the kind of question that goes to legal.

Canadian and US laws have their own scope rules, and they work differently. Canada's federal private-sector privacy law, PIPEDA, applies to organizations' commercial activities, while provinces have their own laws for their public sectors, and where a province has a substantially similar private-sector or health law (Quebec, BC, and Alberta, or health laws such as Ontario's PHIPA, among others), that law generally applies instead within the province, though PIPEDA still applies when information crosses a provincial or national border. Ontario's PHIPA, for example, covers personal health information held by health information custodians and the agents acting for them. In the US, HIPAA's rules apply to covered entities (most health plans, health care clearinghouses, and providers that conduct certain transactions electronically) and to their business associates.

Words can have jurisdiction too. In Ontario, someone without a license can't use the title "engineer" in a way that suggests they may practice professional engineering (*Professional Engineers Act*, s. 40(2)(a.1)), and the regulator reads that broadly. Other provinces and countries draw their own lines, some tighter and some looser. This book changed its own subtitle for that reason (Chapter 31).

None of those scope rules is about geography alone. They're about who you are, what you do, and for whom. That's why 10.1 and 10.2 sit next to each other.

### Cross-border transfers

Some laws don't require data to stay put, but they do put conditions on moving it. The GDPR's Chapter V (articles 44 to 50) is the best-known example. Personal data can move from the EU to another country if the European Commission has decided that country's protection is adequate, or if appropriate safeguards are in place, such as standard contractual clauses, or under a limited set of specific situations.

Two things make this a 10.1 issue:

- **Transfers aren't only about storage.** Remote access from another country can count. The EDPB's guidance on the interplay between article 3 and the transfer rules, finalized in 2023, discusses when making data available to an importer in another country is a transfer (EDPB, Guidelines 05/2021). That's the support-log problem from the opening, in legal terms.
- **Transfer mechanisms can change.** In 2020, the Court of Justice of the EU invalidated the EU-US Privacy Shield in the *Schrems II* case, while leaving standard contractual clauses available subject to an assessment of the destination country's laws (CJEU, Case C-311/18). A new framework followed.

> **Regulatory snapshot (as of 2026):**
> - The European Commission adopted an adequacy decision for the **EU-US Data Privacy Framework** in July 2023. It applies to US organizations that self-certify under the framework. In September 2025, the EU General Court dismissed a challenge to it (Case T-553/23, *Latombe v Commission*). An appeal to the Court of Justice (Case C-703/25 P) was pending as of late 2026, and the decision remains in force while it's heard.
> - The Commission's adequacy decision for **Canada** covers organizations subject to PIPEDA (Decision 2002/2/EC). The Commission's first review, published in January 2024, concluded that Canada continues to provide adequate protection for those organizations. A bill to replace PIPEDA's privacy rules (Bill C-36) was introduced in June 2026 and, as of December 2026, was still at second reading in the House of Commons.
>
> Transfer rules are an area where the status really does change. Check with your privacy team before relying on any of this.

Canada's approach is different. PIPEDA doesn't generally prohibit sending personal information outside Canada. Instead, it makes the organization accountable for information it transfers to a third party for processing, and expects it to use contracts or other means to ensure a comparable level of protection (PIPEDA, Sch. 1, principle 4.1.3). The Office of the Privacy Commissioner of Canada has published guidance on cross-border processing that says organizations should be transparent about it (OPC, 2009). Quebec is stricter: since September 2023, its private-sector law requires a privacy impact assessment before personal information leaves Quebec, even for another province.

### Localization rules

True localization requirements, where data legally must stay in a particular place, are narrower than most people think, and they're often specific to certain sectors or to the public sector. In Canada, some provinces have had residency rules for public bodies' personal information, and they haven't all stayed the same: British Columbia, for example, removed most of its public-sector residency requirement in November 2021 and moved the rules for disclosures outside Canada into regulations.

Just as often, a localization requirement comes from a **contract**, not a statute. A hospital, a government department, or a customer requires residency as a condition of doing business. That's still a real requirement, but it's a different row in the rule-source table, with a different exception owner.

### Control and reach

The third trigger, control, is where things get contested. The US CLOUD Act (2018) clarified that providers subject to US jurisdiction can be required to disclose data in their possession, custody, or control regardless of where it's stored, and it created a framework for agreements between the US and other countries on cross-border data requests.

Views on this differ. Some privacy advocates and some regulators outside the US have raised concerns that this kind of reach can conflict with local privacy laws and with residency commitments. Supporters point to the law's mechanisms for challenging requests that conflict with foreign law, and argue that law enforcement needs a workable way to obtain evidence held by global providers. You don't need to settle that debate to do your job. You just need to know that "where is it stored?" and "who can be compelled to produce it?" are different questions, and that the second one depends on who controls the data and their legal obligations.

> **Not legal advice:** Whether any of these laws applies to your organization, whether a particular transfer is permitted, and whether a provider's legal obligations create a risk for your data are questions for your privacy and legal teams.

> **Evidence check (primary texts, E3):** This section relies on primary legal texts and official guidance, which describe the rules but not how every regulator or court will apply them in every case. Where those sources have been challenged or revised, the snapshot says so.

## In the packet

At 10.1, the last step before a Rule enters an organization, it picks up its **Applicability**: whether it applies here at all. It's less a transformation than a gate, the way Layer 1 gates everything above it. If a Rule doesn't apply to this data in this jurisdiction, nothing written above it matters. In header terms, Applicability decides the Rule's **Dst**: which systems, data, and people it's actually addressed to.

The most common cross-layer failure that starts here is a Rule that skips the gate. Nobody checks Applicability, so the org treats a narrow Rule as a broadcast, applies it everywhere to be safe, and writes the broad version into policy. Three hops later, a tech is enforcing a requirement on systems it was never addressed to, and blaming "compliance" for it. Chapter 31 follows a Rule into the org and shows where the scope changes.

## Failure symptoms

| Symptom | What's probably happening |
|---|---|
| "The data's in Canada, so we're fine" | Residency confused with sovereignty. Only one trigger checked. |
| The architecture diagram shows one region, but nobody's mapped logs, backups, support, or analytics | Overlay trusted, underlay unmapped |
| Nobody can say which jurisdictions the org operates in | Country code never set |
| A new office, subsidiary, or customer base is added, and nobody tells privacy | Jurisdiction changed without a review |
| Vendor support or administrators access data from other countries, and nobody's asked whether that matters | Remote access not treated as data movement |
| "Localization is required" with no source | Contract and statute confused, or the rule is a habit |
| A transfer mechanism relied on years ago is assumed to still be valid | Stale route |

## Show commands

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

## Fixes

### What you control

- **Map the underlay.** You're better placed than almost anyone to know where data actually flows. Flow logs, firewall logs, proxy logs, and DNS queries tell you which destinations your systems talk to. A data-flow map built from real traffic is worth more than any diagram.
- **Treat logs and support channels as data stores.** Error logs, debug traces, crash dumps, and ticket attachments are where personal data escapes most often. Redact or minimize at the source where you can.
- **Flag jurisdiction changes.** New region, new vendor, new support model, new remote team: any of those can change 10.1. Add "does this change where data goes or who can access it?" to your change template.

### What to escalate

- **Undocumented data flows.** When you find data going somewhere it shouldn't, raise it with the system owner and privacy right away, with the evidence. Don't quietly block it first, because the flow might be supporting something critical, and privacy may need to assess it as a possible incident.
- **Jurisdiction questions in designs.** If a project adds a country, a region, or a vendor in another country, ask for a privacy review before the design is final, not after go-live.

### Who to bring in

- **Privacy** for any question about whether a flow or access is permitted, and whether a discovery needs incident handling.
- **Legal** for questions about which laws apply, and about providers' legal obligations.
- **Vendor management or procurement** for what vendor contracts say about where data goes and who can access it.

> **Above your pay grade:** If you discover personal data going somewhere it wasn't supposed to go, treat it as a potential incident. Many privacy laws attach notification requirements to breaches, some with tight deadlines. Report it through your incident process and to privacy immediately, in writing. Don't decide on your own whether it "counts."

## Scenario

Back to Marcus and the support logs.

**The wrong first guess:** Marcus's first instinct is to block the traffic. Data is leaving the country, the vendor promised it wouldn't, so cut it off. His second is to email the vendor and Ray Dufresne at Corvid, who brought the vendor in, and accuse them of breaking the contract.

Both instincts skip steps. Blocking the traffic would break the platform's support integration, which the vendor uses to respond to outages, and it would destroy evidence privacy might need. And Marcus doesn't know what the contract says, only what slide six said.

**`show data-location` and `traceroute <dataset>`:** Instead, Marcus spends an afternoon mapping the underlay. Using flow logs and the platform's own configuration, he finds:

- Databases, replicas, and backups: in the Canadian region, as promised.
- Application error logs: automatically attached to support tickets in the vendor's global ticketing system.
- Vendor support staff: able to open a remote session into the application tier during incidents, from any of the three support locations.
- A monitoring integration: sending performance metrics (no personal data) to a third-party monitoring service.

He writes it up as a one-page data-flow map, with the evidence attached.

**`show regulatory-domain`:** Marcus takes the map to Nadia Rahman. Her first question is about the contracts, not the law. She pulls three documents: Halvorsen's agreement with the platform vendor, Kestrel Ridge's agreement with Halvorsen, and the vendor's list of sub-processors.

The vendor's agreement does say data is stored in Canada. It also says support may be provided from the listed locations, and the sub-processor list includes the ticketing system. Kestrel Ridge's agreement with Halvorsen is stricter. It requires that patient information be stored **and accessed** only in Canada unless Kestrel Ridge approves otherwise. Halvorsen signed something stricter with its customer than it got from its vendor.

**The fix:**

- **What Marcus controls:** He has the vendor turn on log redaction for patient identifiers and barcodes before logs reach tickets. The feature already existed. Nobody had turned it on.
- **What gets escalated:** Nadia treats the discovery as a potential privacy incident and runs it through Halvorsen's incident process, including the question of whether Kestrel Ridge needs to be notified under the contract. That decision is hers and legal's, not Marcus's. She also escalates the contract gap to Linda Park: the vendor agreement allows something the customer agreement doesn't.
- **Who they bring in:** Halvorsen's legal counsel reviews the contracts. Procurement opens a conversation with the vendor about Canada-only support for this customer, which the vendor offers as a paid tier. Owen Tremblay at Kestrel Ridge is informed through the channel the contract specifies.

**Verification:** Marcus reruns the capture and confirms ticket attachments no longer contain identifiers. Remote support sessions are routed through a Canada-only support pool once the new tier is in place. The data-flow map goes into the platform's documentation, with an owner and a review date, so the next change gets compared against it.

Slide six wasn't wrong. It just described the overlay.

## Key takeaways

- Jurisdiction comes first. Like setting an access point's country code before the channel plan, it decides which rules exist for you.
- Three things can trigger a jurisdiction: where the data is, whose data it is, and who controls it. "The data's in Canada" only checks the first one.
- Residency, localization, and sovereignty are different. Keep them separate in conversations and documents.
- Trust the underlay, not the overlay. Logs, support access, backups, and integrations are where data actually goes.
- When you find data going somewhere unexpected, gather evidence and escalate to privacy. Don't block it quietly, and don't decide on your own whether it matters.
