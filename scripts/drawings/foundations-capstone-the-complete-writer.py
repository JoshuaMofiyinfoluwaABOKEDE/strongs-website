"""Lesson pictures for the Foundations Capstone. Run: python3 scripts/drawings/foundations-capstone-the-complete-writer.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("foundations-capstone-the-complete-writer")

d = D("two-writers-six-marks", "Two writers, six marks"); y = d.y + 6
for x, h in ((130, "Aisha, Kano"), (264, "Daniel, Benin")): d.text(x, y + 6, h, 14, 1, NAVY, 124)
y += 20
for s, a, b in (("Clarity", 5, 3), ("Structure", 3, 2), ("Reader", 2, 5), ("Sources", 5, 3), ("Process", 4, 2), ("Integrity", 5, 5)):
    d.text(20, y + 17, s, 14, 0, INK, 100)
    for x, n in ((130, a), (264, b)):
        for i in range(5): d.add(R(x + i * 23, y, 20, 24, (GOLD if n < 3 else STEEL) if i < n else WHITE, 0, NAVY, 1))
    y += 34
end(d, y + 6, "Gold: the marks to work on first. (Invented ratings.) Draw your own, today and at the end.")

d = D("counts-and-weights", "How often, and how serious?"); y = d.y + 6
X = lambda v: 50 + v * 20; Y = lambda v: y + 210 - v * 20
d.add(P(f"M50 {y:g}V{y+210:g}H372", s=NAVY, sw=1.5)); d.text(210, y + 234, "how many times in 3,400 words", 13.5, 0, MUTED, 260, "middle"); d.add(f'<g transform="rotate(-90 34 {y+105:g})">' + T(34, y + 105, "how much harm", 13.5, 0, MUTED, "middle") + "</g>")
for n, h, s, g, dx, dy, a in ((14, 4.6, "comma splices", 0, 0, -16, "middle"), (9, 6.6, "long paragraphs", 1, 0, -16, "middle"), (4, 9, "figures with no source", 1, 14, 5, "start"), (2, 1.4, "spelling", 0, 14, 5, "start"), (3, 3, "tense shifts", 0, 14, 5, "start")):
    d.add(C(X(n), Y(h), 8, GOLD if g else STEEL, NAVY)); d.text(X(n) + dx, Y(h) + dy, s, 14, g, NAVY, 190, a)
end(d, y + 264, "Fourteen splices make a page untidy. Four figures from nowhere make it untrue.")

d = D("can-it-be-done", "Can it be done?"); y = d.y + 56
for i, s in enumerate(("readers", "size", "research", "care", "stretch")): d.add(f'<g transform="rotate(-50 {212+i*38} {y})">' + T(212 + i * 38, y, s, 13.5, 1, NAVY) + "</g>")
y += 10
for s, t, g in (("Education in Nigeria", (0, 0, 1, 1, 1), 0), ("My uncle\u2019s secret court case", (1, 1, 0, 1, 1), 0), ("Rice prices, worldwide", (1, 0, 1, 0, 1), 0), ("How one youth group kept a phone fast for Lent", (1, 1, 1, 1, 1), 1)):
    d.text(20, y + (24 if len(d.lines(s, 14, g, 170)) < 2 else 14), s, 14, g, NAVY if g else INK, 170)
    for i, v in enumerate(t): d.add(R(196 + i * 37, y - 2, 34, 40, (GOLD if g else MIST) if v else WHITE, 0, NAVY, 1) + (P(f"M{206+i*37} {y+18}l5 6l10 -14", s=NAVY, sw=2.4) if v else P(f"M{207+i*37} {y+11}l12 14M{219+i*37} {y+11}l-12 14", s=RED, sw=2.2)))
    y += 50
end(d, y + 28, "One cross is enough to sink a project. Move the topic until it has none.")

d = D("more-than-you-will-use", "More than you will use"); y = d.y + 6
y = bars(d, y, (("Pages of notes gathered", 46), ("Pages marked as useful", 21), ("Pages used in the first draft", 9), ("Pages in the final piece", 6, GOLD)))
end(d, y + 2, "The reader sees only the gold. But the reader can feel the rest. (Invented figures.)")

d = D("the-weight-of-each-part", "3,200 words, drawn to scale"); y = d.y + 4
for n, s, c in ((300, "Opening: he waits for rain", CREAM), (450, "The change", MIST), (400, "Why it matters", MIST), (600, "Adapting in the field", GOLD), (600, "What helps", GOLD), (350, "What does not", MIST), (300, "What readers can do", MIST), (200, "Closing: the second rain", CREAM)):
    h = n * .125; d.add(R(20, y, 64, h, c, 0, NAVY, 1.1)); d.text(52, y + h / 2 + 5, str(n), 14, 1, NAVY, 60, "middle"); d.text(98, y + h / 2 + 5, s, 14.5, 1 if c == GOLD else 0, NAVY if c == GOLD else INK, 284); y += h
end(d, y + 22, "It opens and closes with the same man. The heaviest parts are the ones that help the reader most.")

d = D("one-subject-four-voices", "One subject, four voices"); y = d.y + 4
y = table(d, y, ("Piece", "Reader", "Voice"), (("{b:Report}", "the board", "exact"), ("{b:Profile}", "a church magazine", "warm"), ("{b:Column}", "a state newspaper", "firm"), ("{b:Letter}", "a bank", "brief")), (20, 130, 290), 15)
end(d, bars(d, y + 6, (("Report", 3000, GOLD, "3,000 words"), ("Profile", 900, None, "900"), ("Column", 800, None, "800"), ("Letter", 600, None, "600")), w=230, h=16) - 4, "All four are about young people and work in Aba. No paragraph appears twice.")

d = D("kunles-three-weeks", "Kunle\u2019s eight weeks"); y = d.y + 20
pts = ((1, 900), (2, 1300), (3, 1350), (4, 1400), (5, 1400), (6, 2000), (7, 2700), (8, 3300)); y1, X, Y = line(d, y, pts, [(i, str(i)) for i in range(1, 9)], 190, (.7, 8.2), (0, 3500), ((0, "0"), (1000, "1,000"), (2000, "2,000"), (3000, "3,000")), x0=56)
d.text(X(3), Y(1400) - 20, "polishing page one", 14, 1, RED, 160, "middle"); d.text(X(5.6), Y(3200), "no deleting", 14, 1, OCHRE, 110, "middle"); d.text(214, y1 - 8, "week", 13.5, 0, MUTED, 50, "middle")
end(d, y1 + 20, "He did not get better in week six. He only stopped going back. (Invented figures.)")

d = D("where-the-voice-went", "Where did the voice go?"); y = d.y
y = sheet(d, y, "Baba Lamidi looks at the sky before he looks at his phone.", 16, head="Page 1")
y = sheet(d, y, "{r:Stakeholder engagement} within the {r:agrarian value chain} remains {r:suboptimal.}", 16, fill=WHITE, head="Page 7")
y = sheet(d, y, "He planted on a Tuesday, after the second rain.", 16, head="Page 14")
end(d, y, "Page 7 is not wrong. It has only forgotten who is reading.")

d = D("one-borehole-three-openings", "What the first words promise"); y = d.y
for h, s, p in (("Narrative", "{h:For seven months, Mama Doosuur} walked two kilometres before dawn \u2026", "A time and a woman. Something will happen."), ("Persuasive", "Seven months without water {h:is not an inconvenience; it is a failure} \u2026", "A judgement. Reasons will follow."), ("Professional", "Dear Chairman, {h:I write to report} that the borehole was repaired on 3 May \u2026", "A purpose. You will be told what to do.")):
    y = sheet(d, y, s, 15, head=h) - 6; y = d.text(20, y, p, 14, 1, OCHRE) + 14
end(d, y)

d = D("seven-hundred-to-eighty", "From 700 words to 80"); y = d.y + 6
y = stack(d, y, (("Before", "2,700 words", ((700, RED), (1400, STEEL), (300, GOLD), (300, MIST))), ("After", "2,400 words", ((350, GOLD), (80, RED), (1700, STEEL), (270, MIST)))), h=44)
end(d, key(d, y - 6, (RED, "the history of printing"), (STEEL, "the argument about school libraries"), (GOLD, "the scene at the library club"), (MIST, "the ending")), "Her best scene was hidden in the middle. Now it opens the door.")

d = D("forty-four-to-thirteen", "From 44 words to 13"); y = d.y
y = sheet(d, y, "{x:It is important to note that there has been a significant increase in the number of} farmers {x:who are making the decision to} plant early-maturing {x:varieties of} maize {x:in recent years, which is} {x:due to the fact that} the rains have become less predictable.", 15.5, head="Before")
y = sheet(d, y, "More farmers {b:now} plant early-maturing maize, {b:because} the rains have become less predictable.", 16, head="After")
end(d, y, "Nearly every word of the second was already in the first, waiting to be let out.")

d = D("what-became-of-the-comments", "Eighteen comments"); y = d.y + 6
for h, n, g, s in (("Act now", 9, 5, "wrong facts, and places where readers were lost"), ("Consider", 5, 0, "good ideas for a slightly different piece"), ("Set aside", 4, 0, "\u201cMake it more academic\u201d")):
    d.text(20, y + 6, h, 15, 1, NAVY)
    for i in range(n): d.add(R(20 + i * 40, y + 18, 34, 34, GOLD if i < g else STEEL if h == "Act now" else WHITE, 0, NAVY, 1.1)); i < g and d.text(37 + i * 40, y + 41, "2", 16, 1, NAVY, 30, "middle")
    d.text(20, y + 74, s, 14, 0, INK); y += 104
end(d, y - 6, "Gold: two readers said the same thing, each alone. Those are never a matter of taste. (Invented figures.)")

d = D("the-portfolio-as-a-path", "The first five minutes"); y = d.y + 10; x = 20
for n, c in ((.5, MIST), (1, STEEL), (1, STEEL), (.5, MIST), (2, GOLD)): d.add(R(x, y, n * 72, 46, c, 0, NAVY, 1.2)); x += n * 72
for m in range(6): d.text(min(max(20 + m * 72, 24), 376), y + 64, str(m), 13, 0, MUTED, 20, "middle")
y += 96
for a, b in (("Cover", "Whose is it? What is it?"), ("Contents", "Can I find things?"), ("Introduction", "What should I look for?"), ("Audience note", "Who was this for?"), ("Page 1 of the major piece", "Now I am reading.")): g = b.startswith("Now"); d.text(20, y, a, 14.5, 1, OCHRE if g else NAVY, 180); d.text(206, y, b, 14, 0, INK, 178); y += 26
end(d, y + 6, "By the third minute she has an opinion of you. (Invented times.)")

d = D("claims-and-evidence", "Claims, and evidence"); y = d.y + 4
end(d, table(d, y, ("A claim", "The evidence"), (("{m:My punctuation has improved a lot.}", "{h:14 splices in the first draft; none in the last.}"), ("{m:I worked very hard.}", "{h:Nine sessions; 4,100 words written; 800 cut.}"), ("{m:I learnt so much.}", "{h:My best scene stood on page 11. Now it opens the piece.}"), ("{m:Readers enjoyed it.}", "{h:\u201cI missed my stop,\u201d said one.}")), (20, 178), 15), "Cover the left side. Has anything been lost? (Invented examples.)")

d = D("the-year-ahead", "Emeka\u2019s year"); y = d.y + 10; w = 24
for i in range(12): d.add(R(92 + i * w, y, w, 26, GOLD if i in (2, 5, 8) else WHITE, 0, NAVY, 1)); d.text(92 + i * w + w / 2, y + 18, str(i + 1), 13, 1 if i in (2, 5, 8) else 0, NAVY, 24, "middle")
d.text(20, y + 18, "month", 13.5, 0, MUTED); y += 40
for s, ps in (("study", ((0, 4), (6, 5))), ("reading", ((0, 2.6), (3, 2.6), (6, 2.6), (9, 2.6))), ("writing", tuple((i + .3, .4) for i in range(12))), ("mentor", tuple((i + .3, .4) for i in range(12)))):
    d.text(20, y + 18, s, 14, 1, NAVY, 70); hline(d, 92, y + 13, 380, "#c3ccd6", 1); [d.add(R(92 + a * w, y + 4, b * w, 18, STEEL, 0, NAVY, 1)) for a, b in ps]; y += 34
end(d, y + 14, "Gold: stop, and look at the plan. A plan that is never looked at is only a wish.")
