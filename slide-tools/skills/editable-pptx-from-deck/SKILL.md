---
name: editable-pptx-from-deck
description: Convert a deck-stage / business-slide-maker HTML slide deck into a genuinely editable native PowerPoint .pptx — every title, number, bullet and box becomes a real PowerPoint text box or shape, NOT a screenshot. Use when the user wants an HTML slide deck turned into an editable .pptx, a PowerPoint version of a generated deck, or asks why an existing .pptx is "not editable" / "just images". Rebuilds each slide shape-by-shape with python-pptx; never rasterizes whole slides.
---

# editable-pptx-from-deck

Turn an HTML slide deck (typically the output of `business-slide-maker`, built on `deck-stage.js`) into a `.pptx` where **every element is a native, editable PowerPoint object**. The companion `business-slide-maker` skill deliberately does *not* emit PPTX — this skill is that missing path.

## When to invoke

- "make this deck an editable PowerPoint", "convert the HTML deck to pptx", "I need a .pptx version"
- the user opens a generated `.pptx` and finds it is one flat image per slide ("not editable", "can't change the text")

Do **not** use this to take screenshots of a deck (use `chrome-shot`), or to author a new deck (use `business-slide-maker`).

## The core idea — native rebuild, not conversion

The naive "HTML→PPTX" path renders each slide to a PNG and drops one full-page picture per slide. It looks identical to the deck but **nothing is editable**. First, confirm whether an existing file has this problem:

```python
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
p = Presentation("deck.pptx")
for i, s in enumerate(p.slides):
    pics = sum(1 for sh in s.shapes if sh.shape_type == MSO_SHAPE_TYPE.PICTURE)
    print(f"slide {i+1}: {len(s.shapes)} shapes, {pics} pictures")
# "1 shapes, 1 pictures" on every slide  ==>  fake/screenshot pptx
```

This skill instead **rebuilds each slide shape-by-shape**: it reads the HTML/CSS and re-places every text block and box as a native shape at the same pixel coordinates. The result is ~95% visually faithful with **all content editable**. python-pptx cannot draw CSS gradients, glows or blur — but a gradient *background* must not be flattened to a dead solid; capture it as an image instead (see *Backgrounds* below). Only foreground effects like drop-shadows are genuinely dropped.

## Prerequisites

- **Python 3.9+** with `pip` — the one thing that must pre-exist. Step 0 sets up everything else. A virtual environment cannot substitute for this: `venv` *is* a Python module — it isolates packages, it does not bootstrap the interpreter.
- The deck's **fonts installed on the OS**, or PowerPoint substitutes them. Decks usually ship `.ttf` files in a `fonts/` dir; install per-user, no admin — Windows: select all → right-click → Install; macOS: open in Font Book; Linux: copy to `~/.local/share/fonts`.
- **Optional, per step**: Chrome (gradient backgrounds, step 3) and PowerPoint *or* LibreOffice (verification, step 4).

The build itself is pure Python and runs on any OS; only the install commands differ — Windows `winget`, macOS `brew`, Linux the system package manager. Never assume `winget`.

## Workflow

### 0. Set up an isolated Python environment
Detect Python first; never assume it exists, and never install packages into the system Python.

1. **Check** for Python: `python --version` (try `py --version` on Windows, `python3 --version` on macOS/Linux).
2. **If absent**, surface the install command — do not silently auto-install; installing Python is a system-level change the user should see:
   - Windows: `winget install Python.Python.3.13`
   - macOS: `brew install python` (or the python.org installer)
   - Linux: `sudo apt install python3 python3-venv` (or the distro equivalent)
3. **Create a project-local venv** in the deck's working folder and install deps *into it* — this keeps the user's global Python clean and lets the dependencies travel with the project:
   ```
   python -m venv .venv
   .venv\Scripts\pip install python-pptx fonttools pymupdf     # Windows
   .venv/bin/pip  install python-pptx fonttools pymupdf        # macOS / Linux
   ```
   `python-pptx` is always needed; `fonttools` is for step 2; `pymupdf` only for the LibreOffice path in step 4.
4. **Use the venv interpreter for everything below.** In the steps that follow, `python` means `.venv\Scripts\python` (Windows) or `.venv/bin/python` (macOS/Linux) — not bare `python`.

A venv needs Python to already exist — it isolates *packages*, not the *interpreter*. If step 2 applied, the user must install Python before the rest of the workflow runs.

### 1. Analyze the deck
Read the `.html`. Record: deck pixel size (deck-stage decks are `1920×1080`), slide count (`<section>` tags), the `:root` CSS color variables, and the CSS rules for each slide. Each `<section>` is one slide; its children are absolutely- or flex/grid-positioned divs you will translate to coordinates.

### 2. Inspect the fonts (do not skip)
A display font often registers **each weight as its own family name**. Get the exact names:

