# Thermal Receipt — Style Prompt

> A long curling till receipt printing line by line in grey thermal text, totals and dashed rules.
> References (grammar only): learn from the tradition of thermal receipt as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

A long curling till receipt printing line by line in grey thermal text, totals and dashed rules. A single still must show at least two of these traits at a glance, before any text is read.

It is not dot-matrix printout, not spreadsheet film: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Thermal paper with slight curl, faded grey mono text, perforated tear edge.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Grey on off-white; one faded purple stamp at most.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Type that belongs to the object: receipt mono, label sans, packaging display type, handwriting on a sticky note. Subtitles printed onto an object in the scene where possible.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Paper feeds out line by line; tear at the end.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| top-down on a table | arranging things | a recipe; a kit; a comparison |
| macro on a surface | the material up close | texture; detail; scale |
| stop-motion step | things moving by themselves | a process; a surprise; a list |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Objects pushed into frame, a hand sweeping the table, wrapping and unwrapping, the next object covering the lens.

## 7. Sound palette

Printer chatter, till beep, shop ambience.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The tear.** The receipt is torn off and the total circled. *Fits content like:* The true cost of something; a day's spending; a footprint audit.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Crisp black text → Faded thermal grey.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Objects are three.js models or layered photographic-looking sprites with drop shadows on a surface texture; stop-motion stepping on twos with slight per-frame jitter. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Costs, Economics, Everyday humour.

- **Three structures:** one object, many uses; a day's objects in order; the life cycle of a thing.
- **Three openings:** an empty table; a hand reaching in; the object already broken.
- **Three endings:** everything packed away; the empty table again; the object in someone's pocket.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
