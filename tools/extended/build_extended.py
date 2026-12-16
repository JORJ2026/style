#!/usr/bin/env python3
"""Build the extended styles from tools/extended/catalog/*.txt and tools/extended/categories.json.

Each catalog line: slug|en|cn|look|not|material|colour|motion|sound|move|pitfall|uses
Writes styles/<slug>/STYLE.md and styles/<slug>/style.json for every line, and styles/EXTENDED.md (the index).
Run from the library root:  python3 tools/extended/build_extended.py [--check]
--check only validates (unique slugs and names, no clash with library styles, field counts) and writes nothing.
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HERE = os.path.join(ROOT, 'tools', 'extended')
STYLES = os.path.join(ROOT, 'styles')
CATS = json.load(open(os.path.join(HERE, 'categories.json'), encoding='utf-8'))
FILES = {  # catalog file prefix -> category
    '01': 'Edit & Documentary', '02': 'Painting & Illustration', '03': 'Sketch & Board', '04': 'Traditional Crafts',
    '05': 'Print & Printmaking', '06': 'Graphic & Type', '07': 'Line Diagrams', '08': 'Cartoons', '09': 'Games',
    '10': 'Film & Tape', '11': 'Screens & Interfaces', '12': 'Light & Lines', '13': '3D & Miniature',
    '14': 'Instruments & Evidence', '15': 'Data & Maps', '16': 'World Folk Arts', '17': 'Textile & Fibre',
    '18': 'Sculpture & Material', '19': 'Architecture & Space', '20': 'Photography & Optics', '21': 'Stage & Performance',
    '22': 'Natural History', '23': 'Abstract & Generative', '24': 'Period Design', '25': 'Everyday Matter'}
FIELDS = ['slug', 'en', 'cn', 'look', 'not', 'material', 'colour', 'motion', 'sound', 'move', 'pitfall', 'uses']
MARK = 'extended'  # style.json key that marks a style made by this script


def library_styles():
    """Slugs and names of styles not made by this script (the original library and any added by hand)."""
    slugs, names = set(), set()
    for d in os.listdir(STYLES):
        p = os.path.join(STYLES, d, 'style.json')
        if d.startswith('_') or not os.path.isfile(p): continue
        j = json.load(open(p, encoding='utf-8'))
        if j.get(MARK): continue
        slugs.add(d); names.add(j['en'].lower()); names.add(j['cn'])
    return slugs, names


def load():
    rows, bad = [], []
    for f in sorted(os.listdir(os.path.join(HERE, 'catalog'))):
        if not f.endswith('.txt'): continue
        cat = FILES[f[:2]]
        for n, line in enumerate(open(os.path.join(HERE, 'catalog', f), encoding='utf-8'), 1):
            line = line.strip()
            if not line or line.startswith('#'): continue
            parts = [p.strip() for p in line.split('|')]
            if len(parts) != len(FIELDS):
                bad.append(f'{f}:{n}: {len(parts)} fields, expected {len(FIELDS)}'); continue
            r = dict(zip(FIELDS, parts), cat=cat, src=f'{f}:{n}')
            if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', r['slug']): bad.append(f"{r['src']}: bad slug {r['slug']}")
            if 'Fits content like:' not in r['move'] or ':' not in r['move'].split('Fits content like:')[0]:
                bad.append(f"{r['src']}: move needs 'Name: what. Fits content like: …'")
            if '→' not in r['pitfall']: bad.append(f"{r['src']}: pitfall needs 'problem → fix'")
            if len([u for u in r['uses'].split(',') if u.strip()]) != 3: bad.append(f"{r['src']}: uses needs 3 items")
            rows.append(r)
    lib_slugs, lib_names = library_styles()
    seen = {}
    for r in rows:
        for key in (r['slug'], 'en:' + r['en'].lower(), 'cn:' + r['cn']):
            if key in seen: bad.append(f"{r['src']}: duplicate {key} (also {seen[key]})")
            seen[key] = r['src']
        if r['slug'] in lib_slugs: bad.append(f"{r['src']}: slug {r['slug']} is a library style")
        if r['en'].lower() in lib_names or r['cn'] in lib_names: bad.append(f"{r['src']}: name {r['en']} / {r['cn']} is a library style")
    return rows, bad


def sentence(s):
    s = s.strip()
    s = s[:1].upper() + s[1:]
    return s if s.endswith(('.', '!', '?')) else s + '.'


def style_md(r):
    c = CATS[r['cat']]
    name, rest = r['move'].split(':', 1)
    what, fits = rest.split('Fits content like:', 1)
    prob, fix = [x.strip() for x in r['pitfall'].split('→', 1)]
    cam = '\n'.join(f'| {m} | {e} | {s} |' for m, e, s in c['camera'])
    uses = ', '.join(u.strip() for u in r['uses'].split(','))
    return f"""# {r['en']} — Style Prompt

