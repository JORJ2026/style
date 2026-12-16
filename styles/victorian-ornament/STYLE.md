# Victorian Ornament — Style Prompt

> Dense engraved borders, scrolls and many decorative typefaces crowded onto one printed page.
> References (grammar only): learn from the tradition of victorian ornament as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Dense engraved borders, scrolls and many decorative typefaces crowded onto one printed page. A single still must show at least two of these traits at a glance, before any text is read.

It is not vintage engraving collage, not art nouveau: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Engraved ornaments, wood-type and fat-face letters stacked in centred lines.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Black ink on cream with one red or gold.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Type of the era, from open-licence revivals (Abril Fatface, Limelight, Monoton, Righteous, Orbitron as the era demands); subtitles in a period-appropriate plain face, never anachronistic decoration.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Ornaments frame in; lines stack.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| flat frontal layout | a page, poster or screen of the era | an announcement; a product; a statement |
| slow push into ornament | the period's detail | a motif; a texture; a logo-like mark |
| era-appropriate move | the period's own motion | a pitch; a show; a parade |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Transitions the era used: frames, wipes, ornaments sliding in, a turn of the page or a period TV effect.

## 7. Sound palette

Music hall piano, paper.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The flourish frame.** An ornamental frame closes around a slogan. *Fits content like:* Announcements; inventions; heritage brands.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Modern sans → Period faces.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Ornament and layout are vector components on a period grid; textures (paper, chrome, plastic) match the era's printing or screens. Research real period references before designing. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Heritage, Announcements, Humour.

- **Three structures:** an advertisement in three parts; a catalogue page by page; then and now.
- **Three openings:** an ornamental frame, empty; the era's announcement sound; a period logo-like mark.
- **Three endings:** a slogan; the frame closes; a price or date of the era.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
