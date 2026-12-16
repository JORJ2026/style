# Scanning Electron Micrograph — Style Prompt

> Greyscale images of tiny surfaces with extreme depth and edge glow, a scale bar and data strip.
> References (grammar only): learn from the tradition of scanning electron micrograph as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Greyscale images of tiny surfaces with extreme depth and edge glow, a scale bar and data strip. A single still must show at least two of these traits at a glance, before any text is read.

It is not light microscope, not 3D render: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Secondary-electron shading (bright edges, dark hollows) with scan noise; data strip with kV, magnification and scale bar.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Greyscale only; false colour only if labelled as such.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

Instrument readout type: mono (IBM Plex Mono, JetBrains Mono) for values and units, a condensed sans for labels. Every number carries its unit and source. Subtitles in a plate or readout bar.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Slow zooms in magnification steps; scan lines refresh.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| locked instrument view | measurement; objectivity | a reading; a scan; a comparison |
| sweep or scan | the instrument at work | a survey; a search; a detection |
| zoom with readout change | magnification | a sample; an anomaly |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Mode switches, re-scans, readout resets, split comparison. No decorative transitions.

## 7. Sound palette

Vacuum pump hum, quiet clicks.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The magnification jump.** ×100 to ×10,000 in steps, each with its scale bar. *Fits content like:* Pollen; materials; insects' eyes.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Unlabelled false colour → Label it or stay grey.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. Real data where possible; rendering imitates the instrument's colour map and noise model. Readouts are bound to the data so numbers and picture agree. Sources go in a CREDITS file. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Science, Materials, Nature.

- **Three structures:** one sample, examined in deeper modes; before and after; a survey across many sites.
- **Three openings:** calibration; a raw noisy signal; a reading that is out of range.
- **Three endings:** the final measurement with its error bar; the instrument powers down; the data shown next to the real thing.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
