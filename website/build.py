#!/usr/bin/env python3
"""Refresh a static website from the sibling, approved Treenmun artwork.

The built site itself needs no Python, server, framework, or build step.
"""
import json
import re
import shutil
import xml.etree.ElementTree as ET
from functools import lru_cache
from html import escape
from html.parser import HTMLParser
from pathlib import Path

BASE = Path(__file__).resolve().parent
SOURCE = BASE.parent / "svg"
TITLE = "Treenmun, version 26.11.2026"
ROOT_DESIGNS = json.loads((BASE.parent / "root-designs.json").read_text(encoding="utf-8"))
MARKERS = {"[": "ka", "]": "tu", "(": "sha", ")": "lo"}
ROOTS = {form: design for form, design in ROOT_DESIGNS.items() if form not in MARKERS.values()}
SUFFIXES = json.loads((BASE.parent / "suffix-designs.json").read_text(encoding="utf-8"))
VOCABULARY = {}
for line in (BASE.parent / "vocabulary.md").read_text(encoding="utf-8").splitlines():
    if line.startswith("| !["):
        form, meaning, etymology = line.split("|")[-4:-1]
        form = form.strip().strip("`")
        VOCABULARY[form] = dict(form=form, meaning=meaning.strip(), etymology=etymology.strip(), file=f"{form}.svg")
if set(ROOTS) - VOCABULARY.keys():
    raise ValueError("Every root design needs a vocabulary entry")
SUFFIX_MEANINGS = dict(en="construct a relationship", an="view through the root’s perspective", ek="logical negation", om="possibility",
    us="intention", il="ongoing aspect", at="completed aspect", am="inquiry towards the marked element",
    ed="direct observation", ir="inference", ov="counteract or prevent", er="semantic opposite",
    ul="undo effects", um="absence / without")
SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def sprite():
    """Import source paths with per-file IDs and stable public word IDs."""
    definitions = []
    for path in sorted(SOURCE.glob("*.svg")):
        if path.stem == "preview":
            continue
        tree = ET.parse(path).getroot()
        ids = {node.attrib["id"]: f"tm-{path.stem}-{node.attrib['id']}"
               for node in tree.iter() if "id" in node.attrib}
        form = path.stem.removeprefix("suffix-")
        ids[f"word-{form}"] = f"tm-word-{form}"
        for node in tree.iter():
            for key, value in list(node.attrib.items()):
                if key == "id":
                    value = ids[value]
                elif value.startswith("#") and value[1:] in ids:
                    value = "#" + ids[value[1:]]
                else:
                    for old, new in ids.items():
                        value = value.replace(f"url(#{old})", f"url(#{new})")
                node.set(key, value)
        defs = tree.find(f"{{{SVG_NS}}}defs")
        if defs is None:
            raise ValueError(f"Missing SVG definitions: {path}")
        definitions.extend(ET.tostring(node, encoding="unicode") for node in defs)
    return "".join(definitions)


@lru_cache(maxsize=None)
def split_word(form):
    """Split a native word into roots and suffixes."""
    roots = sorted(ROOTS, key=len, reverse=True)
    suffixes = [key.lstrip("-") for key in SUFFIXES]

    def endings(rest):
        if not rest:
            return ()
        for suffix in suffixes:
            if rest.startswith(suffix):
                result = endings(rest[len(suffix):])
                if result is not None:
                    return (suffix,) + result
        return None

    def stem(rest):
        for root in roots:
            if rest.startswith(root):
                tail = rest[len(root):]
                result = endings(tail)
                if result is None:
                    result = stem(tail)
                if result is not None:
                    return (root,) + result
        return None


    result = stem(form)
    if result is None:
        raise ValueError(f"Unknown native word: {form}")
    return result


def glyph(form, category="root"):
    width = 128 * len(split_word(form)) if form in VOCABULARY and category != "bracket" else 128
    return (f'<svg class="glyph {category}" viewBox="0 0 {width} 128" aria-hidden="true" '
            f'focusable="false"><use href="#tm-word-{form}"></use></svg>')


def native(form):
    parts = split_word(form.lower())
    stem_parts = tuple(part for part in parts if part not in SUFFIX_MEANINGS)
    stem = "".join(stem_parts)
    meaning = VOCABULARY.get(stem, {}).get("meaning")
    if meaning is None:
        meaning = "; ".join(VOCABULARY[part]["meaning"] for part in stem_parts)
    meaning = "; ".join([meaning] + [SUFFIX_MEANINGS[part] for part in parts if part in SUFFIX_MEANINGS])
    label = escape(f"{form} — {meaning}", quote=True)
    signs = "".join(glyph(part, "suffix" if part in SUFFIX_MEANINGS else "root") for part in parts)
    return (f'<span class="word" role="img" aria-label="{label}" title="{label}">'
            f'<span class="signs">{signs}</span><span class="roman" aria-hidden="true">{escape(form)}</span></span>')


