"""Lesson pictures for Tone, Voice, Register and Audience. Run: python3 scripts/drawings/tone-voice-register-and-audience.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("tone-voice-register-and-audience")

d = D("same-facts-two-notices", "One rule, two notices"); y = d.y
y = sheet(d, y, "PARENTS WHO HAVE NOT PAID SHOULD NOTE THAT THEIR WARDS WILL BE SENT HOME ON MONDAY. NO EXCUSES WILL BE ENTERTAINED.", 15, head="The first")
y = sheet(d, y, "Second-term fees for your child are still outstanding. Please pay {h:by Friday 14 February,} or {h:speak with the bursar\u2019s office} before then if you need {h:a payment plan. We want every child to stay in class.}", 15, head="The second")
end(d, y, "Both of them mean \u201cpay\u201d. Only one of them would bring in the father who has lost his job.")

d = D("what-stays-and-what-changes", "What stays, and what changes?"); y = d.y + 8; X3 = (100, 194, 288)
for x, s in zip(X3, ("chairman", "group chat", "volunteer")): d.text(x + 46, y + 4, s, 13.5, 1, NAVY, 92, "middle")
y += 16
for h, v in (("Register", ("formal", "informal", "neutral")), ("Tone", ("respectful", "excited", "concerned"))):
    d.text(20, y + 28, h, 14.5, 1, NAVY)
    for x, s, c in zip(X3, v, (STEEL, MIST, CREAM)): d.add(R(x, y, 92, 46, c, 0, NAVY, 1.1)); d.text(x + 46, y + 28, s, 14, 0, NAVY, 92, "middle")
    y += 54
d.text(20, y + 28, "Voice", 14.5, 1, NAVY); d.add(R(100, y, 280, 46, GOLD, 0, NAVY, 1.3)); d.text(240, y + 28, "practical and kind", 16, 1, NAVY, 270, "middle")
end(d, y + 74, "Three readers would describe three different letters, and the same woman.")

d = D("five-clocks", "\u201cCome to the front\u201d"); y = d.y + 4
for i, (h, s) in enumerate((("Frozen", "\u201cLet all persons here present draw near.\u201d"), ("Formal", "\u201cMembers are requested to come forward.\u201d"), ("Consultative", "\u201cCould you come to the front, please?\u201d"), ("Casual", "\u201cCome up here.\u201d"), ("Intimate", "\u201cPsst.\u201d"))):
    x = 20 + i * 18; d.add(R(x, y, 380 - x, 54, GOLD if i in (1, 2) else MIST, 0, NAVY, 1.1)); d.text(x + 12, y + 21, h, 14, 1, NAVY); d.text(x + 12, y + 42, s, 14.5, 0, INK, 366 - x); y += 58
end(d, y + 16, "They all want the same thing. If you use the wrong one, people will think about you, and stay in their seats.")

d = D("who-is-holding-the-page", "Who will hold this page?"); y = d.y + 4
d.add(R(130, y, 140, 38, MIST, 0, NAVY, 1.2)); d.text(200, y + 25, "our report", 15, 1, NAVY, 130, "middle"); d.arrow(f"M200 {y+40}v26"); y += 70
d.add(R(70, y, 260, 58, GOLD, 0, NAVY, 1.4)); d.text(200, y + 25, "the programme manager", 15.5, 1, NAVY, 250, "middle"); d.text(200, y + 45, "must decide by Friday", 14, 0, NAVY, 250, "middle"); y += 60
for x, h, s in ((20, "director", "\u201cHow much?\u201d"), (146, "donor", "\u201cDid it work?\u201d"), (272, "chief", "\u201cIs that us?\u201d")):
    d.arrow(f"M200 {y}L{x+54} {y+36}"); d.add(R(x, y + 40, 108, 62, STEEL, 0, NAVY, 1.1)); d.text(x + 54, y + 65, h, 14.5, 1, NAVY, 104, "middle"); d.text(x + 54, y + 87, s, 13.5, 0, NAVY, 106, "middle")
end(d, y + 130, "You wrote to one of them. Write so that you would not mind if the other three were reading over her shoulder.")

d = D("up-across-and-down", "One broken printer"); y = d.y
for h, s in (("\u2191 Up, to the manager", "{b:May I order a new printer today?} The old one has failed, and a repair would cost more. The price is \u20a685,000."), ("\u2194 Across, to the next office", "{b:Could we print on yours until Friday?} About forty pages a day. I\u2019ll bring the paper."), ("\u2193 Down, to the team", "{b:Please print next door until Friday,} because ours has died. I have asked for a new one.")): y = sheet(d, y, s, 14.5, head=h) - 8
end(d, y + 8, "Up: what you want, and what it costs. Across: something in return. Down: a reason. Everywhere: the point comes first.")

d = D("the-weather-they-are-in", "Five doors, one message"); y = d.y
y = sheet(d, y, "\u201cGreat news! Our prices have a new look!\u201d", 16.5) - 4
for s, r, c in (("Excited", "\u201cOoh, what is it?\u201d", MIST), ("Neutral", "\u201cHave they gone up?\u201d", MIST), ("Sceptical", "\u201cThey have gone up.\u201d", STEEL), ("Anxious", "\u201cI can\u2019t. Not this month.\u201d", CREAM), ("Grieving", "\u201cHow can they write to me like this?\u201d", RED)):
    d.add(R(20, y, 100, 38, c, 0, NAVY, 1.1)); d.text(70, y + 24, s, 14, 1, WHITE if c == RED else NAVY, 96, "middle"); d.text(132, y + 24, r, 14.5, 0, INK, 250); y += 44
end(d, y + 18, "You cannot know who will open the door. You can knock more quietly.")

d = D("four-dials", "Setting the dials"); y = d.y + 14; S = lambda n: 60 + (n - 1) * 70
for s, a, b in (("Formality", 4, 3), ("Warmth", 1, 4), ("Confidence", 1, 4), ("Urgency", 5, 3)):
    d.text(20, y, s, 15, 1, NAVY); hline(d, S(1), y + 26, S(5), NAVY, 1.6)
    for n in range(1, 6): d.add(R(S(n) - .8, y + 20, 1.6, 12, NAVY, 0))
    k = 1 if b > a else -1; d.arrow(f"M{S(a)+k*10:g} {y+26:g}H{S(b)-k*14:g}"); d.add(C(S(a), y + 26, 8, STEEL, NAVY)); d.add(C(S(b), y + 26, 10, GOLD, NAVY)); y += 62
d.text(S(1), y - 6, "low", 13, 0, MUTED, 40, "middle"); d.text(S(5), y - 6, "high", 13, 0, MUTED, 40, "middle")
end(d, key(d, y + 22, (STEEL, "\u201cIt is required that ushers volunteer. Very urgent!!!\u201d"), (GOLD, "\u201cWe need six ushers on Sunday 9 November.\u201d")) + 4, "Turning up the urgency had not worked, because the warmth was off.")

d = D("where-to-put-the-news", "Where should the news go?"); y = d.y + 6
A = (("thanks", MIST), ("the reason", STEEL), ("NO", RED), ("what we can do", CREAM), ("goodwill", MIST)); B = (("NO", RED), ("the reason", STEEL), ("what we can do", CREAM), ("goodwill", MIST))
for x, h, v, w in ((20, "Reason first", A, "When they are hoping, and it will hurt."), (206, "News first", B, "When it is urgent, or they already expect it.")):
    d.text(x, y + 6, h, 15, 1, NAVY)
    for i, (s, c) in enumerate(v): d.add(R(x, y + 16 + i * 40, 174, 36, c, 0, NAVY, 1.1)); d.text(x + 87, y + 39 + i * 40, s, 14.5, c == RED, WHITE if c == RED else NAVY, 166, "middle")
    d.text(x, y + 236, w, 14, 0, INK, 172)
end(d, y + 292, "In both of them, the red part is there only once, and it is one sentence long.")

d = D("what-ok-can-mean", "What does \u201cOK.\u201d mean?"); y = d.y + 4
d.add(R(20, y, 360, 44, MIST, 0, NAVY, 1.1)); d.text(32, y + 28, "She meant: \u201cFine, thank you. I\u2019m on a bus.\u201d", 15, 0, INK, 340); d.arrow(f"M200 {y+46}v22"); y += 72
d.add(R(150, y, 100, 50, GOLD, 0, NAVY, 1.4)); d.text(200, y + 33, "OK.", 21, 1, NAVY, 90, "middle"); y += 52
for i, s in enumerate(("\u201cGood.\u201d", "\u201cShe is cross.\u201d", "\u201cShe hasn\u2019t read it.\u201d", "\u201cWhat did I do?\u201d")): x = 20 + i * 92; d.arrow(f"M{170+i*20} {y}L{x+42} {y+34}"); d.add(R(x, y + 38, 84, 60, RED if i == 3 else STEEL, 0, NAVY, 1.1)); d.text(x + 42, y + (64 if width(s, 13.5, 1) > 80 else 73), s, 13.5, 1, WHITE if i == 3 else NAVY, 80, "middle")
end(d, y + 126, "Four people in the group, and four messages. Six more letters would have made it one: \u201cOK, thanks!\u201d")

d = D("whose-words-are-these", "Whose words are these?"); y = d.y
y = sheet(d, y, "In the contemporary epoch, the youth are confronted with multifarious vicissitudes which necessitate {h:spiritual} fortitude.", 16, head="Borrowed")
y = sheet(d, y, "{h:Every young person I know is fighting something: exam pressure, money, loneliness, temptation. You need strength that does not run out halfway through the week.}", 16, head="His own")
end(d, y, "Try it on your own page. Highlight only what you have said aloud. The white words are on loan.")

d = D("warm-not-gushing", "A ditch on both sides"); y = d.y + 14
for a, b, c in (("cold", "WARM", "gushing"), ("vague", "CLEAR", "childish"), ("timid", "CONFIDENT", "boastful")):
    d.add(R(20, y, 360, 48, MIST, 0, NAVY, 1.1), R(130, y, 140, 48, GOLD, 0, NAVY, 1.3)); d.text(75, y + 30, a, 14.5, 0, MUTED, 100, "middle"); d.text(200, y + 30, b, 15, 1, NAVY, 134, "middle"); d.text(325, y + 30, c, 14.5, 0, MUTED, 100, "middle"); y += 64
end(d, y + 14, "\u201cBe warm\u201d is half of an instruction. \u201cWarm, not gushing\u201d tells the next writer when to stop.")

d = D("three-people-in-one-report", "Three people in one report"); y = d.y + 14
y1, X, Y = line(d, y, [(1, 3), (2, 5), (3, 1)], [(1, "section 1"), (2, "section 2"), (3, "section 3")], 190, (.7, 3.3), (0, 5.5), ((1, "chatty"), (3, "plain"), (5, "stiff")), ROYAL, 66, 372)
line(d, y, [(1, 3), (2, 3.1), (3, 2.9)], [], 190, (.7, 3.3), (0, 5.5), (), OCHRE, 66, 372, 0)
d.text(X(2) + 12, Y(5) + 5, "\u201cwas effected\u201d", 14, 1, ROYAL, 120); d.text(X(3) - 12, Y(1) + 5, "\u201camazing!!!\u201d", 14, 1, ROYAL, 110, "end"); d.text(X(1.2), Y(3) + 24, "after the editor", 14, 1, OCHRE, 130)
end(d, y1 + 6, "Nobody in the team had written badly. They had only never read one another.")

d = D("one-message-three-codes", "One Saturday, three codes"); y = d.y
for h, s in (("To the health office", "The clinic will hold a free immunisation day for children {h:under five} on {h:Saturday 21 June,} from {h:9 a.m. to 3 p.m.}"), ("On a leaflet", "Free vaccines for children {h:under five. Saturday 21 June, 9 a.m. to 3 p.m.} Bring your child\u2019s health card."), ("On the radio", "Mama, free injection for pikin wey {h:never reach five years} dey {h:Saturday, 21 June, from nine o\u2019clock reach three o\u2019clock.}")): y = sheet(d, y, s, 14.5, head=h) - 8
end(d, y + 8, "Gold: the facts. They may change their clothes. They may not change.")

d = D("one-day-five-letters", "One day, five registers"); y = d.y + 8
for s, n, w in (("To the governor", 5, "\u201cWe request the honour\u2026\u201d"), ("To the newspapers", 4, "\u201cSt Peter\u2019s will hold\u2026\u201d"), ("Read aloud in church", 3, "\u201cIt is on Sunday the 9th.\u201d"), ("Card to the helpers", 2, "\u201cYou carried 200 chairs!\u201d"), ("The group chat", 1, "\u201cSunday 9th, 10 a.m. \u201d")):
    d.text(20, y + 5, s, 14.5, 1, NAVY); d.text(380, y + 5, w.replace(" \u201d", "\u201d"), 13.5, 0, INK, 200, "end"); d.add(R(20, y + 13, n * 72, 18, STEEL, 0, NAVY, 1)); y += 50
d.add(R(20, y - 2, 360, 40, GOLD, 0, NAVY, 1.3)); d.text(200, y + 24, "Sunday 9 November, 10 a.m., St Peter\u2019s", 15, 1, NAVY, 350, "middle")
end(d, y + 68, "The longer the bar, the more formal. The gold line is copied from one sheet of facts into all five.")

d = D("from-symptom-to-cure", "It sounds\u2026"); y = d.y
y = table(d, y, ("\u2026so what?", "Because", "The cure"), (("{b:cold}".strip("{}b:"), "there is nobody in it", "put a person in"), ("bossy", "it gives no reasons", "give one"), ("timid", "might, perhaps, sorry", "decide, and say so"), ("gushing", "so, very, amazing!!!", "one exact thank-you"), ("preachy", "nobody asked", "stop a line earlier"), ("pompous", "the words are too big", "use the ones you say")), (20, 112, 254), 14.5)
end(d, y, "Do not rewrite the whole letter. Find the line that it comes from. There are seldom more than two.")
