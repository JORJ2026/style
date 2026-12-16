# Gongbi Fine-line Painting — Style Prompt

> Meticulous even ink outlines filled with layered mineral colours on silk, birds and flowers rendered feather by feather.
> References (grammar only): learn from the tradition of gongbi fine-line painting as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Meticulous even ink outlines filled with layered mineral colours on silk, birds and flowers rendered feather by feather. A single still must show at least two of these traits at a glance, before any text is read.

It is not Chinese ink wash, not botanical plate: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Hair-thin uniform outlines, then many thin washes building opaque mineral colour; silk weave texture.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Mineral greens and blues, cinnabar, white; ground of aged silk.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Type that belongs to the craft's culture and era: a classical serif, a brush script (Ma Shan Zheng, Zhi Mang Xing for Chinese) or an inscription-like capital. Subtitles appear as labels, seals, cartouches or a quiet line below.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Outlines draw at a steady pace, washes deepen in layers.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| slow reveal along the work | reading a scroll, frieze or panel | a story in episodes; a journey |
| frontal locked frame | ritual; respect for the object | a ceremony; a portrait; a pattern |
| close-up on the maker's mark | the hand behind the work | a detail; a material; a signature |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. The craft's own: unrolling, folding, lifting a layer, light passing through. Never digital glitches.

## 7. Sound palette

Guqin, birdsong, a quiet studio.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The colour build.** A bird outline fills through ten thin washes until it glows. *Fits content like:* Patience in craft; a species portrait; a garden through a year.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Loose brushwork → Every line even and deliberate.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Motifs are drawn as vector paths with procedural imperfection; material textures (paper fibre, wood, lacquer, metal) are layered with blend modes in a canvas page, filmed by `core/render/video.mjs`. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Nature, Craft, Culture.

- **Three structures:** a cycle of seasons; a legend told in panels; the making of the object, from raw material to finished piece.
- **Three openings:** raw material on a bench; a single motif, then its pattern; the finished object in silence.
- **Three endings:** the object put to use; the pattern repeating out of frame; the maker's mark stamped.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
