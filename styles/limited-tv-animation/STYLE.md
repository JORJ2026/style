# 60s Limited TV Animation — Style Prompt

> Characters with held bodies and moving mouths, looping painted backgrounds and repeated walk cycles.
> References (grammar only): learn from the tradition of 60s limited tv animation as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Characters with held bodies and moving mouths, looping painted backgrounds and repeated walk cycles. A single still must show at least two of these traits at a glance, before any text is read.

It is not mid-century cartoon, not rubber hose: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Flat cels over painted gouache backgrounds that loop during runs; only heads and mouths animate.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Flat saturated cel colours; backgrounds in muted gouache.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

A rounded or hand-lettered display face (Fredoka, Luckiest Guy, Bangers) for titles; speech in balloons or as subtitles in a friendly sans. Sound-effect lettering is drawn in the world.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

On twos or threes; walk cycles repeat; held poses.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| locked stage-like frame | staging gags clearly | a setup; a reaction; a punchline |
| fast truck-in | a sudden realisation | a take; a surprise |
| background pan behind a running character | a chase; a journey | travel; escape; a montage |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Iris in and out, smear frames, a character running into the next scene, a hard cut on a gag. No photographic dissolves.

## 7. Sound palette

Bongos, jazz combo, laugh-track-free boings.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The looping background.** A character runs past the same lamp three times. *Fits content like:* A chase; a long commute; a repetitive job.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Full animation → Hold bodies, move only what must move.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Characters are built as rigs of vector parts with squash-and-stretch on named easings in `core/lib.js`; backgrounds are separate layers for parallax. Lip shapes, if any, are keyed from TTS timings (`core/tts/tts.py`). Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Comedy, Nostalgia, Kids.

- **Three structures:** setup, three escalating gags, payoff; a day in a character's life; a character learns the topic by failing at it.
- **Three openings:** a character walks into an empty frame; a sign that explains the premise; the punchline first.
- **Three endings:** iris out on a final wink; the character looks at the audience; the same gag, reversed.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
