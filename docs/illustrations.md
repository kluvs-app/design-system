# Illustrations

Spot illustrations for screens that would otherwise be empty: empty states, full-screen
errors, force update, and similar. They make a dead end feel intentional and on-brand.

Items marked **Open — exploring** are working rules, not final decisions. Follow them, but
expect them to change.

## Style: woodcut print

Every illustration looks like a **woodcut / linocut print**, in the spirit of
19th-century book frontispieces.

- Bold, carved shapes. Lines look hand-cut and slightly irregular, never machine-perfect.
- Wood grain, shading and depth come from **carved parallel lines**, never from gradients,
  noise, or soft shadows.
- Flat color only: every area is exactly one of the colors below. No tints, no blending,
  no paper texture, no vignette.
- **Subjects:** wooden objects from a reading life: shelves, presses, desks, lecterns,
  crates, lamps, books. One clear subject per illustration.
- **Mood:** calm and crafted. Quiet or slightly melancholic is fine; never comic, never
  alarming.

## Palette

An illustration is printed in five fixed colors, and the **same image is used on both
surfaces**: cream wood with dark carved lines reads as a print on a dark page in dark mode,
and as the same print on a cream page in light mode. Nothing is recolored, inverted or
swapped per surface.

| Color | Token | Used for |
|---|---|---|
| Background | `color.warm-dark.base` | The generation background. Outside the subject it becomes transparent; inside it stays as the carved lines and a thin outline |
| Ink | `color.foreground-warm.primary` | All primary shapes (the wood) |
| Soft ink | `color.foreground-warm.tertiary` | Depth only: shadows, inner faces, background objects, secondary grain |
| Accent | `color.brand.secondary` | The focal detail (see below). Optional |

Because the carved lines and outline are the dark page color, an illustration must sit
directly on the screen background (the `background` role in `docs/colors.md`), never on a
card or bar: on a lighter dark surface the outline shows as a dark ring.

Copper (`accent`) and blue-teal (`tertiary`) are **never** used in illustrations. Copper
belongs to the screen's CTA (one per view), and blue-teal is too dim on dark surfaces.

### The accent marks the focal point — Open — exploring

Each illustration has one focal detail that tells the screen's story (the book being
re-bound on force update, the single book on an empty shelf). The accent goes **only** on
that detail, at small scale.

- One focal detail per illustration, so the accent appears in one place.
- The accent is not decoration. Don't use it on plants, borders or background objects
  unless that object *is* the focal detail.
- On error screens, the accent goes on the hopeful or next-step element, never on the
  broken thing: green reads as good news. The one exception is
  `invite-invalid`, whose scene has no next-step element: the accent goes on the cracked seal.
- Every illustration has an accent, except the book cover fallback (§ Book cover fallback).

## Hexagons

The hexagon of the Kluvs mark appears in every illustration as a **hidden detail**: a
hexagonal nut, a hexagon carved into a panel, a knot in the grain. Two or three small
instances, noticeable once you know, invisible if you don't. Never a hex grid or a
hexagon-shaped frame.

## What never appears

- People, faces, hands or animals.
- Text, letters, numbers, logos or the wordmark. Clients set all copy as real text.
- Frames, borders, or a background fill.
- Gradients, blur, glow, drop shadows, photographic texture.
- Emoji or emoji-like icons.

## Format and layout

- **File:** one PNG per illustration, square, text-free, with a transparent background
  outside the subject. Exported at `component.illustration.export-size` from the generated
  image, with every color snapped to the tokens above. Clients show it as a plain image on
  both surfaces, with no tinting.
- **Safe zone:** the subject stays within the centered square defined by
  `component.illustration.safe-zone`, so clients can scale it down or crop slightly without
  cutting into the drawing.
- **Size on screen:** picked by placement, not by screen (see below).
- **Layout:** illustration on top; heading, body and action **below** it, centered, separated
  by `component.illustration.gap`. Text never overlaps the illustration.
