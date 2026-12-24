"""Lesson pictures for Advertising, Propaganda and Media Persuasion. Run: python3 scripts/drawings/advertising-propaganda-and-media-persuasion-critical-analysis.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("advertising-propaganda-and-media-persuasion-critical-analysis")

d = D("open-or-hidden", "Who is speaking? May I ask?"); y = d.y + 26; H = 290
d.add(R(50, y, 320, H, PALE, 0, NAVY, 1.4) + P(f"M210 {y}V{y+H}M50 {y+H/2}H370", s="#b8c0ca", sw=1))
d.text(210, y - 9, "questions are welcome", 13.5, 1, OCHRE, 300, "middle"); d.text(210, y + H + 18, "questions are punished", 13.5, 1, OCHRE, 300, "middle")
d.text(50, y + H + 40, "the sender hides", 13.5, 0, INK, 150); d.text(370, y + H + 40, "the sender is named", 13.5, 0, INK, 160, "end")
for x, q, s, c, an in ((320, 34, "Education", STEEL, "middle"), (268, 74, "News", STEEL, "middle"), (322, 138, "Advertising", GOLD, "middle"), (196, 116, "Public relations", CREAM, "middle"), (98, 250, "Propaganda", RED, "middle")):
    d.add(C(x, y + q, 8, c, NAVY)); d.text(x, y + q + 25, s, 14, 1, RED if c == RED else NAVY, 130, an)
end(d, y + H + 58)

d = D("six-things-before-the-money", "Before the money left his hand"); y = d.y + 26; X = lambda w: 24 + w * 21
d.add(P(f"M{X(0)} {y}H{X(16.5)}", s=NAVY, sw=1.8)); d.add("".join(C(X(w), y, 5, STEEL, NAVY) for w in range(16)))
d.add(C(X(7), y - 22, 7, CREAM, NAVY) + P(f"M{X(7)} {y-15}v9", s=NAVY, sw=1.2) + C(X(16), y, 9, GOLD, NAVY)); d.text(24, y + 26, "four months before", 13, 0, MUTED, 160); d.text(380, y + 26, "the day", 13, 0, MUTED, 90, "end"); y += 58
for n, s, c in ((1, "The name on the radio, every week", STEEL), (2, "A favourite comedian used one", CREAM), (3, "\u201cNo. 1 Choice\u201d, says the box", GOLD), (4, "\u201cOnly two left\u201d, says the seller", GOLD), (5, "\u201cIt is all right\u201d, says his cousin", GOLD)):
    d.add(R(20, y - 12, 14, 14, c, 0, NAVY, 1)); d.text(44, y, s, 15, 0, INK, 330); y += 27
d.add(R(20, y - 12, 14, 14, WHITE, 0, RED, 1.6)); d.text(44, y, "He compared the capacity: no", 15, 1, RED, 330)
end(d, y + 14)

d = D("thirty-seconds-of-agbara", "Thirty seconds of Agbara Plus"); y = d.y; k = 9.6
for n, s, c in ((5, "A rooster. \u201cAh, my waist!\u201d", STEEL), (7, "\u201cPapa, still suffering?\u201d", STEEL), (6, "\u201cThousands have thrown away their walking sticks!\u201d", CREAM), (5, "\u201cIt has no side effects.\u201d", CREAM), (5, "\u201cBe a man again!\u201d", GOLD), (2, "\u201cIf symptoms persist \u2026\u201d", RED)):
    d.add(R(20, y, 60, n * k, c, 0, NAVY, 1.2)); d.text(50, y + n * k / 2 + 5.5, str(n), 15 if n > 2 else 13, 1, WHITE if c == RED else NAVY, 40, "middle"); q = y + n * k / 2 + (5 if width(s, 14.5) < 280 else -4); d.text(96, q, s, 14.5, 1 if c == RED else 0, RED if c == RED else INK, 286); y += n * k
end(d, y + 24, "Seconds. The last line is ten words in two seconds.")

d = D("when-the-money-is-gone", "When the money is gone"); y = d.y + 8
for i in range(30):
    x, q = 20 + i % 7 * 51.8, y + i // 7 * 44; n = i + 1; c = RED if 18 <= n <= 24 else GOLD if 25 <= n <= 28 else WHITE; d.add(R(x, q, 48, 40, c, 0, NAVY, 1.1)); d.text(x + 24, q + 26, str(n), 15, 1, WHITE if c == RED else NAVY, 40, "middle")
end(d, key(d, y + 5 * 44 + 16, (RED, "The loan advert is shown every night"), (GOLD, "Salaries are paid")) - 8)

d = D("a-claim-without-its-weasels", "Taking out the weasels"); y = d.y + 6
for a, s in (("1", "Helps support up to 24-hour freshness"), ("2", "{x:Helps} support up to 24-hour freshness"), ("3", "{x:Helps support} up to 24-hour freshness"), ("4", "{x:Helps support up to} {b:24-hour freshness}")):
    d.add(R(20, y, 360, 44, PALE, 0, NAVY, 1.1)); mark(d, y + 28, s, 34, 340, 16); y += 54
end(d, y + 6, "Line 4 is what you thought you had read. The maker never said it.")

d = D("who-did-what-in-twenty-two", "Who did what?"); y = d.y + 8
for t, n, ps in (("Mothers", 15, ((13, STEEL), (1, GOLD), (1, WHITE))), ("Fathers", 9, ((8, CREAM), (1, WHITE)))):
    d.text(20, y + 5, t, 15, 1, NAVY); d.text(380, y + 5, f"in {n} adverts", 14, 0, INK, 140, "end"); x = 20
    for k, c in ps:
        for _ in range(k): d.add(R(x, y + 16, 21, 30, c, 0, NAVY, 1.1)); x += 24
    y += 78
end(d, key(d, y - 4, (STEEL, "Cooks, washes, comforts, worries about germs"), (GOLD, "Goes to paid work"), (CREAM, "Eats, arrives, drives, approves"), (WHITE, "Something else")) - 8, "Fathers who prepared food: none.")

d = D("rabshakeh-in-words", "Rabshakeh\u2019s speech, in words"); y = d.y; k = 2.9
for s, n, c in (("\u201cLet not Hezekiah deceive you\u201d", 53, STEEL), ("Vines, water, bread, honey", 107, GOLD), ("\u201cWhere are the gods of Hamath?\u201d", 77, STEEL)):
    y = d.text(20, y + 6, s, 14.5, 1 if c == GOLD else 0, NAVY if c == GOLD else INK, 350) - 9; d.add(R(20, y, n * k, 30, c, 0, NAVY, 1.1)); d.text(28 + n * k, y + 21, str(n), 15, 1, NAVY, 50)
    if c == GOLD: d.add(R(20 + 53 * k, y, 9 * k, 30, RED, 0, NAVY, 1)); d.text(20 + 57.5 * k, y + 50, "\u201cuntil I come and take you away\u201d", 14, 1, RED, 270, "middle"); y += 24
    y += 50
end(d, y - 6, "Verses 29\u201330, 31\u201332 and 33\u201335.")

d = D("the-leaflet-marked", "The leaflet, marked"); y = d.y
y = sheet(d, y, "{h1:TRUE SONS AND DAUGHTERS OF OKE-ILA!} {h2:Our fathers are watching.} Will you stand with the PEOPLE or with {r3:the rats} who sold our land? {h4:The whole town has spoken:} Chief Dogara is {h5:one of us.} On Saturday, the sun will rise again.", 16)
end(d, notes(d, y + 6, "If you disagree, you are a false child", "Transfer: the dead are made to vote", "Name-calling, with a dangerous word", "Bandwagon: nobody has voted yet", "Plain folks. What is his record?", size=14.5) - 6)

d = D("five-steps-down", "Five steps down"); y = d.y + 34
d.text(200, y - 14, "At every step a neighbour can still say no.", 14.5, 1, OCHRE, 360, "middle"); H = 250; b = y + H
for i, (c, f) in enumerate((("#e6ebf1", NAVY), ("#b9c8d8", NAVY), ("#54728c", WHITE), ("#164e8a", WHITE), (NAVY, WHITE))):
    h = H - 24 - i * 44; x = 20 + i * 72; d.add(R(x, b - h, 72, h, c, 0, NAVY, 1.1)); d.text(x + 36, b - h + 30, str(i + 1), 18, 1, f, 40, "middle")
y = b + 28
for n, a, s in ((1, "Separation", "\u201cThey are not from here.\u201d"), (2, "Blame", "\u201cThey caused our trouble.\u201d"), (3, "Contempt", "Words for insects and disease"), (4, "Fear", "\u201cThey will destroy us.\u201d"), (5, "Permission", "\u201cWe must act first.\u201d")): d.text(20, y, str(n), 14.5, 1, OCHRE, 20); d.text(42, y, a, 14.5, 1, NAVY, 100); d.text(146, y, s, 14.5, 0, INK, 236); y += 25
end(d, y)

d = D("what-each-report-told", "What each report told us"); y = d.y + 8
d.text(284, y + 5, "Report 1", 13.5, 1, NAVY, 70, "middle"); d.text(350, y + 5, "Report 2", 13.5, 1, NAVY, 70, "middle"); y += 16
for s, a, b in (("Voices were raised", 1, 0), ("The council has a drainage plan", 1, 1), ("People lost property in June", 0, 1), ("The plan was promised in 2023", 0, 1), ("The chairman says funds are late", 0, 1)):
    hline(d, 20, y, 380, "#b8c0ca", 1); d.text(20, y + 27, s, 14, 0, INK, 232)
    for x, v in ((284, a), (350, b)): d.add(R(x - 13, y + 9, 26, 26, GOLD if v else WHITE, 0, NAVY, 1.2))
    y += 44
hline(d, 20, y, 380, "#b8c0ca", 1); end(d, y + 22, "Gold: we were told. White: we were not.")

d = D("find-the-word-partner", "Find the word \u201cPartner\u201d"); y = d.y; d.add(R(50, y, 330, 330, WHITE, 0, NAVY, 1.6))
d.text(66, y + 26, "EDUCATION", 15, 1, NAVY, 200); hline(d, 66, y + 34, 364); d.text(66, y + 48, "Partner", 7, 0, "#aeb6c0", 60)
d.text(66, y + 72, "Seven reasons why smart parents are choosing Royal Crest Academy", 17, 1, NAVY, 296); d.text(66, y + 122, "By our correspondent", 12, 0, MUTED, 200)
for c in range(2):
    for i in range(18):
        if (c == 0 and 6 <= i < 9): continue
        d.add(R(66 + c * 154, y + 138 + i * 10, 140 if i % 6 != 5 else 90, 3, GOLD if c == 1 and 8 <= i < 12 else GREY))
d.text(66, y + 211, "\u201cWe are the best\u201d, said the owner.", 11, 1, NAVY, 146)
for n, a, b in ((1, 34, 45), (2, 34, 206), (3, 390, 232)): d.dot(a if n < 3 else 384, y + b, n, r=11)
end(d, notes(d, y + 360, "The label: two millimetres high", "The only person quoted", "Word for word on the school\u2019s own website", size=14.5) - 6)

d = D("how-the-rumour-grew", "How the rumour grew"); y = d.y + 20
q, X, Y = line(d, y, ((1, 3), (2, 16), (3, 34), (4, 72), (5, 96), (6, 60), (7, 22)), [(i, str(i)) for i in range(1, 8)], 190, (.7, 7.3), (0, 104), (), x0=40)
for n, v, h, dx, dy in ((1, 1, 3, 4, -20), (2, 2, 16, -6, -20), (3, 3, 34, -14, -18), (4, 4, 72, -20, -10), (5, 6, 60, 22, -6)): d.dot(X(v) + dx, Y(h) + dy, n)
d.text(206, q - 6, "day", 13, 0, MUTED, 60, "middle"); d.text(40, y - 6, "messages", 13, 0, MUTED, 100)
end(d, notes(d, q + 24, "A new page, with no names", "Forty accounts, one spelling mistake", "Real mothers, in fear", "The radio: \u201cpeople are talking\u201d", "The ingredients are published, and the kitchen is opened", size=14.5) - 6)

d = D("two-seconds-in-thirty", "Two seconds in thirty"); y = d.y + 24; k = 12
for a, n, c, s in ((0, 9, NAVY, "9"), (9, 4, CREAM, "4"), (13, 17, STEEL, "17")): d.add(R(20 + a * k, y, n * k, 60, c, 0, NAVY, 1.3)); d.text(20 + (a + n / 2) * k, y + 37, s, 17, 1, WHITE if c == NAVY else NAVY, 60, "middle")
d.add(R(20 + 24 * k, y - 8, 2 * k, 76, RED)); d.text(20 + 25 * k, y - 14, "2", 15, 1, RED, 30, "middle")
end(d, key(d, y + 92, (NAVY, "Alone, in the dark"), (CREAM, "The phone glows. The music stops."), (STEEL, "New clothes, friends, dancing"), (RED, "\u201cInterest and charges apply.\u201d")) - 8, "Seconds.")

d = D("what-the-poster-leaves-out", "What the poster leaves out"); y = d.y + 4
end(d, table(d, y, ("It shows", "It leaves out"), (("A quiet room, after the war", "The war"), ("A father, safe in his chair", "The fathers who did not come home"), ("A daughter\u2019s question", "Any answer that he could honestly give"), ("A son, playing at soldiers", "The same son, twenty-five years later")), (20, 206), 15) - 6)

d = D("the-salt-answered", "The salt, answered"); y = d.y
for n, s, c, b in ((1, "The salt in our markets is safe, and has been tested this month.", CREAM, 1), (2, "A message claiming otherwise uses a photograph from another country.", WHITE, 0), (3, "It gives no date, laboratory or brand.", WHITE, 0), (4, "Check for the registration number on the packet, and call this number with any question.", CREAM, 1)):
    at = len(d.e); q = d.text(62, y + 28, s, 15, 0, INK, 304); h = q - y - 4; d.e.insert(at, R(20, y, 360, h, c, 0, NAVY, 1.2)); d.dot(40, y + h / 2, n); y += h + (0 if n < 4 else 0)
end(d, notes(d, y + 28, "The truth", "The falsehood, once", "The trick", "The truth again, and what to do", size=14.5) - 6)
