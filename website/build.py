#!/usr/bin/env python3
"""Refresh a static website from the sibling, approved Treenmun artwork.

The built site itself needs no Python, server, framework, or build step.
"""
from datetime import date
import json
import re
import shutil
import xml.etree.ElementTree as ET
from functools import lru_cache
from html import escape
from html.parser import HTMLParser
from pathlib import Path

BASE = Path(__file__).resolve().parent
SYMBOLS = BASE.parent / "symbols"
LEGACY_SVG = BASE.parent / "svg"
VERSION_DATE = date(2026, 12, 2)
VERSION = VERSION_DATE.strftime("%d.%m.%Y")
TITLE = f"Treenmun, version {VERSION}"
ROOT_DESIGNS = json.loads((SYMBOLS / "designs" / "roots.json").read_text(encoding="utf-8"))
PUNCTUATION = {"ey", "ye"}
MARKERS = {"[": "ka", "]": "tu", "(": "sha", ")": "lo"}
ROOTS_WITHOUT_SOUND = {name for name, design in ROOT_DESIGNS.items() if design.get("sound", name) is None}
ROOT_SIGNS = set(ROOT_DESIGNS) - set(MARKERS.values())
SUFFIXES = json.loads((SYMBOLS / "designs" / "suffixes.json").read_text(encoding="utf-8"))
PROCESS_ENDINGS = {"in", "os", "ok"}
SELECTOR_DESIGNS = json.loads((SYMBOLS / "designs" / "selectors.json").read_text(encoding="utf-8"))
VOCABULARY = {}
ROOT_THEMES = {}
COMPOUNDS = []
VOCABULARY_SIGNS = set()
SELECTORS = []
for filename, sections in [("vocabulary.md", {"Roots", "Bracket markers", "Compounds"}),
                           ("selectors.md", {"Selectors"})]:
    section = theme = None
    for line in (BASE.parent / filename).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            theme = None
        elif section == "Roots" and line.startswith("### "):
            theme = line[4:].strip()
        if section not in sections or not line.startswith(("| ![", "| — |")):
            continue
        form, meaning, etymology = line.split("|")[-4:-1]
        form = form.strip().strip("`")
        if section == "Roots":
            if not theme:
                raise ValueError(f"Root needs a theme heading: {form}")
            ROOT_THEMES.setdefault(theme, []).append(form)
            if line.startswith("| !["):
                if form not in ROOT_SIGNS:
                    raise ValueError(f"Root sign missing from design inventory: {form}")
                VOCABULARY_SIGNS.add(form)
        elif section == "Compounds":
            COMPOUNDS.append(form)
        elif section == "Selectors":
            if line.split("|")[1].strip() != f"![{form}](symbols/selectors/{form}.svg)":
                raise ValueError(f"Expected standalone selector sign for {form}")
            SELECTORS.append(form)
        VOCABULARY[form] = dict(meaning=meaning.strip(), etymology=etymology.strip())
if set(SELECTORS) != set(SELECTOR_DESIGNS):
    raise ValueError("Selector table and symbol design inventory disagree")
ROOTS = [form for forms in ROOT_THEMES.values() for form in forms]
if ROOT_SIGNS - set(ROOTS):
    raise ValueError("Every root design needs a vocabulary entry")
MORPHEME_COUNT = len(ROOTS) + len(SELECTORS) + len(SUFFIXES) + len(MARKERS)
SIGN_COUNT = len(ROOT_SIGNS) + len(SELECTORS) + len(SUFFIXES) + len(MARKERS)
SUFFIX_CATEGORIES = {}
SUFFIX_MEANINGS = {}
category = None
for line in (BASE.parent / "suffixes.md").read_text(encoding="utf-8").splitlines():
    if line.startswith("## "):
        category = None
    elif line.startswith("### "):
        category = line[4:].strip()
    elif line.startswith("| !["):
        _, _, form, meaning, *_ = line.split("|")
        form = form.strip().strip("`")
        if not category or form[1:] in SUFFIX_MEANINGS:
            raise ValueError(f"Expected a unique suffix in a category: {form}")
        SUFFIX_CATEGORIES.setdefault(category, []).append(form)
        SUFFIX_MEANINGS[form[1:]] = meaning.strip()
