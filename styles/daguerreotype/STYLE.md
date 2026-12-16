# Daguerreotype — Style Prompt

> Mirror-like silver plates showing ghostly detailed portraits that flip from positive to negative as they tilt, in velvet-lined cases.
> References (grammar only): learn from the tradition of daguerreotype as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Mirror-like silver plates showing ghostly detailed portraits that flip from positive to negative as they tilt, in velvet-lined cases. A single still must show at least two of these traits at a glance, before any text is read.

It is not tintype, not sepia photo: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Silvered plate with tarnish halo, fine scratches and reflectivity that inverts tones at angles.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Silver-grey with blue-brown tarnish edges.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Type from the process's era and paperwork: a caption serif (Libre Caslon), a darkroom mono, frame numbers on a contact sheet. Subtitles as captions under prints or on the mount.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Long-exposure stillness; the case opens and tilts.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| still photograph held | the decisive moment | a portrait; an event; a place |
| slow pan across a print or sheet | looking closely | a group; a landscape; a series |
| rack focus | attention shifting | two subjects; a hidden detail |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Prints developing, a shutter closing, a lens change, a slide carousel advancing. Effects the optical process could make.

## 7. Sound palette

Case hinge, ticking clock.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The tilt.** The plate turns and the image flips to negative. *Fits content like:* Early photography; ancestors; time.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Sepia brown → Silver mirror.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Optical effects are simulated physically: depth of field from a depth map, exposure as an integral over time, chemical processes as tone curves and grain. Use real or generated source images with clear rights. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: History, Ancestors, Photography.

- **Three structures:** a contact sheet read frame by frame; one subject photographed across years; the photographer's walk, shot by shot.
- **Three openings:** a dark room and a safelight; an empty frame waiting for exposure; a shutter sound.
- **Three endings:** the print hung to dry; the frame counter at its last frame; the image fading as if unfixed.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
