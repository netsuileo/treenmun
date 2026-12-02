# Treenmun website

Open `index.html` in a browser, or publish this folder on a static host with its paths intact. The site works offline. The [reading sample](reading.html) follows Mara’s day in 21 chapters with text-size, romanization, and night-paper controls. The [changelog](changelog.html) records vocabulary and grammar changes from Git history.

## Rebuild

From the repository root, run:

```sh
python3 website/build.py
```

Requires Python 3.9+ and no packages. The builder reads the language tables, `../symbols/` design inventories and categorized SVGs, and templates in `content/`. It writes `index.html`, `reading.html`, and `training.html`, and syncs the categorized `assets/symbols/` folders; edit the sources rather than those outputs.

- `build.py`: homepage copy and rendering. For example, `[Anna] sotsaamil sot.` (“Anna is hearing a sound”) renders the borrowed name, the signs for `sotsaam` and `-il`, then the bare native object `sot`. Ordinary clauses use SVO order without a noun marker.
- Root vocabulary cards follow the theme headings and order in `../vocabulary.md`; root, suffix, selector, grouping, and radical artwork is maintained under `../symbols/` and copied into the matching `assets/symbols/` category.
- `content/grammar.html`: grammar text and examples (`data-treenmun`, `data-roman`, `data-english`). Keep `.` for the sentence dot; optional spoken `ey` (short `e` plus a `y` glide) takes the place of a pause. Use spoken `ye` between native words when pauses or intonation aren’t enough. When explicitly written, put a spaced ` | ` in both `data-treenmun` and `data-roman`, as in `Mun | rang.`. The renderer uses the categorized symbol artwork where available, with inline tooltips explaining the spoken forms on the stroke and sentence dot. Neither form marks part of speech or belongs in the core morpheme inventory.
- [Training](training.html): guided lessons, a visual atlas, and shuffled practice with missed-question review. `content/training.html` supplies the layout; `content/training-grammar.json` supplies the grammar questions and explanations. The builder embeds the current inventory so the exercises work without a server.
- `content/reading-chapters.json`: ordered lessons with grammar notes, Treenmun paragraphs, and matching English readings. The builder uses the signs actually rendered in each passage to list new roots, endings, selectors, and bracket markers. It rejects chapters without a new root and readers that omit any core form.
- `content/reading.html`: layout, chapter navigation, and offline reading controls.

The release date is set in `build.py`. Update `content/changelog.html` when recording a new release.
