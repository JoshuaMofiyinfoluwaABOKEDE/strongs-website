"""Lesson pictures for Persuasive Speeches. Run: python3 scripts/drawings/persuasive-speeches.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("persuasive-speeches")

d = D("how-far-to-move-them", "How far will you move them?"); y = d.y + 26
for t, a, b, s in (("Reinforce", 286, 326, "from \u201cI agree\u201d to \u201cI agree, and gladly\u201d"), ("Change", 96, 206, "from \u201cno\u201d to \u201cI will think about it\u201d"), ("Actuate", 296, 366, "from \u201cI agree\u201d to \u201cI have signed\u201d")):
    d.text(20, y, t, 15.5, 1, NAVY); hline(d, 20, y + 34, 380, NAVY, 1.6)
    for x in (20, 200, 380): d.add(P(f"M{x} {y+28}v12", s=NAVY, sw=1.6))
    d.add(P(f"M{a} {y+34}H{b-4}", s=GOLD, sw=9) + C(a, y + 34, 7, WHITE, NAVY)); d.arrow(f"M{b-10} {y+34}H{b+8}"); d.text(20, y + 60, s, 14, 0, INK); y += 96
d.text(20, y - 8, "against", 13.5, 0, MUTED); d.text(200, y - 8, "no view", 13.5, 0, MUTED, 90, "middle"); d.text(380, y - 8, "doing it", 13.5, 0, MUTED, 90, "end"); end(d, y + 14)

d = D("three-zones", "Where will your request land?"); y = d.y + 10
for x, w, c, s in ((20, 110, GOLD, "would accept"), (130, 120, MIST, "no firm view"), (250, 130, "#e3c4c4", "would reject")): d.add(R(x, y, w, 50, c, 0, NAVY, 1.4)); d.text(x + w / 2, y + 30, s, 14.5, 1, NAVY, w - 6, "middle")
y += 50
for x, s, w in ((75, "\u201cThe old store, for three months\u201d", 116), (190, "\u201cA room next year\u201d", 100), (315, "\u201cAll the money tonight\u201d", 116)): d.arrow(f"M{x} {y+58}V{y+6}"); d.text(x, y + 78, s, 14, 0, INK, w, "middle")
d.add(P(f"M326 {y+8}q22 16 34 40", s=RED, sw=2.2) + P(f"M352 {y+44}l9 6l2 -11", s=RED, sw=2.2)); end(d, y + 146, "A request that lands in the last zone comes back, and the door is harder to open next time.")

d = D("trust-over-one-evening", "Trust, minute by minute"); y = d.y + 6
z, X, Y = line(d, y, [(0, 1.6), (1, 3.4), (2, 5), (3, 4.2), (4, 7)], (), 190, (0, 5), (0, 8), (), x0=30, x1=380)
d.add(P(f"M{X(4)} {Y(7)}H380", s=GREY, sw=2)); [d.text(X(i) + (12 if i in (0, 4) else 0), Y(v) + (22 if i in (0, 3) else -14), str(n), 15, 1, OCHRE, 20, "middle") for n, (i, v) in enumerate(((0, 1.6), (1, 3.4), (2, 5), (3, 4.2), (4, 7)), 1)]
d.text(36, y + 12, "trust", 14, 0, MUTED); q = z - 14
for n, s in enumerate(("A stranger stands up.", "\u201cMy mother sold provisions near the mosque.\u201d", "\u201cEight years a nurse.\u201d", "She says the word \u201cvaccines\u201d.", "\u201cIncluding the ones I cannot fully answer.\u201d"), 1): d.text(20, q, str(n), 15, 1, OCHRE, 20); q = d.text(42, q, s, 14.5, 0, INK, 338) + 5
end(d, q, "Grey: where she will begin next time.")

d = D("eight-minutes-two-ways", "Eight minutes, two ways"); y = d.y + 8
end(d, key(d, stack(d, y, (("The first speaker", "8 minutes", ((1, CREAM), (6, GREY), (.5, GOLD), (.5, WHITE))), ("The second speaker", "8 minutes", ((1, CREAM), (2.5, GREY), (3.5, GOLD), (1, WHITE)))), h=44), (CREAM, "opening"), (GREY, "the problem"), (GOLD, "the solution"), (WHITE, "the call to act")), "After which one would you know what to do?")

d = D("five-steps-one-hall", "Five questions, five answers"); y = d.y + 4
end(d, table(d, y, ("They ask", "You say"), (("Why look up?", "Six students were reading under a petrol station\u2019s lights."), ("What is wrong?", "They have no light at home."), ("What can be done?", "Open this hall, 6 to 9, Monday to Thursday."), ("What would it be like?", "Rows of students. Heads bent. A teacher at the back."), ("What do I do?", "{b:Write your name on the list today.}")), (20, 158), 15), "Attention, need, satisfaction, visualisation, action.")

d = D("three-tests-three-plans", "Three plans, three tests"); y = d.y + 4
end(d, table(d, y, ("", "Safe?", "Learning?", "Reach us?"), (("A total ban", "yes", "yes", "{r:no}"), ("No rule at all", "{r:no}", "{r:no}", "yes"), ("{b:Hand in at the gate; a phone in the office}", "{b:yes}", "{b:yes}", "{b:yes}")), (20, 160, 218, 304), 15), "The parents chose the tests before they heard the plans.")

d = D("the-story-in-six-parts", "One story, six parts"); y = d.y
y = sheet(d, y, "{h1:A young mother named Blessing} went into labour {h2:at night in our village.} \u2026 {h3:The health centre had no light.} The midwife delivered her baby {h4:by the glow of a phone torch held by Blessing\u2019s sister.} {h5:Mother and baby survived.} \u2026 {h6:That is why I am asking this association tonight.}", 15)
end(d, notes(d, y + 6, "A person", "A place and a time", "The turning point", "One detail that we can see", "What happened", "The link to the request", size=14.5) - 6)

d = D("danger-and-a-way-out", "Danger, and a way out"); y = d.y + 8
d.text(238, y + 4, "Can I do something about it?", 14.5, 1, NAVY, 290, "middle"); d.text(170, y + 28, "No", 15, 1, OCHRE, 60, "middle"); d.text(312, y + 28, "Yes", 15, 1, OCHRE, 60, "middle"); y += 38
for i, (a, b) in enumerate((("They deny it, or switch off.", "They act."), ("Nothing happens.", "Perhaps later."))):
    for j, s in enumerate((a, b)): f = (RED, GOLD, WHITE, STEEL)[i * 2 + j]; d.add(R(100 + j * 142, y + i * 104, 138, 100, f, 0, NAVY, 1.4)); d.text(169 + j * 142, y + i * 104 + 46, s, 15, 1, WHITE if f == RED else NAVY, 120, "middle")
d.text(20, y + 22, "Am I in", 14, 1, NAVY, 76); d.text(20, y + 40, "danger?", 14, 1, NAVY, 76); d.text(20, y + 68, "Yes", 15, 1, OCHRE, 60); d.text(20, y + 158, "Hardly", 15, 1, OCHRE, 70); end(d, y + 230, "Never describe the danger and stop there.")

d = D("breaths-in-a-sentence", "Where can you breathe?"); y = d.y + 8; k = 8.2
d.text(20, y, "Written to be read: one sentence", 15, 1, NAVY); d.add(R(20, y + 12, 360, 24, GREY, 0, NAVY, 1.1)); d.text(32, y + 29, "40 words", 14.5, 1, WHITE); y += 68
d.text(20, y, "Written to be heard", 15, 1, NAVY); y += 12
for n, s in ((6, "Our health centre has no light."), (6, "Mothers give birth in the dark."), (5, "Midwives work by phone torches."), (4, "We can change that."), (2, "Solar lights."), (2, "This year."), (7, "Before another mother labours in the dark."), (3, "Light the centre.")): d.add(R(20, y, n * 9, 20, GOLD if s[:5] == "Light" else STEEL, 0, NAVY, 1.1)); d.text(92, y + 15.5, s, 14.5, s[:5] == "Light", NAVY if s[:5] == "Light" else INK, 296); y += 27
end(d, y + 10)

d = D("the-shape-of-a-voice", "Flat, and spoken to someone"); y = d.y + 16
d.text(20, y, "Read from the page", 15, 1, NAVY); d.add(P(f"M20 {y+50}H380", s=GREY, sw=3)); y += 92
d.text(20, y, "Spoken to a person", 15, 1, NAVY); b = y + 84
d.add(P(f"M20 {b}C46 {b-8} 58 {b-52} 84 {b-50}C116 {b-46} 128 {b+4} 176 {b+12}", s=NAVY, sw=3) + P(f"M236 {b-6}C262 {b-14} 268 {b-58} 304 {b-56}C334 {b-54} 350 {b-24} 380 {b-16}", s=NAVY, sw=3) + R(184, b - 40, 44, 66, CREAM)); d.text(206, b - 4, "wait", 14, 1, OCHRE, 44, "middle")
d.text(82, b - 62, "birth", 14, 1, OCHRE, 60, "middle"); d.text(166, b + 32, "dark", 14, 1, OCHRE, 60, "middle"); d.text(302, b - 68, "change", 14, 1, OCHRE, 70, "middle")
d.text(20, b + 58, "Mothers give birth in the dark. [wait] We can change that.", 13.6, 0, INK, 372); end(d, b + 84, "Up for a stressed word, down and slower for a hard one.")

d = D("one-in-four", "One in four"); y = d.y + 150
for i in range(4): person(d, 74 + i * 84, y, GOLD if i == 2 else STEEL, 1.9)
hline(d, 20, y + 2, 380, NAVY, 1.6); y += 34
d.text(20, y, "On paper:", 14.5, 0, MUTED, 100); d.text(110, y, "24.73% of 1,217 people", 15, 0, INK, 270); d.text(20, y + 28, "Aloud:", 14.5, 0, MUTED, 100); d.text(110, y + 28, "\u201cOne in four of us.\u201d", 17, 1, NAVY, 270); end(d, y + 38)

d = D("under-the-question", "What is under the question?"); y = d.y + 4
d.add(R(20, y, 360, 56, "#e3c4c4", 0, NAVY, 1.4)); d.text(200, y + 24, "\u201cWhy should we trust you", 15, 1, NAVY, 340, "middle"); d.text(200, y + 44, "with our money?\u201d", 15, 1, NAVY, 340, "middle"); y += 56; hline(d, 8, y, 392, ROYAL, 2.8)
d.text(110, y + 26, "What he is afraid of", 14.5, 1, OCHRE, 170, "middle"); d.text(292, y + 26, "What you can say", 14.5, 1, OCHRE, 170, "middle"); y += 40
for a, b in (("The last committee took the levy.", "\u201cYou are right to be careful.\u201d"), ("Who will hold it?", "\u201cTwo signatures, one from the elders.\u201d"), ("Who will tell us?", "\u201cAccounts on the board each month.\u201d")): d.add(R(20, y, 172, 56, WHITE, 0, NAVY, 1.2) + R(208, y, 172, 56, CREAM, 0, NAVY, 1.2) + P(f"M192 {y+28}H208", s=NAVY, sw=1.6)); [d.text(x + 86, y + 33 - (len(d.lines(s, 14.5, 0, 156)) - 1) * 9.5, s, 14.5, 0, INK, 156, "middle") for x, s in ((20, a), (208, b))]; y += 62
end(d, y + 14, "Answer the lower part, and the anger has less to stand on.")

d = D("three-minutes-at-the-council", "Three minutes at the council"); y = d.y + 14; k = 2
for a, b, c in ((0, 20, CREAM), (20, 35, GOLD), (35, 80, STEEL), (80, 130, STEEL), (130, 160, MIST), (160, 180, GOLD)): d.add(R(20 + a * k, y, (b - a) * k, 44, c, 0, NAVY, 1.3)); d.text(20 + (a + b) * k / 2, y + 28, str([0, 20, 35, 80, 130, 160].index(a) + 1), 15, 1, NAVY, 30, "middle")
y += 76
for n, t, s in ((1, "0:00", "Thanks. Who we are."), (2, "0:20", "The request."), (3, "0:35", "The problem: six of ten rooms leak."), (4, "1:20", "The repair, and what it costs."), (5, "2:10", "The council\u2019s worry, answered."), (6, "2:40", "The request again, as a question.")): d.text(20, y, str(n), 15, 1, OCHRE, 20); d.text(42, y, t, 14.5, 0, MUTED, 50); d.text(92, y, s, 14.5, n in (2, 6), NAVY if n in (2, 6) else INK, 290); y += 26
end(d, y)

d = D("the-gap-you-can-see", "The gap you can see"); y = d.y + 4
for i in range(10): f = i >= 4; d.add(R(40, y + i * 30, 130, 30, GOLD if f else WHITE, 0, NAVY, 1.2)); d.text(105, y + i * 30 + 20, "one student", 14, 0, NAVY if f else MUTED, 120, "middle")
hline(d, 28, y, 200, NAVY, 2); d.text(208, y + 8, "The goal: \u20a6600,000", 15.5, 1, NAVY, 180); d.text(208, y + 30, "ten students at \u20a660,000", 14, 0, INK, 180); hline(d, 28, y + 120, 200, RED, 2); d.text(208, y + 126, "We are here: \u20a6360,000", 15.5, 1, RED, 184); d.text(208, y + 210, "\u201cFour more families, or many small gifts.\u201d", 15, 0, INK, 170); end(d, y + 316)

d = D("who-is-left-out", "The first draft and the second"); y = d.y
y = sheet(d, y, "\u201cThese {r:greedy} administrators {r:from the other side of the state} don\u2019t care about our people. {r:They want to keep our children poor.}\u201d", 15, head="First draft")
y = sheet(d, y - 8, "\u201cThe increase would add {h1:forty thousand naira a year.} \u2026 The administration says {h2:it needs funds for laboratories.} That need may be real. \u2026 We ask it to {h3:phase any increase over three years.} \u2026 We will make that case peacefully, {h4:at the council meeting on Thursday.}\u201d", 15, head="Second draft")
end(d, notes(d, y, "A fact", "The other side, in its own words", "A request", "Somewhere peaceful for the anger to go", size=14.5) - 6)
