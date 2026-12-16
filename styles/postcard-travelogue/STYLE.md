# Postcard Travelogue — Style Prompt

> A trip told through postcards: picture side, then flipped to show the handwritten message and the stamp.
> References (grammar only): learn from the tradition of postcard travelogue as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

A trip told through postcards: picture side, then flipped to show the handwritten message and the stamp. A single still must show at least two of these traits at a glance, before any text is read.

It is not a travel vlog, not a map explainer: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Postcard cards with printed photos, rounded corners and a stamp and postmark; card flips in 3D.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Each card keeps its photo; message side in cream with blue ink.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

A sober grotesque or condensed sans (Inter, Archivo Narrow, IBM Plex Sans) for lower thirds and captions; a mono (IBM Plex Mono) for dates, sources and timecodes. Captions sit in the format's own furniture: a lower-third bar, a slate, a document margin.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Cards flip and slide on a table; slow push into the photo side.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| slow push-in on a still document or frame | scrutiny; the detail that proves the point | a quote; a signature; a date |
| hard cut on the beat | momentum; one fact after another | a list; a chronology; a turning point |
| hold on an unedited shot | letting the record speak for itself | testimony; a place; an aftermath |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Cuts, dips to black and the format's own wipes. Never a 3D cube, page curl or glitch that the source format could not make.

## 7. Sound palette

Pen scratch, stamp thump, ambience of each place under its card.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The postmark trail.** Postmarks stamp one after another to form the route. *Fits content like:* A research expedition; a band on tour; a family's migration.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Too many cards → One card per stop, with a message worth reading.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Material is laid out with `core/lib.js` timing helpers on a page that `core/render/video.mjs` films; sources are credited in the film and in a CREDITS file. Sound effects from `core/audio/sfx.py`; the mix from `core/render/mux.sh`. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Travel, History, Personal journeys.

- **Three structures:** a single day told hour by hour; three witnesses, three versions of one event; a question asked at the start and answered by the last document.
- **Three openings:** a sound before any picture; the last frame of the story, shown first; a single number on black.
- **Three endings:** the source list rolling like credits; the place as it looks today; the question left open, on screen.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
