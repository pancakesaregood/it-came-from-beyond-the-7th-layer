"""Turn the chapters into a narration script for the audiobook.

Output: build/audio/script/NN.json (segments for the renderer) and NN.txt (for
reading and proofing). Run: python scripts/audiobook/prep.py [--only 10]

What changes for the ear:
  * Chapter openings are announced: "Chapter Ten. Eight point three, Network: ..."
  * Callouts get a spoken cue ("Where the analogy breaks.").
  * Tables are read row by row as "header: value" sentences.
  * Show-command blocks: the command, then its questions.
  * Capture frames: each field read as a short spoken line.
  * Diagrams are read from their alt text.
  * Author-year and legal citations are dropped; the ebook keeps them.
  * Numbers, sublayers, and acronyms are respelled for the voice.
Appendices and references are left out of the audio; the closing credits
point listeners to the ebook for them.
"""
import argparse
import glob
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "build", "audio", "script")

# Reuse the build's part titles and diagram alt text so the audio matches the book.
spec = importlib.util.spec_from_file_location("build", os.path.join(ROOT, "scripts", "build.py"))
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7}


def words(n):
    if n < 20:
        return ONES[n]
    t, o = divmod(n, 10)
    return TENS[t] + ("-" + ONES[o] if o else "")


# ---------------------------------------------------------------- pronunciation

# Said as a word (respelled where the voice needs help).
SAY = {
    "RACI": "racy", "BATNA": "bat-nuh", "HIPAA": "hippa", "PHIPA": "fippa", "PIPEDA": "pip-eeda",
    "CAB": "cab", "ARP": "arp", "MAC": "mac", "SOC": "sock", "NOC": "knock", "NIST": "nist",
    "ACK": "ack", "ACKs": "acks", "FIN": "fin", "LAN": "lan", "WAN": "wan", "VLAN": "V-lan", "VLANs": "V-lans",
    "CISO": "see-so", "SaaS": "sass", "IaaS": "eye-as", "PaaS": "pass", "ISO": "eye-so", "NAT": "nat",
    "CONF": "conf", "POL": "pol", "URG": "urg", "DISC": "disc", "MBTI": "M B T I", "EPUB": "e-pub",
    "OSPF": "O S P F", "NIS2": "N I S 2", "SOC 2": "sock 2", "PCI DSS": "P C I D S S", "QoS": "Q o S",
    "IPv4": "I P v4", "IPv6": "I P v6", "PMTUD": "path M T U discovery", "TFEU": "T F E U",
    "GHz": "gigahertz", "ITIL": "eye-till", "SYN": "sin", "SYN-ACK": "sin-ack", "RFCs": "R F Cs", "PDUs": "P D Us", "ACLs": "A C Ls", "APs": "A Ps",
    "SLAs": "S L As", "KPIs": "K P Is", "CVEs": "C V Es", "DNS": "D N S", "SMS": "S M S",
}
# All-caps tokens that should still be read as normal words.
KEEP = {"I", "A", "OK", "AM", "PM", "EF", "AF", "UTC", "DO", "NOT", "MUST", "SHOULD", "MAY", "SHALL", "NO", "ALL"}


def acronyms(text):
    for k, v in sorted(SAY.items(), key=lambda kv: -len(kv[0])):
        text = re.sub(rf"(?<![\w-]){re.escape(k)}(?![\w-])", v, text)
    text = re.sub(r"\bIT\b", "I T", text)
    text = re.sub(r"\bUS\b", "U S", text)

    def spell(m):
        w = m.group(0)
        if w in KEEP:
            return w
        return " ".join(w)
    # 2 to 5 capital letters (optionally with digits after) read letter by letter
    return re.sub(r"(?<![\w-])[A-Z]{2,5}(?=\d|\b)(?![a-z])", spell, text)


def numbers(text):
    # sublayers: "8.3" -> "eight point three", "x.1 to x.7" handled too
    text = re.sub(r"\b(8|9|10)\.([1-7])\b", lambda m: f"{words(int(m.group(1)))} point {words(int(m.group(2)))}", text)
    text = re.sub(r"\bx\.([1-7])\b", lambda m: f"x point {words(int(m.group(1)))}", text)
    text = re.sub(r"\b802\.11(\w*)\b", lambda m: "eight oh two dot eleven" + (" " + " ".join(m.group(1)) if m.group(1) else ""), text)
    text = re.sub(r"(\d)\.(\d) (gigahertz|GHz)", r"\1 point \2 \3", text)
    text = re.sub(r"§\s*", "section ", text)
    return text


ABBR = [
    (r"\be\.g\.,?", "for example,"), (r"\bi\.e\.,?", "that is,"), (r"\betc\.", "and so on."),
    (r"\bvs\.?(?=\s)", "versus"), (r"\bCh\. ", "Chapter "), (r"\bapprox\.", "about"),
    (r"(\w)/(\w)", r"\1 or \2"), (r" -> ", " to "), (r" <- ", " from "), (r"->", " to "), (r"<-", " from "),
    (r"\s*&\s*", " and "), (r"\bSrc\b", "Source"), (r"\bDst\b", "Destination"), (r"\bsched\. ", "schedule "), (r"\.\.\.", "..."),
]

