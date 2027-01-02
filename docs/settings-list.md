# Settings List

The rows of Settings and its sub-pages (Notifications, Account): one row per setting, link or sign-in method, gathered in groups. The screen itself is specified in `docs/screens/settings.md`.

Only for Settings. Member rows, shelf entries, club lists and the discussion timeline have their own specs and don't follow this one.

## Group

An optional heading, a card holding the rows, and an optional note under the card.

| Part | Rule | Token |
|---|---|---|
| Heading | Eyebrow, `contentMuted`, inset 4 from the card's edge, 8 above the card | `component.settings-list.heading-gap` |
| Card | Standard card (`docs/cards.md`): `card` role, card radius; on light, a `divider` border and the card shadow | |
| Note | Caption, `contentMuted`, inset 4, 8 below the card. Explains a rule that covers the whole group ("These apply to every club you're in.") | `component.settings-list.note-gap` |
| Width | Fills its pane up to 640, then stays centered | `screen.settings.content-max` |
| Between groups | 24 | `component.settings-list.group-gap` |

A group with a single row is fine (a heading over one card). A group without a heading is for the first group of a page (the profile row on Settings) or one that hangs off the group above it (Change Password under the sign-in methods).

## Row

| Property | Rule | Token |
|---|---|---|
| Height | 52 minimum; grows with a two-line caption | `component.settings-list.row-min-height` |
| Padding | 16 left and right, 10 top and bottom | `component.settings-list.row-padding-h`, `row-padding-v` |
| Gap | 12 between the row's parts | `component.settings-list.row-gap` |
| Label | Label family, `content` | |
| Caption | Optional, under the label. Caption family, `contentMuted`. Says what the setting covers or what the row is linked to | |
| Leading | Optional, 20 box: an icon from `assets/icons/` in `contentMuted`, or a brand mark from `assets/brands/` in its own colors | `component.settings-list.leading-size` |
| Divider | Hairline `divider` between rows, inset 16 from the start; none above the first row | `component.settings-list.divider-inset` |

Rows in one group are either all with leading marks or all without, so the labels line up.

## Trailing

Each row ends in **one** of these. The mark tells the reader where the row goes before they tap it.

| Trailing | Means | Size |
|---|---|---|
| `ic_chevron_right` | Opens a page in the app | 18, `contentMuted` |
| `ic_external_link` | Opens in the browser (in-app browser tab on mobile, a new tab on web) | 16, `contentMuted` |
| Nothing | Opens a sheet or dialog over this page (Credits, Change Password) | |
| Value + chevron | A Caption value in `contentMuted` before the chevron summarizes the page behind it ("All on", "3 on") | |
| Switch | `docs/switch.md`. The setting takes effect on tap | |
| Segmented Control | `docs/buttons.md`, text variant. For a choice of two or three short options (Theme) | |
| Outlined pill | `docs/buttons.md`. A one-word action the row needs: "Link", "Add" | |
| Text button | `docs/buttons.md`, grey. A secondary action: "Unlink" | |

## Tapping

- **The whole row is the target** when it ends in a mark, a value or a Switch.
- **Only the control is** when it ends in a pill, a Text button or a Segmented Control. The rest of the row does nothing, so a tap near "Unlink" can't unlink by accident.

## States

- **Open** (the list sits beside its page, `docs/screens/settings.md`): the row whose page is showing takes the `primary-subtle` fill and a 3px `accent` bar on its leading edge. Rows that open a page drop their chevron there, and keep their value.
- **Disabled:** label and caption drop to `disabled`; a Switch shows its own disabled state and keeps its value.
- **Pressed (mobile):** the platform's own feedback (ripple on Android, highlight on iOS), clipped to the row.
- **Hover (web):** the row fills with `cardAlt`; the dividers next to it hide.
- **Focus (web, keyboard):** the standard 2px `primary` focus ring, inside the row.

## Notice

A card at the top of a settings page for a condition outside the app that stops the page's settings from working (today: notifications turned off for Kluvs in the system, or not allowed yet). It is the one thing to fix on the page, so it is the page's one accent.

| Part | Rule | Token |
|---|---|---|
| Container | Highlighted card (`docs/cards.md`), 16 padding, 24 above the first group | `component.settings-list.notice-padding` |
| Icon | `ic_info`, 20, `accent`, leading, aligned to the title | `component.settings-list.notice-icon-size` |
| Title | Label family, `content`. Says what's off ("Notifications are off for Kluvs") | |
| Body | Caption family, secondary text. One sentence on what fixing it gives | |
| Action | One Primary button (`docs/buttons.md`), under the body: "Open Phone Settings" when blocked, "Turn On" when not asked yet (it asks for the permission) | |

- The rows under it stay and go disabled, still showing their values, so nothing looks lost.
- It goes away by itself once the condition clears; the page checks again each time it comes back into view.
- Not for errors, being offline (`docs/states.md`) or the result of an action (Snackbar). Never on a page whose settings still work.

## Accessibility

- Rows that open something are buttons (or links, for external rows) named by their label; the caption is their description.
- External rows announce that they open in the browser.
- A Switch row is a switch named by its label (`docs/switch.md`).
- The heading is a heading, so screen readers can jump between groups.
