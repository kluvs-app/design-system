# Join screen

Joining a club from an invite: enter or follow the invite, see the club, join it. The preview is public, so it shows the club's size, its current read and its next discussion, but members only as initials. This doc covers **composition only**: which parts go where, on each platform and in each state. Every part's own look lives in its component doc, linked below; values live in `tokens.json`.

Mocks: `preview/screens-join.html` (mobile), `preview/screens-join-web.html` (web), `preview/screens-join-states.html` (states).

## Entry

- **Mobile:** opened from "Join a club" (code entry) or from an invite link (code filled in). A full-screen flow outside the tab shell. The top bar has the back arrow and the Eyebrow "Join a Club", nothing else (`docs/navigation.md` § Detail screens).
- **Web:** reached only from an invite link (`/join/:token`), on the public site with its header and footer. There is no code entry on web.

## Mobile, top to bottom

### Phase 1: entering a code

1. **Invite code** field (`docs/inputs.md`), placeholder "Paste a link or code", helper text "Your invite link works too. We'll show you the club before you join."
2. **Join**, Primary, pinned to the bottom, disabled until a preview has loaded.

There is no Preview button. As soon as the field holds a valid code, or a link a code can be taken from, the preview loads. A string that can't be a code gets an inline field error, "That doesn't look like an invite code.", without a request. Opened from a link, this phase is skipped.

### Phase 2: the invitation

1. **Code line:** `ic_link` (`screen.join.code-icon`), the code shortened in the middle in Mono, and a text button "Change" that goes back to phase 1 with the field filled in. Left out when the screen was opened from a link.
2. **The invitation**, centered horizontally, and as a group centered vertically in the space between the code line and Join:
   - Eyebrow "You're invited to", in `contentMuted`.
   - The club's name, Headline M, centered, wrapping as needed.
   - **Member row:** Avatar Stack in fill mode (`docs/avatars.md` § Fill mode) across the content width. Initials only.
   - **Count line**, Caption: "N members" ("1 member"), then " · since YYYY" from the club's founding date, else from its creation date, else nothing.
   - **Now reading:** a Standard Card (`docs/cards.md`) with a Book Cover `md` (`docs/book-cover.md`) on the left and, on the right: Eyebrow "Now reading", the book's title in Title M `feature`, the author in Caption, then a divider and the next discussion: `ic_schedule`, the date and time in Label, and under it "Next discussion · in N days" in Caption. Within a day the date reads "Today at …" / "Tomorrow at …" and the hint is just "Next discussion". No Corner on the cover: the viewer hasn't read it with Kluvs yet.
3. **Join**, Primary, pinned to the bottom, full width. The label is always "Join".

Gutters are `spacing.5`. Inside the invitation: name to member row `spacing.6`, member row to count line `spacing.3`, count line to the card `spacing.8`.

## Web

- One card on the page, centered both ways (`screen.join.web-card`): the same parts as mobile, in the same order, with the club's name in Headline L. The current read sits under a divider inside the card, not in a card of its own, with a Book Cover `sm`; the next discussion is one line under the author.
- **Signed out:** under the read, the social sign-in buttons (`docs/buttons.md` § Social / OAuth), then Fine print "Sign in and you'll join {club} right away." Signing in comes back to the page and joins. No copper on the page besides the brand mark.
- **Signed in:** one Primary "Join" in place of the sign-in buttons. It takes focus when the preview loads, so Enter joins. The header shows "Open Kluvs", as on the marketing pages.
- **Leaving without joining:** a grey Text button "Not now" closes the card, under the fine print when signed out and under Join when signed in. It goes to `/`, which is Login when signed out and Me when signed in. Browser back can't be the way out: from a chat or email it leaves Kluvs, and after signing in it walks back through the provider's pages.
- Below 600 wide the card drops its border and background and fills the width with `spacing.6` side padding.

## States

- **Loading:** the spinner, centered in the space the invitation will fill (`docs/states.md` § 1). In phase 1 the field stays above it, disabled; from a link only the top bar and the disabled Join show. On web, the spinner is centered on the page.
- **No current read:** the card holds one centered line, "Between books" in Title M `feature`, and "They're picking what to read next." in Caption. No cover, no next discussion.
- **No upcoming discussion:** the divider and the discussion line are left out. Nothing replaces them.
- **No author:** the author line is left out.
- **One member:** one avatar, "1 member". No special copy.
- **Invite doesn't work** (wrong, expired or used up; the server doesn't say which): a full-screen state (`docs/states.md` § 3) with the `invite-invalid` illustration (`docs/illustrations.md`) at the full size, "This invite doesn't open." and "It may have expired or been used up. Ask the club for a fresh link." Mobile shows a Secondary "Try another code" that goes back to phase 1 with the field cleared, and no Join. On web it's a Secondary "Go to Kluvs", which goes to `/` like "Not now".
- **Couldn't load (connection):** a section error in place of the invitation (`docs/states.md` § 2), `connection-error` at the inline size, "Can't reach the club." / "Check your connection and try again.", and Retry. The code line and the disabled Join stay.
- **Joining:** Join shows "Joining…" and is disabled; "Change" is hidden. On success the club opens with the snackbar "Welcome to {club}" (`docs/states.md` § 4).
- **Joining fails**, for any reason including already being a member: the screen stays, Join comes back, and an error snackbar says why (`docs/states.md` § 4), e.g. "You're already in {club}." Same on web.