if {form for forms in SUFFIX_CATEGORIES.values() for form in forms} != set(SUFFIXES):
    raise ValueError("Suffix tables and symbol design inventory disagree")
SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def artwork_sources():
    """Map each public glyph filename to its categorized symbol or legacy artwork."""
    sources = {}
    for category in ("roots", "suffixes", "selectors", "grouping"):
        for path in (SYMBOLS / category).glob("*.svg"):
            sources[path.name] = (path, path.stem)
    for path in LEGACY_SVG.glob("*.svg"):
        if path.stem == "preview" or path.name in sources:
            continue
        sources[path.name] = (path, path.stem)
    return sources


def sprite(sources):
    """Import source paths with per-file IDs and stable public word IDs."""
    definitions = []
    for filename, (path, form_source) in sorted(sources.items()):
        tree = ET.parse(path).getroot()
        ids = {node.attrib["id"]: f"tm-{Path(filename).stem}-{node.attrib['id']}"
               for node in tree.iter() if "id" in node.attrib}
        form = Path(filename).stem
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
        nodes = list(defs) if defs is not None else [
            node for node in tree if node.get("id") == f"tm-word-{form}"
        ]
        if not nodes:
            raise ValueError(f"Missing SVG glyph artwork: {path}")
        definitions.extend(ET.tostring(node, encoding="unicode") for node in nodes)
    return "".join(definitions)


def split_endings(form):
    if not form:
        return ()
    for suffix in SUFFIX_MEANINGS:
        if form.startswith(suffix):
            result = split_endings(form[len(suffix):])
            if result is not None:
                return (suffix,) + result
    return None


@lru_cache(maxsize=None)
def split_word(form):
    """Split a native word into roots and suffixes."""
    roots = sorted(ROOT_SIGNS, key=len, reverse=True)

    def stem(rest):
        for root in roots:
            if rest.startswith(root):
                tail = rest[len(root):]
                result = split_endings(tail)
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
    cells = len(split_word(form)) if category == "root" else 1
    height = 60 if category in ("suffix", "selector") else 80
    width = 40 if category == "bracket" else 60 * cells
    return (f'<svg class="glyph {category}" viewBox="0 0 {width} {height}" aria-hidden="true" '
            f'focusable="false"><use href="#tm-word-{form}"></use></svg>')


def native(form):
    is_selector = form.lower() in SELECTORS
    parts = (form.lower(),) if is_selector else split_word(form.lower())
    stem_parts = tuple(part for part in parts if part not in SUFFIX_MEANINGS)
    stem = "".join(stem_parts)
    meaning = VOCABULARY.get(stem, {}).get("meaning")
    if meaning is None:
        meaning = "; ".join(VOCABULARY[part]["meaning"] for part in stem_parts)
    meaning = "; ".join([meaning] + [SUFFIX_MEANINGS[part] for part in parts if part in SUFFIX_MEANINGS])
    label = escape(f"{form} — {meaning}", quote=True)
    signs = glyph(form.lower(), "selector") if is_selector else "".join(
        glyph(part, "suffix" if part in SUFFIX_MEANINGS else "root") for part in parts)
    return (f'<span class="word" role="img" aria-label="{label}" title="{label}">'
            f'<span class="signs">{signs}</span><span class="roman" aria-hidden="true">{escape(form)}</span></span>')


