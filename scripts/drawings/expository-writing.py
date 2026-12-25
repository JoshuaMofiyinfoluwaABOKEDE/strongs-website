"""Lesson pictures for Expository Writing. Run: python3 scripts/drawings/expository-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("expository-writing")

d = D("one-subject-four-questions", "One market, four questions"); y = d.y + 8; Y0 = y
rows = (("Narration", "What happened?", "On Friday the roof caught fire."), ("Description", "What is it like?", "It smells of leather and dye."), ("Exposition", "How does it work, and why?", "It is divided by trade, so that buyers can compare."), ("Argument", "What should we do?", "The state should mend its drains."))
for i, (h, q, s) in enumerate(rows):
    g = i == 2; d.add(R(112, y, 268, 80, GOLD if g else WHITE, 0, NAVY, 1.2)); d.text(124, y + 22, h, 14.5, 1, NAVY); d.text(368, y + 22, q, 13, 0, NAVY if g else MUTED, 180, "end") if width(h, 14.5, 1) + width(q, 13) < 236 else 0; d.text(124, y + 44, s, 14, 0, NAVY if g else INK, 246); d.add(P(f"M84 {Y0+178:g}L112 {y+40:g}", s=NAVY, sw=1.3)); y += 90
d.add(R(20, Y0 + 144, 74, 68, STEEL, 0, NAVY, 1.4)); d.text(57, Y0 + 172, "Kurmi", 14, 1, NAVY, 70, "middle"); d.text(57, Y0 + 192, "Market", 14, 1, NAVY, 70, "middle")
end(d, y + 14, "The gold one is this course. It may borrow from the others, but it must not turn into them.")

d = D("down-the-ladder", "Down the ladder"); y = d.y + 6
for i, s in enumerate(("Health", "Malaria", "Preventing malaria", "Preventing it at home", "How a treated net protects a home")):
    w = 360 - i * 26; g = i == 4; d.add(R(200 - w / 2, y, w, 42, GOLD if g else (MIST, MIST, STEEL, STEEL)[i], 0, NAVY, 1.2)); d.text(200, y + 27, s, 14.5 if g else 15, 1 if g else 0, NAVY, w - 10, "middle"); y += 48
end(d, y + 14, "500 words on the first line would say nothing. 500 words on the last could save a child from fever.")

d = D("how-one-message-grew", "How one message grew"); y = d.y + 4; Y0 = y
for i, (a, b) in enumerate((("The leaflet", "The hospital\u2019s own rule"), ("A friend", "\u201cAbout the same, I think\u201d"), ("A cousin", "\u201cOver 20, they say\u201d"), ("A group", "\u201cAt least 25\u201d"), ("Your phone", "\u201cAt least 25, and 70 kg\u201d"))):
    d.add(R(70, y, 310, 46, GOLD if not i else WHITE, 0, NAVY, 1.2)); d.text(82, y + 28, a, 14, 1, NAVY, 100); d.text(180, y + 28, b, 14, 0, INK, 196)
    if i < 4: d.arrow(f"M225 {y+46:g}V{y+62:g}", c=GREY)
    y += 64
d.arrow(f"M68 {y-40:g}H36V{Y0+23:g}H66", c=RED); d.add(f'<g transform="rotate(-90 28 {(y+Y0)/2:g})">' + T(28, (y + Y0) / 2, "ring, and ask", 14.5, 1, RED, "middle") + "</g>")
end(d, y + 8, "Do not ask the last person. Go back to the first.")

d = D("the-class-and-the-fence", "The class, and the fence"); y = d.y + 4
d.add(R(20, y, 360, 268, MIST, 0, NAVY, 1.3) + R(80, y + 74, 284, 178, WHITE, 0, NAVY, 1.3) + R(110, y + 140, 224, 92, GOLD, 0, NAVY, 1.6))
d.text(34, y + 26, "Songs", 16, 1, NAVY); d.text(150, y + 26, "a lullaby    a football chant", 14, 0, MUTED, 230); d.text(34, y + 54, "the class", 13.5, 0, OCHRE)
d.text(94, y + 100, "\u2026 of praise or prayer to God", 14.5, 1, NAVY, 260); d.text(94, y + 122, "a solo sung by one voice", 14, 0, MUTED, 260)
d.text(124, y + 168, "\u2026 written for a", 14.5, 1, NAVY, 200); d.text(124, y + 188, "congregation to sing", 14.5, 1, NAVY, 200); d.text(124, y + 214, "A HYMN", 16, 1, NAVY, 200)
end(d, y + 294, "Each fence shuts something out. If a chant can still get in, build another.")

d = D("a-yellow-bus-in-three-boxes", "Where does this bus go?"); y = d.y + 6
d.text(20, y + 8, "An old, yellow bus.", 15, 0, INK); y += 24
for h, bs, on, c in (("Three principles mixed", ("buses", "private cars", "yellow", "old"), (0, 2, 3), RED), ("One principle: use", ("public transport", "private use", "goods"), (0,), GOLD)):
    d.text(20, y + 6, h, 14.5, 1, RED if c == RED else NAVY); y += 16; w = 360 / len(bs)
    for i, s in enumerate(bs):
        d.add(R(20 + i * w, y, w - 6, 70, WHITE, 0, NAVY, 1.2)); n = d.lines(s, 13.5, 0, w - 12); d.text(20 + i * w + w / 2 - 3, y + 20, s, 13.5, 0, INK, w - 12, "middle")
        if i in on: d.add(C(20 + i * w + w / 2 - 3, y + 54, 8, c, NAVY))
    y += 104
end(d, y - 6, "One bus, three dots: the sorting has failed. One bus, one dot: it works.")

d = D("the-patients-path", "The patient\u2019s path"); y = d.y + 4
st = (("Records window", "A new card: \u20a6500", 1), ("Waiting area", "The nurse calls your name.", 0), ("Consulting room", "The doctor gives a paper.", 0), ("Cashier, then Pharmacy", "Pay first. Then take the drugs.", 1))
for i, (a, b, m) in enumerate(st):
    d.dot(36, y + 26, i + 1); d.add(R(64, y, 316, 52, CREAM if m else WHITE, 0, NAVY, 1.2)); d.text(78, y + 22, a, 15, 1, NAVY, 240); d.text(78, y + 42, b, 14, 0, INK, 250)
    if m: d.add(C(352, y + 26, 13, GOLD, NAVY)); d.text(352, y + 31, "\u20a6", 15, 1, NAVY, 20, "middle")
    if i < 3: d.arrow(f"M36 {y+42:g}V{y+76:g}")
    y += 68
end(d, y + 8, "The coin shows where money is needed. A path like this can hang beside the words.")

d = D("up-and-down-the-ladder", "Down, and back up"); y = d.y + 10
pts = ((20, 20, "Crop rotation feeds the soil.", 0), (60, 88, "Maize this year; cowpea next year.", 0), (100, 156, "The roots of the cowpea leave nitrogen behind.", 1), (60, 238, "So the next maize is better fed.", 0))
for i, (x, dy, s, g) in enumerate(pts):
    n = len(d.lines(s, 14.5, g, 250)); d.add(R(x, y + dy, 266, 22 + n * 19, GOLD if g else MIST, 0, NAVY, 1.2)); d.text(x + 10, y + dy + 22, s, 14.5, g, NAVY, 250)
    if i < 2: d.arrow(f"M{x+20:g} {y+dy+41:g}V{y+pts[i+1][1]+20:g}H{pts[i+1][0]-2:g}")
d.arrow(f"M340 {y+216:g}V{y+256:g}H330")
d.text(380, y + 44, "general", 13.5, 0, MUTED, 80, "end"); d.text(20, y + 190, "what we", 13.5, 0, MUTED, 76); d.text(20, y + 206, "can see", 13.5, 0, MUTED, 76)
end(d, y + 306, "Stay at the top, and it is fog. Stay at the bottom, and nobody knows why you told them.")

d = D("mean-and-median", "What the average hides"); y = d.y + 6; k = .8
for i, n in enumerate((20, 25, 30, 35, 390)): d.text(20, y + 18, "ABCDE"[i], 14.5, 1, NAVY); d.add(R(40, y, n * k, 26, GOLD if n == 30 else STEEL, 0, NAVY, 1)); d.text(46 + n * k if n < 300 else 340, y + 18, f"{n},000", 14, 1, NAVY, 80, "start" if n < 300 else "end"); y += 36
d.add(f'<path d="M{40+100*k:g} {y-184:g}V{y+6:g}" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>'); d.text(40 + 100 * k, y + 24, "the average: 100,000", 14, 1, RED, 200, "middle"); d.text(20, y + 50, "The middle trader, C, earned 30,000.", 14.5, 1, OCHRE)
end(d, y + 78, "Naira in one week. (Invented figures.) Give the middle one as well, or show all five.")

d = D("one-idea-three-readers", "One idea, three readers"); y = d.y
for h, s in (("For a child of eight", "The net has something on it that mosquitoes cannot stand. When they touch it, they die or fly away."), ("For a parent", "The net is treated with an {h:insecticide,} which kills or drives off mosquitoes that land on it."), ("For a health worker", "{h:Long-lasting insecticidal nets} give both a {h:physical barrier} and a {h:residual insecticide} effect.")): y = sheet(d, y, s, 15, head=h) - 8
end(d, y + 8, "Gold: words that would have stopped the reader above.")

d = D("four-patterns-one-essay", "Four patterns, one essay"); y = d.y + 4
d.add(R(20, y, 360, 44, GOLD, 0, NAVY, 1.4)); d.text(200, y + 28, "Adire cloth is made in four stages.", 15.5, 1, NAVY, 350, "middle"); y += 58; y0 = y - 14
for a, b in (("Define", "What is resist-dyeing?"), ("Process", "Preparing the cloth"), ("Classify", "Tying; stitching; starch paste"), ("Process", "Dipping in indigo, again and again"), ("Process", "Washing, drying, finishing")):
    d.add(P(f"M36 {y0:g}V{y+20:g}H56", s=NAVY, sw=1.5)); d.add(R(56, y, 92, 40, STEEL, 0, NAVY, 1.1)); d.text(102, y + 26, a, 14, 1, NAVY, 88, "middle"); d.text(160, y + 26, b, 14, 0, INK, 224); y += 48
end(d, y + 14, "Every branch hangs from the gold line. A paragraph that does not has come to the wrong tree.")

d = D("before-and-after-signposts", "The same words, twice"); y = d.y + 6
page(d, 20, y, 170, 280, 0); page(d, 210, y, 170, 280, 0)
for i in range(24): d.add(R(32, y + 14 + i * 10.6, 146 if i < 23 else 70, 4, "#c3ccd6"))
q = y + 14; d.add(R(222, q, 146, 5, GOLD) + R(222, q + 10, 110, 5, GOLD)); q += 34
for s, n in (("What it is", 3), ("How to find one", 0), ("What happens", 4)):
    d.text(222, q + 6, s, 13.5, 1, NAVY, 146); q += 18
    for i in range(n): d.add(R(222, q, 146 if i < n - 1 else 80, 4, "#c3ccd6")); q += 10.6
    if not n:
        for i in range(3): d.text(222, q + 6, str(i + 1), 12.5, 1, OCHRE); d.add(R(236, q, (120, 96, 110)[i], 4, "#c3ccd6")); q += 17
    q += 18
end(d, y + 304, "Gold: one preview line. Then headings that say what is under them, and a list for the steps.")

d = D("six-layers", "Six layers, from 940 words"); y = d.y + 6
y = bars(d, y, (("First draft", 940, MIST), ("1  Purpose: the attack on traders goes", 810, GOLD), ("2  Controlling idea", 770), ("3  Content: one unproved chemical goes", 760), ("4  Structure: drying before bagging", 760), ("5  Clarity", 700), ("6  Correctness", 700)), w=300)
end(d, y + 2, "The largest cut comes first. Imagine correcting the spelling of those 130 words, and then cutting them. (Invented figures.)")
