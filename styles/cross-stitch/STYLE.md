# Cross-stitch — Style Prompt

> Images built of tiny X stitches on an even-weave grid of fabric, back-stitched outlines.
> References (grammar only): learn from the tradition of cross-stitch as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Images built of tiny X stitches on an even-weave grid of fabric, back-stitched outlines. A single still must show at least two of these traits at a glance, before any text is read.

It is not pixel art, not needlepoint render: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Each pixel an X of two thread strands with sheen and shadow on aida cloth holes.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Limited thread palette (12–24 floss colours) on cream cloth.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Type that could be stitched, woven or printed on cloth: a sturdy slab or rounded sans (Roboto Slab, Nunito) rendered as thread, label tape or a woven tag. Subtitles may sit on a sewn-in label.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Stitches appear row by row; hoop held steady.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| top-down on the cloth | the pattern as a whole | a map; a design; a summary |
| macro along a thread | structure; how it holds together | a connection; a process; a weakness |
| slow lift to show drape | cloth as a surface in space | a reveal; a change of mood |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Threads pulled to unravel the scene, cloth folded over, a seam closing, a new colour woven in. No flat digital wipes.

## 7. Sound palette

Needle pulls, thread draw, quiet room.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The back-stitch.** A final outline makes the whole image read. *Fits content like:* Home sayings; patience; data as pixels.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Flat squares → Every cell an X with thread texture.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Cloth is simulated as a grid of threads (over-under weave map) with per-thread colour and fibre noise; stitches are short strokes with a shadow and highlight. Light is a raking light so texture reads at 1080p. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Crafts, Homes, Gentle explainers.

- **Three structures:** a pattern woven row by row; a quilt of separate squares; a garment from fibre to finished.
- **Three openings:** a single thread; an empty loom or hoop; a knot.
- **Three endings:** the last stitch tied off; the cloth worn or used; unravelled back to one thread.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
