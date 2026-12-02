# External Reviewer Package

**Book:** *It Came From Beyond the 7th Layer* by Jarnold B. Poppins
**Manuscript version:** v0.11.0 review candidate (branch `editorial/v0.11.0`). Review the PDF or web edition built from this version and quote the version number in your feedback.
**Licence:** CC BY-NC-SA 4.0

Thank you for reviewing. No one has reviewed this book professionally yet. The v0.11.0 audits were AI-assisted editorial passes. They weren't human expert review, and nothing in the book or this package should be read as if they were. Your feedback is the first independent scrutiny the book will get.

## 1. What the book is

A practical book for IT people (network engineers, sysadmins, helpdesk, IT managers) about the human problems that break technical work. It borrows the OSI model and adds three layers above the seven network layers:

- **Layer 8, People:** seven sublayers (8.1 to 8.7) that mirror OSI layers 1 to 7, from physical state (sleep, stress) to application (interests and positions).
- **Layer 9, Organization:** seven sublayers about teams, process, authority, and politics.
- **Layer 10, Regulation:** seven sublayers about law, standards, contracts, and policy.

The method treats a conflict like a network fault: capture before touching, form a hypothesis, test the lowest layer first, trace the path, change one thing, and verify. Each idea is written as a `show` command (`layer8# show ...`). Rules nest inside directives, which nest inside messages, in the same way protocol data units do.

The book is written in a deliberate B-movie style. Please judge whether the style gets in the way of accuracy or usefulness, not whether you would have chosen it.

**What the book doesn't claim:** it isn't a psychological instrument, a legal guide, or a validated assessment. It diagnoses situations, not people. Its evidence callouts say which claims rest on research and which are the author's own heuristics.

## 2. What we are asking each reviewer to look at

| Reviewer | Focus | Suggested chapters |
|---|---|---|
| Senior network engineer | Is every networking statement correct on its own terms? Do analogies break where readers will notice? | 4 to 7, all `show` command blocks, 31 to 40, Appendices C and D |
| Junior network engineer | Is it clear? Could you use the method on Monday? Where did you get lost? | 1 to 7, 35 to 40, Appendices A and E |
| Organizational psychologist | Are research findings described accurately and with the right confidence? Does the book drift into diagnosing people? | 8 to 14, 15 to 22, every "Evidence check" callout |
| HR or labour relations professional | Is the advice safe in unionized and non-unionized Canadian workplaces? Does it send people to HR, a union, or the law when it should? | 8 to 22, 40, cases 41 to 48 |
| Privacy officer | Do capture and documentation practices respect privacy law and good practice (PIPEDA, provincial statutes, PHIPA where relevant)? | 23 to 30, 38, 46, 47, Appendix E |
| Legal professional | Are statutes, regulations, standards, and contracts described as the right kind of instrument, accurately, and with appropriate caveats? | 23 to 30, 46, 47, `references.md`, `REGULATORY_AUDIT.md` |
| IT director | Is this credible to leadership? Are the organizational chapters realistic about authority and politics? Would you hand it to your team? | 15 to 22, 31 to 34, 41 to 48 |
| Technical editor | Consistency, structure, repetition, cross-references, terminology, and accessibility of the PDF, EPUB, and web edition | Whole book; Appendix F (Lexicon) |

You don't need to read the whole book. Read your suggested chapters plus Chapters 1 to 3 for context.

## 3. Questionnaire

Answer what applies to you. Short answers are fine.

1. Which of your suggested chapters did you read?
2. List any statement that is factually wrong in your field. Give the chapter, the quoted text, what is correct, and a source if you have one.
3. List any statement whose confidence is wrong (presented as settled when it's contested, or the reverse).
4. Is anything missing that a reader in your field would need to stay safe or effective? (Please separate "must add" from "nice to have". The book is trying not to grow.)
5. Where could a reader misuse the method, for example to label a colleague or justify an accusation?
6. Rate from 1 (poor) to 5 (excellent), with a sentence on each: accuracy; clarity; practical usefulness; fit of the networking analogy; tone for a professional audience.
7. Would you recommend the book to someone in your field? Why or why not?
8. Anything else.

## 4. Known limitations

- The framework hasn't been validated. A proposed study is in `FIELD_VALIDATION_PROTOCOL.md`; no data exists.
- The sublayer mapping is an author-developed analogy (evidence class E4). It's a way of organizing observations, not a claim about how minds or organizations are structured.
- Regulatory content is a snapshot as of late 2026 and isn't legal advice. See the maintenance register in `REGULATORY_AUDIT.md`.
- Case studies are composites. Names and organizations are fictional.
- The Chapter 1 field note is a placeholder composite.
- The audiobook uses a synthetic voice and may lag the text until it is regenerated.

## 5. Outstanding verification issues

See `../AUDIT_REGISTER.md` for every issue with status "open", "needs author", or "needs legal review", and `../RELEASE_READINESS.md` for the current summary. Reviewers are especially welcome to settle any of these.

## 6. How to report corrections

- **Preferred:** open an issue on the book's GitHub repository using the "Fact check" form. Each chapter's web page links to a pre-filled form.
- **Private feedback** (for example, legal opinions you don't want public): contact the author directly through the channel you were invited by.
- Quote the version (v0.11.0) and the chapter, and paste the exact text you're commenting on.

Your feedback will be credited in the acknowledgements only if you say you'd like that, and under the name you choose. It won't be paraphrased as endorsement.