def bracket(written):
    form = MARKERS[written[0]]
    meaning = VOCABULARY[form]["meaning"]
    signs = glyph(form, "bracket")
    tail = written[1:]
    endings = split_endings(tail)
    if tail and tail != "am" and (
        written[0] != "]" or not endings or endings[0] not in PROCESS_ENDINGS
        or any(ending in PROCESS_ENDINGS | {"an", "en"} for ending in endings[1:])
    ):
        raise ValueError(f"Invalid endings on closing delimiter: {written!r}")
    form += tail
    for ending in endings:
        meaning += "; " + SUFFIX_MEANINGS[ending]
        signs += glyph(ending, "suffix")
    label = escape(f"{written} — {form}, {meaning}", quote=True)
    return (f'<span class="word bracket-word" role="img" aria-label="{label}" title="{label}">'
            f'<span class="signs">{signs}</span><span class="roman" aria-hidden="true">{written}</span></span>')


def render_text(text):
    rendered = []
    separator = ('<svg class="glyph word-separator" viewBox="0 0 20 80" role="img" '
                 'aria-label="Word boundary, spoken ye" focusable="false"><title>Word boundary · ye</title>'
                 '<use href="#tm-word-ye"></use></svg>')
    depth = 0
    for match in re.finditer(r"\[([^\[\]]*)\]([a-z]+)?|\)am\b|[A-Za-z]+|[^\w\s]", text):
        token = match[0]
        borrowed, ending = match.groups()
        if borrowed is not None:
            closing = bracket("]" + (ending or ""))
            rendered.append(f'<span class="loan" aria-label="{escape(token, quote=True)}">{bracket("[")}'
                            f'<span class="english" lang="en">{escape(borrowed)}</span>{closing}</span>')
        elif token in ("(", ")", ")am"):
            depth += 1 if token == "(" else -1
            if depth < 0:
                raise ValueError(f"Unmatched closing parenthesis in {text!r}")
            rendered.append(bracket(token))
        elif token in ("[", "]"):
            raise ValueError(f"Unmatched or nested borrowing bracket in {text!r}")
        elif token == "|":
            rendered.append(separator)
        elif token in ".?!":
            if rendered:
                label = "Sentence dot; optionally spoken ey" if token == "." else "Sentence end"
                end = (f'<svg class="glyph sentence-end" viewBox="0 0 20 80" role="img" aria-label="{label}" '
                       f'focusable="false"><title>{label}</title>'
                       '<use href="#tm-word-ey"></use></svg>')
                rendered[-1] = f'<span class="sentence-tail">{rendered[-1]}{end}</span>'
        elif token.isalpha():
            rendered.append(native(token))
        else:
            rendered.append(escape(token))
    if depth:
        raise ValueError(f"Unclosed expression group in {text!r}")
    return " ".join(rendered)


def graded_chapters():
    lessons = json.loads((BASE / 'content' / 'reading-chapters.json').read_text(encoding='utf-8'))
    chapters, links, seen = [], [], set()
    passages = []
    spoken_roots = ROOT_SIGNS - ROOTS_WITHOUT_SOUND
    inventory = spoken_roots | set(SELECTORS) | set(SUFFIX_MEANINGS) | set(MARKERS.values())
    for number, lesson in enumerate(lessons, 1):
        if not lesson['grammar'] or not lesson['paragraphs'] or len(lesson['paragraphs']) != len(lesson['guide']):
            raise ValueError(f'Incomplete reading lesson {number}')
        title = escape(lesson['title'])
        links.append(f'<li><a href="#chapter-{number}">{title}</a></li>')
        prose = ''.join(f'<p>{render_text(p)}</p>' for p in lesson['paragraphs'])
        passages.append(prose)
        # Count the actual signs in the passage, not the heading, notes or English loans.
        forms = dict.fromkeys(
            form for form in re.findall(r'<use href="#tm-word-([a-z]+)"', prose)
            if form not in PUNCTUATION
        )
        new = [form for form in forms if form not in seen]
        seen.update(forms)
        roots = [form for form in new if form in spoken_roots]
        if not roots:
            raise ValueError(f'No new root in chapter {number}')

        reference = ''
        groups = [('New roots', 'root', spoken_roots), ('New endings', 'suffix', SUFFIX_MEANINGS),
                  ('New selectors', 'selector', SELECTORS), ('New bracket markers', 'bracket', MARKERS.values())]
        for heading, kind, members in groups:
            entries = []
            for form in new:
                if form in members:
                    label = '-' + form if kind == 'suffix' else form
                    meaning = SUFFIX_MEANINGS[form] if kind == 'suffix' else VOCABULARY[form]['meaning']
                    entries.append(f'<dd>{glyph(form, kind)} <code>{label}</code> — {escape(meaning)}</dd>')
            if entries:
                reference += f'<dt>{heading}</dt>' + ''.join(entries)
        grammar = ''.join(f'<li>{escape(note)}</li>' for note in lesson['grammar'])
        guide = ''.join(f'<li>{escape(p)}</li>' for p in lesson['guide'])
        chapters.append(f'<section class="chapter" aria-labelledby="chapter-{number}"><div class="chapter-heading">'
                        f'<span class="chapter-number">{number:02}</span><h2 id="chapter-{number}">{title}</h2></div>'
                        f'<details open class="lesson"><summary>New grammar and roots · {len(seen.intersection(spoken_roots))}/{len(spoken_roots)} roots so far</summary>'
                        f'<dl>{reference}</dl><b>New grammar</b><ul>{grammar}</ul></details>'
                        f'<div class="prose">{prose}</div><details class="sense"><summary>English reading, paragraph by paragraph</summary>'
                        f'<ol>{guide}</ol></details></section>')
    if seen != inventory:
        raise ValueError(f'Reader inventory mismatch: {sorted(inventory ^ seen)}')
    return ''.join(chapters), '<ol>' + ''.join(links) + '</ol>', ''.join(passages)


