"""Lesson pictures for Timed Writing Under Pressure. Run: python3 scripts/drawings/timed-writing-under-pressure.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("timed-writing-under-pressure")


def split(d, y, title, parts, w=360, h=40, size=14):
    """One bar divided in proportion; parts are (amount, colour, label)."""
    d.text(20, y + 4, title, 15, 1, NAVY); t = sum(p[0] for p in parts); x = 20
    for n, c, s in parts: b = w * n / t; d.add(R(x, y + 14, b, h, c, 0, NAVY, 1.1)); s and d.text(x + b / 2, y + 14 + h / 2 + 5, s, size, 1, WHITE if c == RED else NAVY, 90, "middle"); x += b
    return y + h + 44


def clock(d, y, rows, k=7.2, x=78):
    """A timeline down the page: (time, minutes, colour, words)."""
    for t, n, c, s in rows: d.text(x - 10, y + 5, t, 13.5, 1, MUTED, 60, "end"); d.add(R(x, y, 62, n * k, c, 0, NAVY, 1.1)); d.text(x + 74, y + n * k / 2 + 5, s, 14.5, c == GOLD, NAVY if c == GOLD else INK, 230); y += n * k
    return y


d = D("two-candidates-one-clock", "Two candidates, one clock"); y = d.y + 8
y = split(d, y, "Candidate A", ((40, STEEL, "40 writing"), (5, RED, "\u2026")))
y = split(d, y, "Candidate B", ((6, GOLD, "6"), (30, STEEL, "30 writing"), (5, GOLD, "5"), (4, WHITE, "4")))
end(d, key(d, y - 6, (GOLD, "thinking: plan, and check"), (STEEL, "writing"), (RED, "stopped in the middle of a sentence")) + 4, "B wrote for ten minutes less. It is the ten minutes that A will remember.")

d = D("take-it-to-pieces", "What is it asking for?"); y = d.y
y = sheet(d, y, "As the {b1:president of your school\u2019s Press Club,} write {u2:a speech} to be delivered at {m3:the end-of-year assembly} on {h4:the importance of reading culture among students,} suggesting {h5:three ways} the school can encourage it.", 17)
y = notes(d, y, "Who is speaking", "The form: greet them, and thank them", "Who is listening, and when", "The first task", "The second task, and exactly how many")
end(d, y, "Most candidates see number 4. The marks are in all five.")

d = D("a-clock-for-every-paragraph", "A clock for every paragraph"); y = d.y + 10
y = clock(d, y, (("10.00", 7, GOLD, "read, and plan"), ("10.07", 3, MIST, "opening: 50 words"), ("10.10", 7, STEEL, "body 1: 100 words"), ("10.17", 7, STEEL, "body 2: 100 words"), ("10.24", 7, STEEL, "body 3: 100 words"), ("10.31", 4, MIST, "conclusion: 60 words"), ("10.35", 5, WHITE, "in hand"), ("10.40", 5, GOLD, "check")))
d.text(68, y + 5, "10.45", 13.5, 1, RED, 60, "end"); d.text(152, y + 5, "stop", 14.5, 1, RED)
end(d, y + 30, "The white five minutes are not spare. They belong to whatever goes wrong.")

d = D("six-lines-on-rough-paper", "Six lines on rough paper"); y = d.y
y = sheet(d, y, "{m1:Bola, Kano.} informal / {h2:Dad home, 3 yrs!} / carols {m:\u2014} {m3:Mum sang} / {m4:jollof,} neighbours\u2019 kids / midnight prayer {h5:= WHY} / {m6:ask re her Xmas}", 17, 1.9)
y = notes(d, y, "Address, date, \u201cDear Bola\u201d", "The main point, in the first lines", "Paragraph 1", "Paragraph 2", "Paragraph 3, and the best is last", "The close, and \u201cYour friend, Ada\u201d")
end(d, y, "Nobody else could read it, and nobody else has to.")

d = D("two-minutes-of-anything", "Two minutes of anything"); y = d.y
y = sheet(d, y, "{m:distraction in class /} {h:late nights} {m:/} {h:study groups} {m:/ tutorials /} {h:spelling!!} {m:/ bullying /} {h:past questions} {m:/ comparing yourself / fraud / research}", 19, 1.8, head="Social media and marks")
end(d, y, "Ten ideas, and she used four. The other six were the price of finding them, and they cost her a minute.")

d = D("four-frames", "Four commands, four shapes"); y = d.y + 6
for h, v in (("Explain", ("open", "cause", "cause", "cause", "close")), ("Discuss", ("open", "for", "for", "against", "against", "*view")), ("Argue", ("*view", "reason", "reason", "reason", "but\u2026", "close")), ("Compare", ("open", "cost", "safety", "time", "*which"))):
    d.text(20, y + 6, h, 15, 1, NAVY); w = (360 - 5 * (len(v) - 1)) / len(v)
    for i, s in enumerate(v):
        g = s[0] == "*"; x = 20 + i * (w + 5); d.add(R(x, y + 14, w, 40, GOLD if g else CREAM if s in ("against", "but\u2026") else STEEL if s not in ("open", "close") else MIST, 0, NAVY, 1.1)); d.text(x + w / 2, y + 39, s.strip("*"), 13, g, NAVY, w, "middle")
        if h == "Compare" and 0 < i < 4: d.add(P(f"M{x:g} {y+54:g}l{w:g} -40", s=NAVY, sw=1))
    y += 78
end(d, y + 4, "Gold is where you say what you think. Argue begins with it. Discuss ends with it. Explain may not need it at all.")


def squares(d, y, title, n, a, b):
    d.text(20, y + 4, title, 15, 1, NAVY); y += 14
    for i in range(n): d.add(R(20 + i % 20 * 18, y + i // 20 * 18, 14, 14, GOLD if a <= i < b else MIST, 0, NAVY, .9))
    return y + (n + 19) // 20 * 18 + 26


d = D("how-long-before-the-point", "How long before the point?"); y = d.y + 6
y = squares(d, y, "Slow: 83 words", 83, 74, 83); y = squares(d, y, "Fast: 47 words", 47, 10, 47)
end(d, y + 2, "One square, one word. Gold: words that tell us about forests, and not about essays. (The first ten in the fast one are its title.)")

d = D("from-thin-to-thick", "From thin to thick"); y = d.y
y = sheet(d, y, "{b1:Bad roads also cost lives.} When {m2:drivers} swerve to avoid potholes, they often move into the path of oncoming vehicles, especially at night. {h3:On the road to the state capital, a stretch known as \u2018the bend\u2019 has become notorious for crashes.} Repairing such {m4:stretches} should therefore come first in any road budget.", 16)
y = notes(d, y, "Point", "Explain: how it happens", "Example: a place that we could visit", "Link: back to the question")
end(d, y, "(Shortened.) The thin one said that people die. This one shows us where to look for the skid marks.")

d = D("fifteen-minutes-left", "Fifteen minutes left"); y = d.y + 8; y0 = y
y = split(d, y, "The plan", ((5, GOLD, "5"), (3, MIST, "3"), (6, STEEL, "P1"), (6, STEEL, "P2"), (6, STEEL, "P3"), (6, STEEL, "P4"), (4, CREAM, "4"), (4, GOLD, "4")))
y = split(d, y, "What happened", ((6, GOLD, "6"), (5, MIST, "5"), (7, STEEL, "P1"), (7, STEEL, "P2"), (7, STEEL, "P3"), (4, CREAM, "4"), (4, GOLD, "4")))
x = 20 + 360 * 25 / 40; d.add(f'<path d="M{x:g} {y0+66:g}V{y-24:g}" stroke="{RED}" stroke-width="2"/>'); d.text(x, y - 8, "she looks at the clock", 13.5, 1, RED, 180, "middle")
end(d, key(d, y + 14, (GOLD, "plan and check"), (MIST, "opening"), (STEEL, "paragraphs"), (CREAM, "conclusion")) + 4, "P4 has gone. Nobody who read the answer knew that there had ever been one.")

d = D("minutes-follow-marks", "The minutes follow the marks"); y = d.y + 8
for h, w, m, c in (("Task 1: describe a chart", 150, 20, STEEL), ("Task 2: write an essay", 250, 40, GOLD)):
    d.text(20, y + 4, h, 15, 1, NAVY); d.add(R(20, y + 14, w, 24, MIST, 0, NAVY, 1.1), R(20, y + 42, m * 6.25, 24, c, 0, NAVY, 1.1)); d.text(28 + w, y + 32, f"{w} words or more", 13 if w > 200 else 14, 0, INK, 180); d.text(28 + m * 6.25, y + 60, f"{m} minutes", 14, 1, NAVY, 110); y += 100
end(d, y - 2, "Task 1 is first on the paper, and it is the smaller. Many candidates give it half an hour because it is first.")

d = D("backwards-from-two", "Begin at two o\u2019clock"); y = d.y + 10; y0 = y
y = clock(d, y, (("1.00", 5, MIST, "ask the pastor: what is certain?"), ("1.05", 5, GOLD, "plan"), ("1.10", 15, STEEL, "draft"), ("1.25", 5, GOLD, "check with the camp"), ("1.30", 10, CREAM, "the pastor approves"), ("1.40", 5, MIST, "send"), ("1.45", 15, WHITE, "in hand")), 6)
d.text(68, y + 5, "2.00", 13.5, 1, RED, 60, "end"); d.arrow(f"M366 {y:g}V{y0:g}", 0, OCHRE)
end(d, y + 30, "Read it from the bottom. The statement is due at two, and so the draft is due at twenty-five past one.")

d = D("what-would-you-open-first", "What would you open first?"); y = d.y + 10
d.add(P(f"M40 {y}V{y+280}H380", s=NAVY, sw=1.6)); d.add(R(210, y, 170, 140, CREAM, 0)); d.text(46, y + 14, "matters more \u2191", 13, 1, MUTED); d.text(380, y + 300, "sooner \u2192", 13, 1, MUTED, 90, "end")
for a, b, n, s, an in ((352, 34, 1, "somebody hurt", "end"), (316, 92, 2, "donor: tomorrow", "end"), (196, 66, 3, "an elder complains", "end"), (240, 172, 4, "small purchase", "start"), (170, 210, 5, "meeting", "start"), (72, 250, 6, "newsletter", "start")):
    d.add(C(a, y + b, 11, GOLD if n == 1 else STEEL, NAVY)); d.text(a, y + b + 4.5, str(n), 13, 1, NAVY, 20, "middle"); d.text(a + (17 if an == "start" else -17), y + b + 5, s, 14, n == 1, NAVY, 150, an)
end(d, y + 328, "The newsletter was at the top of the pile. It came with a very friendly note.")

d = D("in-four-out-six", "In for four, out for six"); y = d.y + 20; x = 26; q = f"M{x} {y+110}"
for i in range(4): d.text(x + 2 if False else x + 17, y - 6 if i % 1 else y - 6, "4", 14, 1, OCHRE, 20, "middle"); d.text(x + 64, y + 134, "6", 14, 1, ROYAL, 20, "middle"); q += f"L{x+35} {y+6}L{x+87} {y+110}"; x += 87
d.add(P(q, s=NAVY, sw=3)); d.text(20, y + 166, "Up: breathe in, and count four.", 15, 0, OCHRE); d.text(20, y + 190, "Down: breathe out, and count six.", 15, 0, ROYAL)
end(d, y + 218, "Four breaths take forty seconds. The paper will still be there.")

d = D("where-five-minutes-go", "Where the last five minutes go"); y = d.y + 8
for n, c, s in ((90, GOLD, "Is every part answered?"), (40, STEEL, "Greeting, title, date, close?"), (50, STEEL, "First and last paragraphs"), (60, STEEL, "Full stops"), (40, STEEL, "My own favourite mistakes"), (20, MIST, "Words that nobody can read")):
    d.text(20, y + 5, s, 14.5, c == GOLD, NAVY if c == GOLD else INK); d.add(R(20, y + 12, n * 3.3, 20, c, 0, NAVY, 1.1)); d.text(28 + n * 3.3, y + 27, f"{n} s", 13.5, 1, NAVY, 46); y += 50
end(d, y + 4, "Seconds. If the bell rings at three minutes, you have still done the three that matter most.")

d = D("what-the-log-shows", "What the log shows"); y = d.y + 22
d.text(20, y - 8, "Marks", 15, 1, NAVY); W = [(0, "Mon"), (1, "Thu"), (2, "Tue"), (3, "Fri")]
y1, X, Y = line(d, y + 6, [(0, 58), (1, 63), (2, 66), (3, 70)], W, 110, (0, 3), (50, 75), ((50, "50"), (60, "60"), (70, "70")), ROYAL, 50, 360)
y = y1 + 26; d.text(20, y - 8, "Minutes", 15, 1, NAVY)
y1, X, Y = line(d, y + 6, [(0, 52), (1, 50), (2, 45), (3, 44)], W, 110, (0, 3), (40, 55), ((40, "40"), (45, "45"), (55, "55")), OCHRE, 50, 360)
hline(d, 50, Y(45), 360, RED, 1.6); d.text(X(0) + 4, Y(45) + 18, "the limit", 13.5, 1, RED)
end(d, y1 + 4, "She got faster and better in the same fortnight. The log told her which of the two to work on next.")
