"""Lesson pictures for Summary and Precis Writing. Run: python3 scripts/drawings/summary-and-precis-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("summary-and-precis-writing")


def squares(d, y, n, gold=(), per=17):
    """One small square for each word."""
    s = 362 / per
    for i in range(n): d.add(R(20 + i % per * s, y + i // per * s, s - 3.3, s - 3.3, GOLD if i in gold else MIST, 0, NAVY, .9))
    return y + ((n - 1) // per + 1) * s


d = D("the-whole-and-the-third", "The whole, and the third"); y = d.y + 6
for h, n, g in (("The passage", 95, 0), ("The summary", 33, 1)): d.text(20, y + 6, h, 15, 1, NAVY); d.text(380, y + 6, f"{n} words", 14, 0, INK, 120, "end"); y = squares(d, y + 18, n, range(n) if g else (), 20) + 24
end(d, y, "Problem, effects, plan, deadline. What became of the other words? Read them again, and see whether you miss any.")

d = D("where-to-look-first", "Where should you look first?"); y = d.y + 6
for h, ps in (("News report", ((0, 14, GOLD),)), ("Editorial", ((6, 14, GOLD), (84, 14, GOLD))), ("Circular", ((0, 20, GOLD),)), ("Story", ((74, 20, CREAM),)), ("Sermon", ((0, 6, GOLD), (86, 14, GOLD)))):
    d.text(20, y + 6, h, 14.5, 1, NAVY); d.add(R(20, y + 14, 360, 26, MIST, 0, NAVY, 1.1))
    for a, w, c in ps: d.add(R(20 + a * 3.6, y + 14, w * 3.6, 26, c, 0, NAVY, 1.1))
    y += 58
d.text(20, y + 2, "beginning", 13, 0, MUTED); d.text(380, y + 2, "end", 13, 0, MUTED, 60, "end")
end(d, y + 30, "The story\u2019s gold is pale because it is seldom said aloud. You have to notice what has changed.")

d = D("what-stays-in-the-sieve", "What stays in the sieve?"); y = d.y
y = sheet(d, y, "Reading aloud to young children has many benefits. {x:When a mother in Enugu reads a story to her four-year-old every night,} the child {h:hears new words and learns how sentences work.} Children who are read to also {h:learn to sit still and listen,} {x:a skill that serves them well in the classroom.} Most importantly, shared reading {h:builds a bond} between parent and child. {x:Is there any better gift a parent can give?}", 15)
end(d, y, "Gold: three points. Struck out: a picture, a remark and a flourish. They were what made it pleasant to read, and they are not what it says.")

d = D("from-nineteen-to-eight", "From nineteen notes to eight"); y = d.y + 6
y = bars(d, y, (("Everything that she underlined", 19), ("Five said the same as another", 14), ("Five were only examples", 9), ("One belonged inside another", 8, GOLD, "8 points")), 19, w=300)
end(d, y, "The circular was 350 words long. If your list has twenty points, you are still carrying the furniture.")

d = D("the-same-news-in-ten-words", "Whose words are these?"); y = d.y + 6
import re as _re
K = lambda s: _re.sub(r"[^a-z']", "", s.lower())
O = "It has become increasingly apparent to the management of the hospital that the number of patients who fail to keep their scheduled appointments has been steadily rising over the past several months, leading to considerable waste of the doctors' valuable time.".split(); Z = {K(w) for w in O}
for h, t in (("The original", " ".join(O)), ("A copy, with holes in it", "It has become apparent that the number of patients who fail to keep appointments has been rising, leading to waste of doctors' time."), ("Her own words", "More and more patients are missing appointments, wasting doctors' time.")):
    ws = t.split(); g = [i for i, w in enumerate(ws) if K(w) in Z] if h != "The original" else []; d.text(20, y + 6, h, 15, 1, NAVY); d.text(380, y + 6, f"{len(ws)} words", 14, 0, INK, 120, "end"); y = squares(d, y + 18, len(ws), g, 20) + 24
end(d, y, "Gold: the hospital\u2019s own words. In the last row they are \u201cpatients\u201d, \u201cappointments\u201d, \u201cdoctors\u2019\u201d and \u201ctime\u201d, and nobody could do without those.")

d = D("three-little-joins", "Three little joins"); y = d.y + 6
for j, s in (("so", "The first caused the second."), ("and", "Both are true. That is all."), ("but", "The second is a surprise.")):
    d.add(R(20, y, 140, 44, MIST, 0, NAVY, 1.1)); d.text(90, y + 28, "Prices rose", 14.5, 0, NAVY, 130, "middle"); d.add(R(160, y + 5, 60, 34, GOLD, 0, NAVY, 1.3)); d.text(190, y + 28, j, 17, 1, NAVY, 60, "middle"); d.add(R(220, y, 160, 44, MIST, 0, NAVY, 1.1)); d.text(300, y + 28, "farmers used manure", 14.5, 0, NAVY, 156, "middle"); d.text(20, y + 66, s, 14.5, 0, INK); y += 96
end(d, y - 4, "Go back to the page. Which of the three did the writer say?")

d = D("a-small-copy-in-proportion", "A small copy, in proportion"); y = d.y + 8
CC = (MIST, STEEL, CREAM, GOLD)
for h, ns in (("The speech: 240 words", (48, 48, 60, 84)), ("The precis: 80 words", (16, 16, 20, 28))):
    d.text(20, y + 4, h, 15, 1, NAVY); x = 20
    for n, c in zip(ns, CC): d.add(R(x, y + 14, n * 1.5, 40, c, 0, NAVY, 1.1)); d.text(x + n * .75, y + 39, str(n), 13.5, 1, NAVY, 50, "middle"); x += n * 1.5
    y += 82
end(d, key(d, y + 6, (MIST, "past floods"), (STEEL, "what they cost"), (CREAM, "what the council will do"), (GOLD, "what residents must do")) + 4, "Like a good photograph: everything is smaller, and nobody has moved.")

d = D("down-to-the-line", "Down to the line"); y = d.y + 20; y0 = y
for h, n, s, g in (("First draft", 118, "everything that seemed important", 0), ("Second draft", 99, "\u201cIt is important to note that\u201d has gone", 0), ("Final copy", 91, "two sentences have become one", 1)):
    d.text(20, y + 6, h, 14.5, 1, NAVY); d.add(R(20, y + 14, n * 2.6, 26, GOLD if g else STEEL, 0, NAVY, 1.1)); d.text(28 + n * 2.6, y + 33, str(n), 15, 1, NAVY, 50); d.text(20, y + 60, s, 14, 0, INK); y += 84
x = 20 + 90 * 2.6; d.add(f'<path d="M{x:g} {y0-8:g}V{y-24:g}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 4"/>'); d.text(x, y0 - 14, "90", 14, 1, RED, 40, "middle")
end(d, y, "One word over the target is quite safe. Twenty-eight are not.")

d = D("what-moves-back-a-step", "What moves back a step?"); y = d.y
y = table(d, y + 4, ("He said it", "You report it", "Why"), (("{h:We}", "{h:they}", "you are not the builder"), ("{h:will} finish", "{h:would} finish", "it was said in the past"), ("{h:this} hall", "{h:that} hall", "you may be somewhere else"), ("{h:tomorrow.}", "{h:the next day.}", "his tomorrow is over")), (20, 128, 238), 16)
y = sheet(d, y, "{b:The builder said that} they would finish that hall the next day.", 16)
end(d, y, "Four words move, and all for one reason: the person speaking has changed.")

d = D("only-what-was-asked", "Only what was asked"); y = d.y
d.text(20, y + 4, "Question: give three reasons for the market\u2019s decline.", 14.5, 1, NAVY, 360); y += 32
y = sheet(d, y, "{m:Our market was once the largest in the district, and people came from as far away as Kabba.} Now {h:a new supermarket on the highway} takes many of our customers. {m:Some families have left the town altogether.} {h:The road to the market has become too bad} for lorries, and {h:the levies have been raised twice.} {m:The council should mend the road before the rains.}", 15)
end(d, y, "Grey: a memory, a result and a remedy. All true, and none of them asked for.")

d = D("sixty-minutes-five-lines", "Sixty minutes, five lines"); y = d.y + 10; x = 20
rows = ((6, MIST, "prayer and greetings"), (40, STEEL, "discussion"), (7, CREAM, "stories, and the matter of the cups"), (4, GOLD, "what was decided"), (3, OCHRE, "who will do it, and by when"))
for n, c, s in rows: d.add(R(x, y, n * 6, 48, c, 0, NAVY, 1.1)); x += n * 6
y += 76
for n, c, s in rows: d.add(R(20, y - 13, 16, 16, c, 0, NAVY, 1)); d.text(66, y, str(n), 15, 1, NAVY, 40, "end"); d.text(78, y, s, 14.5, 1 if c in (GOLD, OCHRE) else 0, NAVY if c in (GOLD, OCHRE) else INK, 300); y += 27
end(d, y + 10, "Seven minutes out of sixty. Write those down as they happen, for they go by very fast.")

d = D("four-words-that-fell-off", "What fell off on the way?"); y = d.y
y = sheet(d, y, "{h:In the three schools studied,} pupils who attended the after-school reading club scored {h:somewhat} higher in English, though {h:the difference was small} and {h:other factors may explain it.}", 15.5, head="What was found")
y = sheet(d, y, "{r:The reading club raises English scores.}", 17, head="What was pinned up") - 6
end(d, y + 4, "Six words, and all four of the gold parts have gone. Next year somebody will spend money because of this notice.")