```python
from fontTools.ttLib import TTFont
import glob
for f in sorted(glob.glob("fonts/*.ttf")):
    print(f, "->", TTFont(f)["name"].getDebugName(1))   # nameID 1 = family
# e.g. Paperlogy-8ExtraBold.ttf -> "Paperlogy 8 ExtraBold"
```

Build a `{css_weight: "Exact Family Name"}` map and pass it to `Deck(fonts=...)`. Referencing the real per-weight family beats synthetic bold.

### 3. Write the build script
Copy `scripts/pptx_engine.py` next to your build script (or import it). Then write one builder per slide. Pass **CSS pixel values directly** — the engine converts:

- position/size: CSS px → EMU (handled by `Deck.X`)
- font size: `pt = css_px × 0.5` for a 1920-wide deck (handled by `Deck.pt`)
- `letter-spacing` (em) → pass as the `ls` arg of `R()` → OOXML `spc`
- opacity / `rgba(...)` → pre-flatten with `blend(fg, bg, alpha)` — runs have no opacity
- compute flex/grid positions by hand from the CSS (container width − padding − gaps, divided by fr units)

Minimal shape: see the usage sketch in `pptx_engine.py`. One builder function per slide keeps it readable; factor shared chrome (header/footer) into a helper.

### 4. Verify — render and actually look
**Never deliver blind.** Render every slide and Read each PNG:

```
python scripts/render_pptx.py "deck.pptx" "_check"
```

`render_pptx.py` is cross-platform (Windows/macOS/Linux) and **detects the
renderer — it never installs one**. It tries Microsoft PowerPoint first (most
accurate, matches what the user sees), then falls back to LibreOffice.

**Check before you install.** If `render_pptx.py` reports a renderer, use it —
do not install anything. Only if it reports *none* should you install one, and
then **prefer PowerPoint if the user already uses it** — do not install
LibreOffice onto a machine that already has PowerPoint (a past run made exactly
that mistake). The script prints the correct per-OS command (`winget` on
Windows, `brew install --cask` on macOS) when nothing is found.

LibreOffice, when used, mis-renders multi-word weight font names — its
typography is unreliable even when the file itself is correct (see Gotchas).

### 5. Fix layout bugs, re-render
Common issues to look for and fix in coordinates, then regenerate:
- a large display number overlapping the element below it → give that paragraph `line` ≈ 0.95
- a card sized by a fixed height leaving a big empty gap → shrink the height to the content
- a decorative shape spilling outside its parent (CSS `overflow:hidden` is not reproduced) → reposition it fully inside

## Backgrounds: gradients & texture (do not flatten to a solid)

A slide's background sets the tone of the whole deck. Where the design has a
gradient, glow, grid or blur, a flat fill reads as a downgrade — so **capture
the background layer as an image** rather than approximating it with a solid:

1. **Extract** just the background into a standalone HTML sized to the deck's
   exact pixels (e.g. `1920×1080`): copy the section's base `background` plus
   its absolutely-positioned `*-bg` overlay divs (grid, stripes, glow), and
   drop every content div.
2. **Render** it: `python scripts/capture_bg.py bg.html 1920 1080 assets/slideN_bg.png`
3. **Place** it: `deck.background_image(slide, "assets/slideN_bg.png")` — call
   this right after `slide()`, before adding any content.

This keeps 100% of the *content* editable; only the backdrop is a locked image,
which is the correct trade — nobody edits a gradient. Keep the PNG as an asset
next to the build script so rebuilds work. Foreground decorative shapes (a lone
circle, a rule) still stay as native shapes; only the background layer is
rasterized.

## Gotchas

- **Editability check**: after building, assert zero `PICTURE` shapes per slide (snippet above) unless you intentionally rasterized one element.
- **CJK text**: set both `<a:latin>` and `<a:ea>` typefaces — the engine does this. Skipping `ea` makes Korean/Japanese/Chinese fall back to a default font.
- **LibreOffice serif fallback**: if a render shows Latin text/numerals in a serif font while CJK looks fine, that is LibreOffice stripping the weight word from the family name — a renderer artifact, not a file defect. Verify in PowerPoint.
- **Portability**: the `.pptx` references font names; recipients without those fonts see substitutes. The deck looks right on any machine where the fonts are installed.
- **Theme cruft**: the engine disables the inherited drop-shadow on every shape; keep doing that.

## Files

- `scripts/pptx_engine.py` — the reusable build engine (`Deck`, `R`, `blend`; incl. `Deck.background_image`). Copy alongside the per-deck build script.
- `scripts/capture_bg.py` — render a background-layer HTML to a PNG via headless Chrome, for gradient/texture backdrops.
- `scripts/render_pptx.py` — cross-platform verification renderer. Auto-detects PowerPoint (Windows COM / macOS AppleScript) or LibreOffice; **never installs anything**; prints per-OS install guidance only when no renderer exists.
