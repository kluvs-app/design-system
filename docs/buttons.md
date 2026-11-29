# Buttons

Action triggers used throughout the app. Kluvs uses a hierarchy of action weights to keep the interface quiet and focused.

## Action Hierarchy

### 1. Primary (`PrimaryButton` / `.btn-primary`)
The single most important action on a screen. High-contrast copper fill.
- **Rules:** Only one primary CTA per view (exception: Login/SignUp pairs).
- **Style:** Copper `#D16D30` fill, white text, 12px radius.

### 2. Secondary / Outlined
Supporting actions or secondary options. Two independent components, not two states of one —
each usable on its own:
- **`SecondaryButton`** (`.kluvs-btn-secondary`) — outlined copper border/text. The "active"
  emphasis variant.
- **`OutlinedButton`** — outlined grey border/text. The "muted" variant. Distinct from the
  Ghost/Text role below, which has no container at all.
- **Style:** 12px radius on both.

### 3. Ghost / Text (`TextButton` / `.btn-ghost`)
Low-emphasis actions like "Forgot password?" or "Cancel."
- **Style:** No container. Copper or grey text, selected via an `emphasized` flag — `emphasized
  = true` for copper (e.g. "Forgot password?"), `false` (default) for grey (e.g. "Cancel").

### 4. Social / OAuth (`SocialButton` / `.btn-social`)
Fixed brand-branded buttons for authentication.
- **Providers:** Discord (`#5865F2`), Google (`#F2F2F2` / `#1F1F1F`), Apple (`#0F0F0F`).
- **Style:** 12px radius, brand fill is fixed regardless of light/dark theme.

### 5. Icon-only (`IconButton`)
A tappable icon with no container of its own — not a member of the filled/outlined/text
hierarchy above, just the icon made clickable, with a 48dp touch target and ripple.

## Disabled

Every button and pill has a disabled state, and it follows one rule: **same shape and size;
whatever carries the contrast drops to a color role** (`component.button.disabled`).

| Part | Disabled |
|---|---|
| Text and icons | `disabled` |
| Fill (Primary, Social) | `divider` |
| Outline (Secondary, Outlined, outlined icon, pills) | `divider` |
| Social provider logo | greyscale |

- **No transparency and no copper tint.** A faded copper button still reads as "the action",
  only weaker; a grey one clearly reads as unavailable.
- **Social buttons** drop their provider fill when disabled, so a disabled sign-in button can't be
  mistaken for a working one.
- **A disabled Toggle pill keeps its value:** if it's on, it keeps its check and on label, in grey.
- **Touch and pointer:** a disabled button ignores taps and shows no press or hover feedback.

**When to disable.** Any button may be disabled. The two common reasons:
1. **Not ready yet:** a form's Primary while its fields are empty or invalid (e.g. Post with an
   empty field or over the character limit).
2. **Busy:** a button whose own action is running, together with the "…" label (e.g. "Saving…").

If an action isn't available at all for this user (not "not yet"), prefer leaving the button
out over showing it disabled.

## Button sizes

Every button is **40 high** on every platform (the Material 3 container height), with a **48 touch target**: the visible button stays 40 and the extra tappable area is invisible. On web the 48 applies on touch screens only (`@media (pointer: coarse)`); with a mouse the visible size is the click target. Values live in `tokens.json` under `component.button.*`.

| Button | Visible size | Radius | Side padding | Touch target |
|---|---|---|---|---|
| Primary, Secondary, Outlined | 40 high | 12 | 24 | 48 |
| Text / Ghost | 40 high | — | 12 | 48 |
| Social | 40 high, icon 20 | 12 | — | 48 |
| Icon-only | 24 icon | — | — | 48 |
| Outlined icon | 40 × 40, icon 20 | 12 | — | 48 |

Outlined borders are 1px. Social buttons keep the provider's fixed colors and logo, which the provider's own guidelines require.

---

## Pills

One family with one shape. Behavior decides the color: **green means "that worked"** (temporary),
**copper means "this is on"** (lasting). Two components: `TriggerPill` fires a one-shot action,
`TogglePill` holds an on/off state.

### Shared shape

| Property | Token | Value |
|---|---|---|
| Height | `component.button.pill.height` | 32, side padding 16 (12 on the side of a leading icon) |
| Radius | `radius.pill` | pill |
| Outline | `component.button.pill.border-width` | 1px, no fill |
| Label | `component.button.pill.font-*` | 12px, medium, +0.04em |
| Icon | `component.button.pill.icon-size` | optional, 16, leading |
| Touch target | `component.button.pill.touch-target` | 48 |
| Idle | `component.button.pill.border` / `.text` | grey border and grey text |

**One width for both states.** A labelled pill is as wide as its widest state (label plus icon),
with the content centered, so it never changes width or moves what's next to it when it
switches. Lay both states' contents in the same place and keep the inactive one invisible but
still measured.

### Trigger (`TriggerPill` / `.kluvs-btn-pill`)

Fires a one-shot action (e.g. "Copy Club ID").

| State | Look |
|---|---|
| Idle | grey border and text |
| Success | `success` border and text, a leading check and a new label ("Copied", no exclamation mark). Reverts to idle on its own after about 2 seconds |

### Toggle (`TogglePill`)

Holds an on/off state. Copper is allowed when on because it's an active state.

| Form | Off | On |
|---|---|---|
| Labelled (e.g. "I'm ready" / "Ready" on a Board) | grey border and text | copper border and text, a leading check, its on label |
| Icon-only (e.g. like/unlike a book) | 36 circle (`component.toggle-pill.*`), 16 icon, grey border and unfilled icon | copper border and filled icon |

The icon-only form keeps its 36 circle and 48 touch target; its outline is 1px like every other
pill. Not a member of the Segmented Control family below: segmented controls pick one of several
options; a `TogglePill` is strictly on/off.

---

## Segmented Control (`.kluvs-segmented`)

Pill-shaped multi-option toggle: a single container with a hairline divider between segments
(none before the first), never separate gapped buttons.

Sizes: the text variant is 34 high; the icon variant uses 28 × 28 segments. In both, every segment has a 48 invisible touch target (`component.segmented-control.touch-target`).

### Filled variant — Track-By (`ToggleControl`)
Used for Page / Percent toggles. Active segment fills with brand primary, `onPrimary` text.

### Status-icon variant — RSVP (`AttendanceControl`)
Used for attendance (Yes / Maybe / No). Icon-only segments tinted by status.

| Segment | Active Background | Active Color |
|---|---|---|
| Yes   | `--kluvs-success-subtle` | `--kluvs-success` |
| Maybe | `--kluvs-warm-dark-card-2` | `--kluvs-warm-fg-primary` |
| No    | `--kluvs-danger-subtle` | `--kluvs-danger` |

## Web Snippets

```html
<!-- Primary -->
<button class="btn-primary">Continue</button>

<!-- Pill -->
<button class="kluvs-btn-pill">Copy ID</button>

<!-- Segmented -->
<div class="kluvs-segmented">
  <button class="kluvs-segmented__option kluvs-segmented__option--active">Page</button>
  <button class="kluvs-segmented__option">Percent</button>
</div>
```
