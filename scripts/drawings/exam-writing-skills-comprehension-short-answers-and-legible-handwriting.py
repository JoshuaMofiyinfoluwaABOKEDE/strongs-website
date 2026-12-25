"""Lesson pictures for Exam Writing Skills. Run: python3 scripts/drawings/exam-writing-skills-comprehension-short-answers-and-legible-handwriting.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("exam-writing-skills-comprehension-short-answers-and-legible-handwriting")

d = D("the-words-that-decide", "The words that decide"); y = d.y
y = sheet(d, y, "3. {r1:Explain} {h2:two} causes of {i3:flooding} in Nigerian {h4:towns since 2010.} {m5:(8 marks)}", 18, 2)
end(d, notes(d, y + 4, "Command: say why or how. A list will not do.", "Limit: not three. The third earns nothing.", "Topic: not drought, and not rain in general.", "Limits of place and time: not villages, and not 1975.", "Eight marks for two causes: four for each. A point, a reason and an example."))

d = D("where-tobis-time-went", "Where Tobi\u2019s time went"); y = d.y + 6
y = stack(d, y, (("What the marks asked for", "100 marks", ((40, MIST), (30, MIST), (30, MIST))), ("Her first paper", "100 minutes", ((70, GOLD), (15, STEEL), (15, STEEL))), ("Her next paper", "100 minutes", ((40, STEEL), (30, STEEL), (30, STEEL)))), h=40)
end(d, y, "Question 1, question 2, question 3. In the second paper the minutes follow the marks.")

d = D("reading-or-writing", "Eight hours of revision"); y = d.y + 6
for h, ps in (("Pupil A", ((7.5, STEEL, "reading notes"), (.5, GOLD, ""))), ("Pupil B", ((2, STEEL, "reading"), (4, GOLD, "timed writing"), (2, CREAM, "checking")))):
    d.text(20, y + 6, h, 15, 1, NAVY); x = 20
    for n, c, s in ps: b = n * 45; d.add(R(x, y + 16, b, 46, c, 0, NAVY, 1.1)); s and d.text(x + b / 2, y + 44, s, 14, 1, NAVY, b, "middle"); x += b
    y += 92
end(d, y - 6, "Gold: pen on paper, against the clock. The examination will be all gold. (Invented hours.)")

d = D("the-passage-marked-up", "Six marks and no more"); y = d.y
y = sheet(d, y, "\u2026 watch the gutters {h1:with dread.} \u2026 rubbish \u2026 {h2:blocks the water\u2019s path.} \u2026 the street becomes {h3:a brown river} \u2026 {h4:Yet} the same residents who complain loudest \u2026 The council\u2019s exercise has helped {h5:a little,} but {h6:until} each household \u2026", 15.5)
end(d, notes(d, y + 4, "feeling", "cause", "figure of speech", "here comes the real opinion", "faint praise", "the condition: what must change"), "Mark more than this, and nothing will stand out.")

d = D("stated-or-suggested", "How many steps from the page?"); y = d.y + 8
for i, (h, q, a) in enumerate((("Literal", "What blocks the drains?", "It is written there."), ("Inferential", "Why do they move their goods?", "Join two clues."), ("Evaluative", "Will the exercise solve it?", "Clues, and your judgement."))):
    d.text(20, y + 8, h, 15.5, 1, NAVY); d.text(20, y + 28, q, 14.5, 0, INK); y += 44
    page(d, 20, y, 44, 52, 4)
    for j in range(i + 1): d.add(R(76 + j * 62, y + 10 , 54, 32, (STEEL, STEEL, GOLD)[j], 0, NAVY, 1.1)); d.text(103 + j * 62, y + 31, ("clue", "clue", "you")[j], 14, 1, NAVY, 50, "middle")
    d.text(76, y + 62, a, 14, 1, OCHRE, 300); y += 88
end(d, y)

d = D("does-it-fit-the-gap", "Does it fit the gap?"); y = d.y + 8
d.text(20, y + 8, "Residents watch the gutters with \u2026", 16, 0, INK); y += 26
for w, r, ok in (("fear", "a noun, like \u201cdread\u201d", 1), ("fearful", "an adjective", 0), ("afraid", "an adjective", 0), ("frighten", "a verb", 0)):
    d.add(R(20, y, 140, 40, GOLD if ok else WHITE, 0, NAVY if ok else RED, 1.4)); d.text(90, y + 26, w, 16.5, 1, NAVY if ok else RED, 130, "middle", 0 if ok else 1); d.text(176, y + 26, r, 15, 0, INK, 200); y += 50
end(d, y + 14, "All four are about being afraid. Only one can stand after \u201cwith\u201d.")

d = D("one-mark-one-point", "One mark, one point"); y = d.y
tick = lambda x, y: d.add(P(f"M{x:g} {y:g}l6 8l13 -19", s=RED, sw=3))
y0 = y; y = sheet(d, y, "The skin is the largest organ and it is very important to us in many ways because without it we could not live, and it covers the body, which helps us, and also it {h:keeps out germs} and so on.", 14.5, head="First answer"); tick(346, y0 + 24)
y0 = y; y = sheet(d, y, "1. It {h:protects the body} from germs. / 2. It helps to {h:control temperature,} by sweating.", 15.5, head="Second answer"); tick(320, y0 + 24); tick(346, y0 + 24)
end(d, y, "\u201cState two functions of the skin.\u201d (2) The first took four minutes and the second took one.")

d = D("a-ten-mark-answer", "Where ten marks come from"); y = d.y + 6
for h, s, n, c in (("Definition", "movement from rural areas to towns", 1, MIST), ("Point 1", "in search of employment", 1, GOLD), ("Explain", "farming pays little; cities have trade and industry", 2, CREAM), ("Example", "Lagos, Kano, Port Harcourt", 1, WHITE), ("Point 2", "better social amenities", 1, GOLD), ("Explain", "few schools, hospitals, little light or water", 2, CREAM), ("Example", "a family moves for its children\u2019s school", 2, WHITE)):
    H = 26 + n * 18; d.add(R(20, y, 90, H, c, 0, NAVY, 1.1)); d.text(65, y + H / 2 + 5, h, 14, 1, NAVY, 86, "middle"); d.text(122, y + (H / 2 + 5 if len(d.lines(s, 14, 0, 216)) < 2 else H / 2 - 4), s, 14, 0, INK, 216); d.text(380, y + H / 2 + 6, str(n), 17, 1, RED, 30, "end"); y += H
d.text(380, y + 22, "10", 19, 1, RED, 40, "end"); hline(d, 350, y + 2, 380, RED, 1.6)
end(d, y + 44, "A bare list of two causes would have won three. The explanations are worth more than the points.")

d = D("from-passage-to-points", "What to take, what to leave"); y = d.y
y = sheet(d, y, "{h1:Phones fill their spare hours,} {m:and my own nephew once walked into a gutter while looking at one.} {h2:Books cost more than most families can spare;} {m:a novel in our town is N5,000.} {h3:Many schools have no library} {m:(ours became a store for chairs).} And {h4:few children ever see a parent read.}", 15)
end(d, notes(d, y + 4, "Phones take their free time.", "Books are too dear.", "Many schools have no library.", "They do not see their parents read."), "Grey: true, interesting, and not wanted.")

d = D("four-features-of-a-line", "Shape, size, space, slope"); y = d.y + 14
import random
rnd = random.Random(4)
for ok in (0, 1):
    for i in (0, 34): hline(d, 20, y + 20 + i, 380, "#b9c8d8", 1)
    x = 30
    for w in ("Good", "harvest", "today"):
        for k, ch in enumerate(w):
            sz = 34 if ok else rnd.choice((22, 28, 36, 42)); dy = 0 if ok else rnd.choice((-9, -4, 3, 7)); a = -6 if ok else rnd.choice((-24, 10, -8, 20))
            d.add(f'<g transform="translate({x:g} {y+54+dy:g}) skewX({a})">' + T(0, 0, ch, sz, 0, NAVY if ok else RED) + "</g>"); x += width(ch, sz) + (1.5 if ok else -1)
        x += 17 if ok else 2
    y += 92
end(d, notes(d, y, "Shape: is every letter itself? Close the a, d, g and o.", "Size: small letters all of one height.", "Space: the width of a small o between words.", "Slope: one direction, and feet on the line."))

d = D("ibrahims-saturdays", "Six Saturdays"); y = d.y + 14
for i, (m, w) in enumerate(((105, 17), (120, 17), (135, 18), (150, 19), (165, 20), (180, 21))):
    h = m * .95; x = 30 + i * 58; d.add(R(x, y + 190 - h, 40, h, STEEL if i < 5 else GOLD, 0, NAVY, 1.1)); d.text(x + 20, y + 184, str(m), 13.5, 1, NAVY, 40, "middle"); d.text(x + 20, y + 210, f"week {i+1}", 12.5, 0, MUTED, 60, "middle"); d.text(x + 20, y + 236, str(w), 15, 1, RED, 40, "middle")
hline(d, 20, y + 190, 380, NAVY, 1.4)
end(d, y + 262, "In the bars: minutes of writing without a break. In red: words a minute, all of them readable. (Invented figures.)")

d = D("the-last-eight-minutes", "The last eight minutes"); y = d.y + 6
y = bars(d, y, (("Found 3(b), not answered", 4, GOLD), ("A question number put right", 2), ("\u201clegislature\u201d changed to \u201cjudiciary\u201d", 1), ("A figure made readable", 1)), top=5)
end(d, y + 2, "Marks saved: eight, in eight minutes. No other part of her paper paid so well. (Invented marks.)")
