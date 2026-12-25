"""Lesson pictures for Outlining and Structuring Longer Pieces. Run: python3 scripts/drawings/outlining-and-structuring-longer-pieces.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("outlining-and-structuring-longer-pieces")

d = D("page-of-the-main-point", "On which page is the point?"); y = d.y + 6
for h, g, f, s in (("First draft", 22, lambda i: WHITE, "Page 22, after the histories and the buildings"), ("Second draft", 1, lambda i: CREAM, "Page 1. Every page after it serves it.")):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 18
    for i in range(1, 25):
        a, b = (i - 1) % 12, (i - 1) // 12; d.add(R(20 + a * 30.2, y + b * 42, 26, 36, GOLD if i == g else f(i), 0, NAVY, 1)); d.text(33 + a * 30.2, y + b * 42 + 23, str(i), 12.5, 1 if i == g else 0, NAVY if i == g else MUTED, 26, "middle")
    y = d.text(20, y + 104, s, 14, 0, INK) + 18
end(d, y, "Gold: \u201cFour of our fourteen schools may close within three years.\u201d")

d = D("sixty-notes-sorted", "Sixty notes, sorted"); y = d.y + 6
y = bars(d, y, (("Who the teachers are", 10), ("Fees and funding", 9), ("How the schools began", 8), ("What the children learn", 8), ("What parents want", 7), ("What government says", 5), ("Flooding and buildings", 2, GOLD, "2: go back once more"), ("The spare pile", 11, WHITE, "11, not used")), 11, w=230)
end(d, y, "A thin cluster is a message. It says: you do not know enough about this yet.")

d = D("outline-with-four-faults", "Four faults in one outline"); y = d.y
y = sheet(d, y, "1 Introduction / 2 Water supply / {h1:3 Boreholes} / 4 Causes of illness / {m:....} {h2:4.1 Dirty water} / {h3:5 How traders suffer} / {h4:6 Others} / 7 Recommendations", 15.5, head="Report on Ward 7")
end(d, notes(d, y + 2, "A part beside its whole. Boreholes are water supply.", "A 4.1 with no 4.2. Is something missing?", "A new pattern. \u201cEffects on traders\u201d would match.", "Not a heading. It is a drawer for things that were never sorted."))

d = D("by-option-by-criterion", "Two ways to compare"); y = d.y + 6
d.text(20, y + 4, "Town by town", 15, 1, NAVY); y += 16
for j, (n, c, v) in enumerate((("Ilorin", STEEL, ("access: fair", "rent: high", "partners: four", "security: good")), ("Offa", CREAM, ("access: good", "rent: low", "partners: two", "security: fair")))):
    x = 20 + j * 190; d.add(R(x, y, 170, 122, c, 0, NAVY, 1.1)); d.text(x + 12, y + 22, n, 15, 1, NAVY)
    for i, s in enumerate(v): d.text(x + 12, y + 46 + i * 21, s, 14, 0, INK, 150)
for i in range(4): d.arrow(f"M208 {y+42+i*21:g}h-34", 1, RED)
y = d.text(20, y + 144, "Four facts to carry in the head, and four journeys back.", 14, 0, RED) + 18
d.text(20, y, "Question by question", 15, 1, NAVY)
y = table(d, y + 20, ("", "Ilorin", "Offa"), (("Access", "fair", "{h:good}"), ("Rent", "high", "{h:low}"), ("Partners", "{h:four}", "two"), ("Security", "{h:good}", "fair")), (20, 150, 270), 15)
end(d, y + 4, "Gold: the better town on each question. Now the committee can argue about what matters most.")

d = D("a-real-books-proportions", "Where did she spend her words?"); y = d.y + 8
for n, v in (("Ventilation and warming", 39), ("Health of houses", 36), ("Petty management", 32), ("Noise", 47), ("Variety", 17), ("Taking food", 21), ("What food?", 33), ("Bed and bedding", 19), ("Light", 10), ("Rooms and walls", 18), ("Personal cleanliness", 8), ("Chattering hopes", 31), ("Observation of the sick", 73)):
    g = v == 73; d.text(188, y + 14, n, 13.5, g, NAVY if g else INK, 170, "end"); b = v * 1.95; d.add(R(196, y, b, 20, GOLD if g else STEEL, 0, NAVY, 1)); d.text(202 + b, y + 14.5, f"{v*100:,}", 13, 1, NAVY, 60); y += 27
end(d, y + 16, "Words in each chapter, to the nearest hundred, counted by computer from an online copy.")

d = D("from-the-headings-alone", "What do the headings tell her?"); y = d.y
y = sheet(d, y, "1 Introduction / 2 Findings / 3 Discussion / 4 Others", 15.5, head="Contents: first version") - 6
y = d.text(20, y, "She knows only that it is a report.", 14.5, 1, RED) + 22
y = sheet(d, y, "1 Patients wait two hours, and {h:most of it at one desk} / 2 {h:A second desk} would halve the wait / 3 {h:The cost} is one salary / 4 What we ask the board to {h:approve in May}", 15.5, head="Contents: second version") - 6
end(d, y, "She could almost vote now. And she will still read section 3.")

d = D("the-four-routes", "Four readers, four routes"); y = d.y + 8
X = (196, 246, 296, 346)
for x, s in zip(X, ("member", "exec.", "auditor", "treas.")): d.text(x + 17, y + 4, s, 12.5, 1, NAVY, 60, "middle")
y += 16
for s, v in (("1 Summary", "1101"), ("2 Purpose and method", "0011"), ("3 How money was lost", "0111"), ("4 What members said", "0001"), ("5 Options", "0101"), ("6 Recommendations", "1101"), ("7 Appendices", "0011")):
    d.text(20, y + 22, s, 14, 0, INK, 170)
    for x, k in zip(X, v): d.add(R(x, y, 34, 34, GOLD if k == "1" else WHITE, 0, NAVY, 1))
    y += 40
end(d, y + 16, "The member reads two parts and can still vote. That is why the first and the sixth must make sense alone.")

d = D("the-claims-alone", "What is holding it up?"); y = d.y + 4
d.add(R(20, y, 360, 52, NAVY)); d.text(200, y + 22, "The market should open a night shelter for its porters.", 15, 1, WHITE, 330, "middle"); y += 52
for i, (c, e, ok) in enumerate((("Porters sleep in the open.", "We counted 64 on one night.", 1), ("The market suffers too.", "Thefts book: 19 night thefts.", 1), ("Members will pay for it.", "Nobody has asked them.", 0))):
    x = 20 + i * 123; d.add(P(f"M{x+57:g} {y:g}v18", s=NAVY, sw=1.6)); d.add(R(x, y + 18, 114, 72, STEEL if ok else WHITE, 0, NAVY if ok else RED, 1.4)); d.text(x + 57, y + 42, c, 14, 1, NAVY if ok else RED, 104, "middle")
    d.add(P(f"M{x+57:g} {y+90:g}v18", s=NAVY if ok else RED, sw=1.6)); d.add(f'<rect x="{x}" y="{y+108:g}" width="114" height="78" fill="{CREAM if ok else WHITE}" stroke="{NAVY if ok else RED}" stroke-width="1.3"' + ('' if ok else ' stroke-dasharray="5 4"') + '/>'); d.text(x + 57, y + 132, e, 14, 0, INK if ok else RED, 104, "middle")
end(d, y + 212, "Top: the thesis. Middle: three claims. Below: the evidence. The third column would fall at the first question.")

d = D("outline-versions", "One outline, three versions"); y = d.y + 8
cols = (("v1, 2 May", ("History", "Members", "Losses", "Advice")), ("v2, 9 May", ("Losses", "Members", "Advice", "History")), ("v3, 14 May", ("Summary", "Losses", "Members", "Options", "Advice", "History")))
pos = []
for i, (h, r) in enumerate(cols):
    x = 20 + i * 131; d.text(x, y, h, 14, 1, NAVY, 110); p = {}
    for j, s in enumerate(r):
        yy = y + 14 + j * 44; c = GOLD if s == "Losses" else MIST if s != "History" else WHITE; hh = 34 if not (s == "History" and i) else 24
        d.add(R(x, yy, 98, hh, c, 0, NAVY, 1.1)); d.text(x + 49, yy + hh / 2 + 5, s, 14, s == "Losses", NAVY, 92, "middle"); p[s] = (x, yy + hh / 2)
    pos.append(p)
for a, b in zip(pos, pos[1:]):
    for s in a:
        if s in b: g = s == "Losses"; d.add(P(f"M{a[s][0]+98:g} {a[s][1]:g}L{b[s][0]:g} {b[s][1]:g}", s=GOLD if g else GREY, sw=2.6 if g else 1.3))
y += 14 + 6 * 44 + 18
end(d, notes(d, y, "v1: in the order in which the files were found", "v2: the losses first; history becomes an appendix", "v3: members asked, \u201cWhat can we do?\u201d, so Options is new"))
