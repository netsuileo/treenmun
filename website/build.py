#!/usr/bin/env python3
"""Refresh a static website from the sibling, approved Treenmun artwork.

The built site itself needs no Python, server, framework, or build step.
"""
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import runpy
import shutil

BASE = Path(__file__).resolve().parent
SOURCE = BASE.parent / "treenmun-svg"
TITLE = "Treenmun, version 26.11.2026"
ART = runpy.run_path(str(SOURCE / "build-reading-sample.py"))
CATALOG = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))["symbols"]


def example(text, roman, english):
    return (f'<div class="example"><div class="example-glyphs">{ART["render_text"](text)}</div>'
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
    roots = [item for item in CATALOG if item["category"] == "root"]
    cards = []
    for index, item in enumerate(roots):
        lesson = 1 if index < 10 else 2
        search = f'{item["form"]} {item["meaning"]}'.lower()
        cards.append(f'<article class="vocab-card" data-lesson="{lesson}" data-search="{escape(search, quote=True)}">'
                     f'<div class="vocab-symbol">{ART["native"](item["form"])}</div>'
                     f'<h3><a href="assets/glyphs/{item["file"]}" title="Open the {item["form"]} SVG">{item["form"]}</a></h3>'
                     f'<p>{escape(item["meaning"])}</p><span class="badge">Lesson {lesson}</span></article>')
    return ''.join(cards)


def build_reading_page():
    reading = (SOURCE / "reading-sample.html").read_text(encoding="utf-8")
    reading = reading.replace('<title>Between rain and lamplight — Treenmun reading specimen</title>',
                              f'<title>Reading sample — {TITLE}</title>')
    reading = reading.replace('<style>', '<link rel="icon" href="assets/glyphs/treenmun.svg" type="image/svg+xml">\n<style>', 1)
    reading = reading.replace('</style>', '.site-return { font: 12px/1.5 system-ui, sans-serif; text-decoration: none; }\n'
                              '.site-return:hover { text-decoration: underline; }\n</style>', 1)
    reading = reading.replace('<span class="toolbar-brand">Treenmun / reading specimen</span>',
                              f'<a class="site-return" href="index.html">← {TITLE}</a>')
    reading = reading.replace('<p class="eyebrow">A long-form study in borrowed words and native signs</p>',
                              f'<p class="eyebrow">{TITLE} · Reading sample</p>')
    reading = reading.replace('<footer>', '<footer><p><a href="index.html#reading">← Back to the language guide</a></p>', 1)
    (BASE / "reading.html").write_text(reading, encoding="utf-8")


def main():
    assets = BASE / "assets" / "glyphs"
    for item in CATALOG:
        shutil.copy2(SOURCE / item["file"], assets / item["file"])
    grammar = fill_examples((BASE / "content" / "grammar.html").read_text(encoding="utf-8"))
    trio = ''.join(f'<figure>{ART["glyph"](word)}<figcaption>{word}<span>{meaning}</span></figcaption></figure>'
                   for word, meaning in [("rang", "Arise."), ("tsen", "Change."), ("shen", "Cease.")])
    excerpt = ''.join(f'<p>{ART["render_text"](text)}</p>' for text in ART["SECTIONS"][0][1][:2])
    borrowing = ''.join(f'<article class="borrowing-card">{ART["glyph"](form, "bracket")}<div><h3><code>{form}</code></h3><p>{meaning}</p></div></article>'
                        for form, meaning in [("ka", "Open a borrowed concept."), ("tu", "Close a borrowed concept.")])
    introduction = example('[[fear]] rang. [[fear]] tsen. [[fear]] shen.',
                           'Ka fear tu rang. Ka fear tu tsen. Ka fear tu shen.',
                           'Fear arises. Fear changes. Fear ceases.')
    html = f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Treenmun, version 26.11.2026: a small language for thinking with awareness. Explore the script, twenty roots, grammar, and a long reading sample.">
<meta name="theme-color" content="#f5f1e7">
<title>{TITLE}</title>
<link rel="icon" href="assets/glyphs/treenmun.svg" type="image/svg+xml">
<link rel="stylesheet" href="styles.css"><script src="site.js" defer></script>
</head>
<body id="top">
<a class="skip-link" href="#main">Skip to content</a>
<svg xmlns="http://www.w3.org/2000/svg" class="sprite" aria-hidden="true" focusable="false"><defs>{ART['DEFINITIONS']}</defs></svg>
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
<dl class="stats" aria-label="Language at a glance"><div><dt>20</dt><dd>native roots</dd></div><div><dt>13</dt><dd>grammar endings</dd></div><div><dt>2</dt><dd>borrowing markers</dd></div><div><dt>35</dt><dd>core morphemes</dd></div></dl>
<section id="about" class="section"><header class="section-heading"><p class="eyebrow">01 / Introduction</p><h2>A language of unfolding things</h2>
<p class="lede">Treenmun is a Buddhist-inspired constructed language for mindful reflection, everyday conversation, journaling, and compassionate expression. It complements your ordinary language rather than replacing it.</p></header>
<p>Its name joins <code>treen</code>, “attend mindfully,” with <code>mun</code>, “think”: <em>thinking with awareness</em>, pronounced /ˈtreːn.mun/ under the working phonology. Learn a small vocabulary of processes, then borrow everything else between <code>ka</code> and <code>tu</code>. You can start using it before learning a large dictionary.</p>
<div class="principles"><article><h3>Processes, not fixed labels</h3><p>Notice what arises, changes, and ceases. Express experience and behavior without turning a moment into a permanent identity.</p></article><article><h3>Relationships, not ownership</h3><p>Describe the guitar being used or the feeling being experienced. Make the relationship explicit rather than relying on a grammatical possessive.</p></article><article><h3>Care, not certainty</h3><p>Distinguish wanting, intending, and acting; distinguish direct observation from inference. Describe harm and relief without declaring an inherent moral essence.</p></article></div>
{introduction}
<p class="small">Current core: 35 morphemes—20 native roots, 13 grammar endings (nine lesson endings and four additional confirmed endings), and two borrowing markers. The script shown here includes the latest equal-height glyphs, enlarged dots, and centered-dot sentence endings.</p></section>
<section id="reading" class="section"><header class="section-heading"><p class="eyebrow">02 / Reading</p><h2>Between rain and lamplight</h2><p class="lede">English words sit inside the opening and closing borrowing signs. Native roots and grammar appear as glyphs, with a centered dot at each sentence ending.</p></header>
<div class="reading-excerpt">{excerpt}</div>
<p class="small">A visual specimen, not an authoritative grammar exercise. The full text has 12 sections and 60 paragraphs; some constructions are exploratory. Hover over native words for their readings and morpheme meanings.</p>
<div class="actions"><a class="button" href="reading.html">Open the full reading sample →</a><a class="button secondary" href="#grammar">Understand the structure</a></div></section>
<section id="vocabulary" class="section"><header class="section-heading"><p class="eyebrow">03 / Vocabulary</p><h2>Twenty roots. Many possibilities.</h2><p class="lede">Roots name experiences, modalities, and processes and can serve flexible grammatical roles. Compounds are head-final: earlier roots describe the final root. Click a root’s name to open its standalone SVG.</p></header>
<div class="vocab-tools" role="search" aria-label="Filter vocabulary"><div class="field search"><label for="vocab-search">Find a root or meaning</label><input id="vocab-search" type="search" placeholder="Try “think”, “change”, or “mun”…" autocomplete="off" aria-controls="root-list"></div><div class="field"><label for="lesson-filter">Lesson</label><select id="lesson-filter" aria-controls="root-list"><option value="all">All roots</option><option value="1">Lesson 1</option><option value="2">Lesson 2</option></select></div><button class="button secondary" id="reset-search" type="button">Reset</button></div>
<p id="vocab-count" class="vocab-status" role="status" aria-live="polite">20 roots</p><noscript><p class="small">All roots are listed below. Filtering is an optional JavaScript enhancement.</p></noscript>
<div id="root-list" class="vocabulary-grid">{vocabulary()}</div><p id="no-results" class="notice" hidden>No matching roots. Try a different word or reset the filters.</p>
<h3 style="margin-top:32px">Two markers keep the vocabulary open</h3><div class="borrowing-cards">{borrowing}</div>
<p class="small" style="margin-top:18px"><code>shen</code> means cease; <code>suun</code> means relieve suffering. They are distinct roots. Native roots are monosyllabic; native words stress the first syllable and distinguish long from short vowels. See <a href="#grammar-pronunciation">word shape</a>.</p></section>
{grammar}
</main>
<footer class="site-footer"><div class="container footer-inner"><p><strong>{TITLE}</strong><br>A working language, growing through use.</p><p>Local artwork · No external fonts or services<br><a href="reading.html">Reading sample</a> · <a href="#vocabulary">Vocabulary</a> · <a href="#top">Back to top ↑</a></p></div></footer>
</body></html>
'''
    (BASE / "index.html").write_text(html, encoding="utf-8")
    build_reading_page()
    print(f'Built {TITLE}: index.html, reading.html, and {len(CATALOG)} local SVG assets.')


if __name__ == "__main__":
    main()
