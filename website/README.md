# Treenmun, version 26.11.2026

A simple, offline-ready static website using the latest Treenmun glyphs.

## Open it

Open **`index.html`** in a browser. No installation, build step, server, or internet connection is required.

- **About:** a short introduction, design principles, and a first example.
- **Reading:** a short excerpt and a link to **`reading.html`**, the full 12-section, 60-paragraph sample. The full reader keeps its text-size, romanization, and night-mode controls.
- **Vocabulary:** all 20 roots, their current glyphs and meanings, lesson labels, and the two borrowing markers. Optional local JavaScript filters by root, meaning, or lesson. All vocabulary remains visible without JavaScript.
- **Grammar:** word order, borrowing, nine lesson endings, suffix order, relational descriptions, pronunciation, and four additional confirmed endings: `-ov`, `-er`, `-ul`, and `-um`. The eight lesson VC pronunciations other than `-en` remain provisional, and generalized suffix scope remains a proposal.

The core contains **35 morphemes: 20 native roots + 13 grammar endings + 2 borrowing markers**. The 13 endings comprise nine lesson endings and four additional confirmed endings; the additional four are not counted twice.

The website title is **Treenmun, version 26.11.2026**. Native glyph examples use the enlarged dots, equal root/suffix heights, and centered-dot sentence endings. The longer reading sample is marked as a visual specimen with exploratory constructions, not a normative grammar exercise.

## Files

- `index.html`: introduction and references.
- `reading.html`: the full reading sample, with navigation back to the guide.
- `styles.css`: responsive main-page styles and print layout.
- `site.js`: optional vocabulary search/filter behavior; no network requests.
- `assets/glyphs/`: 40 local standalone SVGs, including compound examples. `mensaam.svg` and `wensaam.svg` combine unchanged local root definitions with namespaced IDs.
- `content/grammar.html`: editable grammar-reference fragment used by the optional builder.
- `build.py`: optional refresh script.

No external fonts, services, package dependencies, analytics, or runtime fetching are used. Website rebuilds do not modify the source language description, PNG artwork, or glyph-generation files outside this folder. Those sources are maintained separately, including the confirmation of the four additional endings.

## Publish

Upload the whole folder to any static web host, keeping the relative paths intact. `index.html` is the entry point. No backend or routing configuration is needed.

## Optional refresh

The optional builder currently points to `../treenmun-svg/`, which is absent from this checkout. Regeneration is blocked until that source directory (including `build-reading-sample.py`, `manifest.json`, and `reading-sample.html`) is available. The static pages and local SVGs have been updated directly for the modality semantics: `men` = sight, visual modality; `wen` = sound, auditory modality; `saam` = experience, perceive, feel. Verbs use `mensaam` (see) and `wensaam` (hear, not inherently intentional listening), with endings following the complete compound. The modality root cards still show single root signs. PNG previews have not been refreshed.

When the source directory is restored, ensure its vocabulary and reading examples use these semantics before rebuilding:

```sh
python3 build.py
```

This uses only Python's standard library, copies the approved SVGs, and rebuilds the two HTML pages. It does not regenerate or change the source glyphs. Preserve main-page content edits in `build.py` and grammar edits in `content/grammar.html`; changes made directly to generated HTML will be replaced on rebuild. The built website remains fully functional without that sibling folder or Python.
