"""Lesson pictures for Classical Rhetoric. Run: python3 scripts/drawings/classical-rhetoric-the-five-canons.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("classical-rhetoric-the-five-canons")

d = D("nine-hundred-years-in-a-line", "Nine hundred years in a line"); y = d.y + 6; k = .5; Y = lambda t: y + (t + 500) * k
for t in range(-500, 501, 100): d.add(P(f"M92 {Y(t):g}h8", s=GREY, sw=1.2)); (t % 200 == -500 % 200) and d.text(84, Y(t) + 5, f"{-t} BC" if t < 0 else f"AD {t}", 13, 0, MUTED, 80, "end")
d.add(P(f"M100 {Y(-500):g}V{Y(500):g}", s=NAVY, sw=2))
for t, s, dy, c in ((-460, "The first teachers, in Sicily", 0, STEEL), (-330, "Aristotle writes the Rhetoric", 0, GOLD), (-85, "Rhetorica ad Herennium", -10, STEEL), (-55, "Cicero, On the Orator", 6, GOLD), (58, "Paul speaks before Felix", -4, RED), (95, "Quintilian teaches in Rome", 8, GOLD), (426, "Augustine, On Christian Teaching", 0, GOLD)):
    d.add(P(f"M106 {Y(t):g}L124 {Y(t)+dy:g}", s=GREY, sw=1) + C(100, Y(t), 6.5, c, NAVY)); d.text(130, Y(t) + dy + 5, s, 14.5, 1 if c == RED else 0, RED if c == RED else INK, 256)
end(d, Y(500) + 24, "Drawn to scale. Most of the dates are approximate.")

d = D("where-two-hours-go", "Where two hours go"); y = d.y + 4
y = stack(d, y, (("Most of us", "120 minutes", ((5, GOLD), (110, STEEL), (5, NAVY))), ("A trained speaker", "120 minutes", ((50, GOLD), (15, CREAM), (30, STEEL), (25, NAVY)))), 360)
end(d, key(d, y + 2, (GOLD, "Finding what to say"), (CREAM, "Putting it in order"), (STEEL, "Choosing the words"), (NAVY, "Learning it, and saying it aloud")) - 8)

d = D("one-borehole-three-speeches", "One borehole, three speeches"); y = d.y + 4
end(d, table(d, y, ("", "What is said", "The hearers"), (("Looking back", "\u201cWas it drilled as deep as we paid for?\u201d", "are judges"), ("Here and now", "\u201cThank you to the men who carried water to the clinic.\u201d", "are witnesses"), ("Looking ahead", "\u201cShall we mend it, or drill again?\u201d", "will decide")), (20, 122, 290), 14.5) - 6)

d = D("where-the-council-was-stuck", "Where the council was stuck"); y = d.y + 196
for i, (q, a, c) in enumerate((("1 Did it happen?", "Yes: \u20a6340,000 over.", 1), ("2 What was it?", "Overspending, with approval.", 1), ("3 How serious?", "Here they differ.", 2), ("4 What now?", "Not yet!", 0))):
    x = 20 + i * 90; h = 52 + i * 48; d.add(R(x, y - h, 90, h, (WHITE, STEEL, GOLD)[c], 0, NAVY, 1.4)); d.text(x + 45, y - h + 24, str(i + 1), 18, 1, NAVY, 60, "middle")
    if c == 1: d.add(P(f"M{x+32} {y-h+36}l9 9l17 -19", s=NAVY, sw=3))
hline(d, 12, y, 388, NAVY, 2.2); y += 30
for q, a in (("1 Did it happen?", "Yes: \u20a6340,000 over."), ("2 What was it?", "Overspending, with approval."), ("3 How serious was it?", "Here they differ."), ("4 What is to be done?", "Not until 3 is settled.")): d.text(20, y, q, 14.5, 1, NAVY, 176); d.text(192, y, a, 14.5, 0, INK, 196); y += 26 + (18 if width(a, 14.5) > 194 else 0)
end(d, y)

d = D("five-places-to-look", "Five places to look"); y = d.y
d.add(R(20, y, 360, 44, NAVY)); d.text(200, y + 28, "Why should our school recycle?", 16, 1, WHITE, 340, "middle"); y += 58
for n, s, u in (("Definition", "It only means two bins instead of one.", 0), ("Comparison", "Other schools in the city have begun.", 1), ("Relationship", "The smoke makes asthma worse.", 1), ("Circumstance", "A buyer already comes to this street.", 1), ("Testimony", "The nurse has written down every case.", 0)):
    d.add(R(20, y, 360, 48, CREAM if u else WHITE, 0, NAVY, 1.2)); d.text(32, y + 20, n, 14.5, 1, OCHRE if u else NAVY, 200); d.text(32, y + 39, s, 14.5, 0, INK, 340); y += 56
end(d, y + 14, "Shaded: the three that went into the speech.")

d = D("seven-found-four-kept", "Seven found, four kept"); y = d.y + 10
for s, k, w in (("28 of 40 want football", 1, ""), ("What kits and the pitch will cost", 1, ""), ("Fewer come to youth meetings", 1, ""), ("Another parish\u2019s team failed", 2, "It hurts, so say it first."), ("Crime in the whole country", 0, "Too general."), ("A line from a ministry leader", 0, "Not needed."), ("The boy who joined a gang", 0, "It would shame his family.")):
    d.add(R(20, y - 13, 18, 18, (WHITE, STEEL, GOLD)[k], 0, NAVY, 1.2)); d.text(50, y + 2, s, 15, 1 if k else 0, NAVY if k else MUTED, 330)
    if not k: d.add(P(f"M50 {y-3}h{width(s, 15):g}", s=RED, sw=1.6))
    if w: d.text(50, y + 21, w, 14, 0, INK, 330); y += 19
    y += 33
end(d, y - 14)

d = D("eight-minutes-shared-out", "Eight minutes, shared out"); y = d.y; k = 46
for n, v, t, c in (("Introduction", .5, "\u00bd", GOLD), ("Facts", 1, "1", STEEL), ("Division", .5, "\u00bd", CREAM), ("Proof", 3.75, "3\u00be", STEEL), ("Refutation", 1.25, "1\u00bc", CREAM), ("Conclusion", 1, "1", GOLD)):
    d.add(R(20, y, 90, v * k, c, 0, NAVY, 1.2)); d.text(65, y + v * k / 2 + 5.5, t, 15, 1, NAVY, 60, "middle"); d.text(126, y + v * k / 2 + 5, n, 15, 1 if c == GOLD else 0, NAVY if c == GOLD else INK, 250); y += v * k
end(d, y + 22, "Minutes. Gold: learn these by heart.")

d = D("the-levy-in-two-orders", "The levy, in two orders"); y = d.y + 12
for x, t, ss in ((20, "For those who agree", ("Introduction", "Facts", "Division", "Proof", "Refutation", "The vote")), (206, "For the landlords", ("Introduction", "Refutation", "Facts", "Proof", "A three-month trial"))):
    d.text(x, y, t, 14.5, 1, NAVY, 176); q = y + 12
    for s in ss: f = s == "Refutation"; d.add(R(x, q, 174, 40, GOLD if f else PALE, 0, NAVY, 1.2)); d.text(x + 87, q + 25, s, 14.5, f, NAVY if f else INK, 166, "middle"); q += 46
d.arrow(f"M194 {y+12+4*46+20}C201 {y+190} 200 {y+90} 204 {y+80}"); end(d, y + 310, "\u201cWe already pay rates!\u201d is answered fifth, or second.")

d = D("an-old-pattern-in-a-new-letter", "An old pattern in a new letter"); y = d.y
y = sheet(d, y, "{h1:I have bought from you since 2019,} and would like to go on doing so. {h2:The pump that I bought on 3 May stopped on 9 June.} We both agree that it is broken. {h3:We differ about who should pay.} {h4:Your guarantee says twelve months,} and I enclose the receipt. You say that our voltage was too high. {h5:We use a stabiliser, and your own man fitted it.} {h6:Please replace the pump by 30 June.}", 15)
end(d, notes(d, y + 6, "Introduction: goodwill", "Facts", "Division: the point at issue", "Proof", "Refutation", "Conclusion: what I ask", size=14.5) - 6)

d = D("what-the-memo-lost", "What the memo lost"); y = d.y
y = sheet(d, y, "{x:Further to the aforementioned paradigm shift in our operational modalities, all and sundry are hereby enjoined to henceforth ensure the timely submission of there} {b:Please send your} monthly {b:report} {x:reports latest} by the 5th, {x:failing which appropriate sanctions shall be meted out accordingly.} {b:so that our funder has them by the 10th.}", 15)
end(d, y + 6, "Red: cut. Bold: what the reader needed.")

d = D("the-line-of-a-speech", "The line of a speech"); y = d.y + 10
q, X, Y = line(d, y, ((0, 1), (.6, 1.1), (1.2, 2), (1.9, 1.9), (2.4, 1.05), (4, 1), (5.4, 1.1), (6.2, 2), (6.9, 3), (7.4, 2.9), (8, 1.2)), [(i, str(i)) for i in range(0, 9, 2)], 210, (0, 8.2), (.6, 3.3), ((1, "plain"), (2, "middle"), (3, "grand")), x0=66)
for x, v, s, a in ((1.4, 2.12, "the story", "middle"), (3.9, .72, "the proof", "middle"), (6.35, 3, "the appeal", "end")): d.text(X(x), Y(v) - 4, s, 14, 1, OCHRE, 120, a)
d.text(214, q - 6, "minutes", 13, 0, MUTED, 60, "middle"); end(d, q + 14)

d = D("mrs-eze-in-red-ink", "Mrs Eze, in red ink"); y = d.y
y = sheet(d, y, "Mrs Eze, {x:who was the} headmistress {x:of this school for a period of time spanning about} {h1:twenty-two years,} {x:was a person who was always very very committed to the education of the students that were under her care, and she} was {x:also} {h2:loved} {x:by all and sundry.}", 15.5)
end(d, notes(d, y + 6, "Start here: \u201cFor twenty-two years, Mrs Eze led this school.\u201d", "Say why: \u201cShe knew every pupil\u2019s name.\u201d", size=14.5) - 6)

d = D("a-walk-through-the-church", "A walk through the church"); y = d.y
d.add(R(20, y, 360, 300, PALE, 0, NAVY, 2) + R(20, y + 236, 6, 40, WHITE))
d.add(R(92, y + 56, 196, 188, WHITE, 0, NAVY, 2.4) + R(170, y + 240, 40, 8, WHITE)); d.add(R(302, y + 150, 66, 78, WHITE, 0, NAVY, 2) + R(298, y + 176, 8, 26, WHITE))
for i in range(4):
    for x in (108, 212): d.add(R(x, y + 128 + i * 24, 60, 9, STEEL, 0, NAVY, .9))
d.add(R(150, y + 66, 80, 16, CREAM, 0, NAVY, 1.2))
d.arrow(f"M44 {y+262}H190V{y+184}", 1); d.arrow(f"M190 {y+166}C190 {y+112} 262 {y+112} 282 {y+112}V{y+112}", 1) if 0 else None
d.add(P(f"M190 {y+184}V{y+112}H295V{y+189}H322", s=ROYAL, sw=2, x='stroke-dasharray="5 4"') if False else ""); d.arrow(f"M196 {y+158}C214 {y+262} 296 {y+290} 326 {y+206}", 1); d.arrow(f"M330 {y+176}C318 {y+90} 262 {y+94} 214 {y+94}", 1)
for x, yy, n in ((38, y + 262, 1), (190, y + 250, 2), (190, y + 168, 3), (334, y + 192, 4), (190, y + 98, 5)): d.dot(x, yy, n, 12)
d.text(335, y + 246, "office", 13, 0, MUTED, 70, "middle"); y += 330
for n, a, s in ((1, "The gate", "growth: new people coming in"), (2, "The door", "outreach: we go out"), (3, "The hall", "camp: tents between the pews"), (4, "The desk", "money: the treasurer, asleep"), (5, "The altar", "next year")): d.text(20, y, str(n), 14.5, 1, OCHRE, 20); d.text(42, y, a, 14.5, 1, NAVY, 90); d.text(124, y, s, 14.5, 0, INK, 262); y += 25
end(d, y)

d = D("where-to-stop-and-breathe", "Where to stop, and breathe"); y = d.y
y = sheet(d, y, "We all want the channel cleared, {b:|} and we all know what it costs. {b:|} We differ about {h1:one thing only.} {b:|} {h2:Who should pay?} {b:||} {h3:I say that we should.}", 17, 1.8)
end(d, notes(d, y + 6, "Slow down.", "Look at them. Count to three.", "Quietly. They are leaning forward now.", size=14.5) - 6)

d = D("one-notice-two-walls", "One notice, two walls"); y = d.y
d.add(R(20, y, 172, 236, WHITE, 0, NAVY, 1.4)); d.text(106, y + 22, "NOTICE", 13, 1, INK, 150, "middle")
for i in range(17): w = (148, 144, 148, 140, 96)[i % 5]; d.add(R(32, y + 36 + i * 11.4, w, 4.6, GREY))
d.add(R(208, y, 172, 236, WHITE, 0, NAVY, 1.4) + R(208, y, 172, 92, NAVY)); d.text(294, y + 26, "Free immunisation for children under 5", 17, 1, WHITE, 156, "middle")
d.text(294, y + 120, "Tuesday, Thursday", 15.5, 1, NAVY, 160, "middle"); d.text(294, y + 144, "9 a.m. to 1 p.m.", 15.5, 1, NAVY, 160, "middle"); d.text(294, y + 170, "Behind the post office", 14, 0, INK, 160, "middle"); hline(d, 224, y + 186, 364, GREY); d.text(294, y + 208, "The same, in Yoruba", 14, 0, MUTED, 150, "middle")
d.add(C(118, y + 36 + 9 * 11.4 + 2, 15, "none", RED)); end(d, y + 262, "Ringed: the day of the clinic, on the left-hand notice.")
