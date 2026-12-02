# Plan: Decisions Held in Trust (proposed for v0.12.0)

**Status:** plan only, not started. Branch `editorial/v0.12.0-public-trust`.
**Question that started it (2026-12-02):** does the framework make allowances for decisions made in the public trust or for the public good?
**Short answer today:** partly. The public interest appears as the *purpose behind outside rules* (10.7, Chapter 30), professional ethics sit beside the law, and the org profile has a one-line Sector note (Chapter 15). Three gaps remain.

## Gaps

1. **No beneficiary.** A Rule records who asserts it (Claim) and what harm it prevents (Purpose), but not who it's held for. A decision made on behalf of patients, citizens, or customers looks like any other Directive.
2. **No public-trust view of your own decisions.** The book treats the public interest as something other people's rules carry. It doesn't cover the decisions you or your org make for people who can't see, check, or walk away from them.
3. **No path for public good versus org interest.** The book covers bad faith and pressure to falsify, but not the harder case where doing right by the public costs your org (a breach nobody wants to report, a known safety risk, a false claim a customer relies on). The EU whistleblower directive is in `references.md` but uncited (RB-027).

## Constraints

- No new layer, sublayer, or header field. The 8/9/10 architecture and 21 sublayers stay fixed.
- Voice, cast, and Halvorsen timeline unchanged. No new case chapter.
- Budget: about 700 to 900 words net, offset where possible. Minor version (new material), so v0.12.0.
- Legal content cited, dated, and marked not legal advice. Whistleblower protection varies widely; the text points to channels, it doesn't promise protection.

## Changes

| # | Where | Change | Est. words |
|---|---|---|---:|
| 1 | Ch 5 table (10.7 row), Appendix D, style guide header list | Purpose becomes "the harm to prevent, and who it's held for." Same field, second half. | +10 |
| 2 | Ch 30, `show intent <rule>` block | Replace "Who is it protecting?" with "Who is it held for, and could they see or check what we do with it?" Codex regenerates. | +8 |
| 3 | Ch 30, new subsection after "Professional ethics": **Decisions held in trust** | Some decisions are made for people who can't see, challenge, or leave them: patient records, public money, entrusted data, admin keys to shared systems. That's where the public interest stops being a reason behind someone else's rule and becomes part of your own decision. A stricter test than Chapter 40's transparency test: *would the people this is held for accept it if they could see it, and would the record let them?* Evidence class E4 (the book's synthesis), with E3 for fiduciary and public-trust practice. | +250 |
| 4 | Ch 30 scenario (`show intent`, Nadia) | One sentence: the people the rule is held for are patients, who will never see the analytics feed and can't object to it, so the design has to be one they'd accept if they could. | +35 |
| 5 | Ch 15, Sector paragraph | Public bodies decide in the public trust: access-to-information laws, auditors general, open procurement, and public comment let the people they serve look. Much of their slowness is that accountability, not a defect. | +45 |
| 6 | Ch 40, new subsection after "Absorb, escalate, or exit": **When the public interest and your org's part ways** | Keep the method's order (check your own hop: is it the public's interest or your preference?; raise it with the owner, in writing, with evidence; formal channels). Then: many jurisdictions protect reports made in the public interest, usually internal channels first and regulators where those fail. Cite Directive (EU) 2019/1937 (breaches of EU law in areas including data protection, network security, and public procurement) and Canada's *Public Servants Disclosure Protection Act* (S.C. 2005, c. 46, federal public sector). Not-legal-advice box: get independent advice before going outside. | +250 |
| 7 | Ch 2 or Ch 35 | Optionally add a sixth hypothesis to the Chapter 35 list ("This is right for us and wrong for the people we serve."), tested like the incentive one. Decide during drafting. | +25 |
| 8 | Glossary, Appendix A | "Held in trust" entry; one line in the cheat sheet's "Before anything else" box pointing to Ch 40's new section. | +50 |
| 9 | `references.md` | Cite 2019/1937 in Ch 40 text (closes part of RB-027); add PSDPA. Verify both on primary sources (EUR-Lex via browser; Justice Laws). | n/a |

Total about +670, before offsets. Offsets: tighten Ch 30's "Why societies regulate" and Ch 40's auditor section by about 150 words.

## Sequence and gates

1. Verify the legal sources first (2019/1937 art. 2 scope; PSDPA scope and current title) and log them in `notes/reference-check-log.md`.
2. Draft changes 1 to 6, then 7 and 8.
3. Regenerate Appendix C; lint, tells, build, EPUBCheck, `check_output.py`; inspect the changed PDF pages.
4. Independent review pass focused on: overclaiming legal protection, tone (no moralizing), and whether the trust test duplicates the transparency test.
5. Add the legal points to the reviewer package's legal list (employment counsel on whistleblower channels in Ontario and Canada).
6. CHANGELOG 0.12.0, VERSION, release only on the author's say-so.

## Open questions for the author

- Name: "held in trust" or "beneficiary"? (The plan uses "held in trust" in prose and keeps the header field name Purpose.)
- Should a public-sector voice appear in a scenario (Kestrel Ridge's side of a decision), or stay in exposition only?
- Is the optional sixth hypothesis (change 7) worth its words?

## Outcome (2026-12-02)

Drafted as planned, with "held in trust" for decisions and "who it protects" in the Purpose definition (the review found "who it's held for" ambiguous). A public-sector voice stays in exposition; the sixth hypothesis is in. Legal sources read directly: Directive (EU) 2019/1937 arts. 2, 6 (EUR-Lex); PSDPA ss. 8, 12, 13, 19.1 (Justice Laws); PHIPA s. 70 (e-Laws). An AI-assisted review pass (`review-pass.md`, 24 findings: 5 S2, 12 S3, 7 S4) was addressed in full, including overclaims about the directive's reach, the PSDPA's federal-only scope, the 60-day reprisal deadline, and trims that had lost meaning. Net +916 words against v0.11.0; Chapter 40 is 26% over its target. Author accepted the length on 2026-12-02. Lint, EPUBCheck (0/0/0), and the web output check (0 problems) pass. Not merged, pushed, or released.
