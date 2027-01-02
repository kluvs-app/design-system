# Navigation

The primary structural anchors of the Kluvs application.

## 1. Top Bar

Two distinct components serving two distinct roles — not one replacing the other.

### Persistent chrome bar

Fixed application header carrying identity and global navigation, not page-specific content.
- **Height:** 52px (`component.bars.chrome-bar-height`).
- **Background:** `surface.warm-dark.bar` (`#1A140F`) on dark / White on light.
- **Content:** Brand wordmark "KLUVS" (Garamond, Bold, 20px), leading back affordance when
  drilled into a page, trailing avatar/overflow menu for global actions (edit profile,
  appearance, sign out).
- **Not in the app itself:** screens with the main navigation (§ 5) don't show it, at any width. The
  rail and sidebar carry the brand, and the global actions are in Settings.

### Editorial page header (`TopAppBar`)

Per-screen identity header, distinct from the persistent chrome bar above — the two can
coexist (the chrome bar stays fixed; `TopAppBar` is the page's own content underneath it). An
eyebrow-style **header** label (e.g. "Profile", "Club", "Library" — Eyebrow family, uppercase,
tracked) always shown in the top row, optionally paired with a big serif **title** underneath
(Headline family — the actual name/value: a profile name, a club name, "My Shelf").

- **Height:** 56px header row; +64px when a title is present (`component.bars.app-bar-row-height`, `app-bar-title-height`).
- **Two modalities, one component:** passing a title puts the bar in its full two-row form;
  omitting it collapses the bar to the single header row. Not two separate components — a
  screen picks the mode by whether it has a title to show, the same way a detail screen has
  something to name and a settings screen doesn't.
- **Back button:** optional, leading, in the header row.
- **Action:** optional, trailing, in the header row — a single icon or an arbitrary composable
  (e.g. a button), not a fixed slot type.

Distinct from the Sub Bar/Tab Strip below, and from the FAB (§6) — the top bar's trailing
action is a screen-level utility (search, overflow), never a primary creation action.

### Search (`SearchTopAppBar`)

`TopAppBar` with search baked in. Tapping the search action unfurls a search field in from the
right (scale-x reveal), fading the header/title out and collapsing the bar down to its
single-row height for the duration of the search — regardless of whether the bar was in
one-row or two-row mode beforehand. See `docs/inputs.md`'s `SearchField` for the field itself.

### Detail screens

A detail screen (e.g. a Discussion) is pushed from a list and has its own address. Its top bar
is a `TopAppBar` header row:

- **Leading:** back arrow. It returns to wherever the user came from (Club, Me, …). With no
  history (e.g. opened from a shared link), it goes to the screen's parent (the club).
- **Header:** an Eyebrow naming the kind of screen ("Discussion", "Past Discussion"), with the
  screen's own title in Headline under it.
- **Trailing:** an overflow `ActionMenu` with Edit and Delete, only for members allowed to use
  them (club owners and admins). No overflow for everyone else.

**In windows from 840** (`docs/layout.md` § Panes), the detail screen replaces the pane next to
the list it came from; the list stays visible with its parent still selected, which shows where the
user is. The same header row sits at the top of the pane, with nothing above it: no breadcrumb. The
back arrow stays when it leads to something that isn't on screen (a Discussion, back to its club)
and goes when it would lead to the list beside it (a club).

---

## 2. Action Menu (`ActionMenu`)

Small anchored popover of plain-text actions (e.g. "Share"/"Edit"/"Delete", "Change Role"/
"Remove Member") — not a bottom sheet, not a modal. Real usage across the app is uniformly 1-3
items with no icons or subtext; a bottom-sheet action list is a different, heavier component
reserved for a genuinely longer or richer menu, not built until one is actually needed.

- **Trigger:** a "..." (overflow) icon button, or any icon.
- **Item style:** Eyebrow family (uppercase, tracked) — menu actions are interface chrome, not
  content, matching `TopAppBar`/modal headers. Destructive items (Delete, Remove) tint danger-red.
- **Width:** not overridden — inherits the platform menu's own default content-based clamp
  (112dp minimum, 280dp maximum), so a single short label doesn't render as an odd tiny square
  and a long one doesn't stretch edge-to-edge.
- Distinct from `Dropdown` (`docs/dropdowns.md`) — same anchored-popover mechanism, different
  represented concept: `Dropdown` picks a persisted value, `ActionMenu` fires a one-shot command.

---

## 3. Sub Bar

Secondary context header (e.g. Club Name).
- **Height:** 32px (`component.bars.sub-bar-height`).
- **Style:** Subtle border top/bottom, 12px IBM Plex Sans Medium.

---

## 4. Tab Strip

- **Height:** 48px (`component.tab-strip.height`, the Material tab height).
- **Style:** 13px labels, 2px copper underline on the active tab.
- **Used for:** the Clubs screen's Overview / Discussions / Members row.

---

## 5. Main navigation

The app's top-level places. The window's width picks the form (`docs/layout.md`), on every platform:

| Window | Form | Brand |
|---|---|---|
| Under 600 | **Bottom bar**, 80 high (`component.bars.bottom-nav-height`) | None |
| 600 to 1199 | **Rail** on the leading edge, 80 wide (`component.rail`) | The mark, at the top |
| 1200 and up | **Sidebar** on the leading edge, 220 wide (`component.sidebar`) | The lockup, at the top |

- **Bar and rail items:** the icon in a pill, with its label under it. Selected: a copper-tinted pill (`primary-soft`), and the icon and label in `accent`.
- **Sidebar items:** the icon and label on one row. Selected: the whole row takes the tint instead of a pill.
- **Short windows** (under 480 high): the rail's items close up (`component.rail.item-gap-short`), so all four fit on a phone on its side.
- **Idle:** icon and label in `contentMuted`, with the outlined icon; selected uses the filled one (`docs/icons.md` § Fill).
- **Surface:** the bottom bar uses the `nav` color; the rail and sidebar use the `bar` role, with a hairline `divider` on their inner edge.

### Destination set

The main navigation holds only true top-level, always-reachable places, not every feature area. A place earns a spot when a user would expect to jump to it directly from anywhere in the app, not just from within a flow that leads to it. The same three, in the same order, at every width:

1. **Me:** profile and reading.
2. **Clubs:** the club list / switcher.
3. **Books:** the personal shelf. Book detail and search are reached *from* here; they aren't places of their own.

Grow the count deliberately, not by default. A screen that's only ever reached through one flow (e.g. Book Search, reached from Books) never gets its own spot.

### Settings

Settings is a shortcut that shows when there's room, not a fourth place. In the rail and sidebar it sits alone at the bottom, apart from the three (`ic_settings`, `ic_settings_outlined`).

| | Under 600 | From 600 |
|---|---|---|
| Ways in | Me's overflow menu | The Settings item, and Me's overflow menu |
| Selected in the navigation | Me | Settings |
| Back arrow on the settings list | Yes, to Me | None |

Resizing or folding while in Settings switches between the two columns and keeps the page and anything typed.

Nothing else goes at the bottom: theme, help, sign out and the version are in Settings (`docs/screens/settings.md`).

---

## 6. Floating Action Button (FAB)

Primary creation actions on a list-root screen (e.g. "New Club") use a FAB, not a top-bar icon. The top bar's trailing slot is reserved for a screen-level utility (search, filter) — conflating "create" with "utility" in the same slot reads ambiguous. One FAB per screen, bottom-right, `radius.lg` (16px), copper fill, white icon.

**When the list sits beside its detail** (windows from 840), the FAB gives way to an `ic_add` icon button in the list's own header, so it doesn't float over the detail. On Clubs it opens an `ActionMenu`: "New club" and "Join with code".

---

## 7. Screen-level shortcuts (skip the sheet)

Not every action needs a modal or bottom sheet — some are cheaper done inline or handed off to the OS. Reach for a sheet only after ruling these out:

| Action | Pattern instead of a sheet | Why |
|---|---|---|
| Avatar / photo change | OS image picker, launched directly on tap | The picker *is* the flow — a form step in front of it just adds a tap. |
| Editing a short field (name, handle) | Inline tap-to-edit in place | A one- or two-field edit doesn't need to leave the screen. |
| Sharing a club / link | OS share sheet (`Intent.ACTION_SEND` / `UIActivityViewController`) | The platform's share surface already does this better than a custom "copy link" dialog. |
| Small numeric bumps (reading progress by one chapter/percent) | Inline stepper on the row itself | Covers the common case; the full entry form (page/percent toggle, exact value) stays available as a sheet for precise edits. |

See `docs/modal.md` for the sheet-vs-dialog decision once you've ruled out an inline/native alternative.
