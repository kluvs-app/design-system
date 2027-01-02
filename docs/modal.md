# Kluvs Modal — Developer Guide

Every dialog in Kluvs — edit forms, confirmations, destructive actions — shares the same three-zone shell. The shell is purely presentational; it carries no state and imposes no behavioral contract.

## Anatomy

```
┌─────────────────────────────────────────┐  ← radius.modal (16px)
│  EYEBROW LABEL                    [×]   │  ← Header  (px-6 pt-5 pb-5)  border-bottom
├─────────────────────────────────────────┤
│  {form fields / body content}           │
│                                         │  ← Body    (px-6 pt-6 pb-6)
│  ┌ DANGER ZONE ─────────────────────┐   │
│  │ [Delete club]                    │   │  ← Danger zone box — OPTIONAL, bottom of body
│  └──────────────────────────────────┘   │
├─────────────────────────────────────────┤
│  Cancel                      [Action]   │  ← Footer  (px-6 py-4)    border-top
└─────────────────────────────────────────┘
```

---

## Container

| Property     | Token                                               | Value     |
|---|---|---|
| Background   | `surface.warm-dark.bar` → `--kluvs-warm-dark-bar`      | `#1A140F` |
| Border       | `surface.warm-dark.card-2` → `--kluvs-warm-dark-card-2` | `1px solid #332B24` |
| Corner radius | `radius.modal` → `--kluvs-radius-modal`                | `16px` |
| Max width    | `component.modal.container.max-width`                    | `384px` |
| Overflow     | —                                                        | `hidden` (clips children to border-radius) |
| Backdrop     | `color.overlay.dark` → `--kluvs-overlay-dark`           | `rgba(0,0,0,0.70)` |
| Backdrop (light surface) | `color.overlay.light` → `--kluvs-overlay-light` | `rgba(0,0,0,0.50)` |

---

## Header

The header identifies the modal type via an **eyebrow label** — not a heading element. The eyebrow label is the `aria-labelledby` target.

| Property        | Token                                                          | Value |
|---|---|---|
| Font family     | `typography.font-family.sans`                                  | IBM Plex Sans |
| Font size       | `typography.family.eyebrow.value` → `--kluvs-eyebrow-size`      | `11px` |
| Font weight     | `typography.family.eyebrow.weight`                             | `500` |
| Letter spacing  | `typography.family.eyebrow.tracking` → `--kluvs-eyebrow-tracking` | `0.14em` |
| Text transform  | `typography.family.eyebrow.transform`                          | `uppercase` |
| CSS class       | `.kluvs-eyebrow`                                               | — |
| Padding         | —                                                              | `px-6 pt-5 pb-5` |
| Border bottom   | `color.dark-web.divider`                                       | `1px solid` |

The header uses the standard **Eyebrow** family (11px / 0.14em / uppercase) — the same shape as every other section label in the app.

### Label color

The label is always **neutral**: the `contentMuted`-grey secondary text color (`color.dark-web.content-secondary` on dark, `color.foreground-light.secondary` on light), the same as every other eyebrow. This applies to every sheet and dialog: forms, info, read-only lists and destructive confirmations alike.

Intent lives in the **action button**, not the title: a form's Primary is copper; a destructive confirmation's action is danger red. The title only names the modal, so it never competes with the one accent in view.

The × close button uses the same neutral color.

---

## Body

Free-form content zone. Padding: `px-6 pt-6 pb-6`. Stack children with `gap: 20px`.

### Field labels within the body

Labels for form fields inside the body use the Eyebrow style but in secondary text color — not the accent:

```
font:            IBM Plex Sans, 11px, weight 500
letter-spacing:  0.14em
text-transform:  uppercase
color:           color.dark-web.content-secondary → --kluvs-content-dark-secondary (#B0B0B0)
```

Header and field labels share the eyebrow shape and the neutral color; the header is set apart by its position and the divider under it.

### Warning / consequence boxes

Use when an action has side-effects that require acknowledgment.