- **Location:** `assets/illustrations/<name>.png`. The generated image it was exported from
  is kept, as downloaded, in `assets/illustrations/source/<name>.<png|jpg>`, so it can be
  re-exported.

### Sizes: full and inline

| Size | Token | Use when |
|---|---|---|
| **Full** | `component.illustration.size` | The state fills the screen or its main content area (no clubs yet, force update, a full-screen error) |
| **Inline** | `component.illustration.inline-size` | The state sits inside one section, with other content above it (an empty Board under its composer, the members list with only the owner, a section-level error) |

- **One drawing, one prompt.** Inline is the same PNG shown smaller; there is no separate inline
  style or prompt. The catalog's drawings were checked at the inline size and stay clear.
- **Pick by placement, not by illustration.** The same illustration can be full on one screen and
  inline on another (e.g. `error`).
- A larger **hero** size for marketing is not defined.

## Catalog

One illustration per screen. "Something went wrong" and 404 share one.

| Name | Screen | Concept | Focal detail (accent) | Export |
|---|---|---|---|---|
| `force-update` | Force update | A wooden bookbinding press with a book clamped in it: a new edition is being bound | The book's spine and ribbon | default |
| `empty-clubs` | No clubs yet | A round wooden table with four empty chairs tucked in and one closed book at its center, waiting for a group to sit down | The book | default |
| `empty-shelf` | No books on the shelf | A long plank shelf between two carved scroll brackets, bare from end to end, with only a loose ribbon bookmark lying across it: room for the first book | The ribbon bookmark | default |
| `empty-discussions` | No upcoming discussions / No session yet (Active session tab) | A carved wooden hourglass stand whose sand has all run out into a small mound, the upper bulb empty: waiting to be turned over for the next one | The sand | default |
| `empty-members` | No other members yet | A carved wooden key rack with a row of empty hooks and a single old key hanging from the first one: one member so far, room for more | The key | default |
| `error` | Something went wrong / 404 | A bookshelf knocked over by a library ladder, books spilled across the floor: something fell, and the ladder is how it gets put back | The ladder | `--loose-strokes` |
| `connection-error` | Full-screen load failure with no connection | A wooden signpost on a grassy mound beside a winding dirt path, its blank arms angled off one side: you're out of reach for now, and one arm points the way back | The arm pointing down the path | `--loose-strokes` |
| `invite-invalid` | Join: invite that doesn't work (wrong, expired or used up) | A small wooden writing table with a large envelope lying open on it, flap lifted and empty inside, its wax seal cracked in two: the invitation was opened, and there's nothing left in it | The cracked seal | default |
| `book-search` | Book search, before typing | A wooden lectern with a closed book on it and a magnifying glass resting across the cover, ready to be picked up | The magnifying glass, rim and handle | default |
| `no-session` | Club overview with no active session | A book wrapped in plain paper and tied with string, resting on a small wooden side table: the next read has arrived but hasn't been opened | The string and its bow | default |
| `empty-tracking` | Me screen with nothing to track | A closed leather reading journal with a strap clasp and a fountain pen lying across the cover, ready for the first entry; the cover carries the embossed three-hex mark | The pen | default |
| `empty-board` | Discussion Board with no posts yet (shown inline, under the composer) | A wooden writing slope with a quill standing in a full inkwell on its flat top and a blank sheet of paper resting on the slope against the ledge: the first post is about to be written | The whole quill, vane and shaft | default |
| `no-cover` | Any book without a cover image, at every cover size (see § Book cover fallback) | A single wooden board seen straight on as a closed book, bold vertical grain, one small metal clasp on the right edge; the mark is stamped by the export, not drawn | None | `--cover --crop=269,85,812,900` |

The offline state is a bar (`docs/states.md`), not an illustrated screen.

## Book cover fallback

`no-cover` is the one illustration that isn't a spot on a screen: it stands in for a missing
book cover inside the cover slot (`docs/book-cover.md` § No Cover). It follows the style, inks
and "never appears" rules above, with these exceptions:

