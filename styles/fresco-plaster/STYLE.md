# Fresco on Plaster — Style Prompt

> Earth pigments soaked into rough lime plaster, faded edges, cracks and the visible seams of each day's work.
> References (grammar only): learn from the tradition of fresco on plaster as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Earth pigments soaked into rough lime plaster, faded edges, cracks and the visible seams of each day's work. A single still must show at least two of these traits at a glance, before any text is read.

It is not a mural in spray paint, not an oil painting: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Pigment layers multiplied into a bumpy plaster height map; day-patch seams (giornate) as faint outlines; cracks as a procedural network.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Earth palette: ochres, terra verde, sienna, lime white, one precious blue reserved for the key figure.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

A humanist serif or a hand-lettered face (EB Garamond, Cormorant, Caveat) for titles; subtitles in a quiet humanist sans (Source Sans 3) set small, as if pencilled in the margin of the painting.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Slow reveals as if painted patch by patch; camera drifts like a viewer on scaffolding.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| slow drift across the canvas | looking; wandering through a picture | a landscape; a crowd; a journey |
| push into the painted surface until strokes show | intimacy; the medium itself | a face; a key object; a revelation |
| locked frame while the painting builds | making; time spent | a process; a growing idea |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Wet-into-wet dissolves, a new layer painted over the old, a wipe made by a brush stroke. No hard digital wipes.

## 7. Sound palette

Reverberant stone hall, trowel scrapes, a choir or a solo viola.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The day patch.** Each section is painted in as a fresh wet patch while the rest stays dry. *Fits content like:* A building's history; a long project in phases; a founding story.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Pristine colours → Age the plaster with chalky loss and fading.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Strokes are generated procedurally on canvas layers in a page using `core/lib.js` (seeded noise, easing); paper grain is a texture anchored to the canvas, not the screen. Render stills with `core/render/still.mjs` to judge the surface before any film. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Heritage, Civic stories, Epics.

- **Three structures:** one painting that keeps growing; a gallery walk through separate canvases; the same view painted at four times of day.
- **Three openings:** a blank ground and the first stroke; a close-up of texture before the subject is readable; the finished picture, then rewind to the sketch.
- **Three endings:** the brush lifts and the paint dries; pull back to show the whole canvas; the picture fades to the bare ground.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