CITATION = re.compile(
    r"\s?\((?:[^()]*?(?:\b(?:1[89]\d\d|20\d\d)[a-z]?\b|\bn\.d\.)[^()]*|[^()]*?(?:\bart(?:s)?\.|§|C\.F\.R\.|U\.S\.C\.|\bSch\.|\bs\. \d|RFC \d+|\bprinciple \d)[^()]*)\)")


def inline(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)(\{[^}]*\})?", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = CITATION.sub("", text)
    text = re.sub(r"\s?\[VERIFY[^\]]*\]", "", text)
    text = re.sub(r"\b(layer8|layer9|layer10|stack)#", lambda m: m.group(1).replace("layer", "layer ") + " prompt", text)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = re.sub(r"(?<!\w)_([^_]+)_(?!\w)", r"\1", text)
    text = text.replace("\\", "")
    for pat, rep in ABBR:
        text = re.sub(pat, rep, text)
    text = numbers(text)
    text = acronyms(text)
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r"\(\s*\)", "", text)
    text = re.sub(r"\s{2,}", " ", text).strip()
    return text


def sentence(text):
    text = text.strip()
    if text[:1].islower():
        text = text[0].upper() + text[1:]
    if text and text[-1] not in ".!?:”\"'":
        text += "."
    return text


# ---------------------------------------------------------------- block handlers

FIELDS = {"Src": "Source", "Dst": "Destination", "Via": "Via", "Type": "Type", "DSCP": "D S C P",
          "Hop limit": "Hop limit", "Flags": "Flags", "Cache TTL": "Cache T T L", "Checksum": "Checksum",
          "Payload": "Payload", "Seq": "Sequence", "Trace ID": "Trace I D"}


def code_block(lang, body, alt):
    lines = body.rstrip("\n").split("\n")
    first = lines[0].strip() if lines else ""
    if lang == "mermaid":
        return [("para", sentence(inline("Diagram. " + alt)))] if alt else []
    if re.match(r"^[a-z0-9]+# ", first):
        out = []
        for ln in lines:
            ln = ln.strip()
            m = re.match(r"^([a-z0-9]+)# (.*)$", ln)
            if m:
                prompt = m.group(1).replace("layer", "layer ")
                out.append(("cmd", sentence(inline(f"At the {prompt} prompt: {m.group(2)}"))))
            elif ln.startswith("!"):
                out.append(("cmdline", sentence(inline(ln.lstrip("! ").strip()))))
        return out
    if first.startswith("+--") or set(first) <= set("+-|= "):
        return [("para", "The header layout is drawn as a diagram in the ebook.")]
    # capture frames and header listings: "Key: value" lines, continuation lines appended
    out, cur = [], None
    for ln in lines:
        if not ln.strip():
            continue
        m = re.match(r"^\s{0,6}([A-Z][A-Za-z ]{1,12}):\s*(.*)$", ln)
        if m and m.group(1).strip() in FIELDS:
            if cur:
                out.append(cur)
            cur = f"{FIELDS[m.group(1).strip()]}: {m.group(2).strip()}"
        elif cur and ln.startswith(" "):
            cur += " " + ln.strip()
        else:
            if cur:
                out.append(cur)
                cur = None
            out.append(ln.strip())
    if cur:
        out.append(cur)
    clean = []
    for s in out:
        s = s.replace("[", "").replace("]", "")
        clean.append(("cmdline", sentence(inline(s))))
    return clean


def table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    header, body = cells[0], [r for r in cells[2:]]
    out = []
    for r in body:
        parts = []
        for h, v in zip(header, r):
            v = inline(v)
            if not v:
                continue
            h = inline(h)
            parts.append(f"{h}: {v}" if h else v)
        if parts:
            out.append(("para", sentence("; ".join(parts))))
    return out


def chapter_intro(num, title, subtitle):
    title = inline(title)
    sub = inline(subtitle) if subtitle else ""
    if num >= 50:
        return [("title", sentence(title))] + ([("subtitle", sentence(sub))] if sub else [])
    segs = [("title", f"Chapter {words(num)}."), ("title", sentence(title))]
    if sub:
        segs.append(("subtitle", sentence(sub)))
    return segs


