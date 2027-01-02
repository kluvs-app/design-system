# Kluvs Design System — Claude Code Guide

## What this repo is

A **static design system** for Kluvs — a dark-themed book-club mobile app. No build step, no package.json, no framework dependency. Everything is plain HTML, CSS custom properties, and JSX-via-Babel (browser-compiled). The output targets designers and AI agents generating Kluvs-branded UI, not a runtime library.

## File map

| Path | Purpose |
|---|---|
| `README.md` | Brand source of truth — voice, color, type, spacing, iconography rules. Read this first. |
| `SKILL.md` | Claude Code skill front-matter for the `/kluvs-design` skill. |
| `colors_and_type.css` | **Single token source.** CSS custom properties for all color, spacing, radius, motion, and type. Import this before anything else. |
| `tokens.json` | **Platform-agnostic token source.** W3C/Style Dictionary compatible. Read this from any client repo to sync token values. |
| `assets/` | Brand marks, role badges, the loading spinner and the book cover Corner (`book-cover-corner.svg`, written by the cover export) — all SVG. Drop-in, no processing needed. |
| `assets/icons/` | Every Kluvs icon (`ic_<name>.svg`), written by `scripts/export-icons.py` from the registry in `docs/icons.md`. Don't edit by hand. |
| `assets/brands/` | Other companies' marks (`brand_<name>.svg`): OAuth providers and social links. See `docs/icons.md` § Brand marks. |
| `assets/spinner-kluvs.svg` | **Loading spinner** — Breathe·Tidal animated SVG. Use as `<img>` or inline. |
| `assets/android/` | Android AVD files (5 XML files). See `docs/spinner-kluvs.md` for import instructions. |
| `assets/ios/KluvsSpinner.swift` | SwiftUI loading spinner view (iOS 17+). |
| `docs/avatars.md` | Avatar and Avatar Stack specifications — sizes and 12-hue palette rules. |
| `docs/book-cover.md` | Book Cover components — slot sizes, the no-cover woodcut fallback, the Corner, and the read badge. |
| `docs/buttons.md` | Button hierarchy — Primary, Secondary, Pill, and Segmented controls. |
| `docs/cards.md` | Card containers — Standard and Highlighted variants. |
| `docs/colors.md` | Semantic color-role layer — role names (`card`, `bar`, `divider`, etc.) mapped to raw tokens per platform. |
| `docs/dropdowns.md` | Dropdown value selector — pill trigger + popover option list. |
| `docs/illustrations.md` | Woodcut spot illustrations and Member Card plates — style, inks, accent rule, layout, catalogs, and the locked generation prompts. |
| `docs/icons.md` | Icon registry (Kluvs name → Material Symbol, fill, use), naming, fill rule, brand marks, export. |
| `docs/inputs.md` | Form field states and anatomy. |
| `docs/notifications.md` | Push notification wording — titles, bodies, fallbacks, recipients, Android channel name. |
| `docs/members.md` | Member rows and Role Eyebrow identification. |
| `docs/member-card.md` | Member Card — a member's plate and label, in the app and in Discord. |
| `docs/modal.md` | Modal anatomy spec — three-zone layout and platform notes. |
| `docs/layout.md` | Layout by window width — breakpoints, panes, content widths, resizing and folding. |
| `docs/navigation.md` | App shell navigation — TopBar, Tabs, and the main navigation (bottom bar, rail, sidebar). |
| `docs/states.md` | Functional states — Loading, Error, Empty State, and Progress. |
| `docs/switch.md` | On/off setting switch — sizes, color roles per state, row layout. |
| `docs/settings-list.md` | Settings List — grouped rows, trailing marks and controls, tap targets, and the Settings Notice. |
| `docs/screens/` | Screen-level composition specs (layout, per-platform and per-phase arrangement, states). Link to component docs; restate no values. Today: `discussion.md`, `join.md`, `settings.md`. |
| `docs/attendance.md` | Attendance — card, roster sheet/dialog, column limits. |
| `docs/posts.md` | Board feed — Post, Spoiler cover, Ready entry, Composer, feed order. |
| `docs/spinner-kluvs.md` | Spinner integration guide — web, Android, and iOS with snippets. |
| `preview/` | Standalone HTML cards, one per token group. Browser-viewable; useful as visual reference. |
| `store/` | Store listing graphics (Play + App Store). HTML templates + `render.sh` → upload-ready PNGs in `store/export/`; raw captures in `store/raw/`. Also store copy (`store/listing/`) and Top.gg pages (`store/topgg/`). This repo is the home for **all** public-facing design and copy; commit rendered exports alongside their sources (they are deliverables, not build artifacts — don't gitignore them). See `store/README.md`. |

## Token namespacing

The CSS has two surface stacks — **do not mix them**:

- `--kluvs-surface-*` / `--kluvs-content-*` — **web-canonical**, neutral dark (`#0A0A0A` base). Use for web/marketing contexts.
- `--kluvs-warm-dark-*` / `--kluvs-warm-fg-*` — \*\*warm-dark stack\*\*, brown-tinted near-black (`#140F0D` base). Use for dark product surfaces on any platform.

The back-compat alias block at the bottom of `colors_and_type.css` maps older `--kluvs-surface-dark-*` names to the warm-dark tokens — it exists to keep the preview cards working. Don't add to it.

## Source of truth (read before editing anything)

This repo is the **only** reference for clients. Clients must never be told to "look at mobile/web" — if a screen needs a rule that isn't here, add it here first.

| Kind of fact | Lives in — and only in |
|---|---|
| Values (color, size, weight, line height, tracking, radius, spacing, motion) | `tokens.json` (mirrored by `colors_and_type.css` for web artifacts) |
| Usage rules (which family/variant for which role, modifiers, migration/mapping, exemptions) | `docs/<topic>.md` |
| Brand voice, rationale, contrast | `README.md` |
| Agent entry point | `SKILL.md` — points to the above, restates nothing |
| Status of client adoption | "Pending propagation" below (maintained by `/propagation-audit`) |

Rules for editing:
- **One home per fact.** If it is a value, it goes in `tokens.json`; everywhere else *links* to it. Do not copy numbers or rules into `README.md`, `SKILL.md` or this file.
- **`docs/*.md` are prescriptive, platform-agnostic specs.** Never annotate them with which platform has or hasn't implemented something (no "Android `X`", no "not yet on iOS/web"). Adoption status belongs only in "Pending propagation" below.
- **Phrase rules narrowly.** State exactly what a rule covers and what it does not (an overly broad "never X" has already misled an agent).
- **Check before you change a spec.** When a spec disagrees with what a client ships, decide deliberately which is right; then fix the DS *and* record the decision in `CHANGELOG.md`. The DS leads; clients converge to it.
- **Audit before release.** Run `/repo-audit` and fix findings first; cut the release only when the work is complete.

## Brand rules (non-negotiable)

- **Accent:** copper `#D16D30` — one per view, on the primary CTA and active state only.
- **Type:** EB Garamond (serif) + IBM Plex Sans (sans), mono reserved. Everything else about type — sizes, weights, italic, line height, tracking — is defined only in `tokens.json` and `docs/typography.md`; do not restate it elsewhere.
- **No emoji.** None in the Figma source; don't introduce them.
- **No gradients, no images, no blur.** Surfaces are flat solid steps. The only exceptions are spot illustrations and Member Card plates, which follow `docs/illustrations.md` only.
- **Casing:** Title Case for screen titles and interactive tabs; Sentence case for body; ALL-CAPS for brand wordmarks (KLUVS) and eyebrow labels only.
- **Both surfaces supported everywhere.** Warm-dark and light are both valid on mobile and web.

## Pending propagation to client repos

These are confirmed design system decisions that have not yet been applied to `kluvs-mobile` or `kluvs-frontend`:

- **Component sizes (2026-11-20)** — Mobile: iOS Primary/Secondary ~42, Outlined ~34, Text unsized, inputs/search ~38; Android input 56; Outlined side padding 8 on both; no padded 48 touch target on pills, dropdown, segmented, social, outlined icon (iOS buttons too); avatar initials 0.3, 2px colored avatar ring on both; iOS sheet handle 36×5, dialog 400 (Notion ticket filed). Frontend: inputs on set-new-password (42) and landing (38), BooksPage search (42, icon 16), avatar stack ring/overlap/max, tab strip 47, bottom nav 64, offline banner 35 and not wine, chrome bar 64, segmented opts out of touch target; snackbar, bottom sheet, toggle pill not built.
- **Mobile call sites (2026-11-20)** — iOS: 6 files on raw `Button` (9 sites), 10 raw system fonts, approximated line height, legacy `Font.kluvs*` dead code; Android: legacy `Type.kt` shim and 4 hardcoded sizes. iOS color roles on 41/75 files. No named light label-variant token.
- **Illustration sizes (2026-11-28)** — Mobile and web: states inside a section use the inline size (`component.illustration.inline-size`, 160 mobile / 192 web), starting with the club's members list with only the owner (`empty-members`). Full-screen states keep 240 / 280.
- **Modal titles (2026-11-28)** — Mobile and web: every sheet and dialog title (eyebrow) is neutral grey; no copper, no danger red. Destructive intent stays on the action button. Drop any header color variant (e.g. web `BaseModal.Header` `variant`).
- **Pills (2026-11-28)** — Mobile and web: the success label is "Copied" (no "!"); the icon-only TogglePill outline is 1px, not 1.5; labelled pills keep one width across states (widest state, centered). The labelled TogglePill (Ready on the Board) is new and not built anywhere.
- **Board drafts and motion (2026-12-01)** — Mobile and web: drop the "Discard this post?" dialog; closing a new post keeps an in-memory draft (text + spoiler switch) shown on the trigger; the composer's text button is "Close"; feed entries added or removed by the reader animate (`docs/posts.md` § Composer, § Feed).
- **Icons (2026-12-02)** — Mobile and web: every icon comes from `assets/icons/ic_<name>.svg` per `docs/icons.md`, under the same name; no system sets (Compose `Icons.*`, SF Symbols), no icon font, no inline Heroicons/Feather SVGs. Brand marks from `assets/brands/`. Collapse duplicate `IconType` entries (back/arrowBack, check/checkmark); vertical `ic_more` everywhere; skipping shows `ic_reading_off`; the offline banner gains a leading `ic_offline`; nav, like and shelf use the `_outlined` pair when unselected; remove icons no longer in the registry. Web drops the Material Symbols font.
- **Book Cover (2026-12-04)** — Mobile and web: the Read Ribbon becomes the Corner (`assets/book-cover-corner.svg`, top-right, sized by `component.book-cover.corner`, mark in the `background` role), shown only on books read or being read with Kluvs; the hive placeholder and its "No cover" label become the `no-cover` PNGs (`no-cover-dark.png` / `no-cover-light.png`, by surface), also while a cover loads (`docs/book-cover.md`).
- **Join screen (2026-12-05)** — Mobile and web: the invite preview per `docs/screens/join.md` (member row in Avatar Stack fill mode, count and "since" line, Now reading card, next discussion; states). Mobile drops the Preview button (a valid code loads the preview), collapses the code to a line, centers the loading spinner, and keeps the Join label plain "Join". Web: neutral eyebrow (not copper), the new card layout, Join focused when signed in. Needs the `ClubPreview` fields from KT-389.
- **Settings (2026-12-06)** — Mobile: Settings per `docs/screens/settings.md` and `docs/settings-list.md`. Grouped rows, neutral (no copper link text); the inline profile form moves to the Edit Profile page (see Edit Profile below); notifications move to their own page with captions, the relabels ("Reminders", "New book"), New members only for owners/admins, and the Settings Notice when blocked or not asked; theme segmented control; Account page with all four sign-in methods (Link / Unlink / Add; never the last one; needs identity linking); Legal flat on the main page; Credits row with no chevron; Sign Out on Settings (Outlined) and removed from the Me overflow; Delete Account as a red Text button at the bottom of Account; dialogs with neutral titles; version line Mono, right-aligned, not italic. Web: no Settings page yet; follow-up.
- **Status colors and Snackbar (2026-12-11)** — Mobile and web: new `danger` and `success`, each with a dark and a light value (`docs/colors.md` § One red, one green); `success` no longer shares `secondary`'s value. Snackbar per `docs/states.md` § 4: spine and cover, 40 high, two lines max (mobile ships 54, one line, solid fill; web has none yet).
- **Form errors (2026-12-12)** — Mobile and web: a submit that fails while its form stays open shows a Form Error line, not a box or a snackbar (`docs/states.md` § 7). Replace `ErrorBanner` (mobile password sheets, web login) and move form-submit failures that now use a snackbar.
- **Avatar Stack order (2026-12-12)** — Mobile and web: each avatar sits above the one before it, with the `+N` chip on top, and the cutout ring is cut from the avatar underneath (`docs/avatars.md` § Avatar Stack). Was first avatar on top.
- **Edit Profile and Settings order (2026-12-29)** — Mobile: Edit Profile is a full page, not a sheet: the member's card stays on top as a live preview, over photo, name, handle and a plate carousel, with one Save in the top bar (`docs/screens/settings.md` § Edit Profile page). The profile row gains a chevron, and Account moves up to second, right under it. Needs the member's plate from the API. Web: no Settings page yet; follow-up.
- **Member Card (2026-12-29)** — Mobile: tapping a row in a club's members list opens the Member Card (`docs/member-card.md`), portrait, over the list. Bot: `/profile` posts the member's own card as a landscape image. Both need the member's chosen plate, and the app a clubmate's current book, neither of which the API returns yet; the backend checks who may choose an exclusive plate. Web: not specified yet.
- **Frontend color roles (2026-11-20)** — accent/status roles still read Tailwind statics; `bg-raised` doesn't map to the DS `bar` role in light (modal, top bar, bottom nav).
- **Layout by window width (2027-01-02)** — Mobile and web: the layout follows the window's width on every platform (`docs/layout.md`), with breakpoints at 600, 840 and 1200, list and detail side by side from 840, and panes that adapt to their own width. Mobile: today one pane and a bottom bar at every width; needs the rail and sidebar with the Settings item (`docs/navigation.md` § 5), two panes on Clubs, Books and Settings, forms as dialogs and the composer inline from 600, and state kept through folding, rotating and resizing. iOS is iPhone-only and portrait-only. Web: today switches once, at 1024; needs the same breakpoints, the rail, the sidebar footer and top bar emptied into a new Settings page, and club actions in one overflow menu.

## Working with this system

**To view previews:** serve the repo root (`python3 -m http.server 8000`) and open `http://localhost:8000/preview/<file>.html`. Icons from `assets/` are drawn with CSS masks, which browsers block on pages opened straight from disk (`file://`); pages without asset icons work either way.

**To add a new preview card:** copy the pattern from an existing card in `preview/`, link `../colors_and_type.css`, and use the existing CSS custom property names. List it in `index.html` (a section and a nav link, or an extra embed in an existing section).

**To generate Kluvs-branded output:** invoke the `/kluvs-design` skill. It loads `README.md` and the token file and gives you a full design context.

### Designing a new screen or feature

What a design project in this repo delivers, in order:

1. **Screen mocks first** (`preview/screens-<name>.html`, plus `-web` and `-states` files as needed). Mock the whole screen with every part in place, including rough versions of parts that don't exist yet, and settle the layout there. Nothing becomes a component until it has been seen on the screen. Link the mock from `index.html` in a `data-local` element, so the public site leaves it out.
2. **One component at a time.** For each new or changed part: a preview card (`preview/components-<name>.html`), reviewed first; then its doc (`docs/<topic>.md`) and tokens (`tokens.json`, plus a `.kluvs-*` class when web needs one). Cards show dark and light; they show mobile and web side by side only when the two differ. Web is a first-class platform: give it its own treatment (inline vs. sheet, hover, focus, keyboard), not a copy of mobile.
3. **A screen spec** (`docs/screens/<name>.md`): composition only, linking to the component docs; values that belong only to that screen go in the `screen.<name>` token group.
4. **Housekeeping as you go:** a `CHANGELOG.md` entry, the file map above, `SKILL.md`'s doc list, and "Pending propagation" for anything that changes what clients already ship.
5. **Release** (below), then update the feature's Notion brief with links to the screen spec, the mocks and the PR.

## Versioning

This repo uses **Semantic Versioning** adapted for design systems. The current version is in `VERSION` and stamped in the header comment of `colors_and_type.css`.

| Bump | When |
|---|---|
| **MAJOR** | Only when the repo owner decides on one. Breaking changes alone (renamed tokens, removed components, visible color changes) don't trigger it |
| **MINOR** | The default for a release with new or changed tokens, components, assets or rules, including changes clients must adopt (record those in "Pending propagation" and the changelog) |
| **PATCH** | Documentation corrections, discrepancy fixes, non-visual tweaks |

**To cut a release:**
1. Move the `[Unreleased]` section in `CHANGELOG.md` to a new `[x.y.z] — YYYY-MM-DD` heading.
2. Add a new empty `[Unreleased]` section at the top.
3. Update the `VERSION` file.
4. Update the version stamp in the header comment of `colors_and_type.css`.
5. Update `version.js` — this is the browser-side source of truth; `index.html` reads from it automatically.
6. **Review `SKILL.md`** — if the release changes type, color, assets, or component rules visible to agents consuming the skill, update the frontmatter description and the non-negotiable rules section to match.
7. Commit, then `git tag vX.Y.Z` and push both: `git push && git push --tags`.

Release from `main` after the feature PR is merged, so the tag points at the merged commit.

## Open items (from README)

- `Web-TBD` Figma page is intentionally empty — no web spec.
- EB Garamond and IBM Plex Sans are loaded from the Google Fonts CDN — no local `.ttf` bundle.
- **Loading state:** full-page/section loading uses the Breathe·Tidal spinner (`assets/spinner-kluvs.svg`). Button loading state still uses appended "…" to the label (e.g. "Saving…") — the spinner is too large for inline button use.
- **Button text on primary:** canonical value is white `#FFFFFF` (`color.brand.on-primary`). Mobile experiment using `colorScheme.background` (adaptive near-black on dark) was evaluated — white retained for consistency and because both approaches fail AA on light surfaces equally.
