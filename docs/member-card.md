# Member Card (`.kluvs-member-card`)

A member's profile: a woodcut scene they chose (their **plate**), with a label pasted on it that says
who they are and what they're reading. Values are in `component.member-card` in `tokens.json`. The
plates, and the rules for drawing them, are in `docs/illustrations.md` § Member Card plates.

It is its own component, not a dialog: `docs/modal.md` doesn't apply to it.

## 1. Two shapes

| Shape | Where | Plate |
|---|---|---|
| **Portrait** | In the app, over the screen the reader is on | A full-height slice from the drawing's right edge, the same slice for every plate |
| **Landscape** | As an image, in Discord; as the preview in Edit Profile | The whole drawing |

Everything on the label is the same in both, in the same place.

## 2. The label

Pinned to the card's bottom left. It grows upward with its content. In portrait it spans the card; in
landscape the name sets its width, between a minimum and a maximum.

1. **Photo**, breaking out of the label's top edge, with a ring in the label's color. Without a photo,
   the member's initials on their own hue.
2. **Name** in Title L, beside the photo, with the **handle** in Caption under it. One line each, then
   an ellipsis.
3. **Now reading**, under a hairline: the book's cover (`sm`), the Eyebrow "Now reading", the title in
   Title M + feature, and the author in Caption. Title and author take up to two lines each, then an
   ellipsis.
4. **The mark**, in copper, in the bottom-right corner of every card, with or without a book. The last
   line of text stays clear of it.

Nothing else goes on it: no role, no join date, no counts, no likes.

- **Nothing being read:** leave out the whole section and its hairline. No placeholder copy.
- **No cover image:** the no-cover woodcut (`docs/book-cover.md`), in its dark version. The cover never
  gets the Corner here.

## 3. Colors

The card is warm-dark on every surface, so it looks the same on a light screen, on a dark one and in
Discord. Use the dark values for everything in it, including the avatar hues, the no-cover image and
the cover's border.

A member's own card looks the same to them as to everyone else. The own-user copper
(`docs/avatars.md`) isn't used on it.

## 4. In the app

- **Opens from** a member's row in the club's members list (`docs/members.md`). The whole row is the
  tap target, except its overflow menu.
- **Over the screen,** centered on the modal backdrop (`color.overlay`). The screen behind stays where
  it was.
- **A hairline border** separates it from the dimmed screen.
- **Closes with** the close button, a tap outside the card, the system's back gesture or Escape. A tap
  on the card itself does nothing.
- **Close button:** the icon on a solid disc, so it reads on any plate, in the top-right corner.
- **Motion:** the backdrop fades in while the card grows slightly into place. No growth under reduced
  motion.
- **Small screens:** when the screen can't fit the card and its margin, scale the whole card down
  together. Don't reflow it.
- **Loading the plate:** show the card at once, on its own background color, and fade the plate in.

**Accessibility:** it is announced as a dialog named after the member. Focus moves to the close button
and returns to the row on closing. The plate is decorative; the mark is too.

## 5. In Discord

- **`/profile`** posts the member's own card in the channel, as an image.
- **Export** at `component.member-card.landscape.export-scale`, as a PNG with transparent corners. No
  border and no close button.
- **Alt text:** "[Name]'s member card. Now reading [Title] by [Author]." Without a book, only the first
  sentence.

## 6. Choosing a plate

A member changes their plate in Settings, on the Edit Profile page (`docs/screens/settings.md`), which
shows their card as they edit. The card itself has no edit action. New
members start with the default plate.

## Web snippet

```html
<div class="kluvs-member-card kluvs-member-card--portrait" role="dialog" aria-label="Simone">
  <svg class="kluvs-member-card__plate" viewBox="552 0 618 850" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
    <image href="assets/illustrations/plate-book-tree.png" width="1170" height="850"/>
  </svg>
  <button class="kluvs-member-card__close" aria-label="Close"><span><!-- ic_close, 18px --></span></button>
  <div class="kluvs-member-card__label">
    <div class="kluvs-member-card__id">
      <img class="kluvs-member-card__photo" src="…" alt=""/>
      <div class="kluvs-member-card__names">
        <div class="kluvs-member-card__name">Simone</div>
        <div class="kluvs-member-card__handle">@simone</div>
      </div>
    </div>
    <div class="kluvs-member-card__now">
      <div class="kluvs-book-cover kluvs-book-cover--sm"><img src="…" alt=""/></div>
      <div>
        <span class="kluvs-eyebrow">Now reading</span>
        <div class="kluvs-member-card__title">Don Quixote</div>
        <div class="kluvs-member-card__author">Miguel de Cervantes</div>
      </div>
    </div>
    <img class="kluvs-member-card__mark" src="assets/kluvs-mark.svg" alt=""/>
  </div>
</div>
```

For landscape, use `kluvs-member-card--landscape` and `viewBox="0 0 1170 850"`, without the button.
