"""Lesson pictures for The Advanced Essay. Run: python3 scripts/drawings/the-advanced-essay.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("the-advanced-essay")
TICK = lambda x, y: P(f"M{x-8:g} {y:g}l6 7l12 -15", s=NAVY, sw=2.6)

d = D("boxes-or-a-staircase", "Five boxes, or five steps?"); y = d.y + 6
d.text(20, y + 6, "The formula", 15, 1, NAVY)
for i, s in enumerate(("intro", "1", "2", "3", "end")): d.add(R(20 + i * 73, y + 18, 64, 48, MIST, 0, NAVY, 1.1)); d.text(52 + i * 73, y + 47, s, 14, 0, NAVY, 60, "middle")
y += 100; d.text(20, y + 6, "The essay that moves", 15, 1, NAVY); y += 14; H = 210
for i, s in enumerate(("What puzzles me", "A first answer", "Trouble", "A better answer", "What follows")):
    h = 62 + i * 36; t = y + H - h; d.add(R(20 + i * 72, t, 72, h, (MIST, STEEL, CREAM, STEEL, GOLD)[i], 0, NAVY, 1.1)); d.text(56 + i * 72, t + 18, s, 13, i == 4, NAVY, 66, "middle")
end(d, y + H + 24, "Take away the third box, and four boxes are left. Take away the third step, and nobody arrives.")

d = D("two-lines-that-should-not-part", "Why did the lines part?"); y = d.y + 14
A = [(0, 40), (2, 48), (4, 58), (6, 68), (8, 78), (10, 85)]; B = [(0, 38), (2, 39), (4, 41), (6, 41), (8, 42), (10, 43)]
y1, X, Y = line(d, y, A, [(0, "year 0"), (5, "5"), (10, "10")], 200, (0, 10), (0, 100), ((50, "50"), (100, "100")), ROYAL, 50, 370)
line(d, y, B, [], 200, (0, 10), (0, 100), (), OCHRE, 50, 370, 0)
d.text(X(6.4), Y(80), "children in school", 14, 1, ROYAL, 150, "end"); d.text(X(10), Y(43) + 24, "children who can read a page", 14, 1, OCHRE, 230, "end"); d.arrow(f"M{X(9):g} {Y(62):g}V{Y(79):g}"); d.arrow(f"M{X(9):g} {Y(62):g}V{Y(46):g}"); d.text(X(8.7), Y(60) + 2, "your essay", 14, 1, NAVY, 90, "end")
end(d, y1 + 4, "Out of 100. (Invented figures.) Either line alone is a fact. The space between them is a question.")

d = D("one-thesis-three-times", "One thesis, three times"); y = d.y
for h, s in (("On page 1", "Crusades are an effective means of evangelism."), ("After the trouble on page 6", "Crusades are effective {h:at first contact.}"), ("On the last page", "Crusades are effective at first contact, {h:but their fruit depends on what follows: they work best as the opening of a longer discipleship.}")): y = sheet(d, y, s, 16, head=h) - 8
end(d, y + 8, "She has not changed her mind. She has found out what she meant.")

d = D("where-she-stands", "Where does she stand?"); y = d.y + 20
d.add(C(200, y + 24, 9, GOLD, NAVY)); d.text(200, y + 56, "Count the work that they have made for themselves.", 15, 1, OCHRE, 250, "middle"); y += 126
hline(d, 30, y, 370, NAVY, 2)
for x in (48, 66, 88): d.add(C(x, y, 7, STEEL, NAVY))
for x in (322, 346): d.add(C(x, y, 7, STEEL, NAVY))
d.text(20, y + 32, "There are too few jobs.", 14.5, 0, INK, 120); d.text(380, y + 32, "There are too few skills.", 14.5, 0, INK, 120, "end")
end(d, y + 88, "Blue: the sources. She was asked which end she was on. She found that both had forgotten to look up.")

d = D("read-across-not-down", "Read across, not down"); y = d.y + 8; X3 = (166, 238, 310)
for x, s in zip(X3, ("Okon", "Adamu", "Eze")): d.text(x + 34, y + 4, s, 14, 1, NAVY, 70, "middle")
y += 16
for s, v in (("More rain than before", "001"), ("Blocked drains", "110"), ("Building on wetland", "010")):
    d.text(20, y + 26 if width(s, 14) < 138 else y + 18, s, 14, 0, INK, 138)
    for x, k in zip(X3, v): d.add(R(x, y, 68, 44, STEEL if k == "1" else WHITE, 0, NAVY, 1.1)); k == "1" and d.add(TICK(x + 34, y + 23))
    y += 50
d.arrow(f"M30 {y+10:g}H372", 0, OCHRE); d.add(R(20, y + 24, 360, 66, GOLD, 0, NAVY, 1.4)); d.text(34, y + 50, "Rain sets off the floods. Building decides how bad they are.", 15.5, 1, NAVY, 334)
end(d, y + 118, "Nobody in the table says the gold sentence. That is why it is worth writing.")

d = D("too-close-for-comfort", "Too close for comfort"); y = d.y
for h, s in (("The source", "The rapid expansion of private universities has widened access to higher education but has raised persistent questions about the adequacy of staffing and facilities."), ("Too close", "The fast growth {h:of private universities has} increased {h:access to higher education but has} brought ongoing {h:questions about} whether {h:staff and facilities are adequate.}"), ("Her own", "More Nigerians can now attend university because {h:private} institutions have multiplied, but critics doubt whether many of these have enough qualified lecturers and equipment (Author, year).")): y = sheet(d, y, s, 14.5, head=h) - 8
end(d, y + 8, "Lay the first two on top of each other. The joints match.")

d = D("the-fact-that-would-not-fit", "The fact that would not fit"); y = d.y + 14
A = [(0, 10), (1, 45), (2, 70), (4, 82), (6, 80), (7, 52), (8, 36), (10, 30)]; B = [(0, 12), (1, 34), (2, 56), (4, 70), (6, 73), (8, 72), (10, 71)]
y1, X, Y = line(d, y, A, [(0, "year 0"), (5, "5"), (10, "10")], 200, (0, 10), (0, 100), ((50, "50"), (100, "100")), ROYAL, 50, 370)
line(d, y, B, [], 200, (0, 10), (0, 100), (), OCHRE, 50, 370, 0)
d.text(X(10), Y(71) - 14, "homes that pray", 14, 1, OCHRE, 150, "end"); d.text(X(6.8), Y(26), "churches still united", 14, 1, ROYAL, 170, "end")
end(d, y1 + 4, "Out of 100. (Invented figures.) The blue line ruined her thesis on a Tuesday. By Friday the two together had given her a better one.")

d = D("nine-moves-in-proportion", "Nine moves, in proportion"); y = d.y + 8
for s, n, g in (("Ask", 300, 0), ("Define", 250, 0), ("Hear others", 400, 0), ("Look: elders", 500, 0), ("Look: online", 500, 0), ("Claim", 400, 1), ("Doubt", 350, 1), ("Refine", 250, 1), ("Look ahead", 250, 0)):
    d.text(112, y + 17, s, 14.5, g, NAVY if g else INK, 96, "end"); d.add(R(120, y, n * .42, 24, GOLD if g else STEEL, 0, NAVY, 1.1)); d.text(128 + n * .42, y + 17, str(n), 14, 1, NAVY, 50); y += 31
end(d, y + 16, "3,200 words. Every name is a verb. A plan made of nouns would tell you what is in the room, and not what happens there.")

d = D("one-subject-four-tables", "What does each kind bring?"); y = d.y + 8; X4 = (164, 220, 276, 332)
for x, s in zip(X4, ("critical", "reflect.", "policy", "theol.")): d.text(x + 25, y + 4, s, 13, 1, NAVY, 60, "middle")
y += 16
for s, v in (("A text, read closely", "2101"), ("Your own experience", "0210"), ("Figures and cases", "0020"), ("Scripture and its readers", "0102")):
    d.text(20, y + (26 if width(s, 14) < 138 else 18), s, 14, 0, INK, 138)
    for x, k in zip(X4, v): d.add(R(x, y, 50, 44, (WHITE, CREAM, GOLD)[int(k)], 0, NAVY, 1.1))
    y += 50
end(d, key(d, y + 14, (GOLD, "what it stands on"), (CREAM, "what it may also use")) + 4, "If your gold is in the wrong column, you are writing a different essay from the one you think.")

d = D("how-sure-are-you", "How sure are you?"); y = d.y + 8
for s, w, e, c in (("may", 50, "a guess; one odd case", STEEL), ("suggests", 110, "one study, or a few people asked", STEEL), ("indicates", 165, "several signs that point the same way", STEEL), ("shows", 230, "good evidence that can be checked", STEEL), ("demonstrates", 290, "strong evidence, and the doubts met", GOLD), ("proves", 360, "mathematics. Hardly ever an essay.", WHITE)):
    r = s == "proves"; d.text(20, y + 6, s, 15.5, 1, RED if r else NAVY); d.text(380, y + 6, e, 13.5, 0, INK, 270, "end"); d.add(R(20, y + 14, w, 18, c, 0, RED if r else NAVY, 1.2)); y += 50
end(d, y + 4, "Go as far as your evidence, and then stop. There is no shame in the second line.")

d = D("who-is-doing-anything-here", "Who is doing anything here?"); y = d.y
y = sheet(d, y, "The {h:implementation} of the {h:reorganisation} of the department\u2019s {h:assessment} procedures resulted in an {h:improvement} in student {h:satisfaction.}", 16.5, head="Inflated")
y = sheet(d, y, "When {b:the department} {u:reorganised} how it {u:assessed} students, {b:students} {u:became} more satisfied.", 16.5, head="Clear")
end(d, y, "Gold: a verb asleep inside a noun. Bold: somebody. Underlined: what they did. In the first sentence there is nobody at home.")

d = D("the-last-check", "The last evening"); y = d.y + 26; k = 320 / 3280; y0 = y
for h, ps, t in (("Before: 3,280 words", ((300, MIST), (1000, STEEL), (1630, GOLD), (310, CREAM), (40, RED)), 3280), ("After: 2,960 words", ((300, MIST), (560, STEEL), (1790, GOLD), (310, CREAM)), 2960)):
    d.text(20, y + 4, h, 15, 1, NAVY); x = 20
    for n, c in ps: d.add(R(x, y + 14, n * k, 42, c, 0, NAVY, 1.1)); n > 250 and d.text(x + n * k / 2, y + 40, f"{n:,}", 12.5, 1, NAVY, 60, "middle"); x += n * k
    y += 86
x = 20 + 3000 * k; d.add(f'<path d="M{x:g} {y0-6:g}V{y-26:g}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 4"/>'); d.text(x, y0 - 12, "limit", 13.5, 1, RED, 50, "middle")
end(d, key(d, y + 2, (MIST, "introduction"), (STEEL, "background"), (GOLD, "the argument"), (CREAM, "conclusion"), (RED, "a new statistic, in the last paragraph")) + 4, "She cut the background and not the thinking. The red part went back to where it could be discussed.")
