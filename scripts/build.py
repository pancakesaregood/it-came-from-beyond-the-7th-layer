"""Build the combined book to EPUB and PDF with pandoc.

Run from the repo root:   python scripts/build.py [--epub] [--pdf]
(no flags builds both)

Steps:
  1. Copy chapters into build/src, inserting part divider pages.
  2. Render ```mermaid blocks to PNG with mermaid-cli (mmdc / npx), if available.
     If not, the diagram stays as a code block and a warning is printed.
  3. Merge references.md into one alphabetical back-matter chapter.
  4. Run pandoc for EPUB and PDF. PDF engine preference: typst, xelatex,
     lualatex, wkhtmltopdf.
Output goes to dist/.
"""
import argparse
import glob
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
SRC = os.path.join(BUILD, "src")
IMG = os.path.join(BUILD, "img")
DIST = os.path.join(ROOT, "dist")

# Alt text for each rendered diagram (screen readers, and EPUB accessibility).
DIAGRAM_ALT = {
    "04-the-stack-above-the-stack-diagram-1": "Nested boxes: the Message (Layer 8) wraps a Directive (Layer 9), which wraps a Rule (Layer 10). Each carries its own header in front of the payload, the purpose. The Layer 8 header holds tone, timing, relationship, and mood; the Layer 9 header holds owner, deadline, channel, and metric; the Layer 10 header holds jurisdiction, role, and source.",
    "04-the-stack-above-the-stack-diagram-2": "The map, top to bottom: Layer 10, the environment, passes a Rule wrapped by the org to Layer 9, the organization, which passes a Directive wrapped by a person to Layer 8, the person, which puts a Message on the wire to Layers 1 to 7, the network you already know.",
    "35-before-you-touch-anything-diagram-1": "Flowchart of the checks before any method: safety first, then your own state, then whether this is worth troubleshooting at all, then which direction the problem is traveling.",
    "51-appendix-b-flowcharts-diagram-1": "Chart 1, triage: safety and escalation checks, your own hop, whether to let it go, and the swap test that decides between Layer 8, the layers above it, or a split between both.",
    "51-appendix-b-flowcharts-diagram-2": "Chart 2, the method: capture, identify, read the headers, follow the path, find where it changed, decide payload or header, fix at each layer, verify end to end, and if it didn't hold, go back or absorb, escalate, or exit.",
    "51-appendix-b-flowcharts-diagram-3": "Chart 4, is this really a rule: escalate breaches and legal demands now; if no source is named, traceroute to one or treat it as habit; classify it with the rule-source table; check it says what you were told; read the intent; then comply, use a compensating control, take an exception with an owner and expiry, or escalate a fix to the rule's owner.",
    "53-appendix-d-full-stack-diagram-1": "Nested boxes: the Message (Layer 8) wraps a Directive (Layer 9), which wraps a Rule (Layer 10), with each layer's header in front of the payload, the purpose.",
}

# Part dividers go in front of the chapter with this prefix.
PARTS = {
    "03": ("Part I: The Experiment Begins", "The model. The OSI refresher, the stack above the stack, Rules, Directives, and Messages, and the header every one of them carries."),
    "07": ("Part II: Strange Signals From Layer 8", "Layer 8, the person. Year one at Halvorsen. The device profile, then 8.1 to 8.7."),
    "15": ("Part III: It Came From the Org Chart", "Layer 9, the organization. Year two. Layer 8 or Layer 9, the org profile, then 9.1 to 9.7."),
    "23": ("Part IV: The Rules From Outer Space", "Layer 10, the environment. Year three. The rule-source table, then 10.1 to 10.7."),
    "31": ("Part V: It Spreads", "Across the stack. Down the stack, up the stack, and what gets lost, stuck, or amplified on the way."),
    "35": ("Part VI: How to Stop It", "One method. Eight steps for the whole stack, from capture to end-to-end verification."),
    "41": ("Part VII: The Case Files", "Eight conflicts, captured frame by frame and traced through every layer they touch."),
    "49": ("The End?", "End to end."),
    "50": ("Appendices", "Cheat sheet, flowcharts, show commands, the full stack, a capture worksheet, and a glossary."),
}


