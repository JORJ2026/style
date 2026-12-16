# Elementary Cellular Automata — Style Prompt

> Rows of black and white cells computed one generation per line, triangles and chaos cascading down the page.
> References (grammar only): learn from the tradition of elementary cellular automata as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Rows of black and white cells computed one generation per line, triangles and chaos cascading down the page. A single still must show at least two of these traits at a glance, before any text is read.

It is not life-like automaton, not pixel art: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

A 1D rule applied row by row on a pixel grid; each frame adds a row.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Black and white, one accent for the current row.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Minimal type that does not compete with the system: a geometric or grotesk sans (Inter, Space Grotesk, IBM Plex Sans) small and precise, or none at all with the idea carried by motion. Subtitles off to one side.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

The pattern unrolls downward at a steady tick.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| locked frame on the system | watching a rule play out | emergence; growth; balance |
| infinite zoom | self-similarity | scale; recursion; depth |
| parameter sweep | one variable changed | cause and effect; a threshold |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. The system itself morphs: parameters change, rules switch, patterns dissolve into the next. No unrelated cuts.

## 7. Sound palette

Clicks per generation, a low drone.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The rule swap.** The same first row under a different rule makes a different world. *Fits content like:* Simple rules, complex results; computation; nature's patterns.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Smooth gradients → Strict cells.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Everything is a deterministic function of time and a seed: shaders or canvas loops in C-like tight code; heavy simulation precomputed to a JSON or binary the page plays back. Keep the seed in the project. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Maths, Computing, Complexity.

- **Three structures:** one rule, increasing complexity; order to chaos to new order; variations on a theme.
- **Three openings:** a single cell or point; noise; the final pattern, then its rule.
- **Three endings:** the system settles to rest; the pattern loops seamlessly; the rule written as text.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