def bracket(written):
    form = MARKERS[written[0]]
    meaning = VOCABULARY[form]["meaning"]
    signs = glyph(form, "bracket")
    if written.endswith("am"):
        form += "am"
        meaning += "; " + SUFFIX_MEANINGS["am"]
        signs += glyph("am", "suffix")
    label = escape(f"{written} — {form}, {meaning}", quote=True)
    return (f'<span class="word bracket-word" role="img" aria-label="{label}" title="{label}">'
            f'<span class="signs">{signs}</span><span class="roman" aria-hidden="true">{written}</span></span>')


def render_text(text):
    rendered = []
    end = ('<svg class="glyph sentence-end" viewBox="0 0 40 128" role="img" aria-label="Sentence end" '
           'focusable="false"><circle cx="20" cy="64" r="7" fill="currentColor" stroke="none"></circle></svg>')
    depth = 0
    for match in re.finditer(r"\[([^\[\]]*)\](am\b)?|\)am\b|[A-Za-z]+|[^\w\s]", text):
        token = match[0]
        borrowed, ending = match.groups()
        if borrowed is not None:
            closing = bracket("]am" if ending else "]")
            rendered.append(f'<span class="loan" aria-label="{escape(token, quote=True)}">{bracket("[")}'
                            f'<span class="english" lang="en">{escape(borrowed)}</span>{closing}</span>')
        elif token in ("(", ")", ")am"):
            depth += 1 if token == "(" else -1
            if depth < 0:
                raise ValueError(f"Unmatched closing parenthesis in {text!r}")
            rendered.append(bracket(token))
        elif token in ("[", "]"):
            raise ValueError(f"Unmatched or nested borrowing bracket in {text!r}")
        elif token in ".?!":
            if rendered:
                rendered[-1] = f'<span class="sentence-tail">{rendered[-1]}{end}</span>'
        elif token.isalpha():
            rendered.append(native(token))
        else:
            rendered.append(escape(token))
    if depth:
        raise ValueError(f"Unclosed expression group in {text!r}")
    return " ".join(rendered)


def reading_page():
    template = (BASE / "content" / "reading.html").read_text(encoding="utf-8")
    template = template.replace("{{DEFINITIONS}}", sprite())
    template = re.sub(r"\{\{text:([^}]+)\}\}", lambda m: render_text(m[1]), template)
    reading = re.sub(r"\{\{word:([^}]+)\}\}", lambda m: native(m[1]), template)
    glyph_count = reading.count('class="glyph ')
    counts = {
        "GLYPH_COUNT": glyph_count,
        "NATIVE_COUNT": reading.count('class="word"'),
        "SENTENCE_COUNT": reading.count('class="glyph sentence-end"'),
        "ROOT_COUNT": len(ROOTS),
        "SUFFIX_COUNT": len(SUFFIXES),
        "MARKER_COUNT": len(MARKERS),
        "CORE_COUNT": len(ROOTS) + len(SUFFIXES) + len(MARKERS),
    }
    for name, count in counts.items():
        reading = reading.replace("{{" + name + "}}", f"{count:,}")
    return reading


def markdown_inline(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escape(text))
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


def example(text, roman, english):
    return (f'<div class="example"><div class="example-glyphs">{render_text(text)}</div>'
            f'<p class="example-roman"><code>{escape(roman)}</code></p>'
            f'<p class="example-translation">{escape(english)}</p></div>')


class ExampleAttributes(HTMLParser):
    def handle_starttag(self, tag, attrs):
        self.attributes = dict(attrs)


def fill_examples(fragment):
    def replace(match):
        parser = ExampleAttributes()
        parser.feed(match[0])
        attrs = parser.attributes
        return example(attrs["data-treenmun"], attrs["data-roman"], attrs["data-english"])
    return re.sub(r'<div class="example" data-treenmun="[^"]*"[^>]*></div>', replace, fragment)


