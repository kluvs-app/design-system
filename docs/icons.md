# Icons

Every icon a Kluvs client draws comes from this registry. Kluvs icons are Material Symbols exports, stored as SVG in `assets/icons/`. Logos that belong to other companies are brand marks, stored in `assets/brands/` (§ Brand marks). A client never draws an icon from a system set (Compose `Icons.*`, SF Symbols), an icon font or another library.

## Source

Kluvs icons are exported from Material Symbols Outlined at the weight, grade and optical size in `tokens.json` → `iconography`. Each file is one 24px glyph in Material's `0 -960 960 960` viewBox, filled with `currentColor`, so it takes the color of its context.

## Naming

- A file is named `ic_<name>.svg`, where `<name>` is what the icon means in Kluvs (`ic_club`), not the symbol it comes from (`hexagon`). Swapping an icon's glyph keeps its name, so no client code changes.
- The same name is used in this repo and in every client: the Android drawable, the iOS asset and the web file are all `ic_<name>`. Words are separated by underscores.
- One file per glyph. When a glyph carries more than one meaning, it ships once, under its main meaning, and its other uses are listed in the registry.
- An icon with a selected state ships as a pair: `ic_<name>` is the selected glyph and `ic_<name>_outlined` the unselected one.

## Fill

- An icon with a selected state (a nav item, a toggle) is outlined when unselected and filled when selected.
- Every other icon is filled.
- Exceptions: `ic_android` and `ic_iphone` are outlined (filled, the devices read as solid blocks).
- `ic_visibility` and `ic_visibility_off` are both filled. The password field shows its state by swapping the glyph, not the fill.

For many glyphs (arrows, chevrons, `check`, `close`) the outlined and filled exports are identical.

## Right-to-left

Icons marked **mirror** in the registry point in a reading direction and are flipped horizontally in right-to-left layouts. All others are never flipped.

## Registry

Columns: the Kluvs name; the Material Symbols name it is exported from; its fill; a transform applied after export, if any; and what it stands for.

### Selected-state pairs

| Name | Symbol | Fill | Transform | Used for |
|---|---|---|---|---|
| `ic_profile` | `person` | filled | | Me tab (selected), member rows |
| `ic_profile_outlined` | `person` | outlined | | Me tab (unselected) |
| `ic_club` | `hexagon` | filled | rotate 90 | Clubs tab (selected), club rows, read badge, How It Works club card |
| `ic_club_outlined` | `hexagon` | outlined | rotate 90 | Clubs tab (unselected) |
| `ic_book` | `book_2` | filled | | Books tab (selected), books read, the current read, book search results |
| `ic_book_outlined` | `book_2` | outlined | | Books tab (unselected) |
| `ic_like` | `favorite` | filled | | Liked book |
| `ic_like_outlined` | `favorite` | outlined | | Book not liked |
| `ic_shelf` | `bookmark` | filled | | Book on a shelf, "Your shelf" |
| `ic_shelf_outlined` | `bookmark` | outlined | | Book not on a shelf |
| `ic_settings` | `settings` | filled | | Settings (selected in the rail and sidebar) |
| `ic_settings_outlined` | `settings` | outlined | | Settings in the rail and sidebar (unselected) |

### Actions

| Name | Symbol | Fill | Transform | Used for |
|---|---|---|---|---|
| `ic_add` | `add` | filled | | Create (club, post) |
| `ic_edit` | `edit` | filled | | Edit an item |
| `ic_delete` | `delete` | filled | | Delete an item |
| `ic_close` | `close` | filled | | Close a sheet, dialog or banner; clear a field |
| `ic_search` | `search` | filled | | Search fields |
| `ic_more` | `more_vert` | filled | | Overflow menu |
| `ic_link` | `link` | filled | | Copy or follow a link |
| `ic_camera` | `photo_camera` | filled | | Change avatar |
| `ic_sign_out` | `logout` | filled | | Sign out |

### Navigation