def reading_page(sources):
    template = (BASE / "content" / "reading.html").read_text(encoding="utf-8")
    template = template.replace("{{DEFINITIONS}}", sprite(sources))
    template = re.sub(r"\{\{text:([^}]+)\}\}", lambda m: render_text(m[1]), template)
    reading = re.sub(r"\{\{word:([^}]+)\}\}", lambda m: native(m[1]), template)
    chapters, contents, prose = graded_chapters()
    reading = reading.replace('{{CHAPTERS}}', chapters).replace('{{CONTENTS}}', contents)
    counts = {
        "CHAPTER_COUNT": chapters.count('<section class="chapter"'),
        "PARAGRAPH_COUNT": prose.count('<p>'),
        "GLYPH_COUNT": prose.count('class="glyph '),
        "NATIVE_COUNT": prose.count('class="word"'),
        "SENTENCE_COUNT": prose.count('class="glyph sentence-end"'),
        "ROOT_COUNT": len(ROOT_SIGNS - ROOTS_WITHOUT_SOUND),
        "SUFFIX_COUNT": len(SUFFIXES),
        "MARKER_COUNT": len(MARKERS),
        "ROOT_SIGN_COUNT": len(ROOT_SIGNS),
        "SELECTOR_COUNT": len(SELECTORS),
        "MORPHEME_COUNT": MORPHEME_COUNT,
        "SIGN_COUNT": SIGN_COUNT,
    }
    for name, count in counts.items():
        reading = reading.replace("{{" + name + "}}", f"{count:,}")
    return reading


def markdown_inline(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escape(text))
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


def sound_inventory():
    specification = (BASE.parent / "treenmun.md").read_text(encoding="utf-8")
    section = specification.split("### Sound inventory\n", 1)[1].split("\n### ", 1)[0].strip()
    blocks = []
    for block in section.split("\n\n"):
        if not block.startswith("|"):
            blocks.append(f"<p>{markdown_inline(block)}</p>")
            continue
        header, _, *rows = [line.strip("|").split("|") for line in block.splitlines()]
        headings = "".join(f'<th scope="col">{markdown_inline(cell.strip())}</th>' for cell in header)
        body = "".join(
            "<tr>" + "".join(f"<td>{markdown_inline(cell.strip())}</td>" for cell in row) + "</tr>"
            for row in rows
        )
        blocks.append(f"<table><thead><tr>{headings}</tr></thead><tbody>{body}</tbody></table>")
    return "\n".join(blocks)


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


