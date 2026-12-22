"""Draws the lesson diagrams for Fundamentals of Copywriting as small SVG files.
Run: python3 scripts/copywriting-diagrams.py   (needs fonttools, Poppins Bold and Inter Regular)
The drawings are 400 units wide so that the words stay readable on a phone."""
import os
from html import escape
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = os.path.join(os.path.dirname(__file__), "../public/courses/fundamentals-of-copywriting")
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

    def add(self, s):
        self.e.append(s)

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


os.makedirs(OUT, exist_ok=True)


# 1.2 scanner and reader
d = D("scanner-and-reader", "One page, two ways of reading it")
y = d.y
for x, head in ((20, "What the scanner sees"), (208, "What the reader sees")):
    d.text(x, y + 6, head, 14, 1, ROYAL, 172)
y += 18
for x in (20, 208):
    d.rect(x, y, 172, 292, WHITE, NAVY, 6, 1.6)
def bar(x, yy, w, c): d.add(f'<rect x="{x}" y="{yy:g}" width="{w}" height="5" rx="2.5" fill="{c}"/>')
for x, c, full in ((20, "#d3dae2", 0), (208, "#8fa3ba", 1)):
    d.text(x + 14, y + 28, "Lights on, all night", 15, 1, NAVY, 146)
    for k, w in enumerate((144, 132, 140)): bar(x + 14, y + 58 + k * 11, w, c)
    for k, s in enumerate(("No fuel queues", "Pay in 3 parts", "Free home visit")):
        d.add(f'<circle cx="{x + 18}" cy="{y + 108 + k * 24}" r="3" fill="{GOLD}"/>')
        d.text(x + 28, y + 113 + k * 24, s, 14, 1, NAVY, 130)
    if full:
        d.text(x + 14, y + 192, "How it works, what it costs and who has used it.", 13, 0, INK, 146)
    else:
        for k, w in enumerate((144, 128, 140, 96)): bar(x + 14, y + 186 + k * 12, w, c)
    d.add(f'<rect x="{x + 14}" y="{y + 248}" width="144" height="30" rx="0" fill="{ROYAL}"/>')
    d.text(x + 86, y + 268, "Book a visit", 14, 1, WHITE, 140, "middle")
y = d.text(20, y + 318, "The headline, bullets and button must make sense alone. The detail must answer the questions they raise.", 14, 0, INK, 360)
d.save(y - 8)

# 1.3 process
d = D("copywriting-process", "The writing is only one step in seven")
y = d.y; mids = []
for i, (a, b) in enumerate([("Brief", "Goal, reader, one action"), ("Research", "Reader, product, market"), ("Angle", "The one idea that matters to this reader"), ("Write", "Many versions, quickly"), ("Edit", "Cut, sharpen, check every claim"), ("Review", "Compare it with the brief"), ("Test", "See what readers do")], 1):
    main = a == "Write"
    b2 = d.card(56, y, 290, a, b, CREAM if main else WHITE, GOLD if main else LINE)
    d.dot(32, (y + b2) / 2, i); mids.append((y + b2) / 2)
    if i < 7: d.arrow(f"M200 {b2:g}V{b2 + 15:g}")
    y = b2 + 16
d.arrow(f"M346 {mids[6]:g}H372V{mids[2]:g}H348", 1)
y = d.text(20, y + 10, "Dashed line: results often send you back to a new angle.", 13.5, 0, MUTED, 360)
d.save(y - 10)


# 2.2 so what ladder
d = D("so-what-ladder", "Keep asking \u201cSo what?\u201d until it matters")
y = d.y
steps = [("Feature", "The lunch flask keeps food hot for 6 hours."), ("Advantage", "It stays hot longer than a plastic bowl."), ("Direct benefit", "Your child eats a hot lunch at 1pm."), ("Deeper benefit", "You stop worrying whether they ate properly.")]
for i, (a, b) in enumerate(steps):
    x = 20 + i * 14; last = i == 3
    b2 = d.card(x, y, 316, a, b, CREAM if last else WHITE, GOLD if last else LINE)
    if i < 3:
        d.arrow(f"M{x + 40} {b2:g}V{b2 + 29:g}")
        d.text(x + 52, b2 + 20, "So what?", 14, 1, ROYAL, 100)
        y = b2 + 31