def vocabulary():
    cards = []
    for form in ROOTS:
        item = VOCABULARY[form]
        search = f'{form} {item["meaning"]} {item["etymology"]}'.lower()
        cards.append(f'<article class="vocab-card" data-search="{escape(search, quote=True)}">'
                     f'<div class="vocab-symbol">{native(form)}</div>'
                     f'<h3><a href="assets/glyphs/{item["file"]}" title="Open the {form} SVG">{form}</a></h3>'
                     f'<p>{escape(item["meaning"])}</p>'
                     f'<p class="small etymology">Etymology: {markdown_inline(item["etymology"])}</p></article>')
    return ''.join(cards)


def main():
    assets = BASE / "assets" / "glyphs"
    assets.mkdir(parents=True, exist_ok=True)
    source_files = {path.name for path in SOURCE.glob("*.svg")}
    for path in assets.glob("*.svg"):
        if path.name not in source_files:
            path.unlink()
    for name in sorted(source_files):
        shutil.copy2(SOURCE / name, assets / name)
    reading = reading_page()
    grammar = fill_examples((BASE / "content" / "grammar.html").read_text(encoding="utf-8"))
    trio = ''.join(f'<figure>{glyph(word)}<figcaption>{word}<span>{meaning}</span></figcaption></figure>'
                   for word, meaning in [("rang", "Arise."), ("tsen", "Change."), ("shen", "Cease.")])
    excerpt = "".join(f"<p>{paragraph}</p>" for paragraph in
                      re.findall(r"<p>(.*?)</p>", reading.split('<div class="prose">', 1)[1], re.DOTALL)[:2])
    brackets = ''.join(
        f'<article class="borrowing-card">{glyph(form, "bracket")}<div>'
        f'<h3><code>{written}</code> · <a href="assets/glyphs/{form}.svg"><code>{form}</code></a></h3>'
        f'<p>{escape(VOCABULARY[form]["meaning"])}</p></div></article>'
        for written, form in MARKERS.items()
    )
    intro_text = '[fear] rang. [fear] tsen. [fear] shen.'
    introduction = example(intro_text, intro_text, 'Fear arises. Fear changes. Fear ceases.')
    html = f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Treenmun, version 26.11.2026: a small language for thinking with awareness. Explore the script, {len(ROOTS)} roots, grammar, and a long reading sample.">
