# Treenmun website

Open `index.html` in a browser, or publish this folder on a static host with its paths intact. The site works offline. The [reading sample](reading.html) has 12 chapters with text-size, romanization, and night-paper controls.

## Rebuild

From the repository root, run:

```sh
python3 website/build.py
```

Requires Python 3.9+ and no packages. The builder reads `../vocabulary.md`, `../selectors.md`, the design inventories, `../svg/`, and the templates in `content/`. It writes `index.html`, `reading.html`, and `training.html`, and syncs `assets/glyphs/`; edit the sources rather than those outputs.

- `build.py`: homepage copy and rendering. For example, `[Anna] sotsaamil sot.` (“Anna is hearing a sound”) renders the borrowed name, the signs for `sotsaam` and `-il`, then the bare native object `sot`. Ordinary clauses use SVO order without a noun marker.
- Root vocabulary cards follow the order in `../vocabulary.md`. To publish a signed root, link its `svg/<root>.svg` in the root table, add the matching entry to `../root-designs.json`, and place the standalone artwork in `../svg/`. The builder uses the inventory to recognize roots in examples; no separate website word list is needed.
- The guide and trainer use the `## Selectors` table in `../selectors.md`, in table order. Each row links a 60 × 80 `svg/selector-<form>.svg` whose `<defs>` exports `word-<form>`.
- `content/grammar.html`: grammar text and examples (`data-treenmun`, `data-roman`, `data-english`). Keep `.` for the sentence dot; optional spoken `ey` (short `e` plus a `y` glide) takes the place of a pause. Use spoken `ye` between native words when pauses or intonation aren’t enough. When explicitly written, put a spaced ` | ` in both `data-treenmun` and `data-roman`, as in `Mun | rang.`. The renderer should use `../svg/ye.svg` for the single vertical stroke, with inline tooltips explaining the spoken forms on the stroke and sentence dot. Neither form marks part of speech or belongs in the core morpheme inventory.
- [Training](training.html): guided lessons, a visual atlas, and shuffled practice with missed-question review. `content/training.html` supplies the layout; `content/training-grammar.json` supplies the grammar questions and explanations. The builder embeds the current inventory so the exercises work without a server.
- `content/reading-chapters.json`: ordered lessons with grammar notes, Treenmun paragraphs, and matching English readings. The builder uses the signs actually rendered in each passage to list new roots, endings, selectors, and bracket markers. It rejects chapters without a new root and readers that omit any core form.
- `content/reading.html`: layout, chapter navigation, and offline reading controls.
