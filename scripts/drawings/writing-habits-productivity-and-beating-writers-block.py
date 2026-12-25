"""Lesson pictures for Writing Habits. Run: python3 scripts/drawings/writing-habits-productivity-and-beating-writers-block.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("writing-habits-productivity-and-beating-writers-block")
TICK = lambda x, y, c=NAVY: P(f"M{x-8:g} {y:g}l6 7l12 -15", s=c, sw=2.6)


def split(d, y, title, parts, w=360, h=40, size=13.5):
    """One bar divided in proportion; parts are (amount, colour, label)."""
    d.text(20, y + 4, title, 15, 1, NAVY); t = sum(p[0] for p in parts); x = 20
    for n, c, s in parts: b = w * n / t; d.add(R(x, y + 14, b, h, c, 0, NAVY, 1.1)); s and d.text(x + b / 2, y + 14 + h / 2 + 5, s, size, 1, NAVY, 130, "middle"); x += b
    return y + h + 40


d = D("holidays-or-weekdays", "Holidays, or weekdays?"); y = d.y + 14
A = [(0, 0), (3, 0), (3.7, 3), (7, 3), (7.7, 6), (11, 6), (12, 9)]
y1, X, Y = line(d, y, A, [(0, "0"), (6, "6"), (12, "12"), (15, "15 months")], 200, (0, 15.4), (0, 28), ((10, "10,000"), (20, "20,000")), ROYAL, 62, 366)
line(d, y, [(12, 9), (13, 12.4), (14, 18.4), (15, 26)], [], 200, (0, 15.4), (0, 28), (), OCHRE, 62, 366, 0)
d.text(X(.4), Y(11.2), "Holidays only", 14, 1, ROYAL, 130); d.text(X(11.4), Y(23), "20 minutes a day", 14, 1, OCHRE, 150, "end")
end(d, y1 + 4, "Words written. She had worked harder in the holidays. The flat parts are the terms, when she was waiting for the next one.")

d = D("the-hour-that-was-there", "The half hour that was there"); y = d.y + 8; X = lambda i: 62 + i * 46; Y = lambda t: y + 16 + (t - 5) * 16.5
for i, s in enumerate("MTWTFSS"): d.text(X(i) + 21, y + 6, s, 14, 1, NAVY, 40, "middle")
V = {"w": STEEL, "t": MIST, "f": CREAM, "c": STEEL}
for i in range(7):
    d.add(R(X(i), Y(5), 42, 17.5 * 16.5, WHITE, 0, NAVY, 1))
    for a, b, c in (((5, 7, MIST), (7, 8, GREY), (8, 16, STEEL), (16, 18, GREY), (18, 21, MIST)) if i < 5 else ((5, 9, MIST), (9, 13, STEEL if i == 6 else MIST), (18, 21, MIST))): d.add(R(X(i), Y(a), 42, (b - a) * 16.5, c, 0, NAVY, .7))
    if i in (0, 1, 3, 4): d.add(R(X(i) - 2, Y(21.1), 46, 12, GOLD, 0, NAVY, 1.4))
for t, s in ((5, "5 a.m."), (8, "8"), (12, "noon"), (16, "4 p.m."), (21, "9 p.m.")): d.text(56, Y(t) + 9, s, 12.5, 0, MUTED, 50, "end")
end(d, key(d, Y(22.5) + 22, (STEEL, "work, and church"), (GREY, "the road"), (MIST, "home"), (GOLD, "9.15 to 9.45, four nights")) + 4, "It is the smallest thing on the page. In two months it became two articles.")

d = D("twelve-weeks-on-a-wall", "Twelve weeks on a wall"); y = d.y + 8; X = lambda w: 20 + (w - 1) * 30
for w in range(1, 13): d.text(X(w) + 15, y + 4, str(w), 13, 0, MUTED, 28, "middle")
y += 14; y0 = y
for a, b, s, c in ((1, 2, "read, and take notes", STEEL), (3, 4, "chapter 2", STEEL), (5, 6, "chapter 3", STEEL), (7, 9, "collect data; chapter 4", STEEL), (10, 10, "chapters 1 and 5", STEEL), (11, 12, "revise, and format", GOLD)):
    d.add(R(X(a), y, (b - a + 1) * 30, 28, c, 0, NAVY, 1.1)); r = b < 7; d.text(X(b + 1) + 8 if r else X(a) - 8, y + 19, s, 14, c == GOLD, NAVY, 230, "start" if r else "end"); y += 36
end(d, y + 12, "The last two weeks were drawn first. Chapter 1 comes nearly at the end, when she knew what it had to introduce.")

d = D("two-evenings", "Two evenings"); y = d.y + 8
y = split(d, y, "Monday", ((5, MIST, "file"), (15, STEEL, "rereading"), (10, RED, ""), (8, GOLD, ""))); d.text(20, y - 6, "120 new words", 15, 1, NAVY); y += 18
y = split(d, y, "Tuesday", ((2, MIST, ""), (25, GOLD, "writing"), (3, CREAM, ""))); d.text(20, y - 6, "480 new words", 15, 1, NAVY); y += 12
end(d, key(d, y + 2, (GOLD, "writing"), (RED, "WhatsApp"), (CREAM, "the closing note, for Wednesday")) + 4, "Tuesday was shorter. It had begun on Monday night, when he wrote one line: \u201cNext: the foundation-laying service.\u201d")

d = D("forty-little-cuts", "Forty little cuts"); y = d.y + 8
import random
random.seed(7); d.text(20, y + 4, "Before", 15, 1, NAVY); d.add(R(20, y + 14, 360, 56, GOLD, 0, NAVY, 1.2)); x = 24
while x < 376: d.add(R(x, y + 14, 3.4, 56, RED, 0)); x += random.choice((5.5, 6.5, 8, 9.5, 11))
y += 104; d.text(20, y + 4, "After", 15, 1, NAVY)
for i in range(3): d.add(R(20 + i * 125, y + 14, 104, 56, GOLD, 0, NAVY, 1.2)); d.text(72 + i * 125, y + 47, "45 min.", 14.5, 1, NAVY, 100, "middle")
end(d, key(d, y + 102, (GOLD, "writing"), (RED, "looking at something else")) + 4, "The gold in the upper strip adds up to a good deal. But there is no piece of it long enough for a thought to turn round in.")

d = D("one-box-for-each-session", "One box for each session"); y = d.y + 8; W = {2: "visitors", 6: "fever", 9: "no light", 12: "exam", 16: "forgot"}; N = (310, 280, 0, 90, 520, 200, 0, 410, 350, 0, 260, 300, 0, 440, 380, 290, 0, 330, 210, 0)
for i, s in enumerate(("Mon", "Tue", "Thu", "Fri", "Sat")): d.text(54 + i * 73, y + 4, s, 13.5, 1, MUTED, 66, "middle")
for i in range(20):
    x, t = 20 + i % 5 * 73, y + 14 + i // 5 * 58; g = N[i] or i == 19; d.add(R(x, t, 68, 52, GOLD if g else WHITE, 0, NAVY, 1.1)); s = "done" if i == 19 else str(N[i]) if N[i] else W[i]; d.text(x + 34, t + 32, s, 15 if g else 13, 1 if g else 0, NAVY if g else MUTED, 66, "middle")
end(d, y + 270, "Five boxes are empty, and it was finished all the same. If she had waited for a month without a fever, she would still be waiting.")

d = D("ask-in-this-order", "Ask in this order"); y = d.y + 6
for i, (q, a) in enumerate((("Can I say what it is for?", "ask somebody"), ("Do I know enough?", "go and find out"), ("Is the next step small?", "make it smaller"), ("Can I leave a bad line?", "write one, on purpose"), ("Do I fear no reader?", "write it to a friend"), ("Have I slept?", "go to bed")), 1):
    d.add(R(20, y, 210, 44, STEEL, 0, NAVY, 1.1)); d.text(30, y + 27, f"{i}  {q}", 14, 1, NAVY, 198); d.arrow(f"M232 {y+22}h20", 0, RED); d.text(260, y + 27, a, 14.5, 0, INK, 124)
    if i < 6: d.arrow(f"M60 {y+45}v9")
    y += 55
end(d, y + 6, "Down for yes, and across for no. At the first \u201cno\u201d, stop, and do what it says. You need not feel inspired in order to ask somebody a question.")

d = D("a-week-of-nothing-and-then", "A week of nothing, and then"); y = d.y + 14
y1, X, Y = line(d, y, [(1, 0), (7, 0)], [(1, "day 1"), (7, "7"), (10, "10")], 200, (1, 10.3), (0, 3700), ((1000, "1,000"), (2000, "2,000"), (3000, "3,000")), GREY, 58, 366)
line(d, y, [(7, 0), (8, 1100), (9, 2300), (10, 3400)], [], 200, (1, 10.3), (0, 3700), (), OCHRE, 58, 366, 0)
d.text(X(1.2), Y(0) - 14, "a title, and a headache", 14, 1, MUTED, 190)
for a, b, s in ((8, 1100, "talked it"), (9, 2300, "the part he knew"), (10, 3400, "a letter")): d.text(X(a) - 12, Y(b) + 2, s, 14, 1, OCHRE, 150, "end")
end(d, y1 + 4, "Words. Nothing about the report had changed on the eighth day. He had only stopped trying to begin at the beginning.")

d = D("eleven-first-pages", "Eleven first pages"); y = d.y + 8


def page(x, y, n, c, struck=0, w=50, h=62):
    d.add(R(x, y, w, h, c, 0, NAVY, 1.1)); d.text(x + w / 2, y + 26, n, 15, 1, NAVY, w, "middle")
    for i in range(3): d.add(R(x + 9, y + 36 + i * 8, w - 18, 3, GREY, 0))
    if struck: d.add(P(f"M{x+4} {y+h-4}L{x+w-4} {y+4}", s=RED, sw=2.4))


d.text(20, y + 4, "Two weeks", 15, 1, NAVY)
for i in range(11): page(20 + i % 6 * 61, y + 14 + i // 6 * 70, "1", WHITE, 1)
y += 180; d.text(20, y + 4, "Then four evenings", 15, 1, NAVY)
for i, s in enumerate(("1, 2", "3, 4", "5, 6, 7", "8, 9")): page(20 + i * 92, y + 14, s, GOLD, 0, 84, 66)
end(d, y + 108, "The nine gold pages had more mistakes in them than the eleven white ones. But you can mend a story. You cannot mend a beginning.")

d = D("six-months-without-a-sunday", "Six months without a Sunday"); y = d.y + 14
y1, X, Y = line(d, y, [(1, 4), (2, 6), (3, 8), (4, 9), (5, 8), (6, 5), (7, 0)], [(1, "month 1"), (6, "6"), (12, "12")], 200, (1, 12), (0, 10), ((5, "5"), (10, "10")), RED, 50, 366)
line(d, y, [(8, 3), (9, 5), (10, 5), (11, 5.4), (12, 5.2)], [], 200, (1, 12), (0, 10), (), OCHRE, 50, 366, 0)
d.text(X(4.6), Y(9.3), "every job, every night", 14, 1, RED, 180); d.text(X(12), Y(6.6), "three jobs, and Sundays", 14, 1, OCHRE, 190, "end"); d.text(X(7), Y(1.2), "nothing", 14, 1, RED, 70, "middle")
end(d, y1 + 4, "Jobs finished in each month. The red line had looked very impressive until about the fifth.")

d = D("ninety-minutes-on-saturday", "Ninety minutes on Saturday"); y = d.y + 8
y = split(d, y, "The bulletin circle, Nsukka", ((10, STEEL, "goals"), (50, GOLD, "50, in silence"), (30, CREAM, "read, talk")))
for n, g, ok in (("Ike", "finish page 2", 1), ("Ada", "the opening, at last", 1), ("Sam", "cut 100 words", 1), ("Uju", "300 words on Ruth", 0), ("Obi", "a first draft", 1)):
    d.add(R(20, y, 34, 34, GOLD if ok else WHITE, 0, NAVY, 1.1)); ok and d.add(TICK(37, y + 18)); d.text(66, y + 23, n, 15, 1, NAVY); d.text(116, y + 23, g, 14.5, 0, INK, 190); ok or d.text(380, y + 23, "\u201cnext week\u201d", 14, 0, MUTED, 90, "end"); y += 42
end(d, y + 14, "Nobody asked Uju for her reasons. They asked her what she needed, and she came back on the Saturday after.")

d = D("the-plan-on-one-page", "The plan, on one page"); y = d.y + 4; y0 = y
for h, s, g in (("Why", "families who cannot see a doctor soon", 0), ("What", "six articles, by 31 March", 0), ("When", "Mon, Wed, Fri: half an hour", 1), ("I begin", "by reading last time\u2019s note", 0), ("When I stick", "ten minutes, anything, by hand", 0), ("Rest", "Sundays, and the week of nights", 0), ("Who asks me", "Chidinma, on Fridays", 0), ("Look again", "Saturday evening", 0)):
    d.add(R(20, y, 360, 40, GOLD if g else WHITE, 0, NAVY, 1)); d.text(30, y + 25, h, 14, 1, NAVY, 92); d.text(126, y + 25, s, 13.5, g, NAVY if g else INK, 250); y += 40
end(d, y + 24, "Eight lines. It is on the inside of the cupboard where she keeps the tea, and so she reads it twice a day.")
