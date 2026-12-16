# Super 8 Home Movie — Style Prompt

> Warm grainy family footage with light leaks, soft focus, sprocket flicker and short shots.
> References (grammar only): learn from the tradition of super 8 home movie as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Warm grainy family footage with light leaks, soft focus, sprocket flicker and short shots. A single still must show at least two of these traits at a glance, before any text is read.

It is not VHS camcorder, not 16mm reversal: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Heavy grain seeded per frame, gate weave, light leak overlays at reel ends.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Warm saturated, slightly faded reds and yellows.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Type made by the medium's own era: intertitle serifs, a typewriter, a VCR on-screen font (VT323), a burned-in timecode. Subtitles look like the format's own captions or intertitles.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

18 fps feel, short handheld shots, sudden end-of-roll flares.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| handheld drift | presence; this was really filmed | a memory; a place; an event |
| locked tripod frame | the record | an interview; a ritual; a document |
| optical zoom | the format's own emphasis | a face; a sign; a detail |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Splices, flash frames, tape rewinds, head-switching noise, a dip through film burn. Effects must be ones the medium could actually produce.

## 7. Sound palette

Projector whirr, no sync sound, a soft piano or nothing.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The reel end.** Footage flares orange and the next memory begins. *Fits content like:* Family history; childhood memories; summers.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Digital crispness → Soften and add weave.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Picture is made clean first, then degraded by a deterministic post chain (grain, gate weave, chroma bleed, scan lines; see `core/post/crt.js` for one such chain). Grain is seeded per frame so renders repeat exactly. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Memories, Family, Nostalgia.

- **Three structures:** found footage reassembled; one reel, one take; home movies across years.
- **Three openings:** a leader countdown or a tape tracking in; the middle of a scene; a title card.
- **Three endings:** the reel runs out; STOP, then static; a final intertitle.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
