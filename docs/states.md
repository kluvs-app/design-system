# System States

Functional states for transitions, data availability, and error recovery.

## 1. Loading

Full-screen or section-level loading uses the **Breathe·Tidal** spinner.
- **Anatomy:** The Kluvs mark with a 4s box-breathing animation.
- **Rules:** Never spin the mark; only use the breathe-and-fade animation.
- **See also:** `docs/spinner-kluvs.md` for full platform implementation.

## 2. Error

Full-screen "couldn't load this" state — a load failure, not an empty-but-healthy screen.
Communicates the failure and provides a recovery path.

- **Anatomy:** The § Empty State layout below — illustration on top, then heading, body and
  action — so a failure and an empty collection read as variations of one visual language.
  The action is always present, since "try again" is the only real next step on a load
  failure.
- **Illustration:** `error`, or `connection-error` when the failure is no connection (see
  `docs/illustrations.md`).
- **Heading:** Short, generic, and constant across screens (e.g. "Something went wrong.") —
  it does not vary per failure the way the body does.
- **Body:** The failure detail, drawn from a closed error vocabulary — never the raw exception
  or HTTP diagnostic text. Failures the backend can describe cleanly (not found, validation,
  conflict) may show that detail directly; server/unknown failures always fall back to
  generic copy, since 5xx bodies can leak raw database error text.
- **Action:** Primary button labeled "Retry", centered beneath the body — heavier weight than
  Empty State's optional secondary button, since retrying is the single, always-available
  path forward here.
