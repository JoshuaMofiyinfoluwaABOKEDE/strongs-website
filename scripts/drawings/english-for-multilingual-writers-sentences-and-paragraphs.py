"""Lesson pictures for Sentences and Paragraphs. Run: python3 scripts/drawings/english-for-multilingual-writers-sentences-and-paragraphs.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("english-for-multilingual-writers-sentences-and-paragraphs")

d = D("same-words-new-meaning", "Same words, new meaning"); y = d.y + 8
for w, n in ((("The dog", "bit", "the boy"), "The boy needs a doctor."), (("The boy", "bit", "the dog"), "The dog needs a doctor.")):
    for i, (s, c) in enumerate(zip(w, (GOLD, WHITE, STEEL))): d.add(R(20 + i * 122, y, 116, 44, c, 0, NAVY, 1.3)); d.text(78 + i * 122, y + 28, s, 16, 1, NAVY, 110, "middle"); d.text(78 + i * 122, y + 63, ("who did it", "what", "who suffered it")[i], 13, 0, MUTED, 118, "middle")
    d.text(20, y + 92, n, 14.5, 0, INK); y += 122
end(d, y + 4, "In some languages an ending shows who bit whom. In English only the order shows it.")

d = D("three-questions-to-an-article", "Three questions to an article"); y = d.y + 8
for q, a, ans in (("1  Can you count it?", "No: water, advice, news", "no article, or \u201cthe\u201d. Never \u201ca\u201d."), ("2  Is there more than one?", "Yes: goats, nurses", "no article, or \u201cthe\u201d. Never \u201ca\u201d."), ("3  Does the reader know which?", "Yes: the goat we saw", "\u201cthe\u201d")):
    d.text(20, y + 8, q, 15.5, 1, NAVY); d.arrow(f"M34 {y+18:g}V{y+82:g}"); d.arrow(f"M34 {y+34:g}H66"); d.text(74, y + 32, a, 14, 0, INK, 300); d.text(74, y + 52, ans, 14.5, 1, OCHRE, 300); y += 94
d.add(R(20, y - 6, 360, 40, GOLD, 0, NAVY, 1.3)); d.text(34, y + 19, "One, and new to the reader: \u201ca\u201d or \u201can\u201d", 15, 1, NAVY, 340); y += 58
end(d, y, "A goat ate the notice. (Which goat? You do not know yet.)")

d = D("tenses-on-a-line", "Where is \u201cnow\u201d?"); y = d.y + 44; X = lambda v: 20 + v * 3.6
for s, f in (("We met on Monday.", 0), ("We have finished the survey.", 1), ("The office opens at eight.", 2), ("I will call you.", 3)):
    hline(d, 20, y, 380, NAVY, 1.4); d.add(P(f"M{X(68):g} {y-14:g}V{y+14:g}", s=RED, sw=2)); d.text(X(68), y - 20, "now", 13, 1, RED, 50, "middle")
    if f == 0: d.add(C(X(25), y, 7, GOLD, NAVY)); d.text(X(25), y - 14, "Monday", 13, 0, MUTED, 80, "middle")
    if f == 1: d.add(R(X(20), y - 6, X(68) - X(20), 12, GOLD, 0, NAVY, 1))
    if f == 2: [d.add(C(X(v), y, 5, GOLD, NAVY)) for v in range(6, 100, 10)]
    if f == 3: d.add(C(X(86), y, 7, WHITE, NAVY))
    d.text(20, y + 34, s, 15, 1, NAVY); y += 88
end(d, y - 34, "Finished and dated; joined to now; again and again; still to come.")

d = D("four-ways-to-join", "What will hold two sentences?"); y = d.y + 6
for m, n, ok in ((".", "full stop", 1), (";", "semicolon", 1), (", so", "comma + joining word", 1), (",", "comma alone", 0)):
    c = NAVY if ok else RED
    for x, s in ((20, "The road was bad"), (236, "we arrived late")): d.add(R(x, y, 144, 40, MIST if ok else WHITE, 0, c, 1.3)); d.text(x + 72, y + 25, s if m != "." or x == 20 else "We arrived late", 14, 0, INK, 140, "middle")
    d.text(200, y + 28, m, 22 if len(m) == 1 else 17, 1, OCHRE if ok else RED, 66, "middle"); d.text(20, y + 60, n + (": it holds" if ok else ": it breaks. This is the comma splice."), 14, 0 if ok else 1, INK if ok else RED); y += 84
end(d, y + 2, "Or make one of them lean on the other: Because the road was bad, we arrived late.")

d = D("at-on-in", "At, on, in"); y = d.y + 14
for w, a, b, k in (("at", "a point: at the gate", "at four o\u2019clock, at night", 0), ("on", "a surface: on the table", "on Monday, on 3 May", 1), ("in", "a space: in the room", "in June, in 2027", 2)):
    d.add(R(20, y, 84, 62, WHITE, 0, "#c3ccd6", 1))
    if k == 0: d.add(C(62, y + 31, 6, GOLD, NAVY))
    if k == 1: hline(d, 32, y + 42, 92, NAVY, 2.4); d.add(C(62, y + 35, 6, GOLD, NAVY))
    if k == 2: d.add(R(40, y + 12, 44, 38, MIST, 0, NAVY, 2) + C(62, y + 31, 6, GOLD, NAVY))
    d.text(120, y + 28, w, 22, 1, NAVY, 40); d.text(172, y + 22, a, 14.5, 0, INK, 210); d.text(172, y + 46, b, 14.5, 0, INK, 210); y += 82
end(d, y + 6, "Learn the odd ones as whole phrases: in the morning, but at night; on the bus, but in the car.")

d = D("words-that-keep-company", "Words that keep company"); y = d.y + 8
for i, h in enumerate(("heavy", "strong", "big")): d.text(180 + i * 80, y + 6, h, 15, 1, NAVY, 76, "middle")
y += 18
for w, t in (("rain", 0), ("traffic", 0), ("coffee", 1), ("wind", 1), ("mistake", 2), ("decision", 2)):
    d.text(20, y + 25, w, 15, 0, INK, 110)
    for i in range(3): d.add(R(142 + i * 80, y, 76, 38, GOLD if i == t else WHITE, 0, NAVY, 1)); i == t and d.add(P(f"M{171+i*80:g} {y+20:g}l6 7l12 -16", s=NAVY, sw=2.6))
    y += 42
end(d, y + 14, "A big rain is easy to understand. It is only not what an English speaker says.")

d = D("a-paragraph-weighed", "Tied, or untied"); y = d.y + 6
for h, rs, ok in (("Before", ("Many things are happening", "The elders say\u2026", "My uncle had no job", "There is corruption", "Education is good"), 0), ("After", ("Education remains valuable", "It gives skills for any work", "It opens the professions", "My uncle built a business", "It equips; it does not promise"), 1)):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 16; y0 = y
    for i, s in enumerate(rs):
        g = ok and not i; x = 20 if not ok or g else 52; dx = (0, 60, 24, 84, 40)[i] if not ok else 0
        d.add(R(x + dx, y, 250 if not g else 330, 30, GOLD if g else MIST if ok else WHITE, 0, NAVY, 1.1)); d.text(x + dx + 10, y + 20, s, 14, 1 if g else 0, NAVY, 320)
        if ok and i: d.add(P(f"M34 {y0+30:g}V{y+15:g}H52", s=NAVY, sw=1.5))
        y += 37
    y += 22
end(d, y, "Gold: the topic sentence. Every other sentence hangs from it.")

d = D("the-chain-from-old-to-new", "Old, then new"); y = d.y + 10
rs = (("Malaria", "is caused by", "a parasite."), ("It", "is carried by", "mosquitoes."), ("These insects", "bite mostly", "at night."), ("After dark, then,", "you need", "a treated net."))
for i, (a, b, c) in enumerate(rs):
    d.add(R(20, y, 134, 38, STEEL, 0, NAVY, 1.1)); d.text(87, y + 24, a, 14.5, 1, NAVY, 130, "middle"); d.text(206, y + 24, b, 14, 0, INK, 100, "middle"); d.add(R(258, y, 122, 38, GOLD, 0, NAVY, 1.1)); d.text(319, y + 24, c, 14.5, 1, NAVY, 118, "middle")
    if i < 3: d.arrow(f"M319 {y+38:g}V{y+54:g}H87V{y+70:g}")
    y += 72
end(d, key(d, y - 8, (STEEL, "what the reader already knows"), (GOLD, "what is new")))

d = D("which-pass-caught-it", "One page, nineteen errors"); y = d.y + 6
y = bars(d, y, (("1  Meaning and order", 2), ("2  Sentences", 4), ("3  Grammar: my own checklist", 8, GOLD), ("4  Words", 3), ("5  Mechanics", 2)))
end(d, y + 2, "The checklist found the most, because it was made from this writer\u2019s own old mistakes. (Invented figures.)")
