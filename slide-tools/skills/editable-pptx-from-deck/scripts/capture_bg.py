# -*- coding: utf-8 -*-
"""Render an HTML background layer to a PNG, for use as a slide backdrop.

Why this exists
---------------
python-pptx cannot draw CSS `radial-gradient`, layered/tiled gradients, glows
or blur. Flattening a gradient background to a dead solid color loses the tone
the designer set — and the background sets the mood of the whole deck. So:
extract just the slide's background layer into a standalone HTML at the deck's
pixel size, render it here with headless Chrome, and place the PNG with
`Deck.background_image(slide, png)`. The slide content stays native/editable;
only the backdrop becomes a (locked) image, which nobody needs to edit anyway.

Build the input HTML by copying the section's base `background` plus its
absolutely-positioned `*-bg` overlay divs (grid, stripes, glow) — and dropping
all the content. Size the wrapper to the exact deck pixels (e.g. 1920x1080).

Usage
-----
  python capture_bg.py <input.html> <width> <height> <output.png>
"""
import os
import subprocess
import sys
from urllib.request import pathname2url


def find_chrome():
    cands = []
    if sys.platform.startswith("win"):
        for base in (os.environ.get("PROGRAMFILES", ""),
                     os.environ.get("PROGRAMFILES(X86)", ""),
                     os.environ.get("LOCALAPPDATA", "")):
            if base:
                cands.append(os.path.join(base, "Google", "Chrome",
                                          "Application", "chrome.exe"))
    elif sys.platform == "darwin":
        cands.append("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
        cands.append("/Applications/Chromium.app/Contents/MacOS/Chromium")
    else:
        cands += ["/usr/bin/google-chrome", "/usr/bin/google-chrome-stable",
                  "/usr/bin/chromium", "/usr/bin/chromium-browser"]
    for c in cands:
        if c and os.path.isfile(c):
            return c
    raise SystemExit("Chrome/Chromium not found — install it or edit find_chrome().")


def capture(html_path, width, height, out_png):
    out_png = os.path.abspath(out_png)
    os.makedirs(os.path.dirname(out_png) or ".", exist_ok=True)
    url = "file:" + pathname2url(os.path.abspath(html_path))  # encodes spaces
    subprocess.run([
        find_chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--no-sandbox", "--force-device-scale-factor=1",
        "--window-size=%s,%s" % (width, height),
        "--screenshot=%s" % out_png,        # Chrome ignores this if dir missing
        "--virtual-time-budget=4000", url,
    ], check=True)
    if not os.path.isfile(out_png):
        raise SystemExit("Chrome produced no file — check the output path.")
    print("wrote", out_png)
    return out_png


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit(__doc__)
    capture(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