def which(*names):
    for name in names:
        path = shutil.which(name)
        if path:
            return path
    return None


def run(cmd, **kw):
    print("  $ " + " ".join(cmd))
    return subprocess.run(cmd, check=True, **kw)


def mermaid_command():
    # Look for a repo-local install first (npm install --prefix .tools @mermaid-js/mermaid-cli),
    # then the sibling Book 2 repo's install, then $MMDC, then PATH.
    exe = "mmdc.cmd" if os.name == "nt" else "mmdc"
    for tools in (os.path.join(ROOT, ".tools"),
                  os.path.join(os.path.dirname(ROOT), "book", ".tools"),
                  os.path.join(os.path.dirname(ROOT), "book-layer9", ".tools")):
        local = os.path.join(tools, "node_modules", ".bin", exe)
        if os.path.exists(local):
            return [local]
    if os.environ.get("MMDC") and os.path.exists(os.environ["MMDC"]):
        return [os.environ["MMDC"]]
    mmdc = which("mmdc", "mmdc.cmd")
    if mmdc:
        return [mmdc]
    npx = which("npx", "npx.cmd")
    if npx and os.environ.get("LAYER8_ALLOW_NPX") == "1":
        return [npx, "-y", "@mermaid-js/mermaid-cli"]
    return None


def render_mermaid(text, stem, mmdc):
    pattern = re.compile(r"```mermaid\n(.*?)```", re.S)
    count = 0

    def replace(match):
        nonlocal count
        count += 1
        if not mmdc:
            return match.group(0)
        name = f"{stem}-diagram-{count}"
        src = os.path.join(IMG, name + ".mmd")
        out = os.path.join(IMG, name + ".png")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write(match.group(1))
        try:
            run(mmdc + ["-i", src, "-o", out, "-s", "2", "-b", "white"],
                stdout=subprocess.DEVNULL)
        except (subprocess.CalledProcessError, OSError) as err:
            print(f"  WARNING: mermaid render failed for {name}: {err}")
            return match.group(0)
        rel = os.path.relpath(out, SRC).replace("\\", "/")
        # PNG header: width and height are big-endian ints at bytes 16-24.
        with open(out, "rb") as fh:
            head = fh.read(24)
        w, h = int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")
        # Tall diagrams are capped by height so they fit on one page.
        size = "height=7in" if h > 1.2 * w else "width=100%"
        alt = DIAGRAM_ALT.get(name, "Diagram")
        return f"![{alt}]({rel}){{{size}}}\n"

    new = pattern.sub(replace, text)
    if count and not mmdc:
        print(f"  WARNING: {stem} has {count} mermaid diagram(s); mermaid-cli not found, left as code.")
    return new


