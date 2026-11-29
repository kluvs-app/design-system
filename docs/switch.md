# Switch

On/off control for a setting: something that stays on or off until the user changes it again (e.g. "Contains spoilers" on a post, a notification preference). Every platform draws it to this spec instead of using the system switch, so it looks the same on Android, iOS and web.

Distinct from `TogglePill` (`docs/buttons.md`), which is an icon-only toggle placed on content (e.g. like/unlike a book). A Switch always sits in a row with a text label and controls a setting, not a piece of content.

## Anatomy

A pill-shaped track with a round thumb. The thumb sits left when off and right when on. It is the same size in both states, and neither state has an outline.

| Property | Token | Value |
|---|---|---|
| Track | `component.switch.width` × `height` | 48 × 28 |
| Thumb | `component.switch.thumb-size` | 22, same on and off |
| Thumb inset | `component.switch.thumb-inset` | 3 from the track edge, both states |
| Radius | `component.switch.radius` | pill |
| Touch target | `component.switch.touch-target` | 48. Invisible; the visible track stays 48 × 28 |

## Colors

All values are color roles from `docs/colors.md`, so the switch follows the theme on its own.

| State | Track | Thumb |
|---|---|---|
| Off | `divider` | `contentMuted` |
| On | `labelVariant` | `background` |
| Disabled off | `divider` | `disabled` |
| Disabled on | `disabled` | `divider` |

"On" swaps the surface colors instead of adding a color: a cream track with a near-black thumb on dark, and a dark-chocolate track with a cream thumb on light.

**No copper.** The accent is for the one primary action and the active state of a screen; a screen with several switches on would put several copper shapes on it. The on state is carried by the thumb's position and the high-contrast track, so it never depends on hue alone.

**Disabled applies to both states.** A disabled switch still shows its value. The part that carries the contrast (the off thumb, the on track) drops to `disabled`; the shapes don't change. The row's label and supporting text use `disabled` too.

## Row

- **Layout:** label on the left (Label family), optional supporting text under it (Caption), switch trailing and vertically centered.
- **Tapping:** the whole row toggles the switch, not only the track.
- **Takes effect:** right away in a settings list. Inside a form or sheet (e.g. the post composer), the value is saved with the form's own action.

## Motion

The thumb slides with `motion.duration.base` and `motion.easing.default`, and the track color changes over the same duration. With reduced motion, the switch changes state with no slide.

## Accessibility

- Exposed as a switch (Android `Role.Switch`, iOS toggle trait, web `role="switch"` with `aria-checked`), with the row's label as its name.
- State is announced as on/off; position and contrast carry it visually, never color alone.

## Web

```html
<label class="kluvs-switch-row">
  <span class="kluvs-switch-row__text">
    <span class="kluvs-label">Contains spoilers</span>
    <span class="kluvs-caption">Hidden until each reader taps to reveal</span>
  </span>
  <button class="kluvs-switch" role="switch" aria-checked="true"></button>
</label>
```

`.kluvs-switch` and `.kluvs-switch-row` live in `colors_and_type.css`. Add `[aria-checked="true"]` for on and `disabled` for disabled; the light theme comes from `[data-surface="light"]`.
