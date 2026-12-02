# Suggesting corrections

This book is free and updated as it goes, and readers make it better. If something's wrong, unclear, or out of date, please say so.

## The easy way: open an issue

[Open an issue](https://github.com/pancakesaregood/it-came-from-beyond-the-7th-layer/issues/new/choose) and pick the form that fits:

| Form | For |
|---|---|
| **Typo or wording** | Typos, confusing sentences, broken links, analogies that don't land |
| **Fact, citation, or law** | Wrong or outdated facts, citations, statistics, laws, regulations, and standards. Include a source. |
| **Audiobook** | Mispronounced words, hard-to-follow tables or commands, audio glitches. Include a timestamp. |
| **Idea or improvement** | Missing scenarios, better analogies, gaps in a fix |

If you're reading online, every chapter has a **Suggest a correction** link at the bottom that fills in the chapter and version for you.

You need a free GitHub account to open an issue.

## The direct way: propose an edit

Every chapter is a Markdown file in [`chapters/`](chapters/). On GitHub, open the file, click the pencil icon, make your change, and choose **Propose changes**. GitHub forks the repo and opens a pull request for you. The web edition's **Edit this chapter** link takes you straight there.

## House rules

The full guide is [`style-guide.md`](style-guide.md). The ones that matter most for corrections:

- **No em-dashes or en-dashes.** Use commas, colons, periods, or parentheses. Page ranges use plain hyphens.
- **Real sources only.** Don't add a study, statistic, or quote without a citation that exists. If you're not sure, say so.
- **Nobody is the villain.** People in the book are sometimes right and sometimes wrong. No diagnosing anyone.
- **Plain, direct voice,** with contractions. A network engineer talking to network engineers.
- **Analogies have to teach.** Each one says what it maps to and what it predicts.
- **Keep it fictional.** The people and companies in the book are made up. Please don't add details about your own coworkers, employer, or customers, in a suggestion or in the text.

## What happens next

1. New issues get the `triage` label until they're reviewed.
2. Accepted fixes go into the next release. Typos and corrections ship as a patch version (0.10.1), new or rewritten material as a minor version (0.11.0). The [changelog](CHANGELOG.md) says what changed.
3. If a fix changes the audiobook, that chapter gets re-rendered for the same release.
4. Want credit? Say so in the issue or pull request, and you'll be thanked by your GitHub name in the changelog.

Not every suggestion will be taken, especially ones that change the book's structure or voice, but every one gets read and answered.

## Licensing

By contributing, you agree that your contribution is licensed the same way as the rest of the book: text under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), scripts under MIT. See [LICENSE.md](LICENSE.md).
