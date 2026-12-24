"""Lesson pictures for Writing Bible Study and Teaching Materials. Run: python3 scripts/drawings/writing-bible-study-and-teaching-materials.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *
import lesson_charts as L

course("writing-bible-study-and-teaching-materials")

d = D("one-writer-many-tables", "One writer, many tables"); y = d.y + 14
d.add(C(200, y, 10, GOLD, NAVY)); d.text(220, y + 5, "1 writer", 14.5, 1, NAVY, 150); y += 50
X = lambda i: 26 + i % 10 * 38.6
for g in range(3):
    for i in range(10):
        x = X(i); q = y + g * 84; d.add(P(f"M200 {y-40}L{x+8:g} {q}", s="#d5dbe2", sw=.8)) if g == 0 else None
        d.add(R(x, q, 16, 16, STEEL, 0, NAVY, 1.1)); d.add("".join(C(x + k % 3 * 9 - 1, q + 26 + k // 3 * 9, 3, WHITE, NAVY).replace('stroke-width="1.5"', 'stroke-width="1"') for k in range(10)))
end(d, key(d, y + 256, (STEEL, "30 leaders"), (WHITE, "300 people in their groups")) - 8)

L.STYLE["g"] = (OCHRE, 1)
d = D("three-aims-in-colour", "Know, feel and do"); y = d.y
y = sheet(d, y, "Learners will understand that {i:Jesus calls us to be neighbours to anyone in need, even across barriers of tribe and religion.} They will be {g:moved to compassion and challenged about their excuses.} Each will {r:name one person outside their usual circle to help this week,} and {r:report back next session.}", 15)
end(d, key(d, y + 8, (ROYAL, "Know"), (OCHRE, "Feel"), (RED, "Do")) - 6)

d = D("down-and-then-up", "Down, and then up"); y = d.y + 20
pts = ((44, 0), (104, 50), (160, 100), (216, 150), (262, 206), (300, 40), (352, -6))
d.add(P("M" + "L".join(f"{a} {y+b}" for a, b in pts), s=ROYAL, sw=2.8))
for i, (a, b) in enumerate(pts, 1): d.dot(a, y + b, i)
y = notes(d, y + 252, "\u201cbeing in the form of God\u201d", "\u201cmade himself of no reputation\u201d", "\u201ctook upon him the form of a servant\u201d", "\u201che humbled himself\u201d", "\u201cthe death of the cross\u201d", "\u201cGod also hath highly exalted him\u201d", "\u201cevery knee should bow\u201d", size=14.5)
end(d, y - 2, "Philippians 2:6\u201310")

d = D("count-the-words", "How long does Luke look?"); y = d.y
end(d, bars(d, y, (("The priest (verse 31)", 23), ("The Levite (verse 32)", 23), ("The Samaritan (verses 33\u201335)", 94, GOLD)), 100, h=28), "Number of words in the King James Version.")

d = D("the-road-to-jericho", "Down from Jerusalem to Jericho"); y = d.y + 30; H = 220
Y = lambda m: y + (800 - m) / 1100 * H; X = lambda k: 56 + k * 11.8
prof = ((0, 750), (2, 700), (3, 770), (5, 560), (7, 520), (9, 380), (11, 400), (13, 240), (16, 200), (18, 40), (20, 60), (22, -120), (25, -240), (27, -255))
d.add(P("M" + "L".join(f"{X(k):g} {Y(m):.1f}" for k, m in prof) + f"L{X(27):g} {y+H}L{X(0):g} {y+H}z", "#e9e2d0", NAVY, 1.8))
d.add(P(f"M{X(0):g} {Y(0):g}H{X(27):g}", s=ROYAL, sw=1.4).replace("<path", '<path stroke-dasharray="6 4"')); d.text(X(1), Y(0) + 17, "level of the sea", 13, 0, ROYAL, 140)
d.text(50, Y(750) + 4, "750 m", 13, 0, MUTED, 50, "end"); d.text(X(27), Y(-70), "\u2212250 m", 13, 0, MUTED, 60, "end")
d.text(X(0), Y(750) - 12, "Jerusalem", 14.5, 1, NAVY, 110); d.text(X(27) + 2, Y(40), "Jericho", 14.5, 1, NAVY, 90, "end")
d.add(C(X(13), Y(240), 6, RED, NAVY)); d.text(X(13) + 12, Y(240) - 26, "a lonely road with many corners", 14, 1, RED, 140)
end(d, y + H + 24, "About 27 kilometres on foot, and 1,000 metres down.")

d = D("the-funnel", "The funnel"); y = d.y; w = 360
for n, t, s, c in ((1, "Open", "Anyone can answer.", MIST), (3, "Observe", "What does it say?", STEEL), (3, "Interpret", "What does it mean?", STEEL), (3, "Apply", "What about us?", CREAM), (1, "Respond", "One name. One day.", GOLD)):
    h = 62; w2 = w - 38; x = 200 - w / 2; d.add(P(f"M{x} {y}H{x+w}L{x+w-19} {y+h}H{x+19}z", c, NAVY, 1.3)); d.text(200, y + 27, f"{t} \u00b7 {n}", 15.5, 1, NAVY, 200, "middle"); d.text(200, y + 47, s, 13.5, 0, INK, w2 - 10, "middle"); y += h; w = w2
end(d, y + 22, "The numbers show how many questions.")

d = D("sixty-minutes", "Sixty minutes"); y = d.y; k = 5.6
for n, m, s, c in (("Hook", 5, "gain attention", STEEL), ("Book", 20, "read, and understand", GOLD), ("Look", 15, "talk, compare, explore", GOLD), ("Took", 12, "what will I do?", CREAM), ("Respond", 8, "pray, and go", STEEL)):
    d.add(R(20, y, 90, m * k, c, 0, NAVY, 1.2)); d.text(65, y + m * k / 2 + 6, str(m), 16, 1, NAVY, 60, "middle"); d.text(126, y + m * k / 2 + 5, n, 15.5, 1, NAVY, 90); d.text(206, y + m * k / 2 + 5, s, 14, 0, INK, 180); y += m * k
end(d, y + 22, "The numbers are minutes.")

d = D("a-storm-in-a-classroom", "A storm in a classroom"); y = d.y + 20
q, X, Y = line(d, y, ((0, 20), (2, 50), (5, 78), (9, 92), (12, 100), (13, 3), (15, 4), (19, 40), (23, 48), (26, 34), (30, 30), (33, 12), (35, 6)), [(i, str(i)) for i in range(0, 36, 5)], 180, (0, 36), (0, 106), ((98, "loud"), (4, "quiet")), x0=62)
d.add(P(f"M{X(13)+8:g} {Y(6):g}C{X(16):g} {Y(20):g} {X(16):g} {Y(60):g} {X(17.5):g} {Y(74):g}", s=GOLD, sw=1.6)); d.text(X(17.8), Y(76), "\u201cPeace, be still\u201d", 14.5, 1, OCHRE, 150)
d.text(217, q - 6, "minutes", 13, 0, MUTED, 80, "middle"); end(d, q + 12)

d = D("daniel-and-chuka", "Daniel and Chuka"); y = d.y + 4
end(d, table(d, y, ("", "Daniel 1", "Today"), (("{b:Where}", "The king\u2019s palace in Babylon", "A bank in Lagos"), ("{b:Pressure}", "\u201cthe king\u2019s meat\u201d (verse 5)", "Backdate some papers"), ("{b:Fear}", "The officer could lose his head (verse 10)", "The family lives on his pay"), ("{b:He did}", "Asked politely, and offered a test (verses 8\u201313)", "{r:?}")), (20, 104, 252), 14.5) - 6)

d = D("forty-five-minutes-in-the-boat", "Forty-five minutes in the boat"); y = d.y; k = 7
for n, m, s, c in (("Open", 5, "one question", STEEL), ("Look", 12, "a, b, c", STEEL), ("Think", 13, "d: cut this if you are late", WHITE), ("Live", 10, "f, g", CREAM), ("Close", 5, "silence, and verse 39", STEEL)):
    d.add(R(20, y, 90, m * k, c, 0, NAVY, 1.2)); mid = y + m * k / 2 + 5
    if n == "Think": d.add(R(20, y + 5 * k, 90, 8 * k, GOLD, 0, NAVY, 1.2)); d.text(200, y + 5 * k + 33, "e: the heart. Keep it.", 14, 1, OCHRE, 186); d.text(200, y + 23, s, 14, 0, INK, 186)
    else: d.text(200, mid, s, 14, 0, INK, 186)
    d.text(65, mid if n != "Think" else y + 5 * k + 33, str(m), 16, 1, NAVY, 60, "middle"); d.text(126, mid, n, 15.5, 1, NAVY, 76); y += m * k
end(d, y + 22, "The numbers are minutes.")

d = D("ephesians-on-one-page", "Ephesians 2 on one page"); y = d.y; d.add(R(60, y, 280, 396, WHITE, 0, NAVY, 1.6))
d.text(200, y + 28, "Dead to Alive", 16, 1, NAVY, 240, "middle"); d.text(200, y + 46, "Ephesians 2:1\u201310", 13, 0, INK, 240, "middle")
q = y + 60; d.add(R(76, q, 124, 116, WHITE, 0, NAVY, 1.1) + R(200, q, 124, 116, WHITE, 0, NAVY, 1.1) + P(f"M76 {q+26}H324", s=NAVY, sw=1.1)); d.text(138, q + 18, "What we were", 13, 1, NAVY, 120, "middle"); d.text(262, q + 18, "What God did", 13, 1, NAVY, 120, "middle")
for i in range(3):
    r = q + 138 + i * 36; d.text(76, r, f"{i+1}.", 13, 1, NAVY, 20); hline(d, 94, r, 324, GREY, 1); hline(d, 94, r + 16, 324, GREY, 1)
r = q + 238; d.add(R(76, r, 248, 56, WHITE, 0, NAVY, 1.4)); d.text(86, r + 19, "One good work this week:", 13, 1, NAVY, 230); d.text(200, y + 382, "\u201cby grace are ye saved\u201d (verse 8)", 13, 0, MUTED, 260, "middle")
for n, r in ((1, 30), (2, 118), (3, 238), (4, 326)): d.dot(38, y + r, n)
end(d, notes(d, y + 424, "What it is, and where", "Look: an empty table", "Think: room to write", "Do: one thing", size=14.5) - 6)

d = D("who-is-talking", "Who is talking?"); y = d.y + 4
y = stack(d, y, (("A lesson read aloud", "30 minutes", ((25, STEEL), (5, GOLD))), ("A storying session", "30 minutes", ((10, STEEL), (20, GOLD)))), 360)
end(d, key(d, y, (STEEL, "The teacher"), (GOLD, "The learners: retelling, correcting, asking, singing")) - 8)

d = D("where-in-the-bible", "Where in the Bible?"); y = d.y + 70; k = 360 / 66; X = lambda b: 20 + (b - 1) * k
d.add(R(20, y, 39 * k, 46, STEEL, 0, NAVY, 1.2) + R(20 + 39 * k, y, 27 * k, 46, CREAM, 0, NAVY, 1.2) + "".join(P(f"M{X(b):g} {y}v46", s=WHITE, sw=.7) for b in range(2, 67)) + P(f"M20 {y}h360v46h-360z", s=NAVY, sw=1.4))
for b, s, up, dx in ((1, "Genesis", 1, 22), (27, "Daniel", 1, 0), (40, "Matthew", 1, 0), (51, "Colossians", 0, -26), (54, "1 Timothy", 1, 6), (60, "1 Peter", 0, 14)):
    x = X(b) + k / 2; d.add(R(X(b), y, k, 46, RED, 0, NAVY, .8)); n = {1: "1", 27: "2", 40: "4", 51: "1", 54: "3", 60: "4"}[b]
    if up: d.add(P(f"M{x:g} {y}v-10", s=NAVY, sw=1.2)); d.text(x + dx, y - 16, s, 13, 0, INK, 90, "middle"); d.text(x + dx, y - 34, n, 15, 1, OCHRE, 30, "middle")
    else: d.add(P(f"M{x:g} {y+46}v10", s=NAVY, sw=1.2)); d.text(x + dx, y + 70, s, 13, 0, INK, 90, "middle"); d.text(x + dx, y + 90, n, 15, 1, OCHRE, 30, "middle")
d.text(20, y + 70, "Old Testament: 39 books", 13, 0, MUTED, 200)
end(d, y + 118, "The numbers are the sessions.")

d = D("planned-and-real", "Planned, and real"); y = d.y + 6
for n, a, b in (("Open", 5, 11), ("Look", 12, 17), ("Think", 13, 14), ("Live: what will we do?", 10, 3), ("Close", 5, 0)):
    d.text(20, y + 5, n, 14.5, 1, NAVY, 300); y += 14
    for v, c in ((a, STEEL), (b, RED if v0 else GOLD) if (v0 := n[0] in "LC" and n != "Look") else (b, GOLD)): d.add(R(20, y, max(v * 17, 1.5), 16, c, 0, NAVY, 1)); d.text(28 + v * 17, y + 13, str(v), 14, 1, NAVY, 40); y += 19
    y += 20
end(d, key(d, y, (STEEL, "Minutes planned"), (GOLD, "Minutes on the night"), (RED, "Too little was left")) - 8)
