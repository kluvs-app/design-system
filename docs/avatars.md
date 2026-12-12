# Avatar

Circular, generated member avatar. Shows an uploaded image if present, otherwise initials on a deterministic background color.

## Anatomy

| Property | Token | Value |
|---|---|---|
| Shape | `component.avatar.shape` | circle |
| Initials | `component.avatar.initials` | 1-2 letters, EB Garamond, white |
| Own-user color | `component.avatar.own-color` | Copper `#D16D30` (locked) |
| Hue palette | `component.avatar.hue-palette` | 12 thematic hues (chocolate on dark, cream on light) |

Role is **never** shown on the avatar — no ring, no corner badge. Role identification is handled entirely by **Role Eyebrow** (see `docs/members.md`).

## Sizes

| Size | Dimension | Font size |
|---|---|---|
| `sm`  | 20px  | 8px |
| `md`  | 24px  | 10px |
| `lg`  | 40px  | 16px |
| `xl`  | 88px  | 35px |
| `2xl` | 112px | 45px |

## Web

Use `.kluvs-avatar` with inline width/height or custom size classes. Use `.kluvs-avatar--primary` for the current user. Other users use `.kluvs-avatar--hue-[0-11]`.

```html
<!-- Own user avatar -->
<div class="kluvs-avatar kluvs-avatar--primary" style="width:40px;height:40px;font-size:12px;">ME</div>

<!-- Member avatar with thematic hue -->
<div class="kluvs-avatar kluvs-avatar--hue-3" style="width:40px;height:40px;font-size:12px;">JD</div>
```

---

# Avatar Stack

Overlapping row of avatars with a `+N` overflow chip, used for member previews.

| Property | Token | Value |
|---|---|---|
| Overlap | `component.avatar-stack.overlap` | `-8px` margin-left on all but first |
| Stack order | `component.avatar-stack.stack-order` | each avatar sits above the one before it; the last item (the `+N` chip, when there is one) is on top |
| Ring | `component.avatar-stack.ring` | 1px transparent cutout — each avatar is masked around the next one, which sits above it, so the real background shows through. No colored stroke. |
| Max shown | `component.avatar-stack.max-shown` | 3 (compact stack; see Fill mode) |
| Overflow chip | `component.avatar-stack.overflow-chip` | same size as the stack's avatars, `+N` |

The overlap and the 1px ring are the same at every size.

## Fill mode

One row that shows as many avatars as fit its width. Use it where the point is a sense of how
many people are in a club, not who they are (e.g. the Join screen's member row). Values are in
`component.avatar-stack.fill`.

- **Size:** `lg`, fixed. The avatars are never stretched or shrunk to fill the width.
- **How many:** count the slots that fit (`fill.slots`). If everyone fits, show them all and no
  chip. If not, show one fewer than the slots and end with `+N`, where N is the club's total
  minus the avatars shown.
- **The total comes from the member count**, not from the list of avatars: a preview list can be
  capped shorter than the club.
- **One row, centered.** It never wraps to a second row.
- **Hues:** each member keeps their usual deterministic hue. The own-user copper is used only if
  the viewer is in the row.

```html
<div class="kluvs-avatar-stack kluvs-avatar-stack--fill">
  <div class="kluvs-avatar kluvs-avatar--hue-0">MR</div>
  <div class="kluvs-avatar kluvs-avatar--hue-5">DO</div>
  <!-- …as many as fit… -->
  <div class="kluvs-avatar-stack__overflow">+33</div>
</div>
```

On web, the number of slots depends on the container's width, so compute it when that width
changes.

## Web

Use the `.kluvs-avatar-stack` container.

```html
<div class="kluvs-avatar-stack">
  <div class="kluvs-avatar kluvs-avatar--hue-0" style="width:24px;height:24px;font-size:10px;">AB</div>
  <div class="kluvs-avatar kluvs-avatar--hue-1" style="width:24px;height:24px;font-size:10px;">CD</div>
  <div class="kluvs-avatar kluvs-avatar--primary" style="width:24px;height:24px;font-size:10px;">EF</div>
  <div class="kluvs-avatar-stack__overflow">+2</div>
</div>
```
