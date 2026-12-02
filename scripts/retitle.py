"""B-movie retitle: each chapter H1 becomes a B-movie title, and the old
descriptive title becomes an italic subtitle line under it.

Run once. Safe to re-run: chapters that already have a subtitle line are skipped.
Rule: the monster is always a conflict, config, metric, process, or rule. Never a person.
"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TITLES = {
    "01": "They Live Above Layer 7",
    "02": "Read This Before the Lights Go Out",
    "03": "The Seven Layers You Thought You Knew",
    "04": "It Lurks Above the Stack",
    "05": "The Payload Within",
    "06": "Invasion of the Header Fields",
    "07": "I Was a Teenage Default Config",
    "08": "8.1 Physical: Night of the Living On-Call",
    "09": "8.2 Data Link: Attack of the Broadcast Storm",
    "10": "8.3 Network: Revenge of the Routing Table",
    "11": "8.4 Transport: The Message That Never Arrived",
    "12": "8.5 Session: The Conversation Nobody Dared to Open",
    "13": "8.6 Presentation: The Meaning That Mutated",
    "14": "8.7 Application: The Secret Behind the Request",
    "15": "The Org That Wore a Human Face",
    "16": "9.1 Physical: The Incredible Shrinking Headcount",
    "17": "9.2 Data Link: The Thing in the Handoff",
    "18": "9.3 Network: The Invisible Org Chart",
    "19": "9.4 Transport: Escalation From Beyond",
    "20": "9.5 Session: The Committee That Would Not Decide",
    "21": "9.6 Presentation: Invasion of the Culture Snatchers",
    "22": "9.7 Application: The Metric That Ate the Mission",
    "23": "The Rule From Nowhere",
    "24": "10.1 Physical: The Data That Crossed the Border",
    "25": "10.2 Data Link: Who Goes There?",
    "26": "10.3 Network: They Came From the Regulator",
    "27": "10.4 Transport: The Law That Took Years to Land",
    "28": "10.5 Session: Night of the Living Audit",
    "29": "10.6 Presentation: Same Rule, Different Planet",
    "30": "10.7 Application: What the Rule Was Trying to Save",
    "31": "It Came Down the Stack",
    "32": "The Signal From Below",
    "33": "Vanished in Transit",
    "34": "The Conflict That Grew",
    "35": "Don't Touch It Yet!",
    "36": "Choose Your Weapon",
    "37": "Trace It to Its Lair",
    "38": "Caught on Capture",
    "39": "Make Sure It Stays Dead",
    "40": "Call In the Authorities",
    "41": "Case File: The Ticket That Wouldn't Close",
    "42": "Case File: The Bridge Call That Never Ended",
    "43": "Case File: Showdown at the Change Board",
    "44": "Case File: The Untouchable Vendor",
    "45": "Case File: When Two Networks Collide",
    "46": "Case File: Two Worlds, One Ward",
    "47": "Case File: The Privacy Rule That Attacked the Firewall",
    "48": "Case File: The Grudge That Would Not Die",
    "49": "Return From Beyond the 7th Layer",
    "50": "Appendix A: The Survival Kit",
    "51": "Appendix B: Escape Routes",
    "52": "Appendix C: The Command Codex",
    "53": "Appendix D: The Full Stack, Exposed",
    "54": "Appendix E: The Field Kit",
    "55": "Appendix F: The Lexicon",
}


def subtitle_from(old, new):
    # Strip the "8.3 Network: " or "Appendix A: " or "Case: " prefix the new title already carries.
    old = re.sub(r"^(\d+\.\d \w[\w ]*?: |Appendix [A-F]: |Case: )", "", old)
    if old.startswith("show "):
        return old  # a CLI command keeps its lowercase
    return old[0].upper() + old[1:]


for path in sorted(glob.glob(os.path.join(ROOT, "chapters", "*.md"))):
    key = os.path.basename(path)[:2]
    if key not in TITLES:
        continue
    lines = open(path, encoding="utf-8").read().split("\n")
    if len(lines) > 2 and lines[2].startswith("*") and lines[2].endswith("*"):
        print("skip (already retitled)", key)
        continue
    old = lines[0][2:].strip()
    sub = subtitle_from(old, TITLES[key])
    lines[0] = "# " + TITLES[key]
    lines[1:1] = ["", f"*{sub}*"]
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    print(f"{key}: {TITLES[key]}  /  {sub}")
