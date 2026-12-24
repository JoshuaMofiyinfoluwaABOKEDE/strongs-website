"""Lesson pictures for Speechwriting. Run: python3 scripts/drawings/speechwriting.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("speechwriting")

d = D("words-for-your-minutes", "Words for your minutes"); y = d.y + 4
y = stack(d, y, (("Two minutes", "about 230 words", ((230, STEEL), (30, GOLD))), ("Five minutes", "about 600 words", ((600, STEEL), (50, GOLD))), ("Ten minutes", "about 1,200 words", ((1200, STEEL), (100, GOLD)))), 360)
end(d, key(d, y, (STEEL, "Words you may write"), (GOLD, "Left for pauses, laughter and applause")) - 8)

d = D("six-hundred-and-ninety", "Who is the speech for?"); y = d.y + 8
d.add("".join(C(28 + i % 30 * 11.85, y + i // 30 * 11.85, 4.3, GOLD if i % 30 < 9 and i // 30 < 10 else WHITE, NAVY).replace('stroke-width="1.5"', 'stroke-width="1"') for i in range(600)))
end(d, key(d, y + 20 * 11.85 + 16, (GOLD, "90 with a prize"), (WHITE, "510 without one")) - 8)

d = D("what-she-found", "What she found, and what she did"); y = d.y + 4
end(d, table(d, y, ("What she found", "What she did with it"), (("A ledger: one patient had paid \u201ctwo hens\u201d", "{b:Used,} in one sentence"), ("The guard: \u201cI open the gate before I open my eyes\u201d", "{b:Used.} The whole speech stands on it"), ("A bench with one short leg", "{r:Left out.} It does not lead to the message")), (20, 212), 14.5) - 6)

d = D("how-long-until-the-gate", "How long until the gate?"); y = d.y + 4
y = stack(d, y, (("First draft", "57 words", ((57, STEEL),)), ("Final version", "7 words, then the gate", ((7, STEEL), (28, GOLD)))), 360)
end(d, key(d, y, (STEEL, "Words before anything happens"), (GOLD, "A wet Tuesday, a knock, and the gate opens")) - 8)

d = D("six-sentences-find-a-road", "Six sentences find a road"); y = d.y + 10
K = {"P": (RED, WHITE, "problem"), "A": (GOLD, NAVY, "answer"), "Y": (STEEL, NAVY, "your part"), "H": (WHITE, NAVY, "history")}
for t, s in (("The draft", "YPHAYA"), ("The rewrite", "PAAY")):
    d.text(20, y + 4, t, 15, 1, NAVY); y += 18
    for i, k in enumerate(s):
        c, f, w = K[k]; x = 20 + i * 60.5; d.add(R(x, y, 57, 56, c, 0, NAVY, 1.2)); d.text(x + 28.5, y + 33 if " " not in w else y + 26, w, 12.5, 1, f, 56, "middle")
        if t != "The draft" and i < len(s) - 1: d.add(P(f"M{x+57} {y+28}h3.5", s=NAVY, sw=2))
    y += 88
end(d, y - 8, "\u201cThe pump broke \u2026 The church has bought a new one \u2026 It is six people, on Saturday, with shovels.\u201d")

d = D("lincoln-sentence-by-sentence", "Lincoln\u2019s nine sentences"); y = d.y + 14; H = 180; b = y + H; v = (17, 12, 19, 10, 24, 14, 6, 27, 21)
d.add(P(f"M22 {b:g}H384", s=NAVY, sw=1.4))
for i, n in enumerate(v):
    x = 28 + i * 39.5; h = n * 6.2; d.add(R(x, b - h, 31, h, GOLD if n == 6 else STEEL, 0, NAVY, 1.1)); d.text(x + 15.5, b - h - 7, str(n), 14, 1, NAVY, 40, "middle"); d.text(x + 15.5, b + 18, str(i + 1), 13, 0, INK, 30, "middle")
d.text(203, b + 38, "sentence", 13, 0, MUTED, 100, "middle")
end(d, b + 64, "Words in each. The seventh is \u201cWith that assistance I cannot fail.\u201d")

d = D("one-breath-or-four", "One breath, or four?"); y = d.y + 26; k = 10.4; y0 = y - 6
for t, ns in (("For the eye", (32,)), ("For the ear", (10, 6, 10, 6))):
    d.text(20, y + 6, t, 15, 1, NAVY); y += 18
    for n in ns: d.add(R(20, y, n * k, 22, RED if n > 18 else STEEL, 0, NAVY, 1.1)); d.text((28 + n * k) if n < 30 else 340, y + 16.5, str(n), 14.5, 1, NAVY if n < 30 else WHITE, 40, "start" if n < 30 else "end"); y += 29
    y += 16
d.add(P(f"M{20+18*k:g} {y0-4:g}V{y-10:g}", s=GOLD, sw=2.4)); d.text(20 + 18 * k, y0 - 12, "one easy breath", 13.5, 1, OCHRE, 140, "middle")
end(d, y, "Words in each sentence.")

d = D("three-and-then-one", "Three, and then one"); y = d.y
y = sheet(d, y, "{h:She never} locked that gate. / {h:She never} asked who would pay. / {h:She never} told us she was tired. / / {b:We found out in June.}", 17, 1.75)
end(d, y - 8)

d = D("page-one", "Page one of the script"); y = d.y; H = 430
d.add(R(20, y, 360, H, WHITE, 0, NAVY, 1.5) + P(f"M20 {y+H*2/3:g}H380", s="#b8c0ca", sw=1.2).replace("<path", '<path stroke-dasharray="5 5"'))
d.text(360, y + 28, "1", 15, 1, NAVY, 30, "end"); d.dot(330, y + 23, 1, r=11)
for i, (s, m, n) in enumerate((("At ten past three", "/", 2), ("on a wet Tuesday,", "/", 0), ("I knocked on that gate.", "//", 3), ("I hadn\u2019t finished knocking", "/", 0), ("when it opened.", "//", 0))):
    q = y + 58 + i * 42 + (30 if i > 2 else 0); d.text(44, q, s, 20, 0, INK, 290); e = 44 + width(s, 20) + 10; d.text(e, q, m, 20, 1, RED, 30)
    if n: d.dot(e + (26 if n == 2 else 34), q - 6, n, r=11)
q = y + 58 + 3 * 42 - 4; d.text(44, q, "[look up]", 15, 1, ROYAL, 100); d.dot(134, q - 5, 4, r=11)
d.text(200, y + H * 2 / 3 + 26, "nothing below this line", 13.5, 0, MUTED, 300, "middle")
end(d, notes(d, y + H + 26, "Page number", "A short pause: one breath", "A long pause: count two", "Say this line without the page", size=14.5) - 6)

d = D("who-was-thanked", "Who was thanked, and for what?"); y = d.y + 4
end(d, table(d, y, ("Who", "For what"), (("{b:Dr Tanko}", "He told us about the well, and he has not yet eaten."), ("{b:The choir}", "They learnt a new hymn at nine last night."), ("{b:The ladies behind the hall}", "\u201cWe could smell you, and it helped.\u201d"), ("{b:Istifanus}", "He carried 150 chairs, and he must carry them back.")), (20, 146), 15) - 6)

d = D("count-again-in-parts", "\u201cCount again\u201d, in parts"); y = d.y
end(d, bars(d, y, (("Greeting", 9), ("Sister Agatha\u2019s watch", 70), ("The message", 14, GOLD), ("What we have learnt", 65), ("The motorcycle", 60), ("The letter that hasn\u2019t come", 59), ("Back to Sister Agatha", 39), ("The message again", 8, GOLD)), 80, h=18), "Number of words.")

d = D("for-the-road", "For the road"); y = d.y
y = sheet(d, y, "{h1:If you ever bought groundnuts from Mama Dorcas,} you know that {h2:she filled the cup, and levelled it with her hand, and then looked at you, and put a few more on top.} She called that part {h3:\u2018for the road\u2019.} I have been trying to work out {h4:what I have of hers,} and I think that most of it is \u2018for the road\u2019.", 15)
end(d, notes(d, y + 6, "Something that everyone there had done", "What she did, with her hands", "What she said", "What she has left us", size=14.5) - 6)

d = D("two-voices-one-fact", "Two voices, one fact"); y = d.y + 6
for t, ns, c in (("The brisk head teacher", (6, 4, 13), STEEL), ("The warm bishop", (6, 3, 18, 5, 1, 4), GOLD)):
    d.text(20, y + 6, t, 15, 1, NAVY); y += 18
    for n in ns: d.add(R(20, y, n * 16, 18, c, 0, NAVY, 1.1)); d.text(28 + n * 16, y + 14.5, str(n), 14, 1, NAVY, 40); y += 24
    y += 18
end(d, y - 4, "Words in each sentence.")

d = D("an-apology-in-four-parts", "An apology in four parts"); y = d.y
y = sheet(d, y, "On 3 May we told you that {h1:the water was safe. It was not.} {h2:Eleven families in Angwan Rimi were ill,} two of them with small children. The pipe was closed on Thursday. {h3:It will stay closed until two tests are clean,} and {h4:we shall paste both results on this door.} I\u2019m sorry. I should have come here sooner.", 15)
end(d, notes(d, y + 6, "What we did", "Whom it hurt", "What we are doing", "How you can check", size=14.5) - 6)

d = D("what-the-phone-heard", "What the phone heard"); y = d.y + 40; X = lambda v: 20 + v * 1.95
d.add(R(X(120), y - 14, X(150) - X(120), 170, "#f3ead0")); d.text(X(135), y - 22, "120 to 150", 13.5, 1, OCHRE, 120, "middle")
for t, n, c in (("Third rehearsal", 171, RED), ("With three pauses marked", 128, STEEL)):
    d.text(20, y + 6, t, 14.5, 0, INK, 220); d.add(R(20, y + 16, X(n) - 20, 30, c, 0, NAVY, 1.2)); d.text(X(n) - 8, y + 37, str(n), 15, 1, WHITE if c == RED else NAVY, 40, "end"); y += 80
end(d, y + 22, "Words a minute.")
