# Book Cover

Standardized components for book representation across the Kluvs ecosystem.

## 1. Cover Slot (`.kluvs-book-cover`)

A strict 2:3 aspect ratio container for cover imagery.

| Size | Width | Height | Radius |
|---|---|---|---|
| `sm` | 56px  | 84px  | 4px (`radius.sm`) |
| `md` | 80px  | 120px | 4px (`radius.sm`) |
| `lg` | 128px | 192px | 4px (`radius.sm`) |

- **Default background:** `surface.warm-dark.bar` (`#1A140F`).
- **Shadow:** Optional `0 3px 8px rgba(0,0,0,0.35)`.

---

## 2. No Cover (`.kluvs-no-cover`)

Shown when a book has no cover image, and while a cover image is still loading. It is the
`no-cover` woodcut (`docs/illustrations.md` § Book cover fallback): a carved wooden board with
the mark stamped in its top-right corner, filling the slot edge to edge.

- **One image per surface:** `assets/illustrations/no-cover-dark.png` on dark,
  `assets/illustrations/no-cover-light.png` on light. Both are 2:3 at
  `component.book-cover.no-cover.export-size`; scale them down to the slot, never up.
- **Full bleed:** the image is the whole cover, so the slot's own background and border don't
  show.
- **No label.** The board reads as a book without a cover; don't add "No cover" text on it.
- **The stamped mark sits exactly where the Corner's mark sits** (§3). When a book has no cover
  and has the Corner, the Corner covers the stamp completely. Don't move or resize either one
  on its own.

```html
<div class="kluvs-book-cover kluvs-book-cover--md kluvs-no-cover" role="img" aria-label="No cover"></div>
```

---

## 3. Corner (`.kluvs-cover-corner`)

A copper triangle in the cover's top-right corner, carrying the mark. It means the book was
read, or is being read, **with Kluvs** (in a club). Books read outside Kluvs don't get it.

- **Asset:** `assets/book-cover-corner.svg`, the triangle and the mark in their own square box.
  It is written by `scripts/export-illustration.py --cover` from `component.book-cover.corner`;
  don't edit it by hand.
- **Size and position:** the box's width and height are `component.book-cover.corner.size` of
  the cover's width, pinned to the top-right corner with no offset, at every cover size. It sits
  inside the cover's rounded clip.
- **Colors:** the triangle is `component.book-cover.corner.background`. The mark is the
  `background` role (`docs/colors.md`), the page color of the surface, so it reads as punched
  through the copper. The asset's mark is `currentColor`; set it per surface.
- **Mark:** cornered, its single hexagon pointing into the corner along the diagonal
  (`component.book-cover.corner.mark-rotation`). Use the asset as is; don't swap in the upright
  mark.
- **On every cover the same:** real covers and the no-cover (§2) get the same Corner. No shadow,
  no border.

```html
<div class="kluvs-book-cover kluvs-book-cover--md">
  <img src="cover.jpg" alt="">
  <!-- assets/book-cover-corner.svg, inlined -->
  <svg class="kluvs-cover-corner" viewBox="0 0 100 100" role="img" aria-label="Read with Kluvs">…</svg>
</div>
```

---

## 4. Read Badge (`.kluvs-read-badge`)

A circular badge with the `ic_club` icon (`docs/icons.md`) for list rows.
- **Size:** 36px diameter.
- **Style:** 1px copper border, copper `ic_club` icon.