**Copper warning box** — advisory (soft action with consequences, e.g. disconnecting a service):

| Property      | Token                                                         | Value |
|---|---|---|
| Background    | `color.status.primary-subtle` → `--kluvs-primary-subtle`     | `rgba(209,109,48,0.08)` |
| Border        | `color.status.primary-border-soft` → `--kluvs-primary-border-soft` | `1px solid rgba(209,109,48,0.25)` |
| Text color    | `color.brand.primary` → `--kluvs-primary`                    | `#D16D30` |
| Corner radius | `radius.input` → `--kluvs-radius-input`                      | `8px` |
| Padding       | —                                                             | `px-4 py-3` |

**Danger warning box** — destructive (permanent consequences, e.g. what gets deleted):

| Property      | Token                                                          | Value |
|---|---|---|
| Background    | `color.status.danger-subtle` → `--kluvs-danger-subtle`        | `danger` at 8% |
| Border        | `color.status.danger-border-soft` → `--kluvs-danger-border-soft` | 1px solid, `danger` at 20% |
| Label color   | `color.status.danger` → `--kluvs-danger`                      | `danger` |
| Content color | `color.dark-web.content-secondary`                             | `#B0B0B0` |
| Corner radius | `radius.input` → `--kluvs-radius-input`                       | `8px` |
| Padding       | —                                                              | `px-4 py-3` |

---

## Danger zone box (`DangerZoneBox`, optional)

When an edit modal contains a secondary destructive action (e.g. "Delete club" inside Edit Club), place a danger zone box at the **bottom of the body** — not between body and footer. It sits inside the body's content flow, clearly separated from the Save/Cancel pair.

| Property      | Token                                                          | Value |
|---|---|---|
| Background    | `color.status.danger-subtle` → `--kluvs-danger-subtle`        | `danger` at 8% |
| Border        | `color.status.danger-border-soft` → `--kluvs-danger-border-soft` | 1px solid, `danger` at 20% |
| Corner radius | `radius.input` → `--kluvs-radius-input`                       | `8px` |
| Padding       | —                                                              | `px-4 py-3` |

Inside the box:
- **Eyebrow label** — "DANGER ZONE" in `color.dark-web.content-secondary` (`#B0B0B0`), Eyebrow style (11px / 0.14em / uppercase)
- **Outlined muted button** — `background: transparent`, `border: 1px solid color.dark-web.content-secondary`, `color: color.dark-web.content-secondary`, `radius.card` (12px), label "Delete club" (no ellipsis). Transitions to `color.status.danger` border and text on hover.

The box carries the danger signal; the contents stay quiet. This avoids stacking multiple layers of red on top of an already-red-tinted surface.

---

## Footer

Cancel is always on the left; primary action is always on the right. The footer is separated from its neighbor by a top divider.

| Zone              | Style |
|---|---|
| Cancel button     | Ghost text: `text-sm font-medium`, `color.dark-web.content-secondary`, hover → `content-primary` |
| Action button     | Filled: `bg-primary hover:bg-primary-hover rounded-btn px-5 py-2 text-sm font-medium text-white` |
| Destructive CTA   | Filled danger: `bg-danger hover:bg-danger-hover rounded-btn px-5 py-2 text-sm font-medium text-white` |
| Loading state     | Inline `KluvsSpinner size=14 color="#ffffff"` + ellipsis suffix (e.g. "Saving…", "Deleting…") |
| Disabled state    | `opacity-40 cursor-not-allowed` on the action button |

---

## Sheet or dialog

The window's width decides, on every platform (`docs/layout.md` § Sheets and dialogs):

| | Windows under 600 | From 600 |
|---|---|---|
| Forms, pickers and read-only lists | Bottom sheet | Centered dialog, at the container's max width |
| Hard confirmations | Centered dialog | Centered dialog |

Wherever this doc says "bottom sheet" for a form, it means this pair. A form open while the window resizes changes shape and keeps what was typed.

---