def root_card(form):
    item = VOCABULARY[form]
    search = f'{form} {item["meaning"]} {item["etymology"]}'.lower()
    heading = f'<h4>{escape(form)}</h4><p class="small">Romanization only</p>'
    if form in VOCABULARY_SIGNS:
        heading = (f'<div class="vocab-symbol">{native(form)}</div>'
                   f'<h4><a href="assets/glyphs/{form}.svg" title="Open the {form} SVG">{form}</a></h4>')
    if ROOT_DESIGNS.get(form, {}).get("proposed"):
        heading += '<p class="small">Proposed sign</p>'
    return (f'<article class="vocab-card" data-search="{escape(search, quote=True)}">'
            f'{heading}<p>{escape(item["meaning"])}</p>'
            f'<p class="small etymology">Etymology: {markdown_inline(item["etymology"])}</p></article>')


def vocabulary():
    return '\n'.join(
        f'<section class="vocab-theme"><h3>{escape(theme)}</h3>'
        f'<div class="vocabulary-grid">{"".join(root_card(form) for form in forms)}</div></section>'
        for theme, forms in ROOT_THEMES.items()
    )


def training_page():
    items = []
    atlas = []
    groups = [
        ('root', 'Roots', [(form, VOCABULARY[form]['meaning'], form if form in VOCABULARY_SIGNS else None) for form in ROOTS]),
        ('compound', 'Compounds', [(form, VOCABULARY[form]['meaning'], None) for form in COMPOUNDS]),
        ('selector', 'Selectors', [(form, VOCABULARY[form]['meaning'], form) for form in SELECTORS]),
        *(('suffix', f'Suffixes: {category}', [(form, SUFFIX_MEANINGS[form[1:]], form[1:]) for form in forms])
          for category, forms in SUFFIX_CATEGORIES.items()),
        ('marker', 'Spoken bracket markers', [(form, VOCABULARY[form]['meaning'] + f' ({written})', form) for written, form in MARKERS.items()]),
    ]
    for kind, title, entries in groups:
        atlas.append(f'<h3>{escape(title)}</h3><dl class="atlas-grid">')
        for form, meaning, glyph_name in entries:
            sign = f'assets/glyphs/{glyph_name}.svg' if glyph_name else ''
            items.append(dict(form=form, meaning=meaning, kind=kind, sign=sign))
            height = 48 if kind in ('suffix', 'selector') else 64
            image = f'<img src="{sign}" width="48" height="{height}" alt="">' if sign else ''
            atlas.append(f'<div><dt>{image}<code>{escape(form)}</code></dt><dd>{escape(meaning)}</dd></div>')
        atlas.append('</dl>')
    grammar = json.loads((BASE / 'content' / 'training-grammar.json').read_text(encoding='utf-8'))
    payload = json.dumps(dict(items=items, grammar=grammar), ensure_ascii=False).replace('<', r'\u003c')
    template = (BASE / 'content' / 'training.html').read_text(encoding='utf-8')
    return template.replace('{{REFERENCE}}', ''.join(atlas)).replace('{{TRAINING_DATA}}', payload)


def asset_category(filename):
    stem = Path(filename).stem.removeprefix("suffix-").removeprefix("selector-")
    if stem in {suffix.lstrip("-") for suffix in SUFFIXES}:
        return "suffixes"
    if stem in SELECTORS:
        return "selectors"
    if stem in MARKERS.values() or stem in PUNCTUATION:
        return "grouping"
    return "roots"


def rewrite_asset_urls(content, sources):
    def replace(match):
        name = match.group(1)
        stem = Path(name).stem
        category = asset_category(name)
        if category == "suffixes":
            stem = stem.removeprefix("suffix-")
        elif category == "selectors":
            stem = stem.removeprefix("selector-")
        return f"assets/symbols/{category}/{stem}.svg"
    return re.sub(r"assets/glyphs/([^\"']+\.svg)", replace, content)


