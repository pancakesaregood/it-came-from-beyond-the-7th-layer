# Pilot: the Session triple (8.5, 9.5, 10.5)

**Status:** for the author's review. **Gate:** nothing else changes until the author approves how these three read.
Branch `editorial/v0.13.0-reduce-repetition`. Compare with `git diff main -- chapters/12-layer-8-5-session.md` (and 20, 28).

## Words

| Chapter | Before | After | Change |
|---|---:|---:|---:|
| 8.5 Session (first pass, light) | 3,423 | 3,297 | -4% |
| 9.5 Session (second pass) | 3,108 | 2,982 | -4% |
| 10.5 Session (third pass) | 2,679 | 2,530 | -6% |
| **Triple** | **9,210** | **8,809** | **-4%** |

That's well short of the plan's 15 to 20%. This triple turned out to repeat less *content* than expected: its analogies (handshake and modes, half-open and CLOSE_WAIT, TLS certificates) are mostly distinct. What repeated was the **frame** around them, and that's what the pilot removes. See "Decision for the author" below.

## What changed

**In all three**

- **"In the packet" is gone as a heading.** Its content moved to where it reads naturally:
  - 8.5: became a short analogy subsection, *Tunnels* (conversations carrying other conversations).
  - 9.5: the Src fact moved into What lives at this layer; Cache TTL and stale decisions became an analogy subsection, *Decisions are cached*.
  - 10.5: the Criterion and Goodhart's Law moved into *The critique: audit as ritual*. The sentence repeating Chapter 5's "Criterion is a header field, not a step" was dropped.
- **Show commands are named in one sentence** at the end of Failure symptoms, with the question each asks. The full blocks moved to `commands/<chapter>.md`; `scripts/make_show_commands.py` reads them from there, so **Appendix C is byte-for-byte unchanged** (100 blocks).
- **Key takeaways: three bullets, not five.** Merged where two said one thing; dropped where the bullet repeated the last paragraph.
- **No "8.5 is about…" / "That's 9.5." / "10.5 is about…" openers.**

**Teach once, call back**

- 9.5 *Half-open sessions* no longer re-explains the three-way handshake ("Go back to the three-way handshake from 8.5…").
- 10.5 *Session establishment, keepalives, and teardown* (a second teaching of 8.5's lifecycle) is now two sentences, *Keeping the session up*.

**Each pass says what's different**

- 9.5 opens with: in 8.5 the session was one conversation and the hard part was opening it; in an org the session is a decision and the hard part is knowing who can close it.
- 10.5: conversation, then decision, now trust between organizations that can't inspect each other.

**Other cuts**

- 9.5: the *Swap test* box before the scenario repeated the scenario's own swap test. Removed.
- 10.5: the three procurement jurisdiction bullets became one paragraph, Canada first; all citations kept.
- 10.5: the scenario no longer opens "Back to Dana and…".

## Formula counts in these three chapters

| Formula | Before | After |
|---|---:|---:|
| `## In the packet` | 3 | 0 |
| "most common cross-layer failure that starts here" | 3 | 0 |
| "In header terms" | 1 | 0 |
| "N.5 is about" / "That's N.5" | 2 | 0 |
| Printed show-command blocks | 9 | 0 (named in a sentence) |
| Key takeaways bullets | 15 | 9 |

## Checks run

- `scripts/lint.py`: passes.
- `scripts/make_show_commands.py`: Appendix C unchanged.
- Web edition and EPUB build; `scripts/check_output.py` 0 problems across 69 pages; EPUBCheck 0 errors, 0 warnings.
- Not done for the pilot: PDFs, audio re-render, read-along realignment. Those run once the approach is approved.

## Not yet updated

`style-guide.md` and `outline.md` still describe the old template (In the packet, two or three show commands, 3 to 5 takeaways). They'll change once the approach is approved, so the style guide matches the book.

## Decision for the author

1. **Is the frame removal enough?** If the triple reads better, the same treatment across all 21 chapters takes out the formula without touching the substance.
2. **Or should Layers 9 and 10 also go denser-to-lighter?** Getting to the plan's 15 to 20% means trimming the *theory* sections on the second and third passes (for example 9.5's three theory subsections, 10.5's PCI DSS and procurement detail), not just the frame. That's more editorial risk and would change more of what the chapters say.
