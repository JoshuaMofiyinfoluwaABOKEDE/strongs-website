"""Lesson pictures for The Writing Process. Run: python3 scripts/drawings/the-writing-process-plan-draft-revise.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("the-writing-process-plan-draft-revise")
TICK = lambda x, y: P(f"M{x-8:g} {y:g}l6 7l12 -15", s=NAVY, sw=2.6)


def split(d, y, title, parts, w=360, h=40, size=14):
    """One bar divided in proportion; parts are (amount, colour, label)."""
    d.text(20, y + 4, title, 15, 1, NAVY); t = sum(p[0] for p in parts); x = 20
    for n, c, s in parts: b = w * n / t; d.add(R(x, y + 14, b, h, c, 0, NAVY, 1.1)); s and d.text(x + b / 2, y + 14 + h / 2 + 5, s, size, 1, NAVY, 80, "middle"); x += b
    return y + h + 44


d = D("where-the-time-goes", "Where does the time go?"); y = d.y + 8
for t, a, b, c in (("Exam essay: 45 minutes", 8, 30, 7), ("Client email: 20 minutes", 5, 10, 5), ("Report: seven days", 2, 2, 3)): y = split(d, y, t, ((a, GOLD, str(a)), (b, STEEL, str(b)), (c, GOLD, str(c))))
end(d, key(d, y - 6, (GOLD, "before and after: plan, then revise"), (STEEL, "in the middle: draft")) + 4, "The more it matters, the wider the gold. Most of us have been taught to draw it all blue.")

d = D("take-the-question-apart", "Take the question apart"); y = d.y
y = sheet(d, y, "{b1:Discuss} the {u2:effects of rural\u2013urban migration} on {h3:farming communities in Nigeria.}", 19)
y = notes(d, y, "Do what? Look at more than one side, and reach a view.", "About what? The effects. Not the causes, and not the history.", "How far? Farming communities, in Nigeria. Not Lagos traffic, and not Brazil.")
end(d, y, "The commonest wrong answer is a good essay on why people move to cities.")

d = D("the-good-ones-come-late", "The good ones come late"); y = d.y + 14
A = [(0, 0), (1, 4), (2, 7), (3, 9), (4, 9), (5, 9), (6, 12), (7, 15), (8, 17)]
y1, X, Y = line(d, y, A, [(0, "0"), (2, "2"), (4, "4"), (6, "6"), (8, "8 min")], 200, (0, 8), (0, 18), ((6, "6"), (12, "12"), (18, "18")), ROYAL, 50, 370)
for a, b in ((6, 12), (7, 15), (8, 17)): d.add(C(X(a), Y(b), 7.5, GOLD, NAVY))
d.text(X(4), Y(9) + 24, "\u201cI have run out.\u201d", 14, 1, RED, 130, "middle"); d.text(X(5.2), Y(15.4), "the ones he used", 14, 1, OCHRE, 130, "end")
end(d, y1 + 4, "Ideas on his list. For two minutes nothing came. If he had stopped there, he would have had nine that everybody has.")

d = D("from-a-word-to-a-claim", "From a word to a claim"); y = d.y
y = sheet(d, y, "Farming", 16, head="A topic") - 8; y = sheet(d, y, "Storing grain in Benue", 16, head="A smaller topic") - 8
y = sheet(d, y, "Small farmers in Benue {h:could earn far more} by storing their grain until prices rise.", 16, head="A main point")
end(d, y, "Only the third could be wrong. That is what makes it worth writing.")

d = D("what-the-numbers-say", "What the numbers say"); y = d.y + 8; K = (MIST, STEEL, CREAM, GOLD, MIST)
for t, v in (("Before: 800 words", (80, 300, 220, 100, 100)), ("After: 800 words", (80, 100, 180, 340, 100))): y = split(d, y, t, [(n, c, str(n)) for n, c in zip(v, K)], size=13)
end(d, key(d, y - 6, (MIST, "opening and close"), (STEEL, "background"), (CREAM, "causes"), (GOLD, "what we should do")) + 4, "It took a minute to mend, because not a word had been written.")

d = D("seven-minutes-well-spent", "Forty-five minutes"); y = d.y + 8; y0 = y
y = split(d, y, "The whole time", ((7, GOLD, "7"), (33, STEEL, "33 write"), (5, CREAM, "5")), size=14)
d.add(f'<path d="M20 {y0+56:g}V{y+14:g}M76 {y0+56:g}L380 {y+14:g}" stroke="{OCHRE}" stroke-width="1.2" stroke-dasharray="4 4" fill="none"/>')
y = split(d, y, " ", ((1, MIST, "1"), (2, GOLD, "2"), (1, MIST, "1"), (2, GOLD, "2"), (1, MIST, "1")))
for i, (n, s) in enumerate((("1", "read the question twice"), ("2", "jot down everything"), ("1", "choose the main point"), ("2", "put the points in order"), ("1", "first line, and last line"))): d.text(30, y + i * 23, n, 15, 1, OCHRE); d.text(52, y + i * 23, s, 15, 0, INK)
end(d, y + 124, "The other thirty-eight minutes will do what these seven tell them.")

d = D("two-ways-to-spend-two-hours", "Two ways to spend a morning"); y = d.y + 14
y1, X, Y = line(d, y, [(0, 0), (30, 70), (60, 110), (90, 150), (120, 180)], [(0, "0"), (60, "60"), (120, "120 min")], 200, (0, 120), (0, 1200), ((400, "400"), (800, "800"), (1200, "1,200")), ROYAL, 58, 366)
line(d, y, [(0, 0), (25, 380), (50, 790), (75, 1150)], [], 200, (0, 120), (0, 1200), (), OCHRE, 58, 366, 0)
d.text(X(120), Y(180) - 14, "perfecting as she went", 14, 1, ROYAL, 180, "end"); d.text(X(78), Y(1120), "drafting", 14, 1, OCHRE, 100)
end(d, y1 + 4, "Words on the page. The blue words were beautiful. There were 180 of them, and the report needed a thousand.")

d = D("twelve-small-boxes", "Twelve small boxes"); y = d.y + 8
for i, s in enumerate(("early days", "first pastor", "the choir", "the roof", "the school", "the women", "youth", "missions", "the storm", "today", "thanks", "photographs")):
    x, t = 20 + i % 3 * 122, y + i // 3 * 66; done = i in (1, 2, 5, 11); d.add(R(x, t, 116, 58, GOLD if done else WHITE, 0, NAVY, 1.2)); d.text(x + 9, t + 21, s, 14, done, NAVY, 104)
    if done: d.add(TICK(x + 95, t + 42))
    if i == 0: d.text(x + 9, t + 44, "Monday", 13.5, 1, OCHRE)
end(d, y + 288, "The end of the first week. He did not begin with the first box. He began with the easiest.")

d = D("whose-voice-is-this", "Whose voice is this?"); y = d.y
y = sheet(d, y, "{b1:Mosquito nets are one of the cheapest ways to protect our children from malaria.} {m2:The World Health Organization\u2019s yearly World Malaria Report treats treated nets as a key means of prevention.} {h3:For families here who cannot afford a hospital bill, one net may prevent far greater costs later.}", 16)
y = notes(d, y, "Hers: the point", "The source: named, and in one sentence", "Hers again: what it means in Ikot Ekpene")
end(d, y, "The source has come to help, and it has gone home. She is still in charge of the house.")

d = D("four-notes-in-a-margin", "Four notes in a margin"); y = d.y + 4
d.add(R(20, y, 176, 344, WHITE, 0, NAVY, 1.3)); q = y + 20; N = {1: (1, "Church history. Cut."), 3: (2, "No example. Add the pepper stall."), 4: (3, "My best reason! Move to the end."), 5: (4, "Join us when? Where?")}
for i, n in enumerate((3, 4, 3, 4, 3, 2)):
    for j in range(n): d.add(R(34, q + j * 12, 148 if j < n - 1 else 90, 6, GOLD if i == 4 else GREY, 0))
    if i in N: k, s = N[i]; d.add(C(212, q + 6, 9, WHITE, NAVY)); d.text(212, q + 10, str(k), 12, 1, NAVY, 20, "middle"); d.text(230, q + 11, s, 14.5, 1, OCHRE, 150)
    q += n * 12 + 17
end(d, y + 374, "A machine would have found her two spelling mistakes. It would not have found any of these.")

d = D("six-lines-that-tell-the-truth", "Six lines that tell the truth"); y = d.y + 8; Q = []
for i, (s, c) in enumerate((("Unemployment, and what I think", MIST), ("Cause: few jobs", GOLD), ("Cause: few skills", MIST), ("My cousin. So what?", CREAM), ("Cause: few jobs, again", GOLD), ("Somebody must do something", CREAM)), 1):
    d.add(R(20, y, 296, 34, c, 0, NAVY, 1.1)); d.text(32, y + 22, str(i), 15, 1, NAVY); d.text(52, y + 22, s, 15, c == GOLD, NAVY, 258); Q.append(y + 17); y += 42
d.add(f'<path d="M316 {Q[1]:g}H340V{Q[4]:g}H316" stroke="{RED}" stroke-width="1.8" fill="none"/>'); d.text(346, (Q[1] + Q[4]) / 2 + 5, "twice", 14, 1, RED, 40)
end(d, y + 18, "Six paragraphs of good sentences. It needed one line each to show that two were the same, and two had no point.")

d = D("where-both-readers-stopped", "Where both readers stopped"); y = d.y + 8; W = (190, 286)
for x, s in zip(W, ("a teacher", "a parent")): d.text(x + 45, y + 4, s, 14, 1, NAVY, 90, "middle")
y += 16
for s, v in (("The opening story", "11"), ("The main point", "10"), ("The activities", "11"), ("The budget", "00")):
    d.text(20, y + 28, s, 15, v == "00", NAVY if v == "00" else INK, 160)
    for x, k in zip(W, v): d.add(R(x, y, 90, 46, STEEL if k == "1" else RED, 0, NAVY, 1.1)); d.text(x + 45, y + 28, "clear" if k == "1" else "lost", 14, 1, NAVY if k == "1" else WHITE, 80, "middle")
    y += 52
end(d, y + 18, "One lost reader may have been tired. Two, in the same place, have found a hole in the road.")
