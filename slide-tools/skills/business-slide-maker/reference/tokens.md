# Design tokens

The full token block lives at the top of every deck inside `:root { … }`. Treat these as canonical — don't introduce ad-hoc colors or off-scale sizes.

## Color

| Token | Default value | When to use |
| --- | --- | --- |
| `--samsung-blue` | `#1428A0` | The **one** accent. Headline `<span class="em">`, eyebrow text, ribbons, dot bullets, hero/callout backgrounds, the page-number-blue dot in chrome-bot. Override per deck. |
| `--samsung-blue-deep` | `#0B1A6F` | Rare — only when stacking two accent blocks and you need contrast between them. |
| `--samsung-blue-bright` | `#1E3FD9` | Rare — chart accents on dark backgrounds. |
| `--samsung-blue-soft` | `#EAEEFA` | Soft fill: small `.badge` chips, tinted cells in tables. Never as a slide background. |
| `--ink` | `#0A0A0A` | Body headlines, big numbers, the dark footer strip and dark outlook slide background. |
| `--ink-2` | `#2B2B2B` | Body paragraph text on white. |
| `--ink-3` | `#5C5C66` | Subhead text, source line, secondary labels. The "quiet" gray. |
| `--ink-4` | `#9499A5` | Page numbers, mid-gray bar/chart series, faint UI. |
| `--line` | `#E5E7EF` | All 1-px hairlines: card borders, table dividers, hr separators. |
| `--paper` | `#FFFFFF` | Default slide background. |
| `--paper-2` | `#F6F7FB` | Stat-card fills, "narrative" boxes — a half-step off white. |

### Picking a brand color override

When a non-Samsung deck overrides `--samsung-blue`, pick a hex that is dark enough to carry white text (≥ 4.5:1 contrast against white at 16 px). Light-blue or pastel accents break the visual weight of the hero panels.

If `--samsung-blue-soft` looks wrong against the new accent, recompute it as the accent at ~8 % opacity over white: `color-mix(in srgb, var(--samsung-blue) 8%, white)`.

## Type

Font stack (Korean-first):
```css
"Paperlogy", -apple-system, BlinkMacSystemFont,
"Apple SD Gothic Neo", "Malgun Gothic", system-ui, sans-serif
```

Paperlogy ships 9 weights (`100`–`900`). The deck uses 500 / 600 / 700 / 800 predominantly. Falls back to system sans cleanly if the .ttf files aren't present.

| Role | Size | Weight | Letter-spacing | Color |
| --- | --- | --- | --- | --- |
| Cover h1 | 144 px | 800 | `-0.05em` | white on accent |
| Cover h1 subhead (`.small`) | 56 px | 500 | `-0.02em` | white 85 % |
| Section headline (`.ti`) | 56 px (60 px on dark) | 700 | `-0.03em` | ink |
| Headline accent (`.em`) | inherited | inherited | inherited | accent |
| Subhead (`.sub`) | 20 px (18 px in tight grids) | 400 | default | `--ink-3` |
| Eyebrow (`.eyebrow`) | 18 px (14 px small variant) | 600–700 | `0.14em`–`0.18em`, UPPERCASE | accent |
| Big stat value | 88 px / 110 px / 132 px / 196 px | 800 | `-0.04em` to `-0.05em` | ink (or white on accent) |
| Stat unit (`.u`) | 26–60 px (1/3 of value) | 600 | default | `--ink-2` |
| Body paragraph | 16 px | 400 | default | `--ink-2` or `--ink-3` |
| Source / chrome-bot | 14 px | 400 | `0.04em` | `--ink-4` |
| Chrome-top brand mark | 16 px | 800 | `0.06em` | accent |
| Card title (h-class) | 28–44 px | 700–800 | `-0.02em` to `-0.03em` | ink |

`line-height` defaults: headlines `0.95–1.05`, body `1.55–1.65`, mega-numbers `0.9–0.95`.

`.num-display` is the **required** class on any number you want set in tabular figures with tight tracking — it sets `font-variant-numeric: tabular-nums`, `font-feature-settings: "tnum"`, `letter-spacing: -0.04em`, `line-height: 0.95`.

## Spacing

The deck is built on a soft 8-grid but values aren't rigid. Reach for these reps first:

- **Slide padding (content slides)**: `140px 120px 80px` (T / sides / B). Slide 6's recipe is `120px 120px 120px` when there's a dark footer strip.
- **Cover slide padding**: `110px 120px`.
- **Section header → body gap**: 56–80 px.
- **Headline → subhead**: 12–16 px.
- **Card padding**: 36–64 px (vertical 36–64, horizontal 32–56). Stat cards lean larger; row cards lean smaller.
- **Grid gaps**: 28 px between cards in 3-/4-column grids; 40 px in 2-column.
- **Above bottom chrome**: leave at least 60 px of breathing room from the lowest content element to `.chrome-bot`'s top edge. The chrome sits at `bottom: 40px`, ~14 px tall — so the lowest content shouldn't extend past `y = 1080 − 40 − 14 − 60 = 966` from the slide top.

## Borders & shapes

- **Hairlines**: `1px solid var(--line)`. That's it — no 2 px borders on cards.
- **Accent rules**: `4px solid var(--samsung-blue)` for the top-of-card stripe (`.bar-top`), `8px` for the side rule on `.nums` panels, `2px` for the bottom-of-bars chart axis (which uses `--ink`, not the accent).
- **No rounded corners.** Cards, ribbons, callouts are sharp rectangles. Two intentional exceptions: the chrome-bot dot (a 6 px circle) and the cover's stripe-bg radial glow.
- **No drop shadows.** The visual depth comes from background fills (`--paper-2`) and 1-px lines, not elevation.

## Motion

The deck-stage runtime does the only motion (overlay fade, rail transitions, slide swap). Don't add CSS animations to slide content — they fight the print path and the PPTX export the runtime supports.
