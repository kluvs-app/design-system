# Attendance

Who's coming to a discussion: the member's own answer (Yes / Maybe / No) and everyone else's. Members who never answered have no entry anywhere.

## 1. Attendance card

Used in panes under 720 (`docs/layout.md` § Inside a pane). A Standard card (`docs/cards.md`) with two rows split by a `divider` rule.

| Row | Content |
|---|---|
| 1 · My answer | "Are you going?" (Label) and the RSVP control (`AttendanceControl`, `docs/buttons.md`), trailing. No segment active means not answered |
| 2 · Everyone | Avatar Stack (`docs/avatars.md`), with the member first when they've answered, then a count in Caption: "**5 going** · 2 maybe" (the going count in medium `labelVariant`; zero counts are left out). Trailing chevron. The whole row opens the roster |

**Nobody answered yet:** row 2 is a muted italic Caption, "Be the first to answer.", with no chevron. On a past discussion nobody answered, the same Caption reads "Nobody answered." instead, since no one can answer any more.

**Past discussion:** row 1 turns read-only: "You said you'd go" with a status chip ("Yes" / "Maybe" / "No", tinted like the matching RSVP segment), or "You didn't answer" with no chip. Row 2's count reads "5 said yes · 2 maybe", since attendance records answers, not who actually came.

## 2. Roster

The full list, grouped. The same content at every width: a **bottom sheet in windows under 600, a dialog from 600** (`docs/modal.md`). It scrolls inside itself and has no actions; it closes with the × or by dragging the sheet down.

- **Title:** "Attendance · N" (Eyebrow), where N is everyone who answered.
- **Groups:** Going, Maybe, Not going, each an Eyebrow with its count ("Going · 5"). Empty groups are left out.
- **Rows:** the Member Row (`docs/members.md`) without the role eyebrow: avatar `lg`, name, handle. The member comes first in their group, marked "(you)"; the rest sort by name.

## 3. Attendance column

In panes from 720, attendance moves to the narrow column beside the Board, replacing the card, and sticks to the top while the page scrolls.

- **Header:** "Attendance" (Eyebrow) with the number who answered in italic Title S.
- **My answer:** the same row 1 as the card, on its own card.
- **Up to 7 answers** (`component.attendance.list-all-max`): everyone is listed, grouped as in the roster.
- **More than 7:** a tally line in Caption ("**22 going** · 6 maybe · 3 not going"), the first 6 people (`component.attendance.list-shown`: the member first, then Going, then Maybe), and a last row with "+ N more" (Caption) and "See all ›" (Label, `labelVariant`), which opens the roster.

The limit keeps the column the same height in a 50-member club as in an 8-member one.
