# Architectural Plan Set — Style Prompt

> Plans, sections and elevations with hatches, grids and room labels.
> References (grammar only): learn from the tradition of architectural plan set as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Plans, sections and elevations with hatches, grids and room labels. A single still must show at least two of these traits at a glance, before any text is read.

It is not blueprint, not orthographic projection: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Line drawings with poché walls and hatches.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Black on white with one red markup.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Architectural lettering: a clean geometric sans (Jost, Josefin Sans) or the hand-lettering of drawings; room names, levels and scales as labels. Subtitles in the title block or a quiet bar.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Sheets flip; section cuts through plan.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| walkthrough at eye height | experiencing the space | a sequence of rooms; a route |
| orthographic plan or section | how it is organised | a layout; a flow; a comparison |
| time-lapse of light on a surface | the space through a day | time; season; atmosphere |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Doorways and thresholds, section cuts, plan rotating into perspective, light changing. No flat wipes across a space.

## 7. Sound palette

Pen, paper.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The section cut.** A line across the plan becomes a section. *Fits content like:* Building design; renovations; how spaces work.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Messy line weights → Hierarchy.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Spaces as three.js geometry with baked or HDRI lighting, or as SVG plans and sections; walkthrough paths are splines with eased speed. Check scale cues (people, doors) in stills. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Architecture, Design, Education.

- **Three structures:** a walk from street to innermost room; one building across a century; plan, section, then the lived space.
- **Three openings:** a site plan with nothing built; a door, closed; the light before the building.
- **Three endings:** the building lit at night; back out to the street; the drawing beside the built thing.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
