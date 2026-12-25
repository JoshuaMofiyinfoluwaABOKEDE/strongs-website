"""Lesson pictures for Narrative and Descriptive Writing. Run: python3 scripts/drawings/essay-writing-i-narrative-and-descriptive-essays.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("essay-writing-i-narrative-and-descriptive-essays")

d = D("where-the-marks-are", "Two essays, four areas"); y = d.y + 6
for h, v in (("First essay", (6, 6, 3, 7)), ("Second essay", (7, 6, 7, 7))):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 20
    for s, n in zip(("Content", "Organisation", "Expression", "Accuracy"), v):
        g = s == "Expression"; d.text(20, y + 16, s, 14, 1 if g else 0, NAVY if g else INK, 110); d.add(R(130, y, 210, 22, WHITE, 0, "#c3ccd6", 1) + R(130, y, n * 21, 22, GOLD if g else STEEL, 0, NAVY, 1)); d.text(350, y + 16, str(n), 14.5, 1, NAVY); y += 30
    y += 18
end(d, y, "Out of ten in each area. The story was no better the second time. The words were. (Invented marks.)")

d = D("one-borehole-two-essays", "One borehole, two essays"); y = d.y + 8
d.text(20, y + 6, "Story: what happened?", 15, 1, NAVY); y += 34; hline(d, 30, y, 370, NAVY, 1.6)
for x, s, g in ((56, "four years, no water", 0), (152, "the crowd gathers", 0), (252, "the chief turns the tap", 0), (352, "nothing", 1)): d.add(C(x, y, 7, GOLD if g else WHITE, NAVY)); d.text(x, y + 26, s, 13.5, g, NAVY if g else INK, 92, "middle")
y += 92; d.text(20, y + 6, "Description: what is it like?", 15, 1, NAVY); y += 98; cx = 200
d.add(f'<circle cx="{cx}" cy="{y:g}" r="62" fill="none" stroke="{GREY}" stroke-width="1.4" stroke-dasharray="4 5"/>' + C(cx, y, 24, GOLD, NAVY)); d.text(cx, y + 5, "pump", 13.5, 1, NAVY, 50, "middle")
for x, yy, h, s in ((20, y - 52, "sight", "yellow jerrycans"), (274, y - 52, "sound", "a squeak at every stroke"), (20, y + 40, "touch", "the cold handle"), (274, y + 40, "people", "a crooked line")): d.text(x, yy, h, 13.5, 1, OCHRE); d.text(x, yy + 19, s, 14, 0, INK, 112)
end(d, y + 106, "The story goes along. The description goes round.")

d = D("where-the-words-go", "Where the words go"); y = d.y + 4
for n, s, c in ((70, "Mama sends me to market", MIST), (100, "I buy the first things: easy", MIST), (120, "A wrong turn. I am lost", GOLD), (120, "The money is missing", GOLD), (80, "A trader walks me to the gate", MIST), (60, "I see Mama", CREAM)):
    h = n * .52; d.add(R(20, y, 64, h, c, 0, NAVY, 1.1)); d.text(52, y + h / 2 + 5, str(n), 14, 1, NAVY, 60, "middle"); d.text(98, y + h / 2 + 5, s, 14.5, 1 if c == GOLD else 0, NAVY if c == GOLD else INK, 284); y += h
end(d, y + 22, "550 words. The gold parts take nearly half of them.")

d = D("the-line-of-the-story", "The line of a story"); y = d.y + 40
pts = ((0, 6), (1, 7), (2, 5), (3, 2.6), (4, 1), (5, 4), (6, 9)); y1, X, Y = line(d, y, pts, (), 190, (0, 6), (0, 10), (), ROYAL, 30, 372, 0)
hline(d, 30, y + 190, 372, NAVY, 1.4)
for i, s, dy, a in ((0, "at home", 24, "start"), (1, "\u201cGive me my share\u201d", -30, "middle"), (2, "the far country", -12, "start"), (3, "famine", -12, "start"), (6, "his father ran", -14, "end")): d.text(X(i) if i != 1 else 112, Y(pts[i][1]) + dy, s, 13.5, 0, INK, 150, a)
d.add(C(X(4), Y(1), 9, GOLD, NAVY)); d.text(X(4), y + 210, "\u201che came to himself\u201d", 14, 1, NAVY, 180, "middle")
end(d, y + 242, "Height: how well things go for him. In many stories the turn is a fight. In this one it is a thought.")

d = D("fast-and-slow", "Fast, and slow"); y = d.y + 10
for h, parts in (("The clock", ((240, "the morning"), (60, ""), (2, ""), (60, "home"))), ("The words", ((20, ""), (40, ""), (330, "the missing bag"), (110, "home")))):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 18; x = 20; t = sum(n for n, _ in parts)
    for i, (n, s) in enumerate(parts): b = n / t * 360; d.add(R(x, y, b, 46, GOLD if i == 2 else (MIST, STEEL)[i % 2], 0, NAVY, 1)); s and d.text(x + b / 2, y + 28, s, 14, 1, NAVY, b, "middle"); h == "The clock" and i == 2 and d.text(380, y + 66, "the missing bag: 2 minutes", 13.5, 1, OCHRE, 220, "end"); x += b
    y += 92
end(d, y - 12, "Six hours on the clock; 500 words on the page. You may stretch time wherever it matters.")

d = D("marks-round-speech", "The marks round speech"); y = d.y
y = sheet(d, y, "{h1:\u2018We are late,\u2019} {h2:she} said. / {h3:\u2018Whose fault is that?\u2019} he asked. / {h4:She} looked at his shoes. {h5:\u2018Yours,\u2019} she said. \u2018You polished them twice.\u2019", 17)
end(d, notes(d, y + 4, "The comma goes inside the marks.", "Small letter: the sentence is not over.", "The question mark stays. No comma as well.", "A new speaker, a new line.", "The speech stops, and starts again with a capital."))

d = D("five-senses-one-place", "One bus stop, two visits"); y = d.y + 6
for h, v in (("First visit", (9, 2, 0, 0, 0)), ("Second visit: eyes shut for five minutes", (9, 7, 4, 5, 2))):
    d.text(20, y + 6, h, 14.5, 1, NAVY); y += 18
    for s, n in zip(("sight", "sound", "smell", "touch", "taste"), v):
        d.text(20, y + 15, s, 14, 0, INK, 60)
        for i in range(n): d.add(R(80 + i * 30, y, 25, 20, GOLD if s != "sight" else STEEL, 0, NAVY, 1))
        n or d.text(80, y + 15, "nothing", 13.5, 0, RED); y += 27
    y += 20
end(d, y, "One box for each detail in the notebook. Gold: the ones that most writers miss.")

d = D("walking-with-park", "How Park lets us see Segou"); y = d.y + 4; Y0 = y
d.add(R(20, y, 360, 300, WHITE, 0, NAVY, 1.3) + P(f"M20 {y+96:g}C120 {y+80:g} 260 {y+112:g} 380 {y+90:g}V{y+150:g}C260 {y+170:g} 120 {y+140:g} 20 {y+156:g}z", WATER, NAVY, 1.2))
for x, yy in ((110, y + 48), (236, y + 58), (84, y + 176), (300, y + 182)): d.add(R(x, yy, 44, 26, CREAM, 0, NAVY, 1.6) + "".join(R(x + 6 + i * 12, yy + 8, 8, 10, WHITE, 0, NAVY, .8) for i in range(3)))
d.add(f'<path d="M200 {y+298:g}C190 {y+250:g} 230 {y+220:g} 200 {y+168:g}" fill="none" stroke="{OCHRE}" stroke-width="2.6" stroke-dasharray="7 5"/>'); d.text(60, y + 126, "the Niger", 15, 1, NAVY); d.arrow(f"M290 {y+124:g}H350"); d.text(290, y + 116, "to the east", 13, 0, NAVY, 90)
for x, yy, n in ((222, y + 276, 1), (222, y + 230, 2), (330, y + 72, 3), (178, y + 178, 4)): d.dot(x, yy, n)
y += 326; end(d, notes(d, y, "Smoke over the town, from the road", "\u201cSee the water!\u201d: light, breadth, direction", "Four walled towns, two on each bank", "The ferry: he sits, and sees it all at once"), "A plain sketch from his words, and not to scale.")

d = D("five-figures-or-one", "Five figures, or one"); y = d.y
y = sheet(d, y, "The rain roared {h:like a wounded lion} and fell {h:like diamonds} on roofs {h:as white as snow} while {h:the angry sky} played {h:a symphony of tears.}", 15.5, head="Five")
y = sheet(d, y, "The rain drummed on the zinc until we had to shout. The mango tree bent and rose, bent and rose, {h:like a tired man bowing.}", 15.5, head="One")
end(d, y, "Shut your eyes. Which rain can you still hear?")

d = D("the-shape-of-sentences", "The shape of sentences"); y = d.y + 6
for h, v in (("Before", (5, 3, 4, 4, 5, 4)), ("After", (16, 19, 2))):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 16
    for n in v: d.add(R(20, y, n * 17, 20, GOLD if n == 2 else STEEL, 0, NAVY, 1)); d.text(28 + n * 17, y + 15, str(n), 14, 1, NAVY, 30); y += 26
    y += 22
end(d, y - 6, "One bar for each sentence; the number is its words. The gold one is \u201cWe stopped.\u201d")

d = D("fifty-minutes", "Fifty minutes, to scale"); y = d.y + 10; x = 20
for n, s, c in ((3, "", CREAM), (7, "plan", GOLD), (33, "write", STEEL), (7, "check", GOLD)): b = n * 7.2; d.add(R(x, y, b, 54, c, 0, NAVY, 1.2)); s and d.text(x + b / 2, y + 32, s, 14, 1, NAVY, 60 if n < 10 else 200, "middle"); x += b
d.text(20, y + 74, "choose: 3", 13.5, 0, INK, 90); d.text(70, y + 94, "plan: 7", 13.5, 0, INK, 90, "middle"); d.text(170, y + 74, "write: 33", 13.5, 0, INK, 90, "middle"); d.text(355, y + 74, "check: 7", 13.5, 0, INK, 90, "middle")
hx = 20 + 26 * 7.2; d.add(P(f"M{hx:g} {y+56:g}V{y+112:g}", s=RED, sw=1.8)); d.text(hx, y + 130, "minute 26: you should be", 14, 1, RED, 240, "middle"); d.text(hx, y + 148, "in the middle of the body", 14, 1, RED, 240, "middle")
end(d, y + 184, "Write the three turning times at the top of your rough work before you begin.")

d = D("one-weakness-at-a-time", "One weakness at a time"); y = d.y + 30
pts = ((1, 22), (2, 25), (3, 29), (4, 32)); y1, X, Y = line(d, y, pts, [(i, f"essay {i}") for i in (1, 2, 3, 4)], 160, (.7, 4.2), (10, 40), ((10, "10"), (20, "20"), (30, "30"), (40, "40")))
for a, b in pts: d.text(X(a), Y(b) - 14, str(b), 14.5, 1, NAVY, 30, "middle")
y = y1 + 6
for i, s in enumerate(("the ending was rushed", "no dominant impression", "tense shifts", "tired similes"), 1): d.text(20, y, f"After essay {i}:", 14, 1, NAVY, 110); d.text(126, y, s, 14, 0, INK, 250); y += 22
end(d, y + 8, "Marks out of 40, and the one thing mended after each. (Invented marks.)")
