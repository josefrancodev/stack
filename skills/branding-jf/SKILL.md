---
name: branding-jf
description: "Applies the JF (José Franco) brand and design system: the monochrome grey ramp and its colour tokens, IBM Plex typography, spacing, shape, themes, layout, motion and components used on josefranco.dev and every subdomain. Use whenever building, styling, restyling or reviewing any page, component, chart, email, image or other visual for a josefranco.dev site or for José Franco's personal brand, when choosing a colour, font, size, radius or spacing there, or when asked to make something look consistent with those sites, even if the user never says brand or design system."
---

# JF brand

Every josefranco.dev site must look like the same hand made it. This skill holds the brand's rules and tokens, taken from the JF design system (the package `@josefrancodev/design`, shown at <https://tools.josefranco.dev/design-system>). The design system is the source of truth: if it disagrees with this skill, it wins.

## The look in one paragraph

Monochrome. Every colour is a pure grey from one ramp of fifteen, and there is no accent colour. Emphasis comes from inversion: a dark block on a light page, or the reverse. Type is IBM Plex. Corners are square, apart from a 4px radius on controls. Every screen works in a light and a dark theme. The result is quiet, flat and precise: no gradients, no shadows, no decoration.

## Principles

- **Monochrome.** Red, green and blue are equal in every colour. Nothing is tinted, not links, not errors, not charts.
- **Tokens, not values.** Styles read custom properties such as `--ink` or `--space-3`. No stylesheet hard-codes a colour, size or font.
- **Both themes, always.** Use the semantic tokens and both themes work. Check both before finishing.
- **Accessible by default.** Text meets AA contrast, focus is always visible, and meaning never depends on colour.

## How to apply it

1. **Angular project:** install `@josefrancodev/design`, load its styles, and build from its `jf-` components before writing any new one. See [references/components.md](references/components.md).
2. **Any other project:** copy [assets/tokens.css](assets/tokens.css) and [assets/base.css](assets/base.css) into the project's shared styles, load them in that order, and serve the fonts. Then write styles that use only the tokens.
3. **A project that already has the tokens:** use them as they are. Don't add a second copy.

## Colour

Use the semantic tokens below. Never use a `--ramp-*` step or a hex value in a component.

| Token | For | Light | Dark |
| :--- | :--- | :--- | :--- |
| `--surface` | The page | `#f8f8f8` | `#000000` |
| `--surface-raised` | Panels, code blocks, cards | `#ffffff` | `#111111` |
| `--surface-inverse` | The one emphasised block | `#141414` | `#ededed` |
| `--ink` | Body text and headings | `#141414` | `#ededed` |
| `--ink-strong` | Display type, the logo, primary buttons | `#000000` | `#ffffff` |
| `--ink-muted` | Secondary text, captions, navigation | `#666666` | `#9a9a9a` |
| `--ink-inverse` | Text on an inverted block | `#ffffff` | `#0a0a0a` |
| `--ink-disabled` | Disabled controls only | `#9a9a9a` | `#666666` |
| `--border-interactive` | The edge of every control | `#767676` | `#767676` |
| `--hairline`, `--rule`, `--edge-subtle` | Decorative lines only | `#ededed`, `#dcdcdc`, `#dcdcdc` | `#262626`, `#3d3d3d`, `#262626` |
| `--focus` | The focus ring | `#000000` | `#ffffff` |

- **Emphasis is inversion.** Put `--ink-inverse` on `--surface-inverse`, at most once per viewport. A primary button is the small version of this: `--ink-inverse` on `--ink-strong`.
- **State has no colour.** An error, warning or success is shown by a glyph and words, in `--ink`. There is no red or green.
- **Links are underlined**, in the colour of the text around them.
- **Decorative lines are too faint to find.** Any edge a person needs to see, such as an input's, uses `--border-interactive`.

The full ramp, contrast figures and the rules for charts are in [references/colour.md](references/colour.md).

## Type

