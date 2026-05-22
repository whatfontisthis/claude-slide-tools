# claude-slide-tools

A [Claude Code](https://claude.com/claude-code) plugin marketplace for building presentation decks.

The **`slide-tools`** plugin bundles two skills that work as a pipeline:

| Skill | What it does |
|-------|--------------|
| **business-slide-maker** | Builds a 1920×1080 HTML presentation deck in a polished corporate-editorial style — generous whitespace, a single configurable brand-color accent, oversized numerals, restrained chrome. Runs on a bundled `deck-stage.js` web component (keyboard-nav, printable to PDF). |
| **editable-pptx-from-deck** | Converts that HTML deck into a *genuinely editable* native PowerPoint `.pptx` — every title, number, bullet and box becomes a real PowerPoint text box or shape, never a screenshot. |

## Install

In Claude Code, run these **two commands one at a time** — enter the first, let it finish, then enter the second. Pasting both into the `/plugin` prompt at once will fail.

**Step 1 — add the marketplace:**

```
/plugin marketplace add whatfontisthis/claude-slide-tools
```

**Step 2 — install the plugin:**

```
/plugin install slide-tools@claude-slide-tools
```

Or, from your terminal (these can be pasted together):

```bash
claude plugin marketplace add whatfontisthis/claude-slide-tools
claude plugin install slide-tools@claude-slide-tools
```

Restart Claude Code if the skills don't appear immediately.

## Usage

Once installed, the skills trigger automatically from natural requests:

- *"Make a slide deck for these Q1 results, use our brand blue, in Korean"* → `business-slide-maker`
- *"Convert this HTML deck to an editable PowerPoint"* → `editable-pptx-from-deck`

You can also invoke them directly: `/business-slide-maker` or `/editable-pptx-from-deck`.

### Typical pipeline

1. Ask for a deck → `business-slide-maker` emits a self-contained `.html` file.
2. Ask to convert it → `editable-pptx-from-deck` rebuilds it shape-by-shape as a native `.pptx`.

## Requirements

- **business-slide-maker**: no dependencies — output is a standalone HTML file.
- **editable-pptx-from-deck**: Python 3.9+ (the skill sets up an isolated venv and installs `python-pptx`, `fonttools`, `pymupdf` itself). Optional: Chrome for gradient backgrounds, PowerPoint or LibreOffice for verification renders.

## License

MIT — see [LICENSE](LICENSE).
