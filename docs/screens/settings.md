# Settings screen

Where a member manages their profile, notifications, theme and account, and signs out. Settings is a short index: one row or control per area, and anything longer moves to its own page or opens in a sheet. This doc covers **composition only**: which parts go where, on each page and in each state. Every part's own look lives in its component doc, linked below; values live in `tokens.json`.

The same on every platform; the window's width decides the layout (`docs/layout.md`).

Mocks: `preview/screens-settings-adaptive.html` (every width), `preview/screens-settings.html`, and `preview/screens-edit-profile.html` for Edit Profile.

## Entry and navigation

- Opened from Me's overflow menu and, in windows from 600, from the Settings item in the rail or sidebar. Settings and its pages stay inside the app's shell; what the navigation shows as selected, and when the list has a back arrow, is in `docs/navigation.md` § 5.
- Each page's top bar has the back arrow (unless the list is beside it) and an Eyebrow naming the page ("Settings", "Edit Profile", "Account", "Notifications") (`docs/navigation.md` § 1). Edit Profile adds its Save action; the others have nothing else.
- Every list on these pages is a Settings List (`docs/settings-list.md`); its trailing marks say where each row goes.

## Layout by window width

- **Under 840:** the list fills the window. A page opens over it, with back.
- **From 840:** the list (`screen.settings.list-pane`) and the chosen page side by side. Edit Profile, the first row, is open on arrival. The open row is marked (`docs/settings-list.md` § States).
- Rows that open a sheet, a dialog or the browser do the same at every width.
- Both panes cap their rows at `screen.settings.content-max`.

## Settings, top to bottom

1. **Profile row**, a group of its own with no heading: the member's own avatar, `lg` (`docs/avatars.md`; their photo, else the own-user color), the member's name in Title M, their handle in Caption, the value "Edit" and a chevron. Opens the Edit Profile page.
2. **Account:** one row with the account's email as the label and, as the caption, the sign-in methods it has, in the fixed order below ("Email, Google, Discord and Apple"; "Google"). Opens the Account page.
3. **Notifications:** one row, "Push notifications", with a value summarizing the Notifications page and a chevron. The value is "All on", "N on", "Off", or "Off in phone settings" when the system blocks Kluvs.
4. **Appearance:** one row, "Theme", with a Segmented Control (`docs/buttons.md`): Dark / System / Light, System in the middle between the two fixed choices. The change applies at once.
5. **About:** "Help & FAQ" (opens the FAQ in the browser) and "Credits" (opens the Credits sheet).
6. **Legal:** "Privacy Policy", "Terms of Use" and "Data Deletion", all opening in the browser. Data Deletion has the caption "How we delete your data, and how to ask", so it doesn't read as a second Delete Account.
7. **Sign Out**, an Outlined button (`docs/buttons.md`) with `ic_sign_out`, full width, `spacing.8` below the last group.
8. **Version:** "Version: x.y.z" in the Mono family, `contentMuted`, right-aligned, `spacing.4` under Sign Out. Not italic.

Gutters are `spacing.5`.

## Edit Profile page

Everything on the member's card that they can change, with the card itself on top. Values are in
`screen.edit-profile`.

1. **Preview:** the member's own Member Card (`docs/member-card.md`) in the landscape shape, across the
   content width. It leaves room for the fields, and shows the whole plate. It **stays on top** while
   the rest scrolls under it, with a hairline below, and shows every change at once, before saving.
2. **Photo:** the current photo, or the same initials as on the card, with an Outlined button "Change
   Photo" beside it. Opens the system's photo picker.