y = d.text(20, b2 + 26, "Stop when the answer is something this reader would say aloud. Do not climb past what you can prove.", 14, 0, INK, 360)
d.save(y - 8)


# 3.1 four Us
d = D("four-us-scorecard", "The same headline test, two very different scores")
y = d.y
for head, sc, c in (("\u201cImprove Your Business\u201d", (2, 1, 1, 1), "#9fb3cc"), ("\u201cFinish Your Shop's Daily Accounts in 10 Minutes, on Your Phone\u201d", (4, 2, 3, 4), ROYAL)):
    y = d.text(20, y + 10, head, 15, 1, NAVY, 360) + 4
    for n, v in zip(("Useful", "Urgent", "Unique", "Ultra-specific"), sc):
        d.text(20, y + 11, n, 14, 0, INK, 110)
        for k in range(4): d.add(f'<rect x="{134 + k * 50}" y="{y:g}" width="44" height="14" rx="4" fill="{c if k < v else MIST}"/>')
        d.text(346, y + 12, f"{v}/4", 14, 1, NAVY, 40); y += 25
    y += 12
y = d.text(20, y + 6, "The second is not very urgent, and that is fine. Never invent urgency to win a point.", 14, 0, INK, 360)
d.save(y - 8)

# 3.2 funnel
d = D("headline-funnel", "Write 25, shortlist 3, let readers help you choose")
y = d.y
for i, (n, a, b, w) in enumerate((("25", "Draft", "Change the benefit, reader, type or emotion each time", 360), ("3", "Shortlist", "Check the brief, the 4 U's, clarity and truth", 300), ("1", "Choose", "Ask real readers which they would open, and why", 240))):
    x = 200 - w / 2; at = len(d.e)
    d.text(x + 34, y + 38, n, 26, 1, NAVY if i == 2 else ROYAL, 50, "middle")
    t = d.text(x + 66, y + 24, a, 15, 1, NAVY, w - 80); t = d.text(x + 66, t + 1, b, 14, 0, INK, w - 80)
    h = t - y; d.e.insert(at, f'<rect x="{x:g}" y="{y:g}" width="{w}" height="{h:.1f}" rx="0" fill="{CREAM if i == 2 else MIST}"  stroke="{NAVY if i == 2 else LINE}"/>')
    if i < 2: d.arrow(f"M200 {y + h:g}V{y + h + 19:g}")
    y += h + 20
d.save(y - 16)


# 4.1 structures
d = D("copy-structures", "Three maps for the same journey")
y = d.y
cols = (("AIDA", ("Attention", "Interest", "Desire", "Action"), "Events and general offers"), ("PAS", ("Problem", "Agitate", "Solution"), "Readers who know the problem"), ("BAB", ("Before", "After", "Bridge"), "Social posts and stories"))
for k, (n, parts, use) in enumerate(cols):
    x = 20 + k * 122
    d.text(x + 58, y + 8, n, 17, 1, ROYAL, 110, "middle")
    h = (232 - 6 * (len(parts) - 1)) / len(parts); yy = y + 20
    for j, p in enumerate(parts):
        last = j == len(parts) - 1
        d.rect(x, yy, 116, h, NAVY if last else MIST, NAVY, 0)
        d.text(x + 58, yy + h / 2 + 5, p, 14.5, 1, WHITE if last else NAVY, 108, "middle"); yy += h + 6
    d.text(x + 58, y + 274, use, 13.5, 0, INK, 112, "middle")
y = d.text(20, y + 340, "Every map ends by moving the reader. In PAS and BAB, add your call to action to the last step.", 14, 0, INK, 360)
d.save(y - 8)



# 5.1 voice
d = D("plain-rewrite", "From stiff to clear in four moves")
y = d.y
for i, (m, a, b) in enumerate((("Turn \u201cwe\u201d into \u201cyou\u201d", "We offer flexible payment plans.", "You can pay in instalments."), ("Use the plain word", "Utilise our mobile application.", "Use our app."), ("Make it concrete", "Quality bread.", "Bread that is still soft on day four."), ("Put the doer first", "Your order will be delivered by us.", "We'll deliver your order.")), 1):
    d.dot(34, y + 16, i); t = d.text(58, y + 21, m, 15, 1, NAVY, 316)
    t = d.text(58, t + 2, a, 14, 0, RED, 316, strike=1); y = d.text(58, t + 1, b, 14.5, 1, ROYAL, 316) + 6
    if i < 4: d.add(f'<path d="M20 {y - 10:g}H380" stroke="{LINE}"/>')