def convert(path):
    name = os.path.basename(path)
    num = int(name[:2])
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"<!--.*?-->\n?", "", text, flags=re.S)
    lines = text.split("\n")
    segs = []
    # Part divider first, if this chapter opens a part
    if name[:2] in build.PARTS:
        ptitle, blurb = build.PARTS[name[:2]]
        m = re.match(r"Part (\w+): (.*)", ptitle)
        if m and m.group(1) in ROMAN:
            segs.append(("part", f"Part {words(ROMAN[m.group(1)])}. {inline(m.group(2))}."))
        else:
            segs.append(("part", sentence(inline(ptitle))))
        segs.append(("subtitle", sentence(inline(blurb))))
    title = lines[0][2:].strip()
    i = 1
    subtitle = None
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and re.match(r"^\*[^*].*\*$", lines[i].strip()):
        subtitle = lines[i].strip()[1:-1]
        i += 1
    segs += chapter_intro(num, title, subtitle)
    mermaid_n = 0
    para = []

    def flush():
        if para:
            t = inline(" ".join(para))
            if t:
                segs.append(("para", sentence(t)))
            para.clear()

    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("```"):
            flush()
            lang = s[3:].strip()
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            body = "\n".join(lines[i + 1:j])
            alt = ""
            if lang == "mermaid":
                mermaid_n += 1
                alt = build.DIAGRAM_ALT.get(f"{name[:-3]}-diagram-{mermaid_n}", "")
            segs += code_block(lang, re.sub(r"^%%.*\n", "", body), alt)
            i = j + 1
            continue
        if s.startswith("|"):
            flush()
            j = i
            while j < len(lines) and lines[j].strip().startswith("|"):
                j += 1
            segs += table(lines[i:j])
            i = j
            continue
        if s.startswith("#"):
            flush()
            segs.append(("heading", sentence(inline(s.lstrip("#").strip()))))
        elif s.startswith(">"):
            flush()
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip().lstrip(">").strip())
                i += 1
            body = " ".join(q for q in quote if q)
            m = re.match(r"^\*\*([^*]+?):?\*\*:?\s*(.*)$", body)
            if m:
                segs.append(("cue", sentence(inline(m.group(1)))))
                body = m.group(2)
            # lists inside callouts: "- item" joined as sentences
            body = re.sub(r"\s-\s", ". ", body)
            if inline(body):
                segs.append(("para", sentence(inline(body))))
            continue
        elif re.match(r"^\s*([-*]|\d+\.)\s", ln):
            flush()
            item = re.sub(r"^\s*([-*]|\d+\.)\s+(\[[ x]\]\s*)?", "", ln)
            j = i + 1
            while j < len(lines) and lines[j].startswith("  ") and lines[j].strip() and not re.match(r"^\s*([-*]|\d+\.)\s", lines[j]):
                item += " " + lines[j].strip()
                j += 1
            t = inline(item)
            if t:
                segs.append(("item", sentence(t)))
            i = j
            continue
        elif not s or s == "---":
            flush()
        else:
            para.append(s)
        i += 1
    flush()
    return [(k, t) for k, t in segs if t and t != "."]


def credits():
    meta = open(os.path.join(ROOT, "metadata.yaml"), encoding="utf-8").read()
    author = re.search(r'^author:\s*"?(.*?)"?\s*$', meta, re.M).group(1)
    opening = [
        ("title", "It Came From Beyond the Seventh Layer."),
        ("subtitle", "A Field Guide to People, Politics, and Policy for Network and IT Pros."),
        ("para", f"Written by {author}."),
        ("para", "Narrated by a synthetic voice."),
        ("para", "The packets were fine. The people were not."),
    ]
    closing = [
        ("title", "The End?"),
        ("para", "You've been listening to It Came From Beyond the Seventh Layer: A Field Guide to People, Politics, and Policy for Network and IT Pros."),
        ("para", f"Written by {author}. Narrated by a synthetic voice."),
        ("para", "The cheat sheet, flowcharts, show commands, full stack table, capture worksheet, glossary, and references "
                 "are in the ebook and print editions."),
        ("para", f"Copyright 2026 {author}. This audiobook is free, under the Creative Commons Attribution, NonCommercial, ShareAlike 4.0 license. Share it, but please don't sell it."),
    ]
    return opening, closing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", type=int, help="convert one chapter number")
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    files = sorted(glob.glob(os.path.join(ROOT, "chapters", "[0-4][0-9]-*.md")))
    jobs = []
    opening, closing = credits()
    if not args.only:
        jobs.append(("00-opening-credits", opening))
    for p in files:
        num = int(os.path.basename(p)[:2])
        if args.only and num != args.only:
            continue
        jobs.append((os.path.basename(p)[:-3], convert(p)))
    if not args.only:
        jobs.append(("99-closing-credits", closing))
    total = 0
    for stem, segs in jobs:
        with open(os.path.join(OUT, stem + ".json"), "w", encoding="utf-8") as fh:
            json.dump(segs, fh, ensure_ascii=False, indent=0)
        with open(os.path.join(OUT, stem + ".txt"), "w", encoding="utf-8") as fh:
            for k, t in segs:
                fh.write(f"[{k}] {t}\n\n")
        n = sum(len(t.split()) for _, t in segs)
        total += n
        print(f"{stem}: {len(segs)} segments, {n} words")
    print(f"total words to narrate: {total}  (about {total / 155 / 60:.1f} hours at 155 wpm)")


if __name__ == "__main__":
    main()
