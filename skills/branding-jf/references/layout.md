# Layout, themes and motion

## The shell

Every site shares one frame.

**From 769px wide:** a fixed column on the left, full height, with the main content beside it.

- The column is `--shell-width` (400px) wide, with a 1px `--hairline` right edge.
- Its padding is 96px top and bottom, and 48px at the sides.
- It holds the logo in a 64px box at the top, the navigation 64px below the logo, and the theme toggle (a 32px box) at the bottom right.
- It can collapse to a 52px strip that keeps the logo and the toggle. The slide takes 300ms.
- The main column has 64px of padding (`--shell-main-pad`).

**At 768px and below:** a sticky bar at the top.

- The bar is 57px tall: a 40px logo box, 8px above and below, and a 1px `--hairline` bottom edge.
- The main column has 32px of padding above and 24px at the sides.
- In-page links land 24px below the bar.

## Navigation

- Header links are uppercase, 12.8px, tracked 0.1em, in `--ink-muted`. On hover they turn `--ink` and gain an underline.
- The current page is marked with `aria-current="page"` and nothing else: no colour, no weight.
- Lists of pages in the column use 14px links on a 28px row, under 15px group labels at weight 600. Rows grow to 44px at 768px and below.

## Page rhythm

| Token | Value |
| :--- | :--- |
| `--page-margin` | 24px, 32px from 640px, 48px from 960px |
| `--section-gap` | 32px, 56px from 960px |
| `--section-gap-landing` | 64px, 96px from 960px |
| `--gutter` | 24px |
| `--article-max` | 680px |

The frame has no maximum width. Reading width is held by the measures and by `--article-max`.

Breakpoints are 639px (type steps down), 768px (the shell becomes a bar, and controls grow to 44px) and 960px (margins and gaps grow). A custom property can't be read in a media query, so write the number.

## Themes

- `data-theme="light"` or `data-theme="dark"` on `<html>` picks the theme. Without it, `prefers-color-scheme` decides.
- Set `color-scheme` to match, so that native controls and scrollbars follow.
- Components never branch on the theme. They read a token, and the token changes.

The choice is shared across every site under josefranco.dev:

- It is stored in a cookie named `preferredTheme`, with the value `light` or `dark`, set for the domain `josefranco.dev`, lasting 400 days. It is also written to local storage under the same name, as a fallback for hosts outside that domain, such as localhost.
- Read the cookie first, then local storage, then the system preference.
- Don't save anything until the person chooses. Saving the system preference would pin it on every site.
- Apply it before first paint, with a small blocking script in the `<head>`, so nobody sees a flash of the wrong theme. Keep the script in its own file where the site forbids inline scripts.

```js
(function () {
  try {
    const cookie = document.cookie.match(/(?:^|;\s*)preferredTheme=(dark|light)(?:;|$)/)?.[1];
    const stored = localStorage.getItem("preferredTheme");
    const system = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", cookie || stored || system);
  } catch {
    // Leave the theme to the stylesheet's media query.
  }
})();
```

The toggle shows the theme a person will get: a moon in light, a sun in dark. Its name is the action, "Switch to the dark theme". The switch is one cross-fade of the whole page over 300ms, and instant under reduced motion. Don't fade properties one by one, since they land at different moments and flicker.

## Motion

| Token | Value | For |
| :--- | :--- | :--- |
| `--motion-fast` | 120ms | Small state changes |
| `--motion-base` | 200ms | Hover, reveal |
| `--motion-slow` | 480ms | Entrances |
| `--ease-out` | `cubic-bezier(0.22, 1, 0.36, 1)` | Things arriving |
| `--ease-in-out` | `cubic-bezier(0.65, 0, 0.35, 1)` | Things moving between places |
| `--motion-distance` | 12px, or 24px for a whole section | How far an entrance rises |
| `--motion-stagger` | 70ms | The delay between items in a group |

- Animate only `transform` and `opacity`.
- Never animate the main heading or its subhead.
- Declare an entrance's hidden starting state inside `@media (prefers-reduced-motion: no-preference)`. Under reduced motion, without scripts or on the server, the content is then simply there.
- Content that only makes sense in motion needs a still version for people who prefer reduced motion.

```css
@media (prefers-reduced-motion: no-preference) {
  .block {
    opacity: 0;
    animation: block-in var(--motion-slow) var(--ease-out) both;
  }
}
```
