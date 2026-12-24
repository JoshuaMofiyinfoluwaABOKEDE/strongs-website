"""Lesson pictures for Digital Rhetoric. Run: python3 scripts/drawings/digital-rhetoric-and-online-persuasion.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("digital-rhetoric-and-online-persuasion")

d = D("packed-for-the-journey", "Packed for the journey"); y = d.y
y = sheet(d, y, "{h1:Free blood pressure and sugar tests} at {h2:Oke-Ado Health Centre, Ibadan,} on {h3:Friday 12 June 2026, 9 a.m. to 1 p.m.} {h4:Please do not forward after that date.} Questions: {h5:Nurse Taiwo\u2019s office,} number below.", 15.5)
end(d, notes(d, y + 6, "What", "Where", "When, with the year", "When to stop", "Whom to ask", size=14.5) - 6)

d = D("who-was-in-the-room", "Who was in the room?"); y = d.y + 172
d.add(C(200, y, 172, PALE, NAVY) + C(200, y, 66, GOLD, NAVY)); d.text(200, y - 14, "the members he was thinking of", 14.5, 1, NAVY, 112, "middle")
for x, yy, s, w in ((200, y - 132, "the girl who was in hospital", 150), (88, y + 2, "her mother", 90), (312, y - 8, "the guest speaker", 90), (200, y + 108, "two people who were planning a first visit", 190)): d.text(x, yy, s, 14.5, 0, INK, w, "middle")
end(d, y + 184)

d = D("eighty-two-thousand-and-nobody-asked", "82,000, and nobody asked"); y = d.y + 8
for t, m, rows in (("People who saw it", 82000, (("Video 1", 82000), ("Video 2", 3100))), ("People who asked for the recipe", 61, (("Video 1", 0), ("Video 2", 61)))):
    d.text(20, y + 4, t, 15.5, 1, NAVY); y += 16
    for n, v in rows:
        d.text(20, y + 20, n, 14.5, 0, INK, 70); w = v / m * 220; d.add(R(84, y, max(w, 2), 30, STEEL if n[-1] == "1" else GOLD, 0, NAVY, 1.1)); d.text(92 + w, y + 21, f"{v:,}", 14.5, 1, NAVY, 80); y += 38
    y += 22
end(d, y - 14)

d = D("three-years-and-one-afternoon", "Three years, one afternoon"); y = d.y + 10; kw = dict(xr=(0, 4.1), yr=(0, 100))
pts = ((0, 5), (.5, 18), (1, 32), (1.5, 45), (2, 57), (2.5, 69), (3, 80), (3.02, 14), (3.5, 19), (4, 26))
q, X, Y = line(d, y, pts, [(i, str(i)) for i in range(5)], 220, ylab=((0, "none"), (100, "full")), x0=58, **kw)
d.text(X(2.92) - 4, Y(92), "a stolen article", 14.5, 1, RED, 130, "end"); d.text(X(1.2), Y(20), "small, honest acts", 14, 0, INK, 130)
d.text(215, q - 6, "years", 13, 0, MUTED, 60, "middle"); end(d, q + 16, "How far people trust the page.")

d = D("five-rooms", "Five rooms, five doors"); y = d.y
for i, (h, s) in enumerate((("The claim", "\u201cThe pump is not the problem. We are.\u201d"), ("The proof", "Sand, bottle tops, a child\u2019s sandal"), ("The cost", "\u20a6500 from every home, every time"), ("It can be done", "Araromi Street has done it"), ("What to do", "\u201cWrite your street. Choose a week.\u201d"))):
    d.add(R(20, y, 320, 58, CREAM if i in (0, 4) else PALE, 0, NAVY, 1.4) + R(337, y + 18, 6, 24, WHITE)); d.arrow(f"M342 {y+30}H374"); d.dot(42, y + 29, i + 1, 12); d.text(66, y + 24, h, 14.5, 1, NAVY, 260); d.text(66, y + 44, s, 14, 0, INK, 268); y += 58
end(d, y + 22, "An arrow is a reader who leaves.")

d = D("where-they-got-off", "Where they got off"); y = d.y + 6
for t, v, c in (("The first form", (100, 80, 45, 12), STEEL), ("Six questions fewer, and the fee shown", (100, 80, 62, 55), GOLD)):
    d.text(20, y + 4, t, 15, 1, NAVY); y += 14
    for s, n in zip(("opened it", "read it", "began the form", "finished it"), v): d.text(20, y + 17, s, 14.5, 0, INK, 110); d.add(R(130, y, n * 2.1, 24, c, 0, NAVY, 1.1)); d.text(138 + n * 2.1, y + 17, str(n), 14.5, 1, NAVY, 40); y += 30
    y += 22
end(d, y - 14, "Of 100 people who opened the page.")

d = D("the-two-hundred-who-said-nothing", "The two hundred who said nothing"); y = d.y + 2
for i in range(200): d.add(R(20 + i % 20 * 18, y + i // 20 * 18, 14, 14, STEEL, 0, NAVY, .9))
y += 192; d.add(R(20, y, 14, 14, RED, 0, NAVY, .9)); d.text(44, y + 12, "wrote the angry comment", 14.5, 1, RED, 300); d.add(R(20, y + 26, 14, 14, STEEL, 0, NAVY, .9)); d.text(44, y + 38, "are reading, to see what you will do", 14.5, 0, INK, 330); end(d, y + 48)

d = D("nine-minutes", "Nine minutes"); y = d.y + 14; y0 = y
for t, s, c in (("9.40", "\u201cArmed men! Share to all groups now!!!\u201d", RED), ("9.42", "\u201cPlease do not forward yet. I am calling the security post.\u201d", GOLD), ("9.49", "\u201cSergeant Musa says no. It was a generator, behind the bakery.\u201d", GOLD), ("Morning", "\u201cThank you to the eleven people who waited.\u201d", STEEL)):
    d.add(C(96, y, 7.5, c, NAVY)); d.text(80, y + 5, t, 14.5, 1, NAVY, 74, "end"); d.text(118, y + 5, s, 15, 0, RED if c == RED else INK, 268); y += 68
d.e.insert(1, P(f"M96 {y0}V{y-68}", s=NAVY, sw=1.8)); end(d, y - 24)

d = D("ten-people-who-agreed-to-begin", "Ten people who agreed to begin"); y = d.y
end(d, bars(d, y, (("The ten who said yes", 10, GOLD), ("Each passes it to three", 30), ("And each of those to three more", 90), ("And once more", 270)), 300, h=30), "10 + 30 + 90 + 270 = 400 people.")

d = D("less-than-four-minutes", "Less than four minutes"); y = d.y; k = 1.25
for n, s, v, c in (("Stop", "My heart is racing. Why?", 24, RED), ("Investigate", "Who is behind this page?", 60, STEEL), ("Find", "What do others say?", 90, GOLD), ("Trace", "Where does the picture come from?", 60, STEEL)):
    d.add(R(20, y, 90, v * k, c, 0, NAVY, 1.2)); d.text(65, y + v * k / 2 + 5.5, "10" if n == "Stop" else str(v), 15, 1, WHITE if c == RED else NAVY, 60, "middle"); d.text(126, y + v * k / 2 - 3, n, 15, 1, NAVY, 250); d.text(126, y + v * k / 2 + 16, s, 14, 0, INK, 260); y += v * k
end(d, y + 22, "Seconds: 10 + 60 + 90 + 60 = 220.")

d = D("the-hooks-in-a-letter", "The hooks in a letter"); y = d.y
y = sheet(d, y, "{h1:\u2026 good references of your honesty,} my sad situation compels me to reveal you {h2:an important affair in which you can procure a modest fortune} saving at the same time that of {h3:my darling daughter.} \u2026 {h4:as you will see by the enclosed article} \u2026 {h5:paying to the registrar of the court, the expenses of my trial} \u2026 {h6:I cannot receive your answer in the prison} \u2026 to instruct you in {h7:all my secret} \u2026", 14.5)
end(d, notes(d, y + 6, "Flattery", "Greed", "Pity", "Proof, chosen by him", "The small sum that you must pay first", "You may not ask him yourself", "Tell nobody", size=14.5) - 6)

d = D("judge-the-request", "Judge the request, not the face"); y = d.y + 4
end(d, table(d, y, ("This can be faked", "So look at this"), (("His face", "\u201cBefore midnight\u201d: why the hurry?"), ("His voice", "A personal account"), ("The church\u2019s badge", "It came as a forward"), ("A cutting from a newspaper", "Nobody at the office knows of it")), (20, 176), 15) - 6)

d = D("talk-went-up-and-books-went-down", "Talk went up, books went down"); y = d.y + 16; kw = dict(xr=(.8, 7.2), yr=(0, 200))
q, X, Y = line(d, y, tuple(zip(range(1, 8), (20, 48, 85, 102, 118, 134, 190))), [(i + 1, s) for i, s in enumerate("MTWTFSS")], 210, ylab=((0, "0"), (100, "100"), (200, "200")), x0=52, **kw)
line(d, y, tuple(zip(range(1, 8), (14, 26, 34, 21, 14, 11, 6))), (), 210, c=GOLD, x0=52, axes=0, **kw)
d.add(P(f"M{X(3):g} {y}V{y+210}", s=RED, sw=1.8, x='stroke-dasharray="5 4"')) if 0 else d.add(P(f"M{X(3):g} {y}V{y+210}", s=RED, sw=1.8)); d.text(X(3) - 8, y + 14, "the address is cropped", 14, 1, RED, 90, "end")
end(d, key(d, q + 8, (ROYAL, "Posts shared that day"), (GOLD, "Books that arrived that day")) - 8)