def merge_references():
    text = open(os.path.join(ROOT, "references.md"), encoding="utf-8").read()
    # Everything above the verification log.
    body = text.split("## Open [VERIFY] flags")[0]
    body, _, lookup = body.partition("## Where to look things up")
    # Sources the text doesn't cite are listed apart, so the reference list only holds cited works.
    lookup, _, further = lookup.partition("## Further reading (not cited in the text)")
    entries = {}
    for line in body.splitlines():
        if not line.startswith("- ") or "(See chapter" in line:
            continue
        entry = line[2:].strip()
        key = re.sub(r"[^a-z0-9 ]", "", entry.lower())
        entries.setdefault(key, entry)
    lines = ["# References {#references .unnumbered}", "", "::: references"]
    lines += [entries[k] + "\n" for k in sorted(entries)]
    lines += [":::", ""]
    if lookup.strip():
        lines += ["## Where to look things up {.unnumbered}", "", lookup.strip(), ""]
    if further.strip():
        lines += ["## Further reading {.unnumbered}", "", further.strip(), ""]
    path = os.path.join(SRC, "99-references.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    return path


def prepare():
    # Clear old output but tolerate a locked directory (e.g. a shell sitting in it).
    for folder in (SRC, IMG):
        os.makedirs(folder, exist_ok=True)
        for old in glob.glob(os.path.join(folder, "*")):
            try:
                os.remove(old)
            except OSError:
                pass
    os.makedirs(DIST, exist_ok=True)
    mmdc = mermaid_command()
    print("Mermaid: " + (" ".join(mmdc) if mmdc else "not available"))
    files = []
    for path in sorted(glob.glob(os.path.join(ROOT, "chapters", "[0-9][0-9]-*.md"))):
        name = os.path.basename(path)
        prefix = name[:2]
        if prefix in PARTS:
            title, blurb = PARTS[prefix]
            part = os.path.join(SRC, f"{prefix}-0-part.md")
            with open(part, "w", encoding="utf-8") as fh:
                fh.write(f"# {title} {{.unnumbered .part}}\n\n::: part-blurb\n*{blurb}*\n:::\n")
            files.append(part)
        text = open(path, encoding="utf-8").read()
        text = re.sub(r"<!--.*?-->\n?", "", text, flags=re.S)
        text = render_mermaid(text, name[:-3], mmdc)
        num = int(prefix)
        anchor = f"ch-{num:02d}" if num < 50 else f"appendix-{'abcdef'[num - 50]}"
        text = re.sub(r"\A# (.+)$", lambda m: f"# {m.group(1)} {{#{anchor}}}", text, count=1, flags=re.M)
        out = os.path.join(SRC, name)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text)
        files.append(out)
    files.append(merge_references())
    return files


def render_cover():
    """Render cover/cover.typ to a PNG (EPUB) and an SVG (PDF). Returns (png, svg) or (None, None)."""
    typst = which("typst")
    src = os.path.join(ROOT, "cover", "cover.typ")
    if not typst or not os.path.exists(src):
        print("Cover: skipped (no typst or no cover/cover.typ)")
        return None, None
    meta = open(os.path.join(ROOT, "metadata.yaml"), encoding="utf-8").read()
    m = re.search(r'^author:\s*"?(.*?)"?\s*$', meta, flags=re.M)
    author = ["--input", f"author={m.group(1)}"] if m else []
    art = os.path.join(ROOT, "cover", "make_art.py")
    if os.path.exists(art):
        run([sys.executable, art], cwd=ROOT)
    out_dir = os.path.dirname(SRC)
    png = os.path.join(out_dir, "cover.png")
    svg = os.path.join(out_dir, "cover.svg")
    run([typst, "compile", "--root", ROOT] + author + [src, png, "--ppi", "267"], cwd=ROOT)
    run([typst, "compile", "--root", ROOT] + author + [src, svg], cwd=ROOT)
    print(f"Cover: {png}")
    return png, svg


def version():
    return open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()


def front_files(kind):
    """Copy front matter into build/src with the version and date filled in.
    kind: "epub", "pdf", or "site" (the epigraph differs by format)."""
    import datetime
    stamp = datetime.date.today().strftime("%B %Y")
    names = ["00-front.md", "01-epigraph-pdf.md" if kind == "pdf" else "01-epigraph-epub.md"]
    out = []
    for n in names:
        src = os.path.join(ROOT, "front", n)
        if not os.path.exists(src):
            continue
        text = open(src, encoding="utf-8").read().replace("{{VERSION}}", version()).replace("{{DATE}}", stamp)
        dst = os.path.join(SRC, f"00-{kind}-{n}")
        with open(dst, "w", encoding="utf-8") as fh:
            fh.write(text)
        out.append(dst)
    return out


