# Oral History Portraits — Style Prompt

> Seated witnesses framed off-centre against plain backdrops, long uninterrupted answers, a name and year in a thin lower third.
> References (grammar only): learn from the tradition of oral history portraits as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Seated witnesses framed off-centre against plain backdrops, long uninterrupted answers, a name and year in a thin lower third. A single still must show at least two of these traits at a glance, before any text is read.

It is not a news interview, not a talk show: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Footage or stills of real speakers, graded gently, with soft window light; cutaways are archive photos the speaker mentions.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

One neutral grade for every speaker so no one is favoured; a single warm accent reserved for the year captions.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

A sober grotesque or condensed sans (Inter, Archivo Narrow, IBM Plex Sans) for lower thirds and captions; a mono (IBM Plex Mono) for dates, sources and timecodes. Captions sit in the format's own furniture: a lower-third bar, a slate, a document margin.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Long takes, few cuts, cut only on a breath; slow 2% push-ins during key memories.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| slow push-in on a still document or frame | scrutiny; the detail that proves the point | a quote; a signature; a date |
| hard cut on the beat | momentum; one fact after another | a list; a chronology; a turning point |
| hold on an unedited shot | letting the record speak for itself | testimony; a place; an aftermath |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Cuts, dips to black and the format's own wipes. Never a 3D cube, page curl or glitch that the source format could not make.

## 7. Sound palette

Room tone kept under every voice, a sparse felt piano or cello drone, silence before the most important sentence.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The memory insert.** The speaker names a place and an archive photo slides in beside them, then out as they continue. *Fits content like:* A factory closing; a migration; the first day at a job.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Cutting answers into soundbites → Keep at least one full answer of 20 s or more per speaker.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Material is laid out with `core/lib.js` timing helpers on a page that `core/render/video.mjs` films; sources are credited in the film and in a CREDITS file. Sound effects from `core/audio/sfx.py`; the mix from `core/render/mux.sh`. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Community history, Company anniversaries, Family archives.

- **Three structures:** a single day told hour by hour; three witnesses, three versions of one event; a question asked at the start and answered by the last document.
- **Three openings:** a sound before any picture; the last frame of the story, shown first; a single number on black.
- **Three endings:** the source list rolling like credits; the place as it looks today; the question left open, on screen.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
