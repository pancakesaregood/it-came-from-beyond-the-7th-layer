"""Release manifest and verification gate.

The book is published as several artifacts (two PDFs, EPUB, audiobook, web edition
with read-along audio). This script makes sure they are one edition, not a mix.

  python scripts/verify_release.py              check the local, staged release
  python scripts/verify_release.py --manifest   also write dist/release/manifest.json
                                                 and SHA256SUMS.txt
  python scripts/verify_release.py --remote     check the published GitHub release
                                                 against its manifest

Local checks: VERSION, CHANGELOG, every required artifact staged, the version
printed in both PDFs and the EPUB, every chapter's audio timings matching the
current narration script and its MP3, the M4B newer than the chapter MP3s, and
the web edition showing this version with download links pinned to this tag.
Remote checks: the release for this tag has every artifact with the manifest's
size, and every download link answers.

Exit code 1 if anything fails. release.py runs the local check before tagging and
the remote check before publishing the site.
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
REL = os.path.join(DIST, "release")
SITE = os.path.join(ROOT, "build", "site")
AUDIO = os.path.join(ROOT, "build", "audio")
STEM = "it-came-from-beyond-the-7th-layer"
REPO = "pancakesaregood/it-came-from-beyond-the-7th-layer"
REQUIRED = [STEM + ".pdf", STEM + "-dyslexia-friendly.pdf", STEM + ".epub", STEM + ".m4b", STEM + "-mp3.zip"]


def version():
    return open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()


def download_base(v):
    return f"https://github.com/{REPO}/releases/download/v{v}/"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def audio_status():
    """Which narrated chapters have timings that match the current script and MP3."""
    ok, problems = [], []
    for spath in sorted(glob.glob(os.path.join(AUDIO, "script", "*.json"))):
        stem = os.path.basename(spath)[:-5]
        tpath = os.path.join(AUDIO, "timing", stem + ".json")
        mp3 = os.path.join(DIST, "audiobook", "mp3", stem + ".mp3")
        if not os.path.exists(tpath):
            problems.append(f"{stem}: no timing file")
            continue
        if not os.path.exists(mp3):
            problems.append(f"{stem}: no MP3")
            continue
        script = json.load(open(spath, encoding="utf-8"))
        timing = json.load(open(tpath, encoding="utf-8"))
        if [[k, s] for k, s in script] != [[k, s] for k, s, _a, _b in timing["segments"]]:
            problems.append(f"{stem}: timing is for older text")
        elif os.path.getmtime(mp3) + 1 < os.path.getmtime(tpath):
            problems.append(f"{stem}: MP3 is older than its timing")
        else:
            ok.append(stem)
    return ok, problems


def pdf_text(path, pages=6):
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(path)
    return " ".join(doc[i].get_textpage().get_text_range() for i in range(min(pages, len(doc))))


def check_local(v):
    fails, notes = [], []
    tag = f"v{v}"
    log = open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8").read()
    if not re.search(rf"^## {re.escape(v)}\b", log, re.M):
        fails.append(f"CHANGELOG.md has no '## {v}' section")
    for name in REQUIRED:
        if not os.path.exists(os.path.join(REL, name)):
            fails.append(f"missing staged artifact: {name}")
    for name in (STEM + ".pdf", STEM + "-dyslexia-friendly.pdf"):
        p = os.path.join(REL, name)
        if os.path.exists(p):
            try:
                if f"Version {v}" not in pdf_text(p):
                    fails.append(f"{name} doesn't say 'Version {v}' on its copyright page")
            except ImportError:
                notes.append(f"{name}: version not checked (pypdfium2 not installed)")
    epub = os.path.join(REL, STEM + ".epub")
    if os.path.exists(epub):
        with zipfile.ZipFile(epub) as z:
            text = " ".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist() if n.endswith((".xhtml", ".opf")))
        if f"Version {v}" not in text:
            fails.append(f"EPUB doesn't say 'Version {v}'")
    ok, problems = audio_status()
    fails += [f"audio: {p}" for p in problems]
    mp3s = glob.glob(os.path.join(DIST, "audiobook", "mp3", "*.mp3"))
    m4b = os.path.join(DIST, "audiobook", STEM + ".m4b")
    if mp3s and os.path.exists(m4b) and os.path.getmtime(m4b) + 1 < max(os.path.getmtime(p) for p in mp3s):
        fails.append("audio: the M4B is older than a chapter MP3; repackage it")
    index = os.path.join(SITE, "index.html")
    if not os.path.exists(index):
        fails.append("web edition not built (build/site/index.html missing)")
    else:
        html = open(index, encoding="utf-8").read()
        if f"v{v}" not in html:
            fails.append(f"web landing page doesn't show v{v}")
        if "/releases/latest/download/" in html:
            fails.append("web landing page still links to /releases/latest/ instead of this tag")
        for name in REQUIRED:
            if name in html and download_base(v) + name not in html:
                fails.append(f"web download link for {name} isn't pinned to {tag}")
        if "blob/main/CHANGELOG.md" in html:
            fails.append("web changelog link points at main, not this tag")
        site_audio = len(glob.glob(os.path.join(SITE, "read", "audio", "*.json")))
        chapters = len([s for s in ok if s[:2].isdigit() and 1 <= int(s[:2]) <= 49])
        if site_audio != chapters:
            fails.append(f"web read-along has {site_audio} chapters, audio has {chapters} in sync")
    return fails, notes, ok


def write_manifest(v, ok_audio):
    tag = f"v{v}"
    arts = []
    for name in REQUIRED:
        p = os.path.join(REL, name)
        arts.append({"name": name, "bytes": os.path.getsize(p), "sha256": sha256(p),
                     "url": download_base(v) + name})
    manifest = {
        "version": v, "tag": tag, "commit": git("rev-parse", "HEAD"),
        "date": datetime.date.today().isoformat(),
        "artifacts": arts,
        "audio": {"chapters_in_sync": len(ok_audio), "read_along": "paragraph highlighting from renderer timings"},
        "build": "verified by scripts/verify_release.py",
    }
    with open(os.path.join(REL, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)
    with open(os.path.join(REL, "SHA256SUMS.txt"), "w", encoding="utf-8", newline="\n") as fh:
        for a in arts:
            fh.write(f"{a['sha256']}  {a['name']}\n")
    return manifest


def check_remote(v):
    fails = []
    tag = f"v{v}"
    res = subprocess.run(["gh", "release", "view", tag, "--repo", REPO, "--json", "assets"],
                         capture_output=True, text=True)
    if res.returncode:
        return [f"no GitHub release {tag}"]
    assets = {a["name"]: a["size"] for a in json.loads(res.stdout)["assets"]}
    mpath = os.path.join(REL, "manifest.json")
    if "manifest.json" not in assets:
        fails.append("release has no manifest.json")
    if not os.path.exists(mpath) or json.load(open(mpath, encoding="utf-8")).get("version") != v:
        subprocess.run(["gh", "release", "download", tag, "--repo", REPO, "-p", "manifest.json", "-D", REL, "--clobber"],
                       capture_output=True)
    if not os.path.exists(mpath):
        return fails + ["manifest.json not available locally or on the release"]
    manifest = json.load(open(mpath, encoding="utf-8"))
    if manifest.get("version") != v:
        fails.append(f"manifest is for {manifest.get('version')}, not {v}")
    for a in manifest.get("artifacts", []):
        if a["name"] not in assets:
            fails.append(f"release is missing {a['name']}")
        elif assets[a["name"]] != a["bytes"]:
            fails.append(f"{a['name']}: release has {assets[a['name']]} bytes, manifest says {a['bytes']}")
        else:
            try:
                req = urllib.request.Request(a["url"], method="HEAD", headers={"User-Agent": "book-release-check"})
                with urllib.request.urlopen(req, timeout=30) as r:
                    if r.status != 200:
                        fails.append(f"{a['url']} answered {r.status}")
            except Exception as err:  # noqa: BLE001
                fails.append(f"{a['url']}: {err}")
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", action="store_true", help="write manifest.json and SHA256SUMS.txt after a passing check")
    ap.add_argument("--remote", action="store_true", help="check the published release instead of the local build")
    ap.add_argument("--site", action="store_true", help="with --remote: also check the local web build for this version")
    args = ap.parse_args()
    v = version()
    if args.remote:
        fails = check_remote(v)
        if args.site and not fails:
            local, _notes, _ok = check_local(v)
            fails += [f for f in local if f.startswith(("web", "audio"))]
    else:
        fails, notes, ok = check_local(v)
        for n in notes:
            print("  note: " + n)
        if not fails and args.manifest:
            m = write_manifest(v, ok)
            print(f"Manifest: {len(m['artifacts'])} artifacts, {m['audio']['chapters_in_sync']} narrated files in sync")
    for f in fails:
        print("  FAIL " + f)
    print(f"Release check for v{v}: {'FAILED' if fails else 'passed'} ({len(fails)} problems)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