def pandoc_base(pandoc):
    return [pandoc, os.path.join(ROOT, "metadata.yaml"),
            "--from", "markdown+smart-implicit_figures",
            "--toc", "--toc-depth=1",
            "--resource-path", SRC]


def build_epub(pandoc, files, cover=None):
    out = os.path.join(DIST, "it-came-from-beyond-the-7th-layer.epub")
    files = front_files("epub") + files
    cmd = pandoc_base(pandoc) + files + ["-M", f"version={version()}",
        "--metadata-file", os.path.join(ROOT, "epub-metadata.yaml"),
        "--lua-filter", os.path.join(ROOT, "scripts", "ebook.lua"),
        "--css", os.path.join(ROOT, "styles", "epub.css"),
        "--epub-title-page=true",
        "--split-level=1", "-o", out]
    if cover:
        cmd += ["--epub-cover-image", cover]
    run(cmd, cwd=SRC)
    print(f"EPUB: {out}")
    # Validate with EPUBCheck when it's installed in .tools/ (the check stores run on upload).
    jars = sorted(glob.glob(os.path.join(ROOT, ".tools", "epubcheck-*", "epubcheck.jar")))
    java = which("java")
    if jars and java:
        res = subprocess.run([java, "-jar", jars[-1], out], capture_output=True, text=True)
        summary = [l for l in res.stdout.splitlines() if l.startswith("Messages:")]
        print("EPUBCheck: " + (summary[0] if summary else "see output below"))
        if res.returncode != 0:
            print(res.stdout + res.stderr)
            sys.exit("EPUBCheck found errors; fix them before publishing.")
    else:
        print("EPUBCheck: skipped (put epubcheck in .tools/ and install Java to enable)")


# A second PDF for readers with dyslexia, following the British Dyslexia Association's
# style guidance: a clear sans-serif (Atkinson Hyperlegible, bundled in fonts/), larger
# text, extra letter, word, and line spacing, ragged-right text, and emphasis in bold
# rather than italics. Same content and cover as the main PDF.
DYSLEXIA_OVERRIDES = """
#set text(font: "Atkinson Hyperlegible", size: 12.5pt, tracking: 0.02em, spacing: 125%)
#set par(justify: false, leading: 1.05em, spacing: 1.7em)
#show emph: it => text(weight: "bold", style: "normal", it.body)
#show raw: set text(size: 10pt)
"""


def build_dyslexia_pdf(engine, typ_text):
    marker = "\n  doc,\n)\n"  # the end of pandoc's conf(...) call; overrides go right after it
    end = typ_text.find(marker, typ_text.find("#show: doc => conf("))
    if end < 0:
        print("Dyslexia-friendly PDF: skipped (pandoc template changed)")
        return
    end += len(marker)
    text = typ_text[:end] + DYSLEXIA_OVERRIDES + typ_text[end:]
    typ = os.path.join(SRC, "book-dyslexia.typ")
    with open(typ, "w", encoding="utf-8") as fh:
        fh.write(text)
    out = os.path.join(DIST, "it-came-from-beyond-the-7th-layer-dyslexia-friendly.pdf")
    run([engine, "compile", "--root", ROOT, "--font-path", os.path.join(ROOT, "fonts"), typ, out], cwd=SRC)
    print(f"PDF (dyslexia-friendly): {out}")


