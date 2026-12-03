# Appendix F: The Lexicon

*Glossary*

Terms from the whole book, with the chapter where each one is covered. Psychology, organizational, and legal terms are explained for network people. Legal terms are simplified for orientation and aren't legal definitions.

## The model

**Layer 8, Layer 9, Layer 10.** The person, the organization, and the environment above the organization. Each has seven sublayers that mirror OSI (Ch. 4).

**Sublayer.** One of the seven divisions of a layer, numbered x.1 to x.7 (Ch. 4, Appendix D).

**Device profile.** A person's personality defaults, which shape every Layer 8 sublayer. Based on the Big Five (Ch. 7).

**Org profile.** An organization's defaults: sector, size, funding, lifecycle, structure (Ch. 15).

**Rule-source table.** A classification of any rule by its source (statute, regulation, guidance, contract, standard, internal policy, procedure, habit), which decides who can change it (Ch. 23).

**Layer hypothesis.** A testable guess about which layer a fault lives at, replacing a judgment about someone's character. Keep two or three alive, with a confidence and a result that would prove each wrong (Ch. 35).

**Swap test.** If you swapped the people and the conflict would carry on, it isn't a Layer 8 problem (Ch. 15).

**PDU.** The unit a layer handles. Above OSI: the Rule, the Directive, and the Message (Ch. 5).

**Rule.** Layer 10's PDU: a requirement from outside the org, as it applies to the org. The innermost payload (Ch. 5).

**Directive.** Layer 9's PDU: a policy, decision, process, or priority, as it reaches a team or person (Ch. 5).

**Message.** Layer 8's PDU: what one person says or does to another. The only PDU that touches the wire between people (Ch. 5).

**Sublayer data types.** The shape of a PDU at each sublayer, from Purpose (10.7) down to Signal (8.1) (Ch. 5, Appendix D).

**Reading family.** Reading (8.6), House reading (9.6), and Prevailing reading (10.6): the same decoding job at three scales (Ch. 5).

**Allocation.** The people, time, and budget actually committed to a Directive (9.1). A Directive without one looks perfect and does nothing (Ch. 31).

## Header fields

**Src, Dst.** Who a PDU is really from, and who really has to act on it (Ch. 6).

**Via.** Every hop a PDU passed through, original source first. Modeled on X-Forwarded-For (Ch. 6).

**Type.** What kind of thing a PDU is, which tells the receiver how to parse it. Modeled on EtherType (Ch. 6).

**DSCP.** A PDU's stated priority, always distinguished from its resourced priority (Ch. 6, 34).

**Hop limit.** How many times a PDU has been retold. A real hop limit counts down to zero; this one counts up (Ch. 33).

**Seq and Trace ID.** The order a Directive's parts arrived in, and the identifier that ties a ticket back to the Rule behind it (Ch. 19, 33).

**Cache TTL.** How long receivers keep acting on a PDU (Ch. 20, 34).

**Flags.** URG and DF (real), CONF and POL (invented for this book) (Ch. 19).

**Checksum.** Whether what arrived matches what was meant. Hop-by-hop checks don't prove end-to-end fidelity (Ch. 6, 11).

## Psychology and conflict terms

**Active listening.** Listening to grasp the speaker's full meaning, including feelings, and showing what you understood. The ACKs of conversation (Ch. 11).

**Affect labeling.** Putting a specific name on a feeling, which tends to reduce its intensity (Ch. 9).

**Attachment tendencies.** Broad patterns in how people handle closeness and distance: secure, anxious, avoidant. A lens for mismatched check-in needs, never a label (Ch. 10).

**BATNA.** Best alternative to a negotiated agreement: what you'll do if this negotiation fails (Ch. 14).

**Big Five.** The best-supported model of personality: Openness, Conscientiousness, Extraversion, Agreeableness, and Neuroticism (Ch. 7).

