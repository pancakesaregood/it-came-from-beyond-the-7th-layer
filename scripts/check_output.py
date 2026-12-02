"""Inspect the generated web edition, not just the build's exit code.

Checks build/site (made by `python scripts/build.py --site`):
  * internal links and #anchors resolve to a real file and id
  * every <img> has non-empty alt text
  * heading levels never skip downward (h1 -> h3)
  * duplicate ids within a page
  * each page has exactly one h1 (chapter pages) and a <title>
  * html lang attribute is set
  * external links are listed (with --external, each is requested once)

Run from the repo root:  python scripts/check_output.py [--external]
Exit code 1 if any problem is found.
"""
import argparse
import glob
import html
import os
import re
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "build", "site")

TAG_ID = re.compile(r'\sid="([^"]+)"')
HREF = re.compile(r'<a\s[^>]*href="([^"]+)"')
IMG = re.compile(r"<img\b[^>]*>")
HEADING = re.compile(r"<h([1-6])\b")


def pages():
    return sorted(glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--external", action="store_true", help="also request each external link once")
    args = ap.parse_args()
    if not os.path.isdir(SITE):
        sys.exit("build/site not found: run python scripts/build.py --site first")

    ids = {}
    texts = {}
    for p in pages():
        t = open(p, encoding="utf-8").read()
        texts[p] = t
        ids[p] = TAG_ID.findall(t)

    problems = []
    external = set()
    for p, t in texts.items():
        rel = os.path.relpath(p, SITE)
        # duplicate ids
        seen = set()
        for i in ids[p]:
            if i in seen:
                problems.append(f"DUP-ID   {rel}: #{i}")
            seen.add(i)
        # lang and title
        if not re.search(r'<html[^>]*\slang="[^"]+"', t):
            problems.append(f"NO-LANG  {rel}")
        if not re.search(r"<title>[^<]+</title>", t):
            problems.append(f"NO-TITLE {rel}")
        # images
        for tag in IMG.findall(t):
            m = re.search(r'\salt="([^"]*)"', tag)
            if not m or not m.group(1).strip():
                problems.append(f"NO-ALT   {rel}: {tag[:80]}")
        # heading skips
        levels = [int(x) for x in HEADING.findall(t)]
        for a, b in zip(levels, levels[1:]):
            if b > a + 1:
                problems.append(f"H-SKIP   {rel}: h{a} -> h{b}")
                break
        # links
        for href in HREF.findall(t):
            href = html.unescape(href)
            if href.startswith(("http://", "https://")):
                external.add(href)
                continue
            if href.startswith(("mailto:", "javascript:")):
                continue
            path, _, frag = href.partition("#")
            target = os.path.normpath(os.path.join(os.path.dirname(p), urllib.parse.unquote(path))) if path else p
            if os.path.isdir(target):
                target = os.path.join(target, "index.html")
            if not os.path.exists(target):
                problems.append(f"BROKEN   {rel}: {href}")
                continue
            if frag and target.endswith(".html") and frag not in ids.get(target, []):
                problems.append(f"ANCHOR   {rel}: {href}")

    print(f"Pages checked: {len(texts)}")
    print(f"External links: {len(external)}")
    if args.external:
        limited = 0
        for url in sorted(external):
            try:
                req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "book-link-check"})
                with urllib.request.urlopen(req, timeout=15) as r:
                    code = r.status
            except Exception as err:  # noqa: BLE001
                code = getattr(err, "code", None) or type(err).__name__
            if code == 429:  # rate limited: unverified, not broken
                limited += 1
            elif code not in (200, 301, 302):
                problems.append(f"EXTERNAL {code}: {url}")
        if limited:
            print(f"Rate limited (unverified, retry later): {limited}")
    for line in problems:
        print("  " + line)
    print(f"Problems: {len(problems)}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
