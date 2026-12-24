"""Lesson pictures for Evidence. Run: python3 scripts/drawings/evidence-types-quality-and-use.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("evidence-types-quality-and-use")

d = D("what-holds-it-up", "What holds it up?"); y = d.y
d.add(R(110, y, 180, 56, NAVY) + R(60, y + 62, 280, 62, STEEL, 0, NAVY, 1.3)); d.text(200, y + 22, "The claim", 13, 1, "#ecd9a4", 160, "middle"); d.text(200, y + 42, "Build a footbridge.", 15, 1, WHITE, 170, "middle")
d.text(200, y + 86, "The reason", 13, 1, OCHRE, 160, "middle") if 0 else d.text(200, y + 86, "The reason", 13, 1, NAVY, 160, "middle"); d.text(200, y + 106, "Children are in danger on the planks.", 15, 0, INK, 270, "middle")
for i, s in enumerate(("140 children cross each day", "6 falls in the clinic\u2019s book", "a set of photos", "the head teacher\u2019s letter")): x = 20 + i * 91; d.add(R(x, y + 130, 87, 84, CREAM, 0, NAVY, 1.3)); d.text(x + 43, y + (178 if width(s, 13.5) < 82 else 160), s, 13.5, 0, INK, 82, "middle")
hline(d, 12, y + 214, 388, NAVY, 2.2); end(d, y + 236, "The bottom row: evidence that anyone could check.")

d = D("how-high-is-the-bar", "How high is the bar?"); y = d.y + 200
for i, (h, c) in enumerate(((34, STEEL), (92, STEEL), (148, STEEL), (184, GOLD), (184, GOLD))): d.add(R(24 + i * 72, y - h, 58, h, c, 0, NAVY, 1.3)); d.text(53 + i * 72, y - h + 22, str(i + 1), 15, 1, NAVY, 30, "middle")
hline(d, 12, y, 388, NAVY, 2.2); y += 28
for n, s in ((1, "Where shall I buy rice?"), (2, "Which neighbour owns the wall?"), (3, "Is this medicine safe?"), (4, "Should this man go to prison?"), (5, "Did she steal? (her good name)")): d.text(24, y, str(n), 14.5, 1, OCHRE, 20); d.text(48, y, s, 14.5, 0, INK, 330); y += 25
end(d, y, "A picture, and not a measurement.")

d = D("forty-pupils-and-a-nation", "Forty pupils, and a nation"); y = d.y
for i, (s, c) in enumerate((("The young people of Nigeria", PALE), ("one state", MIST), ("one town", STEEL), ("one school", WHITE))): m = i * 30; d.add(R(20 + m, y + m * 1.2, 360 - 2 * m, 290 - 2 * m * 1.05, c, 0, NAVY, 1.3)); d.text(32 + m, y + m * 1.2 + 22, s, 14.5, 1 if i == 0 else 0, NAVY, 250)
d.add(R(182, y + 164, 36, 36, GOLD, 0, NAVY, 1.5)); d.text(228, y + 187, "one class", 14, 1, NAVY, 50) if 0 else d.text(200, y + 154, "one class of 40", 14.5, 1, NAVY, 160, "middle"); end(d, y + 312, "Gold: the people who were really asked.")

d = D("ten-points-or-fifty-per-cent", "Ten points, or 50 per cent?"); y = d.y + 224; k = 6.4
d.add(R(50, y - 20 * k, 84, 20 * k, STEEL, 0, NAVY, 1.3) + R(176, y - 20 * k, 84, 20 * k, STEEL, 0, NAVY, 1.3) + R(176, y - 30 * k, 84, 10 * k, GOLD, 0, NAVY, 1.3)); hline(d, 12, y, 388, NAVY, 2)
d.text(92, y - 20 * k - 10, "20 in 100", 15, 1, NAVY, 100, "middle"); d.text(218, y - 30 * k - 10, "30 in 100", 15, 1, NAVY, 100, "middle"); d.text(92, y + 22, "last year", 14, 0, INK, 100, "middle"); d.text(218, y + 22, "this year", 14, 0, INK, 100, "middle")
d.text(272, y - 27 * k, "+ 10 points", 14.5, 1, OCHRE, 116); d.text(272, y - 27 * k + 22, "half as many again: + 50%", 14, 0, INK, 112); end(d, y + 46, "Candidates who passed.")

d = D("three-people-at-the-flood", "Three people speak of the flood"); y = d.y + 4
end(d, table(d, y, ("Who", "There?", "To gain?"), (("The trader in the eastern aisle", "Yes, up to her knees", "Yes: ask others too"), ("The councillor", "No, in Abuja", "Yes: he may have to pay"), ("A man at the bus stop", "No: his brother told him", "No")), (20, 144, 264), 14.5) - 6)

d = D("the-people-round-the-pump", "The people round the pump"); y = d.y + 4; k = 26
for t, w, n, v, c in (("The factory", "drank from the pump", "18 of about 200 died", 9, RED), ("The workhouse", "had its own well", "5 of 535 died", .93, STEEL), ("The brewery", "had its own well, and beer", "none of more than 70 died", 0, STEEL)):
    d.text(20, y + 4, t, 15, 1, NAVY, 120); d.text(24 + width(t, 15, 1) + 8, y + 4, w, 14, 0, INK, 220); d.add(R(20, y + 14, max(v * k, 2), 28, c, 0, NAVY, 1.1)); d.text(32 + v * k, y + 33, n, 14, 0, INK, 360 - v * k) if v < 8 else d.text(32, y + 33, n, 14, 1, WHITE, 220); y += 68
end(d, y - 6, "Deaths in every hundred people: 9, 1 and 0.")

d = D("eighty-three-deaths", "Eighty-three deaths"); y = d.y
for i in range(83): d.add(R(20 + i % 14 * 25.8, y + i // 14 * 25.8, 21, 21, RED if i < 61 else GREY if i < 67 else WHITE if i < 73 else GOLD, 0, NAVY, 1))
end(d, key(d, y + 170, (RED, "61 drank from the pump"), (GREY, "6: nobody was left to ask"), (WHITE, "6 had not drunk from it, their families said"), (GOLD, "10 lived nearer to another pump")) - 8, "Of these 10, he found a link with Broad Street for 8.")

d = D("back-to-the-spring", "Back to the spring"); y = d.y
for i, (n, s) in enumerate((("The survey", "\u201c3 of the 40 pupils we asked\u201d"), ("The report", "\u201c8% in one school\u201d"), ("The newspaper", "\u201c8% of pupils\u201d"), ("A post", "\u201cThousands of pupils!\u201d"), ("A forward", "\u201cOur children are FINISHED!!!\u201d"))):
    x = 20 + i * 22; d.add(R(x, y, 272, 48, (GOLD, CREAM, PALE, MIST, GREY)[i], 0, NAVY, 1.3)); d.text(x + 12, y + 20, n, 14, 1, NAVY, 240); d.text(x + 12, y + 39, s, 14.5, 0, INK, 254); y += 54
d.arrow(f"M40 {y-12}V{y-206}"); end(d, y + 18, "Climb back, until you reach somebody who counted.")

d = D("nine-and-one", "Nine, and one"); y = d.y + 250; k = 232 / 2000
for i in range(10): v = 80 if i < 9 else 2000; d.add(R(24 + i * 35.6, y - v * k, 28, v * k, STEEL if i < 9 else GOLD, 0, NAVY, 1.1))
hline(d, 12, y, 388, NAVY, 2); m = y - 272 * k; d.add(P(f"M20 {m:g}H340", s=RED, sw=2.4)); d.text(20, m - 28, "The mean, \u20a6272,000: nobody earns this.", 14.5, 1, RED, 290); d.text(326, y - 210, "\u20a62,000,000", 14.5, 1, NAVY, 100, "end")
d.text(20, y + 24, "Nine people: \u20a680,000 each. That is the median.", 14.5, 0, INK, 360); end(d, y + 34)

d = D("the-year-they-chose", "The year they chose"); y = d.y + 220; k = 2.2
for i, (t, v) in enumerate((("2021", 60), ("2022", 82), ("2023", 58), ("2024", 85))): x = 34 + i * 88; d.add(R(x, y - v * k, 64, v * k, GOLD if i == 3 else STEEL, 0, NAVY, 1.3)); d.text(x + 32, y - v * k - 8, f"{v}%", 15, 1, NAVY, 60, "middle"); d.text(x + 32, y + 22, t, 14.5, i == 3, NAVY if i == 3 else INK, 60, "middle")
hline(d, 12, y, 388, NAVY, 2); end(d, key(d, y + 46, (GOLD, "The only year in the school\u2019s advertisement"), (STEEL, "The years that it left out")) - 8, "2024 was also the first year of a selection test.")

d = D("introduce-cite-explain", "Introduce, cite, explain"); y = d.y
y = sheet(d, y, "{h1:The ward engineer inspected the culvert in 2024.} {h2:His report states that it is blocked, and too narrow.} {h3:So the flood does not come from the rain alone. It comes from a pipe that belongs to the council.}", 16)
end(d, notes(d, y + 6, "Introduce: who says so?", "Cite: what does he say?", "Explain: what has it to do with us?", size=14.5) - 6)

d = D("so-what-so-what", "So what? So what?"); y = d.y
y = sheet(d, y, "14 of our 31 public primary schools had no functioning toilet, {h1:almost half.} \u2026 {h2:some girls in Primary 5 and 6 stay at home for several days each month} because there is nowhere private to change. {h3:Their accounts are not a survey,} but they match what education and health organisations have long reported \u2026 {h4:they belong near the top of the list.}", 15)
end(d, notes(d, y + 6, "Interpret: how much is that?", "Connect: what has it to do with school?", "Qualify: how sure are we?", "Extend: what should follow?", size=14.5) - 6)

d = D("two-figures-both-true", "Two figures, and both true"); y = d.y + 6; k = 3.6
for t, v, s, c in (("The centre\u2019s own report", 70, "who earned anything at all in the year", STEEL), ("The university\u2019s study", 45, "of a random sample, who had regular work", GOLD)):
    d.text(20, y + 4, t, 15, 1, NAVY); d.add(R(20, y + 14, 100 * k, 32, WHITE, 0, NAVY, 1.1) + R(20, y + 14, v * k, 32, c, 0, NAVY, 1.1)); d.text(32, y + 36, f"{v}%", 16, 1, NAVY, 60); d.text(20, y + 68, s, 14.5, 0, INK, 360); y += 100
end(d, y - 4, "Gold: the one that is given more weight.")