def build_pdf(pandoc, files, cover=None):
    out = os.path.join(DIST, "it-came-from-beyond-the-7th-layer.pdf")
    engine = which("typst", "xelatex", "lualatex", "wkhtmltopdf")
    if not engine:
        print("PDF: skipped, no PDF engine found (install typst, a TeX distribution, or wkhtmltopdf).")
        return False
    name = os.path.splitext(os.path.basename(engine))[0]
    files = front_files("pdf") + files
    if name == "typst" and cover:
        # Two steps so the cover can go in as a full-bleed first page.
        typ = os.path.join(SRC, "book.typ")
        run(pandoc_base(pandoc) + files + ["-s", "-t", "typst", "-o", typ], cwd=SRC)
        rel = os.path.relpath(cover, SRC).replace("\\", "/")
        # Pandoc wraps tables in figures, which can't break across pages by default;
        # a long table (the Codex index) would overprint its last rows at the page foot.
        page = ('#show figure: set block(breakable: true)\n'
                '#page(width: 8.5in, height: 11in, margin: 0pt, fill: rgb("#101a22"))'
                f'[#align(center + horizon)[#image("{rel}", height: 100%)]]\n'
                '#counter(page).update(1)\n')
        body = open(typ, encoding="utf-8").read()
        with open(typ, "w", encoding="utf-8") as fh:
            fh.write(page + body)
        run([engine, "compile", "--root", ROOT, typ, out], cwd=SRC)
        print(f"PDF (typst, with cover): {out}")
        build_dyslexia_pdf(engine, page + body)
        return True
    cmd = pandoc_base(pandoc) + files + [f"--pdf-engine={name}", "-o", out]
    if name in ("xelatex", "lualatex"):
        cmd += ["-V", "geometry:margin=1in", "-V", "documentclass=book"]
    run(cmd, cwd=SRC)
    print(f"PDF ({name}): {out}")
    return True


REPO = "https://github.com/pancakesaregood/it-came-from-beyond-the-7th-layer"


def force_rmtree(path):
    """rmtree that also removes read-only files (git marks its objects read-only on Windows)."""
    import stat

    def onexc(func, p, _exc):
        os.chmod(p, stat.S_IWRITE)
        func(p)
    if os.path.exists(path):
        try:
            shutil.rmtree(path, onexc=onexc)
        except TypeError:  # Python < 3.12
            shutil.rmtree(path, onerror=lambda f, p, e: onexc(f, p, e))


def add_suggest_links(read):
    """Add a 'suggest a correction' footer to every page of the web edition.
    Chapter pages get issue forms pre-filled with the chapter and version, plus an edit link."""
    from urllib.parse import quote
    chapters = {}
    for path in glob.glob(os.path.join(ROOT, "chapters", "[0-9][0-9]-*.md")):
        name = os.path.basename(path)
        num = int(name[:2])
        anchor = f"ch-{num:02d}" if num < 50 else f"appendix-{'abcdef'[num - 50]}"
        title = open(path, encoding="utf-8").readline().lstrip("# ").strip()
        chapters[anchor] = (name, title if num >= 50 else f"{num}. {title}")
    v = version()
    for page in glob.glob(os.path.join(read, "*.html")):
        html = open(page, encoding="utf-8").read()
        if "class=\"suggest\"" in html:
            continue
        m = re.search(r'id="(ch-\d\d|appendix-[a-f])"', html)
        if m and m.group(1) in chapters:
            fname, title = chapters[m.group(1)]
            q = f"chapter={quote(title)}&version={quote(v)}"
            links = (f'Spot a mistake in this chapter? '
                     f'<a href="{REPO}/issues/new?template=1-correction.yml&amp;{q.replace("&", "&amp;")}">Suggest a correction</a> &middot; '
                     f'<a href="{REPO}/issues/new?template=2-fact-check.yml&amp;{q.replace("&", "&amp;")}">Report a fact or citation</a> &middot; '
                     f'<a href="{REPO}/edit/main/chapters/{fname}">Edit this chapter</a>')
        else:
            links = (f'Spot a mistake? <a href="{REPO}/issues/new/choose">Suggest a correction</a> &middot; '
                     f'<a href="{REPO}/blob/main/CONTRIBUTING.md">How corrections work</a>')
        block = f'<aside class="suggest"><p>{links}</p><p class="suggest-small">Version {v}. Free under CC BY-NC-SA 4.0.</p></aside>\n'
        html = html.replace("</body>", block + "</body>", 1)
        with open(page, "w", encoding="utf-8") as fh:
            fh.write(html)