- **Scope:** For load failures: the whole screen when its primary data couldn't be fetched at
  all, or **one section** when only that section's data failed and the rest of the screen loaded
  (e.g. a Discussion's Board while its header and attendance are on screen). Secondary/action
  failures (a mutation fails while the screen already has content) use § Snackbar below, or § Form
  Error when the reader submitted a form that stays open, so one bad request doesn't blow away a screen the
  user is already looking at.
- **Section-level error:** the same layout and copy, in place of the section's content only.
  Controls that act on that section (e.g. the Board's composer) are hidden until it loads, so
  Retry is the only action in the section. Loading works the same way: a section waits with the
  spinner in its own place while the rest of the screen shows.

## 3. Empty State

Page-level "nothing here" state, used whenever a collection or section has no content —
an empty club list, a shelf with nothing on it, a club with no other members yet, and so on.
Each screen has its own illustration from the catalog in `docs/illustrations.md`, chosen by
what the screen or section lists, not by why it's empty.

| Property | Value |
|---|---|
| Illustration | The screen's illustration (`docs/illustrations.md`), drawn directly on the screen background. Full size (`component.illustration.size`, whose `mobile` and `web` values are for panes under 640 and from 640) when the state fills the screen; inline size (`component.illustration.inline-size`) when it sits inside one section |
| Heading | Title L + `feature` (italic EB Garamond, 24/30). Steps up in wide panes (`docs/typography.md` § Wide panes) |
| Body | Body M (14/20), max-width ~240px in panes under 640, 340px from 640 |
| Action (optional) | Secondary button (see `docs/buttons.md`), centered, only when there's a real next step |

The illustration sits on top, with heading, body and action centered below it; the
illustration-to-heading gap is `component.illustration.gap`. Text never overlaps the
illustration. States with no real destination simply leave out the action rather than adding
a button with nowhere useful to go.

**Exception: search with no results** is text only, with no illustration: the heading and
body, centered in the content area. It can appear and disappear as the user types, so it stays
quiet. This applies only to a search that returned nothing, not to the search screen before
typing, which has its own illustration.

---

## 4. Snackbar

Transient, non-blocking feedback for the result of an action already in flight — a save
succeeded, a mutation failed, a login attempt was rejected. Floats above existing content at
the bottom of the screen and auto-dismisses; never blocks interaction the way a modal/dialog
does. This is the standard surface for **secondary/action failures** referenced in § Error
above (a mutation fails while the screen already has content) — and for all transient
feedback across the app. The one failure it does not carry is a submitted form that stays open
(§ 7 Form Error).

| Property | Value |
|---|---|
| Position | Bottom-anchored, 24 above whatever is below it: the bottom bar, the keyboard or the safe area (`component.snackbar.margin-bottom`). Horizontal margin 16px |
| Shape | Rounded rect, 12px corner radius |
| Height | 40 for one line; grows with a second line (`component.snackbar.min-height`) |
| Duration | 4s auto-dismiss (no user action required); a message that changes while one is showing restarts the timer rather than queuing |
| Max width | Full width minus margins on phone; does not stretch on tablet/wide layouts — cap around 400px, centered |

**Anatomy:** built like a book. A solid **spine** on the leading edge, full height, holds the
icon; the tinted **cover** next to it holds the message (Caption). A 1px border in the spine's
color goes around both. Sizes are in `component.snackbar`. Web class: `.kluvs-snackbar`.

Messages wrap to a second line and truncate after that. No action slot and no close button:
dismissal is purely time-based, superseded by the next message if one arrives first.

### Variants

| | Success (default) | Danger |
|---|---|---|
| Use for | Positive/success feedback — "Club created", "Invite link copied" | Action failed with no form to show it in — "Couldn't save changes", a social sign-in that failed, mutation `AppError`/`AuthError` |
| Spine and border | `success` | `danger` |
| Cover | `success` at 22% over `background` | `danger` at 22% over `background` |
| Icon | `ic_check`, `onAccent` | `ic_error`, `onAccent` |
| Message | `content` | `content` |

Only two variants exist, with no separate "neutral/informational" case: every message either
confirms something worked or reports that it didn't.

The cover is mixed to one opaque color, never drawn see-through: a snackbar floats over
arbitrary content and has to read clearly whatever is behind it. It follows the theme (dark
cover on dark, light cover on light); never invert it.

## 5. Reading Progress (`.kluvs-progress-*`)

`ProgressBar` is the bar itself — a plain pill-shaped track with a pill-shaped fill, nothing
else. No gap or seam between the filled and unfilled portion, and no "stop indicator" dot at
the end — some UI toolkits' default progress bar draws both by default; this spec has neither.

| Property | Token | Value |
|---|---|---|
| Height | — | 4px |
| Track Color | `surface.warm-dark.card-2` | `#332B24` (dark) |
| Fill Color | `brand.primary` | Copper `#D16D30` |

`OwnProgressRow` is the composite built from it: the bar, a status label pair, and a small
`.kluvs-btn-secondary` "Update" action, used on cards and detail views.

### Web

```html
<div style="display:flex;align-items:center;gap:10px">
  <div class="kluvs-progress-track" style="flex:1">
    <div class="kluvs-progress-fill" style="width:47%"></div>
  </div>
  <button class="kluvs-btn-secondary">Update</button>
</div>
```

---

## 6. Offline Banner

Persistent, non-dismissible notice that the app cannot reach the network, so what the user is
looking at may be saved data. Unlike a Snackbar (a transient result of one action) it stays for as
long as the condition lasts and disappears on its own once the network is back. Unlike the Error
screen it never replaces content: the screen underneath keeps showing its saved data.

| Property | Value |
|---|---|
| Position | Top of the main tab shell, full width, above the tab content. Pushes content down; never overlays it |
| Fill | `wine` `#4F000C` — same on dark and light |
| Text | `onWine` `#F2EDE5`, Label family (14px IBM Plex Sans Medium), single line, centered |
| Height | 32px band (`component.bars.offline-banner-height`). The host extends the same wine fill under the status-bar inset so the band and the status bar read as one, and switches the status-bar icons to light while it shows (they are dark on the light theme, unreadable on wine) |
| Shape | Rectangle, no radius, no border, no shadow — a full-bleed band, not a floating card |
| Icon | `ic_offline`, leading, 16px (`component.bars.offline-banner-icon-size`), `onWine`, 8 before the text (`offline-banner-icon-gap`). Icon and text are centered together as one group |
| Copy | "You're offline. Showing saved data." Sentence case, no action, no dismiss |
| Motion | Slide down + fade in, 250ms, identity easing `cubic-bezier(0.2, 0.8, 0.2, 1)`; reversed on exit. With reduced motion, fade only |

**When it shows:** only when the network is unreachable (a request failed to connect or timed
out). Any HTTP response, even a 4xx or 5xx, means the network is reachable and the banner stays
hidden — server failures are the Error screen's and Snackbar's job. It clears on the next
request that gets a response, or when a background connectivity check finds the internet is back
(first after 5s, backing off to every 30s, and only while the banner is showing).

**Scope:** the main tab shell only. Full-screen flows outside it (auth, settings, invite join) do
not show it.

**Contrast:** text on wine is 13.5:1 (passes AA and AAA). The band against its neighbours is a
different matter: ~13.9:1 against the light bar, but only ~1.2:1 against the warm-dark bar,
because both are dark. On dark it therefore separates by hue, and the state is carried by the
text, never by the fill alone. Do not lighten the fill to chase a lightness ratio: a wine light
enough to reach 3:1 on dark reads as `danger` red, and offline is a state, not an error.

**iOS status bar:** the host passes `extendsUnderStatusBar: true`, so the wine fill carries up
under the status bar exactly as on Android. SwiftUI cannot set the status-bar icon style on its
own (screens hide their navigation bar, so `toolbarColorScheme` has no effect), so the host also
forces light icons while the banner shows, by overriding the root hosting controller's status bar
style. Without that, the dark icons of the light theme are unreadable on wine. The component alone
defaults to `extendsUnderStatusBar: false`, which leaves the band below the status bar.

**Accessibility:** announce as a polite live region (Android `liveRegion = Polite`; iOS
`accessibilityAddTraits(.isStaticText)` plus an announcement on appear) so screen readers say it
once when it appears, without stealing focus. The icon is decorative (no content description); the text carries the state.

**Do not:** use `danger` or copper for it; add a dismiss control (it reflects live state); show
it for server errors; stack it with a Snackbar in the same place (the Snackbar is bottom-anchored,
so they do not collide).

**Tokens:** `color.status.wine`, `color.status.on-wine`; roles `offline` / `onOffline`
(`docs/colors.md`).

**Components:** `OfflineBanner`
(`kluvs-mobile/designsystem/.../components/OfflineBanner.kt`, Android),
`OfflineBanner`
(`kluvs-mobile/iosApp/DesignSystem/Sources/DesignSystem/Components/States/OfflineBanner.swift`, iOS).

---

## 7. Form Error

Why a submitted form failed, shown in the form itself. It stays on screen until the reader acts,
so they can read it while they fix the form or try again.

- **Use for:** a submit that failed while the form stays open — a wrong password, a rate limit,
  a rejected save in a sheet.
- **Not for:** one invalid value (that field's error state, `docs/inputs.md`); a failure with no
  typed form behind it, such as a social sign-in button or a one-tap action (§ 4 Snackbar);
  autosave (`docs/inputs.md` § Autosave status).

| Property | Value |
|---|---|
| Position | Between the last field and the submit button. In a sheet or dialog with a footer, the last item above the footer |
| Look | A plain line: no box, fill or border |
| Icon | `ic_error`, `danger`, leading, aligned to the first line of text (`component.form-error.icon-size`) |
| Text | Caption, `danger`, left-aligned, wraps as far as it needs |
| Gap | `component.form-error.icon-gap` between icon and text |
| Clears | When the reader edits any field or submits again |

The copy follows the closed error vocabulary of § 2. A failure shows as this line or as a
Snackbar, never both. Screen readers announce it when it appears. Web class:
`.kluvs-form-error`.

---

## 8. Pull to Refresh

Mobile only: dragging down at the top of a screen reloads what it shows. Web has no pull to
refresh.

| Property | Value |
|---|---|
| Indicator | The Breathe·Tidal spinner (`component.pull-to-refresh.spinner-size`) centered in a circle (`component.pull-to-refresh.size`) filled with `card`, with a soft shadow. It replaces the platform's own indicator |
| Position | Top center of the content, `component.pull-to-refresh.offset` from its top edge, over the content |
| Pull | Scales and fades in with pull distance, reaching full size at the release point. The release distance is the platform's |
| Refreshing | Stays until the reload the reader started finishes; the content stays on screen underneath |

It shows only for a reload the reader pulled for, never for other loads (§ 1). A failed refresh
keeps the content and shows a Snackbar (§ 4).
