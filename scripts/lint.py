"""House-style lint for the combined book.

Checks every chapter for em-dashes, en-dashes, prose double hyphens,
references to the four source books, unknown show-command prompts, and
reports word counts against targets, plus every [VERIFY] flag.
Run from the repo root:  python scripts/lint.py
"""
import glob
import os
import re
import sys

ROOT_FILES = ["outline.md", "style-guide.md", "references.md"]
PROMPTS = {"layer8#", "layer9#", "layer10#", "stack#"}

# Word targets by chapter number (from outline.md). Sublayer chapters default to 3,000.
TARGETS = {1: 2200, 2: 1500, 3: 1100, 4: 3200, 5: 3000, 6: 1900, 7: 2400, 8: 3200, 9: 3200, 10: 3200, 11: 3200, 12: 3200, 13: 3200, 14: 3200,
           15: 2600, 23: 2800, 31: 2800, 32: 2400, 33: 3000, 34: 2800,
           35: 2000, 36: 2200, 37: 2600, 38: 2000, 39: 2400, 40: 2300, 49: 1200}
SUBLAYER_CHAPTERS = set(range(8, 15)) | set(range(16, 23)) | set(range(24, 31))
CASE_CHAPTERS = set(range(41, 49))

SOURCE_REF = re.compile(r"\bBook [1-4]\b|\*Troubleshooting Layer (8|9|10)\*|\*Encapsulation\*|\bthe series\b|earlier books?\b")


def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def target_for(num):
    if num in TARGETS:
        return TARGETS[num]
    if num in SUBLAYER_CHAPTERS:
        return 3000
    if num in CASE_CHAPTERS:
        return 1600
    return None


def main():
    problems = 0
    total = 0
    verify = []
    files = sorted(glob.glob("chapters/*.md")) + sorted(glob.glob("commands/*.md")) + ROOT_FILES
    print(f"{'file':48} {'words':>6} {'target':>6} {'diff':>6}")
    for path in files:
        if not os.path.exists(path):
            continue
        text = open(path, encoding="utf-8").read()
        prose = strip_code(text)
        is_chapter = path.replace("\\", "/").startswith("chapters/")
        for lineno, line in enumerate(text.splitlines(), 1):
            if "—" in line or "–" in line:
                print(f"  DASH  {path}:{lineno}: {line.strip()[:80]}")
                problems += 1
            if "[VERIFY" in line:
                verify.append(f"{path}:{lineno}: {line.strip()[:100]}")
            m = re.match(r"^([A-Za-z][\w-]*#) ", line)
            if is_chapter and m and m.group(1) not in PROMPTS:
                print(f"  PROMPT {path}:{lineno}: {m.group(1)}")
                problems += 1
        if re.search(r"(?<![-!])--(?![->])", prose):
            print(f"  DOUBLE-HYPHEN in prose: {path}")
            problems += 1
        if is_chapter:
            for lineno, line in enumerate(prose.splitlines(), 1):
                if SOURCE_REF.search(line):
                    print(f"  SOURCE-REF {path}: {line.strip()[:90]}")
                    problems += 1
            words = len(prose.split())
            total += words
            stem = os.path.basename(path)[:-3]
            num = int(stem[:2]) if stem[:2].isdigit() else None
            tgt = target_for(num) if num else None
            if tgt:
                diff = (words - tgt) / tgt * 100
                flag = "  OVER" if diff > 15 else ""
                print(f"{stem:48} {words:>6} {tgt:>6} {diff:>5.0f}%{flag}")
            else:
                print(f"{stem:48} {words:>6}")
    print(f"\nTotal chapter words: {total}")
    print(f"\n[VERIFY] flags ({len(verify)}):")
    for v in verify:
        print("  " + v)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
