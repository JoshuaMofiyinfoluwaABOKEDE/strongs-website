"""Lesson pictures for Analytical Essays. Run: python3 scripts/drawings/analytical-essays-compare-and-contrast-and-cause-and-effect.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("analytical-essays-compare-and-contrast-and-cause-and-effect")

d = D("three-steps-down", "Going down a step"); y = d.y + 6
for i, (h, s, f) in enumerate((("The fact", "Both choirs practise on Saturday.", WHITE), ("So what?", "They share a day and a purpose, but one leads by the hymnbook and one by the drum.", MIST), ("So what?", "Each reaches members the other does not. A church that keeps only one will lose some of its people.", GOLD))):
    X = 20 + i * 38; H = (62, 98, 104)[i]; d.add(R(X, y, 360 - i * 38, H, f, 0, NAVY, 1.4)); d.text(X + 12, y + 24, h, 15, 1, OCHRE if i < 2 else NAVY, 200); d.text(X + 12, y + 46, s, 14.5, 0, INK, 334 - i * 38); y += H
    if i < 2: y += 8
end(d, y + 26, "Most drafts stop at the top. Two steps are usually enough; five would take you into a well.")

d = D("a-thesis-in-four-parts", "What a strong thesis does"); y = d.y
y = sheet(d, y, "{h1:Although heavy rainfall triggers the floods,} {h2:building on natural drainage channels} is {h3:the main reason} that ordinary rains now cause {h4:damage that they once did not.}", 16)
end(d, notes(d, y + 4, "It grants something true", "It claims a cause", "It weighs: this more than that", "It says why we should care"), "Take any one of the four away, and see how much weaker it is.")

d = D("one-year-or-nine", "One year, or nine?"); y = d.y + 14
y, _, _ = line(d, y, [(2016, 310), (2017, 325), (2018, 340), (2019, 352), (2020, 360), (2021, 380), (2022, 205), (2023, 385), (2024, 420)], [(v, str(v)) for v in (2016, 2018, 2020, 2022, 2024)], h=190, xr=(2016, 2024), yr=(0, 450), ylab=((0, '0'), (150, '150'), (300, '300'), (450, '450')))
end(d, y + 12, "Pupils enrolled. \u201cEnrolment fell by almost half in 2022\u201d is true. That was the year the bridge was down.")

d = D("the-two-builders-in-a-grid", "Two builders, six rows"); y = d.y + 4
end(d, table(d, y, ("", "The wise man", "The foolish man"), (("Heard?", "heard these sayings", "heard these sayings"), ("Built?", "a house", "a house"), ("Weather", "rain, floods, winds", "rain, floods, winds"), ("DID?", "doeth them", "doeth them not"), ("GROUND", "a rock", "the sand"), ("END", "it fell not", "it fell")), (20, 104, 246), 15.5), "The first three rows are the same. That is what makes the last three so terrible, and so useful.")

d = D("block-and-alternating", "Two ways to arrange A and B"); y = d.y + 18
for i, (h, o) in enumerate((("Block", ("A1", "A2", "A3", "B1", "B2", "B3")), ("Point by point", ("A1", "B1", "A2", "B2", "A3", "B3")))):
    X = 20 + i * 196; d.text(X, y, h, 15, 1, NAVY, 170)
    for j, s in enumerate(o): d.add(R(X, y + 14 + j * 38, 118, 34, GOLD if s[0] == "A" else STEEL, 0, NAVY, 1.2)); d.text(X + 59, y + 36 + j * 38, s, 15, 1, NAVY, 60, "middle")
    e = o.index("B1"); d.add(P(f"M{X+122} {y+31}H{X+146}V{y+31+e*38}", s=RED, sw=2.2)); d.arrow(f"M{X+146} {y+31+e*38}H{X+124}")
key(d, y + 262, (GOLD, "A: the town site"), (STEEL, "B: the new estate")); end(d, y + 322, "1 is access, 2 is cost, 3 is room. The red line is how far the reader must remember.")

d = D("the-weights-decide", "The weights decide"); y = d.y + 4
y = table(d, y, ("Marks out of 5", "Access", "Cost", "Room", "Quiet"), (("Town centre", "5", "2", "1", "1"), ("New estate", "2", "4", "5", "4")), (20, 146, 214, 272, 334), 14.5) + 6
for h, w, a, b in (("Members come by bus", "weights 5, 1, 2, 1", 30, 28), ("The church is growing fast", "weights 2, 2, 5, 1", 20, 41)):
    d.text(20, y + 8, h, 15, 1, NAVY, 220); d.text(380, y + 8, w, 13.5, 0, MUTED, 160, "end")
    for s, v, k in (("Town", a, a > b), ("Estate", b, b > a)): d.text(20, y + 35, s, 14.5, k, INK, 60); d.add(R(78, y + 18, v * 6.4, 24, GOLD if k else STEEL, 0, NAVY, 1.2)); d.text(86 + v * 6.4, y + 36, str(v), 15, 1, NAVY, 40); y += 30
    y += 38
end(d, y, "The table does not decide for you. It shows the reader what you have decided matters.")

d = D("beneath-the-spark", "Beneath the spark"); y = d.y + 8
for s, h, f, k in (("The spark, at 2 a.m.", 34, GOLD, "trigger"), ("Fire engines held up in traffic", 40, MIST, "contributing"), ("Stalls packed with cloth, and no lanes between them", 58, STEEL, "underlying"), ("No extinguishers, and no water nearby", 58, STEEL, "underlying"), ("Nobody whose job it was to look", 66, NAVY, "underlying")): d.add(R(20, y, 360, h, f, 0, NAVY, 1.2)); c = WHITE if f == NAVY else NAVY; d.text(32, y + h / 2 + (-3 if len(s) > 34 else 5), s, 14.5, 1, c, 234); d.text(370, y + h / 2 + 5, k, 13.5, 0, c, 100, "end"); y += h
end(d, y + 26, "The report blamed the top layer. The next fire will come from the bottom one.")

d = D("four-stories-of-two-facts", "A and B rise together"); y = d.y + 22
def nd(x, y, s, f=MIST): d.add(C(x, y, 17, f, NAVY)); d.text(x, y + 6, s, 16, 1, NAVY, 24, "middle")
for i, (h, s) in enumerate((("A causes B", "Revising raises marks."), ("B causes A", "Those with good marks enjoy revising."), ("C causes both", "A quiet home helps with both."), ("Chance", "Two unrelated things rose in the same year."))):
    a, b = (48, y + 6), (138, y + 6)
    if i == 2: a, b = (48, y + 24), (138, y + 24); nd(93, y - 14, "C", GOLD); d.arrow(f"M80 {y-2}L62 {y+10}"); d.arrow(f"M106 {y-2}L124 {y+10}")
    nd(*a, "A"); nd(*b, "B")
    if i == 0: d.arrow(f"M68 {y+6}H118")
    if i == 1: d.arrow(f"M118 {y+6}H68")
    d.text(178, y + 2, h, 15, 1, NAVY, 200); d.text(178, y + 23, s, 14, 0, INK, 208); y += 78; hline(d, 20, y - 30, 380, "#d5dbe2", .9)
end(d, y, "Before you write \u201ccauses\u201d, tell the other three stories to yourself.")

d = D("same-price-two-funds", "Same prices, two endings"); y = d.y + 30; X = lambda s: 48 + (s - 1) * 62; Y = lambda v: y + 190 - v * 1.9
for v in (0, 50, 100): d.add(P(f"M48 {Y(v)}H362", s="#d5dbe2", sw=1)); d.text(42, Y(v) + 5, str(v), 13.5, 0, MUTED, 40, "end")
for pts, c, da in (((100, 98, 62, 58, 84, 96), GREY, 6), ((96, 100, 78, 70, 82, 92), ROYAL, 0), ((92, 90, 64, 40, 16, 0), RED, 0)): d.add(f'<path d="M' + "L".join(f"{X(i+1)} {Y(v)}" for i, v in enumerate(pts)) + f'" fill="none" stroke="{c}" stroke-width="3" ' + (f'stroke-dasharray="{da} 5"' if da else "") + "/>")
[d.text(X(i), y + 212, str(i), 13.5, 0, INK, 30, "middle") for i in range(1, 7)]; d.text(205, y + 234, "season", 13.5, 0, MUTED, 90, "middle"); d.text(20, y - 14, "At the start, about 100 for each", 13.5, 0, MUTED, 300)
key(d, y + 252, (GREY, "price of maize"), (ROYAL, "loan fund with written records"), (RED, "loan fund kept in one man\u2019s head")); end(d, y + 340, "If the price were the whole story, both funds would have ended in the same place.")

d = D("which-row-matches", "Which row matches the last?"); y = d.y + 14
for i in range(4): d.text(206 + i * 48, y, f"Town {i+1}", 13, 1, NAVY, 50, "middle")
y += 14
for s, r in (("Had the grant", (1, 1, 1, 1)), ("New road", (1, 1, 1, 0)), ("Experienced head", (0, 1, 0, 1)), ("Housing for teachers", (1, 0, 0, 1)), ("ENROLMENT ROSE", (1, 0, 0, 1))):
    if s.isupper(): y += 8; hline(d, 20, y - 6, 380, NAVY, 1.6)
    d.text(20, y + 25, s, 14.5, s.isupper(), NAVY if s.isupper() else INK, 160); [d.add(R(186 + i * 48, y, 40, 36, GOLD if v else WHITE, 0, NAVY, 1.3)) for i, v in enumerate(r)]; y += 42
key(d, y + 14, (GOLD, "yes"), (WHITE, "no")); end(d, y + 74, "One row matches. It is a strong hint, and with four towns it is not yet a proof.")

d = D("from-suggests-to-causes", "How strong a word?"); y = d.y + 8
for i, (e, w) in enumerate((("weak or disputed", "some argue that\u2026"), ("suggestive", "may contribute to"), ("good, but incomplete", "is a major factor in"), ("strong and explained", "causes; leads to"))): h = 34 + i * 34; X = 20 + i * 91; d.add(R(X, y + 150 - h, 87, h, (WHITE, MIST, STEEL, GOLD)[i], 0, NAVY, 1.3)); d.text(X + 43, y + 172, w, 14.5, 1, NAVY, 86, "middle"); d.text(X + 43, y + 238, e, 13.5, 0, MUTED, 84, "middle")
d.text(20, y + 16, "strength of the evidence", 14, 1, OCHRE, 240); end(d, y + 292, "\u201cProves\u201d is not on the chart. In most essays you will never need it.")

d = D("two-essays-in-strips", "Two drafts, sentence by sentence"); y = d.y + 18
for i, (h, r) in enumerate((("First draft", "d" * 15 + "a" * 3), ("Revision", "daddadadaaddadaada"))): X = 20 + i * 190; d.text(X, y, h, 15, 1, NAVY, 170); [d.add(R(X, y + 12 + j * 14, 170 - (j * 37 % 5) * 9, 10, GOLD if k == "a" else MIST, 0, NAVY, .9)) for j, k in enumerate(r)]
key(d, y + 282, (MIST, "describes"), (GOLD, "explains, relates or weighs")); end(d, y + 342, "Eighteen sentences in each. In the second, every fact has been given a reason to be there.")
