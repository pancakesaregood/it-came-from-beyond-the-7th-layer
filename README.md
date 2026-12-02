# It Came From Beyond the 7th Layer

**A Field Guide to People, Politics, and Policy for Network and IT Pros**, by Jarnold B. Poppins

*The packets were fine. The people were not.*

A free book for network pros, sysadmins, helpdesk, and IT managers. It extends the OSI model upward: Layer 8 is the person, Layer 9 is the organization, Layer 10 is the laws, regulators, and contracts above it, each with seven sublayers that work like the ones you already troubleshoot. Then it gives you one method for the conflicts that cross them.

## Get the book

**[Download page](https://pancakesaregood.github.io/it-came-from-beyond-the-7th-layer/)**, or straight from the [latest release](https://github.com/pancakesaregood/it-came-from-beyond-the-7th-layer/releases/latest):

| Format | |
|---|---|
| Read online | [pancakesaregood.github.io/it-came-from-beyond-the-7th-layer/read](https://pancakesaregood.github.io/it-came-from-beyond-the-7th-layer/read/) |
| PDF | [it-came-from-beyond-the-7th-layer.pdf](https://github.com/pancakesaregood/it-came-from-beyond-the-7th-layer/releases/latest/download/it-came-from-beyond-the-7th-layer.pdf) |
| EPUB | [it-came-from-beyond-the-7th-layer.epub](https://github.com/pancakesaregood/it-came-from-beyond-the-7th-layer/releases/latest/download/it-came-from-beyond-the-7th-layer.epub) |
| Audiobook (M4B) | [it-came-from-beyond-the-7th-layer.m4b](https://github.com/pancakesaregood/it-came-from-beyond-the-7th-layer/releases/latest/download/it-came-from-beyond-the-7th-layer.m4b) |
| Audiobook (MP3 per chapter) | [it-came-from-beyond-the-7th-layer-mp3.zip](https://github.com/pancakesaregood/it-came-from-beyond-the-7th-layer/releases/latest/download/it-came-from-beyond-the-7th-layer-mp3.zip) |

The book is a living document. See [CHANGELOG.md](CHANGELOG.md) for what changed in each version.

## Found a mistake?

Please say so. [Pick a form](https://github.com/pancakesaregood/it-came-from-beyond-the-7th-layer/issues/new/choose): **typo or wording**, **fact, citation, or law**, **audiobook** (with a timestamp), or **idea**. Reading online? Every chapter has a *Suggest a correction* link at the bottom that fills in the chapter and version for you, and an *Edit this chapter* link if you'd rather propose the fix yourself.

[CONTRIBUTING.md](CONTRIBUTING.md) has the house rules (no em-dashes, real sources only, nobody is the villain) and what happens after you report something. Accepted fixes ship in the next release, with credit in the changelog if you want it.

## License

The book is [CC BY-NC-SA 4.0](LICENSE.md): free to read, share, and adapt with credit, not for sale, and adaptations stay under the same license. The build scripts are MIT. Details in [LICENSE.md](LICENSE.md).

## Building it yourself

| Piece | Needs |
|---|---|
| EPUB and PDF | Python 3, [pandoc](https://pandoc.org) 3.x, [Typst](https://typst.app) 0.13 or later |
| Diagrams | [mermaid-cli](https://github.com/mermaid-js/mermaid-cli): `npm install --prefix .tools @mermaid-js/mermaid-cli` |
| EPUB validation (optional) | Java and [EPUBCheck](https://github.com/w3c/epubcheck) unzipped into `.tools/` |
| Audiobook (optional) | An NVIDIA GPU, ffmpeg, and a venv at `.tools/tts-venv` with CUDA PyTorch, `kokoro`, and `soundfile` |

```
python scripts/lint.py                 # house style: dashes, prompts, word counts, [VERIFY] flags
python scripts/build.py                # EPUB, PDF, and the web site into dist/ and build/site
python scripts/audiobook/prep.py       # narration script, build/audio/script
.tools/tts-venv/Scripts/python scripts/audiobook/render.py --voice am_michael
.tools/tts-venv/Scripts/python scripts/audiobook/render.py --package
python scripts/release.py              # build, tag, publish the release and the site (maintainer)
```

## What's where

| Path | What it is |
|---|---|
| `chapters/` | The manuscript, one Markdown file per chapter (01 to 49) and appendix (50 to 55) |
| `front/` | Copyright page and epigraph |
| `references.md` | Sources by chapter, with open `[VERIFY]` flags at the bottom |
| `cover/` | The cover (Typst) and the generated creature art |
| `site/` | The download page template |
| `scripts/` | Build, lint, Appendix C generator, ebook filter, audiobook, and release scripts |
| `outline.md`, `style-guide.md`, `notes/` | Planning, house style, and the citation check log |
