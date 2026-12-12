# Color Roles

`colors_and_type.css` and `tokens.json` define the raw color scale (warm-dark stack,
web-canonical stack, brand, status — see the README's token namespacing section). This doc
defines the **semantic role layer** on top of that scale: names for what a color *represents*
(card, bar, divider, muted text) rather than its raw value, so components ask for a role, not
a hex.

Do not read raw tokens directly from component code on any platform — always go through the
role layer below. This is what lets a component swap dark/light (or a future re-tint) without
touching call sites.

## Roles

| Role | Represents | Dark token | Light token |
|---|---|---|---|
| `background` | Page/screen background | `--kluvs-warm-dark-base` | `--kluvs-surface-light` |
| `bar` | Modal/dialog/sheet/app-bar chrome — one rung between background and card | `--kluvs-warm-dark-bar` | `--kluvs-surface-light-bar` |
| `card` | Standard raised surface — cards, inputs | `--kluvs-warm-dark-card` | `--kluvs-surface-light-raised` |
| `cardAlt` | Card-on-card / secondary raised surface | `--kluvs-warm-dark-card-2` | `--kluvs-surface-light-deep` |
| `divider` | Hairlines, borders, unfocused field outlines | `--kluvs-warm-dark-card-2` | `--kluvs-divider-light` |
| `content` | Primary body/label text on a surface | `--kluvs-content-dark-primary` | `--kluvs-content-light-primary` |
| `contentMuted` | Meta/supporting text (captions, unfocused labels) | `--kluvs-warm-fg-tertiary` | `--kluvs-content-light-tertiary` |
| `labelVariant` | Wordmark, avatar initials, role labels, input labels | `--kluvs-warm-fg-primary` | `--kluvs-content-light-label-variant`¹ |
| `placeholder` | Placeholder text | `--kluvs-warm-fg-placeholder` | `--kluvs-content-light-placeholder` |
| `disabled` | Disabled text/content | `--kluvs-warm-fg-disabled` | `--kluvs-content-light-disabled` |
| `accent` | Copper — primary CTA, active state (one per view) | `--kluvs-primary` | `--kluvs-primary` |
| `onAccent` | Text/icon on an `accent` surface | `--kluvs-on-primary` | `--kluvs-on-primary` |
| `secondary` | Teal-green accent in spot illustrations (`docs/illustrations.md`). Not for success | `--kluvs-secondary` | `--kluvs-secondary` |
| `tertiary` | Admin role / info accent | `--kluvs-tertiary` | `--kluvs-tertiary` |
| `danger` | Destructive actions, error state: text, icons, borders and fills | `--kluvs-danger` | `--kluvs-danger` |
| `dangerSubtle` | Danger-tinted fill (destructive warning boxes) | `--kluvs-danger-subtle` | `--kluvs-danger-subtle` |
| `success` | Success state: text, icons, borders and the Snackbar spine. No white text on it | `--kluvs-success` | `--kluvs-success` |
| `offline` | Offline banner fill (deep wine) — a connectivity state, not an error | `--kluvs-wine` | `--kluvs-wine` |
| `onOffline` | Text on an `offline` surface | `--kluvs-on-wine` | `--kluvs-on-wine` |
| `successSubtle` | Success-tinted fill (e.g. pressed "yes" RSVP) | `--kluvs-success-subtle` | `--kluvs-success-subtle` |

¹ Not yet a named CSS custom property — `colors_and_type.css` currently only defines this
inverse pairing in a comment (`--kluvs-warm-fg-primary`: "inverts to ... dark chocolate on
light surfaces"). Value is `#140F0D` (same as `--kluvs-warm-dark-base`). Should get a real
`--kluvs-content-light-label-variant` custom property next time this file is touched — flagged
here, not fixed as part of a docs-only pass.

`accent`/`onAccent`/`secondary`/`tertiary`/`offline`/`onOffline` don't switch between dark/light:
same values on both surfaces. `danger` and `success`, with their hover and subtle variants, do:
each has a dark and a light value under one name (`color.status` and
`color.status.light-surface` in `tokens.json`).

## One red, one green

`danger` is the only red and `success` the only green for status. Name a color by its meaning,
not by the component using it: no `snackbar-error`, no `button-red`. Hover, subtle fill and soft
border are variations of the same color, not separate colors.

- **Known trade-off on dark:** one red has to work both behind white text and as text. `danger`
  is balanced between the two, so white on a `danger` button (4.14:1), `danger` text on a card
  (4.04:1; 3.73:1 inside a `dangerSubtle` box on a card) sit under AA's 4.5:1. No single red
  passes all of them. Don't add a second red to fix it. If full AA becomes a requirement, or
  readers report trouble, add one token for red text and keep `danger` as the fill.
  `success` text on `successSubtle` on a card is a similar near miss (4.21:1).
- **Never by color alone:** this red and green can look alike to color-blind readers, so every
  status color comes with an icon or words that say the same thing.

## Platform implementations

- **Android** (`kluvs-mobile/designsystem/.../theme/KluvsColors.kt`): `KluvsColors` data class,
  `kluvsColorsDark`/`kluvsColorsLight` instances, exposed as `KluvsTheme.colors.<role>`. Ships
  as of `kluvs-mobile`'s Android `:designsystem` module (2026-07-23) — see the pending-
  propagation note in `CLAUDE.md`. M3's own `ColorScheme` (`MaterialTheme.colorScheme`) is kept
  only as a compat shim for stock M3 widgets that read it internally (Button, TextField,
  Scaffold) — new Kluvs component code should never read `colorScheme` directly.
- **Web**: not yet a discrete role layer — components read the raw `--kluvs-*` custom
  properties in this table's Dark/Light columns directly. Formalizing a web-side role
  abstraction (e.g. a Tailwind theme extension) is unstarted, tracked in `CLAUDE.md`'s
  pending-propagation section alongside the typography/button model.
- **iOS**: `KluvsTheme.colors` carries all 20 roles and adapts to light/dark. Call-site migration is partial (41 of 75 app files). The remaining raw reads are tracked in `CLAUDE.md`.