d.save(y - 12)


# 5.3 honest claim
d = D("honest-claim-test", "Three questions before you publish a claim")
y = d.y
for i, (q, no) in enumerate((("Is it true?", "Do not write it"), ("Can you prove it today?", "Find the proof, or leave it out"), ("Would the reader feel misled later?", "")), 1):
    at = len(d.e); t = d.text(66, y + 26, q, 15, 1, NAVY, 134); h = t - y + 2
    d.e.insert(at, f'<rect x="20" y="{y:g}" width="194" height="{h:.1f}" rx="0" fill="{MIST}" stroke="{LINE}"/>'); d.dot(42, y + h / 2, i)
    c = y + h / 2; side, word = ("Yes", "Add what you left out") if i == 3 else ("No", no)
    d.arrow(f"M214 {c:g}H256"); d.text(235, c - 7, side, 13.5, 1, RED, 40, "middle")
    d.text(262, c - (3 if len(d.lines(word, 14, 0, 122)) > 1 else -5), word, 14, 0, INK, 122)
    d.arrow(f"M117 {y + h:g}V{y + h + 33:g}"); d.text(127, y + h + 21, "No" if i == 3 else "Yes", 13.5, 1, ROYAL, 40)
    y += h + 35
d.add(f'<rect x="20" y="{y:g}" width="194" height="46" rx="0" fill="{NAVY}"/>'); d.text(117, y + 29, "Publish it", 16, 1, WHITE, 180, "middle")
d.save(y + 46)


# ---------------------------------------------------------------- pictures and charts
SKY, GRASS, SKIN, YEL, WATER, DEEP = "#dfe7ee", "#c9d2cb", "#7a4a2f", "#e3b23c", "#8fafc8", "#3b688f"
R = lambda x, y, w, h, f, r=0, s="none", sw=1.2: f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
C = lambda x, y, r, f, s="none": f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}" stroke="{s}" stroke-width="1.5"/>'
P = lambda path, f="none", s="none", sw=2: f'<path d="{path}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def person(d, x, y, shirt=ROYAL, k=1.0, arms="down"):
    """A simple figure standing with its feet at (x, y)."""
    a = f"M{-9} -40L{-15} -22M9 -40L15 -22" if arms == "down" else "M-9 -40L-17 -54M9 -40L17 -54"
    d.add(f'<g transform="translate({x} {y:g}) scale({k})">' + P("M-5 -18V0M5 -18V0", s=NAVY, sw=6) + P(a, s=SKIN, sw=5) + R(-11, -44, 22, 28, shirt, 7) + C(0, -54, 9, SKIN) + P("M-9 -56a9 9 0 0 1 18 0z", NAVY) + "</g>")


def phone(d, x, y, w, h):
    d.add(R(x, y, w, h, NAVY, 9) + R(x + 6, y + 14, w - 12, h - 28, WHITE, 1))


