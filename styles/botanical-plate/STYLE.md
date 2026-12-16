# Botanical Plate — Style Prompt

> A plant drawn life-size with dissected flower parts, numbered figures and Latin name, on cream paper.
> References (grammar only): learn from the tradition of botanical plate as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

A plant drawn life-size with dissected flower parts, numbered figures and Latin name, on cream paper. A single still must show at least two of these traits at a glance, before any text is read.

It is not watercolour brush, not herbarium sheet: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Fine line and delicate watercolour, figure numbers, plate number and caption.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

True natural colours on cream; black labels.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Museum and field-note type: a scientific serif (Crimson Pro, Libre Baskerville) with italic Latin names, a typewriter for catalogue labels, handwriting for field notes. Subtitles as labels or plate captions.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Figures appear one by one; slow push to details.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| locked plate | careful description | a species; a specimen; a comparison |
| slow drift along a drawer or case | the collection | variety; classification; a series |
| magnify a feature | the diagnostic detail | a structure; an adaptation |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Turning the page of a monograph, sliding the next drawer, a label being written. No flashy wipes.

## 7. Sound palette

Paper, quiet study.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The dissection row.** Flower parts separate into numbered figures. *Fits content like:* A species profile; how flowers work; a crop's origin.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Decorative stylisation → Botanical accuracy.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Specimens are drawn as vector illustrations with stippled or hatched shading and paper texture; labels are bound to data (name, date, place). Scientific claims are checked and sourced. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Botany, Education, Science.

- **Three structures:** one species, life stage by life stage; a field trip, day by day; one family tree, branch by branch.
- **Three openings:** an empty specimen label; a field notebook opened; a drawer pulled open.
- **Three endings:** the full plate with every figure numbered; the specimen returned to its drawer; the living animal where the drawing was.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
