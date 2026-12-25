"""Lesson pictures for Writing Across Cultures. Run: python3 scripts/drawings/writing-across-cultures.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("writing-across-cultures")

d = D("above-and-below-the-water", "Above and below the water"); y = d.y + 92
d.add(P(f"M200 {y-88}L150 {y}H250Z", f=MIST, s=NAVY, sw=1.3), P(f"M150 {y}L40 {y+120}L76 {y+232}L330 {y+232}L366 {y+104}L250 {y}Z", f=STEEL, s=NAVY, sw=1.3)); hline(d, 20, y, 380, ROYAL, 2.6)
d.text(20, y - 62, "What you see", 14.5, 1, NAVY, 130); d.text(20, y - 42, "dress, food,", 14, 0, INK, 130); d.text(20, y - 24, "a date on a form", 14, 0, INK, 130)
for i, s in enumerate(("how to say no", "who may speak first", "what \u201clate\u201d means", "whether you may disagree", "what counts as proof")): d.text(202, y + 74 + i * 32, s, 15, i == 0, NAVY, 230, "middle")
end(d, y + 260, "Nobody quarrels about a date on a form. They quarrel about what is under it, and they think that it was the date.")

d = D("where-is-the-request", "Where is the request?"); y = d.y + 6
for x, h, v, s in ((20, "Too late", ((0, 5), (5, 1), (6, 1)), "He has stopped reading."), (146, "Too soon", ((None, 0), (0, 1), (1, 0)), "She feels ordered about."), (272, "Both", ((0, 1), (1, 1), (2, 3)), "Greeted, and asked.")):
    d.text(x, y + 4, h, 15, 1, NAVY); d.add(R(x, y + 14, 108, 180, WHITE, 0, NAVY, 1.2)); q = y + 26
    n = {"Too late": "cccccgc", "Too soon": "g", "Both": "cgbbbc"}[h]
    for k in n: d.add(R(x + 10, q, 88, 14, GOLD if k == "g" else CREAM if k == "c" else STEEL, 0, NAVY, .8)); q += 23
    d.text(x, y + 216, s, 14, 0, INK, 110)
end(d, key(d, y + 266, (GOLD, "what is wanted"), (CREAM, "courtesy"), (STEEL, "details, date, reason")) + 4, "The third would do in Jos, and it would do in Oslo.")

d = D("two-readers-four-dials", "Two readers, one morning"); y = d.y + 14
for s, l, r, a, b in (("Titles", "first names", "every title", 5, 2), ("Whose good?", "mine", "ours", 5, 3), ("How much detail?", "the outline", "every step", 3, 5), ("Time", "when it is ready", "to the minute", 2, 5)):
    d.text(20, y, s, 15, 1, NAVY); X = lambda n: 40 + (n - 1) * 80; hline(d, 40, y + 26, 360, NAVY, 1.6)
    for n in range(1, 6): d.add(R(X(n) - .7, y + 20, 1.4, 12, NAVY, 0))
    d.add(C(X(a), y + 26, 10, GOLD, NAVY), C(X(b), y + 26, 10, STEEL, NAVY)); d.text(24, y + 53, l, 13, 0, MUTED); d.text(376, y + 53, r, 13, 0, MUTED, 120, "end"); y += 80
end(d, key(d, y - 4, (GOLD, "His Highness, at the palace"), (STEEL, "the grants officer, in Utrecht")) + 4, "A guess, to be corrected when they answer. The school wrote two letters, and told the same truth in both.")

d = D("the-proverb-has-moved", "The proverb has moved"); y = d.y + 6
for x, h, v in ((20, "Before", (("From time immemorial\u2026", MIST), ("the proverb", GOLD), ("our history", MIST), ("our labours", MIST), ("THE RESULTS", STEEL))), (206, "After", (("THE RESULTS", STEEL), ("how we did it", MIST), ("the proverb,", GOLD), ("and our history", GOLD), ("next year", MIST)))):
    d.text(x, y + 4, h, 15, 1, NAVY)
    for i, (s, c) in enumerate(v): d.add(R(x, y + 14 + i * 44, 174, 40, c, 0, NAVY, 1.1)); d.text(x + 87, y + 39 + i * 44, s, 14.5, c != MIST, NAVY, 168, "middle")
end(d, y + 262, "Nothing has been thrown away. The donor has his figures on line 1, and by the time he meets the proverb he knows what it is about.")

d = D("four-moves-of-a-kind-criticism", "Four moves of a kind criticism"); y = d.y
y = sheet(d, y, "{m1:Thank you} for this thoughtful article. Our readers will value its insights on youth ministry. {m2:To make it easier} for them to follow, {h3:we suggest reorganising it so that the three main lessons come first,} with the stories supporting each one. {m4:We would be glad} to send a suggested outline.", 16.5)
y = notes(d, y, "Something good, and true", "The reason: for the readers, and not for us", "The change. He cannot miss it.", "An offer, so that he is not left alone with it")
end(d, y, "Take out number 3, and it is only flattery. Take out the others, and it is only a blow.")

d = D("one-set-of-facts", "Four facts, two orders"); y = d.y + 6; F = {"i": ("the imam\u2019s support", GOLD), "h": ("Hauwa\u2019s story", CREAM), "b": ("births at the clinic", STEEL), "c": ("what it costs", MIST)}
A, B = "ihbc", "bchi"
for x, h, v in ((20, "For the elders", A), (236, "For the funder", B)):
    d.text(x, y + 4, h, 15, 1, NAVY)
    for i, k in enumerate(v): s, c = F[k]; d.add(R(x, y + 16 + i * 56, 144, 46, c, 0, NAVY, 1.1)); d.text(x + 72, y + 44 + i * 56, s, 14.5, i == 0, NAVY, 142, "middle")
for k in A: d.add(P(f"M164 {y+39+A.index(k)*56}L236 {y+39+B.index(k)*56}", s=NAVY, sw=1.4))
end(d, y + 262, "Follow the lines. Every fact on the left is on the right. If one of them had no line, you would have something to explain.")

d = D("three-oclock-in-four-cities", "Whose three o\u2019clock?"); y = d.y + 62
import math
for i, (s, h, t) in enumerate((("Lagos", 15, "3 p.m."), ("London", 15, "3 p.m."), ("Oslo", 16, "4 p.m."), ("New York", 10, "10 a.m."))):
    x = 62 + i * 92; d.add(C(x, y, 38, GOLD if i == 0 else WHITE, NAVY)); a = math.radians(h % 12 * 30 - 90)
    for k in range(12): b = math.radians(k * 30); d.add(C(x + 32 * math.cos(b), y + 32 * math.sin(b), 1.6, NAVY))
    d.add(P(f"M{x} {y}L{x+20*math.cos(a):.1f} {y+20*math.sin(a):.1f}", s=NAVY, sw=3.6), P(f"M{x} {y}V{y-28}", s=NAVY, sw=2)); d.text(x, y + 62, s, 14.5, 1, NAVY, 90, "middle"); d.text(x, y + 82, t, 14, 0, INK, 90, "middle")
end(d, y + 114, "One meeting, on 14 July. \u201cAt three\u201d would have brought two of them on time, one of them late, and one before breakfast was finished.")

d = D("the-moon-and-the-beef", "No beef, and no moon"); y = d.y
y = sheet(d, y, "Our NGO has been {r:going all out} to {r:beef up} {r:WASH} in {r:IDP} camps, and we\u2019re {r:over the moon} that the state {r:govt} has {r:come on board.}", 16.5, head="Before")
y = sheet(d, y, "Our organisation is working hard to improve water, sanitation and hygiene in camps for people who have had to leave their homes. We are very pleased that the state government has agreed to support this work.", 16.5, head="After")
end(d, y, "Red: seven things that a good dictionary explains wrongly, or not at all. The second is longer, and it takes less time to read.")

d = D("same-sign-two-messages", "One sign, two messages"); y = d.y
y = table(d, y, ("The sign", "In one place", "In another"), (("White cloth", "a wedding", "a funeral"), ("An owl", "wisdom", "bad news"), ("A thumb held up", "well done", "an insult"), ("The colour red", "danger", "good fortune"), ("Silence", "I agree", "I am angry")), (20, 150, 270), 15)
end(d, y, "Even \u201chere\u201d and \u201cthere\u201d may be two families in one street. The cheapest check is one question to one person.")

d = D("two-villages-one-place", "One village, two reports"); y = d.y
y = sheet(d, y, "The {r:primitive} villagers of this remote area live in {r:darkness and ignorance,} worshipping idols and {r:knowing nothing} of the modern world. Our team {r:brought them light.}", 15.5, head="The first")
y = sheet(d, y, "The {h:1,400 residents} of Ungwan Tudu, {h:about three hours from the nearest tarred road,} farm {h:millet and sorghum.} A small church, {h:led by local believers,} has met there {h:since 2019.} Our team spent a week supporting its literacy class, {h:at the invitation of its leaders.}", 15.5, head="The second")
end(d, y, "Red: what the writer felt. Gold: what you could go and check. Which of the two would you read aloud in the village?")

d = D("what-may-change", "What may change?"); y = d.y + 6
for x, h, v, c in ((20, "This stays", ("Christ died for our sins, and rose", "repent, and believe", "the Scripture, quoted truly"), GOLD), (206, "This may change", ("the office becomes a farm", "a proverb from here to open it", "the language, and the pictures"), STEEL)):
    d.text(x, y + 4, h, 15.5, 1, NAVY)
    for i, s in enumerate(v): d.add(R(x, y + 16 + i * 66, 174, 58, c, 0, NAVY, 1.1)); d.text(x + 87, y + (40 if width(s, 14.5) > 160 else 50) + i * 66, s, 14.5, 0, NAVY, 160, "middle")
end(d, y + 236, "If you hold both columns tightly, they will not understand you. If you hold both loosely, there will be nothing to understand.")

d = D("one-page-for-each-friend", "One page for each friend"); y = d.y
y = table(d, y, ("", "Bremen", "Nakuru", "Recife"), (("Begin", "with the point", "with a greeting", "with a first name"), ("Bad news", "straight", "gently, with a reason", "by telephone"), ("Reply by", "today", "this week", "when we have talked"), ("She asks", "\u201cHow many?\u201d", "\u201cHow is home?\u201d", "\u201cWho else is coming?\u201d")), (20, 96, 192, 290), 14)
end(d, y, "Notes on three people, and not on three countries. She crossed out a line in it nearly every month.")