| Name | Symbol | Fill | Transform | Used for |
|---|---|---|---|---|
| `ic_back` | `arrow_back` | filled | mirror | Back |
| `ic_forward` | `arrow_forward` | filled | mirror | Continue to a page |
| `ic_external_link` | `arrow_outward` | filled | mirror | Link that leaves Kluvs (store pages) |
| `ic_chevron_right` | `chevron_right` | filled | mirror | Row that opens more |
| `ic_chevron_down` | `expand_more` | filled | | Dropdown, expandable section |
| `ic_chevron_up` | `expand_less` | filled | | Back to top, collapse |

### Status

| Name | Symbol | Fill | Transform | Used for |
|---|---|---|---|---|
| `ic_check` | `check` | filled | | Done, selected option, "Copied" |
| `ic_ready` | `check_circle` | filled | | Ready on the Board |
| `ic_error` | `error` | filled | | Errors |
| `ic_warning` | `warning` | filled | | Warnings |
| `ic_info` | `info` | filled | | Inline notes |
| `ic_help` | `help` | filled | | Help, "Maybe" attendance answer |
| `ic_offline` | `wifi_off` | filled | | Offline banner (`docs/states.md`) |
| `ic_lock` | `lock` | filled | | Private (My Notes) |
| `ic_visibility` | `visibility` | filled | | Password shown, spoiler revealed |
| `ic_visibility_off` | `visibility_off` | filled | | Password hidden, spoiler covered |
| `ic_reading` | `auto_stories` | filled | | Member is reading the current book |
| `ic_reading_off` | `auto_stories_off` | filled | | Member is skipping the current book |

### Content

| Name | Symbol | Fill | Transform | Used for |
|---|---|---|---|---|
| `ic_location` | `location_on` | filled | | Discussion place |
| `ic_schedule` | `schedule` | filled | | Discussion time |
| `ic_session` | `calendar_month` | filled | | Session, the next discussion |
| `ic_discussion` | `forum` | filled | | Discussion |
| `ic_notes` | `edit_note` | filled | | Notes ("Food for Thought") |
| `ic_join` | `group_add` | filled | | Join a club |
| `ic_reading_history` | `history_edu` | filled | | Reading history |
| `ic_ai` | `auto_awesome` | filled | | AI book summaries |
| `ic_channel` | `tag` | filled | | Discord channel |
| `ic_email` | `alternate_email` | filled | | Email field |
| `ic_password` | `password` | filled | | Password field |
| `ic_theme_light` | `light_mode` | filled | | Light theme |
| `ic_theme_dark` | `dark_mode` | filled | | Dark theme |

### Platforms

| Name | Symbol | Fill | Transform | Used for |
|---|---|---|---|---|
| `ic_android` | `phone_android` | outlined | | Android download |
| `ic_iphone` | `phone_iphone` | outlined | | iPhone download |
| `ic_web` | `language` | filled | | Web app |

## Rotated icon

`ic_club` and `ic_club_outlined` are Material's `hexagon` turned 90°, so the points face up and down like the hexagons in the Kluvs mark. The rotation is recorded in the registry, so a re-export keeps it. The export script applies it to the path itself; the file has no `transform`.

## Brand marks

Logos of other companies, stored in `assets/brands/` as `brand_<name>.svg`. They are not Material Symbols and follow their owners' rules, not the fill rule above.

| Name | Colors | Used for |
|---|---|---|
| `brand_discord` | White, on the Discord-blue button | Continue with Discord; Discord links |
| `brand_google` | Google's four colors; never tinted | Continue with Google |
| `brand_apple` | White, on the black button | Continue with Apple |
| `brand_github` | `currentColor` | Site footer |
| `brand_instagram` | `currentColor` | Site footer |
| `brand_x` | `currentColor` | Site footer |
| `brand_tiktok` | `currentColor` | Site footer |

## Exporting

`scripts/export-icons.py` reads the registry above and writes every exported icon to `assets/icons/`. It downloads each symbol at the `tokens.json` → `iconography` settings, applies the fill and transform, and reports files in `assets/icons/` that the registry no longer lists. To add or change an icon, edit its registry row and run:

    python3 scripts/export-icons.py

Commit the registry change and the SVGs together. The script needs only Python 3 and network access to `fonts.gstatic.com`.
