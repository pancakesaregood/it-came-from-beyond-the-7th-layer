"""Cut a release: build everything, tag it, publish it on GitHub, and update the page.

  1. Bump VERSION and add a "## X.Y.Z (date)" section to CHANGELOG.md. Commit.
  2. python scripts/release.py            (or --dry-run to build and stop before publishing)
     python scripts/release.py --site-only   republishes just the page (no new version)

What it does:
  * checks: clean git tree, tag vX.Y.Z unused, CHANGELOG has the version
  * lint, then EPUB (EPUBCheck-validated) and PDF
  * audiobook: refreshes the narration script, re-renders only chapters whose
    text changed (GPU), repackages the M4B, zips the MP3s
    (--reuse-audio skips rendering and ships the audio already in dist/)
  * builds the site with download links pinned to this tag and sizes filled in,
    then checks its links, anchors, alt text, and headings (scripts/check_output.py)
  * release gate (scripts/verify_release.py): every artifact staged, the same version
    in both PDFs, the EPUB, and the page, audio timings in sync with the text; writes
    manifest.json and SHA256SUMS.txt, which ship with the release
  * after uploading, checks the published assets against the manifest before the
    page goes up
  * tags, pushes, creates the GitHub release with stable asset names, so
    .../releases/latest/download/<name> always serves the newest version
  * publishes build/site to the gh-pages branch (GitHub Pages)
"""
import argparse
import glob
import os
import re
import shutil
import subprocess
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import force_rmtree  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
REL = os.path.join(DIST, "release")
STEM = "it-came-from-beyond-the-7th-layer"
VENV_PY = os.path.join(ROOT, ".tools", "tts-venv", "Scripts" if os.name == "nt" else "bin",
                       "python.exe" if os.name == "nt" else "python")


def sh(cmd, **kw):
    print("  $ " + " ".join(cmd))
    return subprocess.run(cmd, check=True, cwd=kw.pop("cwd", ROOT), **kw)


def out(cmd):
    return subprocess.run(cmd, check=True, cwd=ROOT, capture_output=True, text=True).stdout.strip()


