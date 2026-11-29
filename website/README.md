# Treenmun website

Open `index.html` in a browser, or publish this folder on a static host with its paths intact. The site works offline. The [reading sample](reading.html) has 12 chapters with text-size, romanization, and night-paper controls.

## Rebuild

From the repository root, run:

```sh
python3 website/build.py
```

Requires Python 3.9+ and no packages. The builder reads `../vocabulary.md`, the design inventories, `../svg/`, and the templates in `content/`. It writes `index.html`, `reading.html`, and syncs `assets/glyphs/`; edit the sources rather than those outputs.

- `build.py`: homepage copy and rendering.
- `content/grammar.html`: grammar text and examples (`data-treenmun`, `data-roman`, `data-english`).
- `content/reading.html`: chapter text. `{{text:([music] sotsaamen) suunil.}}` renders a passage; `{{word:passaamil}}` renders one word. Use `[ … ]` for borrowing, `( … )` for grouping, and `]am` or `)am` to question either unit.
