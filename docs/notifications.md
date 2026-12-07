# Push Notifications

The wording of Kluvs push notifications. A push is built by the server and shown by the phone's OS as it is: plain text only, no rich text, no formatting, no client-side changes. So the copy is the whole design.

Voice follows `README.md`: plain, short, second person, no exclamation marks, no emoji.

## Anatomy

- **Title:** always the club's name, so a push says at a glance which club it is about.
- **Body:** one short sentence. The type decides the wording (below).
- **Tap:** opens the related screen: the discussion, or the club's members for `member_joined`.

## Wording

| Type | Title | Body |
|---|---|---|
| `discussion_reminder_24h` | {Club name} | {Discussion title} starts in a day. |
| `discussion_reminder_1h` | {Club name} | {Discussion title} starts in an hour. |
| `new_discussion` | {Club name} | New discussion scheduled: {Discussion title} |
| `session_started` | {Club name} | Now reading: {Book title} |
| `member_joined` | {Club name} | {Member name} joined the club. |

### Fallbacks

A missing value never leaves a gap or a placeholder in the text.

| Type | When | Body |
|---|---|---|
| `member_joined` | The member has no name | A new member joined the club. |
| `session_started` | The book has no title | A new session has started. |

## No times or calendar words

A push never states a time or a calendar word ("at 7:00 PM", "tomorrow", "tonight"). The server doesn't know each person's time zone, and the 24-hour reminder covers discussions 23 to 24 hours away, so "tomorrow" can be wrong (a reminder sent at 00:30 can be for a discussion at 23:45 the same day). Relative phrasing ("in a day", "in an hour") is always right. The discussion screen shows the time in the reader's own time zone after the tap.

## Who receives each type

| Type | Recipients |
|---|---|
| `discussion_reminder_24h`, `discussion_reminder_1h` | Club members whose attendance answer isn't "no" |
| `new_discussion`, `session_started` | All club members except whoever created it |
| `member_joined` | The club's owners and admins only |

## Android channel

All pushes use one channel, `kluvs_default`. Its name appears in the system's notification settings, so it is copy too: **Book club activity**.