# 1.1 where copy lives
d = D("where-copy-lives", "Copy is all around you"); y = d.y
d.add(R(20, y, 360, 232, SKY, 0) + R(20, y + 178, 360, 54, "#9aa5b1", 0) + P(f"M30 {y+206:g}H370", s=WHITE, sw=3).replace("/>", ' stroke-dasharray="16 12"/>'))
d.add(R(62, y + 84, 7, 96, "#6b7785") + R(142, y + 84, 7, 96, "#6b7785") + R(34, y + 16, 146, 72, NAVY, 5) + R(39, y + 21, 136, 62, WHITE, 0))
d.text(107, y + 47, "Soft bread,", 16, 1, NAVY, 130, "middle"); d.text(107, y + 67, "even on day four", 14, 0, NAVY, 130, "middle")
d.add(R(232, y + 74, 130, 106, "#e8d3b0", 3) + P(f"M224 {y+76:g}L238 {y+48:g}H356L370 {y+76:g}z", ROYAL) + R(246, y + 112, 46, 40, "#6d4c2f", 2) + R(310, y + 104, 36, 76, "#6d4c2f", 2))
d.text(297, y + 67, "Mama Joy Stores", 13, 1, WHITE, 120, "middle"); d.add(R(240, y + 84, 112, 17, WHITE, 3)); d.text(296, y + 97, "Open till 10pm", 13, 1, RED, 108, "middle")
d.add(R(44, y + 146, 150, 58, YEL, 10) + "".join(R(54 + i * 32, y + 153, 26, 18, "#cfe3f2", 3) for i in range(4)) + C(76, y + 206, 11, NAVY) + C(76, y + 206, 4, LINE) + C(162, y + 206, 11, NAVY) + C(162, y + 206, 4, LINE))
d.text(119, y + 191, "Learn to code", 13, 1, NAVY, 140, "middle")
person(d, 226, y + 214, GOLD, .95); d.add(R(238, y + 180, 9, 15, NAVY, 2))
d.dot(180, y + 18, 1); d.dot(362, y + 50, 2); d.dot(196, y + 150, 3); d.dot(252, y + 172, 4)
y += 254
for n, s in (("1", "Billboard: one benefit, read in two seconds"), ("2", "Shop sign: tells you why to come now"), ("3", "Bus side: a short invitation"), ("4", "Phone: adverts, messages and buttons")):
    d.dot(34, y, n); d.text(56, y + 5, s, 14, 0, INK, 320); y += 31
d.save(y - 24)

# 1.1 two flyers
d = D("two-flyers", "Same class, same price. Which one would you answer?"); y = d.y
d.text(105, y + 6, "Flyer A", 15, 1, MUTED, 160, "middle"); d.text(295, y + 6, "Flyer B", 15, 1, ROYAL, 160, "middle"); y += 18
d.add(R(20, y, 170, 286, "#f4f4f2", 6, "#b9bfc7") + R(210, y, 170, 286, NAVY, 6))
z = d.text(105, y + 60, "XYZ Tech Hub presents", 14, 0, INK, 140, "middle"); z = d.text(105, z + 12, "CODING BOOTCAMP 2026", 17, 1, INK, 144, "middle"); z = d.text(105, z + 22, "Venue: Ring Road", 14, 0, INK, 150, "middle"); d.text(105, z + 4, "Fee: \u20a645,000", 14, 0, INK, 150, "middle")
d.add(R(251, y + 18, 88, 56, WHITE, 5) + R(257, y + 24, 76, 44, "#cfe3f2", 2) + R(263, y + 30, 40, 6, ROYAL, 3) + R(263, y + 41, 62, 4, "#7f97b3", 2) + R(263, y + 49, 50, 4, "#7f97b3", 2) + R(263, y + 57, 24, 7, GOLD, 3) + P(f"M243 {y+76:g}H347L355 {y+84:g}H235z", "#c9d5e4"))
z = d.text(295, y + 108, "Build your first website in one weekend", 16, 1, WHITE, 150, "middle"); z = d.text(295, z + 2, "No experience needed. Laptop provided.", 13, 0, "#d8b55f", 150, "middle"); z = d.text(295, z + 2, "Sat\u2013Sun, Ring Road. \u20a645,000. 20 seats.", 13, 0, WHITE, 150, "middle")
d.add(R(224, y + 242, 142, 30, "#1f6b45", 8)); d.text(295, y + 262, "Reserve my seat", 13, 1, WHITE, 136, "middle")
y = d.text(20, y + 312, "A announces the event. B shows the reader what changes for them and what to do next.", 14, 0, INK, 360); d.save(y - 8)

# 1.3 iceberg
d = D("copy-iceberg", "What readers see is the tip of the work"); y = d.y
d.add(R(20, y, 360, 92, SKY, 0) + R(20, y + 84, 360, 262, WATER, 0) + R(20, y + 200, 360, 146, DEEP, 0) + P(f"M200 {y+14:g}L238 {y+58:g}L258 {y+84:g}H138L160 {y+48:g}z", WHITE, "#b7cde0", 1.5) + P(f"M138 {y+84:g}H258L330 {y+150:g}L306 {y+240:g}L226 {y+328:g}L170 {y+322:g}L92 {y+246:g}L70 {y+150:g}z", "#eef6fc", "#b7cde0", 1.5) + P(f"M20 {y+84:g}q15 -7 30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0", s=WHITE, sw=3))
d.text(199, y + 72, "The copy", 15, 1, NAVY, 100, "middle")
for k, (s, sz) in enumerate((("A clear brief", 15), ("Talking to real customers", 15), ("Product facts and proof", 15), ("20 rejected headlines", 15), ("Careful editing", 15))): d.text(200, y + 130 + k * 38, s, sz, 1, NAVY if k % 2 == 0 else ROYAL, 220, "middle")
y = d.text(20, y + 372, "If the copy will not come, the missing part is usually below the water.", 14, 0, INK, 360); d.save(y - 8)

