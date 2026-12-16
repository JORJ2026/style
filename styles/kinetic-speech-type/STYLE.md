# Kinetic Speech Typography — Style Prompt

> Every spoken word appears as type whose size, weight and motion follow the voice's stress and rhythm.
> References (grammar only): learn from the tradition of kinetic speech typography as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Every spoken word appears as type whose size, weight and motion follow the voice's stress and rhythm. A single still must show at least two of these traits at a glance, before any text is read.

It is not text flash cuts, not karaoke captions: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Words set live in DOM, scaled by syllable stress from the voice's timing and loudness.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Black and white with one accent for stressed words.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Typography is the protagonist: choose one or two open-licence families with strong character (Inter, Space Grotesk, Playfair Display, Bebas Neue, Fraunces) and use weight, size and position as the main expressive tools. Subtitles follow the grid.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Words slam, slide and rotate on syllables; the camera turns to follow sentences.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| locked frame on a grid | order; clarity | a statement; a definition; a rule |
| kinetic slide along a line of type | a sentence becoming motion | a quote; a manifesto; a list |
| scale jump from tiny to huge | emphasis; surprise | a key number; a single word |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Cuts on the beat, shapes wiping across, type pushing type out of frame. No photographic dissolves.

## 7. Sound palette

The voice alone, plus tiny impact sounds.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The stress hit.** The most stressed word fills the screen for a beat. *Fits content like:* A famous public-domain speech; a manifesto; a pep talk.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Animating every word the same → Motion must follow the voice.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Layouts are DOM or SVG on a fixed grid; motion is keyed with `core/lib.js` easings. `core/render/readcheck.mjs` checks that every line holds long enough to read. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Speeches, Quotes, Motivation.

- **Three structures:** one sentence, word by word; a numbered list of rules; a dialogue between two typefaces.
- **Three openings:** a single letter; a blank grid lighting up; a word too big for the frame.
- **Three endings:** everything snaps back to the grid; the last word alone; the type drops out of frame.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
