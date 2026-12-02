"""Scan chapters for phrasing that reads as machine-written.

Prose only: code blocks, headings, tables, and quoted speech are skipped.
Run: python scripts/tells.py [--show PATTERN_NAME]
"""
import glob
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PATTERNS = {
    # vocabulary
    "delve": r"\bdelv(e|es|ing)\b",
    "tapestry/testament/realm": r"\b(tapestry|testament to|realm of|in the realm)\b",
    "landscape (figurative)": r"\b(the|today's|regulatory|threat|compliance) landscape\b",
    "navigate (figurative)": r"\bnavigat(e|es|ing) (the|a|this|these|those|complex|difficult|tricky)\b",
    "crucial/pivotal/paramount": r"\b(crucial|pivotal|paramount)\b",
    "foster/underscore": r"\b(foster(s|ing)?|underscor(e|es|ing))\b",
    "seamless/robust": r"\b(seamless(ly)?|robust)\b",
    "nuanced/multifaceted/intricate": r"\b(nuanced|multifaceted|intricate)\b",
    "myriad/plethora": r"\b(myriad|plethora)\b",
    "moreover/furthermore/additionally": r"\b(Moreover|Furthermore|Additionally),",
    "notably/importantly": r"\b(Notably|Importantly|Crucially),",
    "ultimately": r"\b[Uu]ltimately\b",
    "it's worth noting": r"\b(it's|it is) (worth noting|important to note|worth remembering)\b",
    "at its core / at the end of the day": r"\b(at its core|at the end of the day|when all is said and done)\b",
    "game-changer/elevate/unlock": r"\b(game[- ]changer|elevat(e|es|ing)|unlock(s|ing)?)\b",
    # constructions
    "not just X, but Y": r"\bnot (just|only|merely) [^.;]{1,60}?,? but (also )?",
    "isn't X. It's Y.": r"\b(isn't|is not|wasn't|aren't) [^.]{1,60}\. (It's|It is|It was|They're|That's) ",
    "question-answer fragment": r"(^|\. )(The|And the|So the) [a-z]+( [a-z]+)?\? [A-Z]",
    "here's the thing/why": r"\b[Hh]ere's (the thing|why|the kicker|the catch|the twist)\b",
    "the truth is / the reality is": r"\b[Tt]he (truth|reality|key|real question) is\b",
    "let's dive/unpack": r"\b[Ll]et's (dive|unpack|break (it|this) down|explore)\b",
    "and that's okay": r"\b[Aa]nd that's (okay|ok|fine|normal)\.",
    "spoiler:": r"\b[Ss]poiler( alert)?:",
    "rule of three adjectives": r"\b(\w+ly )?\w+, \w+, and \w+ly\b",
    "simply/just (intensifier)": r"\b(simply|truly|genuinely|incredibly|deeply)\b",
}


def prose_lines(text):
    in_code = False
    for n, line in enumerate(text.split("\n"), 1):
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.startswith(("#", "|", "<!--")) or not line.strip():
            continue
        # drop quoted speech so characters can talk however they talk
        line = re.sub(r"“[^”]*”|\"[^\"]*\"", "\"\"", line)
        yield n, line


def main():
    show = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--show" else None
    totals, hits = Counter(), defaultdict(list)
    words = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "chapters", "[0-4][0-9]-*.md"))):
        name = os.path.basename(path)
        text = open(path, encoding="utf-8").read()
        for n, line in prose_lines(text):
            words += len(line.split())
            for key, pat in PATTERNS.items():
                for m in re.finditer(pat, line):
                    totals[key] += 1
                    s = max(0, m.start() - 50)
                    hits[key].append(f"{name}:{n}: ...{line[s:m.end() + 50]}...")
    print(f"prose words scanned: {words}")
    for key, count in totals.most_common():
        print(f"{count:5d}  {key}  (per 10k words: {count * 10000 / words:.1f})")
    if show:
        for h in hits.get(show, []):
            print(h)


if __name__ == "__main__":
    main()
