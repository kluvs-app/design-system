# Posts

The parts of a Board: a feed of posts from club members about one discussion. Three kinds of entry share the feed: the **Post** (something a member wrote), the **Spoiler cover** (how a post flagged as containing spoilers shows until the reader reveals it), and the **Ready entry** (the one-line notice a member adds with the "I'm ready" toggle). Entries are separated by a 1px `divider` rule, never placed in separate cards. The **Composer** is where members write posts.

## 1. Post

| Part | Rule |
|---|---|
| Avatar | `lg` (40), leading, top-aligned (`docs/avatars.md`) |
| Name | Label family, `content` |
| Sub line | Handle · time · "edited" when the post was changed after posting. Caption family (muted) |
| Body | Body M, `content`, plain text with line breaks kept |
| Overflow | Trailing "more" icon in the name row, `contentMuted`. Opens an `ActionMenu` (`docs/navigation.md`) |
| Spacing | 12 between avatar and content, 16 above and below each post (`component.post.*`) |

**Overflow menu.** Your own posts: Edit and Delete. An owner or admin sees the overflow on every post; on someone else's post it holds only Delete. Members see no overflow on other people's posts. Delete always asks for confirmation in a dialog.

**Long posts.** The body collapses after 6 lines (`component.post.clamp-lines`) with "Read more" under it, in the Label family and `labelVariant`, never copper. Tapping it expands the post in place; there is no "Read less". Posts have a hard limit of 2,000 characters (`component.post.max-length`).

**Time.** "Just now" under a minute, then "5m", "3h", "Yesterday", then the date ("Dec 4"), with the year once it's not the current year ("Dec 4, 2025").

## 2. Spoiler cover

A post its author flagged as containing spoilers. The name row stays visible so readers know who wrote it; only the body is covered.

| State | Rule |
|---|---|
| Hidden | A solid block in place of the body: `card` fill, 1px dashed `divider` border, `radius.input` (8), 14 × 16 padding. Leading eye-off icon (20, `contentMuted`), then "Contains spoilers" (Label, `labelVariant`) over "Tap to reveal" (Caption; "Click to reveal" on web). The whole block is the tap target |
| Revealed | The body shows behind a 2px `divider` rule on its left, indented 12. Above the body: an eye icon with "Spoilers" (Eyebrow, `contentMuted`) and a trailing "Hide" (Label, `labelVariant`) |

**No blur, no image, no gradient** (brand rule). Revealing applies only to the reader who tapped, and isn't remembered between visits. The cover doesn't change size with the post's length; once revealed, a long post clamps like any other.

## 3. Ready entry

The notice a member's "I'm ready" toggle adds to the Board. One per member per discussion; turning the toggle off removes it. It is deliberately lighter than a post, so it never reads as something someone wrote.

| Part | Rule |
|---|---|
| Layout | One line: avatar `md` (24), text, success check, time. 12 above and below |
| Text | "{First name} is ready for this discussion" in italic Caption, `contentMuted`, with the name in Caption medium, `labelVariant`, not italic. "You are ready…" for your own |
| Check | 16, `success` |
| Time | Fine print, `placeholder`, trailing |
| Past discussion | Past tense: "was ready" / "You were ready" |

Ready entries have no overflow menu. They aren't edited or deleted directly; the toggle controls them.

## 4. Composer

Where a member writes a post. The same parts on every platform, arranged for each.

| Part | Rule |
|---|---|
| Trigger | At the top of the Board: own avatar `md` and "Share a thought about this discussion…" in `placeholder`, on a `card` block (12 radius, 12 × 16 padding). Web adds a 1px `divider` outline on hover |
| Field | Multiline `InputField` (`docs/inputs.md`), Body M, grows with the text, with the character counter for the 2,000 limit |
| Spoiler flag | A `Switch` (`docs/switch.md`) labelled "Contains spoilers"; off by default |
| Actions | Cancel (Text button) and Post (Primary). Post is disabled while the field is empty or over the limit |

**Mobile: bottom sheet.** Tapping the trigger opens a sheet (`docs/modal.md`) titled "New Post" ("Edit Post" when editing, with "Save" in place of "Post"). The field sits on top, then the Switch row with its supporting text ("Hidden until each reader taps to reveal"), and Cancel / Post in the footer.

**Web: inline.** Clicking the trigger opens it in place, so the posts stay in view. One block with a 2px copper focus outline holds the avatar and field; under the text, a line with the shortcut hint on the left and the counter on the right; then a bar with the Switch on the left and Cancel / Post on the right. Editing a post opens the same block in place of that post.

**Keyboard (web):** ⌘ + Enter (Ctrl + Enter on Windows and Linux) posts, shown as a Fine print hint with key caps while the field has focus. Esc cancels.

**Leaving with text:** Cancel, Esc, closing the sheet, or leaving the screen with unsaved text asks first in a confirm dialog ("Discard this post?"). An empty composer closes without asking.

## 5. Feed

- Newest first. Posts and Ready entries mix in one list by time.
- A `divider` rule sits between entries, not above the first one.
- Empty, loading and error states follow `docs/states.md`.