## Behavior rules

| Rule | Detail |
|---|---|
| Escape key | Closes the modal — unless `loading` is active |
| Overlay click | Not implemented — intentional. Kluvs modals require an explicit Cancel or ×. |
| Loading lock | When `loading` is true: Escape disabled, Cancel disabled, action button disabled, × disabled |
| Body scroll | Modal body does not scroll. Keep content concise; break complex flows across steps, not within a scrollable body. |
| Focus on open | First interactive field receives `autoFocus`; in confirmation-only modals, focus the action button. |
| `aria-modal` | Set `role="dialog" aria-modal="true" aria-labelledby="{header-id}"` on the container. |

---

## Platform implementation notes

### Web — `BaseModal.tsx` (React / Tailwind)

Use `position: fixed; inset: 0; z-index: 50` for the backdrop div. The modal container is `w-full max-w-sm rounded-2xl overflow-hidden`. Map design system tokens through the Tailwind CSS variable bridge (`var(--color-*)` aliases → `--kluvs-*`).

The `BaseModal` compound component should expose: `BaseModal`, `BaseModal.Header`, `BaseModal.Body`, `BaseModal.DangerZone`, and `BaseModal.Footer`. The header has no color variant; a destructive modal is signalled by its danger action button. All behavioral state (loading, Escape handler) lives in the consuming component.

### Mobile (Android + iOS)

In windows under 600, mobile uses a **platform-native pattern split** based on action weight, and the floating centered modal is reserved for hard confirmations. From 600, forms use the centered dialog too (§ Sheet or dialog).

| Modal type | Mobile pattern | Rationale |
|---|---|---|
| Edit forms (Edit Club, Add Club, Change Password…) | **Bottom sheet** | Multi-field forms benefit from vertical canvas; bottom-up swipe-to-dismiss is the native gesture. |
| Hard confirmations (Delete Club, Sign Out, Delete Member…) | **Centered dialog** | Brief, intentionally interruptive. Centered placement signals "you must decide this now." |

#### Centered dialog (confirmations) — `ConfirmationDialog`

Android: M3 `AlertDialog`. iOS: `UIAlertController` (`.alert` style) or a SwiftUI `.alert` modifier.

