"""Generate Appendix C (show commands) from the show-command blocks in the chapters.

Run from the repo root:  python scripts/make_show_commands.py
Collects every fenced code block whose first line starts with a known prompt,
keeps the first occurrence of each command, and groups them by part.

A chapter that names its commands in a sentence instead of printing them keeps the
full blocks in commands/<same filename>.md; those are read as part of the chapter,
after its own text, so the Codex stays complete.
"""
import glob
import os
import re

PROMPTS = ("layer8#", "layer9#", "layer10#", "stack#")
PARTS = [
    ("Part I: The Experiment Begins (the model)", range(1, 7)),
    ("Part II: Strange Signals From Layer 8 (the person)", range(7, 15)),
    ("Part III: It Came From the Org Chart (Layer 9, the organization)", range(15, 23)),
    ("Part IV: The Rules From Outer Space (Layer 10, the environment)", range(23, 31)),
    ("Part V: It Spreads (across the stack)", range(31, 35)),
    ("Part VI: How to Stop It (one method)", range(35, 41)),
]

seen = set()
index = {}  # command line -> chapters where it first appears as a block
by_part = {name: [] for name, _ in PARTS}
for path in sorted(glob.glob("chapters/[0-9][0-9]-*.md")):
    num = int(os.path.basename(path)[:2])
    part = next((name for name, rng in PARTS if num in rng), None)
    if not part:
        continue
    text = open(path, encoding="utf-8").read()
    extra = os.path.join("commands", os.path.basename(path))
    if os.path.exists(extra):
        text += "\n" + open(extra, encoding="utf-8").read()
    title = text.splitlines()[0].lstrip("# ").strip()
    # Pair fences properly: a block opens on its own ``` line (optionally with a language
    # tag) and closes on the next ``` line. Tagged blocks (mermaid) aren't commands.
    for tag, block in re.findall(r"^```([^\n]*)\n(.*?)^```", text, flags=re.S | re.M):
        if tag.strip():
            continue
        lines = block.rstrip("\n").splitlines()
        if not lines or not lines[0].startswith(PROMPTS):
            continue
        # A block can hold several commands followed by shared questions.
        cmds = [l for l in lines if l.startswith(PROMPTS)]
        if any("!" in c for c in cmds):
            continue  # the method-order summary block; skip it
        if '"' in cmds[0] or num == 2:
            continue  # worked-example output or the README sample, not the full command
        key = " ".join(cmds[0].split())  # whole command line: "show ip bgp" and "show ip ospf" are different commands
        block = block.rstrip("\n")
        if key in seen:
            # keep the fullest version, at its first location
            for items in by_part.values():
                for i, (n, ti, b) in enumerate(items):
                    if b.splitlines()[0].split() == block.splitlines()[0].split() and len(block) > len(b):
                        items[i] = (n, ti, block)
            continue
        seen.add(key)
        by_part[part].append((num, title, block))
        for c in cmds:
            index.setdefault(" ".join(c.split()), set()).add(num)

out = ["# Appendix C: The Command Codex", "", "*Show Commands*", "",
       "Every show command in the book, in the order it first appears, grouped by part. "
       "The prompt tells you the layer: `layer8#` for the person, `layer9#` for the organization, "
       "`layer10#` for the environment, and `stack#` for commands that cross layers. "
       "Most of the questions are ones you ask yourself first.", ""]
for name, _ in PARTS:
    items = by_part[name]
    if not items:
        continue
    out.append(f"## {name}")
    out.append("")
    last = None
    for num, title, block in items:
        if num != last:
            out.append(f"### Chapter {num}: {title}")
            out.append("")
            last = num
        out.append("```")
        out.append(block)
        out.append("```")
        out.append("")
out += ["## Index", "",
        "Every command, alphabetically by what follows the prompt, with the chapter where it's explained.", "",
        "| Command | Chapter |", "|---|---|"]
for cmd in sorted(index, key=lambda c: (c.split(" ", 1)[1].lower(), c)):
    # A pipe can't be escaped inside inline code in a pipe table, so close the
    # code span around it: `show ip route `\|` include Null0`.
    shown = " \\| ".join(f"`{part.strip()}`" for part in cmd.split("|"))
    out.append(f"| {shown} | {', '.join(str(n) for n in sorted(index[cmd]))} |")
out.append("")
open("chapters/52-appendix-c-show-commands.md", "w", encoding="utf-8", newline="\n").write("\n".join(out))
print(sum(len(v) for v in by_part.values()), "command blocks")
