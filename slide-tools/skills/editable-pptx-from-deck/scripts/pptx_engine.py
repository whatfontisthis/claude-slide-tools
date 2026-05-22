# -*- coding: utf-8 -*-
"""Reusable engine for rebuilding an HTML slide deck as a NATIVE, editable PPTX.

Why this exists
---------------
The naive "HTML -> PPTX" path screenshots each slide and drops one full-page
picture per slide. It looks right but nothing is editable. This engine instead
lets you place real PowerPoint text boxes and shapes, positioned with the same
pixel coordinates the HTML/CSS uses. You write one builder function per slide;
the engine handles unit conversion, fonts (incl. CJK), letter-spacing and color.

Usage sketch
------------
    from pptx_engine import Deck, R

    d = Deck(fonts={400: "Paperlogy 4 Regular", 700: "Paperlogy 7 Bold",
                     800: "Paperlogy 8 ExtraBold"})
    s = d.slide(bg="EB1F23")                       # a red slide
    d.rect(s, 1580, 966, 220, 4, fill="FFFFFF")    # px coords straight from CSS
    d.text(s, 120, 392, 1650, 300,
           [([R("2026년", 800, 144, "FFFFFF", -0.05)], {"line": 0.95})])
    d.save("out.pptx")

Coordinate model
----------------
A 16:9 deck-stage deck is 1920x1080 css px. A PPTX 16:9 slide is 13.333 x 7.5 in.
That is exactly 144 px/in, so 1 css px == 6350 EMU and 1 css px == 0.5 pt.
The Deck computes these from the deck's css width, so non-1920 decks also work.
Pass CSS pixel values everywhere; the engine converts.
"""
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml

_A = "http://schemas.openxmlformats.org/drawingml/2006/main"


def _rgb(h):
    """Accept a hex string ('EB1F23') or an existing RGBColor; return RGBColor."""
    return h if isinstance(h, RGBColor) else RGBColor.from_string(h)


def blend(fg_hex, bg_hex, alpha):
    """PPTX text runs have no opacity. CSS like rgba(255,255,255,.8) on a red
    background must be pre-flattened to a solid color. blend() does that:
    returns fg composited over bg at the given alpha (0..1)."""
    fg = [int(fg_hex[i:i + 2], 16) for i in (0, 2, 4)]
    bg = [int(bg_hex[i:i + 2], 16) for i in (0, 2, 4)]
    return RGBColor(*[int(round(bg[i] * (1 - alpha) + fg[i] * alpha))
                      for i in range(3)])


def R(text, w=400, sz=20, color="000000", ls=0.0):
    """One text run. w=CSS font-weight (100..900), sz=CSS px font-size,
    color=hex or RGBColor, ls=CSS letter-spacing in em (negative = tighter)."""
    return {"t": text, "w": w, "sz": sz, "c": color, "ls": ls}


