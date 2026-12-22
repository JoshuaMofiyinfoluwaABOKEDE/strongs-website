"""Lesson pictures for Conversion Copywriting. Run: python3 scripts/drawings/conversion-copywriting.py"""
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("conversion-copywriting")
GREY, RULE, STEEL, PALE, MID, OCHRE = "#8a95a3", "#d3dae2", "#b9c8d8", "#f3ead0", "#54728c", "#7a5a10"


def axes(d, y, b, up="", x0=44, x1=380):
    d.add(P(f"M{x0} {y:g}V{b:g}H{x1}", s=NAVY, sw=1.4))
    if up: d.text(x0, y - 8, up, 12.5, 0, MUTED, 320)


def end(d, y, s):
    d.save(d.text(20, y, s, 14, 0, INK, 360) - 8)


def dash(p, c=GREY, sw=1.6, a="6 5"):
    return P(p, s=c, sw=sw).replace("/>", f' stroke-dasharray="{a}"/>')


# 1.1
d = D("one-more-dot", "One more dot"); y = d.y
for i, (h, n, s) in enumerate((("3%", 3, "60 enrol"), ("4%", 4, "80 enrol"))):
    x = 20 + i * 192; d.text(x, y + 8, h, 20, 1, NAVY, 80); d.text(x + 168, y + 8, s, 14, 0, INK, 100, "end")
    for k in range(100): d.add(C(x + 8 + (k % 10) * 17, y + 32 + (k // 10) * 17, 5.6, GOLD if k < n else WHITE, NAVY if k < n else GREY))
end(d, y + 224, "Each dot is 20 visitors out of 2,000. One more dot is 20 more students, a third more than before.")

# 1.2
d = D("what-they-said", "What they said, what we said"); y = d.y
for s, a, b in (("\u201cI do not know where to start\u201d", 52, 1), ("\u201cData is expensive\u201d", 38, 0), ("\u201cWill it work offline?\u201d", 33, 0), ("\u201cThe teacher is too fast\u201d", 23, 1), ("\u201cMy grades are poor\u201d", 14, 9)):
    d.text(20, y + 6, s, 14.5, 1, NAVY, 360); d.add(R(20, y + 15, a * 5.4, 18, ROYAL)); d.text(26 + a * 5.4, y + 29, str(a), 14, 1, NAVY, 40)
    if b: d.add(R(20, y + 36, b * 20, 18, GOLD, 0, NAVY, .8))
    else: d.add(P(f"M20 {y+36:g}v18", s=OCHRE, sw=2))
    d.text(26 + b * 20, y + 50, str(b), 14, 1, OCHRE, 40); y += 74
d.add(R(20, y - 4, 14, 14, ROYAL) + R(20, y + 20, 14, 14, GOLD)); d.text(42, y + 8, "Customers who mentioned it, of 160", 14, 0, INK, 330); d.text(42, y + 32, "Lines about it on the website", 14, 0, INK, 330); d.save(y + 32)

# 1.3
d = D("four-promises", "Four promises, two pages"); y = d.y
def tagged(d, x, y, parts, size=14, w=320):
    """Draws words in order; a part with a number is underlined and numbered."""
    x0 = x
    for s, n in parts:
        ww = width(s, size, 1 if n else 0)
        if x + ww + (18 if n else 0) > x0 + w: x = x0; y += 27
        d.text(x, y, s, size, 1 if n else 0, NAVY if n else INK, 340)
        if n: d.add(P(f"M{x} {y+5:g}h{ww:g}", s=GOLD, sw=2.6)); d.add(C(x + ww + 9, y - 6, 7, WHITE, NAVY)); d.text(x + ww + 9, y - 2, str(n), 10.5, 1, NAVY, 14, "middle"); ww += 18
        x += ww + 5
    return y
for h, c, parts, note, nc in (("The advert", NAVY, (("Learn Excel", 1), ("in 14 days.", 2), ("\u20a69,900.", 3), ("Certificate included.", 4)), "", INK), ("Page A", RED, (("Welcome to SkillUp Academy, Africa\u2019s", 0), ("leading online learning platform.", 0), ("Explore 200+ courses.", 0)), "0 of 4 kept", RED), ("Page B", ROYAL, (("Learn Excel", 1), ("in 14 days.", 2), ("\u20a69,900,", 3), ("certificate included.", 4)), "4 of 4 kept", ROYAL)):
    d.text(20, y + 6, h, 14.5, 1, c, 160)
    if note: d.text(380, y + 6, note, 14, 1, nc, 140, "end")
    at = len(d.e); z = tagged(d, 36, y + 44, parts); bt = z + 18
    if h != "The advert":
        d.rect(36, bt, 150, 32, NAVY if h == "Page B" else GREY, NAVY if h == "Page B" else GREY); d.text(111, bt + 21, "Enrol for \u20a69,900" if h == "Page B" else "Explore", 13, 1, WHITE, 146, "middle"); bt += 46
    d.e.insert(at, R(20, y + 16, 360, bt - y - 16, PALE if h == "The advert" else WHITE, 0, NAVY, 1.4)); y = bt + 28
d.save(y - 26)

# 2.1
d = D("after-five-seconds", "After five seconds"); y = d.y
for h, u, l in (("\u201cPayday, reimagined.\u201d", 2, 7), ("\u201cPay your staff on time, in 10 minutes.\u201d", 9, 6)):
    d.text(20, y + 6, h, 15.5, 1, NAVY, 360); y += 38
    for s, n, c in (("Could say what it offers", u, ROYAL), ("Liked it", l, GOLD)):
        d.text(20, y + 5, s, 14, 0, INK, 170)
        for i in range(10): d.add(C(196 + i * 16, y, 6, c if i < n else WHITE, NAVY if i < n else GREY))
        d.text(380, y + 5, str(n), 15, 1, NAVY, 30, "end"); y += 28
    y += 20
end(d, y + 2, "Each circle is one person of ten. Ask \u201cWhat do they sell?\u201d and not \u201cDo you like it?\u201d")

# 2.2
d = D("where-worry-peaks", "Where worry peaks"); y = d.y + 22; b = y + 190; axes(d, y, b, "Worry")
X = lambda i: 66 + i * 58; v = (150, 96, 126, 34, 92, 168)
d.add(P("M" + "L".join(f"{X(i)} {y+q:g}" for i, q in enumerate(v)), s=ROYAL, sw=3)); d.add(dash(f"M{X(1)} {y+96:g}L{X(3)} {y+34:g}", GREY, 1.4))
for i, q in enumerate(v): d.dot(X(i), y + q, i + 1, r=12)
y = b + 32
for i, (h, s) in enumerate((("The product", ""), ("Her phone number", ""), ("", "\u201cSo that the driver can find you.\u201d"), ("Payment", ""), ("", "\u201cYou pay \u20a67,400, and nothing more.\u201d"), ("Confirmation", "\u201cTerna is on his way.\u201d")), 1):
    d.dot(32, y - 5, i, r=11.5)
    if h: d.text(52, y, h, 14, 1, NAVY, 160)
    if s: d.text(52 if not h else 160, y, s, 14, 0, ROYAL, 330)
    y += 28
d.save(y - 18)

# 2.3
d = D("twenty-four-jams", "Twenty-four jams, or six?"); y = d.y
for h, st, bu in (("24 kinds", 60, 3), ("6 kinds", 40, 30)):
    d.text(20, y + 6, h, 16, 1, NAVY, 200); y += 34
    for s, n, c, m in (("Stopped to look", st, STEEL, "of 100 who passed"), ("Of those, bought", bu, ROYAL, "% of those who stopped")):
        d.text(20, y, s, 14, 0, INK, 130); d.add(R(140, y - 14, max(n * 2.6, 3), 20, c, 0, NAVY, .8)); d.text(140 + n * 2.6 + 8, y + 1, f"{n}%", 14.5, 1, NAVY, 50); y += 30
    y += 18
end(d, y, "Of 1,000 people passing: about 18 buyers at the large table, and 120 at the small one.")

# 3.1
d = D("where-they-leave", "Where do they leave?"); y = d.y; prev = 0
for s, n, p, note in (("Saw the page", 800, "", ""), ("Began the form", 200, "25%", "many were only looking"), ("Reached payment", 120, "60%", ""), ("Paid", 48, "40%", "these had decided")):
    if p:
        c = RED if s == "Paid" else MUTED; d.add(P(f"M30 {y-16:g}v20", s=c, sw=1.6) + P(f"M25 {y-2:g}l5 7l5 -7", s=c, sw=1.6)); d.text(46, y - 1, p + " go on", 14, 1, c, 110)
        if note: d.text(130, y - 1, note, 13.5, 0, c, 240)
        y += 18
    d.add(R(20, y, n * .45, 34, NAVY if s != "Paid" else GOLD, 0, NAVY, 1)); d.text(20 + n * .45 + 8 if n < 500 else 30, y + 22, s if n > 500 else f"{s}: {n}", 14.5, 1, WHITE if n > 500 else NAVY, 260)
    if n > 500: d.text(370, y + 22, str(n), 15, 1, WHITE, 60, "end")
    y += 56
end(d, y + 8, "Start with the people who said yes and were then turned away.")

# 3.2
d = D("the-price-that-grew", "The price that grew"); y = d.y
for h, vals, c in (("Told at the end", (15000, 15000, 15000, 18700), RED), ("Told at the start", (18700,) * 4, ROYAL)):
    d.text(20, y + 6, h, 14.5, 1, c, 300); b = y + 134
    for i, v in enumerate(vals):
        x = 24 + i * 92; k = v / 18700 * 84; base = 15000 / 18700 * 84; d.add(R(x, b - min(k, base), 70, min(k, base), STEEL, 0, NAVY, 1))
        if v > 15000: d.add(R(x, b - k, 70, k - base, GOLD, 0, NAVY, 1))
        d.text(x + 35, b - k - 8, f"\u20a6{v:,}", 13.5, 1, RED if (h.endswith("end") and i == 3) else NAVY, 84, "middle"); d.text(x + 35, b + 17, ("Bag", "Basket", "Address", "Pay")[i], 13, 0, INK, 80, "middle")
    d.add(P(f"M20 {b:g}H376", s=NAVY, sw=1.2)); y = b + 50
d.add(R(20, y - 14, 14, 14, STEEL, 0, NAVY, 1) + R(150, y - 14, 14, 14, GOLD, 0, NAVY, 1)); d.text(42, y - 2, "The bag", 14, 0, INK, 100); d.text(172, y - 2, "Delivery and fee, \u20a63,700", 14, 0, INK, 210)
d.save(y)

# 3.3
d = D("the-first-day", "The first day"); y = d.y + 22; b = y + 190; axes(d, y, b, "Still studying, of 100")
X = lambda w: 52 + w * 38; Y = lambda v: b - v * 1.75
A, B = (100, 88, 79, 73, 69, 65, 62, 60, 58), (100, 46, 30, 22, 17, 14, 12, 10, 9)
for vals, c in ((A, ROYAL), (B, GOLD)): d.add(P("M" + "L".join(f"{X(i)} {Y(v):g}" for i, v in enumerate(vals)), s=c, sw=3)); d.text(X(8) + 4, Y(vals[-1]) - 10, str(vals[-1]), 15, 1, NAVY, 40, "middle")
d.text(X(2) + 10, Y(79) - 14, "Finished lesson one on day one", 13.5, 1, ROYAL, 230); d.text(X(2) + 16, Y(30) - 8, "Did not", 13.5, 1, OCHRE, 100)
for w in (0, 2, 4, 6, 8): d.text(X(w), b + 18, str(w), 12.5, 0, INK, 30, "middle")
d.text(380, b + 36, "weeks", 12.5, 0, MUTED, 60, "end")
end(d, b + 62, "Write the first screen as if you had one day. For most people, you do.")

# 4.1
r = random.Random(3); a = c = 0; ra, rb = [], []
for day in range(1, 22):
    a += sum(r.random() < .05 for _ in range(60)); c += sum(r.random() < .05 for _ in range(60)); ra.append(100 * a / (60 * day)); rb.append(100 * c / (60 * day))
d = D("the-same-page-twice", "Which version is winning?"); y = d.y + 22; b = y + 200; axes(d, y, b, "Sign-up rate so far"); top = max(ra + rb) * 1.06; X = lambda i: 52 + (i - 1) * 16; Y = lambda v: b - v / top * 196
for vals, col in ((rb, GOLD), (ra, ROYAL)): d.add(P("M" + "L".join(f"{X(i+1)} {Y(v):.1f}" for i, v in enumerate(vals)), s=col, sw=3))
d.add(dash(f"M{X(3)} {y:g}V{b:g}", RED, 1.5)); d.text(X(3) + 8, y + 12, "Day 3: \u201cB is winning! Stop!\u201d", 13.5, 1, RED, 260)
d.text(X(6) + 6, Y(rb[5]) - 12, "B", 16, 1, OCHRE, 30); d.text(X(6) + 2, Y(ra[5]) + 24, "A", 16, 1, ROYAL, 30)
for v in (2, 4, 6, 8):
    if v < top: d.text(38, Y(v) + 4, f"{v}%", 12, 0, INK, 34, "end")
for i in (1, 7, 14, 21): d.text(X(i), b + 18, str(i), 12.5, 0, INK, 30, "middle")
d.text(380, b + 36, "day", 12.5, 0, MUTED, 40, "end"); print("   day 3", ra[2], rb[2], "day 21", ra[-1], rb[-1])
end(d, b + 62, "Neither. A and B were the same page. Sixty visitors a day saw each one, and chance did the rest.")

# 4.2
d = D("five-people", "How many people must you watch?"); y = d.y + 22; b = y + 190; axes(d, y, b, "Problems found"); X = lambda n: 44 + n * 21.6; Y = lambda p: b - p * 1.8; f = lambda n: 100 * (1 - .69 ** n)
d.add(dash(f"M44 {Y(100):g}H380", RULE, 1.2, "4 4") + dash(f"M{X(5):g} {b:g}V{Y(f(5)):g}H44", GOLD, 1.8) + P("M" + "L".join(f"{X(n/4):.1f} {Y(f(n/4)):.1f}" for n in range(0, 61)), s=ROYAL, sw=3))
for n in (1, 2, 3, 5, 8, 15): d.add(C(X(n), Y(f(n)), 4, WHITE, ROYAL)); d.text(X(n) + (6 if n < 8 else 0), Y(f(n)) + (18 if n < 15 else 20), f"{f(n):.0f}%" if n < 15 else "almost all", 13.5, 1, NAVY, 80, "start" if n < 8 else "middle" if n < 15 else "end"); d.text(X(n), b + 18, str(n), 13, 0, INK, 30, "middle")
d.text(380, b + 36, "people tested", 12.5, 0, MUTED, 120, "end")
end(d, b + 62, "Watch five, repair what they found, and watch five more. That beats watching ten at once.")

# 4.3
d = D("count-them-in-march", "Count them again in March"); y = d.y
for h, n, m, c in (("The honest page", 100, 60, ROYAL), ("The page with a hidden charge", 130, 39, RED)):
    d.text(20, y + 6, h, 14.5, 1, c, 330); y += 18
    for s, v, f_ in (("January", n, STEEL), ("March", m, c)): d.text(20, y + 21, s, 14, 0, INK, 70); d.add(R(92, y + 3, v * 1.9, 26, f_, 0, NAVY, 1)); d.text(92 + v * 1.9 + 8, y + 22, str(v), 15, 1, NAVY, 40); y += 35
    y += 22
end(d, y + 6, "30 more people joined through the second page. 21 fewer stayed, and the rest told their friends.")