Apply the same token values as the web shell — the visual language (neutral eyebrow, danger tint box, Cancel/Delete button pair) should be as close as the native component allows. Confirm/cancel actions render as plain tinted text buttons (Android `AlertDialog`'s own convention), not filled buttons — a deliberate platform adaptation of the web footer spec below, not a deviation to fix.

#### Bottom sheet (edit/form flows) — `BottomSheet` / `BottomSheetFooter`

Android: M3 `ModalBottomSheet`. iOS: `UISheetPresentationController` (`.medium` / `.large` detent) or SwiftUI `.sheet`.

The three-zone anatomy still applies inside the sheet — Header with eyebrow label at the top, body content, footer with Cancel/Save. The sheet's drag handle replaces the × close button; it is 32 × 4 on every platform (`component.bottom-sheet.handle-*`, the Material drag handle). Apply `radius.modal` (16px) to the top corners. The footer is a free-form slot (not locked to the Cancel/Save pair) so a sheet with no footer at all — a single scrollable list, say — isn't forced to have one; revisit whether that flexibility is worth keeping once more real sheets actually adopt it.

Both `ConfirmationDialog` and `BottomSheet` set their container background explicitly to the warm-dark "bar" surface tier (see Container above) — distinct from the "card" tier already used by inputs/cards, so a modal doesn't visually read as just another card.

Mobile `ConfirmationDialog` width follows Material: 280 minimum, 560 maximum (`component.dialog.*`). The web modal keeps its own 384 maximum.

#### Token mapping

| DS token | Android | iOS |
|---|---|---|
| `radius.modal` (16px) | `RoundedCornerShape(topStart = 16.dp, topEnd = 16.dp)` (sheet) · `RoundedCornerShape(16.dp)` (dialog) | `.clipShape(RoundedRectangle(cornerRadius: 16))` |
| `surface.warm-dark.bar` (#1A140F) | `containerColor = Color(0xFF1A140F)` | `.presentationBackground(Color(hex: "#1A140F"))` |
| `surface.warm-dark.card-2` (#332B24) | `HorizontalDivider(color = Color(0xFF332B24))` | `Divider().overlay(Color(hex: "#332B24"))` |
| Eyebrow label | `fontSize = 11.sp`, `fontWeight = Medium`, `letterSpacing = 0.14.em`, `textTransform = Uppercase` | `.font(.custom("IBMPlexSans-Medium", size: 11)).tracking(1.54).textCase(.uppercase)` |
| `color.status.danger-subtle` | `danger.copy(alpha = 0.08f)` | `danger.opacity(0.08)` |
| `color.status.danger-border-soft` | `danger.copy(alpha = 0.20f)` | `danger.opacity(0.20)` |
| `color.status.primary-subtle` | `Color(0x14D16D30)` | `Color(hex: "#D16D30").opacity(0.08)` |
| `color.status.primary-border-soft` | `Color(0x40D16D30)` (0.25 × 255 ≈ 0x40) | `Color(hex: "#D16D30").opacity(0.25)` |

#### Applied decisions — Clubs/Books/Me action set

The generic rule above ("forms → sheet, hard confirms → dialog") applied to every edit/create/delete action across Clubs, Books, and Me. Before reaching for either, check `docs/navigation.md` §6 — some of these are cheaper as an inline or OS-native action and never need a modal at all.

| Action | Pattern | Why |
|---|---|---|
| Create/edit club | Bottom sheet | Multi-field form. |
| Delete club | Dialog, launched from a danger-zone box inside the edit sheet | Confirm-only; never its own footer button on the edit sheet. |
| Add member | Bottom sheet | Handle + role, multi-field. |
| Remove member | Dialog | Confirm-only. |
| View member detail | No modal: the Member Card (`docs/member-card.md`) | Its own component, with its own shape and rules. |
| Change member role | Bottom sheet | Single-choice picker with more than a binary outcome. |
| Create/edit discussion | Bottom sheet | Title, location, date — multi-field. |
| Delete discussion | Dialog | Confirm-only. |
| Discussion note ("My Notes") | No modal: an autosaving field on the Discussion screen (`docs/inputs.md` § Autosave status) | Long, private, edited often; a screen-level field beats opening and saving a sheet each time. |
| Write/edit a post | Bottom sheet in windows under 600; inline from 600 (`docs/posts.md` § Composer) | Short form (text + spoiler flag). Inline keeps the posts in view. |
| Delete a post | Dialog | Confirm-only. |
| See who's attending | Bottom sheet (`docs/attendance.md` § 2) | Read-only list that can get long; scrolls inside itself. |
| Start/edit reading session | Bottom sheet | Book + due date, multi-field. |
| End session | Dialog | Decisive, no fields. |
| Update reading progress | Bottom sheet (Page/Percent toggle) for precise entry, paired with the inline stepper from `docs/navigation.md` §6 for quick bumps | Two different weights of the same action. |
| Sign out | Dialog | Confirm-only. |
| Link/unlink Discord | Dialog with a copper advisory box | Short advisory + confirm, not a form. |

---

## Anti-patterns

- **Do not** use a large serif heading as the modal title — the eyebrow label is the title.
- **Do not** put a filled "Delete" button in the footer of an edit modal — use the danger zone box at the bottom of the body instead.
- **Do not** color the header label (no copper, no danger red). The action button carries the intent.
- **Do not** use `rgba(var(--color-danger-rgb) / 0.08)` — there is no `-rgb` channel token. Use `--kluvs-danger-subtle` directly.
- **Do not** hardcode `#D16D30` — always use `--kluvs-primary` or `var(--color-primary)`.
- **Do not** scroll the modal body — if content overflows, the design needs rethinking, not a scrollbar.
