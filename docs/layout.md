# Layout

How a screen uses the window it gets. One set of rules for phones, foldables, tablets and desktop browsers: **the window's size decides the layout, above all its width, never the platform or the device.** A phone-width browser window gets the phone layout, and an unfolded phone gets the same layout as a browser window of that width.

This doc covers the window and its panes. The navigation itself is in `docs/navigation.md`; what goes where on one screen is in `docs/screens/`.

Mocks, each with a live window to resize: `preview/screens-clubs-adaptive.html`, `preview/screens-discussion-adaptive.html`, `preview/screens-books-adaptive.html`, `preview/screens-me-adaptive.html`, `preview/screens-settings-adaptive.html`.

## Window widths

| Window | Navigation | Panes | Starts at |
|---|---|---|---|
| Under 600 | Bottom bar | One | |
| 600 to 839 | Rail, 80 wide | One | `layout.window.medium` |
| 840 to 1199 | Rail, 80 wide | Two | `layout.window.expanded` |
| 1200 and up | Sidebar, 220 wide | Two | `layout.window.large` |

- Measure the app's **window**, not the screen. In split screen, or in a small browser window, the app gets the narrow layout.
- Widths are in dp, pt or CSS px. They are Android's standard breakpoints.
- **Windows under 480 high show one pane,** whatever their width (`layout.window.two-pane-height`). That's a phone on its side: two panes would leave each one too little to read. The navigation still follows the width. Where these docs say two panes "from 840", they mean in windows at least 480 high.

## Panes

A pane is a part of the window that scrolls by itself. From 840, a screen that is a list with something behind each row shows both at once.

| Screen | List pane | Beside it, from 840 |
|---|---|---|
| Clubs | The club list, 300 (`layout.list-pane`) | The chosen club, then any discussion opened from it |
| Books | The shelf, which takes the remaining width | The chosen book, 420, or 480 from 1200 (`screen.books.detail-pane`, `detail-pane-large`) |
| Settings | The settings list, 360 (`screen.settings.list-pane`), so the theme control fits | The chosen page |
| Me | None | None: one pane at every width |

- **The list stays** while the other pane changes, and keeps its scroll position. The open row is marked.
- **Something is already open** in Clubs (a club) and Settings (Edit Profile). Books opens with the shelf alone, filling the window, until a book is picked; its pane closes with ×.
- **Under 840,** what you open covers the list, with a back arrow.
- **The back arrow shows only when it leads somewhere that isn't on screen.** A club has none beside the club list; a discussion always has one, back to its club.
- A hairline `divider` separates panes. There is no scrim and no shadow: neither pane is on top of the other.

## Inside a pane

A pane lays itself out by **its own width**, not the window's. The same club page then works alone on an unfolded phone and beside the list on a tablet.

| Pane width | What changes | Token |
|---|---|---|
| From 480 | Sideways rows of covers or plates become a wrapping grid | `layout.pane.grid` |
| From 640 | Headers grow, and their details go on one row. A club shows everything on one page instead of tabs | `layout.pane.roomy` |
| From 720 | Room for a second column: attendance beside the Board, Your Clubs on Me, the card beside the Edit Profile form | `layout.pane.columns` |
| From 860 | Wider gutters | `layout.pane.wide` |

Not every screen uses every step; each screen's own spec says which it uses.

**Content stops growing** before its lines get too long, and stays centered in the pane: 640 for settings rows, 720 for a book, 960 for Edit Profile in two columns, 1200 for Me, 1300 for a club or discussion (`content-max` in each `screen.<name>` group).

## Sheets and dialogs

These follow the **window**, since they sit over all of it.

- **Forms and pickers** are bottom sheets under 600 and centered dialogs from 600.
- **Confirmations** are centered dialogs at every width.
- **The Board's composer** is a sheet under 600 and opens in place from 600.

The rest is in `docs/modal.md`.

## Resizing, folding and rotating

The window can change width at any moment. When it does:

- **Stay in the same place:** the same club, discussion, book or settings page, with the same tab chosen.
- **Keep what was typed,** switches and choices included, even when a sheet turns into an inline form. Resizing never asks about unsaved changes.
- **Going narrower,** two panes become one. Returning to the wider width brings back the same pair.
- **Never lock** the orientation or the window's size, and never letterbox: the app fills the window it has.

## What may differ by platform

Layout doesn't. Behavior that belongs to the platform does:

- hover, keyboard focus and shortcuts, wherever there is a pointer or a keyboard
- share sheets, photo pickers and other system screens
- the system's back gesture and the browser's back button, which do the same as the back arrow
