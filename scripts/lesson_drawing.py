"""Shared drawing tools for lesson pictures (printed-textbook style, 400 units wide).
Use: from lesson_drawing import *; course("<slug>"); d = D("file-name", "Title"); ...; d.save(y)
Needs fonttools, Poppins Bold and Inter Regular."""
import os
from html import escape
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = ""


def course(slug):
    """Say which course the next drawings belong to."""
    global OUT
    OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../public/courses", slug)
    os.makedirs(OUT, exist_ok=True)


FACE = {1: TTFont("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"), 0: TTFont("/usr/share/fonts/opentype/inter/Inter-Regular.otf")}
SPARE = TTFont("/usr/share/fonts/opentype/inter/Inter-Bold.otf")  # Poppins has no naira sign
GLYPHS = {b: (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm) for b, f in FACE.items()}
SPARE_G = (SPARE.getGlyphSet(), SPARE.getBestCmap(), SPARE["head"].unitsPerEm)


def glyph(c, b):
    gs, cmap, upm = GLYPHS[b] if ord(c) in GLYPHS[b][1] else SPARE_G
    return gs, gs[cmap[ord(c)]], upm
NAVY, ROYAL, GOLD, MIST, LINE, INK, MUTED = "#0b1f3a", "#164e8a", "#c9a24a", "#e6ebf1", "#0b1f3a", "#252b33", "#4b5563"
CREAM, RED, WHITE = "#ecd9a6", "#8a1c1c", "#ffffff"


def width(s, size, b=0):
    return sum(g.width / upm for _, g, upm in (glyph(c, b) for c in s)) * size * (.95 if b else 1)


def outline(s, x, y, size, b=0, fill="#252b33", anchor="start", rot=0):
    """Draws one line of words as shapes, so it looks the same on every phone."""
    if b: size *= .95
    w = sum(g.width / upm for _, g, upm in (glyph(c, b) for c in s)) * size
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]; out = ""
    for c in s:
        gs, g, upm = glyph(c, b); k = size / upm; pen = SVGPathPen(gs, lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y))); x += g.width * k; out += pen.getCommands()
    return f'<path d="{out}" fill="{fill}"/>', w, x - w


class D:
    def __init__(self, name, title):
        self.name, self.e, self.y = name, [], 0
        self.title = title
        self.y = 20 + self.text(20, 34, title, 18, 1, NAVY, 360) - 14

    def add(self, *s):
        self.e.extend(s)

    def lines(self, s, size, b, w):
        out, cur = [], ""
        for word in s.split():
            t = (cur + " " + word).strip()
            if cur and width(t, size, b) > w:
                out.append(cur); cur = word
            else:
                cur = t
        assert all(width(l, size, b) <= w for l in out + [cur]), (self.name, s)
        return out + [cur]

    def text(self, x, y, s, size=14, b=0, fill=INK, w=360, anchor="start", strike=0):
        """Draws wrapped text with its first baseline at y. Returns the next free baseline."""
        lh = size * 1.32
        for i, l in enumerate(self.lines(s, size, b, w)):
            path, w0, x0 = outline(l, x, y + i * lh, size, b, fill, anchor)
            self.add(path)
            if x0 + w0 > 394 or x0 < 4: print("  OFF THE EDGE:", self.name, l)
            if strike: self.add(f'<path d="M{x0 - 2:.1f} {y + i * lh - size * .32:.1f}H{x0 + w0 + 2:.1f}" stroke="{fill}" stroke-width="1.5"/>')
        return y + (i + 1) * lh

    def rect(self, x, y, w, h, fill=WHITE, stroke=LINE, r=0, sw=1.2):
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def card(self, x, y, w, head, body="", fill=WHITE, stroke=LINE, hc=NAVY, bc=INK, hs=15, bs=14, pad=14):
        at = len(self.e)
        t = self.text(x + pad, y + pad + hs * .85, head, hs, 1, hc, w - 2 * pad) if head else y + pad + bs * .85
        if body:
            t = self.text(x + pad, t + (3 if head else 0), body, bs, 0, bc, w - 2 * pad)
        h = t - y - bs * .55 + pad * .55
        self.e.insert(at, f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:.1f}" rx="0" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
        return y + h

    def dot(self, x, y, n, fill=GOLD, c=NAVY, r=13):
        self.add(f'<circle cx="{x}" cy="{y:g}" r="{r - 1.5}" fill="#fff" stroke="{NAVY}" stroke-width="1.5"/>' + outline(str(n), x, y + 4.8, 14, 1, NAVY, "middle")[0])

    def arrow(self, d, dash=0, c=ROYAL):
        self.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1.8"{" stroke-dasharray=" + chr(34) + "5 4" + chr(34) if dash else ""} marker-end="url(#a)"/>')

    def save(self, y):
        h = round(y + 20)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 {h}" width="400" height="{h}">'
               f'<title>{escape(self.title)}</title><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{ROYAL}"/></marker></defs>'
               f'<rect width="400" height="{h}" fill="#fff"/>' + "".join(self.e) + "</svg>\n")
        open(f"{OUT}/{self.name}.svg", "w").write(svg)
        print(self.name, h, len(svg))


