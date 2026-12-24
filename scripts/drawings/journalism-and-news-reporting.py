"""Lesson pictures for Journalism and News Reporting. Run: python3 scripts/drawings/journalism-and-news-reporting.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("journalism-and-news-reporting")

d = D("three-hours-behind", "Three hours behind"); y = d.y + 8
xs = [(i, str(i)) for i in (6, 7, 8, 9, 10, 11, 12)]; yl = ((3000, "3,000"), (6000, "6,000"), (9000, "9,000"))
z, X, Y = line(d, y, [(6, 40), (7, 400), (8, 1500), (9, 3400), (10, 5600), (11, 7600), (12, 9000)], xs, yr=(0, 9400), ylab=yl, h=230, c=RED, x0=58)
line(d, y, [(9, 0), (10, 250), (11, 700), (12, 1200)], [], xr=(6, 12), yr=(0, 9400), axes=0, h=230, x0=58)
d.text(X(9.6), Y(6900), "\u201cDozens dead\u201d", 14.5, 1, RED, 150, "end"); d.text(X(12), Y(1900), "Two cars damaged", 13.5, 1, ROYAL, 170, "end"); d.text(X(12), Y(1900) + 0, "", 1)
d.text(X(9), Y(0) - 10, "", 1); d.text(215, z - 4, "hour of the morning", 13, 0, MUTED, 160, "middle"); end(d, z + 14, "People who had received each message. The lower line is the checked report: two cars damaged, nobody dead.")

d = D("which-story-leads", "Which story leads?"); y = d.y + 6; N = ("Impact", "Timeliness", "Proximity", "Prominence", "Conflict", "Human interest", "Novelty", "Usefulness")
for j, s in enumerate(("Water", "Incubator", "Speech")): d.text(178 + j * 78, y + 4, s, 13.5, 1, NAVY, 90, "middle")
y += 14
for i, n in enumerate(N):
    d.text(20, y + 21, n, 14, 0, INK, 120)
    for j, on in enumerate(((0, 1, 2, 7), (5, 6), (3,))): d.add(R(142 + j * 78, y + 3, 72, 27, GOLD if i in on else WHITE, 0, NAVY, 1))
    y += 33
for j, n in enumerate((4, 2, 1)): d.text(178 + j * 78, y + 22, str(n), 18, 1, NAVY, 60, "middle")
d.save(y + 28)

d = D("one-promise", "One promise, four visits"); y = d.y + 10
for i, (m, a, b, c) in enumerate((("January", "\u201cA clinic will open in June.\u201d", "The council says so.", STEEL), ("March", "She photographs a foundation.", "One wall, no roof.", STEEL), ("June", "She goes on the promised day.", "The door is locked.", GOLD), ("August", "The drugs were never ordered.", "A letter shows it.", STEEL), ("September", "The clinic opens.", "", NAVY))):
    if i < 4: d.add(P(f"M112 {y:g}v66", s=NAVY, sw=1.6))
    d.add(C(112, y, 8, c, NAVY)); d.text(96, y + 5, m, 14, 1, NAVY, 90, "end"); d.text(132, y + 5, a, 14.5, 1 if c != STEEL else 0, NAVY if c != STEEL else INK, 250)
    if b: d.text(132, y + 24, b, 14, 0, MUTED, 250)
    y += 66
d.save(y - 50)

d = D("who-is-talking", "Who is talking?"); y = d.y
y = stack(d, y, (("First interview", "10 minutes", ((6, STEEL), (4, GOLD))), ("Second interview", "10 minutes", ((1.5, STEEL), (4.5, GOLD), (.5, WHITE), (3.5, GOLD)))), h=46)
end(d, key(d, y + 4, (STEEL, "The reporter speaks"), (GOLD, "The source speaks"), (WHITE, "Silence: half a minute")) - 4)

d = D("from-paper-to-ground", "From paper to the ground"); y = d.y
end(d, bars(d, y, (("Budgeted for ten clinics", 500, STEEL, "\u20a6500m"), ("Released", 310, STEEL, "\u20a6310m"), ("Paid to contractors", 290, STEEL, "\u20a6290m"), ("Work that can be seen", 120, GOLD, "\u20a6120m")), w=270), "Sources: the budget, the release letter, the payment vouchers, and your own eyes. Invented figures.")

d = D("three-miles", "Three miles?"); y = d.y
d.text(20, y + 8, "As printed on 18 December 1903", 14.5, 1, RED, 350); d.add(R(20, y + 18, 360, 40, "#e9c9c9", 0, RED, 1.4)); d.text(200, y + 44, "3 miles: 15,840 feet", 16, 1, RED, 340, "middle"); y += 92
d.text(20, y, "On the sand, the day before", 14.5, 1, NAVY, 350); d.add(R(20, y + 10, 360 * 852 / 15840, 40, GOLD, 0, NAVY, 1.4)); d.text(52, y + 36, "852 feet, in 59 seconds", 16, 1, NAVY, 330); d.add(R(20, y + 62, 360 * 120 / 15840, 40, NAVY)); d.text(52, y + 88, "120 feet: the first flight, 12 seconds", 14.5, 0, INK, 330)
end(d, y + 124, "All three are drawn to one scale.")

d = D("where-you-may-stop", "Where you may stop"); y = d.y + 4; k = 1.62
for a, b, s, f in ((0, 27, "No water in three hostels for nine days", GOLD), (27, 70, "Why, and when it will return", "#dfc27f"), (70, 113, "What it costs a student", CREAM), (113, 171, "Who asked, who paid, who did not reply", MIST), (171, 199, "The spare motor", WHITE)):
    h = (b - a) * k; w = 150 - a * .42; d.add(R(20, y, w, h, f, 0, NAVY, 1.2)); d.text(26 + w, y + h - 6, "", 1); d.add(f'<path d="M{20+w:g} {y+h:g}H380" stroke="{GREY}" stroke-width="1" stroke-dasharray="4 4"/>'); d.text(186, y + min(h - 8, h / 2 + 5) - (8 if len(d.lines(s, 14, 0, 160)) > 1 else 0), s, 14, 0, INK, 160); d.text(380, y + h - 5, str(b), 13.5, 1, NAVY, 40, "end"); y += h
end(d, y + 16, "Words from the start. Cut at any dotted line.")

d = D("how-do-you-know", "How do you know?"); y = d.y + 4
for s, n, c, ex in (("A record shows it", 4, STEEL, "burned out on 3 March; two requests; the 2025 budget"), ("A named person said it", 5, GOLD, "\u201cThe day I buy water, I don\u2019t buy lunch\u201d"), ("The reporter saw it", 1, NAVY, "\u20a6500 a jerrycan, on Tuesday"), ("No source is given", 2, "#e9c9c9", "\u20a6100 in February; about 1,100 students")):
    d.text(20, y + 6, s, 15, 1, RED if n == 2 else NAVY, 300)
    for i in range(n): d.add(R(20 + i * 42, y + 15, 38, 24, c, 0, RED if n == 2 else NAVY, 1.1))
    y = d.text(20, y + 58, ex, 13.5, 0, INK, 360) + 18
d.save(y - 28)

d = D("near-and-far", "Near, far, near"); y = d.y + 14
z, X, Y = line(d, y, [(0, 92), (100, 92), (170, 46), (300, 24), (480, 14), (640, 40), (760, 86), (880, 58), (1000, 92)], [(0, "0"), (250, "250"), (500, "500"), (750, "750"), (1000, "1,000")], yr=(0, 104), h=210, x0=34, x1=366)
d.text(20, y - 4, "near", 13, 0, MUTED, 40); d.text(38, y + 206, "far", 13, 0, MUTED, 30); d.text(X(120), Y(92) + 1, "Her table", 14, 1, NAVY, 100); d.text(X(215), Y(46) + 2, "300 traders", 13.5, 0, INK, 100); d.text(X(500), Y(14) + 20 - 2, "Accidents on the road", 13.5, 0, INK, 170, "middle"); d.text(X(740), Y(86) - 10, "She counts", 13.5, 0, INK, 100, "end"); d.text(X(1000), Y(92) - 11, "Beside her", 14, 1, NAVY, 100, "end")
end(d, z, "Words from the start of the feature.")

d = D("for-the-ear", "For the eye, and for the ear"); y = d.y
end(d, bars(d, y, (("In print: the lead", 26), ("On radio: sentence 1", 16, GOLD), ("sentence 2", 19, GOLD), ("sentence 3", 13, GOLD), ("sentence 4", 15, GOLD))), "Number of words in each sentence of the market story.")

d = D("take-yourself-out", "Take yourself out"); y = d.y
end(d, sheet(d, y, "{x:In yet another display of insensitivity,} {h:the council} has {x:hiked} raised market fees by {x:a shocking} {h:50 per cent,} {h:from \u20a62,000 to \u20a63,000 a month.} {x:This leaves struggling traders devastated.} {b:Mrs Ngozi Okeke, chair of the traders\u2019 association, said many members would struggle to pay. The council said the money would repair drains.}", 15.5, 1.7) - 4, "Struck out: the reporter\u2019s feelings. Shaded: facts. Bold: people who were asked.")

d = D("four-hundred-and-twelve", "What was counted?"); y = d.y
end(d, bars(d, y, (("People at the meetings (an estimate)", 2600, STEEL, "2,600"), ("Decision cards completed", 412, GOLD, "412"), ("People visited so far", 97, NAVY, "97")), w=290), "\u201cThousands saved!\u201d matches none of these. Invented figures.")

d = D("two-girls", "How three details found her"); y = d.y
end(d, bars(d, y, (("Girls in the town", 9000, STEEL, "9,000"), ("\u2026 aged fifteen", 1100, STEEL, "1,100"), ("\u2026 at the school that was named", 64, STEEL, "64"), ("\u2026 living on the street that was named", 2, GOLD, "2")), w=280), "How many girls each detail leaves. Invented figures.")

d = D("three-dangerous-words", "Three dangerous places"); y = d.y
y = sheet(d, y, "{r1:Fraudulent} contractor Tunde Ajayi {r2:pocketed} \u20a65 million {r3:meant for the Oke-Ode borehole.}", 17)
end(d, notes(d, y + 6, "Says that he is a criminal. Which court has said so?", "Says that he stole it. The record shows only that it was paid.", "Which record? And what does he say?") - 6, "(An invented name and an invented case.)")

d = D("four-calls-home", "Four calls home"); y = d.y + 12
for i, (t, s, c) in enumerate((("8.00", "Leaves. The editor has the route.", GOLD), ("10.15", "Calls: arrived.", GOLD), ("12.30", "Calls: first village done.", GOLD), ("13.50", "A crowd gathers. She uses the code word.", RED), ("14.05", "They have left.", NAVY), ("16.20", "Calls: home.", GOLD))):
    if i < 5: d.add(P(f"M86 {y:g}v46", s=NAVY, sw=1.6))
    d.add(C(86, y, 8, c, NAVY)); d.text(70, y + 5, t, 14.5, 1, NAVY, 60, "end"); d.text(106, y + 5, s, 14.5, 1 if c == RED else 0, RED if c == RED else INK, 280); y += 46
end(d, y - 16, "No call within 30 minutes of the time? The editor begins to telephone.")
