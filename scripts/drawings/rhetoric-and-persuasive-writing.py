"""Lesson pictures for Persuasive Writing and Rhetoric. Run: python3 scripts/drawings/rhetoric-and-persuasive-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("rhetoric-and-persuasive-writing")

d = D("six-stations", "Where is your reader standing?"); y = d.y + 40; xs = [40 + i * 64 for i in range(6)]
hline(d, 20, y, 380, NAVY, 2.4)
for i, x in enumerate(xs): d.add(C(x, y, 13, GOLD if i == 4 else WHITE, NAVY)); d.text(x, y + 5, str(i + 1), 15, 1, NAVY, 20, "middle")
d.arrow(f"M{xs[4]} {y-18}C{xs[4]+16} {y-40} {xs[5]-16} {y-40} {xs[5]} {y-18}"); y += 44
for i, (a, b) in enumerate((("Unaware", "tell him"), ("Indifferent", "show why it matters to him"), ("Opposed", "begin with what you share"), ("Undecided", "tip the balance with evidence"), ("Agrees, but idle", "one easy step, with a date"), ("Acting", "thank him"))): d.text(20, y, str(i + 1), 15, 1, OCHRE, 20); d.text(42, y, a, 15, 1, NAVY, 130); d.text(180, y, b, 14.5, 0, INK, 210); y += 26
end(d, y + 4, "Gold: the mothers on the estate. The leaflet needs to move them one step, not five.")

d = D("the-wrong-key", "Which flyer opened the door?"); y = d.y + 4
end(d, table(d, y, ("Held back by", "First flyer", "Second flyer"), (("Brothers and sisters to look after", "{r:nothing}", "Home by one o\u2019clock; a cr\u00e8che"), ("\u201cWill it bring in money?\u201d", "{r:nothing}", "Last year\u2019s 24 now sew for customers"), ("\u201cWho are these people?\u201d", "{r:nothing}", "Parents welcome, first Monday")), (20, 158, 252), 14.5), "The first flyer said, \u201cEmpower yourself!\u201d Nobody had been held back by that.")

d = D("the-same-lever", "The same lever, two hands"); y = d.y + 4
end(d, table(d, y, ("Pattern", "Honest", "Dishonest"), (("{b:Social proof}", "\u201cOver 200 have registered.\u201d They have.", "{x:\u201cThousands!\u201d} It was twelve."), ("{b:Scarcity}", "\u201cThe hall holds 150.\u201d", "{x:\u201cOnly 5 left!\u201d} There are 100."), ("{b:Authority}", "A doctor, on medicine", "{x:An actor} in a white coat"), ("{b:Returning a favour}", "\u201cHere is what your gift did.\u201d", "{x:\u201cFree gift!\u201d} So that you will feel you owe.")), (20, 124, 254), 14.5))

d = D("the-readers-half", "The reader\u2019s half of the letter"); y = d.y + 12
for i, (a, b) in enumerate((("She was carried for forty minutes on a motorcycle.", "What happened?"), ("The road has not been graded since 2015.", "That is bad."), ("A grader for two weeks. \u20a69.5m. Three signatories.", "That might work."), ("Taxis again, by the next rains.", "I can see it."), ("Give by 30 September.", "I will.")), 1):
    d.add(R(20, y, 212, 54, STEEL if i < 5 else GOLD, 0, NAVY, 1.3)); ls = d.lines(a, 14.5, 0, 190); d.text(30, y + 32 - (len(ls) - 1) * 9.5, a, 14.5, 0, INK, 190)
    d.add(P(f"M240 {y+27}L252 {y+17}V{y+8}H384V{y+46}H252V{y+37}z", WHITE, NAVY, 1.2)); d.text(318, y + 32, b, 14.5, 1, NAVY, 128, "middle"); y += 64
end(d, y + 10, "Attention, need, satisfaction, visualisation, action.")

d = D("mend-it-or-wait", "Mend it, or wait?"); y = d.y + 6
z, X, Y = line(d, y, [(0, 0), (12, 0), (15, .9), (18, 2.4), (24, 4.5)], ((0, "now"), (12, "one year"), (23.2, "two years")), 210, (0, 24), (0, 5), ((1, "\u20a61m"), (2, "\u20a62m"), (3, "\u20a63m"), (4, "\u20a64m")), RED, 60, 366)
d.add(P(f"M{X(0)} {Y(0)}L{X(.6)} {Y(1.8)}H{X(24)}", s=GOLD, sw=3.4)); d.text(X(2), Y(1.8) - 10, "mend it this dry season", 14.5, 1, OCHRE, 190); d.text(X(11), Y(3.9), "wait", 15, 1, RED, 60)
end(d, z - 4, "Money spent on one roof. Waiting looked free for a whole year.")

d = D("when-to-ask", "When do you ask?"); y = d.y + 8; b = y + 210
pts = [(44, b - 26), (118, b - 62), (192, b - 100), (266, b - 138), (340, b - 178)]
d.add(P("M" + "L".join(f"{a} {q}" for a, q in pts), s=NAVY, sw=3)); d.add(f'<path d="M44 {b-26}L118 {b-8}" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>'); hline(d, 20, b, 380, NAVY, 1.6); d.text(126, b - 8, "asked first: the door closes", 14, 0, RED, 220); d.text(20, y + 8, "willingness to listen", 13.5, 0, MUTED, 170)
for i, (a, q) in enumerate(pts, 1): d.add(C(a, q, 13, GOLD if i == 5 else WHITE, NAVY)); d.text(a, q + 5, str(i), 15, 1, NAVY, 20, "middle")
y = b + 30
for i, s in enumerate(("What we share: the hall must stay sound.", "Where you are right: the damage last year.", "No amplifiers. Two adults lock up.", "A deposit of \u20a650,000.", "May we try it for one month?"), 1): d.text(20, y, str(i), 15, 1, OCHRE, 20); d.text(42, y, s, 14.5, i == 5, NAVY if i == 5 else INK, 340); y += 25
end(d, y)

d = D("one-laboratory-three-frames", "One laboratory, three frames"); y = d.y + 4
d.add(R(70, y, 260, 40, NAVY)); d.text(200, y + 26, "\u20a625,000 a family", 16, 1, WHITE, 240, "middle"); a = y + 40; y += 78
for x, t, s, h in ((74, "Cost", "\u201cParents are required to pay.\u201d", "a bill"), (200, "Loss", "\u201cThey must travel to another school.\u201d", "a danger"), (326, "Gain", "\u201cOur children will have their own.\u201d", "a future")):
    d.arrow(f"M{200+(x-200)*.7:g} {a+2}L{x} {y-3}"); d.add(R(x - 58, y, 116, 122, PALE, 0, NAVY, 1.4)); d.text(x, y + 26, t, 15.5, 1, OCHRE, 100, "middle"); d.text(x, y + 52, s, 14, 0, INK, 104, "middle"); d.text(x, y + 146, "hears", 13.5, 0, MUTED, 90, "middle"); d.text(x, y + 166, h, 15.5, 1, NAVY, 100, "middle")
end(d, y + 194, "All three are true. A fair letter gives the cost as well.")

d = D("torch-to-light", "From a torch to the light"); y = d.y
y = sheet(d, y, "{h1:Every week, a baby is born in our clinic by the light of a torch.} The clinic has {h2:no generator, no reliable drug supply and only two nurses.} {h3:We are not asking for a hospital.} We are asking for {h4:a generator, a drug fund and a third nurse.} With your help, the next baby born here will be {h5:born in the light.}", 15)
end(d, notes(d, y + 6, "Something you can see", "The need, in threes", "Contrast: what it is not", "The request, in threes", "The end answers the beginning", size=14.5) - 6)

d = D("a-number-you-can-hold", "A number you can hold"); y = d.y + 6
d.text(20, y + 4, "\u20a61.2 million", 16, 1, NAVY); d.add(R(20, y + 14, 360, 30, GREY, 0, NAVY, 1.2)); y += 72
d.text(20, y, "Shared by 364 families", 15, 1, NAVY); y += 10
for i in range(364): d.add(R(20 + i % 40 * 9, y + i // 40 * 9, 7.4, 7.4, GOLD if i == 0 else STEEL))
y += 10 * 9 + 22; d.add(R(20, y, 112, 112, GOLD, 0, NAVY, 1.5)); d.text(76, y + 62, "\u20a63,300", 19, 1, NAVY, 100, "middle"); d.text(150, y + 40, "for each family.", 15.5, 1, NAVY, 230); d.text(150, y + 66, "This is the one that a reader can pick up and look at.", 14.5, 0, INK, 230); end(d, y + 128)

d = D("the-laptop-letter", "Where does the request stand?"); y = d.y
parts = ((1, 44, "Who we are, and what we have done", STEEL), (2, 50, "120 have applied. There are 50 places.", STEEL), (3, 56, "Ten laptops, and internet: \u20a63.6m", GOLD), (4, 44, "What your company will receive", STEEL), (5, 36, "Audited accounts, attached", STEEL), (6, 36, "May I call you next week?", CREAM))
d.add(R(20, y, 360, sum(p[1] + 8 for p in parts) + 58, WHITE, 0, NAVY, 1.6)); d.text(36, y + 28, "Dear Mrs Okafor,", 15, 0, INK); y += 44
for n, h, s, c in parts: d.add(R(36, y, 328, h, c, 0, NAVY, 1)); d.text(50, y + h / 2 + 5, str(n), 15, 1, OCHRE if c != GOLD else NAVY, 20); d.text(74, y + h / 2 + 5, s, 14.5, c == GOLD, NAVY if c == GOLD else INK, 288); y += h + 8
end(d, y + 40, "Gold: an amount, and what it will buy. She can find it in five seconds.")

d = D("six-parts-in-a-hundred-words", "Six jobs in 120 words"); y = d.y
y = sheet(d, y, "The Council {h1:respectfully opposes} the proposal \u2026 We recognise the council\u2019s aim of {h2:easing Saturday traffic} \u2026 {h3:about a third of the traders} \u2026 would have to choose between trade and worship \u2026 {h4:Friday afternoon would ease Saturday traffic without this cost.} We ask the council {h5:to consult} \u2026 and {h6:we would welcome the opportunity to meet.}", 15)
end(d, notes(d, y + 6, "The position", "Their aim, granted", "The reason", "Another way", "The request", "The door, left open", size=14.5) - 6)

d = D("four-weeks-one-message", "Four weeks, one sentence"); y = d.y + 8
for i in range(4): d.text(142 + i * 68, y + 4, f"Week {i+1}", 14, 1, NAVY, 64, "middle")
y += 16; x0 = 108
for s, a, w, c in (("One line", 0, 4, GOLD), ("Pulpit, flyers", 0, 1, STEEL), ("WhatsApp", 1, 1, STEEL), ("Posters", 2, 1, STEEL), ("Reminders", 2.7, .22, NAVY), ("", 3.7, .22, NAVY)):
    if not s: y -= 44
    d.text(20, y + 24, s, 14, s == "One line", NAVY if s == "One line" else INK, 90) if s else None; d.add(R(x0 + a * 68, y + 4, w * 68, 32, c, 0, NAVY, 1.2))
    if w == 4: d.text(x0 + 136, y + 25, "\u201cKnow your numbers.\u201d", 15, 1, NAVY, 250, "middle")
    if s or 1: hline(d, 20, y + 42, 380, "#d5dbe2", .9)
    y += 44
end(d, y + 14, "The screening is on two Saturdays. A reminder goes out the day before each.")
