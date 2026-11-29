# Treenmun website

Open `index.html` in a browser, or publish this folder on a static host with its paths intact. The site works offline. The [reading sample](reading.html) has 12 chapters with text-size, romanization, and night-paper controls.

## Rebuild

From the repository root, run:

```sh
python3 website/build.py
```

Requires Python 3.9+ and no packages. The builder reads `../vocabulary.md`, the design inventories, `../svg/`, and the templates in `content/`. It writes `index.html`, `reading.html`, and `training.html`, and syncs `assets/glyphs/`; edit the sources rather than those outputs.

- `build.py`: homepage copy and rendering. For example, `[Anna] huumil.` (“Anna is breathing”) renders the borrowed name in brackets, followed by the signs for `huum` and `-il`.
- Root vocabulary cards follow the order in `../vocabulary.md`. To publish a signed root, link its `svg/<root>.svg` in the root table, add the matching entry to `../root-designs.json`, and place the standalone artwork in `../svg/`. The builder uses the inventory to recognize roots in examples; no separate website word list is needed.
- `content/grammar.html`: grammar text and examples (`data-treenmun`, `data-roman`, `data-english`).
- [Training](training.html): guided lessons, a visual atlas, and shuffled practice with missed-question review. `content/training.html` supplies the layout; `content/training-grammar.json` supplies the grammar questions and explanations. The builder embeds the current inventory so the exercises work without a server.
- `content/reading.html`: chapter text. `{{text:([music] sotsaamen) suunil.}}` renders a passage; `{{word:passaamil}}` renders one word. Use `[ … ]` for borrowing, `( … )` for grouping, and `]am` or `)am` to question either unit.
