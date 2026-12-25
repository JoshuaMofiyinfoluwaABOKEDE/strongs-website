"""Lesson pictures for Mechanics and Style Conventions. Run: python3 scripts/drawings/mechanics-and-style-conventions-numbers-capitals-and-abbreviations.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("mechanics-and-style-conventions-numbers-capitals-and-abbreviations")

d = D("word-or-figure", "Word or figure?"); y = d.y + 6
for q, a, s in (("Does it begin the sentence?", "words", "Twelve came."), ("Is it money, a measure, a date, a time or a percentage?", "figures", "\u20a65; 3 kg; 4 p.m."), ("Is it nine or less?", "words", "four goats")):
    n = len(d.lines(q, 14.5, 1, 180)); H = 26 + n * 19; d.add(R(20, y, 204, H, MIST, 0, NAVY, 1.2)); d.text(32, y + 26, q, 14.5, 1, NAVY, 180)
    d.arrow(f"M225 {y+H/2:g}H268"); d.text(245, y + H / 2 - 7, "yes", 13, 0, MUTED, 40, "middle"); d.add(R(270, y, 110, H, GOLD if a == "words" else STEEL, 0, NAVY, 1.2)); d.text(325, y + H / 2 - 3, a, 15, 1, NAVY, 100, "middle"); d.text(325, y + H / 2 + 16, s, 12.5, 0, INK, 108, "middle")
    d.arrow(f"M122 {y+H:g}v32"); d.text(132, y + H + 21, "no", 13, 0, MUTED); y += H + 34
d.add(R(20, y, 204, 44, STEEL, 0, NAVY, 1.2)); d.text(32, y + 28, "Then use figures: 14 goats", 14.5, 1, NAVY, 186)
end(d, y + 74, "One common British style. If your office has another, follow that, and keep to it.")

d = D("one-date-two-days", "One date, two days"); y = d.y + 6
d.add(R(90, y, 220, 50, NAVY)); d.text(200, y + 34, "03/05/2027", 23, 1, WHITE, 210, "middle"); d.arrow(f"M150 {y+52:g}L106 {y+92:g}"); d.arrow(f"M250 {y+52:g}L294 {y+92:g}"); y += 96
for x, a, b in ((20, "3 May", "read in Lagos"), (214, "5 March", "read in New York")): d.add(R(x, y, 166, 64, WHITE, 0, NAVY, 1.3)); d.text(x + 83, y + 28, a, 18, 1, NAVY, 150, "middle"); d.text(x + 83, y + 50, b, 14, 0, INK, 150, "middle")
d.text(200, y + 90, "59 days apart", 15, 1, RED, 200, "middle"); y += 106
d.add(R(90, y, 220, 50, GOLD, 0, NAVY, 1.4)); d.text(200, y + 33, "3 May 2027", 21, 1, NAVY, 210, "middle")
end(d, y + 80, "Three letters, and nobody misses the wedding.")

d = D("the-same-table-twice", "Which can you add up?"); y = d.y + 6; rows = (("Cement", "N48,000.00k", "48,000"), ("Zinc", "\u20a6 96 000", "96,000"), ("Nails", "3750 naira", "3,750"), ("Transport", "sixteen thousand", "16,000"))
for k, h in ((1, "Before"), (2, "After")):
    d.text(20, y + 6, h, 15, 1, RED if k == 1 else NAVY); k == 2 and d.text(380, y + 6, "Cost (\u20a6)", 14.5, 1, NAVY, 120, "end"); y += 16; hline(d, 20, y, 380, NAVY, 1.4)
    for r in rows: d.text(20, y + 22, r[0], 14.5, 0, INK); d.text(200 if k == 1 else 380, y + 22, r[k], 15, 0, INK, 180, "start" if k == 1 else "end"); y += 31; hline(d, 20, y, 380, "#b8c0ca", .9)
    if k == 2: d.add(R(20, y, 360, 32, CREAM)); d.text(26, y + 22, "Total", 15, 1, NAVY); d.text(380, y + 22, "163,750", 15, 1, NAVY, 180, "end"); hline(d, 20, y + 32, 380, NAVY, 1.4)
    y += 34
end(d, y + 32, "The prices are the same. In the second, the hundreds stand under the hundreds. (Invented figures.)")

d = D("one-word-with-and-without", "This one, or any one?"); y = d.y + 8
d.text(110, y + 6, "This one", 15, 1, OCHRE, 170, "middle"); d.text(290, y + 6, "Any one", 15, 1, NAVY, 170, "middle"); y += 18
for a, b in (("the {h:River} Niger", "we crossed the river"), ("Lagos {h:State}", "a state in the west"), ("the {h:Bible}", "a biblical name"), ("{h:Northern} Nigeria", "drive north"), ("the {h:Red Cross}", "a red cross on a door")):
    d.add(R(20, y, 176, 40, WHITE, 0, NAVY, 1) + R(204, y, 176, 40, WHITE, 0, NAVY, 1)); mark(d, y + 26, a, 32, 160, 15); d.text(216, y + 26, b, 15, 0, INK, 162); y += 45
end(d, y + 14, "A capital is not a prize for being important. It is a finger that points.")

d = D("pastor-with-and-without", "Three places for one word"); y = d.y
for h, s, p in (("Before a name", "{h:Pastor} Ruth Bello will speak.", "Always a capital."), ("Any of that kind", "Every {b:pastor} needs rest.", "Always small."), ("In place of the name", "{b:The pastor} will speak at noon.", "Small in most British styles. If your church writes \u201cthe Pastor\u201d, write it every time.")): y = sheet(d, y, s, 16.5, head=h) - 6; y = d.text(20, y, p, 14, 1, OCHRE, 360) + 12
end(d, y, "Try it with bishop, governor, doctor and chief.")

d = D("who-can-read-it", "Who can read it?"); y = d.y + 8
for i, h in enumerate(("a teacher in Enugu", "a nurse in Kano", "a donor in Oslo")): d.text(150 + i * 86, y + 6, h, 13, 1, NAVY, 78, "middle")
y += 34
for s, v in (("PTA", (1, 1, 1)), ("LGA", (1, 1, 0)), ("JSS", (1, 1, 0)), ("NYSC", (1, 1, 0)), ("UBEC", (1, 0, 0))):
    d.text(20, y + 24, s, 15.5, 1, NAVY, 80)
    for i, k in enumerate(v): d.add(R(110 + i * 86, y, 80, 36, GOLD if k else WHITE, 0, NAVY, 1)); k and d.add(P(f"M{141+i*86:g} {y+18:g}l5 6l11 -14", s=NAVY, sw=2.4))
    y += 41
end(d, y + 14, "To the teacher, these are words. To the donor, four of them are only noise. Write each in full, once. (Invented example.)")
