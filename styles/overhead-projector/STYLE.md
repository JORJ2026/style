# Overhead Projector Transparency — Style Prompt

> A transparency on a bright projector glass, hands placing overlays and writing with wet markers, edges of the light visible.
> References (grammar only): learn from the tradition of overhead projector transparency as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

A transparency on a bright projector glass, hands placing overlays and writing with wet markers, edges of the light visible. A single still must show at least two of these traits at a glance, before any text is read.

It is not a lightboard, not a slideshow: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Bright square of light with acetate sheets, marker strokes, keystone distortion on a wall.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Warm-white light; transparent marker colours.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Handwriting faces (Caveat, Patrick Hand, Kalam) drawn on as if written in real time; labels and arrows are part of the drawing. Subtitles may be written onto the board itself or kept in a small clean sans along the bottom.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Hands slide sheets on and off; pen writes.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| static board while the hand draws | explaining step by step | a process; a formula; a timeline |
| pan to fresh board space | the next idea | a sequence; a comparison |
| zoom into one drawn detail | focus; this is the important bit | a key term; a number; a mechanism |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Erase, flip to a new page, slide the board, or draw the next scene right beside the last. No cross-dissolves between unrelated boards.

## 7. Sound palette

Projector fan hum, acetate rustle.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The overlay stack.** Three transparencies stack to complete a diagram. *Fits content like:* Anatomy layers; a map with routes; a building's systems.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Clean digital slides → Visible hands and dust.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Strokes are stored as polylines and revealed by length over time (stroke-dashoffset or a canvas path walker in `core/lib.js` style); handwriting jitter is seeded so frames are deterministic. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Classroom nostalgia, Layered explainers, Teaching.

- **Three structures:** one board, filled corner to corner; problem, three attempts, solution; a list of five things, one drawing each.
- **Three openings:** a question written at the top; a single dot that becomes the first drawing; the eraser clearing yesterday's board.
- **Three endings:** the whole board revealed in one pull-back; the key idea circled twice; the pen capped and set down.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
