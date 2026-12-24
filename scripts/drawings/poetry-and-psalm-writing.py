"""Lesson pictures for Poetry and Psalm Writing. Run: python3 scripts/drawings/poetry-and-psalm-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("poetry-and-psalm-writing")

d = D("one-thought-twice", "One thought, said twice"); y = d.y + 16
d.text(96, y, "First line", 14, 1, OCHRE, 150, "middle"); d.text(304, y, "Second line", 14, 1, OCHRE, 150, "middle"); y += 16
for a, b in (("The heavens", "the firmament"), ("declare", "sheweth"), ("the glory of God", "his handywork")):
    d.add(R(20, y, 152, 44, PALE, 0, NAVY, 1.2) + R(228, y, 152, 44, PALE, 0, NAVY, 1.2)); d.text(96, y + 28, a, 16, 1, NAVY, 148, "middle"); d.text(304, y + 28, b, 16, 1, NAVY, 148, "middle")
    d.add(P(f"M172 {y+22}H228", s=GOLD, sw=3)); y += 62
end(d, y + 6, "Psalm 19:1")

d = D("their-world-and-yours", "His world, and yours"); y = d.y + 4
end(d, table(d, y, ("To say", "He saw", "You might see"), (("{b:longing}", "a deer at the water brooks (Psalm 42:1)", "a yellow can at the end of the queue"), ("{b:safety}", "a rock and a fortress (Psalm 18:2)", "the gate, locked, with everyone in"), ("{b:waiting}", "they that watch for the morning (Psalm 130:6)", "the night guard, looking east")), (20, 98, 246), 14.5) - 6)

d = D("three-psalms-in-verses", "Three psalms, verse by verse"); y = d.y + 14; K = {"c": STEEL, "r": GOLD, "x": NAVY, "a": CREAM, "p": GOLD, "t": WHITE}
def sq(y, t, s):
    d.text(20, y, t, 15, 1, NAVY); y += 12
    for i, c in enumerate(s): d.add(R(20 + i % 9 * 40, y + i // 9 * 40, 34, 34, c, 0, NAVY, 1.2)); d.text(37 + i % 9 * 40, y + 22 + i // 9 * 40, str(i + 1), 13, 0, WHITE if c == NAVY else NAVY, 30, "middle")
    return y + (len(s) + 8) // 9 * 40 + 26
CALL, WHY, HURT, ASK, TRUST = STEEL, GOLD, NAVY, CREAM, WHITE
y = sq(y, "Psalm 100", [CALL, CALL, WHY, CALL, WHY]); y = sq(y, "Psalm 13", [HURT, HURT, ASK, ASK, TRUST, WHY]); y = sq(y, "Psalm 88", [ASK, ASK] + [HURT] * 16)
end(d, key(d, y, (CALL, "Call to praise"), (WHY, "Praise, and reasons for it"), (HURT, "Complaint and questions"), (ASK, "Asking for help"), (TRUST, "Trust")) - 6)

d = D("where-two-things-meet", "Where two things meet"); y = d.y + 6; cy = y + 118
d.add(f'<circle cx="138" cy="{cy}" r="116" fill="{STEEL}" fill-opacity=".45" stroke="{NAVY}" stroke-width="1.4"/><circle cx="262" cy="{cy}" r="116" fill="{CREAM}" fill-opacity=".6" stroke="{NAVY}" stroke-width="1.4"/>')
d.text(84, cy - 44, "Her laughter", 14, 1, NAVY, 90, "middle"); d.text(84, cy + 8, "heard, not seen", 13, 0, INK, 88, "middle"); d.text(84, cy + 52, "she covers her mouth", 13, 0, INK, 88, "middle")
d.text(316, cy - 44, "A child let out of class", 14, 1, NAVY, 96, "middle"); d.text(316, cy + 8, "a uniform", 13, 0, INK, 88, "middle"); d.text(316, cy + 32, "a bag, a bell", 13, 0, INK, 90, "middle")
for i, s in enumerate(("sudden", "running", "can\u2019t be", "called back")): d.text(200, cy - 26 + i * 21 + (6 if i > 1 else 0), s, 14, 1, NAVY, 100, "middle")
end(d, cy + 142)

d = D("the-beat-of-a-hymn", "The beat of a hymn"); y = d.y + 40
for n, ws in (("8", "The Lord\u2019s my shep- herd, I\u2019ll not want".split()), ("6", "He makes me down to lie".split())):
    st = 42; x0 = 26; path = f"M{x0} {y+16}"
    for i, w in enumerate(ws):
        x = x0 + 8 + i * st; up = i % 2
        d.add(C(x, y - 18 if up else y + 14, 7 if up else 4, GOLD if up else WHITE, NAVY)); d.text(x, y + 44, w, 14.5 if up else 13.5, up, NAVY if up else INK, 60, "middle")
        if i: d.add(P(f"M{x-st+(7 if not up else 5):g} {y+14 if up else y-18}L{x-6:g} {y-18 if up else y+14}", s="#b8c0ca", sw=1.4))
    d.text(20, y + 70, f"{n} syllables, {int(n)//2} beats", 13.5, 0, MUTED, 200); y += 140
end(d, y - 46, "Psalm 23, from the Scottish Psalter of 1650. A large dot is a beat.")

d = D("herbert-long-and-short", "Forward, and back"); y = d.y + 6
for s, n in (("Love bade me welcome; yet my soul drew back,", 10), ("Guilty of dust and sin.", 6), ("But quick-eyed Love, observing me grow slack", 10), ("From my first entrance in,", 6), ("Drew nearer to me, sweetly questioning", 10), ("If I lack\u2019d anything.", 6)):
    d.text(20, y + 4, s, 14.5, 0, INK, 360); y += 12
    for i in range(n): d.add(R(20 + i * 30, y, 27, 15, NAVY if n == 10 else GOLD, 0, NAVY, 1))
    d.text(28 + n * 30, y + 13, str(n), 14.5, 1, NAVY, 30); y += 40
end(d, y - 8, "One box is one syllable.")

d = D("six-nights-and-a-morning", "Six nights and a morning"); y = d.y
y = sheet(d, y, "{h1:I will thank you, Lord,} in the hearing of my street. / {h2:The fever held my daughter} for six nights; / her small body burned like a coal in the dark. / {h3:I walked the corridor and called your name,} / the nurses\u2019 shoes squeaking like birds at dawn. / On the seventh morning, {h4:she asked for bread.} / {h5:Now I tell the woman} who sells bread at the gate: / the Lord has given my child her hunger back.", 14)
end(d, notes(d, y + 6, "Thanks", "The trouble", "The cry", "The answer", "Telling others") - 6)

d = D("hope-in-the-middle", "The book of Lamentations"); y = d.y + 74; k = 360 / 154; x = 20
for i, n in enumerate((22, 22, 66, 22, 22), 1):
    d.add(R(x, y, n * k, 60, STEEL if i != 3 else MIST, 0, NAVY, 1.2)); d.text(x + n * k / 2, y + 80, str(i), 14.5, 1, NAVY, 30, "middle"); d.text(x + n * k / 2, y + 100, f"{n} verses" if n > 30 else str(n), 13, 0, MUTED, 90, "middle"); x += n * k
a = 20 + (44 + 20) * k; d.add(R(a, y, 6 * k, 60, GOLD, 0, NAVY, 1.2) + P(f"M{a+3*k:g} {y:g}V{y-16:g}", s=NAVY, sw=1.4))
d.text(200, y - 46, "\u201cThis I recall to my mind, therefore have I hope.\u201d", 14.5, 1, NAVY, 330, "middle")
end(d, y + 128, "The gold mark is chapter 3, verses 21 to 26.")

d = D("the-tailor-marked", "The tailor, looked at closely"); y = d.y
y = sheet(d, y, "{h1:He threads the needle twice,} / because {h2:the light is going} / {h2:and the bride will not wait.} / {h3:His glasses are older than his apprentice.} / He hums a chorus from his childhood church / and {h4:does not know he is praying.}".replace("{h2:and", "{h:and"), 15.5, head="The Tailor at Oja Oba")
end(d, notes(d, y + 6, "What the hands do", "Why it matters today", "A whole life, in one object", "The turn: something he does not know") - 6)

d = D("five-lines-of-a-draft", "What went, and what came"); y = d.y
y = sheet(d, y, "I was {x:very sad} when my grandfather died. / He was {x:a really good man} who loved God. / I miss him {x:very much every single day.} / But {x:I know he is in heaven now} with Jesus.", 15)
d.text(20, y + 6, "In the revision you can touch", 15, 1, NAVY); y += 32
for s in ("a walking stick, by the door", "its handle, worn to the shape of his palm", "the path to the church at Ikire"): d.add(R(20, y - 11, 11, 11, GOLD, 0, NAVY, 1)); y = d.text(42, y, s, 15, 0, INK, 330) + 6
end(d, y - 6)

d = D("sound-and-silence", "Sound and silence"); y = d.y + 14; k = 13.4; x = 24; t = 0
rows = (("His walking stick still leans by the door,", 3, 1), ("its handle worn to the shape of his palm.", 3, 2), ("On Sunday mornings I almost hear it", 3, 1), ("tapping the path to the church at Ikire.", 3, 2), ("Some nights I hold it, Lord,", 3, 1), ("and ask you to hold him.", 2, 2))
for s, v, p in rows:
    d.text(24, y, s, 14, 0, INK, 350); d.add(R(24, y + 9, 352, 20, WHITE, 0, "#d5dbe2", 1) + R(24 + t * k, y + 9, v * k, 20, NAVY) + R(24 + (t + v) * k, y + 9, p * k, 20, CREAM, 0, NAVY, 1)); t += v + p; y += 52
for s in (0, 5, 10, 15, 20, 25): d.text(24 + s * k, y - 6, str(s), 13, 0, MUTED, 30, "middle")
d.text(200, y + 12, "seconds", 13, 0, MUTED, 80, "middle")
end(d, key(d, y + 40, (NAVY, "The voice: 17 seconds"), (CREAM, "The silence: 9 seconds")) - 8)

d = D("harmattan-to-harvest", "From harmattan to harvest"); y = d.y + 20
v = (14, 10, 18, 34, 46, 8, 80, 62, 56, 66, 78, 94)
q, X, Y = line(d, y, tuple((i + 1, n) for i, n in enumerate(v)), [(i, str(i)) for i in range(1, 13)], 200, (.6, 12.4), (0, 100), ((94, "joy"), (8, "lament")), x0=66)
d.text(X(.8), Y(52), "harmattan", 13, 1, OCHRE, 90)
d.text(X(6.4), Y(14), "Good Friday", 13, 1, OCHRE, 120); d.text(X(7), Y(88), "Easter", 13, 1, OCHRE, 80, "middle"); d.text(X(10.7), Y(94), "harvest", 13, 1, OCHRE, 80, "end")
d.text(219, q - 6, "number of the poem", 13, 0, MUTED, 160, "middle"); end(d, q + 12)