def changelog_section(version):
    text = open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8").read()
    m = re.search(rf"^## {re.escape(version)}\b.*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        sys.exit(f"CHANGELOG.md has no '## {version}' section. Add one first.")
    return m.group(0).strip()


def publish_site(message):
    """Push build/site to the gh-pages branch (GitHub Pages)."""
    site = os.path.join(ROOT, "build", "site")
    origin = out(["git", "remote", "get-url", "origin"])
    force_rmtree(os.path.join(site, ".git"))
    sh(["git", "init", "-q", "-b", "gh-pages"], cwd=site)
    sh(["git", "add", "-A"], cwd=site)
    sh(["git", "-c", "user.name=pancakesaregood", "-c", "user.email=598912+pancakesaregood@users.noreply.github.com",
        "commit", "-q", "-m", message], cwd=site)
    sh(["git", "push", "-f", origin, "gh-pages"], cwd=site)
    force_rmtree(os.path.join(site, ".git"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="build and stage assets, publish nothing")
    ap.add_argument("--reuse-audio", action="store_true", help="ship the audiobook already in dist/ without rendering")
    ap.add_argument("--allow-dirty", action="store_true")
    ap.add_argument("--site-only", action="store_true",
                    help="rebuild and republish the page for the current version, without a new release")
    ap.add_argument("--use-existing-tag", action="store_true",
                    help="release a version whose tag was already pushed (must be in HEAD's history)")
    args = ap.parse_args()

    if args.site_only:
        # The page advertises one release, so that release has to exist and be complete
        # before the page goes up. This fetches its manifest, so sizes match what's published.
        sh([sys.executable, "scripts/verify_release.py", "--remote"])
        sh([sys.executable, "scripts/build.py", "--site"])
        sh([sys.executable, "scripts/check_output.py"])
        sh([sys.executable, "scripts/verify_release.py", "--remote", "--site"])
        publish_site("Site update (no new release)")
        print("Site republished.")
        return

    version = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
    tag = f"v{version}"
    notes = changelog_section(version)
    print(f"Release {tag}")

    if not args.allow_dirty and out(["git", "status", "--porcelain"]):
        sys.exit("Working tree has uncommitted changes. Commit them first (or --allow-dirty for a dry run).")
    tag_exists = bool(out(["git", "tag", "--list", tag]))
    if tag_exists and not args.use_existing_tag:
        sys.exit(f"Tag {tag} already exists. Bump VERSION, or pass --use-existing-tag.")
    if args.use_existing_tag:
        if not tag_exists:
            sys.exit(f"--use-existing-tag: no tag {tag}.")
        if subprocess.run(["git", "merge-base", "--is-ancestor", tag, "HEAD"], cwd=ROOT).returncode:
            sys.exit(f"--use-existing-tag: {tag} is not in HEAD's history.")

    py = sys.executable
    sh([py, "scripts/lint.py"])
    sh([py, "scripts/build.py", "--epub", "--pdf"])

    # Audiobook
    if not args.reuse_audio:
        if not os.path.exists(VENV_PY):
            sys.exit("No TTS venv at .tools/tts-venv. Render the audiobook first or pass --reuse-audio.")
        sh([py, "scripts/audiobook/prep.py"])
        sh([VENV_PY, "scripts/audiobook/render.py", "--voice", "am_michael"])
        sh([VENV_PY, "scripts/audiobook/render.py", "--package"])
    m4b = os.path.join(DIST, "audiobook", STEM + ".m4b")
    mp3s = sorted(glob.glob(os.path.join(DIST, "audiobook", "mp3", "*.mp3")))
    if not os.path.exists(m4b) or not mp3s:
        sys.exit("Audiobook files missing from dist/audiobook.")

    # Stage assets under stable names
    shutil.rmtree(REL, ignore_errors=True)
    os.makedirs(REL)
    for src, name in [(os.path.join(DIST, STEM + ".pdf"), STEM + ".pdf"),
                      (os.path.join(DIST, STEM + "-dyslexia-friendly.pdf"), STEM + "-dyslexia-friendly.pdf"),
                      (os.path.join(DIST, STEM + ".epub"), STEM + ".epub"),
                      (m4b, STEM + ".m4b")]:
        shutil.copy(src, os.path.join(REL, name))
    zpath = os.path.join(REL, STEM + "-mp3.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_STORED) as z:  # MP3s don't compress further
        for p in mp3s:
            z.write(p, os.path.join(STEM, os.path.basename(p)))
    print("Staged:")
    for f in sorted(os.listdir(REL)):
        print(f"  {f}  {os.path.getsize(os.path.join(REL, f)) / 1e6:,.1f} MB")

    # Site (after staging, so sizes are known)
    sh([py, "scripts/build.py", "--site"])
    sh([py, "scripts/check_output.py"])  # inspect the generated pages, not just the exit code
    # Release gate: one version across every artifact, audio in sync with the text, links
    # pinned to this tag. Writes manifest.json and SHA256SUMS.txt only if it passes.
    sh([py, "scripts/verify_release.py", "--manifest"])

    if args.dry_run:
        print("Dry run: nothing published.")
        return

    # Tag and release
    if args.use_existing_tag:
        sh(["git", "push", "origin", "HEAD"])
    else:
        sh(["git", "tag", "-a", tag, "-m", f"It Came From Beyond the 7th Layer {tag}"])
        sh(["git", "push", "origin", "HEAD", tag])
    notes_file = os.path.join(REL, "NOTES.md")
    with open(notes_file, "w", encoding="utf-8") as fh:
        fh.write(notes + "\n\n**Downloads** below. Licensed CC BY-NC-SA 4.0: free to share, please don't sell it.\n")
    assets = [os.path.join(REL, f) for f in (STEM + ".pdf", STEM + "-dyslexia-friendly.pdf", STEM + ".epub",
                                              STEM + ".m4b", STEM + "-mp3.zip", "manifest.json", "SHA256SUMS.txt")]
    sh(["gh", "release", "create", tag, "--title", f"{tag}" + (" (public preview)" if version.startswith("0.") else ""),
        "--notes-file", notes_file, "--latest"] + assets)

    # Don't put a page up for a release that didn't arrive whole.
    sh([py, "scripts/verify_release.py", "--remote"])
    publish_site(f"Site for {tag}")
    print(f"Released {tag}.")


if __name__ == "__main__":
    main()
