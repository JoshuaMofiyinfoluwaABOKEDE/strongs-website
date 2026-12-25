"""Lesson pictures for Writing from Sources. Run: python3 scripts/drawings/writing-from-sources.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("writing-from-sources")
TICK = lambda x, y: P(f"M{x-8:g} {y:g}l6 7l12 -15", s=NAVY, sw=2.6)

d = D("who-is-talking", "Who is talking?"); y = d.y + 6
for x, h, v in ((20, "The parade", ((("Okoro says\u2026", 0, 60),), (("Bello says\u2026", 0, 60),), (("The ministry says\u2026", 0, 60),))), (206, "The led paragraph", ((("Her point", 1, 46),), (("Okoro, and Bello,", 0, 44),), (("and what it means", 1, 40),), (("Her conclusion", 1, 46),)))):
    d.text(x, y + 4, h, 15, 1, NAVY); q = y + 14
    for ((s, g, t),) in v: d.add(R(x, q, 174, t, GOLD if g else STEEL, 0, NAVY, 1.1)); d.text(x + 87, q + t / 2 + 5, s, 14.5, g, NAVY, 168, "middle"); q += t + 4
end(d, key(d, y + 232, (GOLD, "the writer"), (STEEL, "the people she has read")) + 4, "On the left there are three voices, and none of them is hers. On the right the same three have come to help her say something.")

d = D("six-went-in", "Eight found, six kept"); y = d.y + 6
for i, (s, w, c) in enumerate((("a government table of figures", "how many", GOLD), ("two studies of training schemes", "what works", GOLD), ("an NGO\u2019s report from Lagos", "one case", GOLD), ("two graduates, interviewed", "what it was like", GOLD), ("a blog, with no sources", "who says?", RED), ("a report from twenty years ago", "too old for this", RED))):
    ok = c == GOLD; d.add(R(20, y, 238, 40, c if ok else WHITE, 0, NAVY if ok else RED, 1.2)); d.text(32, y + 26, s, 14.5, 0, NAVY if ok else RED, 222); d.text(268, y + 26, w, 14, 0, INK if ok else RED, 116); y += 46
end(d, y + 14, "The words on the right are the reason. If you cannot write one, you do not yet know why the source is there.")

d = D("who-agrees-with-whom", "Who agrees with whom?"); y = d.y + 6
B = ((20, 0, "Okoro"), (260, 0, "Bello"), (20, 210, "the ministry"), (260, 210, "the villagers"))
for x, t, s in B: d.add(P(f"M{x+60} {y+t+22}L200 {y+128}", s=OCHRE, sw=2.4))
d.add(f'<path d="M50 {y+46}V{y+208}" stroke="{RED}" stroke-width="2" stroke-dasharray="6 5"/>'); d.text(56, y + 72, "Who", 14, 1, RED, 60); d.text(56, y + 90, "pays?", 14, 1, RED, 60)
for x, t, s in B: d.add(R(x, y + t, 120, 44, STEEL, 0, NAVY, 1.2)); d.text(x + 60, y + t + 28, s, 15, 1, NAVY, 118, "middle")
d.add(R(104, y + 100, 192, 56, GOLD, 0, NAVY, 1.4)); d.text(200, y + 123, "Nobody looks after", 15, 1, NAVY, 188, "middle"); d.text(200, y + 144, "them.", 15, 1, NAVY, 188, "middle")
end(d, y + 284, "All four meet in the middle, and two of them quarrel at the edge. The first is your evidence. The second is your essay.")

d = D("a-quotation-in-its-place", "The sandwich, cut open"); y = d.y
y = sheet(d, y, "{m1:In her study of twenty village projects,} Bello found that committees were decisive, describing one as {h2:\u2018the heartbeat of a water project\u2019} (2021, p. 34). {b3:The image is apt: without somebody to collect small levies and call the mechanic, the borehole may stand for years and give no water.} {m4:Ownership,} not drilling, decides whether the money lasts.", 16)
y = notes(d, y, "Bread: who, and about what", "Filling: seven words, exactly hers", "Bread: what the seven words show", "So what?")
end(d, y, "Many essays serve the filling by itself, on a plate, and wonder why nobody is satisfied.")

d = D("how-hard-does-it-push", "How hard does the verb push?"); y = d.y + 8
for s, w, e, c in (("suggests", 90, "It may be so. Let us look.", GOLD), ("finds", 170, "They looked, and here it is.", STEEL), ("shows", 250, "You may rely on this.", STEEL), ("proves", 360, "Nobody may argue.", RED)):
    d.text(20, y + 5, s, 15.5, 1, NAVY); d.text(380, y + 5, e, 14, 0, INK, 250, "end"); d.add(R(20, y + 13, w, 20, c, 0, NAVY, 1.1)); y += 54
d.add(R(20, y, 360, 62, CREAM, 0, NAVY, 1.2)); d.text(32, y + 25, "claims, admits, insists", 15.5, 1, NAVY, 340); d.text(32, y + 47, "These push at the person, and not at the fact.", 14, 0, INK, 340)
end(d, y + 90, "The study was small and careful. Gold is the verb that its own authors would have chosen.")

d = D("meal-in-one-paragraph", "MEAL, in one paragraph"); y = d.y
y = sheet(d, y, "{b1:Skills training works best when it is tied to real jobs.} {m2:Adeyemi} (2019) found that trainees who had worked with employers were far more likely to be hired, and a 2022 report from Lagos describes the same thing. {h3:The reason is simple enough: the man who has taught her for six months already knows what she can do.} {m4:Training} and jobs should be planned together.", 16)
y = notes(d, y, "Main idea: hers", "Evidence: theirs, and cited", "Analysis: hers", "Link: on to the next thing")
end(d, y, "Cover the evidence with your hand. If a point is still standing, the paragraph is yours.")

d = D("down-the-column", "Read down the column"); y = d.y + 8; W = (94, 190, 286)
for x, s in zip(W, ("How many?", "Why?", "Who pays?")): d.text(x + 46, y + 4, s, 14, 1, NAVY, 92, "middle")
y += 16; y0 = y
for h, v in (("Okoro", ("many, in five years", "no plan", "the state")), ("Bello", ("\u2014", "no committee", "the village")), ("Ministry", ("45 of 150", "no money", "the village")), ("Villagers", ("\u2014", "\u201cWhose was it?\u201d", "\u2014"))):
    d.text(20, y + 32, h, 14, 1, NAVY, 74)
    for i, (x, s) in enumerate(zip(W, v)): c = GOLD if i == 1 else WHITE if s == "\u2014" else CREAM if s == "the state" else STEEL if i == 2 else MIST; d.add(R(x, y, 92, 54, c, 0, NAVY, 1)); d.text(x + 46, y + (32 if width(s, 13.5, i == 1) < 86 else 23), s, 13.5, i == 1, NAVY, 86, "middle")
    y += 58
d.add(f'<rect x="187" y="{y0-3}" width="98" height="{y-y0+2}" fill="none" stroke="{NAVY}" stroke-width="3"/>')
end(d, y + 18, "Four people who have never met have said the same thing in the middle column. In the last one they part. In the first there are two holes.")

d = D("three-strands-one-rope", "Three strands, or one rope?"); y = d.y + 10
d.text(20, y + 4, "Joined by \u201calso\u201d", 15, 1, NAVY)
for i, s in enumerate(("Okoro: failures", "Bello: committees", "the ministry: no money")):
    t = y + 34 + i * 38; hline(d, 190, t - 5, 380, ROYAL, 3); d.text(20, t, s, 14.5, 0, INK, 170)
    if i: d.text(290, t - 19, "also", 14, 0, MUTED, 60, "middle")
y += 154; d.text(20, y, "Joined by a reason", 15, 1, NAVY)
import math
for k, c in ((0, OCHRE), (1, NAVY), (2, GOLD)): d.add(P("M" + "L".join(f"{20+i*6} {y+44+16*math.sin(i*.42+k*2.09):.1f}" for i in range(61)), s=c, sw=6))
for x, s, a in ((20, "what broke", "start"), (200, "what these had", "middle"), (380, "and why", "end")): d.text(x, y + 88, s, 14, 1, OCHRE, 170, a)
end(d, y + 116, "Pull on any one of the upper three, and it comes away. Now try the rope.")

d = D("why-do-they-disagree", "Why do they disagree?"); y = d.y + 14
y1, X, Y = line(d, y, [(0, 95), (2, 88), (4, 78), (6, 66), (8, 55), (10, 46)], [(0, "next door"), (5, "5 km"), (10, "10 km")], 200, (0, 10), (0, 100), ((50, "50"), (100, "100")), GREY, 50, 366)
for v, c in (((.6, 93), (1.2, 91), (1.8, 88)), GOLD), (((7.2, 60), (8, 55), (8.8, 51)), STEEL): 
    for a, b in v: d.add(C(X(a), Y(b), 8, c, NAVY))
d.text(X(2.4), Y(94), "Study A, in town: 90", 14, 1, OCHRE, 190); d.text(X(9.6), Y(34), "Study B, in the hills: 55", 14, 1, ROYAL, 200, "end")
end(d, y1 + 4, "Children in class, out of 100. (Illustrative figures.) They were both right. They had been standing at the two ends of one road.")

d = D("forty-five-of-what", "How far will it stretch?"); y = d.y + 6
d.add(R(20, y, 360, 230, WHITE, 0, GREY, 1.4), R(44, y + 44, 312, 170, MIST, 0, GREY, 1.4), R(92, y + 94, 216, 100, GOLD, 0, NAVY, 1.6))
d.text(200, y + 28, "The whole country: nobody has looked", 14.5, 0, MUTED, 340, "middle"); d.text(200, y + 74, "The whole state: not asked", 14.5, 0, NAVY, 300, "middle"); d.text(200, y + 126, "Three districts, in 2022:", 15, 1, NAVY, 210, "middle"); d.text(200, y + 150, "150 visited,", 15, 1, NAVY, 210, "middle"); d.text(200, y + 174, "45 dry", 18, 1, NAVY, 210, "middle")
end(d, y + 258, "The figure is true inside the gold box. Every step outside it is a guess, and you must say \u201cif\u201d.")

d = D("one-finding-four-doors", "One finding, four doors"); y = d.y
for h, s in (("A report", "Feeding programmes appear to improve attendance {h:(Adebayo, 2021, p. 14).}"), ("A newspaper", "Children who are fed at school come more often, {h:according to researchers at a Nigerian university.}"), ("A policy brief", "Expand school meals: they raise attendance.{h:\u00b9}".replace(".{h:\u00b9}", ". {h:\u00b9}")), ("A sermon", "{h:Somebody took the trouble to count,} and found that children who are fed come back.")): y = sheet(d, y, s, 15.5, head=h) - 8
end(d, y + 8, "Gold: how each one says thank you. None of them says nothing.")

d = D("every-name-twice", "Every name, twice"); y = d.y + 8; A = ("Bello 2021", "Eze 2020", "Ministry 2022", "Okoro 2020"); B2 = ("Adeyemi 2018", "Bello 2021", "Ministry 2022", "Okoro 2020")
for x, h, v, o in ((20, "In the text", A, B2), (240, "In the list", B2, A)):
    d.text(x, y + 4, h, 15, 1, NAVY)
    for i, s in enumerate(v): bad = s not in o; d.add(R(x, y + 16 + i * 52, 140, 42, WHITE if bad else STEEL, 0, RED if bad else NAVY, 2 if bad else 1.1)); d.text(x + 70, y + 42 + i * 52, s, 14.5, bad, RED if bad else NAVY, 136, "middle")
for i, s in enumerate(A):
    if s in B2: d.add(P(f"M160 {y+37+i*52}L240 {y+37+B2.index(s)*52}", s=NAVY, sw=1.6))
end(d, y + 250, "Eze is cited, and cannot be found. Adeyemi can be found, and was never cited. It took her four minutes with a ruler.")