3. **Name** and **Handle** fields (`docs/inputs.md`; the handle with its "@" prefix and the helper "How
   people find and mention you.").
4. **Plate:** the Eyebrow "Plate" with the chosen plate's name in Caption at the end of the row, over a
   carousel of plates, edge to edge.
   - **The plate in the middle is the chosen one.** Swiping always settles on a plate; tapping one at
     the side brings it to the middle. The others are dimmed.
   - It opens on the member's current plate.
   - An exclusive plate appears only for the members who have it. Nobody else sees a locked one.

New ways to customize the card go here as more sections, below these.

**In wider panes** (`docs/layout.md` § Inside a pane):

- **From 480:** the plates are a wrapping grid with all of them in view, none dimmed; the chosen one keeps its ring. Tapping one chooses it.
- **From 720:** two columns, up to `screen.edit-profile.content-max`: the preview on the left, staying put, and the photo, fields and plates on the right.
- The preview never grows past the Member Card's own size; it's centered when there's room left.

**Saving:** one "Save" for the whole page, a Text button in `accent` at the end of the top bar. Nothing is
stored, and nobody else sees a change, until then.

- Disabled until something differs from the saved profile, and while the name or handle is empty.
- While saving it reads "Saving…". Success returns to Settings (from 840, the page just stays open) with the snackbar "Profile updated"
  (`docs/states.md` § 4).
- A handle that's taken or not valid is an error on its field. Any other failure keeps the page open with
  a Form Error (`docs/states.md` § 7).
- **Leaving with unsaved changes** asks first, in a dialog: "Discard changes?" / "Your profile will stay as
  it was." Cancel and "Discard" in `danger`. With nothing changed, it just goes back. Leaving includes
  choosing another row or another place in the navigation. Resizing or folding isn't leaving: it never asks.

**With the keyboard open,** the preview stays and the field being edited scrolls into view under it. When
both don't fit (small phones, large text), the preview scrolls away with the page.

**Accessibility:** the plates are a single choice, each announced by name. The preview is one element,
described like the Discord image.

## Notifications page

Two groups, each row a Switch (`docs/switch.md`) with a caption saying what it covers. The wording matches who receives each push (`docs/notifications.md`).

| Group | Label | Caption | Push types |
|---|---|---|---|
| Discussions | Reminders | A day and an hour before discussions you're going to | `discussion_reminder_24h`, `discussion_reminder_1h` |
| Discussions | New discussions | When one is scheduled in your clubs | `new_discussion` |
| Clubs | New book | When a club starts reading its next book | `session_started` |
| Clubs | New members | When someone joins a club you run | `member_joined` |

- **New members** is shown only to members who own or run at least one club; nobody else receives it.
- The Clubs group has the note "These apply to every club you're in."
- **On web,** a line on top says where these go: "These go to your phone." (Body M, secondary text). The switches belong to the account, so they work the same there. The notices below are for the apps only.
- **Blocked by the system** (permission denied, or the channel turned off): the Settings Notice (`docs/settings-list.md` § Notice) sits on top, "Notifications are off for Kluvs" / "Turn them on in your phone's settings to get any of these." with "Open Phone Settings". The switches go disabled and keep their values.
- **Not asked yet** (first run on Android 13+, not determined on iOS): the same notice, "Notifications aren't on yet" / "Allow them to get any of these." with "Turn On", which asks for the permission.

## Account page

1. **Sign-in methods** group: always all four rows, in this order, each with its mark as the leading icon (`ic_email`, then the brand marks from `assets/brands/`):

   | Method | Linked: caption | Linked: action | Not linked: caption | Not linked: action |
   |---|---|---|---|---|
   | Email | The address | None | "Add a password to sign in with your email" | "Add" (opens the password sheet, titled "Add Password") |
   | Google | The Google address | "Unlink" | "Not linked" | "Link" |
   | Discord | The Discord handle | "Unlink" | "Also connects you to the Kluvs bot" | "Link" |
   | Apple | The Apple address (a private relay address as is) | "Unlink" | "Not linked" | "Link" |

   "Link" and "Add" are Outlined pills; "Unlink" is a grey Text button and confirms first. **The last linked method has no Unlink**, so nobody locks themselves out. The group's note reads "Sign in with any of these. The last one can't be unlinked."
2. **Change Password**, a group of its own with no heading, only when the account has a password. Opens the Change Password sheet.
3. **Delete Account**, a Text button in `danger`, centered at the bottom of the page, apart from everything else. Opens the Delete Account dialog.

## Sheets and dialogs

All follow `docs/modal.md`: forms are bottom sheets in windows under 600 and dialogs from 600; confirmations are always dialogs; titles are neutral.

- **Change Password / Add Password** (sheet): New password and Confirm password fields. Footer: Cancel and Update. A failed update keeps the sheet open with a Form Error (`docs/states.md` § 7). Success closes the sheet with the snackbar "Password updated" (`docs/states.md` § 4).
- **Credits** (sheet): unchanged.
- **Sign Out** (dialog): "Are you sure you want to sign out?", Cancel and "Sign Out" in `accent`. Signing out isn't destructive.
- **Delete Account** (dialog): "This will permanently delete your account. This action is immediate and cannot be undone. If you're the sole admin of a club, ownership will automatically transfer to another member — or the club will be deleted if you're its only member." Cancel and "Delete Account" in `danger`.
- **Unlink** (dialog): "Unlink {Provider}?" / "You won't be able to sign in with {Provider} any more." For Discord it adds "The Kluvs bot won't know you either." Cancel and "Unlink" in `danger`.

## Sign Out lives here only

Sign Out is on Settings and nowhere else: not in Me's overflow menu, and not in the sidebar.