**Bid.** An attempt to connect, which the other person can turn toward or away from (Gottman's term), and the 8.3 data type (Ch. 5, 10).

**Burnout.** Chronic workplace stress that hasn't been managed, marked by exhaustion, cynicism, and reduced effectiveness. Thermal throttling (Ch. 8).

**Confirmation bias.** Noticing and remembering the evidence that fits what you already believe. A capture filter (Ch. 38).

**Curse of knowledge.** Difficulty imagining not knowing something you know. Why experts are often poor explainers (Ch. 11).

**Flooding.** Physiological arousal high enough that someone can't take in what's being said. A broadcast storm (Ch. 9).

**Fundamental attribution error.** Explaining other people's behavior by their character while underweighting their situation (Ch. 13).

**Interests and positions.** Why someone wants something, and what they say they want (Ch. 14).

**Ladder of inference.** How fast people climb from observed data to conclusions and beliefs (Ch. 38).

**Naive realism.** Believing you see the world as it is, so people who disagree must be wrong. Treating your decoder as the reference implementation (Ch. 13).

**Reappraisal and suppression.** Changing how you interpret a situation, versus hiding a feeling while it runs underneath (`clear counters`) (Ch. 9).

**Self-Determination Theory.** Three basic needs at work: autonomy, competence, and relatedness (Ch. 14).

**Task and relationship conflict.** Disagreement about the work, versus personal friction. Keep them on separate VLANs (Ch. 12).

**Thomas-Kilmann modes.** Competing, collaborating, compromising, avoiding, and accommodating. Each is right in some situations (Ch. 12).

**Trust.** A willingness to depend on someone, built on ability, benevolence, and integrity (Ch. 10).

## Organizational terms

**Conway's Law.** Organizations design systems that mirror their communication structures, and they fight along the same seams (Ch. 17).

**Decision rights.** Who actually has the final say on a kind of decision (Ch. 20).

**Goodhart's Law.** When a measure becomes a target, it stops being a good measure (Ch. 22).

**Informal network.** The advice, trust, and communication networks behind the org chart (Ch. 18, 37).

**Organizational silence.** A collective pattern of holding back concerns people believe won't be acted on (Ch. 32).

**Psychological safety.** A shared belief that a team is safe for interpersonal risk-taking, like admitting a mistake (Ch. 21).

**RACI.** Responsible, accountable, consulted, informed: a way to write down who plays which role in a decision (Ch. 20).

**Transition.** The internal process people go through after an org change, which takes far longer than the change itself (Ch. 39).

**Westrum types.** Pathological, bureaucratic, and generative cultures, defined by what happens to the messenger (Ch. 21).

## Rules and assurance terms

**Certification and attestation.** A third party certifying conformance to a standard (ISO/IEC 27001), versus an auditor's reported opinion on controls (SOC 2) (Ch. 23, 28).

**Compensating control.** An alternative control that meets a requirement's intent when the stated control isn't feasible (Ch. 39).

**Controller and processor; custodian and agent; covered entity and business associate.** Similar, not equivalent, legal role pairs under the GDPR, Ontario's PHIPA, and HIPAA (Ch. 25).

**Data residency, sovereignty, localization.** Where data is stored; whose laws apply to it; a legal requirement that it stay in a place (Ch. 24).

**EU regulation and EU directive.** A regulation applies directly in every member state. A directive sets a result that each member state reaches through its own national law (Ch. 23, 27).

**Exception.** Formal acceptance that a requirement isn't met, with an owner, the authority to accept the risk, and an expiry (Ch. 39).

**Held in trust.** A decision made for people who can't see, check, or walk away from it. Start by asking whether they'd accept it if they could see it, then whether you could justify it, whether it's proportionate, and who independently checks you (Ch. 30).

**Three Lines Model.** The people who own and operate controls, the people who advise and oversee, and independent assurance (Ch. 40).

**Two clocks.** When a rule takes effect, and when your org actually changes (Ch. 27).

**Upstream provider.** Your compliance, privacy, legal, and security teams: how you learn Layer 10's routes (Ch. 23).

## Crossing layers

**Capture.** A walkthrough of one PDU across layers, written like a Wireshark trace. Inside a capture, a **frame** is a numbered event, the one exception to the rule that human data is never called a frame (Ch. 38).

**Ceremonial header.** A step that exists to look right to outsiders, loosely coupled to the real work (Ch. 31).

**Decapsulation.** Stripping headers on the receiving side, outermost first, to reach the payload and its purpose (Ch. 36).

**Encapsulation.** Wrapping a PDU in headers on the way down the stack (Ch. 31).

**End-to-end argument.** Some functions, like checking that data arrived intact, can only be done correctly at the endpoints (Ch. 6, 49).

**Negative cache entry.** A cached failure that outlives the fix: a grudge, or a policy written after one bad incident (Ch. 34).

**PAT at a layer boundary.** Many real sources hidden behind one shared address, like "leadership" or "compliance" (Ch. 33).

**Path MTU and PMTUD black hole.** The smallest capacity on the path, usually one person; and a change too big to land whose "too big" signal never gets back (Ch. 33).

**Punt, telemetry, route advertisement.** The three upstream mechanisms: an individual signal sent up, aggregated metrics, and an org signaling Layer 10 (Ch. 32).

**Re-marking.** Changing a PDU's priority at a trust boundary (Ch. 34).

**Tunnel.** A conflict carried inside another conflict (Ch. 34).

## Networking terms, and what they mean here

**Administrative distance.** Which source a router trusts most. Here: what you saw versus what you heard (8.3), which authority wins (9.3), and which rule source outranks which (Ch. 23).

**Broadcast storm.** A loop that floods until the segment fails. Flooding in one person (Ch. 9), or a storm that crosses layers (Ch. 34).

**copy run start.** Saving the running config. Writing down what you agreed (Ch. 39, 49).

**Cut-through vs store-and-forward.** Replying before or after you've taken in the whole message (Ch. 9).

**Duplex mismatch.** Two people talking at once (Ch. 11).

**Err-disabled.** A port that shut itself down to protect the network. Freeze (Ch. 9).

**FIN vs RST.** Ending a conversation with a summary, or walking out (Ch. 12).

**Floating static route.** A backup route that only takes over when the dynamic routes fail. The org chart, in many orgs (Ch. 18).

**Hello and dead timers.** Mismatched check-in needs (Ch. 10).

**Null0 route.** A black hole where requests go in and nothing comes out. Not the same as a null value, where nothing was sent and the receiver invents a payload (Ch. 6, 18).

**Polling vs traps.** Asking repeatedly for status, versus being sent updates when something changes (Ch. 42).

**Regulatory domain.** The rules a radio follows in a given country. Jurisdiction (Ch. 24).

**Route flap dampening.** Suppressing a route that keeps going up and down until it's stable. How trust works after inconsistency (Ch. 10).

**TAC case.** Escalating to people with tools and authority you don't have (Ch. 2, 40).

**Thermal throttling.** A device slowing itself to survive running hot. Burnout (Ch. 8).

**UDP vs TCP.** Fire and forget, versus confirmed delivery. "I posted it in the channel" versus an acknowledgment (Ch. 11).

**XY problem.** Asking about an attempted solution instead of the actual goal. Positions versus interests (Ch. 14).
