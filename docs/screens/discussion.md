# Discussion screen

One discussion of a club's reading session: when and where it is, who's coming, the members' Board, and the member's private notes. This doc covers **composition only**: which parts go where, at each width and in each phase. Widths are the pane's own (`docs/layout.md` § Inside a pane) unless it says window. Every part's own look lives in its component doc, linked below; values live in `tokens.json`.

Mocks: `preview/screens-discussion-adaptive.html` (every width), `preview/screens-discussion.html` (mobile), `preview/screens-discussion-web.html` (web), `preview/screens-discussion-states.html` (states).

## Entry and navigation

- Opened from any list of discussions (the club's overview and timeline, the active session, "Up next" on Me). It has its own address.
- The top bar follows `docs/navigation.md` § Detail screens: back arrow, an Eyebrow ("Discussion", or "Past Discussion" once it has happened), and an overflow menu with Edit and Delete for club owners and admins only. Edit opens the existing discussion sheet; Delete asks in a dialog (`docs/modal.md`).

## Layout, top to bottom (panes under 640)

1. **Header:** the discussion title (Headline S), then one row each, with a leading icon (`screen.discussion.meta-icon`) in `contentMuted`:
   - date and time (`ic_schedule`; "Held on …" with `ic_check` once past)
   - location (`ic_location`), left out when there is none
   - the book's title in italic Title S (`ic_book`)
2. **Attendance card** (`docs/attendance.md` § 1).
3. **Tabs:** Board / My Notes (Tab Strip, `docs/navigation.md` § 4). The Board opens by default.
4. **The selected tab's content:**
   - **Board:** the Composer trigger (`docs/posts.md` § 4), the Ready row (a hint in italic Caption, "Done the reading? Let the club know.", and the labelled Toggle pill "I'm ready" / "Ready", `docs/buttons.md` § Pills), then the feed (`docs/posts.md`).
   - **My Notes:** a line "Only you can see your notes." (Caption with `ic_lock`, `screen.discussion.lock-icon`), then a multiline field in Body L with autosave (`docs/inputs.md` § Autosave status). No Save button.

Gutters and the gaps between header, attendance and tabs are `spacing.5`; the gap between the tab strip and its content is `spacing.4`.

## Wider panes and windows

- **Windows from 840:** the screen replaces the club's pane, beside the club list (`docs/navigation.md` § Detail screens).
- **Panes from 640, masthead:** the same header, with the title in Headline L and the date, location and book on one row while they fit, wrapping when they don't. A divider closes the masthead.
- **Panes from 720, two columns below it** (`screen.discussion.columns`): the tabs and their content on the left; the attendance column on the right (`docs/attendance.md` § 3), sticky. Under 720 the attendance card stays above the tabs.
- **Windows from 600:** the composer opens in place instead of in a sheet (`docs/posts.md` § 4).

## Phases

- **Phase 1 (no Board):** no tab strip. In its place, a row of the tab strip's height (`component.tab-strip.height`) with the "My Notes" Eyebrow and the same hairline, then the notes content. Everything above it is unchanged, so adding the Board swaps that one row.
- **Phase 2:** the layout above.

## States

- **Loading:** the header and attendance show at once from the list that opened the screen; only the Board waits, with the spinner in its place. Opened with nothing cached, the whole screen shows the full-screen spinner. Pull to refresh uses the platform's indicator; there are no live updates.
- **Empty Board:** `empty-board` at the inline size, "Start the conversation." and "Nobody has posted yet.", with no button: the composer above is the next step (`docs/states.md` § 3).
- **Board error:** a section-level error in place of the feed, with the composer and Ready row hidden (`docs/states.md` § 2).
- **Past discussion:** three signals: the "Past Discussion" eyebrow, the "Held on …" date row with a check, and read-only attendance. The Board stays open for posts; the Ready row is gone and Ready entries switch to past tense.
- **Member vs. owner/admin:** the only differences are the top bar's overflow and the overflow on other people's posts (`docs/posts.md` § 1).