- **Families:** IBM Plex Sans (`--font-sans`) for the interface, IBM Plex Mono (`--font-mono`) for code, data and tool output. IBM Plex Serif (`--font-serif`) is reserved for long-form prose.
- **Weights:** 400, 500 and 600 only. Never 300 or 700.
- **Scale:** body is 15px and an `h1` is 24px. Read sizes from `--size-*`, with the matching `--lh-*` and `--tracking-*`.
- **Uppercase** appears only in navigation links and small group labels, with wide tracking. Everything else is sentence case.
- **Line length:** hold running text to `--measure` (68ch).

The full scale is in [references/typography.md](references/typography.md).

## Space and shape

- **Spacing** is a scale on a 4px base: `--space-1` to `--space-10` are 4, 8, 16, 24, 32, 48, 64, 96, 128 and 192px. Use a step, never a raw value. If the wanted value isn't on the scale, take the nearest step.
- **Radius:** none. Inputs, buttons and code blocks take `--radius-sm` (4px). Avatars and pill tags take `--radius-full`. Cards and panels stay square.
- **Borders:** 1px for control edges and lines.
- **Focus ring:** 2px solid `--focus`, offset 2px. Never remove it or swap it for a shadow.
- **Controls** are `--control-height` tall: 36px, and 44px at 768px wide and below.
- **No shadows and no gradients.** A raised surface is marked by its colour and, where needed, a 1px `--edge-subtle` line.

## Themes

`<html data-theme="light">` or `data-theme="dark"` picks the theme. Without the attribute, the system preference decides. The choice is shared by every site through a cookie named `preferredTheme` on the `josefranco.dev` domain, and must be applied before first paint. The details are in [references/layout.md](references/layout.md).

## Layout and motion

The sites share one frame: a fixed 400px column on the left with the logo, navigation and theme toggle, which becomes a sticky top bar at 768px and below. Motion is short, runs only on `transform` and `opacity`, and never plays for people who prefer reduced motion. Measurements and rules are in [references/layout.md](references/layout.md).

## Workflow

- [ ] 1. Find how the project gets the brand: the package, a copy of the tokens, or nothing yet. Set it up as described above if needed.
- [ ] 2. Look for an existing component or pattern that already does the job, and reuse it.
- [ ] 3. Write styles with tokens only.
- [ ] 4. Search what was written for hex values, `rgb(`, named colours, raw pixel font sizes, `box-shadow`, gradients and weights other than 400, 500 and 600. Replace each with a token, or remove it.
- [ ] 5. Check the result in both themes and at a narrow width.

## Gotchas

- **"Make it pop" doesn't mean colour.** Reach for inversion, size, weight 600 or space. If a request truly can't be met in monochrome, say so instead of adding a hue.
- **Third-party defaults bring colour in.** Chart libraries, syntax highlighters, form validation and link styles all ship with hues. Override them with tokens.
- **Data categories need another signal.** Tell series apart by tone, pattern, line style and direct labels. See [references/colour.md](references/colour.md).
- **`--ink-subtle` is for old code.** In the light theme it fails contrast, so it is an alias of `--ink-muted`. Use `--ink-muted` in new work.
- **`josefranco.dev` itself uses older names**, such as `--background-color` and `--text-color`, with slightly different values. When working there, follow its existing names. For anything new, use the names here.
- **The logo is never redrawn.** Use the mark from the design system, in `--ink-strong`. Where it isn't available, set "JF" in Plex Mono at weight 600.
- **Icons come from a closed set of twelve.** Don't add an icon library. See [references/components.md](references/components.md).

## More detail

- Read [references/colour.md](references/colour.md) for the ramp, contrast figures, and colour in charts and data.
- Read [references/typography.md](references/typography.md) for the full type scale and how to load the fonts.
- Read [references/layout.md](references/layout.md) for the shell, breakpoints, themes and motion.
- Read [references/components.md](references/components.md) for the components, buttons, messages, icons and the logo.
