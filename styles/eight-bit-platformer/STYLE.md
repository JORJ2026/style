# 8-bit Platformer — Style Prompt

> Side-scrolling pixel world with blocky platforms, coins and a jumping hero at 256×240.
> References (grammar only): learn from the tradition of 8-bit platformer as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Side-scrolling pixel world with blocky platforms, coins and a jumping hero at 256×240. A single still must show at least two of these traits at a glance, before any text is read.

It is not 16-bit RPG, not microgame: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Native 256×240 tiles scaled nearest-neighbour; sprite limits respected.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Limited NES-like palette of ~25 colours, 3 per sprite plus transparency.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Pixel or arcade fonts (Press Start 2P, VT323, Silkscreen) for UI; subtitles in a dialogue box or HUD strip. Numbers count up like scores.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Camera scrolls with the hero; jumps follow arcs; 60 fps game logic stepped to 24.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| fixed game screen | playing; the rules on display | a level; a challenge; a menu |
| scrolling follow-cam | progress; a run | a journey; a race |
| zoom to the HUD | the stat that matters | a score; a timer; a health bar |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Level-clear wipes, screen flips, a black loading screen, a menu selection. Never filmic dissolves.

## 7. Sound palette

Square and triangle wave chip tunes, jump and coin blips.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The level map.** A zoomed-out view of the whole level, then dive in. *Fits content like:* A career path; learning a skill in stages; a product roadmap.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Modern smooth gradients → Hard palette limits.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Draw at native low resolution on an offscreen canvas and scale up nearest-neighbour; game logic runs on a deterministic tick from `window.render(t)`. Sound from chip-like synthesis in `core/audio/sfx.py`. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Gamified explainers, Nostalgia, Kids.

- **Three structures:** levels one to four, each harder; a boss fight that stands for the problem; a menu of choices and their outcomes.
- **Three openings:** PRESS START; a loading bar; the title screen with an attract-mode demo.
- **Three endings:** a high-score table; GAME OVER, then CONTINUE?; credits scrolling over the final level.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