def sync_symbol_assets(assets, sources):
    source_files = set(sources)
    for category in ("roots", "suffixes", "selectors", "radicals", "grouping"):
        directory = assets / category
        directory.mkdir(parents=True, exist_ok=True)
        names = {name for name in source_files if asset_category(name) == category}
        for path in directory.glob("*.svg"):
            if path.name not in names:
                path.unlink()
        for name in names:
            source, _ = sources[name]
            shutil.copy2(source, directory / name)


def sync_radical_assets(radical_assets):
    radicals = SYMBOLS / "radicals"
    for path in radical_assets.glob("*.svg"):
        if not (radicals / path.name).is_file():
            path.unlink()
    for path in radicals.glob("*.svg"):
        shutil.copy2(path, radical_assets / path.name)


def reading_excerpt(reading):
    prose = reading.split('<div class="prose">', 1)[1]
    paragraphs = re.findall(r"<p>(.*?)</p>", prose, re.DOTALL)
    return "".join(f"<p>{paragraph}</p>" for paragraph in paragraphs[:2])


def index_page(sources, reading):
    grammar = fill_examples((BASE / "content" / "grammar.html").read_text(encoding="utf-8"))
    grammar = grammar.replace("{{SOUND_INVENTORY}}", sound_inventory())
    trio = ''.join(f'<figure>{glyph(form, kind)}<figcaption>{label}<span>{meaning}</span></figcaption></figure>'
                   for form, kind, label, meaning in [("in", "suffix", "-in", "Arise."),
                                                      ("tsen", "root", "tsen", "Change."),
                                                      ("os", "suffix", "-os", "Cease.")])
    excerpt = reading_excerpt(reading)
    brackets = ''.join(
        f'<article class="borrowing-card">{glyph(form, "bracket")}<div>'
        f'<h3><code>{written}</code> · <a href="assets/glyphs/{form}.svg"><code>{form}</code></a></h3>'
        f'<p>{escape(VOCABULARY[form]["meaning"])}</p></div></article>'
        for written, form in MARKERS.items()
    )

    selector_rows = ''.join(
        f'<tr><td>{glyph(form, "selector")}</td><th scope="row"><a href="assets/glyphs/{form}.svg">'
                f'<code>{escape(form)}</code></a></th><td>{escape(VOCABULARY[form]["meaning"])}</td>'
        f'<td>{markdown_inline(VOCABULARY[form]["etymology"])}</td></tr>' for form in SELECTORS
    )
    grammar = grammar.replace('{{SELECTOR_ROWS}}', selector_rows)
    intro_text = '[fear]in. [fear] tsen. [fear]os.'
    introduction = example(intro_text, intro_text, 'Fear arises. Fear changes. Fear ceases.')
    return f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{TITLE}: a small language for thinking with awareness. Explore the script, {len(ROOTS)} roots, grammar, and a long reading sample.">
