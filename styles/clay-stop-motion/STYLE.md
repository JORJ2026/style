# Clay Stop-motion — Style Prompt

> Plasticine characters with fingerprints and tool marks, slightly shifting between frames on miniature sets.
> References (grammar only): learn from the tradition of clay stop-motion as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Plasticine characters with fingerprints and tool marks, slightly shifting between frames on miniature sets. A single still must show at least two of these traits at a glance, before any text is read.

It is not crayon world 3D, not cute stylised 3D: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Displaced clay surfaces with thumbprint noise that changes subtly each frame; soft studio light.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Warm saturated plasticine colours.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Clean sans or a display face that could be printed on the material itself; labels as signs, tags or decals in the scene. Subtitles stay flat on screen, small and quiet.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

On twos with tiny boil in surfaces.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| slow dolly across the set | exploring a small world | a town; a process; a layout |
| crane up to reveal scale | the whole system | a reveal; a summary |
| macro with shallow depth of field | the tiny detail | a character; an object; a material |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Camera moves through the set to the next scene, objects build or collapse, lights change. No 2D wipes.

## 7. Sound palette

Squelchy foley, small-room acoustics, quirky woodwinds.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The squash.** A character squashes on landing and slowly reforms. *Fits content like:* Kids' stories; product mascots; comic explainers.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Perfect smooth surfaces → Fingerprints and boil.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. three.js scenes with physically based materials and HDRI light (`sh tools/fetch.sh hdri`), finished in `core/three/post.js`; check stills with `core/render/still.mjs` before filming. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Kids, Comedy, Explainers.

- **Three structures:** one tabletop, many scenes; the camera follows one object through the world; the world builds itself piece by piece.
- **Three openings:** a dark set, lights on; an empty base board; a macro shot that pulls back to scale.
- **Three endings:** a top-down view of the whole; lights off, one by one; a hand lifts a piece out.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
