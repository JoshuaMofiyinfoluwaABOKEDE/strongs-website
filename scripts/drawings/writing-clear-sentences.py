"""Lesson pictures for Writing Clear Sentences. Run: python3 scripts/drawings/writing-clear-sentences.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("writing-clear-sentences")

d = D("five-ideas-one-rope", "One sentence, five ideas"); y = d.y + 6
d.text(20, y + 4, "Before: 79 words", 15, 1, NAVY); d.text(222, y + 4, "After: three sentences", 15, 1, NAVY); y += 16
for i, (s, c) in enumerate((("the committee met", MIST), ("fares have risen", STEEL), ("members complained", STEEL), ("we are moving", GOLD), ("bring your dues", CREAM))): d.add(R(20, y + i * 40, 150, 40, c, 0, NAVY, 1.1)); d.text(95, y + 25 + i * 40, s, 14, c == GOLD, NAVY, 148, "middle")
for a, t, s, c in ((140, 0, "The meeting is moving to the hall.", GOLD), (80, 70, "Fares have risen, and it was too far.", STEEL), (180, 140, "Bring your dues.", CREAM)): d.add(R(222, y + t, 158, 58, c, 0, NAVY, 1.1)); d.text(301, y + t + (25 if width(s, 14.5, c == GOLD) > 146 else 34), s, 14.5, c == GOLD, NAVY, 146, "middle"); d.arrow(f"M172 {y+a}L218 {y+t+29}")
end(d, y + 228, "The news was in fourth place. It has moved to the front, and the first idea has been left out. Nobody will miss it.")

d = D("waiting-for-the-verb", "Waiting for the verb"); y = d.y + 6
A = "The committee, which was set up last year by the council after complaints from traders about the state of the drains in the main market, has finally submitted its report.".split()
for h, S0, V in (("Before", 1, 25), ("After", 1, 2)):
    d.text(20, y + 4, h, 15, 1, NAVY); y += 16; n = 26 if V > 9 else 3
    for i in range(n):
        a, b = 20 + i % 14 * 26, y + i // 14 * 26; d.add(R(a, b, 22, 22, GOLD if i == S0 else ROYAL if i == V else MIST, 0, NAVY, .9))
    y += (n + 13) // 14 * 26 + 24
end(d, key(d, y, (GOLD, "\u201ccommittee\u201d: who?"), (ROYAL, "\u201chas\u201d: here at last is the verb"), (MIST, "the other words")) + 4, "Before: twenty-three words between them. You had to carry the committee all the way through the market.")

d = D("one-breath-or-four", "One breath, or four?"); y = d.y + 16; k = 6; y0 = y
d.text(20, y, "Before", 15, 1, NAVY); d.add(R(20, y + 10, 57 * k, 28, RED, 0, NAVY, 1.1)); d.text(20 + 57 * k - 8, y + 30, "57 words", 14.5, 1, WHITE, 90, "end"); y += 64
d.text(20, y, "After", 15, 1, NAVY); y += 10
for n in (6, 8, 13, 15): d.add(R(20, y, n * k, 24, GOLD, 0, NAVY, 1.1)); d.text(28 + n * k, y + 18, str(n), 14.5, 1, NAVY, 40); y += 31
x = 20 + 30 * k; d.add(P(f"M{x} {y0-4}V{y}", s=NAVY, sw=1.4)); d.text(x + 6, y - 20, "30: stop, and look again", 13.5, 0, MUTED, 170)
end(d, y + 22, "The same facts. In the first, the reader is still holding her breath when the results begin to fall.")

d = D("four-ways-to-join", "Four good joints, and a bad one"); y = d.y + 6
for a, m, b, w, bad in (("It rained", ".", "The match went on", "a full stop", 0), ("It rained", ";", "the match went on", "a semicolon", 0), ("It rained", ", but", "the match went on", "comma + but", 0), ("Although it rained", ",", "the match went on", "although \u2026 ,", 0), ("It rained", ",", "the match went on", "only a comma", 1)):
    d.add(R(20, y, 142, 38, STEEL, 0, NAVY, 1.1), R(212, y, 168, 38, STEEL, 0, NAVY, 1.1), R(162, y, 50, 38, RED if bad else GOLD, 0, NAVY, 1.1)); d.text(91, y + 25, a, 14.5, 0, NAVY, 138, "middle"); d.text(187, y + 25, m, 17, 1, WHITE if bad else NAVY, 50, "middle"); d.text(296, y + 25, b, 14.5, 0, NAVY, 160, "middle"); d.text(20, y + 55, w, 13.5, 1 if bad else 0, RED if bad else MUTED); y += 68
end(d, y + 6, "A comma is a very light nail. It will hold up a pause, and it will not hold up a sentence.")

d = D("whose-beard", "Whose beard?"); y = d.y + 40
for v, a, b in ((("We sold the goat", "to the trader", "with a beard"), 322, 200), (("We sold the goat", "with a beard", "to the trader"), 200, 78)):
    for i, s in enumerate(v): g = "beard" in s; d.add(R(20 + i * 122, y, 116, 44, GOLD if g else STEEL, 0, NAVY, 1.2)); d.text(78 + i * 122, y + 27, s, 13.5, g, NAVY, 114, "middle")
    d.arrow(f"M{a} {y-3}C{a-10} {y-32} {b+20} {y-32} {b+4} {y-4}", 0, OCHRE); d.text(20, y + 66, "So the trader has a beard." if a > 300 else "So the goat has a beard.", 15, 1, NAVY); y += 124
end(d, y - 34, "The phrase takes hold of whatever is standing in front of it. It has no idea what you meant.")

d = D("which-she", "Which \u201cshe\u201d?"); y = d.y + 6
for x, s in ((40, "Mrs Eze"), (240, "Mrs Bello")): d.add(R(x, y, 120, 44, STEEL, 0, NAVY, 1.2)); d.text(x + 60, y + 28, s, 15.5, 1, NAVY, 116, "middle")
y += 112; d.arrow(f"M66 {y-14}L98 {y-64}", 1, RED); d.arrow(f"M84 {y-14}L272 {y-64}", 1, RED); d.text(128, y - 24, "?", 18, 1, RED); d.text(56, y - 34, "?", 18, 1, RED, 20, "end")
y = sheet(d, y - 8, "{h:She} told {h:her} about the contract.", 17)
y = sheet(d, y, "{b:Mrs Eze} told {b:Mrs Bello} about the contract.", 17)
end(d, y, "The first is shorter by two words. The second will not have to be explained in court.")

d = D("the-item-that-does-not-fit", "One of them does not fit"); y = d.y + 6
for s, ok in (("honest", 1), ("punctual", 1), ("have a sense of humour", 0), ("good-humoured", 2)):
    d.add(R(20, y, 158, 42, MIST, 0, NAVY, 1.1)); d.text(99, y + 27, "Volunteers should be", 14, 0, NAVY, 154, "middle"); x = 178 if ok else 196
    d.add(R(x, y, 380 - x, 42, RED if not ok else GOLD if ok == 2 else STEEL, 0, NAVY, 1.1)); d.text((x + 380) / 2, y + 27, s, 15, 1, WHITE if not ok else NAVY, 184, "middle"); y += 54 if ok != 0 else 66
end(d, y + 12, "\u201cVolunteers should be have a sense of humour.\u201d Your ear heard it before you did.")

d = D("counting-the-turns", "Three turns, or none"); y = d.y + 18
for i, (s, w) in enumerate((("considered", "You may apply."), ("No", "You may not."), ("unless", "Yes, you may, if\u2026"), ("not late", "\u2026if it is \u201cnot late\u201d?"))):
    r = i % 2; d.arrow(f"M{340 if r else 60} {y}H{64 if r else 336}", 0, RED if i else OCHRE); d.text(200, y - 8, s, 15.5, 1, RED if i else OCHRE, 200, "middle"); d.text(200, y + 20, w, 14, 0, INK, 240, "middle"); y += 56
y += 6; d.arrow(f"M30 {y}H372", 0, OCHRE); d.text(200, y - 10, "We consider applications that arrive on time.", 15, 1, NAVY, 350, "middle")
end(d, y + 30, "Every negative turns the reader round. After three, she is facing the right way, and feeling giddy.")

d = D("from-hills-to-steps", "From hills to steps"); y = d.y + 6; k = 3.1; H = 150; b = y + H + 14; x = 34
for h, v, c in (("before", (45, 44, 38), RED), ("after", (10, 18, 15, 8, 9, 2, 8), GOLD)):
    w = 34 if c == RED else 24; x1 = x
    for n in v: d.add(R(x, b - n * k, w, n * k, c, 0, NAVY, 1)); d.text(x + w / 2, b - n * k - 6, str(n), 13.5, 1, NAVY, 40, "middle"); x += w + 6
    d.text((x1 + x - 6) / 2, b + 20, h, 15, 1, NAVY, 100, "middle"); x += 22
hline(d, 24, b, 380, NAVY, 1.6); d.add(f'<path d="M24 {b-30*k:g}H380" stroke="{NAVY}" stroke-width="1.3" stroke-dasharray="6 4"/>'); d.text(380, b - 30 * k - 7, "30 words", 13.5, 0, MUTED, 90, "end")
end(d, b + 48, "Words in each sentence. Nobody climbs the first three to find out about goats.")