<meta name="theme-color" content="#f5f1e7">
<title>{TITLE}</title>
<link rel="icon" href="assets/glyphs/treenmun.svg" type="image/svg+xml">
<link rel="stylesheet" href="styles.css"><script src="site.js" defer></script>
</head>
<body id="top">
<a class="skip-link" href="#main">Skip to content</a>
<svg xmlns="http://www.w3.org/2000/svg" class="sprite" aria-hidden="true" focusable="false"><defs>{sprite(sources)}</defs></svg>
<header class="site-header"><div class="container header-inner">
<a class="brand" href="#top" aria-label="{TITLE} — home"><svg class="brand-mark" viewBox="0 0 120 80" aria-hidden="true"><use href="#tm-word-treen"></use><use href="#tm-word-mun" x="60"></use></svg><span>Treenmun<small>version {VERSION}</small></span></a>
<nav aria-label="Main navigation"><a href="#about">About</a><a href="#reading">Reading</a><a href="#vocabulary">Vocabulary</a><a href="#grammar">Grammar</a><a href="training.html">Training</a><a href="changelog.html">Changelog</a><a href="https://github.com/netsuileo/treenmun">GitHub</a></nav>
</div></header>
<main id="main" class="container">
<section class="hero" aria-labelledby="page-title"><div>
<p class="eyebrow">A small language for mindful reflection</p>
<h1 id="page-title">Treenmun, <span>version {VERSION}</span></h1>
<p class="hero-tagline">Thinking with awareness.</p>
<p class="hero-copy">A few roots for the things that happen. A place for any word you need. A language for noticing experience, expressing intention, and speaking with care.</p>
<div class="actions"><a class="button" href="#about">Meet the language</a><a class="button secondary" href="reading.html">Read the script →</a></div>
</div><div class="hero-signs"><div class="sign-trio">{trio}</div><p>Let the language grow through experience.</p></div></section>
<dl class="stats" aria-label="Language at a glance"><div><dt>{len(ROOTS)}</dt><dd>native roots</dd></div><div><dt>{len(SUFFIXES)}</dt><dd>grammar endings</dd></div><div><dt>{len(MARKERS)}</dt><dd>bracket markers</dd></div><div><dt>{len(SELECTORS)}</dt><dd>selectors</dd></div></dl>
<section id="about" class="section"><header class="section-heading"><p class="eyebrow">01 / Introduction</p><h2>A language of unfolding things</h2>
<p class="lede">Treenmun is a Buddhist-inspired constructed language for mindful reflection, everyday conversation, journaling, and compassionate expression. It complements your ordinary language rather than replacing it.</p></header>
<p>Its name joins <code>treen</code>, “attend mindfully,” with <code>mun</code>, “think”: <em>thinking with awareness</em>, pronounced /ˈtreːn.mun/ under the working phonology. Learn a small vocabulary of processes, then borrow other concepts inside <code>[ … ]</code>. Use <code>( … )</code> when a native expression needs to be treated as one unit. You can start using it before learning a large dictionary.</p>
<div class="principles"><article><h3>Processes, not fixed labels</h3><p>Notice what arises, changes, and ceases. Express experience and behavior without turning a moment into a permanent identity.</p></article><article><h3>Relationships, not ownership</h3><p>Describe the guitar being used or the feeling being experienced. Make the relationship explicit rather than relying on a grammatical possessive.</p></article><article><h3>Care, not certainty</h3><p>Distinguish wanting, intending, and acting; distinguish direct observation from inference. Describe harm and relief without declaring an inherent moral essence.</p></article></div>
{introduction}
<p>The default order is <strong>subject–process–object</strong>. Leave out a participant when context supplies it, but keep the others in place.</p>
{example('[Anna] mokil [bread].', '[Anna] mokil [bread].', 'Anna is eating bread.')}
<p class="small">Current core: {MORPHEME_COUNT} morphemes—{len(ROOTS)} native roots, {len(SELECTORS)} selectors, {len(SUFFIXES)} grammar endings, and {len(MARKERS)} bracket markers. There are {SIGN_COUNT} core signs. <code>Tok!</code> affirms: “Yes!” / “Indeed!” Roots, selectors, and bracket markers occupy 60 × 80 cells. Suffixes are 60 × 60 and sit at mid-height beside them. Two-root compounds span 120 × 80; a centered dot marks the end of a sentence.</p></section>
<section id="reading" class="section"><header class="section-heading"><p class="eyebrow">02 / Reading</p><h2>The seed packet</h2><p class="lede">Borrowing corners enclose English words; rounded brackets group native expressions. Turn on romanization in the reader to see <code>[ ]</code> and <code>( )</code> alongside the glyphs.</p></header>
<div class="reading-excerpt">{excerpt}</div>
<p class="small">Boundary signs: <a href="assets/glyphs/ey.svg">the sentence dot (<code>ey</code>)</a> and <a href="assets/glyphs/ye.svg">the explicit word separator (<code>ye</code>)</a>. These are punctuation, outside the core inventory.</p>
<p class="small">Travel with Mara from the baker’s kitchen to a garden across the river. Each lesson adds new roots and puts familiar ones back to work. Each chapter introduces roots and grammar before the passage and offers an English reading afterward. Hover over native words for their readings and morpheme meanings.</p>
<div class="actions"><a class="button" href="reading.html">Open the full reading sample →</a><a class="button secondary" href="#grammar">Understand the structure</a></div></section>
<section id="vocabulary" class="section"><header class="section-heading"><p class="eyebrow">03 / Vocabulary</p><h2>{len(ROOTS)} roots. Many possibilities.</h2><p class="lede">Roots name concepts, experiences, modalities, and processes and can serve flexible grammatical roles. Compounds are head-final: earlier roots describe the final root. {len(ROOT_SIGNS)} roots have signs. Select a linked root name to open its SVG. The <a href="#selectors">selectors</a> have a separate sign table in the grammar guide.</p></header>
<div class="vocab-tools" role="search" aria-label="Filter vocabulary"><div class="field search"><label for="vocab-search">Find a root or meaning</label><input id="vocab-search" type="search" placeholder="Try “think”, “change”, or “mun”…" autocomplete="off" aria-controls="root-list"></div><button class="button secondary" id="reset-search" type="button">Reset</button></div>
<p id="vocab-count" class="vocab-status" role="status" aria-live="polite">{len(ROOTS)} roots</p><noscript><p class="small">All roots are listed below. Filtering is an optional JavaScript enhancement.</p></noscript>
<div id="root-list">{vocabulary()}</div><p id="no-results" class="notice" hidden>No matching roots. Try a different word or reset the filters.</p>

