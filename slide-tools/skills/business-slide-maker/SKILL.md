---
name: business-slide-maker
description: Build a 1920×1080 HTML presentation deck in a polished corporate-editorial style — generous whitespace, a single configurable brand-color accent, oversized numerals, restrained chrome (brand mark top, source + page number bottom). Runs on the bundled `deck-stage.js` web component so the output is keyboard-nav, printable to PDF, and editable in the rail. Use when the user asks for a business / earnings / pitch / executive slide deck, a presentation, a one-pager set, or wants to add slides to an existing deck-stage deck. Defaults to Samsung blue + Korean (Paperlogy) typography but the brand color, wordmark, and language are configurable per deck.
---

# business-slide-maker

Produces presentation decks in a specific style: an editorial-corporate look modeled on a Samsung earnings deck — confident, restrained, numbers-forward. The skill is the **design system + slide archetype library**, not a content writer. You bring the data and headline; the skill enforces the layout, type scale, and chrome.

## When to invoke

Trigger when the user asks for:
- a "business slide", "earnings deck", "investor / executive deck", "pitch slide", "presentation"
- "add a slide" / "another slide" / "next page" to an existing `deck-stage` deck
- a one-pager grid of stats, a numbers-forward summary, a divisional / segment breakdown, a tech / product showcase, an outlook timeline, or a closer slide

Do **not** trigger for: PowerPoint/.pptx generation (this skill emits HTML, not PPTX), generic web pages, or design work outside the slide format. For raw PNG capture of an HTML deck, use `chrome-shot`.

## What the output looks like

Every deck is a single HTML file using `<deck-stage>` from `assets/deck-stage.js`:

```html
<deck-stage aspect="16:9">
  <section class="s-title">…</section>      <!-- cover -->
  <section class="s-content">…</section>    <!-- content slides -->
  …
  <section class="s-end">…</section>        <!-- closer -->
</deck-stage>
<script src="deck-stage.js"></script>
```

- **Canvas**: 1920 × 1080 fixed, scaled to the viewport by `deck-stage.js`.
- **Chrome**: every content slide has a `.chrome-top` (brand mark left, section subject right) and a `.chrome-bot` (source line with blue dot left, "NN / TT" page number right).
- **Hierarchy**: eyebrow (optional, uppercase, wide-tracked) → 56–60 px headline with one accent-color `<span class="em">` → 20 px ink-3 subhead → content body → optional dark "footer quote" strip above the bottom chrome.
- **Numbers go big**: stat values are 88–196 px, weight 800, tabular-nums, tight letter-spacing.

## Composing a deck — the workflow

1. **Confirm scope.** Ask the user (in one short message) for: deck topic, slide count target, brand color hex (if not Samsung), wordmark string, and any data/numbers they want featured. Skip questions whose answers are already in the conversation.
2. **Copy `assets/deck-stage.js`** next to the output HTML. The deck won't run without it. If the user already has a `deck-stage.js` in the target directory, reuse it.
3. **Start from `assets/starter.html`.** It's a minimal scaffold with the token block, the shared atoms (chrome-top, chrome-bot, eyebrow, num-display, rule), one title slide, and one content slide. Build the deck by adding `<section>` blocks; one per slide.
4. **Pick a pattern per slide from `reference/patterns.md`.** Each archetype is a recipe (CSS + HTML) for a specific intent: cover, two-number summary, QoQ chart, divisional grid, hero+segments, three-card showcase, dark outlook, closer. Don't invent new layouts for a first pass — the patterns are tuned for this style.
5. **Edit content in place.** Replace dummy text/numbers but keep the structural classes. The Samsung-blue accents should land on **one phrase per headline** and **one block per slide** (the callout or hero), not scattered.
6. **Verify visually with `chrome-shot`** before reporting done. The bottom chrome and the last content block can collide if a section's content runs long — capture each slide and check that `.chrome-bot` is clear.

## Design rules — non-negotiable

These rules are why the deck reads as "premium" rather than "PowerPoint." Don't relax them without a stated reason.

- **One accent color.** Samsung blue (`--samsung-blue`, default `#1428A0`) — or whatever the user supplies. Never introduce a second accent. Hero/callout panels use the accent as their background; text accents use it via `.em` / `.eyebrow`.
- **Neutrals only otherwise.** Ink scale (`--ink` → `--ink-4`) and paper (`--paper`, `--paper-2`) are the entire grayscale palette. No greens, reds, ambers, or "chart colors" — when a chart needs a second series, use `--ink-4` (mid-gray).
- **Generous side margins.** Content slides use `padding: 140px 120px 80px` (top / sides / bottom). Don't push closer to the edges — the deck reads as cramped immediately. *Exception:* slide 6 in the source deck uses `120px 120px 120px` because a dark footer strip eats more bottom space; copy that recipe if you add a dark footer.
- **Source line is mandatory.** Every content slide's `.chrome-bot` has a source / unit / footnote on the left (with the blue dot) and "NN / TT" on the right. The eye expects it; missing source = looks unfinished.
- **Numbers use `.num-display`.** Tabular-nums + tight letter-spacing. A 196-px revenue figure in proportional font with default tracking looks amateur.
- **Headline accent is one phrase.** `<div class="ti">Two metrics both <span class="em">hit record highs</span>.</div>` — not the whole headline, not three scattered words.

## Pacing & length

Aim for **9–12 slides** for an executive deck. Specific guidance:
- Cover (1) + closer (1) = 2 slides of chrome
- Executive summary with the 2 biggest numbers = 1 slide
- Visual proof (chart, divisional grid) = 2–3 slides
- Per-segment deep dives = 1 slide each (don't exceed 4 segments)
- Outlook / timeline = 1 slide (dark background, near the end)

Long decks (>15 slides) usually mean the user wants two decks. Suggest that.

## File layout this skill assumes

```
<working dir>/
├── my-deck.html             ← the deck you generate
├── deck-stage.js            ← copy from assets/, required runtime
└── fonts/                   ← optional, for Paperlogy
    └── Paperlogy-*.ttf
```

If the user wants the Paperlogy Korean typeface (the source deck's font), the @font-face block in `starter.html` already references `fonts/Paperlogy-*.ttf` relatively. Tell the user where to drop the font files (or leave the block alone — `font-display: swap` falls back cleanly to `Apple SD Gothic Neo` / `Malgun Gothic` / system sans).

## References

- `reference/tokens.md` — full color, type, and spacing token list with rationale.
- `reference/patterns.md` — one recipe per slide archetype (cover, summary, chart, divisional grid, hero+segments, three-card, outlook, closer), each with copy-pasteable HTML.
- `assets/starter.html` — minimal scaffold to start a new deck.
- `assets/deck-stage.js` — runtime web component. See its top-of-file docs for keyboard nav, print-to-PDF behavior, rail editing, and the `slidechange` event.

## What this skill does NOT do

- **Not a PPTX generator.** Output is HTML. If the user needs PowerPoint, that's a separate ask (they could print to PDF via the deck-stage print path, or open the HTML in a browser and screenshot).
- **Not a content writer.** Headlines and numbers come from the user. The skill won't invent earnings data, KPIs, or company facts.
- **Not a general design system.** It's purpose-built for this corporate-editorial slide style. For a different look (consumer marketing, conference talk, academic) start from a different skill or plain HTML.
