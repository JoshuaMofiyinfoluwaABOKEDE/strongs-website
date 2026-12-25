"""Lesson pictures for Visual Rhetoric. Run: python3 scripts/drawings/visual-rhetoric.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("visual-rhetoric")

import math

def chair(d, x, y, k=1.0, c=NAVY, sw=2.4):
    """A plain wooden chair in line, with its feet at (x, y)."""
    d.add(P(f"M{x} {y}V{y-92*k}M{x+44*k} {y-6*k}V{y-46*k}M{x+12*k} {y-10*k}V{y-46*k}M{x+56*k} {y-14*k}V{y-54*k}M{x} {y-46*k}H{x+44*k}L{x+56*k} {y-54*k}H{x+12*k}zM{x} {y-92*k}L{x+12*k} {y-100*k}V{y-54*k}M{x} {y-80*k}L{x+12*k} {y-88*k}M{x} {y-66*k}L{x+12*k} {y-74*k}", s=c, sw=sw * max(k, .7)))

def drip(d, x, y, k=1.0, c=NAVY):
    d.add(P(f"M{x} {y}V{y-150*k}M{x-14*k} {y}H{x+14*k}M{x} {y-150*k}q0 -8 {-10*k:g} -8t{-10*k:g} 8", s=c, sw=2.2 * max(k, .7)) + P(f"M{x-28*k:g} {y-142*k:g}h16v34q0 6 -8 8q-8 -2 -8 -8z".replace("h16", f"h{16*k:g}").replace("v34", f"v{34*k:g}").replace("q0 6 -8 8q-8 -2 -8 -8", f"q0 {6*k:g} {-8*k:g} {8*k:g}q{-8*k:g} {-2*k:g} {-8*k:g} {-8*k:g}"), "none", c, 2 * max(k, .7)) + P(f"M{x-20*k:g} {y-100*k:g}q2 {30*k:g} {-10*k:g} {60*k:g}", s=c, sw=1.4))

d = D("two-posters-one-wall", "Two posters on one wall"); y = d.y + 4
d.add(R(20, y, 172, 236, WHITE, 0, NAVY, 1.8) + R(208, y, 172, 236, PALE, 0, NAVY, 1.8)); d.add(C(106, y + 22, 11, "none", NAVY)); d.add("".join(R(32, y + 44 + i * 9, 148 * (.6 if i % 5 == 4 else 1), 3.4, "#aab4c0") for i in range(20)))
d.text(294, y + 32, "Second visit.", 16.5, 1, NAVY, 160, "middle"); d.text(294, y + 55, "Second shield.", 16.5, 1, NAVY, 160, "middle"); person(d, 290, y + 184, ROYAL, 1.7); bust(d, 316, y + 128, OCHRE, 7); d.text(294, y + 220, "Today.", 20, 1, OCHRE, 120, "middle")
d.text(106, y + 260, "A: 180 words", 14.5, 1, NAVY, 160, "middle"); d.text(294, y + 260, "B: five words", 14.5, 1, NAVY, 160, "middle"); end(d, y + 288, "A knows more. B will bring more mothers through the door.")

d = D("three-signs-for-water", "Three signs for water"); y = d.y + 6
for x, t, s in ((74, "Icon", "it looks like it"), (200, "Index", "water made it"), (326, "Symbol", "we agreed on it")): d.add(R(x - 56, y, 112, 118, WHITE, 0, NAVY, 1.4)); d.text(x, y + 144, t, 15.5, 1, NAVY, 110, "middle"); d.text(x, y + 165, s, 14, 0, INK, 116, "middle")
d.add(P(f"M40 {y+36}h40q18 0 18 18v12h-14v-10q0 -6 -6 -6h-38zM58 {y+36}v-10M48 {y+24}h20", STEEL, NAVY, 2) + P(f"M91 {y+78}q-9 13 0 18q9 -5 0 -18z", ROYAL))
d.add(f'<g transform="rotate(12 200 {y+60})"><ellipse cx="200" cy="{y+50}" rx="15" ry="23" fill="{STEEL}" stroke="{NAVY}" stroke-width="1.5"/><ellipse cx="203" cy="{y+90}" rx="10" ry="13" fill="{STEEL}" stroke="{NAVY}" stroke-width="1.5"/>' + "".join(f'<circle cx="{188+i*7}" cy="{y+22+abs(i-1)*2.4:g}" r="{4.6-i*.6:g}" fill="{STEEL}" stroke="{NAVY}" stroke-width="1.3"/>' for i in range(5)) + "</g>")
d.text(326, y + 54, "H\u2082O" if ord("\u2082") in GLYPHS[1][1] else "water", 22, 1, NAVY, 100, "middle"); d.text(326, y + 86, "omi", 18, 0, INK, 100, "middle"); end(d, y + 192)

d = D("what-is-each-flyer-made-of", "What is each flyer made of?"); y = d.y + 4
for t, rows in (("Flyer 1", (("Trust", 0, ""), ("Feeling", 230, "a weeping face"), ("Proof", 0, ""))), ("Flyer 2", (("Trust", 200, "names, and a number"), ("Feeling", 190, "Mama Ebun\u2019s hymn"), ("Proof", 210, "\u20a64,000; 186 people")))):
    d.text(20, y + 8, t, 16, 1, NAVY); y += 22
    for a, w, s in rows:
        d.text(20, y + 20, a, 14.5, 0, INK, 80)
        if w: d.add(R(96, y + 2, w, 26, RED if t == "Flyer 1" else GOLD if a == "Trust" else STEEL, 0, NAVY, 1.2)); d.text(106, y + 20, s, 14.5, 1, WHITE if t == "Flyer 1" else NAVY, w)
        else: d.text(96, y + 20, "nothing", 14.5, 0, RED, 100)
        y += 34
    y += 14
end(d, y - 2)

d = D("one-hall-two-frames", "One hall, two frames"); y = d.y + 8
d.add(R(20, y, 360, 226, PALE, 0, NAVY, 1.6))
for r in range(5):
    for c in range(8): x = 52 + c * 38; q = y + 30 + r * 40; d.add(C(x, q, 11, NAVY if r < 2 else WHITE, NAVY))
d.add(R(32, y + 10, 306, 80, "none", 0, GOLD, 5)); y += 226
d.text(20, y + 26, "In the gold frame: \u201cA full house!\u201d", 15, 1, OCHRE); d.text(20, y + 50, "In the whole hall: sixteen seats of forty.", 15, 0, INK); end(d, y + 78, "The photograph is real. Ask what is beyond the edge.")

d = D("what-the-photocopier-does", "After the photocopier"); y = d.y + 8
d.text(110, y + 4, "On the screen", 14.5, 1, NAVY, 160, "middle"); d.text(294, y + 4, "On a cheap copy", 14.5, 1, NAVY, 160, "middle"); y += 16
def cell(x, y): d.add(R(x, y, 172, 50, WHITE, 0, "#aab4c0", 1.2))
for k in range(4):
    cell(24, y); cell(208, y)
    if k == 0: d.text(110, y + 32, "Town meeting", 18, 1, "#ecd25a", 160, "middle"); d.text(294, y + 32, "Town meeting", 18, 1, "#f1f1ee", 160, "middle")
    if k == 1: d.add(R(40, y + 12, 62, 26, "#4d8a57") + R(116, y + 12, 62, 26, "#b0443c") + R(224, y + 12, 62, 26, "#8d8d8d") + R(300, y + 12, 62, 26, "#858585"))
    if k == 2: [(d.text(x + 47, y + 32, "Pass", 17, 1, NAVY if x < 200 else INK, 70, "middle"), d.text(x + 123, y + 32, "Fail", 17, 1, NAVY if x < 200 else INK, 70, "middle")) for x in (24, 208)]
    if k == 3: d.text(110, y + 33, "Town meeting", 19, 1, "#111111", 164, "middle"); d.text(294, y + 33, "Town meeting", 19, 1, "#111111", 164, "middle")
    y += 58
end(d, y + 16, "Which was the pass, in the second row? A word would have told you.")

d = D("the-health-day-flyer", "Before, and after"); y = d.y + 20; h = 250
d.text(105, y - 6, "Before", 15, 1, NAVY, 160, "middle"); d.text(295, y - 6, "After", 15, 1, NAVY, 160, "middle"); y += 6
d.add(R(20, y, 170, h, WHITE, 0, NAVY, 1.6) + R(210, y, 170, h, WHITE, 0, NAVY, 1.6))
B = {1: (60, y + 116, 90, 36), 2: (48, y + 62, 114, 26), 3: (28, y + 12, 58, 20), 4: (112, y + 218, 70, 20), 5: (170, y + 60, 12, 120)}
A = {1: (222, y + 14, 146, 56), 2: (222, y + 86, 120, 44), 3: (222, y + 146, 100, 12), 4: (222, y + 172, 84, 18), 5: (222, y + 226, 74, 12)}
for q, c, cc in ((B, STEEL, RED), (A, STEEL, GOLD)):
    for n, (x, yy, w, hh) in q.items(): d.add(R(x, yy, w, hh, GOLD if (q is A and n == 1) or (q is B and n == 5) else c, 0, NAVY, 1.1))
    pts = [(x + min(w / 2, 14) if q is A else x + w / 2, yy + hh / 2) for x, yy, w, hh in (q[i] for i in range(1, 6))]; d.add(P("M" + "L".join(f"{a:g} {b:g}" for a, b in pts), s=cc if q is B else OCHRE, sw=1.8))
    for n, (a, b) in enumerate(pts, 1): d.add(C(a, b, 9.5, WHITE, NAVY)); d.text(a, b + 4.6, str(n), 12.5, 1, NAVY, 20, "middle")
y += h + 24
end(d, key(d, y, (GOLD, "\u201cFree blood pressure and eye tests\u201d")) - 6, "Before: tiny, down the edge. After: the first thing that you see.")

d = D("five-questions-for-a-picture", "\u201cOur town, this morning!\u201d"); y = d.y + 4
d.add(R(20, y, 360, 200, "#dfe4e8", 0, NAVY, 1.6) + R(34, y + 34, 96, 96, WHITE, 0, NAVY, 1.4) + R(40, y + 44, 84, 20, STEEL, 0, NAVY, 1) + R(60, y + 82, 30, 48, MIST, 0, NAVY, 1.1) + R(21, y + 130, 358, 69, "#9fb0bf"))
d.text(82, y + 59, "BAKKERIJ", 13, 1, NAVY, 80, "middle"); d.add(P(f"M182 {y+138}v-18q0 -8 8 -8h12l12 -20h44l16 20h14q8 0 8 8v18z", GREY, NAVY, 1.5) + R(216, y + 122, 46, 14, WHITE, 0, NAVY, 1)); d.text(239, y + 133, "7-KLD-42", 9.5, 1, NAVY, 46, "middle")
d.add(P(f"M340 {y+132}V{y+60}M340 {y+92}L320 {y+66}M340 {y+84}L360 {y+56}M340 {y+72}L330 {y+46}M340 {y+66}L350 {y+40}", s="#3d2b22", sw=3)); [d.add(P(f"M{30+i*46} {y+150+i%3*14}q10 -5 20 0t20 0", s=WHITE, sw=1.6)) for i in range(7)]
d.add(P(f"M130 {y+130}L176 {y+168}H90L60 {y+130}z", "#7f8f9e"))
for n, (a, b) in enumerate(((132, y + 160), (239, y + 106), (118, y + 38), (362, y + 38), (362, y + 184)), 1): d.add(C(a, b, 10.5, GOLD, NAVY)); d.text(a, b + 5, str(n), 13.5, 1, NAVY, 20, "middle")
y += 226
end(d, notes(d, y, "Long shadows: is it really nine o\u2019clock?", "The number plate: from which country?", "The shop sign: in what language?", "Bare trees: in which season?", "No name. Who took it, and when?", size=14.5) - 6)

d = D("twice-as-much", "Which one shows double?"); y = d.y + 6; b = y + 136
d.add(R(24, b - 58, 58, 58, STEEL, 0, NAVY, 1.4) + R(92, b - 116, 116, 116, "#d9b0b0", 0, NAVY, 1.4)); d.add(P(f"M92 {b-58}H208M150 {b-116}V{b}", s=NAVY, sw=.9))
d.add(R(236, b - 58, 42, 58, STEEL, 0, NAVY, 1.4) + R(300, b - 58, 42, 58, GOLD, 0, NAVY, 1.4) + R(344, b - 58, 42, 58, GOLD, 0, NAVY, 1.4)); hline(d, 12, b, 214, NAVY, 1.8); hline(d, 228, b, 390, NAVY, 1.8)
d.text(53, b + 20, "last year", 13.5, 0, INK, 70, "middle"); d.text(150, b + 20, "this year", 13.5, 0, INK, 80, "middle"); d.text(257, b + 20, "last year", 13.5, 0, INK, 64, "middle"); d.text(343, b + 20, "this year", 13.5, 0, INK, 80, "middle")
d.text(112, b + 48, "No: four times the paper", 14.5, 1, RED, 196, "middle"); d.text(308, b + 48, "Yes: two for one", 14.5, 1, OCHRE, 160, "middle"); end(d, b + 78, "Twice as tall and twice as wide is four times as large. Repeat the picture; do not swell it.")

NR = ((1.4, 0), (6.2, 0), (4.7, 0), (150, 0), (328.5, .4), (312.2, 32.1), (197, 51.7), (340.6, 115.8), (631.5, 41.7), (1022.8, 30.7), (822.8, 16.3), (480.3, 12.8), (177.5, 17.9), (171.8, 16.6), (247.6, 64.5), (107.5, 37.7), (129.9, 44.1), (47.5, 69.4), (32.8, 13.6), (56.4, 10.5), (25.3, 5), (11.4, .5), (6.6, 0), (3.9, 0))
d = D("nightingales-diagram", "Causes of death in the army"); y = d.y + 6; K = 148 / math.sqrt(1022.8)
def wheel(cx, cy, rows, names):
    for i, (a, w) in enumerate(rows):
        t0 = math.radians(180 + i * 30); t1 = t0 + math.radians(30)
        for v, c in sorted(((a, "#8fb0cc"), (w, RED)), reverse=True):
            r = K * math.sqrt(v)
            if r > .8: d.add(P(f"M{cx} {cy}L{cx+r*math.cos(t0):.1f} {cy+r*math.sin(t0):.1f}A{r:.1f} {r:.1f} 0 0 1 {cx+r*math.cos(t1):.1f} {cy+r*math.sin(t1):.1f}z", c, NAVY, .9))
        if names[i]: r = max(K * math.sqrt(max(a, w)), 20) + 11; m = (t0 + t1) / 2; d.text(cx + r * math.cos(m), cy + r * math.sin(m) + 4, names[i], 12, 0, INK, 60, "middle")
M = "Apr May Jun Jul Aug Sep Oct Nov Dec Jan Feb Mar".split()
d.text(20, y + 8, "April 1854 to March 1855", 15, 1, NAVY); wheel(214, y + 110, NR[:12], ["", "", "", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]); y += 284
d.text(20, y + 8, "April 1855 to March 1856", 15, 1, NAVY); wheel(200, y + 106, NR[12:], ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "", "", "", "", "", ""]); y += 190
end(d, key(d, y, ("#8fb0cc", "died of disease"), (RED, "died of wounds")) - 8, "Both wheels are drawn to one scale. The hospitals were cleaned between them.")

d = D("someone-is-waiting", "One message, three distances"); y = d.y + 6
d.add(R(20, y, 168, 232, WHITE, 0, NAVY, 1.8)); d.text(104, y + 30, "Someone is", 16, 1, NAVY, 150, "middle"); d.text(104, y + 51, "waiting for", 16, 1, NAVY, 150, "middle"); d.text(104, y + 72, "a stranger.", 16, 1, NAVY, 150, "middle"); chair(d, 62, y + 188, .8); drip(d, 142, y + 188, .62); d.add(R(20, y + 196, 168, 36, NAVY)); d.text(104, y + 219, "Give blood.", 15, 1, WHITE, 150, "middle")
d.add(R(222, y, 118, 160, WHITE, 0, NAVY, 1.6)); chair(d, 234, y + 48, .36); d.text(262, y + 26, "One hour.", 11.5, 1, NAVY, 76); d.text(262, y + 41, "One person", 11.5, 1, NAVY, 76)
for i, s in enumerate(("Who can give?", "Does it hurt?", "What to bring?")): d.text(232, y + 70 + i * 26, s, 11, 1, OCHRE, 100); d.add(R(232, y + 75 + i * 26, 96, 3, "#c3ccd6") + R(232, y + 81 + i * 26, 70, 3, "#c3ccd6"))
d.text(232, y + 151, "0800 000 0000", 11, 1, NAVY, 100); d.add(R(208, y + 176, 172, 96, NAVY)); d.text(294, y + 226, "11", 40, 1, WHITE, 80, "middle"); d.add(R(236, y + 244, 116, 4, "#8fa1b8") + R(256, y + 253, 76, 4, "#8fa1b8"))
y += 300
for a, s in (("Poster", "five metres, three seconds"), ("Flyer", "in the hand, thirty seconds"), ("Slide", "across a room, while she speaks")): d.text(20, y, a, 15, 1, OCHRE, 70); d.text(92, y, s, 14.5, 0, INK, 290); y += 25
end(d, y)

d = D("one-bench-four-stories", "One bench, four stories"); y = d.y + 6; q = y + 96
d.add(R(110, q, 180, 122, WHITE, 0, NAVY, 1.6) + R(126, q + 16, 96, 92, STEEL, 0, NAVY, 1.2) + "".join(P(f"M126 {q+28+i*12}H222", s=NAVY, sw=.8) for i in range(7)) + P(f"M228 {q+88}H282M234 {q+88}V{q+108}M276 {q+88}V{q+108}", s=NAVY, sw=3)); hline(d, 110, q + 108, 290, NAVY, 1.4); bust(d, 255, q + 84, OCHRE, 11)
for x, yy, s in ((104, y, "\u201cSales have fallen by half since the bypass.\u201d"), (296, y, "\u201cForty-one years. Today he is early.\u201d"), (104, q + 138, "\u201cOne in three of our old people lives alone.\u201d"), (296, q + 138, "\u201cClosed for prayers: Friday, 1 p.m.\u201d")): d.add(R(x - 84, yy, 168, 72, PALE, 0, NAVY, 1.2)); n = len(d.lines(s, 14.5, 0, 150)); d.text(x, yy + 41 - (n - 1) * 9.5, s, 14.5, 0, INK, 150, "middle")
end(d, q + 236, "Only one can be true of this man on this day.")

d = D("who-is-holding-the-shovel", "Who gives? Who receives?"); y = d.y + 6
for t, rows in (("The first year: 40 photographs", (("Staff", 17, 1), ("Villagers", 2, 20))), ("The next year: 40 photographs", (("Staff", 10, 4), ("Villagers", 14, 12)))):
    d.text(20, y + 6, t, 15, 1, NAVY); y += 16
    for a, g, r in rows: d.text(20, y + 21, a, 14.5, 0, INK, 80); d.add(R(100, y + 3, g * 10, 27, GOLD, 0, NAVY, 1.1) + R(100 + g * 10, y + 3, r * 10, 27, STEEL, 0, NAVY, 1.1)); [d.text(x, y + 22, str(v), 14, 1, NAVY, 40, "middle") for v, x in ((g, 100 + g * 5), (r, 100 + g * 10 + r * 5))]; y += 36
    y += 20
end(d, key(d, y, (GOLD, "giving, teaching, deciding"), (STEEL, "receiving")) - 8, "Nothing was staged. They looked again at what was already there.")

d = D("there-does-matters", "What is there. What it does."); y = d.y
y = sheet(d, y, "We expect a hospital appeal to give us a face, and {h1:the bed is empty} \u2026 {h2:it leaves a space of human size into which the viewer mentally steps.} \u2026 {h3:A photograph of a dying child might have produced a stronger shock,} but it would have cast the passer-by as a spectator. {h4:The empty chair casts him as the person who is missing.}", 15)
end(d, notes(d, y + 6, "What is there", "What it does", "Another choice, and what it would have cost", "Why it matters for the purpose", size=14.5) - 6)

d = D("the-finished-poster", "The poster"); y = d.y + 4
d.add(R(40, y, 320, 440, WHITE, 0, NAVY, 2)); d.text(64, y + 60, "Someone", 34, 1, NAVY, 280); d.text(64, y + 100, "is waiting for", 34, 1, NAVY, 290); d.text(64, y + 140, "a stranger.", 34, 1, NAVY, 280)
chair(d, 84, y + 344, 1.35); drip(d, 200, y + 344, 1.05); hline(d, 56, y + 346, 344, "#aab4c0", 1.2); d.add(R(40, y + 362, 320, 78, NAVY)); d.text(64, y + 396, "Give blood.", 27, 1, WHITE, 280); d.text(64, y + 422, "General Hospital. Weekdays, 9 to 2.", 15, 0, WHITE, 290); end(d, y + 458)
