# Carved Marble — Style Prompt

> Figures emerging from white veined marble with chisel marks on unfinished parts and polish on finished ones.
> References (grammar only): learn from the tradition of carved marble as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Figures emerging from white veined marble with chisel marks on unfinished parts and polish on finished ones. A single still must show at least two of these traits at a glance, before any text is read.

It is not grisaille, not plaster cast: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Subsurface-scattering marble with veins; rough point-chisel areas beside polished skin.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

White and grey veined stone; warm gallery light.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Type that could be cut, cast or stamped into the material: an inscriptional capital (Cinzel), a stencil (Allerta Stencil) or a plain sans. Subtitles stay flat and small so the matter dominates.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Chips fall as form emerges; slow turntable.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| slow turntable orbit | the form from every side | an object; a figure; a model |
| raking-light push-in | surface and tool marks | a detail; a flaw; a mark of time |
| locked frame while material changes | transformation | a process; a reaction; ageing |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Material flows, cracks, melts, sets or is carved away to reveal the next form. No 2D overlays across the matter.

## 7. Sound palette

Hammer and chisel, stone dust, reverberant studio.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The emergence.** A figure is freed from the block in stages. *Fits content like:* Potential; craft; history.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Plastic look → Subsurface and veins.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. three.js meshes with displacement and physically based materials, or signed-distance shapes in a shader for fluid forms; light with an HDRI (`sh tools/fetch.sh hdri`) and finish in `core/three/post.js`. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Art, History, Inspiration.

- **Three structures:** one block becoming the subject; a series of forms on plinths; a material's life from raw to worn.
- **Three openings:** raw material under a single light; a tool touching the surface; a finished form, then its making.
- **Three endings:** the form under gallery light; the material returns to raw; a fingerprint left on the surface.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