# 2.1 a day
d = D("readers-day", "When could your message reach Chiamaka?"); y = d.y
d.add(P(f"M56 {y+18:g}V{y+330:g}", s=LINE, sw=5)); ev = (("6:30am", "Leaves home in a hurry", 0), ("12:30pm", "Quick lunch at her desk", 0), ("6:15pm", "In traffic, scrolling her phone", 1), ("7:10pm", "Home, tired. What is for dinner?", 0))
for k, (h, s, on) in enumerate(ev):
    c = y + 42 + k * 82; d.add(C(56, c, 30, CREAM if on else MIST, GOLD if on else LINE))
    if k == 0: d.add(P(f"M40 {c+2:g}L56 {c-14:g}L72 {c+2:g}", s=NAVY, sw=3) + R(45, c + 1, 22, 15, ROYAL, 1) + R(53, c + 6, 7, 10, WHITE))
    if k == 1: d.add(C(56, c, 15, WHITE, NAVY) + C(56, c, 9, GOLD) + P(f"M35 {c-10:g}V{c+12:g}M77 {c-10:g}V{c+12:g}", s=NAVY, sw=2.5))
    if k == 2: d.add(R(45, c - 19, 22, 38, NAVY, 4) + R(48, c - 14, 16, 26, "#cfe3f2", 1) + R(50, c - 10, 12, 8, GOLD, 1) + P(f"M50 {c+3:g}h12M50 {c+8:g}h8", s=ROYAL, sw=2))
    if k == 3: d.add(P(f"M42 {c-4:g}h28v9a9 9 0 0 1 -9 9h-10a9 9 0 0 1 -9 -9z", NAVY) + P(f"M36 {c-2:g}h6M70 {c-2:g}h6M50 {c-11:g}q-4 -5 0 -10M60 {c-11:g}q-4 -5 0 -10", s=NAVY, sw=2.5))
    d.text(104, c - 5, h, 15, 1, NAVY, 270); d.text(104, c + 15, s, 14, 0, INK, 270)
    if on: d.text(104, c + 34, "Best moment: she has time and a need", 13.5, 1, "#8a6a1c", 276)
y = d.text(20, y + 354, "A profile tells you who she is, and also when, where and how she reads.", 14, 0, INK, 360); d.save(y - 8)

# 2.2 feature and benefit
d = D("feature-to-benefit", "Sell what the feature makes possible"); y = d.y
d.text(20, y + 6, "Feature", 15, 1, MUTED, 120); d.text(174, y + 6, "Benefit", 15, 1, ROYAL, 200); y += 16
d.add(R(20, y, 110, 190, MIST, 0) + R(48, y + 52, 54, 84, WHITE, 8, NAVY, 3) + R(66, y + 44, 18, 9, NAVY, 2) + "".join(R(54, y + 116 - i * 19, 42, 14, "#1f6b45", 3) for i in range(4))); d.text(75, y + 164, "5,000mAh", 15, 1, NAVY, 100, "middle")
d.arrow(f"M134 {y+95:g}H166")
d.add(R(172, y, 208, 190, "#16294a", 0) + C(344, y + 34, 15, "#f5e6b8") + C(338, y + 30, 13, "#16294a") + "".join(C(a, y + b, 1.6, WHITE) for a, b in ((196, 24), (226, 46), (262, 20), (300, 52), (210, 70), (322, 84))) + R(172, y + 156, 208, 34, "#0c1930", 0) + R(196, y + 92, 46, 66, "#24406b") + R(204, y + 102, 10, 12, "#0c1930") + R(224, y + 102, 10, 12, "#0c1930") + R(330, y + 80, 36, 78, "#24406b"))
person(d, 284, y + 168, GOLD, 1.2); d.add(R(300, y + 118, 13, 22, "#cfe3f2", 2, WHITE) + P(f"M318 {y+116:g}q6 10 0 20M326 {y+111:g}q9 15 0 30", s="#d8b55f", sw=2.5))
y = d.text(20, y + 218, "\u201cStill on at 11pm, when you need to call for a ride home.\u201d", 15, 1, NAVY, 360); y = d.text(20, y + 2, "Few people want a number. They want what the number does at the moment they need it.", 14, 0, INK, 360); d.save(y - 8)