def add_read_along(read):
    """Ship each chapter's narration to the web edition, with the segment times the
    renderer recorded, so read-along.js can highlight the text as it plays.

    Audio goes on the site as small web copies (48 kbps mono) made from the audiobook
    MP3s and cached in build/audio/web. A chapter is skipped unless its timings match
    the current narration script, so stale audio never highlights the wrong text."""
    import json
    timing_dir = os.path.join(BUILD, "audio", "timing")
    script_dir = os.path.join(BUILD, "audio", "script")
    mp3_dir = os.path.join(DIST, "audiobook", "mp3")
    cache = os.path.join(BUILD, "audio", "web")
    ff = which("ffmpeg")
    if not ff:
        print("Read-along: skipped (no ffmpeg)")
        return
    os.makedirs(cache, exist_ok=True)
    out = os.path.join(read, "audio")
    os.makedirs(out, exist_ok=True)
    done, stale = 0, []
    for tpath in sorted(glob.glob(os.path.join(timing_dir, "[0-4][0-9]-*.json"))):
        stem = os.path.basename(tpath)[:-5]
        num = int(stem[:2])
        if not 1 <= num <= 49:
            continue
        src = os.path.join(mp3_dir, stem + ".mp3")
        timing = json.load(open(tpath, encoding="utf-8"))
        spath = os.path.join(script_dir, stem + ".json")
        if not os.path.exists(src):
            continue
        if os.path.exists(spath):
            script = json.load(open(spath, encoding="utf-8"))
            if [[k, s] for k, s in script] != [[k, s] for k, s, _a, _b in timing["segments"]]:
                stale.append(stem)
                continue
        web = os.path.join(cache, stem + ".mp3")
        if not os.path.exists(web) or os.path.getmtime(web) < os.path.getmtime(src):
            subprocess.run([ff, "-y", "-loglevel", "error", "-i", src, "-map_metadata", "-1",
                            "-ac", "1", "-ar", "24000", "-c:a", "libmp3lame", "-b:a", "48k", web], check=True)
        shutil.copy(web, os.path.join(out, f"{num:02d}.mp3"))
        with open(os.path.join(out, f"{num:02d}.json"), "w", encoding="utf-8") as fh:
            json.dump({"rev": timing.get("key", ""), "duration": timing["duration"], "segments": timing["segments"]},
                      fh, ensure_ascii=False)
        done += 1
    shutil.copy(os.path.join(ROOT, "site", "read-along.js"), os.path.join(read, "read-along.js"))
    msg = f"Read-along: {done} chapters"
    if stale:
        msg += f"; skipped {len(stale)} whose audio is older than the text ({', '.join(s[:2] for s in stale)})"
    print(msg)


