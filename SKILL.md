---
name: kluvs-design
description: Use this skill to generate well-branded interfaces and assets for Kluvs (a book-club mobile app — warm dark UI, copper accent, EB Garamond + IBM Plex Sans two-register type), either for production or throwaway prototypes/mocks. Contains essential design guidelines, colors, type, fonts, assets, and UI kit components for prototyping.
user-invocable: true
---

## What to read

Load these files in order — stop when you have enough context for the task:

1. `README.md` — brand overview, content voice, visual foundations, iconography rules, typography tier system. Always read this first.
2. `tokens.json` — every token as structured data with values, types, and usage descriptions (contrast notes, dark-surface constraints, tier mappings). **Read this for all client repo work** (mobile or web) — it is faster to parse than the CSS and includes the reasoning behind each value.
3. `colors_and_type.css` — tokens as CSS custom properties + utility classes. **Only needed when producing a web HTML artifact** that will link or import this file directly. Skip if working in a native (Kotlin / Swift) context.
4. `assets/` — Kluvs brand marks, role badges, icon SVGs (`assets/icons/`), other companies' brand marks (`assets/brands/`), and the Breathe·Tidal loading spinner (`spinner-kluvs.svg`). Reference by relative path; do not inline or re-encode SVG content.
4a. `docs/` — per-component integration guides. Read the relevant guide when implementing that component:
  - `docs/spinner-kluvs.md` — loading state (web, Android, iOS copy-paste snippets)
  - `docs/modal.md` — dialog/modal/sheet anatomy, tokens, behavior rules, and platform notes; includes an applied sheet-vs-dialog decision table for the Clubs/Books/Me action set
  - `docs/layout.md` — layout by window width on every platform: breakpoints, one or two panes, content widths, resizing and folding — read before laying out any screen
  - `docs/navigation.md` — top bar contextual modes (root vs. detail), main navigation (bottom bar, rail, sidebar) and its destination rules, FAB usage, and screen-level shortcuts that skip a modal entirely (inline edit, OS image picker, OS share sheet)
  - `docs/typography.md` — the family/rung/modifier typography model — read before implementing any text style, not just when "typography" is explicitly the task
  - `docs/colors.md` — the semantic color-role layer (`card`, `bar`, `divider`, `content`, etc.), mapped to raw dark/light tokens per platform — read before implementing any surface/text color, not just when "colors" is explicitly the task
  - `docs/states.md` — functional states: Loading, Error, Empty State (illustrations), Progress, Snackbar (Success/Danger variants), Form Error and Pull to Refresh
  - `docs/buttons.md` — button hierarchy: Primary, Secondary, Pill, and Segmented controls
  - `docs/cards.md` — Standard and Highlighted card containers
  - `docs/inputs.md` — form field anatomy and states, including PasswordField and InputField keyboard actions
  - `docs/dropdowns.md` — pill-trigger + popover option list value selector
  - `docs/switch.md` — on/off setting switch, drawn to spec on every platform (not the system switch)
  - `docs/settings-list.md` — Settings' grouped rows (trailing marks, controls, tap targets) and the Settings Notice
  - `docs/icons.md` — the icon registry (every `ic_<name>` and its Material Symbols source), naming, fill rule, brand marks, and the export script — read before adding or drawing any icon
  - `docs/screens/` — screen-level composition (which parts go where, per platform and phase); read the screen's doc before building that screen. Today: `discussion.md`, `join.md`, `settings.md`
  - `docs/attendance.md` — attendance card, roster (sheet/dialog), and the attendance column
  - `docs/posts.md` — Board feed parts: Post, Spoiler cover, Ready entry, Composer (sheet in narrow windows, inline from 600)
  - `docs/avatars.md` — Avatar and Avatar Stack sizes and the 12-hue palette rules
  - `docs/book-cover.md` — Book Cover sizes, the no-cover woodcut fallback, and the Corner
  - `docs/notifications.md` — push notification wording: title and body per type, fallbacks, the no-times rule, recipients, and the Android channel name
  - `docs/members.md` — member rows and Role Eyebrow identification
  - `docs/member-card.md` — a member's profile card (portrait in the app, landscape image in Discord) and its plates

**Do not read:** `index.html` (site entry point), `preview/` (token swatches for the hosted style guide), `store/` (store listing graphics — raster captures and exports), `CHANGELOG.md`, or `VERSION`. Read `docs/<component>.md` only when implementing that specific component (see step 4a above).

## What to do

If the user invokes this skill without other guidance, ask what they want to build or design, then act as an expert Kluvs designer. Output:
- **HTML artifacts** for mocks, prototypes, or throwaway slides — link `colors_and_type.css` and reference assets by path.
- **Production code** (React, Kotlin Compose, Swift) — apply the token values and tier system directly; no CSS import needed.

## Non-negotiable brand rules

- Copper `#D16D30` is the only accent. One per view, on the primary CTA and active state only.
- Dark surfaces (product): `#140F0D` → `#1A140F` → `#241C17`; `#332B24` is the hairline.
- Light surfaces (cream): `#F2EDE5` (page) → `#F6F0E7` (bar) → `#FAF6EF` (card) → `#E8DECC` (deep/nav).
- Type: two registers — EB Garamond (serif, literary content) and IBM Plex Sans (sans, UI chrome); mono reserved for tabular metadata. Sizes, weights, line heights, tracking, the `feature` (italic) and `highlight` modifiers, and the role → family map are defined **only** in `tokens.json` (`typography.family`) and `docs/typography.md` — read those, never use raw px or framework default sizes, and do not infer rules from other clients.
- Radius: 2 (chips), 8 (inputs/timeline), 12 (cards/buttons), 9999 (pill/avatars).
- Component sizes (height, padding, touch target) live in `tokens.json` under `component.*`. Read them before sizing any control; do not size from memory.
- No emoji. No gradients. No backdrop blur. Illustrations only as defined in `docs/illustrations.md`.
- Mustard `#C9900A` (owner badge) — graphical badge indicator on both light and dark surfaces (~7:1 on dark, ~3:1 on light).
- Icons: Material Symbols, weight 600, Grade 0, 24px SVG.