SKY, GRASS, SKIN, YEL, WATER, DEEP = "#e9edf0", "#d3d6d2", "#3d2b22", "#c9a24a", "#a9bccb", "#54728c"
R = lambda x, y, w, h, f, r=0, s="none", sw=1.2: f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
C = lambda x, y, r, f, s="none": f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}" stroke="{s}" stroke-width="1.5"/>'
P = lambda path, f="none", s="none", sw=2: f'<path d="{path}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


DARK = "#3d2b22"


def head(d, x, y, r=8, hair="#17120f", skin=DARK):
    """A plain adult head: no face, close-cut hair."""
    d.add(f'<ellipse cx="{x:g}" cy="{y:g}" rx="{r*.8:g}" ry="{r:g}" fill="{skin}"/>' + P(f"M{x-r*.82:g} {y-r*.12:g}C{x-r*.9:g} {y-r*1.3:g} {x+r*.9:g} {y-r*1.3:g} {x+r*.82:g} {y-r*.12:g}C{x+r*.6:g} {y-r*.62:g} {x-r*.6:g} {y-r*.62:g} {x-r*.82:g} {y-r*.12:g}z", hair))


def bust(d, x, base, c, r=13, hair="#17120f"):
    """Head, neck and sloping shoulders, cut off at the line y = base."""
    w, n = r * 1.85, r * .36
    d.add(P(f"M{x-n:g} {base-r*2.7:g}V{base-r*1.7:g}H{x+n:g}V{base-r*2.7:g}z", DARK)
          + P(f"M{x-w:g} {base:g}C{x-w:g} {base-r*1.15:g} {x-w*.86:g} {base-r*1.45:g} {x-n*1.5:g} {base-r*1.95:g}L{x:g} {base-r*1.5:g}L{x+n*1.5:g} {base-r*1.95:g}C{x+w*.86:g} {base-r*1.45:g} {x+w:g} {base-r*1.15:g} {x+w:g} {base:g}z", c))
    head(d, x, base - r * 3.3, r, hair)


def person(d, x, y, shirt=ROYAL, k=1.0, arms="down"):
    """A standing adult in proportion (about seven heads high), with feet at (x, y)."""
    if arms == "down":
        arm = P("M-8.6 -45C-11.5 -38 -11.5 -32 -10.6 -25M8.6 -45C11.5 -38 11.5 -32 10.6 -25", s=shirt, sw=3.8); hand = C(-10.5, -23.5, 1.9, DARK) + C(10.5, -23.5, 1.9, DARK)
    else:
        arm = P("M-8.6 -46L-13 -54L-11 -62M8.6 -46L13 -54L11 -62", s=shirt, sw=3.8); hand = C(-10.7, -64, 1.9, DARK) + C(10.7, -64, 1.9, DARK)
    d.add(f'<g transform="translate({x} {y:g}) scale({k})">' + P("M-6.4 -28L-5.6 -1H-1.4L0 -22L1.4 -1H5.6L6.4 -28z", "#1c2735") + P("M-7 0h5.6M1.4 0H7", s="#1c2735", sw=2) + arm + hand
          + P("M-2 -52V-46H2V-52z", DARK) + P("M-9.6 -45Q-8 -48.4 -2.4 -49L0 -46.6L2.4 -49Q8 -48.4 9.6 -45L7.4 -35L7.6 -24H-7.6L-7.4 -35z", shirt) + f'<ellipse cx="0" cy="-56.6" rx="4.1" ry="5.2" fill="{DARK}"/>' + P("M-4.2 -57.2C-4.6 -63.4 4.6 -63.4 4.2 -57.2C3 -59.8 -3 -59.8 -4.2 -57.2z", "#17120f") + "</g>")


def phone(d, x, y, w, h):
    d.add(R(x, y, w, h, NAVY, 9) + R(x + 6, y + 14, w - 12, h - 28, WHITE, 1))


def T(x, y, s, size=13, b=0, fill=INK, anchor="start"):
    """One line of words as a string, for use inside groups."""
    return outline(s, x, y, size, b, fill, anchor)[0]


def hline(d, x1, y, x2, c=NAVY, sw=1.4, dash=""):
    d.add(f'<path d="M{x1:g} {y:g}H{x2:g}" stroke="{c}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")


def page(d, x, y, w, h, n=0, c="#c3ccd6"):
    """A sheet of paper with n grey lines of writing."""
    d.add(R(x, y, w, h, WHITE, 0, NAVY, 1.4) + "".join(R(x + 10, y + 12 + i * 10, (w - 20) * (.6 if i % 4 == 3 else 1), 3, c) for i in range(n)))
