# Construction Paper Cutout Cartoon — Style Prompt

> Characters made of flat coloured paper pieces with jerky stop-motion movement and simple faces.
> References (grammar only): learn from the tradition of construction paper cutout cartoon as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Characters made of flat coloured paper pieces with jerky stop-motion movement and simple faces. A single still must show at least two of these traits at a glance, before any text is read.

It is not papercut art, not painted cut-outs: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Paper textures with cut edges; pieces rotate on pins.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Construction paper primaries.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

A rounded or hand-lettered display face (Fredoka, Luckiest Guy, Bangers) for titles; speech in balloons or as subtitles in a friendly sans. Sound-effect lettering is drawn in the world.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Stepped on twos with slight jitter.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| locked stage-like frame | staging gags clearly | a setup; a reaction; a punchline |
| fast truck-in | a sudden realisation | a take; a surprise |
| background pan behind a running character | a chase; a journey | travel; escape; a montage |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Iris in and out, smear frames, a character running into the next scene, a hard cut on a gag. No photographic dissolves.

## 7. Sound palette

Paper rustle, simple voices.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The paper pop.** Pieces snap together into a character. *Fits content like:* Satire of everyday life; kids' stories; quick gags.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Smooth motion → Keep jerky steps.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Characters are built as rigs of vector parts with squash-and-stretch on named easings in `core/lib.js`; backgrounds are separate layers for parallax. Lip shapes, if any, are keyed from TTS timings (`core/tts/tts.py`). Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Comedy, Kids, Satire.

- **Three structures:** setup, three escalating gags, payoff; a day in a character's life; a character learns the topic by failing at it.
- **Three openings:** a character walks into an empty frame; a sign that explains the premise; the punchline first.
- **Three endings:** iris out on a final wink; the character looks at the audience; the same gag, reversed.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
