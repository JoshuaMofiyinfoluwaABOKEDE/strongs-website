"""Lesson pictures for Grant and Proposal Writing. Run: python3 scripts/drawings/grant-and-proposal-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("grant-and-proposal-writing")


def gantt(d, y, cols, rows, x0=150, labels=None, lw=126):
    """Rows of filled cells. rows: (label, set of columns, colour)."""
    w = (380 - x0) / cols; n = len(rows); hs = []
    for i in range(cols): d.text(x0 + (i + .5) * w, y + 6, (labels or [str(k + 1) for k in range(cols)])[i], 12, 1, NAVY, 60, "middle")
    y += 14
    for lab, on, c in rows:
        ls = d.lines(lab, 13.5, 0, lw); h = max(34, len(ls) * 18 + 10); hline(d, 20, y, 380, "#c3ccd6", .9)
        d.text(20, y + h / 2 + 5 - (len(ls) - 1) * 9, lab, 13.5, 0, INK, lw)
        for k in on: d.add(R(x0 + (k - 1) * w + 1, y + 6, w - 2, h - 12, c, 0, NAVY, .8))
        y += h
    hline(d, 20, y, 380, "#c3ccd6", .9); return y


d = D("before-he-asked", "Before he asked"); y = d.y + 6; k = 330 / 180
for s, n, c, t in (("He mourned, fasted, prayed and prepared", 120, GOLD, "about 4 months"), ("He asked the king", 1, NAVY, "one conversation"), ("The wall was built", 52, STEEL, "52 days")):
    d.text(20, y + 6, s, 14.5, 1, NAVY, 350); d.add(R(20, y + 16, max(n * k, 4), 30, c, 0, NAVY, 1)); d.text(30 + max(n * k, 4), y + 37, t, 14.5, 0, INK, 150); y += 70
end(d, y - 8, "The bars are to scale. The journey to Jerusalem is left out.")

d = D("forty-down-to-three", "Forty funders, five questions"); y = d.y
end(d, bars(d, y, (("On the first list", 40), ("Do they work in our state?", 22), ("Are we eligible?", 13), ("Is our work their priority?", 6), ("Is the grant the right size?", 4), ("Can we meet the requirements now?", 3, GOLD))), "Funders still on the list after each question. Invented figures.")

d = D("concept-note-marked", "A concept note, part by part"); y = d.y
y = sheet(d, y, "{b1:Reading by Rains: after-school reading for 71 children in Kuta} / {h2:We request \u20a63.6 million.} / {h3:In October 2026} we listened to every Primary 4 pupil in the three schools read. / {h4:Nine local volunteers} will each teach a group of eight, four days a week. / {h5:We say 55, not 71,} because in our trial 17 of 22 reached that level. / Our members will give {h6:\u20a6400,000.} The classrooms are free. / {h7:Nine trained tutors} who live in the town, and 71 sets of books.", 14)
end(d, notes(d, y + 4, "What, for whom and where", "The amount, on the first page", "Evidence they collected, with a date", "Who does what, and how often", "A modest target, with its reason", "What others are giving", "What remains when the money ends") - 6)

d = D("a-petition-measured", "A petition, measured"); y = d.y
end(d, bars(d, y, (("Who asks, and whom", 22), ("Need 1: people ill in mind", 147, GOLD), ("Need 2: the sick poor, far from help", 159, GOLD), ("Why this Assembly", 40), ("What is asked for", 95))), "Number of words in each part of the petition of 1751.")

d = D("only-if", "Only if"); y = d.y
for n, s, w, cond in (("60", "volunteers trained", 150, "only if they keep visiting"), ("1,200", "women registered", 360, "only if clinics are open"), ("840", "attend 4 or more visits", 252, "only if the care is good"), ("", "Safer births", 252, "")):
    c = NAVY if not n else CREAM; d.add(R(200 - w / 2, y, w, 46, c, 0, NAVY, 1.4))
    if n: d.text(200, y + 21, n, 17, 1, NAVY, 140, "middle"); d.text(200, y + 38, s, 13.5, 0, INK, w - 4, "middle")
    else: d.text(200, y + 29, s, 16, 1, WHITE, 200, "middle")
    y += 46
    if cond: d.arrow(f"M200 {y:g}v36"); d.text(212, y + 22, cond, 13.5, 0, RED, 178); y += 38
d.save(y - 2)

d = D("who-will-really-benefit", "Who will really benefit?"); y = d.y
for s, n, c, per in (("Women visited: 1,200", 6, GOLD, 25), ("People in their homes: about 6,000", 30, STEEL, 25), ("\u201cThe whole LGA: 50,000\u201d", 250, WHITE, 25)):
    d.text(20, y + 8, s, 14.5, 1, RED if n == 250 else NAVY, 360); y += 18; rows = -(-n // per)
    for i in range(n): d.add(R(20 + (i % per) * 14.4, y + (i // per) * 14.4, 12, 12, c, 0, RED if n == 250 else NAVY, .9))
    if n == 250: d.add(P(f"M20 {y:g}L380 {y+rows*14.4:g}M380 {y:g}L20 {y+rows*14.4:g}", s=RED, sw=2.2))
    y += rows * 14.4 + 18
end(d, y - 6, "One square is 200 people.")

d = D("twelve-months", "Twelve months in Kuta"); y = d.y + 4; r = lambda a, b: range(a, b + 1)
y = gantt(d, y, 12, (("Recruit and train tutors", r(1, 2), STEEL), ("Test every child", (2, 6, 10), NAVY), ("Teach the groups", r(3, 10), GOLD), ("Tutors\u2019 meeting", r(3, 10), STEEL), ("Final report", (11,), NAVY)))
end(d, y + 18, "Months from October. Short school breaks are not shown.")

d = D("below-the-line", "Below the line at month 6"); y = d.y + 8
z, X, Y = line(d, y, [(0, 22), (24, 60)], [(i, str(i)) for i in (0, 6, 12, 18, 24)], yr=(0, 70), ylab=((20, "20%"), (40, "40%"), (60, "60%")), c=GREY, dash=1, h=210)
line(d, y, [(0, 22), (6, 27), (12, 41), (18, 54)], [], xr=(0, 24), yr=(0, 70), axes=0, h=210)
d.text(X(18.6), Y(54) + 20, "measured", 14, 1, ROYAL, 90); d.text(X(15), Y(48) - 22, "target", 14, 1, MUTED, 90, "end"); d.arrow(f"M{X(9):g} {Y(12):g}L{X(6.3):g} {Y(24.5):g}", c=RED); d.text(X(9) + 6, Y(12) + 4, "Visits moved to evenings", 14, 1, RED, 200)
d.text(210, z - 6, "month", 13, 0, MUTED, 60, "middle"); end(d, z + 14, "Women who could name three danger signs. Invented figures.")

d = D("every-gift-doubled", "Philadelphia, 1751"); y = d.y
end(d, key(d, stack(d, y, (("What the people had to raise", "\u00a32,000", ((2000, WHITE),)), ("What they raised", "\u00a32,751", ((2751, GOLD),)), ("With the Assembly\u2019s grant", "\u00a34,751", ((2751, GOLD), (2000, NAVY))))) + 6, (GOLD, "Subscriptions from the public"), (NAVY, "The Assembly\u2019s matching grant")) - 4)

d = D("four-million-naira", "Where four million naira goes"); y = d.y
end(d, bars(d, y, tuple((s, n, GOLD if n == 1440 else STEEL, f"{n*1000:,}") for s, n in (("Tutors\u2019 stipends", 1440), ("Retired teacher\u2019s allowance", 900), ("Books and slates", 810), ("Bank charges, audit, contingency", 260), ("Training", 210), ("Transport", 200), ("Three rounds of testing", 180))), w=240), "In naira. Invented figures.")

d = D("four-risks", "Four risks on a map"); y = d.y + 8; h = 260
d.add(R(60, y, 316, h, "#f7f8fa", 0, "none") + R(218, y, 158, h / 2, CREAM) + P(f"M60 {y:g}V{y+h:g}H376", s=NAVY, sw=1.6) + P(f"M218 {y:g}v{h}M60 {y+h/2:g}h316", s="#b8c0ca", sw=1))
for x, q, s, a in ((236, 40, "Insecurity on the road", "middle"), (206, 84, "Clinics without staff", "middle"), (336, 134, "Rising prices", "middle"), (204, 160, "Volunteers leave", "middle")): d.add(C(x, y + q, 7, NAVY, NAVY)); d.text(min(x, 326), y + q + 23, s, 14, 1, NAVY, 180, a)
d.text(218, y + h + 20, "more likely", 13.5, 0, MUTED, 120, "middle"); d.text(20, y + 14, "more", 13, 0, MUTED, 40); d.text(20, y + 30, "harm", 13, 0, MUTED, 40); d.save(y + h + 22)

d = D("points-and-pages", "Points on offer, pages written"); y = d.y
d.text(120, y + 6, "Points", 14, 1, NAVY, 100); d.text(262, y + 6, "Pages", 14, 1, NAVY, 100); y += 20
for s, p, g in (("Need", 15, 4), ("Method", 30, 2), ("Results", 25, .5), ("Organisation", 10, 3), ("Budget", 20, .5)):
    d.text(20, y + 18, s, 14, 1 if s in ("Results", "Organisation") else 0, NAVY, 100); d.add(R(120, y, p * 3.3, 26, GOLD, 0, NAVY, 1)); d.text(126 + p * 3.3, y + 18, str(p), 14, 1, NAVY, 30); d.add(R(262, y, g * 22, 26, STEEL, 0, NAVY, 1)); d.text(268 + g * 22, y + 18, "\u00bd" if g == .5 else str(g), 14, 1, NAVY, 30); y += 42
end(d, y - 6, "One proposal of ten pages. Invented figures.")

d = D("count-back", "Count back from the deadline"); y = d.y + 4
y = gantt(d, y, 9, (("Read the call; ask partners", (1, 2), STEEL), ("Logic and problem", (3, 4), STEEL), ("Full draft and budget", (5, 6), GOLD), ("Somebody else reads it", (7,), GOLD), ("Checklist and proofs", (8,), GOLD), ("Submit", (8,), NAVY), ("Leave empty", (9,), WHITE)), labels=["8", "7", "6", "5", "4", "3", "2", "1", "0"])
d.text(265, y + 18, "weeks before the deadline", 13, 0, MUTED, 230, "middle"); end(d, y + 32, "The white cell is for power cuts, slow networks and forgotten passwords.")

d = D("one-line-to-another", "One line to another"); y = d.y
y = stack(d, y, (("As agreed", "\u20a63,000,000", ((600, GOLD), (900, STEEL), (1500, WHITE))), ("After the change", "\u20a63,000,000", ((850, GOLD), (650, STEEL), (1500, WHITE)))), h=42)
y = key(d, y + 4, (GOLD, "Transport"), (STEEL, "Training"), (WHITE, "Everything else")); end(d, y, "In thousands of naira. Approved in writing on 14 June, and changed on 15 June.")

d = D("target-and-truth", "Target, and truth"); y = d.y
for s, t, a, p in (("Volunteers trained", "60", "58", 97), ("Women registered", "600", "540", 90), ("Women with 4 or more visits", "55%", "52%", 95)):
    d.text(20, y + 6, s, 14.5, 1, NAVY, 340); d.add(R(20, y + 16, 260, 18, WHITE, 0, NAVY, 1) + R(20, y + 38, 260 * p / 100, 18, GOLD, 0, NAVY, 1)); d.text(288, y + 30, f"target {t}", 13.5, 0, INK, 90); d.text(288, y + 52, f"achieved {a}", 13.5, 1, NAVY, 92); y += 82
end(d, y - 10, "Each target is drawn the same length. Invented figures.")

d = D("if-one-leaves", "If one funder leaves"); y = d.y
y = stack(d, y, (("Now", "", ((85, NAVY), (10, GOLD), (5, WHITE))), ("In three years", "", ((35, NAVY), (25, DEEP), (20, STEEL), (12, GOLD), (8, WHITE)))), h=46)
end(d, key(d, y + 4, (NAVY, "The first funder"), (DEEP, "A second funder"), (STEEL, "Churches and local businesses"), (GOLD, "Members"), (WHITE, "Sales and fees")) - 2, "Per cent of the year\u2019s income. Invented figures.")
