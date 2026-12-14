# Typography in detail

## Families

| Token | Stack starts with | For |
| :--- | :--- | :--- |
| `--font-sans` | IBM Plex Sans | The interface and all running text |
| `--font-mono` | IBM Plex Mono | Code, data, tool output and the text logo |
| `--font-serif` | IBM Plex Serif | Long-form prose only. Most screens never use it. |
| `--font-mono-long` | The system monospace | Very long text, such as 1 MB of output, where the web font is too slow to lay out |

## Loading the fonts

A font named in a token but never loaded falls back to the system face, and the brand is gone without any error. So:

- Host the files yourself, as static WOFF2, one per weight. Don't use a variable font or a third-party font host.
- Load weights 400, 500 and 600, with the italic of 400 if italics are used. No 300 and no 700.
- Include the Latin and Latin Extended subsets. The "é" in José must render in Plex.
- Use `font-display: swap`, and preload only Sans 400 and 600, Latin.
- `--font-sans` names "Plex Sans Fallback" second. Declare it as Arial scaled to Plex's x-height, so the text barely moves when Plex arrives:

```css
@font-face {
  font-family: "Plex Sans Fallback";
  src: local("Arial"), local("ArialMT");
  size-adjust: 99.5%;
}
```

## Scale

| Role | Size | At 639px and below | Line height | Tracking |
| :--- | :--- | :--- | :--- | :--- |
| `display-1` | 36px | 28px | 1.1 | -0.015em |
| `display-2` | 30px | 24px | 1.15 | -0.012em |
| `h1` | 24px | 22px | 1.2 | -0.01em |
| `h2` | 19px | 18px | 1.25 | -0.008em |
| `h3` | 16px | 16px | 1.3 | -0.004em |
| `body-lg` | 17px | 16px | 1.55 | 0 |
| `body` | 15px | 15px | 1.55 | 0 |
| `body-sm` | 14px | 14px | 1.5 | 0 |
| `caption` | 12px | 12px | 1.4 | 0.005em |
| `code` | 13.5px | 13px | 1.55 | 0 |
| `nav` | 0.8rem (12.8px) | same | | 0.1em, uppercase |
| `eyebrow` | 0.7rem (11.2px) | same | | 0.15em, uppercase |

Each role has three tokens: `--size-h1`, `--lh-h1` and `--tracking-h1`. Two sizes sit outside the scale for landing pages: `--size-hero` (36 to 60px, fluid) and `--size-stat` (56 to 120px, fluid) for one large numeral.

## Rules

- A page has one `h1`. Pick heading levels by the document outline, and the size by the role.
- `display-1` appears at most once on a page.
- Display type and headings use weight 600, buttons 500, and body 400.
- Body text is `--ink`. Secondary text is `--ink-muted`. `body-sm` is the smallest size for anything read at length.
- Code set inline sits at 13.5px beside 15px body, so the two look the same height.
- Measures: `--measure-narrow` is 56ch, `--measure` is 68ch and `--measure-wide` is 84ch.
- Links are underlined with a 1px line, offset 0.15em. Uppercase navigation links show their underline on hover, offset 0.3em.
- Uppercase is for `nav` and `eyebrow` only. Never set a heading or a button in capitals.
