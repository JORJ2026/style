# 90s Desktop OS — Style Prompt

> Grey bevelled windows, a taskbar, pixel icons and dialog boxes on a teal desktop.
> References (grammar only): learn from the tradition of 90s desktop os as a whole, its materials and its habits of composition. Never copy a specific work's characters, layouts, typefaces or music, and never name them in the film.

## 1. Essence, and what it is not

Grey bevelled windows, a taskbar, pixel icons and dialog boxes on a teal desktop. A single still must show at least two of these traits at a glance, before any text is read.

It is not 1-bit dither, not modern screen-life: if a frame could be mistaken for one of those, push it back toward the traits above.

## 2. Materials & rendering

Pixel-perfect bevels and system fonts rebuilt in HTML; generic, unbranded.

Everything is a deterministic function of time and a seed, so any frame renders the same twice. Texture and imperfection belong to the world (the surface, the object, the film) and move with it; only overlays that the real medium puts on top of the picture (captions, readouts, burned-in data) live in screen space.

## 3. Colour logic

Teal desktop, grey chrome, navy title bars.

Values come first: the subject must read in greyscale before colour is added. Text and its ground meet WCAG AA contrast. One example palette may be chosen per film within these rules; it is the film's, not the style's.

## 4. Type & subtitles

The interface's own type: a system sans (Inter, IBM Plex Sans), a mono for code or data, UI sizes as on a real screen. Subtitles sit in UI furniture: a toast, a tooltip, a caption bar.

Subtitles stay inside the 90% title-safe area at 36–48 px for 1080p and belong to the world of the style. Hold every line ≥ max(1.8 s, speech + 0.6 s); check with `core/render/readcheck.mjs`.

## 5. Motion quality

Windows open with outline animation; hourglass waits.

Default 24 fps unless the medium demands otherwise. Easing has weight: nothing starts or stops at full speed unless the medium itself would snap. The ground and the frame's structure never wobble unless the medium does.

## 6. Camera grammar

| Move | What it expresses | Can serve |
|---|---|---|
| locked full-screen | using the tool | a workflow; a demo; a result |
| push into a panel | attention on one control | a setting; a value; an alert |
| pull out to the device | context; who is using it | a reveal; a scale change |

No move is reserved for the opening, the climax or the ending: those come from the topic. Keep the subject at ≥ 1/3 of the frame height when it matters and keep text out of the outer 5%. Window opens and closes, tab switches, scrolls, modal overlays. Motion follows UI conventions; no filmic effects inside the screen.

## 7. Sound palette

Startup chime (original), clicks, disk crunch.

Silence is allowed and is cut cleanly, with room tone under it rather than digital zero. Voice sits forward with music ducked beneath it; the mix lands near −14 LUFS (`core/render/mux.sh`).

## 8. Native moves

A menu, not a recipe: use the ones your story needs.

- **The hourglass.** Everything waits while a progress bar crawls. *Fits content like:* Computing history; office work; patience.
- **The medium's own close-up.** Push in until the material itself (grain, stroke, thread, pixel, ink, light) fills the frame, then pull back to the meaning. *Fits content like:* the single fact the film turns on; the moment a viewer should slow down; a transition between chapters.

## 9. Pitfalls of the medium

- Copying a real OS → Generic invented OS.
- Looking like a filter laid over generic footage → build the picture from the medium's own marks and materials from the start.
- Text that can't be read at 1080p → enlarge it or hold it longer; run `core/render/readcheck.mjs`.

## 10. Engine

This style has no demo film yet, so there is no `demo/` folder to borrow from. The interface is real HTML/CSS on the page, scripted by time; the cursor is a sprite moved along eased paths. `core/render/readcheck.mjs` makes sure UI text is legible at 1080p. Render two or three style frames with `core/render/still.mjs` and compare them with §1–§3 before animating (DIRECTOR.md §5).

## 11. Variation space

Decided for each film: structure, characters, opening, ending, camera path, pacing and the palette within §3. Good for: Tech history, Nostalgia, Office humour.

- **Three structures:** a task from first click to done; two tools side by side; notifications arriving over a day.
- **Three openings:** a blank desktop; a cursor blinking in an empty field; a notification.
- **Three endings:** the window closes; a success state; the screen sleeps.

---

This style is part of the extended catalog ([`styles/EXTENDED.md`](../EXTENDED.md)): it has no demo film and no `DEMO.md`. Skip the demo step of the workflow; build the look from this guide alone.
