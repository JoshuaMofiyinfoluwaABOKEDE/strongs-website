"""Lesson pictures for Introduction to Writing Studies. Run: python3 scripts/drawings/introduction-to-writing-studies-theory-and-practice.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("introduction-to-writing-studies-theory-and-practice")

d = D("one-essay-marked-twice", "One class, two ways of marking"); y = d.y + 6
for h, a, b, c in (("Before: red ink on the last copy", 40, 38, RED), ("After: three comments on the draft", 11, 21, GOLD)):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 20
    for s, n, col in (("marks made", a, STEEL), ("errors, next time", b, c)): d.text(20, y + 16, s, 14, 0, INK, 126); d.add(R(146, y, n * 5, 22, col, 0, NAVY, 1)); d.text(154 + n * 5, y + 16, str(n), 14.5, 1, NAVY); y += 29
    y += 18
end(d, y - 2, "He wrote less, and they learnt more. (Invented figures. A real study would need more than one class.)")

d = D("not-a-straight-road", "One hour at a desk"); y = d.y + 10
lv = ("plan", "draft", "revise", "edit"); X = lambda m: 72 + m * 5; Y = lambda k: y + 170 - k * 50
for k, s in enumerate(lv): d.add(P(f"M72 {Y(k):g}H372", s="#d5dbe2", sw=1)); d.text(62, Y(k) + 5, s, 14, 1, NAVY, 60, "end")
def steps(ps, c, w, dash=""):
    p = f"M{X(ps[0][0]):g} {Y(ps[0][1]):g}" + "".join(f"H{X(a):g}V{Y(b):g}" for a, b in ps[1:]) + f"H{X(60):g}"; d.add(P(p, s=c, sw=w).replace("/>", dash + "/>"))
steps(((0, 0), (15, 1), (30, 2), (45, 3)), GREY, 2, ' stroke-dasharray="5 5"'); steps(((0, 0), (4, 1), (11, 0), (15, 1), (24, 2), (28, 1), (34, 0), (37, 1), (46, 2), (52, 1), (55, 3)), OCHRE, 3)
for m in (0, 20, 40, 60): d.text(X(m), y + 196, str(m), 13, 0, MUTED, 30, "middle")
d.text(222, y + 214, "minutes", 13, 0, MUTED, 80, "middle"); y += 244
d.add(P(f"M20 {y-5:g}h26", s=GREY, sw=2) + P(f"M20 {y+19:g}h26", s=OCHRE, sw=3)); d.text(56, y, "what the textbook says", 14, 0, INK); d.text(56, y + 24, "what she did", 14, 1, OCHRE)
end(d, y + 54, "She went back to her plan twice, and the second time was the best three minutes of the hour. (Invented.)")

d = D("a-door-you-cannot-go-back-through", "Before the door, and after"); y = d.y + 8
d.text(105, y + 6, "Before", 15, 1, RED, 160, "middle"); d.text(295, y + 6, "After", 15, 1, NAVY, 160, "middle"); y += 20
for a, b in (("\u201cI am a bad writer.\u201d", "\u201cThis kind of writing is new to me.\u201d"), ("\u201cWhat are the rules?\u201d", "\u201cWhat is this form for?\u201d"), ("\u201cHow long must it be?\u201d", "\u201cWho will use it?\u201d"), ("\u201cIt came out wrong.\u201d", "\u201cIt is a first draft.\u201d")):
    for x, s, f, c in ((20, a, WHITE, RED), (214, b, GOLD, NAVY)): d.add(R(x, y, 166, 54, f, 0, c, 1.1)); n = len(d.lines(s, 14.5, 0, 150)); d.text(x + 83, y + (32 if n == 1 else 23), s, 14.5, 0, INK, 150, "middle")
    d.arrow(f"M188 {y+27:g}H211"); y += 60
end(d, y + 14, "Nobody walks back from right to left. Once you have seen it, you have seen it.")

d = D("what-musa-was-thinking-about", "What was Musa thinking about?"); y = d.y + 6
y = stack(d, y, (("The first letter", "30 remarks", ((24, RED), (5, MIST), (1, GOLD))), ("The second letter", "30 remarks", ((9, RED), (13, MIST), (8, GOLD)))), h=40)
end(d, key(d, y, (RED, "words and spelling"), (MIST, "ideas"), (GOLD, "the reader")), "Nobody taught him a new word. He was only asked who would open the envelope. (Invented figures.)")

d = D("telling-and-transforming", "Six facts, two writers"); y = d.y + 6
d.text(20, y + 6, "Telling: as they came to mind", 15, 1, RED); y += 20
for i in range(6): d.add(R(20 + i * 61, y, 55, 44, STEEL, 0, NAVY, 1)); d.text(47 + i * 61, y + 28, str(i + 1), 16, 1, NAVY, 50, "middle")
y += 84; d.text(20, y + 6, "Transforming: what does she need?", 15, 1, NAVY); y += 20
d.add(R(20, y, 162, 44, GOLD, 0, NAVY, 1.3)); d.text(101, y + 28, "her question", 15, 1, NAVY, 150, "middle")
for i, n in enumerate((4, 2, 6)): d.add(R(196 + i * 62, y, 56, 44, STEEL, 0, NAVY, 1)); d.text(224 + i * 62, y + 28, str(n), 16, 1, NAVY, 50, "middle")
y += 58; d.text(20, y + 22, "left out:", 14, 0, MUTED)
for i, n in enumerate((1, 3, 5)): d.add(R(196 + i * 62, y, 56, 34, WHITE, 0, GREY, 1)); d.text(224 + i * 62, y + 23, str(n), 15, 0, MUTED, 50, "middle")
end(d, y + 62, "They knew the same things. The second one also knew what the facts were for.")

d = D("twenty-three-errors-four-lessons", "Twenty-three errors, four lessons"); y = d.y + 6
y = bars(d, y, (("\u201cThe education is important\u201d", 11, GOLD), ("Past and present mixed", 6), ("Spelling slips", 4), ("Missing apostrophes", 2)))
end(d, y + 2, "Twenty-three red marks would have hidden this. One lesson on \u201cthe\u201d will do half of the work. (Invented figures.)")

d = D("the-same-accident-three-ways", "One accident, three communities"); y = d.y + 6
for i, (h, ws) in enumerate((("Hospital", ("pulse 110", "fracture", "14.20 hrs", "stable")), ("Road safety", ("northbound", "burst tyre", "two vehicles", "recommend")), ("Church", ("Sister Agnes", "let us pray", "her children", "thank God")))):
    x = 20 + i * 123; d.add(R(x, y, 114, 34, NAVY)); d.text(x + 57, y + 23, h, 14.5, 1, WHITE, 110, "middle"); d.add(R(x, y + 34, 114, 146, WHITE, 0, NAVY, 1))
    for k, s in enumerate(ws): d.text(x + 57, y + 64 + k * 32, s, 14, 0, INK, 110, "middle")
d.add(R(20, y + 190, 360, 36, GOLD, 0, NAVY, 1)); d.text(200, y + 214, "Tuesday, on the expressway", 15, 1, NAVY, 340, "middle")
end(d, y + 256, "Cover the headings. You would still know who had written each one.")

d = D("the-moves-of-an-announcement", "Six Sundays, six moves"); y = d.y + 8
for i in range(6): d.text(186 + i * 35, y + 6, str(i + 1), 13.5, 1, NAVY, 30, "middle")
y += 16
for s, v in (("greeting", (1, 1, 1, 1, 1, 1)), ("the event", (1, 1, 1, 1, 1, 1)), ("date and time", (1, 1, 0, 1, 1, 1)), ("what to bring", (1, 0, 0, 1, 0, 1)), ("who to ask", (0, 0, 0, 1, 0, 0)), ("encouragement", (1, 1, 1, 1, 1, 1))):
    g = s == "who to ask"; d.text(20, y + 21, s, 14.5, g, RED if g else INK, 140)
    for i, k in enumerate(v): d.add(R(170 + i * 35, y, 31, 31, STEEL if k else WHITE, 0, NAVY if k or not g else RED, 1.1 if k or not g else 1.6))
    y += 35
end(d, y + 14, "Everyone was encouraged to come. Only once was anyone told whom to ask. (Invented figures.)")

d = D("one-day-of-reading-and-writing", "\u201cI cannot read,\u201d says Mama Risi"); y = d.y + 14; d.add(P(f"M84 {y:g}v250", s=NAVY, sw=1.6))
for i, (t, s, c) in enumerate((("6.00", "sends a voice note to her son", GOLD), ("7.30", "marks nine sacks with her own signs", GOLD), ("10.00", "writes down who owes her what", GOLD), ("13.00", "knows the bus by its sign", GOLD), ("14.00", "the bank\u2019s form: sent away", RED), ("20.00", "medicine packet: her daughter reads", STEEL), ("21.00", "Psalm 121, by heart, book open", GOLD))): yy = y + 6 + i * 40; d.text(68, yy + 5, t, 13.5, 1, NAVY, 50, "end"); d.add(C(84, yy, 7.5, c, NAVY)); d.text(104, yy + 5, s, 14, 1 if c == RED else 0, RED if c == RED else INK, 278)
end(d, y + 288, "Gold: she manages. Blue: she has a helper. Red: the only one that anybody has noticed. (Invented example.)")

d = D("which-method-sees-what", "Why are the decisions missing?"); y = d.y
for h, s in (("Read the minutes", "Five sets out of six record {h:no decision.}"), ("Ask the secretaries", "{h:\u201cNobody ever showed me} what to write.\u201d"), ("Watch a meeting", "The decision was made {h:on the stairs,} after the closing prayer.")): y = sheet(d, y, s, 16, head=h) - 12
end(d, y + 12, "No method was wrong. If you had used only one, you would have had one third of the answer. (Invented example.)")

d = D("one-message-three-settings", "One message, three settings"); y = d.y + 6
for h, ps in (("Memo to health officers", ((95, STEEL), (5, CREAM))), ("Poster in the market", ((35, STEEL), (65, CREAM))), ("Video and voice message", ((15, STEEL), (35, CREAM), (50, GOLD)))):
    d.text(20, y + 6, h, 15, 1, NAVY); x = 20
    for n, c in ps: d.add(R(x, y + 16, n * 3.6, 36, c, 0, NAVY, 1.1)); x += n * 3.6
    y += 78
end(d, key(d, y, (STEEL, "written words"), (CREAM, "picture and layout"), (GOLD, "voice")), "The date is the same in all three. (Invented shares.)")

d = D("what-helps-learning-travel", "What came with them to the office?"); y = d.y + 6
y = bars(d, y, (("They had learnt the rules", 5), ("They knew what each rule is for", 11), ("They also asked, \u201cWhere else could I use it?\u201d", 16, GOLD)), top=20, w=300)
end(d, y + 2, "Out of 20 in each group, how many used it in a new task. (Invented figures, to show the pattern that researchers describe.)")