# 2.3 stairs
d = D("awareness-stairs", "Start at the reader's step, not at yours"); y = d.y
st = ("Unaware", "Knows the problem", "Knows the answer", "Knows you", "Ready")
for k, s in enumerate(st):
    x = 20 + k * 72; h = 52 + k * 40; d.add(R(x, y + 292 - h, 72, h, [MIST, "#d3e0ec", "#a9c1d9", ROYAL, NAVY][k])); 
    d.text(x + 36, y + 292 - h + 22, s, 13, 1, NAVY if k < 3 else WHITE, 66, "middle"); person(d, x + 36, y + 292 - h, GOLD if k == 4 else ROYAL if k < 3 else "#5b86b0", .9, "up" if k == 4 else "down")
y = d.text(20, y + 318, "Your opening should help a reader climb one step. A price shouted at the bottom stair is only noise.", 14, 0, INK, 360); d.save(y - 8)

# 3.1 billboards
d = D("clear-beats-clever", "You have two seconds as the car goes past"); y = d.y
for (a, b, ok) in (("Bake Your Way", "to the Top", 0), ("Birthday cakes, on time", "in Abuja", 1)):
    d.add(R(20, y, 360, 142, SKY, 0) + R(20, y + 112, 360, 30, "#9aa5b1") + R(76, y + 70, 7, 44, "#6b7785") + R(212, y + 70, 7, 44, "#6b7785") + R(34, y + 12, 226, 62, NAVY, 4) + R(39, y + 17, 216, 52, WHITE, 2))
    d.text(147, y + 40, a, 16, 1, NAVY, 212, "middle"); d.text(147, y + 60, b, 16, 1, NAVY, 212, "middle")
    d.add(P(f"M282 {y+124:g}v-14l12 -4l10 -14h34l12 14l14 4v14z", ROYAL if ok else "#6b7785") + P(f"M308 {y+104:g}l7 -9h20l8 9z", "#dcebf7") + C(300, y + 126, 8, NAVY) + C(348, y + 126, 8, NAVY) + R(284, y + 34, 84, 40, WHITE, 12, LINE) + P(f"M318 {y+74:g}l5 10l8 -10z", WHITE)); d.text(326, y + 59, "I'll call them" if ok else "A school?", 12.5, 1, "#1f7a44" if ok else RED, 82, "middle"); y += 154
y = d.text(20, y + 14, "Clever makes readers work. Clear lets them decide.", 14, 0, INK, 360); d.save(y - 8)

# 3.2 test chart
d = D("headline-test-chart", "A small test can fool you"); y = d.y
y = d.text(20, y + 4, "Clicks on two headlines (made-up figures for practice)", 13.5, 0, MUTED, 360) + 6
for k, (n, a, b, note) in enumerate((("100 people each", 7, 10, "3 clicks apart. This could easily be chance."), ("2,000 people each", 140, 200, "Same rates, far more people. Now trust it."))):
    d.text(20, y + 12, n, 15, 1, NAVY, 360); y += 22
    for lab, v, c in (("A", a, "#9fb3cc"), ("B", b, ROYAL)):
        w = v / 200 * 290; d.text(20, y + 17, lab, 15, 1, NAVY, 20); d.add(R(42, y, w, 24, c, 3)); d.text(48 + w, y + 17, str(v), 14, 1, NAVY, 40); y += 30
    y = d.text(20, y + 14, note, 14, 0, INK, 360) + 12
d.save(y - 16)

