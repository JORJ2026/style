# Madhubani Painting — Style Prompt

> Every space filled with double outlines, cross-hatching, fish, peacocks and borders of flowers, no empty ground.
> References (grammar only): learn from the tradition of madhubani painting as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Every space filled with double outlines, cross-hatching, fish, peacocks and borders of flowers, no empty ground. A single still must show at least two of these traits at a glance, before any text is read.

It is not gond art, not warli: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Double-line contours filled with hatching or flat natural colour; borders of repeated motifs framing the scene.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Natural pigments: turmeric yellow, indigo, red, black on handmade paper.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Type that respects the tradition without faking a script: a warm humanist serif or sans (Alegreya, Alegreya Sans, Noto Serif) for titles and subtitles, set in a band or cartouche that borrows the tradition's framing. Never fake-ethnic novelty fonts.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Borders draw first, then figures, then fill patterns; little camera movement.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| frontal frame on the panel or surface | the work as its makers present it | a story; a blessing; a celebration |
| pan along a frieze or border | repetition and rhythm | a procession; a cycle; a list |
| close-up on one motif | meaning carried by a symbol | a key idea; a character; an emotion |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Motifs bloom into the next scene, borders close like doors, the surface is turned or unfolded. No digital glitch or 3D tumble.

## 7. Sound palette

Folk drum, flute, birdsong.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The border close.** A patterned frame draws around the story before it begins. *Fits content like:* A wedding; a harvest; a village tale.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Leaving empty space → Fill every area with pattern.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Motifs are built as parametric vector shapes repeated with symmetry and seeded variation; surface textures (plaster, bark, cloth, lacquer) are procedural layers. Research the tradition's real conventions before designing a film. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Culture, Festivals, Storytelling.

- **Three structures:** a folk tale in four panels; a festival from dawn to night; one motif and the meanings it carries.
- **Three openings:** the bare surface being prepared; a border drawn around an empty field; a single motif at the centre.
- **Three endings:** the full surface, complete and symmetrical; the work in its real setting; the border closing.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
