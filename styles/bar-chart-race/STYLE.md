# Bar Chart Race — Style Prompt

> Horizontal bars racing and overtaking each other year by year, a big year counter in the corner.
> References (grammar only): learn from the tradition of bar chart race as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Horizontal bars racing and overtaking each other year by year, a big year counter in the corner. A single still must show at least two of these traits at a glance, before any text is read.

It is not data storytelling, not results night: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Bars interpolated between yearly data with labels riding the bar ends.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

One colour per entity, kept constant throughout.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Data-friendly sans with tabular figures (Inter, IBM Plex Sans); axis labels small, key values large. Subtitles never cover data; sources in a small line under the chart.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Continuous easing between frames; overtakes smoothed.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| locked chart frame | reading a comparison | a ranking; a trend; a share |
| fly across a map | geography; distance | a route; a spread; a region |
| zoom from total to detail | scale | one country; one person; one year |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Data morphs from one form to the next (bars to dots, map to chart). Avoid cuts that break the reader's link between encodings.

## 7. Sound palette

Ticking pulse that speeds up with change.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The overtake.** One bar passes another with a highlight flash. *Fits content like:* Rankings over time; languages; city populations.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Interpolating fake values → Mark years with real data.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Data is loaded from a CSV or JSON in the project and drawn with SVG or canvas; morphs interpolate the same data points. Map data must be openly licensed and credited. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Rankings, History, Social media.

- **Three structures:** one dataset seen five ways; a timeline year by year; the global picture, then one local story.
- **Three openings:** a single data point; an empty axis; a map with nothing on it.
- **Three endings:** the whole dataset at once; the one number to remember; the source, large.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
