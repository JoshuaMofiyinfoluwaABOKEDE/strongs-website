"""Lesson pictures for Openings and Closings. Run: python3 scripts/drawings/openings-and-closings.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("openings-and-closings")

d = D("where-the-letter-comes-to-the-point", "When does it come to the point?"); y = d.y + 6
A = "Greetings in the name of our Lord. We of the Youth Fellowship wish to use this opportunity to appreciate the council for its fatherly support over the years, which has been of immense benefit to the youth of this parish and the church at large, and we pray God will continue to strengthen the council.".split()
B = "The Youth Fellowship asks the council\u2019s approval to use the church hall for a free computer class every Saturday from 4 May.".split()
for h, ws, a, b, s in (("The first letter", A, 999, 999, f"{len(A)} words, and still no request."), ("The second letter", B, 3, len(B), "The request begins at word 4.")):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 18
    for i in range(len(ws)): d.add(R(20 + i % 20 * 18.1, y + i // 20 * 18.1, 15, 15, GOLD if a <= i < b else MIST, 0, NAVY, .9))
    y += (len(ws) - 1) // 20 * 18.1 + 40; d.text(20, y, s, 14.5, 1, RED if a > 99 else OCHRE); y += 34
end(d, y - 6, "Each square is one word. The council has read every one of them, and is waiting.")

d = D("three-doors-into-one-article", "Three doors into one article"); y = d.y
for h, s, p in (("A question", "Where did the {h:twenty young people} confirmed in our parish five years ago go?", "For readers who know their names."), ("A scene", "Tunde sat in the back pew every Sunday until his JAMB results came out. {h:Then the pew was empty.}", "For a magazine, and a stranger."), ("A statement", "Many young people stop attending church {h:in the two years after} secondary school \u2026", "For the board, before lunch.")): y = sheet(d, y, s, 15.5, head=h) - 6; y = d.text(20, y, p, 14, 1, OCHRE) + 12
end(d, y, "None of them is the best. Ask who is standing outside.")

d = D("when-the-director-knows", "When does the director know?"); y = d.y
y = sheet(d, y, "{b:Subject: Request} / {m:Good morning sir. I hope this mail finds you well. As you may recall, during our meeting of last month the issue of the generator was discussed at length} \u2026", 15, head="The first email")
d.text(20, y - 6, "He does not know yet.", 14.5, 1, RED); y += 20
y = sheet(d, y, "{b:Subject:} {h:Approval needed by Friday: generator repair quote of \u20a6480,000}", 15.5, head="The second email")
d.text(20, y - 6, "He knows before he has opened it.", 14.5, 1, OCHRE)
end(d, y + 22, "The greeting has not gone. It has only moved down one line.")

d = D("from-topic-to-thesis", "From a topic to a thesis"); y = d.y + 6
for s, w, g in (("Drug abuse", 360, 0), ("Drug abuse among students", 320, 0), ("Drug abuse in Lagos secondary schools", 290, 0), ("\u2026 is best fought in the home, and not only in school.", 250, 1)):
    n = len(d.lines(s, 15, g, w - 24)); H = 24 + n * 20; d.add(R(200 - w / 2, y, w, H, GOLD if g else MIST, 0, NAVY, 1.3 if g else 1)); d.text(200, y + 27, s, 15, g, NAVY, w - 24, "middle"); y += H + 8
end(d, y + 16, "You could write a library on the first. You could write 800 words on the last, and somebody could answer you.")

d = D("what-a-title-gives-away", "What does the title tell you?"); y = d.y + 8
for i, h in enumerate(("what", "where", "true")): d.text(258 + i * 44, y + 6, h, 13.5, 1, NAVY, 44, "middle")
y += 16
for s, v in (("Activities of Our Organisation", (0, 0, 1)), ("You Won\u2019t Believe This Boat", (0, 0, 0)), ("A Boat for Mothers", (1, 0, 1)), ("Six Villages, One Boat: Taking Antenatal Care up the Niger", (1, 1, 1))):
    n = len(d.lines(s, 14.5, 0, 200)); H = 22 + n * 19; g = sum(v) == 3; d.add(R(20, y, 212, H, CREAM if g else WHITE, 0, NAVY, 1)); d.text(28, y + 25, s, 14.5, 0, INK, 200)
    for i, k in enumerate(v): d.add(R(238 + i * 44, y, 40, H, (GOLD if g else STEEL) if k else WHITE, 0, NAVY, 1)); k and d.add(P(f"M{250+i*44:g} {y+H/2:g}l5 6l11 -14", s=NAVY, sw=2.4))
    y += H + 6
end(d, y + 14, "The first title is true, and it would be just as true of a bank.")

d = D("four-paragraphs-of-coughing", "Where does the speech begin?"); y = d.y + 6
for i, (s, H, c) in enumerate((("\u201cBefore I go into my speech proper\u2026\u201d", 44, WHITE), ("\u201cEducation, as we all know\u2026\u201d", 54, WHITE), ("\u201cSince time immemorial\u2026\u201d", 58, WHITE), ("\u201cThis year, every one of our SS3 students passed English.\u201d", 58, GOLD), ("How they did it", 80, STEEL)), 1):
    d.text(24, y + H / 2 + 5, str(i), 14, 1, NAVY); d.add(R(44, y, 336, H, c, 0, NAVY if c != WHITE else GREY, 1.4 if c == GOLD else 1)); n = len(d.lines(s, 14.5, c == GOLD, 312)); d.text(56, y + H / 2 + (5 if n == 1 else -4), s, 14.5, c == GOLD, NAVY if c != WHITE else MUTED, 312); y += H + 6
end(d, y + 14, "It begins in the fourth paragraph. By then, the back row has begun to look at its phones.")

d = D("what-stays", "What stays the next day"); y = d.y + 14; pts = [(1, 70), (2, 48), (3, 34), (4, 26), (5, 21), (6, 20), (7, 23), (8, 32), (9, 50), (10, 85)]
y1, X, Y = line(d, y, pts, [(i, str(i)) for i in (1, 4, 7, 10)], 190, (.7, 10.3), (0, 100), ((50, "50"), (100, "100")), ROYAL, 52, 372)
d.add(C(X(10), Y(85), 8, GOLD, NAVY)); d.text(X(10) - 14, Y(85) + 2, "the last paragraph", 14, 1, OCHRE, 150, "end"); d.text(X(1) + 12, Y(70) - 4, "the first", 14, 1, ROYAL, 100); d.text(212, y1 - 2, "paragraph", 13, 0, MUTED, 90, "middle")
end(d, y1 + 24, "Out of 100, how much one reader could still tell you. (Invented figures, to show a pattern that teachers and speakers know well.)")

d = D("who-does-what-by-when", "Two endings of one report"); y = d.y
y = sheet(d, y, "{r:It is hoped that} the above {r:will be considered.}", 17, head="Before")
d.text(20, y - 6, "By whom? By when?", 14.5, 1, RED); y += 26; d.text(20, y, "After", 15, 1, NAVY)
y = table(d, y + 22, ("What", "Who", "When"), (("{h:Staggered arrival} times", "Records Officer", "1 September"), ("{h:A second desk} on Mondays", "Matron", "1 September"), ("{h:Count the waiting} again", "Quality Committee", "December")), (20, 160, 288))
end(d, y + 4, "Nobody will quote it. On the first of September, somebody will do it.")

d = D("the-pew-at-both-ends", "The same pew, twice"); y = d.y
y = sheet(d, y, "{h:Tunde} sat {h:in the back pew} every Sunday until his JAMB results came out. Then the pew was {r:empty.}", 16, head="The first lines") - 10
d.arrow(f"M200 {y-14:g}v34"); d.text(214, y + 6, "one leader kept phoning", 14, 1, OCHRE, 170); y += 30
y = sheet(d, y, "\u2026 On Sunday {h:he} sat {h:in the back pew} again. This time {b:three of his friends} sat with him.", 16, head="The last lines")
end(d, y, "The place is the same. The change is the message, and nobody has had to say it.")