# 3.3 slide
d = D("slippery-slide", "Each sentence should carry the reader to the next"); y = d.y
d.add(R(20, y, 360, 300, SKY, 0) + R(20, y + 270, 360, 30, GRASS, 0) + P(f"M62 {y+70:g}V{y+272:g}M94 {y+70:g}V{y+272:g}", s="#6b7785", sw=5) + "".join(P(f"M62 {y+100+i*28:g}H94", s="#6b7785", sw=4) for i in range(6)) + P(f"M58 {y+70:g}H112C190 {y+80:g} 170 {y+190:g} 262 {y+222:g}S330 {y+262:g} 366 {y+262:g}", s=GOLD, sw=13))
person(d, 82, y + 66, ROYAL, .85, "up")
for x, yy, s, w in ((150, y + 62, "\u201cYou sold all day.\u201d", 200), (196, y + 122, "\u201cSo where is the money?\u201d", 180), (244, y + 172, "\u201cIt is in here somewhere.\u201d", 134)):
    d.text(x, yy, s, 14.5, 1, NAVY, w)
d.add(R(282, y + 226, 84, 26, ROYAL, 7)); d.text(324, y + 244, "Try it free", 13.5, 1, WHITE, 80, "middle")
y = d.text(20, y + 326, "Greetings, company history and long introductions are bumps. Readers stop on bumps.", 14, 0, INK, 360); d.save(y - 8)

# 4.1 curve
d = D("pas-feeling-curve", "What PAS does to the reader's feeling"); y = d.y
b = y + 196; d.add(R(40, y, 104, 196, MIST) + R(144, y, 104, 196, CREAM) + R(248, y, 132, 196, "#e4f1e8") + P(f"M40 {y:g}V{b:g}H380", s=NAVY, sw=1.6) + P(f"M44 {y+146:g}C100 {y+140:g} 120 {y+120:g} 150 {y+92:g}S225 {y+30:g} 248 {y+30:g}S300 {y+120:g} 376 {y+168:g}", s=ROYAL, sw=4))
for x, s in ((92, "Problem"), (196, "Agitate"), (314, "Solution")): d.text(x, b + 20, s, 14.5, 1, NAVY, 120, "middle")
d.add(f'<g transform="rotate(-90 30 {y+100:g})">' + outline("Worry", 30, y + 100, 13, 0, MUTED, "middle")[0] + "</g>"); d.text(50, y + 172, "\u201cThat's me\u201d", 13, 0, INK, 90); d.text(150, y + 22, "\u201cIt costs me\u201d", 13, 0, INK, 96); d.text(292, y + 40, "\u201cThere is a way\u201d", 13, 0, INK, 84)
y = d.text(20, b + 48, "This is a sketch, not measured data. Raise only the worry that is already real, then answer it fully.", 14, 0, INK, 360); d.save(y - 8)

# 4.2 scales
d = D("doubt-scales", "Proof must outweigh doubt"); y = d.y
d.add(P(f"M200 {y+40:g}V{y+216:g}M150 {y+220:g}H250", s=NAVY, sw=7) + P(f"M80 {y+34:g}L320 {y+74:g}", s=NAVY, sw=6) + C(200, y + 54, 9, GOLD) + P(f"M80 {y+34:g}L40 {y+118:g}H120zM320 {y+74:g}L262 {y+176:g}H378z", s="#6b7785", sw=1.8) + P(f"M32 {y+118:g}H128q-8 22 -48 22t-48 -22zM254 {y+176:g}H386q-10 24 -66 24t-66 -24z", ROYAL))
d.add(R(48, y + 92, 64, 25, "#f3dcdc", 4)); d.text(80, y + 109, "\u201cScam?\u201d", 13.5, 1, RED, 62, "middle")
for k, s in enumerate(("True review", "Demo video", "Refund terms")): yy = y + 150 - k * 27; d.add(R(268, yy, 104, 24, CREAM, 4, GOLD)); d.text(320, yy + 17, s, 13.5, 1, NAVY, 100, "middle")
y = d.text(20, y + 250, "One adjective weighs almost nothing. Real, checkable evidence tips the scale.", 14, 0, INK, 360); d.save(y - 8)

