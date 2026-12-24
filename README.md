# AI guidance

Short, practical guides for using AI on environmental evidence, policy, data and reports. Each one gives you instructions to paste into Copilot, Claude, ChatGPT or a similar tool, prompts to try, and what a person must still check.

> **Status:** drafts, December 2026. None of the guides has been tested against a plain prompt yet.

| I need to | Instructions |
|---|---|
| Edit a report I have written | [edit-a-report](guides/edit-a-report/instructions.md) |
| Review evidence on an environmental question | [review-evidence](guides/review-evidence/instructions.md) |
| Analyse a policy question | [policy-question](guides/policy-question/instructions.md) |
| Assess an AI tool used in decisions | [assess-ai-tool](guides/assess-ai-tool/instructions.md) |
| Check a data analysis | [check-analysis](guides/check-analysis/instructions.md) |
| Design or review a data system | [design-data-system](guides/design-data-system/instructions.md) |
| Capture what an experienced colleague knows | [share-experience](guides/share-experience/instructions.md) |

New to this? Read [how to set up a guide](setup.qmd).

## What is where

- `guides/<name>/instructions.md`: the text to paste.
- `guides/<name>/index.qmd`: the web page.
- `guides/<name>/files/`: templates and extra references.
- [`CHANGELOG.md`](CHANGELOG.md): the shared history of every guide, back to the first drafts in the original repositories. The website's Changes page shows the same file.
- `shared/`: rules and checks used by several guides.
- `shared/analytics.html`: visitor statistics (GoatCounter).
- `theme-light.scss` and `theme-dark.scss`: the colours for each mode. `theme.scss` holds everything else about how the site looks.
- `scripts/build_downloads.py`: makes the Word, text and skill downloads, and stops the build if a guide passes 8,000 characters, its ground rules drift from the shared copy, or its version has no changelog entry.

## Change a guide

1. Edit `instructions.md`. Before adding a line, ask whether a good model would already do it.
2. If the change is to the ground rules, edit `shared/ground-rules.md` and copy it into each guide.
3. Update `guide-version` in `index.qmd` and add an entry at the top of the shared `CHANGELOG.md`, under the date. Start it with `<a id="<name>-<version>"></a>` so the guide's page can link to it, and add the version to the table. The build stops if the entry is missing.
4. Run `quarto preview` to check the page. You need [Quarto](https://quarto.org) and Python 3.

Versions use `0.x` until a guide has been tested on real work.

## Licence

[CC BY 4.0](LICENSE). Reuse and adapt with credit to Kit Macleod. The font in `fonts/` has its own licence, the SIL Open Font License.
