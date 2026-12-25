"""Lesson pictures for The Paragraph: Unity, Coherence and Flow. Run: python3 scripts/drawings/the-paragraph-unity-coherence-and-flow.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("the-paragraph-unity-coherence-and-flow")


def lines(d, x, y, w, n, last=.6, c=GREY):
    for i in range(n): d.add(R(x, y + i * 13, w * (last if i == n - 1 else 1), 6, c, 0))
    return y + n * 13


d = D("one-block-or-three", "One wall, or three doors?"); y = d.y + 6
for x, s in ((20, "Before"), (210, "After")): d.text(x, y + 4, s, 15, 1, NAVY); d.add(R(x, y + 16, 170, 196, WHITE, 0, NAVY, 1.3))
lines(d, 32, y + 32, 146, 12)
yy = y + 32
for s, n in (("Where and when", 2), ("What we did", 4), ("What comes next", 2)): d.text(222, yy + 6, s, 13, 1, OCHRE); yy = lines(d, 222, yy + 14, 146, n) + 16
end(d, y + 240, "Nothing has been added. The reader has been told where to breathe.")

d = D("too-wide-too-narrow", "How much room does it need?"); y = d.y + 8
for s, w, c, e in (("\u201cEducation is important.\u201d", 360, STEEL, "a shelf of books"), ("\u201cOur new library has changed how pupils read.\u201d", 150, GOLD, "five or six sentences"), ("\u201cOur school has 34 classrooms.\u201d", 8, STEEL, "nothing: it is finished")):
    d.text(20, y + 6, s, 15, 1, NAVY); d.add(R(20, y + 16, w, 26, c, 0, NAVY, 1.2)); d.text(20, y + 60, "needs " + e, 14, 0, INK); y += 88
end(d, y, "Too wide, and the paragraph drowns. Too narrow, and it is over before it has begun.")

d = D("peel-on-the-page", "Four jobs, one paragraph"); y = d.y
y = sheet(d, y, "{b1:Regular Bible study has made our youth fellowship more confident in sharing their faith.} {m2:Before} we began in January, only three members took part in outreach; by June, eighteen came every time. {h3:As they learned to explain John 3 and Romans 10 in their own words, they lost the fear of questions they could not answer.} {m4:This} growing confidence also changed how the fellowship prayed.", 16)
y = notes(d, y, "Point: what the paragraph will show", "Evidence: something that happened, with numbers", "Explanation: why the numbers changed", "Link: a step towards the next paragraph")
end(d, y, "Take out the third, and the reader must do the work. Most drafts take out the third.")

d = D("which-sentences-pull", "Which ones are pulling?"); y = d.y + 6
for s, v, c in (("Reading aloud builds vocabulary.", "the topic", NAVY), ("Children who hear stories learn words.", "pulls", NAVY), ("My daughter loves David and Goliath.", "pulls", NAVY), ("Goliath was six cubits and a span.", "out", RED), ("Many schools here lack libraries.", "\u2192 libraries", OCHRE), ("The government should build more.", "\u2192 libraries", OCHRE), ("It is a good way for families to bond.", "\u2192 family", OCHRE)):
    d.text(20, y + 8, s, 14, s[0:7] == "Reading", RED if c == RED else INK, 262); d.text(380, y + 8, v, 13, 1, c, 104, "end")
    if c == RED: hline(d, 20, y + 3, 20 + width(s, 14), RED, 1.3)
    hline(d, 20, y + 20, 380, PALE, 1); y += 36
end(d, y + 8, "Every sentence is true. Four of the seven belong somewhere else.")

d = D("three-kinds-of-bridge", "Three ways across"); y = d.y
for h, a, b in (("At the end", "{h:But the money was not enough.}", "The committee went to see the bank."), ("At the start", "\u2026They raised half of it by June.", "{h:Because the money was not enough,} they went to see the bank."), ("One word, in both", "\u2026The pupils loved the {h:books.}", "These {h:books} were given only once.")):
    d.text(20, y + 14, h, 15, 1, NAVY); y1 = sheet(d, y + 22, a, 15.5); y1 = sheet(d, y1 - 12, b, 15.5); y = y1 + 2
end(d, y, "Gold: the plank. Lay one, and the reader walks over. Lay three, and he looks down.")

d = D("where-the-breaks-come", "Why does it break here?"); y = d.y + 6
for s, r in (("The ferry had left at noon.", ""), ("At four o\u2019clock a canoe came.", "a new time"), ("On the far bank there was no road, only a boy.", "a new place"), ("\u201cIs this Igbede?\u201d I said.", "a new speaker"), ("\u201cIt was,\u201d said the boy.", "a new speaker"), ("But we could hear singing.", "a turn")):
    if r: d.text(20, y + 5, r, 13.5, 1, OCHRE); hline(d, 26 + width(r, 13.5, 1), y, 380, GOLD, 1.2); y += 24
    h = 24 if width(s, 15.5) < 340 else 46
    d.text(30, y + 6, s, 15.5, 0, INK, 345); y += h
end(d, y + 8, "Five breaks and five reasons. \u201cI had written enough\u201d is not one of them.")

d = D("four-ways-to-walk-through", "Four ways through one market"); y = d.y + 6
for h, w, c in (("By time", ("dawn", "noon", "four", "dusk"), STEEL), ("By space", ("gate", "yams", "peppers", "mosque"), MIST), ("By importance", ("smell", "noise", "theft", "fire"), CREAM), ("From problem to cure", ("drains", "floods", "a cart", "dry floor"), GOLD)):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 14
    for i, s in enumerate(w):
        x = 20 + i * 93; d.add(R(x, y, 74, 38, c, 0, NAVY, 1.1)); d.text(x + 37, y + 24, s, 14, 0, NAVY, 80, "middle")
        if i < 3: d.arrow(f"M{x+76:g} {y+19:g}h13")
    y += 66
end(d, y, "None of them is the right one. Choosing none of them is the only mistake.")

d = D("nine-signposts-or-one", "Too many signposts"); y = d.y
y = sheet(d, y, "Many youths here are unemployed. {h:Furthermore,} they have degrees. {h:Moreover,} there are few factories. {h:More so,} the farms are far. {h:In conclusion, therefore,} the government must act.", 16, head="Before: five")
y = sheet(d, y, "Many youths here are unemployed, {h:even though} most of them have degrees. The town has few factories, and the farms that could employ them are far away. They will go on leaving for the cities.", 16, head="After: one")
end(d, y, "In the first, every sentence has a signpost and nobody knows the way. In the second there is a road.")

d = D("the-chain", "Take hold of the last word"); y = d.y + 8
for i, (a, b) in enumerate((("Our church", "a literacy class"), ("The class", "adult learners"), ("These learners", "market women"), ("For them", "independence"))):
    x = 20 + i * 38; d.add(R(x, y, 108, 42, STEEL, 0, NAVY, 1.2)); d.add(R(x + 108, y, 134, 42, GOLD, 0, NAVY, 1.2)); d.text(x + 54, y + 26, a, 14, 0, NAVY, 110, "middle"); d.text(x + 175, y + 26, b, 14, 1, NAVY, 136, "middle")
    if i < 3: d.arrow(f"M{x+130:g} {y+44:g}V{y+66:g}")
    y += 70
end(d, key(d, y - 6, (STEEL, "known: we have just heard it"), (GOLD, "new: it will be known in a moment")) + 4, "Four sentences. The reader never has to let go.")

d = D("the-shape-of-the-sound", "Can you hear the shape?"); y = d.y + 6
for h, v in (("The borehole, before", (10, 5, 7, 4, 9, 18)), ("The grinding machine", (24, 9, 5, 12))):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 16
    for n in v: g = n == 5 and h[4] == "g"; d.add(R(20, y, n * 12, 18, GOLD if g else STEEL, 0, NAVY, 1)); d.text(28 + n * 12, y + 14, str(n), 14, g, NAVY, 40); y += 25
    y += 18
end(d, y - 2, "Words in each sentence. Gold: \u201cSome weeks they added nothing.\u201d It is the shortest, and it is the one that you remember.")

d = D("one-fire-four-paragraphs", "One market, four paragraphs"); y = d.y
y = table(d, y, ("Kind", "It answers", "How it might begin"), (("Narrative", "What happened?", "\u201cThe fire began behind the cloth stalls.\u201d"), ("Descriptive", "What is it like?", "\u201cOn market day you smell the pepper first.\u201d"), ("Expository", "How does it work?", "\u201cThe market is run by nine unions.\u201d"), ("Persuasive", "What should we do?", "\u201cThe drains must be built before June.\u201d")), (20, 112, 232), 14)
end(d, y, "Before you write, ask which question you are answering. If it is two of them, you have two paragraphs.")

d = D("read-only-the-first-lines", "Read only the first lines"); y = d.y + 6
for x, s in ((20, "Before"), (208, "After")): d.text(x, y + 4, s, 15, 1, NAVY)
y += 14
for i, (a, b) in enumerate((("A big problem.", "Graduates cannot find work."), ("My cousin, in 2022.", "One cause: the skills gap."), ("Many programmes.", "Help reaches too few."), ("It is bad.", "So close the gap, together."))):
    d.add(R(20, y, 162, 54, MIST, 0, GREY, 1.1), R(208, y, 172, 54, GOLD if i == 3 else STEEL, 0, NAVY, 1.2)); d.text(30, y + (31 if width(a, 14) < 142 else 23), a, 14, 0, MUTED, 142); d.text(218, y + (31 if width(b, 14, 1) < 154 else 23), b, 14, 1, NAVY, 154)
    if i < 3: d.arrow(f"M294 {y+56:g}v15")
    y += 74
end(d, y + 4, "On the left there are four remarks. On the right there is an argument, before anybody has read the paragraphs.")