class Deck:
    def __init__(self, css_w=1920, css_h=1080, fonts=None):
        # 16:9 PPTX slide == 13.333 x 7.5 in == 12192000 x 6858000 EMU.
        self.css_w, self.css_h = css_w, css_h
        self.emu_per_px = 12192000 / css_w        # 6350 at 1920
        self.pt_per_px = 960.0 / css_w            # 0.5  at 1920 (13.333in=960pt)
        self.fonts = dict(fonts or {400: "Arial"})
        self.prs = Presentation()
        self.prs.slide_width = self.X(css_w)
        self.prs.slide_height = self.X(css_h)
        self._blank = self.prs.slide_layouts[6]

    # ----- unit conversion -----
    def X(self, px):
        """CSS px -> EMU (for position/size)."""
        return Emu(int(round(px * self.emu_per_px)))

    def pt(self, css_px):
        """CSS px font-size -> PowerPoint points."""
        return css_px * self.pt_per_px

    def _family(self, weight):
        """Map a CSS weight to an installed family name. Many display fonts
        register each weight as its OWN family (e.g. 'Paperlogy 8 ExtraBold');
        referencing the exact name beats synthetic bold. Falls back to the
        nearest provided weight."""
        if weight in self.fonts:
            return self.fonts[weight]
        return self.fonts[min(self.fonts, key=lambda w: abs(w - weight))]

    # ----- slides -----
    def slide(self, bg=None):
        s = self.prs.slides.add_slide(self._blank)
        if bg is not None:
            s.background.fill.solid()
            s.background.fill.fore_color.rgb = _rgb(bg)
        return s

    # ----- shapes -----
    def rect(self, slide, x, y, w, h, fill=None, line=None, line_w=0.75):
        sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                    self.X(x), self.X(y), self.X(w), self.X(h))
        sh.shadow.inherit = False           # kill the theme drop-shadow
        if fill is None:
            sh.fill.background()
        else:
            sh.fill.solid(); sh.fill.fore_color.rgb = _rgb(fill)
        if line is None:
            sh.line.fill.background()
        else:
            sh.line.color.rgb = _rgb(line); sh.line.width = Pt(line_w)
        return sh

    def oval(self, slide, x, y, w, h, fill):
        sh = slide.shapes.add_shape(MSO_SHAPE.OVAL,
                                    self.X(x), self.X(y), self.X(w), self.X(h))
        sh.shadow.inherit = False
        sh.fill.solid(); sh.fill.fore_color.rgb = _rgb(fill)
        sh.line.fill.background()
        return sh

    def picture(self, slide, path, x, y, w, h):
        """Escape hatch: rasterize ONE element that python-pptx cannot draw
        (a gradient, a blur, an SVG). Use sparingly — every picture is a pixel
        that stops being editable."""
        return slide.shapes.add_picture(path, self.X(x), self.X(y),
                                        self.X(w), self.X(h))

    def background_image(self, slide, image_path):
        """Place a full-bleed image as the slide's BACK layer.

        A slide background often has a gradient, glow, grid or blur that
        python-pptx cannot draw. Flattening it to a solid color loses the tone
        the design set — so instead render that background layer to a PNG (see
        scripts/capture_bg.py) and drop it here. Content added afterward sits
        on top and stays fully editable; only the immutable backdrop is an
        image, which is the correct trade. Call right after slide()."""
        pic = slide.shapes.add_picture(image_path, self.X(0), self.X(0),
                                       self.X(self.css_w), self.X(self.css_h))
        # Force to the back regardless of call order: spTree's first two
        # children are nvGrpSpPr + grpSpPr, so index 2 is behind every shape.
        sp = pic._element
        tree = sp.getparent()
        tree.remove(sp)
        tree.insert(2, sp)
        return pic

    # ----- text -----
    def _style_run(self, run, spec):
        fam = self._family(spec["w"])
        f = run.font
        f.name = fam                         # sets <a:latin>
        f.size = Pt(self.pt(spec["sz"]))
        f.bold = False                       # weight is in the family name
        f.color.rgb = _rgb(spec["c"])
        rPr = run._r.get_or_add_rPr()
        # Set the East-Asian + complex-script faces too, or CJK glyphs fall
        # back to a default font. Schema order is latin, ea, cs.
        latin = rPr.find(qn("a:latin"))
        ea = parse_xml('<a:ea xmlns:a="%s" typeface="%s"/>' % (_A, fam))
        cs = parse_xml('<a:cs xmlns:a="%s" typeface="%s"/>' % (_A, fam))
        latin.addnext(ea); ea.addnext(cs)
        if spec["ls"]:
            # CSS letter-spacing (em) -> OOXML spc attribute (centipoints).
            rPr.set("spc", str(int(round(spec["ls"] * self.pt(spec["sz"]) * 100))))

    def text(self, slide, x, y, w, h, paras, anchor="t", align="l", wrap=True):
        """A text box. `paras` is a list; each item is either a list of run
        specs, or a (runs, opts) tuple. opts keys: align ('l'/'c'/'r'),
        line (line-spacing multiple), before/after (pt of paragraph spacing).

        Tip: a big display number needs `line` ~0.95 or its tall default line
        box overlaps whatever sits below it."""
        tb = slide.shapes.add_textbox(self.X(x), self.X(y), self.X(w), self.X(h))
        tf = tb.text_frame
        tf.word_wrap = wrap
        tf.auto_size = MSO_AUTO_SIZE.NONE
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE,
                              "b": MSO_ANCHOR.BOTTOM}[anchor]
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        amap = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
        for i, item in enumerate(paras):
            runs, opt = item if isinstance(item, tuple) else (item, {})
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = amap[opt.get("align", align)]
            if "line" in opt:
                p.line_spacing = opt["line"]
            if "before" in opt:
                p.space_before = Pt(opt["before"])
            if "after" in opt:
                p.space_after = Pt(opt["after"])
            for spec in runs:
                run = p.add_run()
                run.text = spec["t"]
                self._style_run(run, spec)
        return tb

    def line1(self, slide, x, y, w, runs, h=80, **opt):
        """Convenience: a single-line, single-paragraph text box."""
        return self.text(slide, x, y, w, h, [(runs, opt)])

    # ----- output -----
    def save(self, path):
        self.prs.save(path)
        return path
