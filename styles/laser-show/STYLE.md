# Laser Show — Style Prompt

> Thin bright beams sweeping through haze, fans, tunnels and logos traced by lasers.
> References (grammar only): learn from the tradition of laser show as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Thin bright beams sweeping through haze, fans, tunnels and logos traced by lasers. A single still must show at least two of these traits at a glance, before any text is read.

It is not vector arcade, not light painting: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Volumetric beams in haze plus galvo-scanned shapes on a screen.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Pure laser greens, blues, reds.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Thin geometric sans (Inter Light, Space Grotesk) or a mono, often glowing in the line colour; subtitles small and dim so the light stays the star.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Beams sweep to the beat; shapes scan.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| slow orbit in darkness | space and depth | a system; a structure; a cosmos |
| follow the leading point of a line | a path being traced | a journey; a signal; a process |
| long exposure hold | accumulation | time; history; a total |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Lines converge and diverge, light fades through black, one line becomes the next shape. Nothing that isn't light.

## 7. Sound palette

Electronic music, crowd.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The tunnel.** Beams form a cone around the viewer. *Fits content like:* Concerts; physics of light; celebrations.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Unsafe audience scanning → Keep beams above crowds.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Lines are accumulated on float or half-float canvases with additive blending; glow is a downsampled blur added back (`core/three/post.js` has bloom for 3D). Draw trails at quarter size for wide glows. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Music, Events, Light science.

- **Three structures:** one line that never breaks; many lights organising into one shape; a pattern that slowly reveals a rule.
- **Three openings:** one point of light; total darkness and a sound; a flicker that steadies.
- **Three endings:** all lines go out at once; the last light fades slowly; the pattern freezes as a still.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