# 4.3 buttons
d = D("two-endings", "The last step decides the sale"); y = d.y
for x, head, c in ((20, "Leaves them guessing", RED), (210, "Makes it easy", "#1f7a44")): d.text(x + 85, y + 6, head, 14.5, 1, c, 170, "middle"); phone(d, x, y + 16, 170, 264)
z = d.text(38, y + 58, "Photography course", 15, 1, NAVY, 136); z = d.text(38, z + 8, "Contact us for the price and more information.", 14, 0, INK, 136)
for k, s in enumerate(("Submit", "Follow us", "Learn more")): d.add(R(38, y + 164 + k * 32, 134, 26, "#d5dae1", 6)); d.text(105, y + 182 + k * 32, s, 13.5, 0, INK, 130, "middle")
z = d.text(228, y + 58, "Phone photography", 15, 1, NAVY, 140); z = d.text(228, z + 4, "8 lessons, 4 live reviews", 14, 0, INK, 136); z = d.text(228, z + 6, "\u20a630,000", 20, 1, ROYAL, 136); d.text(228, z - 2, "7-day refund", 14, 0, INK, 136)
d.add(R(228, y + 212, 134, 36, "#1f6b45", 8)); d.text(295, y + 235, "Reserve my seat", 14.5, 1, WHITE, 130, "middle")
y = d.text(20, y + 306, "One price, one promise, one button.", 14, 0, INK, 360); d.save(y - 8)

# 5.1 rhythm: word counts of the two passages printed in the lesson
d = D("sentence-rhythm", "Good copy has a beat: count the words"); y = d.y
A = [14, 13, 14, 13]; B = [3, 5, 22, 2, 9]
for head, v, c in (("Every sentence the same length", A, "#9fb3cc"), ("Short, short, long, short", B, ROYAL)):
    d.text(20, y + 8, head, 15, 1, NAVY, 360); y += 38
    for k, n in enumerate(v): h = n * 4.4; x = 34 + k * 66; d.add(R(x, y + 100 - h, 46, h, c, 3)); d.text(x + 23, y + 96 - h, str(n), 13.5, 1, NAVY, 40, "middle")
    d.add(P(f"M20 {y+100:g}H380", s=NAVY, sw=1.4)); d.text(20, y + 118, "Words in each sentence", 13, 0, MUTED, 300); y += 142
y = d.text(20, y + 4, "Both passages are in this lesson. Read them aloud and you will hear the difference.", 14, 0, INK, 360); d.save(y - 8)

# 5.2 cutting
d = D("cut-the-words", "Same message, 35 fewer words"); y = d.y
for head, n, c in (("Before: 48 words", 48, "#c98f8f"), ("After: 13 words", 13, ROYAL)):
    d.text(20, y + 8, head, 15, 1, NAVY, 360); y += 20
    for i in range(n): d.add(R(20 + i % 12 * 30, y + i // 12 * 19, 24, 13, c, 3))
    y += (n + 11) // 12 * 19 + 18
y = d.text(20, y + 4, "Each block is one word of the delivery notice in this lesson.", 14, 0, INK, 360); d.save(y - 8)

# 5.2 model page
d = D("sales-page-map", "How the finished page is built"); y = d.y
sec = (("Headline", 46, NAVY, WHITE, "Stops the right parent"), ("Problem", 50, MIST, NAVY, "Shows you understand"), ("What happens", 62, WHITE, NAVY, "Turns features into benefits"), ("Proof", 54, CREAM, NAVY, "Answers \u201cDoes it work?\u201d"), ("Offer and price", 58, WHITE, NAVY, "Hides nothing"), ("Questions", 52, MIST, NAVY, "Removes the last doubts"), ("Book a free visit", 40, "#1f6b45", WHITE, "Asks for one action"))
H = sum(s[1] for s in sec) + 6 * 6; phone(d, 20, y, 176, H + 36); yy = y + 18
for n, h, f, c, w in sec:
    d.add(R(32, yy, 152, h, f, 0, "#b9c3cf")); d.text(42, yy + 20, n, 14, 1, c, 136)
    if h > 48 and f != "#1f6b45": d.add(R(42, yy + 29, 118, 4, "#b9c8d8", 2) + (R(42, yy + 38, 88, 4, "#b9c8d8", 2) if h > 50 else ""))
    d.arrow(f"M226 {yy + h/2:g}H199"); ls = d.lines(w, 14, 0, 146); d.text(234, yy + h / 2 + 5 - (len(ls) - 1) * 9, w, 14, 0, INK, 146); yy += h + 6
d.save(y + H + 36)