> {sentence(r['look'])}
> References (grammar only): learn from the tradition of {r['en'].lower()} as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

{sentence(r['look'])} A single still must show at least two of these traits at a glance, before any text is read.

It is {r['not'].rstrip('.')}: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

{sentence(r['material'])}

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

{sentence(r['colour'])}

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

{c['type']}

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

{sentence(r['motion'])}

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
{cam}

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. {c['transitions']}

## 7. Sound palette

{sentence(r['sound'])}

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **{name.strip()}.** {sentence(what.strip())} *Fits content like:* {sentence(fits.strip())}
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- {prob[0].upper() + prob[1:]} → {sentence(fix)}
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. {c['engine']} Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: {uses}.

- **Three structures:** {'; '.join(c['structures'])}.
- **Three openings:** {'; '.join(c['openings'])}.
- **Three endings:** {'; '.join(c['endings'])}.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
"""


def style_json(r):
    c = CATS[r['cat']]
    return {'slug': r['slug'], 'num': '', 'en': r['en'], 'cn': r['cn'], 'category_en': r['cat'], 'category_cn': c['cn'],
            'film': '', 'film_cn': '', 'line': sentence(r['look']), 'line_cn': '',
            'uses': [u.strip() for u in r['uses'].split(',')], 'frame_sec': 0, 'dur': 0, MARK: True}


def index_md(rows):
    out = ['# Extended styles · 扩展风格', '',
           f'{len(rows)} styles added to the library as written guides (`STYLE.md` and `style.json`), with no demo film. '
           'Name one in English, in Chinese or by its folder, then read `styles/<folder>/STYLE.md`. '
           'They have no `DEMO.md`: skip the demo step of the workflow.', '',
           f'{len(rows)} 个只有文字指南（`STYLE.md` 与 `style.json`）、没有 demo 片的扩展风格。用英文名、中文名或文件夹名查找，再读 `styles/<文件夹>/STYLE.md`。', '',
           '<!-- generated by tools/extended/build_extended.py from tools/extended/catalog/; do not edit by hand -->', '']
    for cat in FILES.values():
        rs = [r for r in rows if r['cat'] == cat]
        if not rs: continue
        out += [f"## {cat} · {CATS[cat]['cn']} ({len(rs)})", '', '| Style | 风格 | Folder | Good for |', '|---|---|---|---|']
        out += [f"| {r['en']} | {r['cn']} | [`{r['slug']}`]({r['slug']}/STYLE.md) | {', '.join(u.strip() for u in r['uses'].split(','))} |" for r in rs]
        out.append('')
    return '\n'.join(out)


def main():
    rows, bad = load()
    per = {cat: sum(r['cat'] == cat for r in rows) for cat in FILES.values()}
    print(f'{len(rows)} styles; per category: ' + ', '.join(f'{k} {v}' for k, v in per.items() if v))
    if bad:
        print('\n'.join(bad)); sys.exit(1)
    if '--check' in sys.argv: return
    # remove folders this script made before that are no longer in the catalog
    keep = {r['slug'] for r in rows}
    for d in os.listdir(STYLES):
        p = os.path.join(STYLES, d, 'style.json')
        if d not in keep and os.path.isfile(p) and json.load(open(p, encoding='utf-8')).get(MARK):
            for f in os.listdir(os.path.join(STYLES, d)): os.remove(os.path.join(STYLES, d, f))
            os.rmdir(os.path.join(STYLES, d))
    for r in rows:
        d = os.path.join(STYLES, r['slug']); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'STYLE.md'), 'w', encoding='utf-8').write(style_md(r))
        open(os.path.join(d, 'style.json'), 'w', encoding='utf-8').write(json.dumps(style_json(r), ensure_ascii=False, indent=1) + '\n')
    open(os.path.join(STYLES, 'EXTENDED.md'), 'w', encoding='utf-8').write(index_md(rows) + '\n')
    print(f'wrote {len(rows)} styles and styles/EXTENDED.md')


if __name__ == '__main__':
    main()