def build_site(pandoc, files, cover=None):
    """The web page (site/ templates) plus the whole book as read-online HTML, into build/site."""
    out = os.path.join(BUILD, "site")
    force_rmtree(out)
    os.makedirs(out, exist_ok=True)
    read = os.path.join(out, "read")
    cmd = pandoc_base(pandoc) + front_files("site") + files + [
        "-t", "chunkedhtml", "--split-level=1", "--toc-depth=1",
        "--lua-filter", os.path.join(ROOT, "scripts", "ebook.lua"),
        "--css", "read.css", "-M", "pagetitle=It Came From Beyond the 7th Layer",
        "--include-before-body", os.path.join(ROOT, "site", "read-header.html"),
        "-M", f"version={version()}", "-o", read]
    run(cmd, cwd=SRC)
    add_suggest_links(read)
    add_read_along(read)
    shutil.copy(os.path.join(ROOT, "styles", "epub.css"), os.path.join(read, "epub.css"))
    with open(os.path.join(read, "read.css"), "w", encoding="utf-8") as fh:
        fh.write(open(os.path.join(ROOT, "site", "read.css"), encoding="utf-8").read())
    # chunkedhtml keeps image paths as written; copy the diagrams next to the pages
    shutil.copytree(IMG, os.path.join(out, "img"), dirs_exist_ok=True)
    # reading-settings fonts (Atkinson Hyperlegible, OpenDyslexic), with their licences
    shutil.copytree(os.path.join(ROOT, "site", "fonts"), os.path.join(read, "fonts"), dirs_exist_ok=True)
    shutil.copy(os.path.join(ROOT, "site", "read-settings.js"), os.path.join(read, "read-settings.js"))
    # the landing page and its assets, with the version and download sizes filled in
    # Sizes come from the release manifest when there is one for this version, so the
    # page advertises the files actually published, not whatever was rebuilt locally.
    import json
    manifest = {}
    mpath = os.path.join(DIST, "release", "manifest.json")
    if os.path.exists(mpath):
        m = json.load(open(mpath, encoding="utf-8"))
        if m.get("version") == version():
            manifest = {a["name"]: a["bytes"] for a in m.get("artifacts", [])}

    def size(path):
        name = os.path.basename(path)
        staged = os.path.join(DIST, "release", name)
        n = manifest.get(name) or (os.path.getsize(staged) if os.path.exists(staged) else 0)
        if not n:
            return ""
        mb = n / 1e6
        return f"({mb:,.0f} MB)" if mb >= 10 else f"({mb:.1f} MB)"
    stem = "it-came-from-beyond-the-7th-layer"
    fills = {
        "{{VERSION}}": version(),
        "{{TAG}}": f"v{version()}",
        "{{DOWNLOAD_BASE}}": f"{REPO}/releases/download/v{version()}/",
        "{{SIZE_PDF}}": size(os.path.join(DIST, stem + ".pdf")),
        "{{SIZE_PDF_DYSLEXIA}}": size(os.path.join(DIST, stem + "-dyslexia-friendly.pdf")),
        "{{SIZE_EPUB}}": size(os.path.join(DIST, stem + ".epub")),
        "{{SIZE_M4B}}": size(os.path.join(DIST, "audiobook", stem + ".m4b")),
        "{{SIZE_MP3ZIP}}": size(os.path.join(DIST, "release", stem + "-mp3.zip")),
    }
    for name in os.listdir(os.path.join(ROOT, "site")):
        src = os.path.join(ROOT, "site", name)
        if name in ("read.css", "read-header.html", "read-along.js", "read-settings.js") or os.path.isdir(src):
            continue
        if name.endswith((".html", ".css", ".txt", ".xml")):
            text = open(src, encoding="utf-8").read()
            for k, v in fills.items():
                text = text.replace(k, v)
            with open(os.path.join(out, name), "w", encoding="utf-8") as fh:
                fh.write(text)
        else:
            shutil.copy(src, out)
    if cover:
        shutil.copy(cover, os.path.join(out, "cover.png"))
    shutil.copy(os.path.join(ROOT, "CHANGELOG.md"), os.path.join(out, "CHANGELOG.md"))
    open(os.path.join(out, ".nojekyll"), "w").close()
    print(f"Site: {out}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--epub", action="store_true")
    ap.add_argument("--pdf", action="store_true")
    ap.add_argument("--site", action="store_true")
    args = ap.parse_args()
    both = not (args.epub or args.pdf or args.site)
    pandoc = which("pandoc")
    if not pandoc:
        sys.exit("pandoc not found. Install it (for example: winget install --id JohnMacFarlane.Pandoc) and rerun.")
    files = prepare()
    png, svg = render_cover()
    if both or args.epub:
        build_epub(pandoc, files, png)
    if both or args.pdf:
        build_pdf(pandoc, files, svg)
    if both or args.site:
        build_site(pandoc, files, png)


if __name__ == "__main__":
    main()
