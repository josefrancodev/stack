# Colour in detail

## The ramp

Fifteen pure neutrals. These are the only colours in the brand. Components never use them directly: they exist so that the semantic tokens have something to point at.

| Step | Value | Step | Value | Step | Value |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `--ramp-000` | `#ffffff` | `--ramp-400` | `#9a9a9a` | `--ramp-800` | `#262626` |
| `--ramp-050` | `#f8f8f8` | `--ramp-450` | `#8a8a8a` | `--ramp-900` | `#141414` |
| `--ramp-100` | `#ededed` | `--ramp-500` | `#767676` | `--ramp-925` | `#111111` |
| `--ramp-200` | `#dcdcdc` | `--ramp-600` | `#666666` | `--ramp-950` | `#0a0a0a` |
| `--ramp-300` | `#c2c2c2` | `--ramp-700` | `#3d3d3d` | `--ramp-1000` | `#000000` |

## Semantic tokens

| Token | Light | Dark | Notes |
| :--- | :--- | :--- | :--- |
| `--surface` | 050 | 1000 | The page. Dark is pure black. |
| `--surface-raised` | 000 | 925 | Lighter than the page in both themes |
| `--surface-inverse` | 900 | 100 | |
| `--ink` | 900 | 100 | Body text is never pure black or pure white |
| `--ink-strong` | 1000 | 000 | |
| `--ink-muted` | 600 | 400 | |
| `--ink-subtle` | 600 | 450 | Old code only. Use `--ink-muted`. |
| `--ink-inverse` | 000 | 950 | |
| `--ink-disabled` | 400 | 600 | |
| `--hairline` | 100 | 800 | Decorative |
| `--rule` | 200 | 700 | Decorative |
| `--edge-subtle` | 200 | 800 | The 1px edge of a raised surface. Decorative. |
| `--border-interactive` | 500 | 500 | |
| `--focus` | 1000 | 000 | |
| `--track` | 450 | 600 | The empty part of a slider track |
| `--pattern-ink` | 700 | 300 | The lines and dots of the chart patterns |

## Contrast

Text needs 4.5:1 for AA and 7:1 for AAA. Control edges and the focus ring need 3:1.

| Pair | Used for | Light | Dark |
| :--- | :--- | :--- | :--- |
| `--ink` on `--surface` | Body and headings | 17.34:1 | 17.94:1 |
| `--ink` on `--surface-raised` | Text in panels and code blocks | 18.42:1 | 16.12:1 |
| `--ink-strong` on `--surface` | Display type, the logo | 19.77:1 | 21.00:1 |
| `--ink-muted` on `--surface` | Captions, secondary text, navigation | 5.40:1 | 7.46:1 |
| `--ink-muted` on `--surface-raised` | Secondary text in panels | 5.74:1 | 6.71:1 |
| `--ink-inverse` on `--surface-inverse` | Text on an inverted block | 18.42:1 | 16.91:1 |
| `--border-interactive` on `--surface` | Control edges | 4.27:1 | 4.62:1 |
| `--border-interactive` on `--surface-raised` | Control edges in panels | 4.54:1 | 4.16:1 |
| `--track` on `--surface` | Slider tracks | 3.25:1 | 3.66:1 |

Pairs that don't pass, on purpose:

- `--ink-disabled` is 2.64:1 in light and 3.66:1 in dark. Disabled controls are exempt, and nothing else may use it.
- `--hairline`, `--rule` and `--edge-subtle` sit between 1.1:1 and 1.9:1. They decorate. They never mark an edge that a person has to find.

Any new pair must be measured before use. Don't put `--ink-muted` text on `--surface-inverse`, or text of any kind on a pattern.

## Using colour

- Pick a token by its role, not by how it looks.
- Meaning never rests on colour alone. State is a glyph plus words.
- Hover moves one step: a primary button goes from `--ink-strong` to `--ink`, a secondary button fills with `--surface-raised`, and a link goes from `--ink` to `--ink-strong`.
- Selection, highlights, badges and tags are made by inversion, weight, an outline or an underline.

## Charts and data

There is no categorical palette. Tell series apart in this order:

1. **Direct labels.** Label the line or bar itself, so no legend lookup is needed.
2. **Tone.** Up to three ordered fills: solid `--ink`, `--chart-tone-mid` (a 55% mix of ink into the surface), and hollow, which is `--surface` with a 2px `--ink` edge. Every neighbouring pair clears 3:1 in both themes.
3. **Pattern.** Five fills told apart by geometry, drawn in `--pattern-ink` on `--surface`: dots (`--pattern-1`), a 45° hatch (`--pattern-2`), horizontal lines (`--pattern-3`), a 135° hatch (`--pattern-4`) and a cross-hatch (`--pattern-5`).
4. **Line style.** Solid, dashed and dotted, and a heavier stroke for the series that matters.

```css
.bar--b {
  background-color: var(--surface);
  background-image: var(--pattern-2);
  background-size: var(--pattern-2-size);
}
```

- Axes, grid lines and ticks use `--rule` or `--hairline`. Axis labels use `--ink-muted` at `--size-caption`.
- Dated marks on a time axis use `--event-rule-color` with the dash `--event-rule-dash`.
- Emphasise one series by drawing it in `--ink` and the rest in `--ink-muted`.
- More than five categories don't fit. Group the rest as "other", or use small multiples.
- A chart library can't read a custom property by itself. Read the computed token values at run time and pass them in, and read them again when the theme changes.