- **2:3 and full bleed.** It fills the cover slot edge to edge and keeps its background; nothing
  is transparent.
- **One image per surface.** Dark prints the wood in ink as usual. Light reprints the same
  drawing with dark wood (`component.book-cover.no-cover.light-surface.wood`), because cream
  wood on a cream page reads as a photo negative. Lines and soft ink stay the same.
- **The mark, not hidden hexagons.** The export stamps the mark from `assets/kluvs-mark.svg` in
  woodcut inks, at the exact place, size and rotation of the Corner's mark, so the Corner always
  covers it. The generated drawing carries no hexagons of its own.
- **No accent.**

To reproduce it: generate the concept, remove every hexagon the model drew with `edit_draft`
(the locked prompt always asks for some), keep that image as the source, and export with
`--cover --crop=<left>,<top>,<right>,<bottom>`, the crop being the cover's face at 2:3. The
export also rewrites `assets/book-cover-corner.svg`, so re-run it whenever
`component.book-cover.corner` changes.

Every empty and error screen uses an illustration from this catalog, picked by what the screen
or section lists, not by why it's empty. The only text-only empty state is search with no
results (`docs/states.md`).

## Member Card plates

A **plate** is the full-bleed scene behind the label on a Member Card. It follows the style, inks,
accent and "never appears" rules above, with these exceptions:

- **A place, not an object.** The scene fills the image edge to edge and keeps its background;
  nothing is transparent. There is no safe zone and no empty margin.
- **Books build the scene.** Something in it is made of books where you wouldn't expect it: a
  lighthouse whose tower is a stack of them. A scene that would work without books isn't a plate.
- **The subject stands tall on the right,** about three quarters of the way across, with its top
  and its focal detail in the upper third. The label covers the lower left.
- **The left half is scenery worth seeing,** but never holds anything the plate needs.
- **The accent marks the detail that tells the story,** as in every illustration. It can be any
  object. Vary it across the set: not every plate gets a lamp or a lit window.
- **No hidden hexagons.** The label already carries the mark. A scene built from them, like the hive
  library, is fine.
- **One landscape drawing, two crops.** The landscape card shows all of it; the portrait card shows
  a full-height slice from the right edge, the same slice for every plate. Never draw a second version for the other shape. Review
  every plate inside both cards, with a long name and with no book, before choosing it.
- **Same on both surfaces.** The Member Card stays dark on light screens, so its plate does too.

| Name | Scene | Books | Focal detail (accent) |
|---|---|---|---|
| `plate-lighthouse` | A lighthouse on a rock at night, its beam crossing the sky, big waves rolling in from the left | The tower is a stack of old books | The lamp |
| `plate-book-tree` | An old tree at the edge of a wide night meadow, its leaves blowing away to the left | The leaves are small open books | The lantern in the branches, with its glow |
| `plate-biplane` | An old biplane over a sleeping village at night, dropping its cargo | The cargo: books drifting down, each on its own parachute | One book and its parachute |
| `plate-windmill` | A windmill among wheat fields under a crescent moon, smaller mills far off | The tower is a stack of old books, and the four sails are paper bookmarks with tassels | One bookmark sail and its tassel |
| `plate-paper-ship` | An old sailing ship on calm water at night, a full moon and low islands to the left | The sails are big open books | The ribbon bookmark flying from the mast |
| `plate-hive-library` | A great hall at night, open through an arch to hills and stars | The wall is a honeycomb bookcase, every cell full of old books | The ladder |
| `plate-hive` (exclusive) | A giant hive hanging from an old branch over a night meadow | The cells of the honeycomb are shelves of old books | The honey dripping from the top cell |

New members get `plate-book-tree` until they choose another. An **exclusive** plate shows on a card
like any other, but only the members it was given to can choose it.

Files live with the other illustrations: `assets/illustrations/plate-<name>.png`, and the drawing it
was exported from in `source/`. `scripts/export-plate.py <source> plate-<name>` trims the drawing to
the landscape card's shape and matches its tones to the four inks, keeping the edges of the lines
smooth. With `--review` it shows drafts inside both cards instead.