<meta name="theme-color" content="#f5f1e7">
<title>{TITLE}</title>
<link rel="icon" href="assets/glyphs/treenmun.svg" type="image/svg+xml">
<link rel="stylesheet" href="styles.css"><script src="site.js" defer></script>
</head>
<body id="top">
<a class="skip-link" href="#main">Skip to content</a>
<svg xmlns="http://www.w3.org/2000/svg" class="sprite" aria-hidden="true" focusable="false"><defs>{sprite()}</defs></svg>
<header class="site-header"><div class="container header-inner">
<a class="brand" href="#top" aria-label="Treenmun, version 26.11.2026 — home"><svg class="brand-mark" viewBox="0 0 256 128" aria-hidden="true"><use href="#tm-word-treenmun"></use></svg><span>Treenmun<small>version 26.11.2026</small></span></a>
<nav aria-label="Main navigation"><a href="#about">About</a><a href="#reading">Reading</a><a href="#vocabulary">Vocabulary</a><a href="#grammar">Grammar</a></nav>
</div></header>
<main id="main" class="container">
<section class="hero" aria-labelledby="page-title"><div>
<p class="eyebrow">A small language for mindful reflection</p>
<h1 id="page-title">Treenmun, <span>version 26.11.2026</span></h1>
<p class="hero-tagline">Thinking with awareness.</p>
<p class="hero-copy">A few roots for the things that happen. A place for any word you need. A language for noticing experience, expressing intention, and speaking with care.</p>
<div class="actions"><a class="button" href="#about">Meet the language</a><a class="button secondary" href="reading.html">Read the script →</a></div>
</div><div class="hero-signs"><div class="sign-trio">{trio}</div><p>Let the language grow through experience.</p></div></section>
<dl class="stats" aria-label="Language at a glance"><div><dt>{len(ROOTS)}</dt><dd>native roots</dd></div><div><dt>{len(SUFFIXES)}</dt><dd>grammar endings</dd></div><div><dt>{len(MARKERS)}</dt><dd>bracket markers</dd></div><div><dt>{len(ROOTS) + len(SUFFIXES) + len(MARKERS)}</dt><dd>core morphemes</dd></div></dl>
<section id="about" class="section"><header class="section-heading"><p class="eyebrow">01 / Introduction</p><h2>A language of unfolding things</h2>
<p class="lede">Treenmun is a Buddhist-inspired constructed language for mindful reflection, everyday conversation, journaling, and compassionate expression. It complements your ordinary language rather than replacing it.</p></header>
<p>Its name joins <code>treen</code>, “attend mindfully,” with <code>mun</code>, “think”: <em>thinking with awareness</em>, pronounced /ˈtreːn.mun/ under the working phonology. Learn a small vocabulary of processes, then borrow other concepts inside <code>[ … ]</code>. Use <code>( … )</code> when a native expression needs to be treated as one unit. You can start using it before learning a large dictionary.</p>
<div class="principles"><article><h3>Processes, not fixed labels</h3><p>Notice what arises, changes, and ceases. Express experience and behavior without turning a moment into a permanent identity.</p></article><article><h3>Relationships, not ownership</h3><p>Describe the guitar being used or the feeling being experienced. Make the relationship explicit rather than relying on a grammatical possessive.</p></article><article><h3>Care, not certainty</h3><p>Distinguish wanting, intending, and acting; distinguish direct observation from inference. Describe harm and relief without declaring an inherent moral essence.</p></article></div>
{introduction}
<p class="small">Current core: {len(ROOTS) + len(SUFFIXES) + len(MARKERS)} morphemes—{len(ROOTS)} native roots, {len(SUFFIXES)} grammar endings, and {len(MARKERS)} bracket markers. <code>Tok!</code> affirms: “Yes!” / “Indeed!” The script shown here includes the latest equal-height glyphs, enlarged dots, and centered-dot sentence endings.</p></section>
<section id="reading" class="section"><header class="section-heading"><p class="eyebrow">02 / Reading</p><h2>Between rain and lamplight</h2><p class="lede">Borrowing corners enclose English words; rounded brackets group native expressions. Turn on romanization in the reader to see <code>[ ]</code> and <code>( )</code> alongside the glyphs.</p></header>
<div class="reading-excerpt">{excerpt}</div>
<p class="small">A visual specimen, not an authoritative grammar exercise. The full text has 12 sections and 60 paragraphs; some constructions are exploratory. Hover over native words for their readings and morpheme meanings.</p>
<div class="actions"><a class="button" href="reading.html">Open the full reading sample →</a><a class="button secondary" href="#grammar">Understand the structure</a></div></section>
<section id="vocabulary" class="section"><header class="section-heading"><p class="eyebrow">03 / Vocabulary</p><h2>{len(ROOTS)} roots. Many possibilities.</h2><p class="lede">Roots name concepts, experiences, modalities, and processes and can serve flexible grammatical roles. Compounds are head-final: earlier roots describe the final root. Click a root’s name to open its standalone SVG.</p></header>
<div class="vocab-tools" role="search" aria-label="Filter vocabulary"><div class="field search"><label for="vocab-search">Find a root or meaning</label><input id="vocab-search" type="search" placeholder="Try “think”, “change”, or “mun”…" autocomplete="off" aria-controls="root-list"></div><button class="button secondary" id="reset-search" type="button">Reset</button></div>
<p id="vocab-count" class="vocab-status" role="status" aria-live="polite">{len(ROOTS)} roots</p><noscript><p class="small">All roots are listed below. Filtering is an optional JavaScript enhancement.</p></noscript>
<div id="root-list" class="vocabulary-grid">{vocabulary()}</div><p id="no-results" class="notice" hidden>No matching roots. Try a different word or reset the filters.</p>
<h3 style="margin-top:32px">Borrowing and grouping brackets</h3><div class="borrowing-cards">{brackets}</div>
<p class="small" style="margin-top:18px"><code>shen</code> means cease; <code>suun</code> means relieve suffering. They are distinct roots. Native roots are monosyllabic; native words stress the first syllable and distinguish long from short vowels. See <a href="#grammar-pronunciation">word shape</a>.</p></section>
{grammar}
</main>
<footer class="site-footer"><div class="container footer-inner"><p><strong>{TITLE}</strong><br>A working language, growing through use.</p><p>Local artwork · No external fonts or services<br><a href="reading.html">Reading sample</a> · <a href="#vocabulary">Vocabulary</a> · <a href="#top">Back to top ↑</a></p></div></footer>
</body></html>
'''
    (BASE / "index.html").write_text(html, encoding="utf-8")
    (BASE / "reading.html").write_text(reading, encoding="utf-8")
    print(f'Built {TITLE}: index.html, reading.html, and {len(source_files)} local SVG assets.')


if __name__ == "__main__":
    main()
