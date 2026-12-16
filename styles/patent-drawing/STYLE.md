# Patent Drawing — Style Prompt

> Black ink line drawings with numbered leader lines, FIG. labels and careful hatching on white.
> References (grammar only): learn from the tradition of patent drawing as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Black ink line drawings with numbered leader lines, FIG. labels and careful hatching on white. A single still must show at least two of these traits at a glance, before any text is read.

It is not blueprint, not exploded teardown: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Uniform ink lines, stippled and hatched shading, reference numerals with leaders.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Black on white only.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Technical faces: a DIN-like sans (Barlow, Roboto Condensed), a mono for dimensions, small caps for labels. Leader lines tie labels to parts; subtitles sit in a title block or margin.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Figures appear one by one with numerals labelling.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| orthographic locked view | precision; the true shape | a plan; a section; a measurement |
| axonometric rotate | understanding volume | an assembly; a building; a machine |
| zoom to a callout detail | the part that matters | a joint; a fault; a tolerance |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Parts move apart or together, a section plane sweeps, line weights fade up. No soft dissolves between unrelated drawings.

## 7. Sound palette

Quiet paper, pen nib.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The FIG. sequence.** FIG. 1 to FIG. 4 reveal the invention step by step. *Fits content like:* An invention; a gadget; how a tool works.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Colour or gradients → Black ink only.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Geometry as SVG paths or three.js lines with `core/three/post.js`; line draw-on by path length; hidden lines dashed. Stills via `core/render/still.mjs` to check line weights at 1080p. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Inventions, History of tech, Products.

- **Three structures:** assembly from first part to last; how it fails, then how it is fixed; the same object at three scales.
- **Three openings:** one dimension line; a sealed object before it opens; a title block filled in.
- **Three endings:** the parts list; the object running; the drawing signed and dated.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
