# Components

## The library

The design system is an Angular library, `@josefrancodev/design`, hosted on GitHub Packages. Its pages at <https://tools.josefranco.dev/design-system> show every component with its inputs. In an Angular project, use it and don't rebuild what it has. Its own "Getting started" page covers installing it, the fonts and the theme script.

Every component is prefixed `jf-`:

- **Text:** `jf-text-display`, `jf-text-header`, `jf-text-body`, `jf-text-label`, `jf-text-code`
- **Atoms:** `jf-button`, `jf-input`, `jf-textarea`, `jf-select`, `jf-checkbox`, `jf-link`, `jf-icon`, `jf-logo`, `jf-rule`, `jf-colour-swatch`
- **Molecules:** `jf-form-field`, `jf-message`, `jf-output`, `jf-copy-button`, `jf-code-block`, `jf-combobox`, `jf-segmented`, `jf-disclosure`, `jf-data-table`, `jf-readout`, `jf-stat`, `jf-live-counter`, `jf-colour-picker`
- **Organisms:** `jf-header`, `jf-side-nav`, `jf-footer`, `jf-toc`, `jf-content`, and charts such as `jf-line-chart`, `jf-bar-chart`, `jf-area-chart`, `jf-pie-chart` and `jf-sankey-chart`
- **Templates:** `jf-app-shell`, `jf-header-layout`, `jf-sidebar-layout`, `jf-two-pane`
- **Foundations:** `jf-theme-toggle`, `jf-language-select`, and the `jfReveal` and `jfCountUp` directives

The list grows. Check the library before deciding that something is missing. If it is missing, it belongs in the library, not in a local copy.

Outside Angular, build the same things from the tokens, following the specifications below. Use native elements first: a real `button`, `input`, `select`, `details` and `table`.

## Buttons

All buttons are at least `--control-height` tall and wide, with `--radius-sm` corners, weight 500 and a 1px border. Colours change over 200ms.

| Variant | Background | Text | Border | Hover |
| :--- | :--- | :--- | :--- | :--- |
| Primary | `--ink-strong` | `--ink-inverse` | `--ink-strong` | Background and border become `--ink` |
| Secondary | none | `--ink` | `--border-interactive` | Background becomes `--surface-raised` |
| Tertiary | none | `--ink` | none | Underline |
| Inverse, on an inverted block | `--ink-inverse` | `--surface-inverse` | `--ink-inverse` | Background clears, text becomes `--ink-inverse` |
| Disabled | none | `--ink-disabled` | `--rule`, if it had a border | None, with a `not-allowed` cursor |

Sizes: small is 14px text with 4px by 8px padding, medium is 14px with 12px at the sides, and large is 17px with 16px by 24px.

## Form controls

- Inputs, selects and text areas have a 1px `--border-interactive` edge, `--radius-sm` corners and `--control-height`.
- Placeholders are `--ink-muted`.
- Every control has a visible label. Help and error text sit below it at `body-sm`.
- Text that people type or copy, such as tool input and output, is set in `--font-mono`.

## Messages and state

A message is a 20px glyph and text in `--ink` at `body-sm`, with 8px between them. It has no fill, no badge and no coloured border.

| State | Glyph | Also |
| :--- | :--- | :--- |
| Error | `triangle-filled` | `role="alert"` |
| Warning | `triangle` | |
| Success | `check` | |
| Neutral | none | The text carries it alone |

Always put the words beside the glyph. An invalid field thickens its edge to 2px, in the same colour, and gains an error message and `aria-invalid`.

## Icons

The set is closed at twelve glyphs. An icon is admitted only for a function, never for decoration.

| Role | Glyphs |
| :--- | :--- |
| Destination | `instagram`, `x`, `linkedin`, `github`, `email` |
| Control | `sun`, `moon` |
| Navigation | `arrow-left`, `arrow-right` |
| State | `triangle-filled`, `check`, `triangle` |

- Drawn on a 24px grid, shown at 20px beside body text, or 24px to carry more weight.
- The stroke is 1.5px on screen at every size, so the SVG `stroke-width` is 1.8 at 20px and 1.5 at 24px.
- Stroke and fill are `currentColor`. An icon takes the colour of the text around it.
- An icon that is a control's only content needs a target of at least 44px and an accessible name for the action.
- Don't add an icon library, an emoji or a new glyph. Use words.

## The logo

- The mark is José Franco's handwritten "JF" monogram. Take it from the design system or the site's existing assets. Never redraw, trace or restyle it.
- It is drawn in `--ink-strong`, with its lighter strokes in `--ink-muted`, so it follows the theme.
- It sits in a 64px box in the column and a 40px box in the bar. The drawn glyph is about 30px inside the 64px box. Keep that air around it.
- Where the mark can't be used, write "JF" in `--font-mono` at weight 600, in `--ink-strong`, at 70% of the box height.
- It links to the site's home page.

## Other patterns

- **Panels:** `--surface-raised`, square corners, an optional 1px `--edge-subtle` line, no shadow.
- **Code blocks:** `--surface-raised` with `--radius-sm` corners, set in `--font-mono`.
- **Rules:** a 1px line in `--rule`, or `--hairline` for a fainter one, separates sections.
- **Tables:** column headers in `--ink-strong` at weight 600 over a 1.5px line, 1px `--rule` lines between rows, and numbers right-aligned in tabular figures.
- **Scrollbars:** thin, with a `--rule` thumb on a `--surface` track.
