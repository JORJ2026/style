# Letterpress Wood Type — Style Prompt

> Chunky wood-type letters pressed deep into soft cotton paper, ink texture uneven, letters slightly misaligned.
> References (grammar only): learn from the tradition of letterpress wood type as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Chunky wood-type letters pressed deep into soft cotton paper, ink texture uneven, letters slightly misaligned. A single still must show at least two of these traits at a glance, before any text is read.

It is not Swiss motion graphics, not risograph: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Each letter a block with grain showing in the ink; deep debossing with shadow; uneven ink coverage.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Two inks at most on cream cotton paper; colour overlap darkens.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Type that could have been printed with the process: wood type, letterpress grotesques (Archivo Black, Alfa Slab One), typewriter (Courier Prime) or condensed display. Subtitles are printed onto the paper in the ink's own colour.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Blocks locked in a chase, then the press comes down; held prints.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| locked frame on the sheet | a printed page or poster | a statement; a list; a portrait |
| slide across a long print run | repetition; mass production | a crowd; a series; an archive |
| macro push into the ink | the process itself | a key image; a number; texture |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. A new sheet laid on top, a colour pass added, the paper pulled away, a hard cut. No smooth 3D moves.

## 7. Sound palette

Platen press clank, roller squelch, a print shop.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The lock-up.** Letters slide into the chase, the press closes, the sheet lifts. *Fits content like:* A manifesto; an announcement; a list of rules.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Perfect digital edges → Grain, impression and ink voids.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Each ink layer is rendered separately and composited with multiply on a paper texture; mis-registration offsets and ink gain are seeded per sheet. `core/lib.js` handles timing; filmed with `core/render/video.mjs`. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Announcements, Posters, Craft stories.

- **Three structures:** one poster built colour pass by colour pass; a series of prints like a portfolio; a pamphlet read page by page.
- **Three openings:** an uninked block; the press coming down; a crumpled print smoothed flat.
- **Three endings:** the edition number pencilled in; prints pinned to dry in a row; the last sheet slightly misprinted.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