<h3>Reading related signs</h3><p>{native("mol")} (give) and {native("lom")} (receive) mirror the chevron and dot above the same baseline. {native("gos")} (meet) and {native("sul")} (accompany) share an open diamond: look for the solid dot in the first and the open ring in the second. These shared shapes are called radicals; they are not pronounced separately.</p>
<h3 style="margin-top:32px">Borrowing and grouping brackets</h3><div class="borrowing-cards">{brackets}</div>
<p class="small" style="margin-top:18px"><code>-os</code> means cease; <code>suun</code> remains the root for relieving suffering. Native roots are monosyllabic; native words stress the first syllable and distinguish long from short vowels. See <a href="#sound-inventory">the sound inventory</a>.</p></section>
{grammar}
<section id="training" class="section"><p class="eyebrow">05 / Training</p><h2>Put the guide away</h2><p>Can you tell giving from receiving by the sign alone? Read a glyph, recall a meaning, or test what changes when you move a question ending. Practice one topic at a time or mix them in a shuffled round.</p><a class="button" href="training.html">Open the practice desk →</a></section>
</main>
<footer class="site-footer"><div class="container footer-inner"><p><strong>{TITLE}</strong><br>A working language, growing through use.</p><p>Local artwork · No external fonts or services<br><a href="reading.html">Reading sample</a> · <a href="#vocabulary">Vocabulary</a> · <a href="#top">Back to top ↑</a></p></div></footer>
</body></html>
'''


def write_page(filename, content, sources):
    content = (content.replace("{{SITE_TITLE}}", TITLE)
               .replace("{{VERSION}}", VERSION))
    (BASE / filename).write_text(rewrite_asset_urls(content, sources), encoding="utf-8")


def main():
    sources = artwork_sources()
    assets = BASE / "assets" / "symbols"
    sync_symbol_assets(assets, sources)
    sync_radical_assets(assets / "radicals")

    reading = reading_page(sources)
    index = index_page(sources, reading)
    old_assets = BASE / "assets" / "glyphs"
    if old_assets.exists():
        shutil.rmtree(old_assets)
    write_page("index.html", index, sources)
    write_page("reading.html", reading, sources)
    write_page("training.html", training_page(), sources)
    changelog = (BASE / "content" / "changelog.html").read_text(encoding="utf-8")
    write_page("changelog.html", changelog, sources)
    print(f"Built {TITLE}: index.html, reading.html, training.html, changelog.html, and {len(sources)} local SVG assets.")


if __name__ == "__main__":
    main()