`/plate-create <idea>` makes a new plate, from the first ideas to the commit. The steps below are for
spot illustrations only.

## Generating an illustration

Illustrations are generated **at design time** from this repo and committed as assets.
Clients only consume the committed PNGs; nothing is generated at runtime.

`/illustration-create <name>` runs these steps with the `illustrations` MCP server
(`ai-tooling/mcp-illustrations`).

1. **Three concepts.** Generate one image for each of three different concepts for the
   screen, all in the locked style below. Pick one.
2. **Three renders (optional).** Generate three renders of the chosen concept and pick the
   best.
3. **Export** with `scripts/export-illustration.py <source> <name>`: it snaps every pixel to
   the palette, makes the background outside the subject transparent (keeping the carved
   lines and a thin outline), writes `assets/illustrations/<name>.png`, and writes a preview
   of it on both surfaces to `temp/illustrations/<name>/preview.html`. Check the preview.
   The script needs Pillow and NumPy, kept in a virtualenv at `temp/illustrations/.venv`
   (`/illustration-create` creates it on first run). To create it by hand, from the KLUVS
   folder: `python3 -m venv temp/illustrations/.venv && temp/illustrations/.venv/bin/pip install pillow numpy`.
4. **Commit** the PNG and its source image, and add the concept to the catalog above.

By default the export treats background showing through dense strokes as part of the
subject, which keeps carved grain intact. A scene with a hatched floor or other loose strokes
around the subject needs `--loose-strokes` instead, or those gaps print as dark blocks on the
light surface: it makes them transparent and prints the loose strokes in soft ink. Don't use
it on heavily carved subjects, whose grain would fall apart. Record the export setting in the
catalog so a re-export reproduces the same PNG.

### Locked style prompt

Every generation starts with this block. Only the scene changes.

```
A woodcut / linocut print illustration, in the style of 19th-century book
frontispieces. Bold carved shapes, wood grain expressed as carved parallel lines,
lines feel hand-cut and slightly irregular. No shading gradients, no texture
noise, no photorealism. Completely flat colors, strictly limited palette, every
pixel is one of the listed colors exactly.

Scene: <one wooden subject and its focal detail>. Hide two or three small
hexagons as carved details. Centered composition with generous empty margin
around the subject. No people, no hands, no animals, no text, no letters, no
logos, no frame or border.

Palette:
- Background: solid flat #140F0D, edge to edge
- Main ink: #F2EDE5 (all primary shapes and carved lines)
- Second ink: #8C8073 (depth only: shadows, inner faces, secondary grain)
- Accent: #48A480, used ONLY on <the focal detail>, small area

Square 1:1 image.
```

### Locked plate prompt

Every Member Card plate starts with this block instead. Only the scene and its focal detail change.

```
A woodcut / linocut print illustration, in the style of 19th-century book
frontispieces. Bold carved shapes, wood grain expressed as carved parallel lines,
lines feel hand-cut and slightly irregular. No shading gradients, no texture
noise, no photorealism. Completely flat colors, strictly limited palette, every
pixel is one of the listed colors exactly.

Scene: <the place and its subject>. A full landscape scene under a dark sky that
fills the whole image: the carved lines of sky and ground run off all four edges,
with no empty margin. The main subject is tall and stands on the right, its center
about three quarters of the way across the image, visible from top to bottom, with
its top in the upper third. The left half is open scenery that continues the same
scene. No people, no hands, no animals, no text, no letters, no logos, no
hexagons, no frame or border.

Palette:
- Background: solid flat #140F0D, edge to edge
- Main ink: #F2EDE5 (all primary shapes and carved lines)
- Second ink: #8C8073 (depth only: shadows, inner faces, secondary grain)
- Accent: #48A480, used ONLY on <the focal detail>, small area

Landscape 4:3 image.
```

The hex values in both prompts are the palette tokens above. Keep them in sync with
`tokens.json`.
