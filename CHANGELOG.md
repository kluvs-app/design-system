# Changelog

All notable changes to the Kluvs Design System are documented here.

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
Versioning: [Semantic Versioning](https://semver.org/spec/v2.0.0.html) — adapted for design systems:

| Bump | When |
|---|---|
| **MAJOR** | Breaking token renames, removed components, color value changes that affect rendered output |
| **MINOR** | New tokens, new components, new assets — backwards-compatible additions |
| **PATCH** | Documentation corrections, discrepancy fixes, non-visual tweaks |

---

## [Unreleased]

### Added — layout for every window width

- `docs/layout.md` and the `layout` tokens: one set of rules for phones, foldables, tablets and web, chosen by the window's width and never by the platform. Two panes from 840, in windows at least 480 high. New `content-max` and pane widths in `screen.*`.
- `docs/navigation.md` § 5: the main navigation is a bottom bar, a rail from 600 or a sidebar from 1200 (`component.rail`, `component.sidebar`), with the same three places in the same order (Me, Clubs, Books). Settings has its own item at the bottom of the rail and sidebar.
- `docs/navigation.md` § 1 and § 6: the chrome bar isn't shown on screens with the main navigation; beside a detail, a list's FAB becomes a + in its header.
- `docs/screens/discussion.md`, `docs/screens/settings.md`, `docs/attendance.md`, `docs/posts.md`, `docs/modal.md`, `docs/states.md` and `docs/typography.md`: layout rules that were split into "mobile" and "web at `lg`" are now by window or pane width, on every platform. Forms are sheets in windows under 600 and dialogs from 600. `screen.discussion.web-columns` is renamed `columns`.
- `docs/screens/settings.md`: Settings covers web too, with the list and its page side by side from 840.
- `ic_settings_outlined`, for the unselected Settings item.
- `preview/screens-*-adaptive.html`: Clubs, Discussion, Books, Me and Settings at every width.

### Added — Member Card

- `docs/member-card.md`, `component.member-card`, `.kluvs-member-card` and `preview/components-member-card.html`: a member's profile as their plate with a label on it, portrait in the app and landscape in Discord. `preview/screens-member-card.html` shows it in place.
- `docs/modal.md`: viewing a member's detail opens the Member Card; it was an inline row expansion.
- `README.md` and `CLAUDE.md`: Member Card plates are a named exception to the no-background-illustration rule.

### Changed — Settings

- `docs/screens/settings.md`: Edit Profile is a full page instead of a sheet, with the member's card as a live preview over their photo, name, handle and plate; Account moves up to second. New `screen.edit-profile` tokens and `preview/screens-edit-profile.html`.

### Changed — site

- `index.html`: links to the screen mocks show only when the site runs locally, not on the public site. Mark new ones with `data-local`.

### Fixed — documentation

- `README.md`: the contrast table uses the light page's real color, `#F2EDE5`; copper on it is 3.03:1.
- `docs/modal.md` and `tokens.json`: references to token names that don't exist now point at the real ones (`radius.card`, `color.foreground-light.primary` and `.secondary`). No color or size changes.

### Added — Member Card plates

- `docs/illustrations.md` § Member Card plates: rules for the full-bleed scenes behind the Member Card's label, and their own locked prompt.
- `/plate-create` (`.claude/commands/`) and `scripts/export-plate.py`: make a new plate, review drafts inside both cards, and export the chosen one.
- `assets/illustrations/plate-lighthouse.png`, `plate-book-tree.png`, `plate-biplane.png`, `plate-windmill.png`, `plate-paper-ship.png`, `plate-hive-library.png` and `plate-hive.png` (exclusive), with their sources: the first plates.

## [2.16.0] — 2026-12-15

### Changed — Store listing

- Store screenshots and the Play feature graphic are rebuilt from fresh captures of every screen on both platforms. The fifth slot is now the Discussion screen (Board and ready) in place of Members, with the eyebrow "The Board" (`store/shots.js`).
- The full description's conversation paragraph covers the Board, spoiler covers, the ready tap and private notes (`store/listing/`). What's new is now for mobile 0.3.0.

### Changed — Avatar Stack order

- Each avatar now sits above the one before it, so the last item (the `+N` chip, when there is one) is on top; it was the first avatar. The 1px cutout moves to the avatar underneath (`docs/avatars.md`, `component.avatar-stack.stack-order`, `.kluvs-avatar-stack`). Applies to the compact stack and fill mode.

### Changed — Showcase site

- Components are grouped by what they're for: Actions, Forms, Navigation, Containers, Feedback and Book Club, after Foundations. Each section links to its doc. A new Screens group links to the Auth, Discussion, Join and Settings mocks.
- New on the site: Elevation, Illustrations, Dropdown, Segmented Control, Floating Action Button, Action Menu, Bottom Sheet, mobile dialog, Form Error, Discussion Timeline. The shared navigation and states previews are split into one per component and redrawn to the current specs.
- Removed the Component Status table, which had gone stale, and nine superseded previews: `components-cards-dark`, `-composite`, `-member-row`, `-navigation`, `-read-indicators`, `-social`, `-spinner`, `-states` and `-top-tabs`.

### Fixed — Showcase site

- Previews that build themselves with a script (Pills, disabled buttons, Posts, Attendance, Avatar Stack fill mode) showed empty cards on the site.
- Previews that draw a dark and a light panel follow the surface toggle instead of showing both.
- Captions under previews were unreadable on the dark surface, wide previews stretched the page on phones, and links to a section landed in the wrong place.
- Inputs preview: no emoji search icon and no "Error:" prefix, per `docs/inputs.md`.

### Added (form errors and pull to refresh)

- `docs/states.md` § 7 Form Error: a plain `ic_error` and Caption line in `danger`, between the last field and the submit button, for a submit that fails while its form stays open. It replaces the snackbar for that case and the inline banners clients shipped. `component.form-error`, `.kluvs-form-error`.
- `docs/states.md` § 8 Pull to Refresh: mobile uses the Breathe·Tidal spinner in a `card` circle in place of the platform indicator; web has none. `component.pull-to-refresh`.

### Changed — Status colors

- One red and one green for status, each with a dark and a light value under one name. `danger`: `#EF4444` → `#DB4A41` on dark, `#B0342D` on light. `success`: `#48A480` → `#7A9A48` on dark, `#4F6B2A` on light. Hover, subtle and soft-border variants follow. Light values are in `color.status.light-surface`; on web, `[data-surface="light"]` switches them.
- `success` is no longer an alias of `secondary`, which is now only the accent in spot illustrations.
- `docs/colors.md` § One red, one green: colors are named by meaning, not by component; the accepted contrast misses of `danger` on dark; status never relies on color alone.

### Changed — Snackbar

- New look (`docs/states.md` § 4): a solid spine with the icon and a tinted cover with the message, replacing the solid fill. 40 high (was 48), and messages wrap to a second line (were cut at one). Still full width. Sits 24 above the bottom bar, keyboard or safe area (the distance was not specified). `component.snackbar.height` is now `min-height`, with new size tokens for the spine, icon, padding and border. New web class `.kluvs-snackbar`.
- New preview card: `preview/components-snackbar.html`.

## [2.15.0] — 2026-12-06

### Added — Settings

- `docs/settings-list.md`: the **Settings List**, grouped rows for Settings and its pages. A row's trailing mark says where it goes (chevron: a page; external-link: the browser; nothing: a sheet or dialog), or it ends in one control (Switch, Segmented Control, Outlined pill, Text button). Rows ending in a button are tappable only on the button. Web hover and focus. Plus the **Settings Notice**, a Highlighted card with a Primary button for a condition outside the app that stops a page's settings from working (notifications off or not allowed yet). New `component.settings-list` tokens. Only for Settings; other lists keep their own specs.
- `docs/screens/settings.md`: the Settings screen on mobile. A short index (profile row, Push notifications, Theme, Account, About, Legal, Sign Out, version), a Notifications page (switches with captions, two groups, New members only for owners and admins, the notice), and an Account page listing all four sign-in methods (Email, Google, Discord, Apple) with Link, Unlink and Add, never unlinking the last one. Edit Profile and Change Password move into sheets; Legal is flat on the main page. Sign Out moves here from the Me menu. Delete Account is a red Text button at the bottom of Account. The version line is Mono, right-aligned.
- Notification labels: "Discussion reminders" → "Reminders", "Session started" → "New book". Push types keep their names.
- Mocks: `preview/screens-settings.html`, `preview/components-settings-list.html`. No web Settings page yet.

### Added — Push notifications

- `docs/notifications.md`: the wording of the five push types (reminders at 24 hours and 1 hour, new discussion, session started, member joined), with fallbacks for a missing member name or book title, the no-times rule, who receives each type, and the Android channel name "Book club activity". The title is always the club's name.

### Added — Avatar Stack fill mode

- **Fill mode** (`docs/avatars.md` § Fill mode, `component.avatar-stack.fill`, `.kluvs-avatar-stack--fill`): one centered row of `lg` avatars, as many as fit the width, ending in `+N` when not everyone fits. N counts from the member total, not from the avatars sent. For showing a club's size, starting with the Join screen.
- The stack's overlap (8) and 1px cutout ring now hold at any avatar size; the overflow chip matches the stack's avatar size. The `md` stack renders as before.

### Added — Join screen

- `docs/screens/join.md`: the Join screen on mobile and web. Code entry with no Preview button, the invitation (club name, member row in fill mode, count and "since" line, Now reading card with the next discussion), a plain "Join" button, and its states (loading, between books, no discussion, one member, invite that doesn't work, connection error, joining). New `screen.join` tokens.
- Mocks: `preview/screens-join.html`, `-states.html`, `-web.html`.

### Changed — Book Cover

- **Corner** replaces the Read Ribbon: a copper triangle in the cover's top-right corner, carrying the mark, cornered (its single hexagon points into the corner). It means the book was read, or is being read, with Kluvs, not just "read". The mark is the page color of the surface, punched through the copper. New `assets/book-cover-corner.svg` (mark fill `currentColor`), `component.book-cover.corner` tokens and `.kluvs-cover-corner` class. Removed `component.read-ribbon` and `.kluvs-read-ribbon`.
- **No Cover** replaces the hexagon "hive" placeholder: the new `no-cover` woodcut, a carved wooden board with the mark stamped exactly where the Corner's mark sits, full bleed in the slot, one image per surface (dark wood on light). No "No cover" label. New `component.book-cover.no-cover` tokens and `.kluvs-no-cover` class. Removed `component.book-cover-placeholder` and `.kluvs-cover-placeholder`.

### Added — illustrations

- `assets/illustrations/no-cover-dark.png` and `no-cover-light.png` (the book cover fallback), with the generated source `assets/illustrations/source/no-cover.jpg`. `docs/illustrations.md` § Book cover fallback records its exceptions to the illustration rules: 2:3, full bleed, one image per surface, the stamped mark, no accent.
- `assets/illustrations/invite-invalid.png` (Join, invite that doesn't work), with the generated source `assets/illustrations/source/invite-invalid.jpg`: an opened, empty envelope on a writing table, its seal cracked. The accent is on the cracked seal, the one exception to the error-screen accent rule. `docs/illustrations.md` now allows no accent only on the book cover fallback.
- `scripts/export-illustration.py --cover --crop=…`: exports a cover illustration at 2:3 with its background, stamps the mark from the Corner's geometry, writes the dark and light PNGs and `assets/book-cover-corner.svg` from the same numbers.

## [2.14.0] — 2026-12-02

### Changed — Icons

- New `docs/icons.md`: the single registry of every Kluvs icon. It maps each Kluvs name to its Material Symbols source, fill and use, and holds the naming, fill and right-to-left rules. `tokens.json` → `iconography` keeps the export settings and gains `state-static`.
- Icons move to `assets/icons/` and are renamed `ic_<name>.svg`, after what they mean in Kluvs (`ic_club`, not `hexagon`). The same name is used in every client. Renames: `arrow-back` → `ic_back`, `book` → `ic_book`, `check` → `ic_check`, `chevron-right` → `ic_chevron_right`, `close` → `ic_close`, `email` → `ic_email`, `help` → `ic_help`, `hexagon` → `ic_club`, `info` → `ic_info`, `location` → `ic_location`, `lock` → `ic_lock`, `logout` → `ic_sign_out`, `more-vert` → `ic_more`, `password` → `ic_password`, `person` → `ic_profile`, `schedule` → `ic_schedule`, `settings` → `ic_settings`, `visibility` → `ic_visibility`, `visibility-off` → `ic_visibility_off`.
- Removed (unused or outdated): `crown`, `shield`, `diamond`, `gem`, `hive`, `honeycomb`, `unfold`.
- Added, already in use in clients: `ic_add`, `ic_search`, `ic_edit`, `ic_delete`, `ic_link`, `ic_camera`, `ic_chevron_down`, `ic_chevron_up`, `ic_ready`, `ic_error`, `ic_warning`, `ic_offline`, `ic_reading`, `ic_reading_off`, `ic_theme_light`, `ic_theme_dark`; the marketing-site icons `ic_session`, `ic_discussion`, `ic_notes`, `ic_join`, `ic_reading_history`, `ic_ai`, `ic_channel`, `ic_android`, `ic_iphone`, `ic_web`, `ic_external_link`, `ic_forward`; and the outlined halves of the selected-state pairs `ic_profile`, `ic_club`, `ic_book`, `ic_like`, `ic_shelf`.
- Fill rule: icons with a selected state are outlined when unselected and filled when selected; every other icon is filled, except `ic_android` and `ic_iphone`. `ic_lock` and `ic_schedule` become filled.
- `ic_club` is Material's `hexagon` turned 90°, points up and down like the hexagons in the Kluvs mark.
- Skipping the current book is now `ic_reading_off` (`auto_stories_off`) on every platform, not the reading icon greyed out: color alone shouldn't carry the state.
- The overflow menu is `ic_more` (vertical dots) on every platform.
- Merged duplicates: back buttons use `ic_back` (no chevron-left), book search results use `ic_book`, How It Works' club card uses `ic_club`, "the next discussion" uses `ic_session`, "Your shelf" uses `ic_shelf`.
- New `scripts/export-icons.py` downloads every registry icon at the `tokens.json` settings, applies fills and the rotation, and writes `assets/icons/`.
- Brand marks of other companies move to `assets/brands/brand_<name>.svg`: `provider-discord/google/apple.svg` → `brand_discord/google/apple.svg`, plus `brand_github`, `brand_instagram`, `brand_x` and `brand_tiktok` from the site footer.
- `preview/components-icons.html` shows every registered icon and brand mark, following the site's surface toggle; the site's Iconography section embeds it.
- `docs/states.md` § Offline banner: a leading 16px `ic_offline` in `onWine`, 8 before the text (`component.bars.offline-banner-icon-size`, `offline-banner-icon-gap`). The banner previously had no icon.

### Changed — Posts

- `docs/posts.md` § Composer: no more "Discard this post?" dialog. Closing a new post keeps its text and spoiler switch as an in-memory draft, restored on reopen and cleared when the post succeeds or the reader leaves the Discussion screen; the trigger shows the start of the draft (one line, ellipsis). The text button is "Close" instead of "Cancel" on mobile and web. Closing an edit without saving just closes. The matching row is gone from `docs/modal.md`'s action table, and the Discussion mocks use "Close".
- `docs/posts.md` § Feed: entries the reader adds or removes (Ready on/off, a new post, a deleted post) expand and fade in, or fade out and collapse, with `motion.duration.screen` and `motion.easing.default`. No animation on first load, refresh, paging or edits in place; none under reduced motion.

## [2.13.1] — 2026-11-29

### Changed — Attendance

- `docs/attendance.md`: a past discussion nobody answered shows "Nobody answered." where an upcoming one shows "Be the first to answer.".

## [2.13.0] — 2026-11-28

### Added — Screen specs

- `docs/screens/discussion.md`: the first screen-level spec. Composition only (header, attendance, tabs, Board / My Notes; the web two-column layout; Phase 1 vs Phase 2; loading, empty, error and past states), linking to the component docs. `SKILL.md` points agents to `docs/screens/`.
- A `screen` token group in `tokens.json` for values that belong to one screen's layout (`screen.discussion.*`).

### Added — Switch

- `docs/switch.md`: an on/off switch for settings, drawn to the same spec on Android, iOS and web instead of each system switch. 48 × 28 track, 22 thumb in both states, no outline. On swaps the surface colors (cream track on dark, dark-chocolate track on light) and never uses copper. Disabled applies to both states.
- `component.switch` tokens in `tokens.json`; `.kluvs-switch` / `.kluvs-switch-row` in `colors_and_type.css`; `preview/components-switch.html`, listed on the site.

### Added — Posts

- `docs/posts.md`: the Board's feed parts. **Post** (avatar lg, name, handle · time · "edited", Body M body clamped at 6 lines with "Read more", overflow menu for your own posts and for owners/admins), **Spoiler cover** (a solid dashed-border block until the reader reveals it, then a "Spoilers" label, "Hide" and a left rule; no blur), and **Ready entry** (a one-line italic notice, past tense after the discussion). Also one timestamp rule: "Just now", "5m", "3h", "Yesterday", then the date.
- `component.post`, `component.spoiler-cover` and `component.ready-entry` tokens in `tokens.json`; `preview/components-posts.html`, listed on the site.

### Added — Inline illustration size

- `component.illustration.inline-size` (160 mobile, 192 web) for a state inside one section, beside the existing full size (240 / 280). Same drawing and prompt at both sizes; pick by placement. `docs/illustrations.md` § Sizes and `docs/states.md` updated.
- The states mock now shows `empty-board` in the empty Board at the inline size.

### Added — Navigation, states, icons

- `docs/navigation.md` § Detail screens: back arrow (returns to where the user came from, or the parent with no history), an Eyebrow naming the screen, and an Edit/Delete overflow for owners and admins only. On web at `lg`, the screen replaces the content pane beside its list, with no breadcrumb.
- `docs/states.md`: errors and loading can apply to one section of a screen, not only the whole screen; the section's own controls hide until it loads.
- Icons (Material Symbols, Outlined, weight 600): `icon-more-vert.svg`, `icon-close.svg`, `icon-chevron-right.svg`, `icon-schedule.svg`, `icon-lock.svg`, on the icons preview card.

### Changed — Modal titles

- `docs/modal.md`: sheet and dialog titles are always neutral grey, like every other eyebrow. The copper (`default`) and danger (`destructive`) title variants are gone; intent lives on the action button (copper Primary, red destructive action). Breaking for clients that color their modal titles.
- `docs/modal.md` decision table: the discussion note is no longer a sheet (an autosaving field on the Discussion screen); added writing/editing a post, discarding a post, deleting a post, and the attendance roster.
- Previews (`components-modals.html`, `components-composer.html`, `screens-discussion.html`) now use neutral titles.

### Added — Attendance

- `docs/attendance.md`: the attendance card (RSVP row and an avatar-stack row that opens the roster; read-only on a past discussion; "Be the first to answer." when empty), the roster (grouped Going / Maybe / Not going; sheet on mobile, dialog on web), and the web column (sticky; lists everyone up to 7 answers, otherwise a tally, 6 people and "See all").
- `component.attendance` tokens in `tokens.json`; `preview/components-attendance.html`, listed on the site.

### Added — Disabled buttons

- `docs/buttons.md` § Disabled: one rule for every button and pill. Same shape; text and icons use the `disabled` role, fills and outlines use `divider`, and Social logos go greyscale. No transparency or copper tint. Guidance on when to disable ("not ready yet" for a form's Primary; "busy" for any button running its own action).
- `component.button.disabled` in `tokens.json`; `preview/components-buttons-disabled.html`, shown in the Buttons section of the site.
- Changed: the buttons preview's disabled Primary was faded copper; it now follows the rule.

### Added — Composer, counter, autosave

- `docs/posts.md` § Composer: the trigger, field, spoiler Switch and Cancel / Post. A bottom sheet on mobile; inline on web, with ⌘/Ctrl + Enter to post, Esc to cancel, and a confirm before discarding text.
- `docs/inputs.md`: a character counter for fields with a limit (shows within the last 200; red and submit disabled over the limit, text never cut), an autosave status line ("Saving…", "Saved · just now", "Couldn't save. Trying again…"), and a hover border on web.
- `component.input-field.counter-threshold` (200) and `autosave-delay` (1000ms) in `tokens.json`; `preview/components-composer.html` (mobile and web), listed on the site.

### Changed — Pills

- `docs/buttons.md`: Pills are one family with one shape (32 high, 1px outline, 12px label, optional 16 leading icon). Behavior decides the color: green for a Trigger's temporary success, copper for a Toggle that's on.
- New: the labelled `TogglePill` ("I'm ready" / "Ready" on the Board). The icon-only 36 circle stays as the Toggle's icon-only form.
- Labelled pills keep one width in both states: the widest state's content, centered. `.kluvs-btn-pill--on` and `.kluvs-btn-pill__stack` in `colors_and_type.css`; `component.button.pill.border-width`, `icon-size`, `width`, `on-border`, `on-text` and `component.toggle-pill.border-width` in `tokens.json`.
- Fixed: the success label is "Copied" (no exclamation mark, per the brand voice), and the icon-only toggle's outline is 1px like every other pill (was 1.5px in the buttons preview).
- `preview/components-pills.html`, shown in the Buttons section of the site.

### Added — Discussion screen

- Discussion screen mocks in `preview/`: `screens-discussion.html` (mobile), `screens-discussion-web.html` (web) and `screens-discussion-states.html` (states).

### Added — illustrations

- `docs/illustrations.md`: a woodcut-print system for spot illustrations (empty states, errors, force update). One text-free, transparent square PNG per screen in five fixed token colors, used as-is on both surfaces (cream wood with dark carved lines reads as a print on either page); illustrations sit on the screen background only. Copper and blue-teal are never used. Includes hidden hexagons as the brand motif, a catalog, and the locked generation prompt.
- `component.illustration` tokens in `tokens.json`: size (240 mobile, 280 web), export size (720), safe zone (80%) and gap to the heading (8).
- `assets/illustrations/force-update.png` and `error.png` (shared by "Something went wrong" and 404), with their generated sources in `assets/illustrations/source/`.
- `scripts/export-illustration.py`: turns a generated image into the committed PNG; `--loose-strokes` handles scenes with a hatched floor.
- `scripts/export-illustration.py` also writes a preview page showing the PNG on both surfaces with a heading, body and button, outside the repo in `temp/illustrations/<name>/`.
- `/illustration-create` (`.claude/commands/`): runs the generation steps for one catalog screen with the `illustrations` MCP server, stopping for the user's pick at each step.
- `assets/illustrations/empty-clubs.png` (No clubs yet: an empty table set for a group, a single book waiting at its center), with its generated source `assets/illustrations/source/empty-clubs.jpg`.
- `assets/illustrations/empty-shelf.png` (No books on the shelf: a bare shelf between carved scroll brackets, a single ribbon bookmark lying across it), with its generated source `assets/illustrations/source/empty-shelf.jpg`.
- `assets/illustrations/empty-discussions.png` (No upcoming discussions: an hourglass whose sand has run out, waiting to be turned over), with its generated source `assets/illustrations/source/empty-discussions.jpg`.
- `assets/illustrations/empty-members.png` (No other members yet: a key rack with empty hooks and a single key hanging from the first), with its generated source `assets/illustrations/source/empty-members.jpg`.
- `assets/illustrations/connection-error.png` (Full-screen load failure with no connection: a signpost on a grassy mound, one arm pointing the way back down the path), with its generated source `assets/illustrations/source/connection-error.jpg`.
- `assets/illustrations/book-search.png` (Book search, before typing: a magnifying glass resting on a closed book on a lectern), with its generated source `assets/illustrations/source/book-search.jpg`.
- `assets/illustrations/no-session.png` (Club overview with no active session: a wrapped book tied with string, waiting to be opened), with its generated source `assets/illustrations/source/no-session.jpg`. `empty-discussions` now also covers the Active session tab when there is no session yet.
- `assets/illustrations/empty-tracking.png` (Me screen with nothing to track: a closed reading journal with a fountain pen across it), with its generated source `assets/illustrations/source/empty-tracking.jpg`.
- `assets/illustrations/empty-board.png` (Discussion Board with no posts yet: a quill standing in a full inkwell beside a blank sheet on a writing slope, the first post about to be written), with its generated source `assets/illustrations/source/empty-board.jpg`.

### Changed

- The "no imagery / no decorative illustration" rules in `README.md`, `SKILL.md` and `CLAUDE.md` now allow spot illustrations as defined in `docs/illustrations.md`. Backgrounds stay flat, and photography is still out.
- `docs/states.md`: Empty State and Error use the illustration layout (illustration on top, then heading, body and action). Each screen takes its illustration from the catalog by what it lists, not by why it's empty; Error uses `error`, or `connection-error` when there's no connection, with a Retry primary button.
- `docs/states.md`: search with no results is a text-only empty state (heading and body, no illustration).
- `component.illustration.gap`: 24px → 8px (`spacing.2`), and `component.empty-state.layout` now names it as the illustration-to-heading gap.
- `component.empty-state.illustration` points at the illustration catalog instead of stacked covers.
- `preview/components-states.html`: the error card is redrawn with `error.png` and Retry (it still showed the old red-circle icon), and the empty-state card uses `empty-shelf.png`.

### Removed

- The Fragmented Hex Grid: its section in `docs/states.md`, `assets/illustration-empty-hexagons.svg`, the `.kluvs-empty__hexes` / `.kluvs-empty__text` CSS and the hex card in `preview/components-states.html`. `.kluvs-empty` is now the illustration layout.
- The stacked-covers placeholder: `component.empty-state.stacked-covers`, its light-surface CSS and its card in `preview/components-composite.html`.

## [2.12.0] — 2026-11-20

Versioning note: this release removes the pre-v2 type CSS names and the small button size, and changes component sizes. By the table above that reads as MAJOR; it ships as MINOR because no client consumed the removed names (only this repo's own previews did) and clients take their sizes from `tokens.json`.

### Fixed — audit findings

- DS contradictions found by the propagation audit: the modal container is the warm-dark "bar" `#1A140F` with a `#332B24` border (tokens said `#141414` / `#2A2A2A`); the secondary button border, progress track and segmented border are warm-dark `card-2` `#332B24` in tokens and in the CSS (both said `#2A2A2A`); the empty-state heading is Title L + `feature` and the body is Body M (tokens said 28px / 13px, `states.md` 22px / 13px), with web stepping up to Headline S / M, recorded in the "Web differences" table; `docs/colors.md` no longer says iOS has no theme object.

- `docs/cards.md` and the two card previews used pre-v2 type (10px bold eyebrow, 16–18px bold heading); they now use the Eyebrow, Title M, Body M and Fine print families. `docs/members.md` names Label and Fine print instead of raw sizes.
- Added sizes to `tokens.json` that were only in docs: `component.bars.*` (chrome bar 52, TopAppBar row 56 + 64 with title, sub bar 32, bottom nav 80, offline banner 32) and `component.toggle-pill` (36, icon 16, 48 touch target). `docs/navigation.md`, `states.md` and `buttons.md` point at them. The 52 (web chrome bar) and 56 (mobile TopAppBar row) are two different components, not a conflict.
- `index.html` typography section says Display S is the only rung in use and M and L are reserved.

### Changed — button and pill sizes

- On web the 48 touch target applies on touch screens only (`@media (pointer: coarse)`); with a mouse the visible size is the click target. Mobile keeps the 48 always.
- Audit skills: `repo-audit` checks component sizes against docs, tokens and CSS; `propagation-audit` builds a DS / Android / iOS / web size matrix and flags client-vs-client differences and DS-silent components.

- Every button is 40 high (Material 3 container height) with a 48 touch target, on every platform. Replaces the 14px vertical padding in `tokens.json` (46 high), which no platform shipped. Android was ~40, iOS ~42.
- Outlined border is 1px (was 1.5px in the token). Secondary `md` is now 40 high / 24 side padding / 14px text (was 10/16 padding, 13px).
- Trigger pill: 32 high, 16 side padding, 12px text, 48 touch target (tokens said 4/10 padding and 11px, which disagreed with the doc and with mobile).
- Added dimensions for Social (40, radius 12), Icon (48 touch target, 24 icon) and Outlined icon (40, radius 12, 20 icon, 48 touch target). Toggle pill keeps its 36 circle with a 48 touch target.
- `docs/buttons.md` gets a "Button sizes" table.
- Avatar initials are 0.4 × the avatar size in EB Garamond everywhere (`component.avatar.initials-ratio`); the only listed size that changes is `lg`, 12px → 16px. Avatar stack ring is now a 1px transparent cutout instead of a colored stroke, so it follows whatever background is behind it; the web stack uses a mask (dark and light) instead of a colored shadow. Mobile avatars use 0.3 today (and the iOS stack uses Plex Sans at 0.4), so both need to change.
- Snackbar: 48 high (Material single-line; mobile was 54). Tab strip (Clubs: Overview / Discussions / Members): 48 high (was 42 in the doc and on iOS; Android uses Material's default). Bottom sheet drag handle: 32 × 4 (Material; iOS was 36 × 5). iOS needs to change on all three.
- Mobile dialog width follows Material: 280 min, 560 max (`component.dialog.*`; iOS was 400). Web modal keeps 384.
- Removed the small button size (`sizes.sm`, `.kluvs-btn-secondary--sm`, about 30 high): mobile has no small buttons and every button is 40 high. The web `Button` component's `sm` size (used in the progress row, Add discussion, BookInfo and two session modals) has no DS source and should become the standard size.
- Progress bar: already 4 high on every platform, no change.
- Input field: 48 high (was 56 on Android, ~40 on iOS, unspecified in the DS). Search field: 40 high, 48 touch target, including in the top bar. Mobile Android and iOS need to change to match.
- Dropdown: 34 high, 16 side padding, 48 touch target (adopts mobile; the DS had no number). Segmented control: text variant 34 high, icon variant 28 × 28 segments, 48 touch target on every segment. Web `.kluvs-segmented__option` text is now 14px/18px (was 12px) to match the 34 height. Mobile currently has no padded touch area on these three, so it falls short of 48 until fixed.

### Removed — pre-v2 typography

- **`colors_and_type.css`:** removed the old type variables and classes (`--kluvs-page-heading-*`, `-section-heading-*`, `-card-heading-*`, `-body-lg-*`, `-body-*`, `-helper-*`, `-helper-sm-*`, `-display-1/2-size`, `-modal-label-*`; `.kluvs-display-1/2`, `.kluvs-page-heading`, `.kluvs-section-heading`, `.kluvs-card-heading`, `.kluvs-body-lg`, `.kluvs-body`, `.kluvs-helper(-sm)`, `.kluvs-modal-label`). Replaced by v2 family variables (`--kluvs-<family>-<rung>-size/line/tracking`) and classes (`.kluvs-display-s`, `.kluvs-headline-m`, `.kluvs-title-l`, `.kluvs-body-m`, `.kluvs-caption`, `.kluvs-eyebrow`, `.kluvs-label`, `.kluvs-fine-print`, `.kluvs-mono`, `.kluvs-feature`), generated from `tokens.json`. **Breaking for anything importing the old names** (only the preview cards did).
- Rebuilt `preview/type-specimen.html`, `type-display.html` and `type-body.html` on the v2 families; `components-composite.html` uses `.kluvs-caption`.
- `docs/modal.md` points at the Eyebrow family instead of non-existent `typography.modal-label.*` tokens.
- Removed "pre-v2 / old four-tier" history wording from `tokens.json`, `docs/typography.md`, `README.md`, `SKILL.md`, `index.html`.

### Changed — Docs

- **Single source of truth.** `CLAUDE.md` now has a "Source of truth" section (where each kind of fact lives, rules for editing). `README.md` and `SKILL.md` no longer restate typography values or rules; they point to `tokens.json` and `docs/typography.md`.
- **`docs/typography.md`: added "Where each family is used"** — the canonical role → family map, so clients no longer need to read another client's code.
- **Display usage clarified:** only Display S (48px) is in use (marketing hero, desktop club masthead); Display M (64) and L (96) are marked reserved/unused after proving too large on web. Values unchanged.
- **"N books in progress" aside is Title S + `feature`** (was documented as Caption + `feature`).

### Changed — Docs

- **`docs/buttons.md`: Trigger pill font is the Fine print family (12px)**, not 11px/500/0.04em — matches mobile's `TriggerPill`.

### Changed — Tokens

- **`component.button` text now matches the Label family (14px / 500)** for Primary (was 15px/600) and
  Outlined (was 14px/600). Android and iOS already render every button with `typography.label`, so
  mobile is unchanged; this removes a spec that disagreed with both the shipped apps and the
  "Bold is Display-only" typography rule.

## [2.11.0] — 2026-11-16

### Added — Tokens

- **`typography.family.*.line-height` and `.tracking`** for every family (Eyebrow tracking already
  existed). Values are the ones Android/iOS already ship, now canonical: absolute-px line heights
  (e.g. Body L 24, Label 18, Headline L 46) and M3-derived tracking (Body L 0.5px, Body M 0.25px,
  Caption 0.2px, Label 0.1px, Fine print 0.4px; Display/Headline/Title/Mono 0). Web clients must
  adopt these in place of ratio-based leading. No change on mobile.

### Changed — Docs

- **`docs/typography.md`: added "Mapping off-scale text"** — decision rules for migrating existing UI
  onto the family model (Tailwind/raw px sizes, sub-11px text, button text, mono, weights) plus the
  explicit exemptions (avatar initials, icon glyph sizes).
- **`SKILL.md`, `CLAUDE.md`, `README.md`: removed stale type rules** — "italic reserved for book
  titles only" and "no monospace" contradicted the v2 `feature` modifier and Mono family.

---

## [2.10.0] — 2026-11-12

### Added — Tokens

- **`color.status.wine` (`--kluvs-wine`, `#4F000C`) and `color.status.on-wine`
  (`--kluvs-on-wine`, `#F2EDE5`)** — deep wine fill and cream text for the offline banner. Same
  value on dark and light. Added to `tokens.json`, `colors_and_type.css`, and the `offline` /
  `onOffline` rows of `docs/colors.md`.

### Added — Components

- **Offline Banner** — `docs/states.md` § 6 and a card in `preview/components-states.html`.
  Persistent, non-dismissible "You're offline. Showing saved data." band at the top of the main
  tab shell, shown only while the network is unreachable. Contrast and the reason the fill is
  not lightened are documented there.

## [2.9.0] — 2026-11-08

### Added — Assets

- **`assets/icon-visibility.svg`, `assets/icon-visibility-off.svg`** — Material Symbols
  (weight 600, filled, 24px) eye / eye-struck-through glyphs for the password reveal toggle.
  Added to the `preview/components-icons.html` showcase.
- **`assets/og-image.png`** — 1200×630 social-share card (wordmark, mark and the line "Reading is done best together." on warm-dark with a faint hive pattern). Same file the web (`kluvs-frontend/public/`) and mobile (`kluvs-mobile/assets/`) repos ship; used as the banner on the Top.gg pages.

### Changed — Inputs

- **`docs/inputs.md`** — `PasswordField` now ships a trailing show/hide reveal toggle (masked by
  default; icon shows the action; per-instance state; `content-muted` tint). Supersedes the
  earlier "permanently masked, no reveal toggle" rule.

## [2.8.1] — 2026-11-07

### Changed — Store assets

- **`store/`** — App Store screenshots now render at a single size, **1206×2622**
  (`export/ios/`), the size App Store Connect accepts for the required 6.1" / 6.3" iPhone slot.
  The 6.9" (1320×2868) and 6.5" (1284×2778) exports were rejected and have been removed.
- **`store/raw/android/`, `store/export/play/`** — Android captures re-taken from the current
  app; Play feature graphic and phone screenshots re-rendered from them.

## [2.8.0] — 2026-11-07

### Added — Store assets

- **`store/`** — Google Play and App Store listing graphics, kept in the repo as their own
  deliverable (templates, raw captures and upload-ready PNGs all committed):
  - `screenshot.html` + `shots.js` — screenshot template: copper eyebrow, EB Garamond
    headline, Plex sub line over a flat-bezel device on the cream marketing surface (warm-dark
    available). Sizing uses a 9:16-normalised unit so the phone crops at the same point on Play
    and iPhone canvases.
  - `feature-graphic.html` — Play feature graphic, four phones (screens 1, 4, 5, 6).
  - `render.sh` — headless-Chrome export of every asset to `export/`; `index.html` is a review
    gallery.
  - `export/` — Play feature graphic (1024×500), Play phone (1080×1920), App Store 6.9"
    (1320×2868) and 6.5" (1284×2778), six screenshots each.
  - `raw/` — the source device captures (Android 1440×3120, iOS 1320×2868).
- **`README.md`**, **`CLAUDE.md`** — `store/` added to the index / file map.

### Fixed — Copper value drift

- **Copper is `#D16D30` / `rgb(209, 109, 48)` everywhere.** Replaced the leftover `#D16E30` /
  `rgb(209, 110, 48)` in `README.md` (press overlay, bottom-nav pill) and in the
  `components-cards-dark`, `spacing-elevation` and `spacing-scale` preview cards. Off by one in
  the green channel, so not visible, but it contradicted `tokens.json` and
  `colors_and_type.css`.

### Fixed — Logo assets

- **`assets/kluvs-wordmark-{light,dark}.svg`, `assets/kluvs-lockup-{light,dark}.svg`** — the
  "KLUVS" text was a live `<text>` element loading EB Garamond via a Google Fonts `@import`,
  which browsers block when an SVG is used as an `<img>` (it fell back to Georgia). The text is
  now outlined to paths (EB Garamond Bold, same size, tracking, and kerning, verified by pixel
  diff against the live-text render), so the files have no font dependency.
- Trimmed the trailing letter-spacing from each `viewBox`, which made the artwork sit
  off-center when centered. Wordmarks are cropped tightly to the letterforms; lockups keep their
  42-unit height (so height-sized consumers render unchanged) and lose only the right-hand slack.
- **`README.md`** — corrected the wordmark typeface (EB Garamond Bold, not Inter Bold) and
  listed the lockup files, including their inverted light/dark naming.

## [2.7.0] — 2026-08-25

### Added — Snackbar

- **`docs/states.md`** — Snackbar spec (§4): transient bottom-anchored feedback, Success/Danger
  variants, opaque fill + `onAccent` icon/text, 4s auto-dismiss, no action slot. Formalizes the
  standard surface for all transient feedback app-wide, replacing per-screen ad hoc
  banners/toasts. Also updates the Error state to reuse the Fragmented Hex Grid shell.
- **`preview/components-states.html`** — Snackbar showcase card (Success/Danger), matching the
  `kluvs-mobile` `KluvsSnackbar` implementation.
- **`docs/states.md`** — Empty Shelf now uses the Fragmented Hex Grid pattern in place of the
  earlier Stacked Covers treatment (`assets/illustration-empty-hexagons.svg`).

### Added — Assets

- Showcase avatars and book covers for beta store listing assets, including a new Quixote book
  cover.
- Android `LoadingSpinner` clipping and linear-only easing fix.

### Added — Docs

- **`docs/inputs.md`** — documents `PasswordField` and `InputField` keyboard actions.

### Fixed — Repo tooling

- **`SKILL.md`** — the `docs/` read list only named 5 of 13 guides; added the missing entries
  (`states`, `buttons`, `cards`, `inputs`, `dropdowns`, `avatars`, `book-cover`, `members`).
- **`preview/colors-roles.html`** — removed. Hardcoded role-color hex values had drifted from
  the current tokens (owner and admin both stale), the card was orphaned (not linked from
  `index.html`'s nav), and the pattern it showed (avatar ring/badge) has been superseded by the
  Role Eyebrow, already correctly shown in `components-members.html`.
- **New: `.claude/commands/repo-audit.md`** — internal skill (`/repo-audit`) that checks release
  hygiene, token/doc consistency, preview showcase coverage, asset usage, and README/CLAUDE.md
  fact drift. Read-only; reports findings without fixing.

## [2.6.0] — 2026-07-24

### Added — Color role layer (docs only)

- **New: `docs/colors.md`** — semantic color-role model (`background`, `bar`, `card`, `cardAlt`,
  `divider`, `content`, `contentMuted`, `labelVariant`, `placeholder`, `disabled`, `accent`,
  `onAccent`, `secondary`, `tertiary`, `danger`, `success`, plus subtle variants), mapping each
  role to its raw dark/light token. Formalizes the role layer that `kluvs-mobile`'s Android
  `:designsystem` module (`KluvsColors`/`KluvsTheme.colors`) now implements, mirroring how
  `docs/typography.md` formalized the family/rung/modifier model.
- **`CLAUDE.md`** — `docs/colors.md` added to the file map; pending-propagation section updated
  with the Android color-role-layer status (shipped in `:designsystem`, not yet propagated to
  every `composeApp` call site; web and iOS role layers not started).
- **`SKILL.md`** — `docs/colors.md` added to the per-component read list (parallel to
  `docs/typography.md`); non-negotiable light-surface swatch corrected from a stale placeholder
  (`#FAFAFC`→`#FFFFFF`) to the real cream scale (`#F2EDE5`→`#F6F0E7`→`#FAF6EF`→`#E8DECC`).
- Flagged, not fixed: light-mode `labelVariant` has no named `--kluvs-*` custom property yet in
  `colors_and_type.css` — only a comment describing the dark/light inverse pairing.

### Added — Component docs (mobile-driven, backfilled from `kluvs-mobile` Android build-out)

- **Dropdown** (`docs/dropdowns.md`, new) — pill-shaped value-selector pattern (trigger +
  popover option list), split out as its own family distinct from Pills and Segmented Control.
- **Pills** (was "Pill Button") split into two independent components: `TriggerPill` (one-shot
  action, transient success state) and `TogglePill` (persistent binary icon toggle).
- **Segmented Control** entries named to their concrete components: `ToggleControl` (filled
  Track-By variant) and `AttendanceControl` (status-icon RSVP variant).
- **Buttons** — Secondary/Outlined reframed as two independent standalone components
  (`SecondaryButton` copper / `OutlinedButton` grey) instead of one component with two states,
  matching the real Android implementation; documents `TextButton`'s `emphasized` flag and adds
  `IconButton` as a fifth entry (tappable icon, not part of the filled/outlined/text hierarchy).
- **Inputs** split into `InputField` (editable — plain, prefix/suffix, multiline, keyboard type)
  and `PickerField` (read-only, opens a picker on tap, drops the raised background to signal
  "tap, don't type").
- **SearchField** documented — label-less filter-as-you-type field, distinct from `InputField`
  (always labeled) and from the separate, unbuilt search-and-select combobox (reserved package
  name `.search`, distinct from `.fields`).
- **Reading Progress** clarified: `ProgressBar` (primitive, no gap/stop-indicator dot) vs.
  `OwnProgressRow` (composite) — the gap/dot being the actual Android M3 `LinearProgressIndicator`
  default-styling bug this distinction was written to prevent.
- **Top Bar** — `TopAppBar`/`SearchTopAppBar` documented as the canonical editorial
  eyebrow+title header (two-modality: title present = two-row, absent = single-row), grounded in
  real web masthead patterns (Profile/Club/Books) and mobile's existing `ClubsScreen` header. The
  wordmark/avatar/kebab persistent chrome bar is retained alongside it as a separate, coexisting
  component (a prior pass mistakenly framed `TopAppBar` as replacing it).
- **Modal** — `ConfirmationDialog`/`BottomSheet`/`BottomSheetFooter`/`DangerZoneBox` named
  inline; documents the deliberate Android platform adaptation (plain tinted text buttons in
  `ConfirmationDialog`, matching native `AlertDialog` convention, vs. web's filled-button footer)
  and that both components use the warm-dark "bar" surface tier, distinct from the "card" tier
  already claimed by inputs/cards.
- **Navigation** — new §2 "Action Menu" section documents `ActionMenu`: a small anchored popover
  distinct from `Dropdown` (persisted value vs. one-shot command) and from the Top Bar/Modal
  families (no header/body/footer shell, no scrim); Eyebrow-styled items, real usage capped at
  1-3 plain-text actions. Remaining Navigation sections renumbered to stay sequential.
- `Rename spinner's Compose sample from KluvsSpinner to LoadingSpinner` — matches the
  no-app-prefix naming convention already established for `Icon` and the button family.
- **Docs are prescriptive, not trackers**: dropped "Android has X" / "not yet implemented on Y"
  adoption-status annotations from `buttons.md`/`typography.md` — that status belongs in
  `CLAUDE.md`'s pending-propagation notes, not in specs client repos and agents read as the
  canonical build target.

### Removed

- `preview/components-modal.html` — stale, unreferenced duplicate of `components-modals.html`
  (hardcoded hex colors, no light/dark toggle, predates tokenization). Confirmed orphaned before
  deletion: no link from `index.html` or any other preview page.

## [2.5.0] — 2026-07-22

### Added — Typography v2: family/rung/modifier model (docs only, not yet propagated)

Retires the four-tier (`tier.1-section-header`→`4-fine-print`) / type-scale split, which mapped Kluvs values directly into Material 3's `Typography` roles and lost real distinctions Material has no concept of (register-switching between serif/sans, italic-as-emphasis). Derived from a ground-up audit of `kluvs-frontend`'s actual authenticated app screens (Profile, Clubs, Club Detail, Books, Discussions, Members, all modals) — not from the design system's prior docs, which turned out to be mostly dead code the frontend never imported, and not from frontend's own shipped implementation either, which was itself inconsistently applied. This is a normalization of real recurring shapes, not a transcription of an existing clean system.

- **New: `docs/typography.md`** — full model: 9 families (Display, Headline, Title, Body, Caption, Eyebrow, Label, Fine print, Mono), each a fixed font/weight/style shape with 1–3 sized rungs (S/M/L), plus two modifiers layered on top instead of being their own tiers — `feature` (roman→italic register flip; Headline/Title/Caption) and `highlight` (step up one rung within the same family for the singular emphasized item in a repeating list; confirmed on Title, creates no new token). Documents the cross-platform sizing principle: the numeric scale is universal, platforms differ in which rungs they reach for (mobile never uses Display), not in what a rung is worth.
- **`tokens.json`** — `typography` object restructured: `tier`/`scale` replaced by `family` (the 9 families above) and a new `modifier` object (`feature`, `highlight`). Added `font-family.mono` (system-stack placeholder, no dedicated typeface chosen yet).
- **`index.html`** — Typography section rebuilt to preview the new families and both modifiers directly (roman-vs-italic and step-up-highlight shown side by side), replacing the old Content Tiers / Type Scale cards.
- **`README.md`** — Typography section rewritten to point at `docs/typography.md`; eyebrow spec corrected to match real usage (11px / 0.14em — the old text said 12px/`helper-sm`/0.1em, which didn't match any real instance found in the audit).
- **`SKILL.md`** — `docs/typography.md` added to the per-component read list, flagged as relevant whenever any text style is being implemented, not only when typography is explicitly the task.
- **`CLAUDE.md`** — pending-propagation note corrected (Android's `Type.kt`/`Theme.kt` already bundle both fonts and a full M3 scale, contradicting the previous note that it "only defines bodyLarge"/"uses system fonts" — the real gap is that it's Material-*shaped*, not incomplete) and repointed at this new model.
- **Not yet done, by design**: `colors_and_type.css`'s `.kluvs-*` typography classes and `kluvs-frontend`'s `tailwind.config.js` `fontSize` keys both still reflect the pre-v2 model — reconciling those is separate follow-up work (Android or web adoption), deliberately sequenced after this spec, not bundled into it.

## [2.4.0] — 2026-07-18

### Added — Android screen composition patterns, formalized from the kluvs-mobile screen audit

`kluvs-mobile`'s Android target has shipped Clubs and Me with no documented screen-composition rules — the following formalizes the decisions made while planning its five core screens (Me, Clubs list, Club detail, Book Shelves, Book Search) against the more feature-complete `kluvs-frontend` mobile-web experience. Token propagation to `kluvs-mobile` (see `CLAUDE.md`'s pending-propagation list) and the actual Compose implementation are separate, not-yet-scheduled work — this release is docs only.

- **`docs/navigation.md`** — new sections: Top Bar contextual modes (Root vs. Detail, derived from back-stack depth, not set per-screen), Bottom Nav destination-set rule (a screen earns a tab only if it's a true top-level always-reachable destination — Books qualifies, Book Search does not), Floating Action Button usage (primary creation actions on a list-root screen use a FAB, not a top-bar icon, to avoid conflating "create" with the top bar's "utility" slot), and Screen-level shortcuts that skip a modal entirely (OS image picker for avatar change, inline tap-to-edit for short fields, OS share sheet for sharing, inline stepper for small numeric bumps alongside the full-precision sheet).
- **`docs/modal.md`** — new "Applied decisions" table under the existing Mobile section, mapping every Clubs/Books/Me create/edit/delete action to sheet vs. dialog vs. inline, including the corrected call on the discussion "food for thought" note (bottom sheet, drag-to-expand — it holds structured lists and cross-references, not a caption).
- **`SKILL.md`** — `docs/navigation.md` added to the per-component read list (was previously unlisted despite existing).

### Added — 1:1 Dark/Light surface and foreground parity

The Color section's dark and light panels are now structured as direct mirrors of each other, role for role, with exactly 6 swatches each — no extra, unmirrored colors on either side, and one consolidated name per token.

- **New light surface tokens**: `--kluvs-surface-light-bar` (`#F6F0E7`, mirrors `warm-dark-bar`) and `--kluvs-surface-light-accent` (`rgba(209,109,48,0.04)`, mirrors `warm-dark-accent`). `--kluvs-surface-light-deep` (`#E8DECC`) is now framed as the light "Nav" surface (mirrors `warm-dark-nav`).
- **Retired `--kluvs-surface-light-elevated` (`#F0E9DC`)** — it was the one unmirrored "extra" light color, used only for input wells. Dark already reuses its Card tier (`--kluvs-warm-dark-card`) for input wells, so light now does the same: input fields, the input-mock preview, and disabled-input states all use `--kluvs-surface-light-raised` (Mayonnaise). The avatar-stack overflow chip and bottom-nav, which used the old elevated token for different reasons, now use `--kluvs-divider-light` (Hairline, mirrors dark's Card-2 usage) and `--kluvs-surface-light-deep` (Nav, mirrors dark's Nav usage) respectively. The `--kluvs-surface-muted` back-compat alias (book cover / cover placeholder) now points to `--kluvs-surface-light-bar`, mirroring their dark `--kluvs-warm-dark-bar` usage.
- **`--kluvs-divider-light` changed from `#E0E0E0` (cool grey) to `#E5DCCB`** (warm, mirrors `warm-dark-card-2`/hairline). Propagated to `colors_and_type.css`, `tokens.json` (4 component specs referencing `color.light.divider`), `preview/components-modals.html`, `preview/components-states.html`, `preview/components-inputs.html`.
- **New light foreground tokens**: `--kluvs-content-light-tertiary` (`#7A6C5E`), `--kluvs-content-light-placeholder` (`#9A8C7E`), `--kluvs-content-light-disabled` (`#C2B6A8`) — mirror `warm-fg-tertiary`/`placeholder`/`disabled`. The existing Cream/Dark-Chocolate label swap fills the "Label" role on both sides.
- **Consolidated swatch names** — every dual-named swatch now has one name, shared by both modes: "Card 2 / Hairline" → **Hairline**, "Label / Variant (...)" → **Label (...)**, "Tertiary / Meta" → **Tertiary**.
- **`index.html`**: removed the outdated "— Mobile / Product" subtitle from "Warm Dark Surfaces"; added Primary (`#FFFFFF`)/Secondary (`#B0B0B0`) swatches to "Warm Foreground" so it has 6 roles matching the new light panel; split the old mixed "Light Surfaces" card into a 6-swatch "Light Surfaces" panel (Nav, Base, Bar, Card, Hairline, Accent Fill) and a new 6-swatch "Light Foreground" panel (Primary, Secondary, Label, Tertiary, Placeholder, Disabled) — both now directly comparable, swatch-for-swatch, with their dark counterparts.
- `tokens.json` — added `color.light.bar`, `color.light.accent-fill`, `color.foreground-light.label-variant`/`tertiary`/`placeholder`/`disabled`; renamed `color.light.elevated` → `color.light.deep` and removed `color.light.raised` (`#F0E9DC`, the retired token); updated `color.light.divider`.

### Fixed — Light Surfaces/Foreground cards and Member role swatch

- **`.card-pinned-light` now always renders on a Cream background**, in both page modes. Previously it only pinned to Cream when the page itself was in dark mode (`main.dark-surface .card-pinned-light` override); in light mode it fell through to the default `.card` background (Mayonnaise), so the "Light Surfaces"/"Light Foreground" panels' base color changed depending on the page's own surface toggle — same bug the rest of this release was fixing, just on the light side. `site.css`.
- **Reordered Roles & Status**: Member now sits right after Admin (was last, after Success).
- **Member swatch now actually swaps color with the page surface** — cream (`#F2EDE5`) on dark, dark chocolate (`#140F0D`) on light, matching `--kluvs-role-member-label`'s real behavior — instead of a static cream swatch with a "#F2EDE5 on dark · #140F0D on light" caption. New `.swatch-role-member` rule in `site.css`.

### Added — formalizing patterns from `kluvs-frontend`

`kluvs-frontend` has shipped ~30 PRs since v2.2.0. The following new patterns and discrepancies were audited and formalized:

- **`component.read-ribbon` / `component.read-badge`** in `tokens.json`, `.kluvs-read-ribbon`(`--compact`/`--full`) and `.kluvs-read-badge` classes in `colors_and_type.css`, plus `docs/read-indicators.md` and `preview/components-read-indicators.html` — covers the "read"/finished book indicators (`KluvsReadRibbon`, `KluvsReadBadge`) shipped in the frontend.
- **`component.button.secondary`** in `tokens.json` + `.kluvs-btn-secondary` (`--sm` modifier) in `colors_and_type.css` — documents the ghost/outlined secondary button pattern (frontend's `GhostButton`) alongside the existing primary button spec.
- **`--kluvs-role-admin-on-dark`** (`#7BA8B8`) and **`--kluvs-role-member-label`** (`#48A480`) — new role-label text colors. `--kluvs-role-admin` (`#006781`) fails AA as text on dark and should only be used for the badge/dot; admin label text and member label text needed their own tokens.
- **`color.status.success-subtle`** / `--kluvs-success-subtle` (`rgba(72,164,128,0.15)`) — success tint for pressed states (e.g. "yes" in a segmented RSVP control), mirroring the existing danger/primary subtle tokens.

### Propagated to `kluvs-frontend`

- `tailwind.config.js` — added `role.admin` (`#006781`), `role['admin-on-dark']` (`#7BA8B8`), `role['member-label']` (`#48A480`), matching the new DS role tokens. `success`/`danger` Tailwind colors already existed and now back the success/danger token aliases.
- `RoleEyebrow.tsx` — replaced hardcoded `#C9900A`/`#7BA8B8`/`#48A480`/`#006781` with `text-role-owner`/`text-role-admin-on-dark`/`text-role-member-label`/`bg-role-owner`/`bg-role-admin`.
- `AttendanceControl.tsx` — replaced raw `green-500`/`red-500`/`green-400`/`red-400` with `success`/`danger` (using Tailwind's `/opacity` modifier for the subtle tints, equivalent to `--kluvs-success-subtle`/`--kluvs-danger-subtle`).

### Added — second pass of composite patterns from `kluvs-frontend`

- **`docs/composite-components.md`** + **`preview/components-composite.html`** — formalizes six more shipped patterns:
  - **Avatar / Avatar Stack** (`component.avatar`, `component.avatar-stack`) — generated avatar (10-color hue palette, sizes sm–2xl) and the overlapping member-avatar row with `+N` overflow chip. `.kluvs-avatar`, `.kluvs-avatar-stack` in `colors_and_type.css`.
  - **Progress Bar** (`component.progress-bar`) — the *currently shipped* `ProgressRow` (4px fill bar + label row + secondary "Update" action). `.kluvs-progress-track` / `.kluvs-progress-fill`. Explicitly scoped to today's version — `preview/explore-reading-progress.html` redesign is still undecided.
  - **Pill Button** (`component.button.pill`) — tiny rounded-full outlined chip (e.g. "Copy Club ID") with a transient success state. `.kluvs-btn-pill` / `.kluvs-btn-pill--success`.
  - **Segmented Control** (`component.segmented-control`) — generalizes two shipped patterns: the filled Track-By (Page/Percent) toggle and the icon-only, status-tinted RSVP control. `.kluvs-segmented`, `.kluvs-segmented--icon`.
  - **Role Eyebrow** (`component.role-eyebrow`) — uppercase role label + optional dot, using the new role-label tokens from the previous entry. `.kluvs-role-eyebrow`. **Supersedes** the avatar-ring + corner-dot pattern in `preview/components-member-row.html`, which was never shipped.
  - **Empty States + Book Cover Placeholder** (`component.empty-state`, `component.book-cover-placeholder`) — page-level "nothing here" state (stacked tilted placeholder covers + italic heading + body + CTA) and the single-cover diagonal-stripe "no cover" fallback. `.kluvs-empty-covers`, `.kluvs-empty-heading`, `.kluvs-empty-body`, `.kluvs-cover-placeholder`.

### Fixed — light-surface support for second-pass composite patterns

The second pass above shipped with hardcoded dark-stack tokens (`--kluvs-divider-dark`, `--kluvs-content-dark-*`, `--kluvs-surface-dark-elevated`) and no light-surface equivalents — Kluvs is dark-first, not dark-only, and these components needed to work on light surfaces too.

- Added `[data-surface="light"]`-scoped overrides in `colors_and_type.css` for `.kluvs-btn-secondary`, `.kluvs-btn-pill`(`--success`), `.kluvs-segmented`(`--icon`), `.kluvs-progress-track`, `.kluvs-avatar-stack`(`__overflow`), `.kluvs-role-eyebrow--admin`, `.kluvs-empty-covers__cover`, `.kluvs-empty-heading`/`.kluvs-empty-body`, and `.kluvs-cover-placeholder`(`__label`).
- Added matching `light-surface` sub-objects to the relevant `component.*` groups in `tokens.json` (`button.secondary`, `button.pill`, `segmented-control`, `avatar-stack`, `progress-bar`, `role-eyebrow`, `empty-state`(`.stacked-covers`), `book-cover-placeholder`).
- `role-eyebrow--admin`: light surface uses `--kluvs-role-admin` (#006781) directly instead of `--kluvs-role-admin-on-dark` (#7BA8B8), which fails AA on light backgrounds.
- Fixed `.kluvs-segmented--icon` (RSVP variant) stretching to the parent's full `width: 100%` — icon segments now size to content (`width: auto` on the container).

### Site (`index.html`) — restructured to surface new patterns in their natural homes

The standalone "Composite" section dumped all eight second-pass patterns together, dark-only, with no clear identity. Redistributed:

- **Pill Button** + **Segmented Control** → moved into the **Buttons** section (both surfaces), with an annotation clarifying the pill's low-emphasis styling is intentional, not a disabled state.
- **Avatar Stack** → added to the **Avatars** section (both surfaces).
- **Role Eyebrow** → added to the **Members** section (both surfaces), with a note that it supersedes the avatar-ring + corner-badge pattern shown above it.
- **Progress Bar** → de-duplicated. The States section's existing "Currently Reading" bar now uses the real `.kluvs-progress-track`/`.kluvs-progress-fill` classes instead of one-off inline styles, and the standalone Composite copy was removed.
- **Read Indicators**, **Book Cover Placeholder** (renamed "No-Cover Fallback"), and **Empty State** → kept together as a new **"Book Cover States"** section (both surfaces), replacing "Composite". Switched its wrapper from a custom `background:#0A0A0A` box to the standard `.comp-surface-dark`/`.comp-surface-light` cards used everywhere else, fixing the overly-bright divider contrast above the section.

### Fixed — Avatars and Members sections were never accurate to the shipped app

The "Avatar — 3 Roles × 3 Sizes" block used an undefined `.avatar-ring` class (no CSS rule existed anywhere — these rendered as bare, unstyled divs), wrong sizes (48/36/24px instead of the real sm/md/lg/xl/2xl scale), and a role-colored-ring legend that has never existed in `kluvs-frontend`. The Members section showed the same broken `.avatar-ring` plus `role-badge-*.svg` icons that are not used by any shipped member row, with Role Eyebrow demoted to a disconnected swatch list below.

- **Avatars**: replaced `.avatar-ring` with `.kluvs-avatar` (EB Garamond Medium initials, hue-palette backgrounds) at the correct sizes (sm 20px/8px, md 24px/10px, lg 40px/12px, xl 88px/35px), added a hue-palette swatch row, and removed the fictitious role-ring legend. Annotation now explicitly states role is never shown on the avatar.
- **Avatar Stack**: fixed the "+N" overflow chip rendering smaller than its siblings (avatars were 32px, the chip's CSS default is 24px — now both use 24px/md). Added `z-index` stacking (`.kluvs-avatar-stack > *:nth-child(1..4)`, descending) so the first avatar sits on top, matching `ProfilePage`'s `AvatarStack`.
- **Members**: removed `.avatar-ring` and the unused `role-badge-*.svg` icons from MemberRow; rows now use `.kluvs-avatar` (lg, hue colors) with **Role Eyebrow inline at the trailing edge** — matching how `ClubDetailPage` actually places `RoleEyebrow` next to a member's name — instead of as a separate swatch block underneath.
- `tokens.json`: added `component.avatar-stack.stack-order` documenting the new z-index convention, and clarified `component.avatar.$description` that role is never encoded on the avatar.

### Fixed — States section's "Currently Reading" progress bar didn't match the shipped `ProgressRow`

The track had a "47%" label floating at its trailing end — `ProgressRow` doesn't render a bare percentage there at all. The real layout is: track + small secondary "Update" button on one row, then a copper status label (`"X of Y pages"` / `"Z% complete"` / `"Finished"`, depending on the club's tracking type) right-aligned on the row below.

- `index.html` States section now renders `.kluvs-progress-track`/`.kluvs-progress-fill` beside a `.kluvs-btn-secondary--sm` "Update" button, with the "203 of 432 pages" status label below, for both surfaces.
- `docs/composite-components.md` Progress Bar spec rewritten to document the action-beside-track layout and the three status-label variants (page / percent / finished).
- Progress Bar remains documented as its own `component.progress-bar` token group (already the case) but isn't broken out into its own site section — it's shown in context as part of the "Currently Reading" card, which matches how it's actually used.

### Added — Book Cover component formalized

`ui/BookCover.tsx`'s standardized 2:3 cover slot is now a named design system component, with proportionally-scaled read indicators and a redesigned "no cover" fallback.

- **`component.book-cover`** in `tokens.json` + `.kluvs-book-cover` (`--sm` 56×84, `--md` 80×120, `--lg` 128×192, optional `--shadow` modifier) in `colors_and_type.css` — strict 2:3 aspect ratio, `radius.sm`, surface-aware fill/border.
- **Read ribbon rescale** — `.kluvs-read-ribbon--compact`/`--full` renamed to `--sm`/`--md`/`--lg` and resized (12×21 / 16×28 / 24×42) to read as a proportional bookmark (~15–20% of cover width) on each book cover size, instead of two fixed sizes independent of the cover.
- **Hexagon "hive" fallback** — `.kluvs-cover-placeholder` now pairs with an inline tessellating hexagon-grid SVG pattern (instead of a diagonal stripe gradient), stroked with `currentColor` so it adapts per-surface (`card-2` on dark, `divider` on light); `docs/book-cover.md` documents the markup for client repos (don't recreate with CSS gradients).
- New `preview/components-book-cover.html` and `docs/book-cover.md` consolidate Read Indicators + No-Cover Fallback under a single "Book Cover" site section (previously the dangling "Book Cover States"/"Composite" section).

### Changed — Avatar hue palette redesigned with 12 thematic hues

The original 10-color saturated palette (blues/purples/greens) didn't match the warm chocolate/cream Kluvs palette.

- `--kluvs-avatar-hue-0` through `-11` — 12 chocolate tones on dark surfaces, 12 cream tones on light surfaces (`[data-surface="light"]` override), plus `.kluvs-avatar--hue-0..11` and `.kluvs-avatar--primary` classes.
- `component.avatar.hue-palette` in `tokens.json` updated to the 12-entry palette (`userId % 12`); `docs/avatars.md` updated to match.
- Avatar initials color now resolves to `--kluvs-warm-fg-primary` / `--kluvs-content-light-primary` instead of hardcoded `#FFFFFF`, so it adapts per-surface.

### Changed — Site overhaul: high-fidelity component sections with reactive previews

- Each component group (Navigation, Buttons, Inputs, Cards, Avatars, Members, States, Modals, Book Cover) is now its own top-level `<section>` with an eyebrow/title/description, replacing the single catch-all "Components" section and its inline `.comp-group-title` headers.
- Removed the static `.comp-anno` description blocks beneath each preview — component specimens in `preview/*.html` are now self-contained and reactive to the surface toggle.
- `site.js` — added a preview-embed loader: fetches `preview/*.html`, rewrites `../assets/` → `assets/` for production, renders into a shadow root with `colors_and_type.css` injected, and syncs `data-surface` with the site-wide dark/light toggle.

### Removed — deprecated mobile UI kit and Lucide placeholders

`ui_kits/mobile/` was an early Figma-generation artifact, superseded by the shipped `kluvs-frontend`/`kluvs-mobile` code as the source of truth for formalizing patterns.

- Deleted `ui_kits/mobile/` (`components.jsx`, `screens.jsx`, `ios-frame.jsx`, `index.html`) and all references in `CLAUDE.md`, `README.md`, `SKILL.md`, and `tokens.json`.
- Removed the Lucide-as-placeholder notes in `README.md`/`SKILL.md`/`tokens.json` — Material Symbols (weight 600, Grade 0, 24px SVG) is the sole canonical icon system, with no remaining caveats.

### Docs — modularized into per-component files, 1:1 with site sections

- Split `docs/composite-components.md` and `docs/read-indicators.md` into nine per-component guides: `docs/avatars.md`, `docs/book-cover.md`, `docs/buttons.md`, `docs/cards.md`, `docs/inputs.md`, `docs/members.md`, `docs/modal.md`, `docs/navigation.md`, `docs/states.md`.
- `CLAUDE.md` and `README.md` file maps updated to list the new per-component docs instead of the two combined files.

### Changed — light surfaces redesigned from white/grey to a cream scale

- `--kluvs-surface-light` (`#FFFFFF` → `#F2EDE5`, cream), `--kluvs-surface-light-raised` (`#FAFAFC` → `#FAF6EF`, mayonnaise), `--kluvs-surface-light-elevated` (`#F5F5F5` → `#F0E9DC`), and new `--kluvs-surface-light-deep` (`#E8DECC`) — light mode now mirrors the warm-dark scale (dark-chocolate base / chocolate raised) using a cream base / mayonnaise raised pairing instead of neutral white/grey. Back-compat aliases (`--kluvs-surface-default`, `--kluvs-surface-card`, `--kluvs-surface-muted`) updated to match.
- `.kluvs-avatar` text on `[data-surface="light"]` now uses `--kluvs-warm-dark-base` (`#140F0D`, dark chocolate) instead of `#1A1A1A` — the inverse of the dark-mode pairing, where the same role uses cream (`#F2EDE5`) text on a dark-chocolate background.
- `tokens.json` — `color.light` group updated to the cream scale with descriptions documenting the inverse relationship to `color.warm-dark`; `component.avatar.initials` updated to describe the cream/dark-chocolate swap.
- Propagated across `index.html` (Light Surfaces swatches, Accessibility table contrast pairings recalculated against the new cream background), `site.css` (shell, chips, cards, status tables, inputs, `.card-pinned-light`), and all light-mode component previews (Navigation, Modals, Inputs, States, Cards, Members, Avatars, Buttons, Composite, Book Cover) — replacing hardcoded `#FFFFFF`/`#F5F5F5`/`#FAFAFC` backgrounds with the new surface tokens. Navigation's bar hierarchy (shell/bars/bottom-nav) now mirrors the dark-mode layering using cream → mayonnaise → deeper-cream tones.
- Recalculated WCAG contrast ratios for cream-background text pairings: Near-black on Cream 14.94:1 (AAA), Secondary text on Cream 4.93:1 (AA), Admin Teal on Cream 5.54:1 (AA), Error Red on Cream 3.23:1 (Exception, unchanged rationale), Gold on Cream 1.49:1 (by design).

### Named the brand palette and fixed a primary-text mislabel

- **Color naming** — Brand and role colors now have human-meaningful names alongside hex values, documented in `index.html`'s Color section: Primary = Copper (`#D16D30`), Secondary = Jade (`#48A480`), Tertiary = Teal (`#006781`), Dark Chocolate (`#140F0D`), Chocolate (`#241C17`), Cream (`#F2EDE5`), Mayonnaise (`#FAF6EF`), Owner = Mustard (`#C9900A`), Admin = Teal (same as Tertiary), Danger = Coral (`#EF4444`), Success = Jade.
- **Fixed Owner swatch** — the "Owner" swatch in `index.html` rendered the old gold `#EFBF04` while its label already said `#C9900A` (Mustard); the swatch now matches the label. `CLAUDE.md`'s "Pending propagation" note about Gold `#EFBF04` updated to reflect that the canonical owner color is Mustard `#C9900A` (mobile/iOS `Color.kt`/`Colors.swift` still need updating to match).
- **`--kluvs-role-member-label`** changed from Jade (`#48A480`) to Cream (`#F2EDE5`) on dark / Dark Chocolate (`#140F0D`) on light — same swap as avatar initials. Updated in `colors_and_type.css`, `tokens.json`, `docs/members.md`.
- **Fixed primary-text mislabel** — `--kluvs-warm-fg-primary` (`#F2EDE5`, Cream) was documented as "primary body text" on dark surfaces, but `kluvs-frontend` (source of truth) uses white (`#FFFFFF`) for primary dark text; Cream is actually the label/variant/accent role (wordmark, avatar initials, member role label, input labels, card subtitles), which inverts to Dark Chocolate (`#140F0D`) on light. Retired `--kluvs-warm-fg-label` (`#C9BDA8`, unused in `kluvs-frontend`) entirely — its three usages (card subtitles, input labels, modal labels, avatar-stack overflow) now use the cream/dark-chocolate label-variant pairing instead. Updated `colors_and_type.css`, `tokens.json`, `site.css`, `README.md`, and affected previews (`components-cards.html`, `components-inputs.html`, `components-modals.html`).
- Fixed two more leftover `#F5F5F5`/`#FFFFFF` light-mode backgrounds found during this pass: `.kluvs-avatar-stack__overflow` now uses `--kluvs-surface-light-elevated` / `--kluvs-surface-light-raised`.

### Known follow-ups

- **Token-naming consolidation** — adopt human-meaningful names ("dark chocolate", "chocolate", "cream", "mayonnaise") alongside or instead of hex-derived names for the warm-dark and light surface scales, now that both follow the same paired structure.
- **`preview/components-member-row.html`** — documents the unshipped ring/corner-dot avatar role pattern; should be updated or replaced to reflect `component.role-eyebrow` in a future pass.
- **Reading progress row** (`ProgressRow.tsx`) — an in-progress exploration of richer progress treatments lives in `preview/explore-reading-progress.html` (untracked) — reconcile before specing `component.reading-progress` updates.
- **App navigation shell** (`AppSidebar.tsx` + `MobileTopBar.tsx`) — first real implementation of the Material Symbols icon system from `README.md`; worth a future icon-sourcing convention doc.

---

## [2.2.0] — 2026-05-26

Modal pattern — anatomy spec, new tokens, and preview card. Establishes the three-zone modal shell as a named, cross-platform design system pattern.

### Added
- **Modal anatomy spec** (`docs/modal.md`) — full developer guide covering container, Header, Body, Footer, optional DangerZone, warning boxes, behavior rules, and platform implementation notes for web (React/Tailwind), Android (M3), and iOS (SwiftUI).
- **`component.modal`** in `tokens.json` — named component token group with container, header, and footer sub-tokens; mirrors the existing `component.button` structure.
- **New color tokens** — warning-box tints for both copper and danger contexts:
  - `color.status.primary-subtle` / `--kluvs-primary-subtle` — `rgba(209,109,48,0.08)` copper tinted fill
  - `color.status.primary-border-soft` / `--kluvs-primary-border-soft` — `rgba(209,109,48,0.25)` copper soft border
  - `color.status.danger-subtle` / `--kluvs-danger-subtle` — `rgba(239,68,68,0.08)` danger tinted fill
  - `color.status.danger-border-soft` / `--kluvs-danger-border-soft` — `rgba(239,68,68,0.20)` danger soft border
- **New overlay tokens** — backdrop colors for modals and drawers:
  - `color.overlay.light` / `--kluvs-overlay-light` — `rgba(0,0,0,0.50)` light-surface backdrop
  - `color.overlay.dark` / `--kluvs-overlay-dark` — `rgba(0,0,0,0.70)` dark-surface backdrop
- **`radius.modal`** / `--kluvs-radius-modal` — `16px`; semantic alias of `radius.lg` for dialog/sheet containers
- **Typography tokens for modal label** — `typography.modal-label` group in `tokens.json`; `--kluvs-modal-label-size` (11px) and `--kluvs-modal-label-tracking` (0.14em) in CSS; `.kluvs-modal-label` utility class
- `preview/components-modal.html` — preview card showing both default (copper eyebrow) and destructive (danger eyebrow) variants on a dark background

### Changed
- `SKILL.md` — step 4a updated to document `docs/` as the home for per-component integration guides; "Do not read" corrected to allow targeted doc reads

---

## [2.1.0] — 2026-05-22

Loading spinner — Breathe·Tidal — shipped across all three platforms. Establishes `docs/` as the design system's integration guide home.

### Added
- **Loading spinner — Breathe·Tidal variant.** Kluvs mark (three hexagons) with a 4s box-breathing animation: 120° step on inhale (scale 0.96→1.08, opacity 0.94→1), hold, 120° step on exhale, hold. Easing: `cubic-bezier(0.4, 0, 0.4, 1)` on transitions, `linear` on holds. Reduced-motion fallback: static rest pose (no animation). Three platform exports:
  - `assets/spinner-kluvs.svg` — self-contained animated SVG for web (CSS animation + `prefers-reduced-motion` rule)
  - `assets/android/drawable/spinner_kluvs.xml` + `spinner_kluvs_animation.xml` — AnimatedVectorDrawable with full keyframe fidelity via `assets/android/animator/` + `assets/android/interpolator/kluvs_breathe_tidal.xml`
  - `assets/ios/KluvsSpinner.swift` — SwiftUI view using `KeyframeAnimator` (iOS 17+); respects `accessibilityReduceMotion`
- `preview/components-spinner.html` — spinner preview card with size specimens (16/32/64 px, both surfaces), usage table, and animation spec summary
- `docs/spinner-kluvs.md` — developer guide covering web (`<img>` and inline SVG), Android (file placement, XML layout, Kotlin View system, Jetpack Compose, reduced motion), and iOS (SwiftUI) with copy-paste snippets. Establishes `docs/` as the home for all future per-component integration guides.

### Changed
- `index.html` States specimen: replaced placeholder border-spin `<div>` with `<img src="assets/spinner-kluvs.svg">` on both warm-dark and light surfaces
- `site.css`: removed `@keyframes spin` and `.spinner` border-ring class; replaced with `.kluvs-spinner` sizing-only class (animation is self-contained in the SVG)
- `README.md`: animation section updated — loading spinner is now Breathe·Tidal, not a static stroked ring
- `CLAUDE.md`: loading state open item resolved; file map expanded with spinner and `docs/` entries

---

## [2.0.0] — 2026-05-17

Two-register typography system replaces Inter as the sole typeface. Breaking change: `--kluvs-font-sans` now resolves to IBM Plex Sans; any hardcoded Inter references in client repos must be updated.

### Changed
- `--kluvs-font-sans` updated from Inter to IBM Plex Sans (400/500/700)
- Heading utility classes (`.kluvs-display-*`, `.kluvs-page-heading`, `.kluvs-section-heading`, `.kluvs-card-heading`) updated to use EB Garamond serif; card heading is now italic
- Wordmark assets (`kluvs-wordmark-dark/light.svg`) updated from Inter to EB Garamond

### Added
- `--kluvs-font-serif`: EB Garamond (400/500/700 + italic 400/500) — literary register for headings and book titles
- `.kluvs-eyebrow` utility class: IBM Plex Sans, 12px, medium, uppercase, 0.1em tracking — for section labels within UI panels and tabs
- `kluvs-lockup-dark.svg` / `kluvs-lockup-light.svg`: combined mark + KLUVS wordmark assets at canonical 42px mark / 36px text ratio

### Migration
- Replace `font-family: Inter` with `font-family: var(--kluvs-font-sans)` (IBM Plex Sans)
- Add `font-family: var(--kluvs-font-serif)` to wordmarks, display text, page headings, section headings, and book titles
- Replace `font-semibold` (600) with `font-bold` (700) for headings/badges or `font-medium` (500) for UI labels
- Replace within-tab section headings with `.kluvs-eyebrow` pattern

---

## [1.0.2] — 2026-05-16

Major style guide overhaul. The hosted site at design.kluvs.com now supports a full surface toggle, dual-surface component specimens, responsive mobile layout, and correct dark mode rendering throughout.

### Added
- `site.css` and `site.js` extracted from `index.html` (was 3969 lines → now ~2400)
- Surface toggle: dark/light preview mode switching chrome and component specimens simultaneously; defaults to dark
- Full button system: Primary, Outlined, Text/Ghost, Text Destructive, Social — all on both surfaces
- Dual-surface specimens for all component groups: Navigation, Inputs, Cards, Avatars, Members, States
- Light variant for Avatars (white fill, role rings preserved) and States (white cards, adjusted progress/timeline colors)
- Light Surfaces swatch card pinned to white in dark mode; all other color cards respond to toggle
- Accessibility section dark mode: table text, exception headings, paragraphs, and dividers all correctly styled
- Responsive mobile layout with slide-in nav drawer

### Changed
- `tokens.json`: removed all surface/platform restrictions ("mobile-only", "dark-only", "auth-only", etc.)
- All documentation: principle updated to "both surfaces supported everywhere"
- Social OAuth buttons: removed light-only assumption; fixed provider colors work on any surface
- Navigation: removed "dark-only in the product" claim
- Warm-dark token description: reworded from "mobile/Figma" to "warm-dark stack"
- Component status table: Button Primary promoted Partial → Done; Outlined, Text, Destructive added as Done
- `SKILL.md`: tightened reading list with explicit do-not-read list for site infrastructure

### Fixed
- Copper hex in README corrected to `#D16D30` (unanimous across all codebases)
- Card radius corrected to 12px in README
- Gold: `#F0BF05` → `#EFBF04` in CSS (matches both mobile platforms)
- Admin teal: `#006682` → `#006781` in README
- Error red: `#E53333` → `#EF4444` in README
- iOS Google button text documented as pending fix (`#757575` → `#1F1F1F`)
- Surface toggle CSS specificity: `!important` on visibility rules to override inline `display:flex`
- Orphaned `comp-grid` wrapper removed from inputs section after refactor

### Added
- Full button system: Primary (filled), Outlined, Text/Ghost, Text Destructive, Social — all five variants with live specimens on both warm-dark and light surfaces
- Surface toggle in sidebar — flips the style guide chrome between light and warm-dark to preview component behaviour in each context
- Button tokens in `tokens.json` (`component.button.*`) covering shape, padding, typography, and loading pattern
- CLAUDE.md: documented canonical button text color (white, not adaptive `colorScheme.background`) and loading state pattern

### Changed
- Component status: Button — Primary promoted from Partial → Done; Outlined, Text, Text Destructive added as Done

---

## [1.0.1] — 2026-05-16

Cross-repo audit against `kluvs-frontend` and `kluvs-mobile` reconciled all token values against the original Notion design doc. Five README/CSS discrepancies corrected, iconography canonicalized, typography tier system documented, and the hosted style guide launched at design.kluvs.com.

### Fixed
- Copper hex: README corrected from `#D16E30` to `#D16D30` — unanimous across CSS, web, mobile, and original design doc
- Card radius: README corrected from 10px to 12px — matches `--kluvs-radius-card` and web Tailwind config
- Gold (owner role): `--kluvs-role-owner` corrected from `#F0BF05` to `#EFBF04` — matches Android `Color.kt` and iOS `Colors.swift`
- Admin teal: README corrected from `#006682` to `#006781` — matches CSS, web Tailwind, mobile, and original design doc
- Error red: README corrected from `#E53333` to `#EF4444` — matches `--kluvs-danger` and web Tailwind config

### Changed
- Iconography section: replaced Lucide with Material Symbols as the canonical icon system (weight 600, Grade 0, Optical Size 24px, SVG). Lucide remains in `ui_kits/mobile/` as a placeholder pending migration.
- `assets/` icon SVGs now documented in README index (previously undocumented)
- Gold usage note added: dark-surface-first, never use as text color
- `SKILL.md` hardened with an explicit reading list and do-not-read list — immune to repo growth

### Added
- Typography tier system documented in README: four-tier hierarchy (section headers → primary content → supporting details → fine print) with M3 role mappings for mobile and web utility class equivalents
- `index.html` — hosted style guide at design.kluvs.com: dark sidebar nav, inline color swatches, type specimens, spacing + radius visuals, icon grid, brand asset showcase, live component specimens (Navigation, Buttons, Inputs, Cards, Avatars, Members, States), component status table, mobile kit embed. Fully responsive with slide-in mobile nav drawer.

---

## [1.0.0] — 2026-05-16

Initial design system foundation, generated from the Kluvs Figma file.

### Added
- `colors_and_type.css` — full token set: color (brand, surface-dark, surface-light, warm-dark, roles, status), spacing, radius, motion, and type
- `assets/` — brand marks (wordmark light/dark, mark, app icon), role badges (owner, admin), OAuth provider glyphs (Discord, Google, Apple), icon SVGs
- `preview/` — 27 standalone HTML swatches covering every token category
- `ui_kits/mobile/` — complete mobile UI kit (Login → Clubs → Profile) as React/Babel components with an interactive click-through demo
- `README.md` — brand guide: voice, visual foundations (color, type, spacing, radius, animation, states, borders, shadows), iconography, and open caveats
- `SKILL.md` — Claude Code skill front-matter enabling the `/kluvs-design` skill

---

[Unreleased]: https://github.com/kluvs-app/design-system/compare/v2.3.0...HEAD
[2.3.0]: https://github.com/kluvs-app/design-system/compare/v2.2.0...v2.3.0
[2.1.0]: https://github.com/kluvs-app/design-system/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/kluvs-app/design-system/compare/v1.0.2...v2.0.0
[1.0.2]: https://github.com/kluvs-app/design-system/compare/v1.0.1...v1.0.2
[1.0.1]: https://github.com/kluvs-app/design-system/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/kluvs-app/design-system/releases/tag/v1.0.0
