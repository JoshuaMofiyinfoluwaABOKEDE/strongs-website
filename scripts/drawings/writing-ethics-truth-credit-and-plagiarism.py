"""Lesson pictures for Writing Ethics. Run: python3 scripts/drawings/writing-ethics-truth-credit-and-plagiarism.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("writing-ethics-truth-credit-and-plagiarism")
TICK = lambda x, y, c=NAVY: P(f"M{x-8:g} {y:g}l6 7l12 -15", s=c, sw=2.8)
CROSS = lambda x, y: P(f"M{x-7:g} {y-7:g}l14 14m0 -14l-14 14", s=RED, sw=2.8)

d = D("what-the-round-number-cost", "What the round number cost"); y = d.y + 6
y = bars(d, y, (("People who came: he counted", 180, GOLD, "180"), ("He wrote", 300, RED, "over 300"), ("Decisions: he counted", 12, GOLD, "12"), ("He wrote", 48, RED, "dozens")), 300, w=270)
d.arrow(f"M200 {y-6}v26"); d.add(R(20, y + 24, 360, 58, CREAM, 0, NAVY, 1.2)); d.text(200, y + 48, "A year later:", 14, 0, NAVY, 330, "middle"); d.text(200, y + 69, "\u201cAnd how many was it really?\u201d", 16, 1, NAVY, 340, "middle")
end(d, y + 110, "A hundred and eighty people had come out in the heat. He gave away their story to get a bigger one, and lost both.")

d = D("doubled-from-what", "Doubled, from what?"); y = d.y + 14; b = y + 190
for x, s, v in ((50, "Oke-Iya", (2, 4)), (232, "Oke-Oba", (2000, 4000))):
    for i, n in enumerate(v): h = max(n * .042, 2.5); d.add(R(x + i * 58, b - h, 48, h, STEEL if i == 0 else GOLD, 0, NAVY, 1.1)); d.text(x + 24 + i * 58, b - h - 8, f"{n:,}", 15, 1, NAVY, 60, "middle"); d.text(x + 24 + i * 58, b + 18, ("last year", "this year")[i], 13, 0, INK, 62, "middle")
    d.text(x + 53, b + 44, s, 15.5, 1, NAVY, 120, "middle"); d.text(x + 53, b + 64, "\u201cCases double\u201d", 14, 0, RED, 130, "middle")
hline(d, 24, b, 380, NAVY, 1.6)
end(d, b + 94, "Two people more, or two thousand more. The headline is true in both towns. Only one of them should be frightened by it.")

d = D("the-window-and-the-sentence", "The window, and the sentence"); y = d.y
y = sheet(d, y, "\u201cSome people say {b:money is the root of all evil,} but the Bible actually says {b:the love of} money is the root of all evil.\u201d", 18, head="What the pastor said")
d.arrow(f"M200 {y-22}v20"); d.add(R(20, y + 4, 360, 92, RED, 0, NAVY, 1.4)); d.text(200, y + 34, "MONEY IS THE ROOT", 18, 1, WHITE, 330, "middle"); d.text(200, y + 57, "OF ALL EVIL, SAYS PASTOR", 18, 1, WHITE, 340, "middle"); d.text(200, y + 82, "What was printed", 13.5, 0, WHITE, 330, "middle")
end(d, y + 124, "Seven words, and he did say every one of them. The writer has moved the window, and left out the wall.")

d = D("whose-words-are-left", "Whose words are left?"); y = d.y
for h, s in (("The booklet", "{h:Malaria remains one of the leading causes of illness among children under five in many parts of Africa,} and {h:sleeping under insecticide-treated nets is among the most effective ways to prevent it.}"), ("Version A", "{h:Malaria remains one of the} main {h:causes of} sickness {h:among children under five in many parts of Africa, and sleeping under insecticide-treated nets is among the most effective ways} of preventing {h:it.}"), ("Version B", "Treated bed nets are one of the best protections against {h:malaria,} a major threat to young {h:children} in {h:Africa} (Health booklet, 2025).")): y = sheet(d, y, s, 14.5, head=h) - 8
end(d, y + 8, "In A, four words belong to the student. In B, only the names of things are left, and the booklet has been thanked.")

d = D("four-people-in-one-paragraph", "Who is in this paragraph?"); y = d.y + 6
B = ((20, 0, "Lewis Smedes", "his book: name it"), (216, 0, "Commentators", "say that they said it"), (20, 196, "A church member", "with her permission"), (216, 196, "The writer", "for joining it all up"))
for x, t, h, s in B: d.add(P(f"M{x+82} {y+t+34}L200 {y+132}", s=NAVY, sw=1.6))
for x, t, h, s in B: d.add(R(x, y + t, 164, 68, CREAM if h == "The writer" else STEEL, 0, NAVY, 1.1)); d.text(x + 82, y + t + 28, h, 14, 1, NAVY, 162, "middle"); d.text(x + 82, y + t + 50, s, 13.5, 0, NAVY, 158, "middle")
d.add(R(98, y + 102, 204, 60, GOLD, 0, NAVY, 1.5)); d.text(200, y + 128, "one paragraph", 15.5, 1, NAVY, 196, "middle"); d.text(200, y + 149, "on forgiveness", 15.5, 1, NAVY, 196, "middle")
end(d, y + 292, "Take away the names, and one person seems to have thought of everything. Nobody ever has.")

d = D("two-roads-from-midnight", "Two roads from midnight"); y = d.y + 6
d.add(R(110, y, 180, 50, CREAM, 0, NAVY, 1.3)); d.text(200, y + 22, "Midnight.", 15.5, 1, NAVY, 170, "middle"); d.text(200, y + 41, "Nothing written.", 14, 0, NAVY, 170, "middle")
d.arrow(f"M160 {y+52}L112 {y+84}", 0, RED); d.arrow(f"M240 {y+52}L290 {y+84}", 0, OCHRE); y += 88
for x, v, c in ((20, ("a classmate\u2019s essay", "a good night\u2019s sleep", "\u201c81% similar\u201d", "a letter from the faculty"), RED), (206, ("an email to the lecturer", "two days more", "his own essay: 58%", "sleep"), GOLD)):
    for i, s in enumerate(v): l = i == 3; d.add(R(x, y + i * 54, 174, 42, c if l else MIST, 0, NAVY, 1.1)); d.text(x + 87, y + 26 + i * 54, s, 14, l, WHITE if l and c == RED else NAVY, 170, "middle"); i < 3 and d.arrow(f"M{x+87} {y+43+i*54}v8")
end(d, y + 232, "They both slept. Only one of them had anything to be afraid of when the post came.")

d = D("who-may-hold-the-pen", "Who may hold the pen?"); y = d.y + 6
for s, w, ok in (("A chairman\u2019s speech, written by an aide", "Everybody knows that he has help.", 1), ("A memoir, with thanks to its writer", "The book says who helped her.", 1), ("A sermon, bought and preached as his own", "They think that he prayed over it.", 0), ("A student\u2019s project", "It is meant to show what she can do.", 0), ("An entry for a poetry prize", "The prize is for the poet.", 0)):
    d.add(R(20, y, 44, 44, GOLD if ok else WHITE, 0, NAVY, 1.2)); d.add(TICK(42, y + 23) if ok else CROSS(42, y + 22)); d.text(76, y + 18, s, 14.5, 1, NAVY, 306); d.text(76, y + 38, w, 14, 0, INK, 306); y += 56
end(d, y + 12, "Do not ask whether there was help. Ask what the reader has been allowed to believe.")

d = D("where-did-she-stop", "Where did she stop reading?"); y = d.y + 6
for x, h, g in ((20, "Posted on Monday", 9), (210, "Posted on Tuesday", 0)):
    d.text(x, y + 4, h, 15, 1, NAVY); d.add(R(x, y + 14, 170, 236, WHITE, 0, NAVY, 1.3))
    for i in range(10):
        if i == g: d.add(R(x + 10, y + 24 + i * 22, 150, 18, GOLD, 0, NAVY, .9)); d.text(x + 85, y + 37 + i * 22, "It was a gift.", 12.5, 1, NAVY, 146, "middle")
        else: d.add(R(x + 10, y + 30 + i * 22, 150 if i % 3 else 120, 6, GREY, 0))
t = y + 24 + 4 * 22; d.add(f'<path d="M12 {t}H388" stroke="{RED}" stroke-width="2" stroke-dasharray="7 5"/>')
end(d, y + 280, "The red line: most readers have gone by here. On Monday she told the truth to the few who were left.")

d = D("four-choices-three-questions", "Four choices, three questions"); y = d.y + 8; X3 = (218, 274, 330)
for x, s in zip(X3, ("true?", "fair?", "kind?")): d.text(x + 25, y + 4, s, 14, 1, NAVY, 52, "middle")
y += 16
for s, v in (("Print it as it is", "100"), ("Leave the employer out", "111"), ("Ask the employer first", "110"), ("Print nothing", "011")):
    g = v == "111"; d.text(20, y + 27, s, 14.5, g, NAVY if g else INK, 192)
    for x, k in zip(X3, v): d.add(R(x, y, 50, 44, GOLD if g else WHITE, 0, NAVY, 1.1)); d.add(TICK(x + 25, y + 24) if k == "1" else CROSS(x + 25, y + 22))
    y += 50
end(d, y + 18, "Printing nothing would have hidden a true story. Asking first might have cost him a reference. Somebody else might mark the boxes differently, and it would be worth talking about.")
