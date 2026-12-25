"""Lesson pictures for Fact-Checking. Run: python3 scripts/drawings/fact-checking-your-own-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("fact-checking-your-own-writing")

d = D("one-wrong-figure-travels", "One wrong figure travels"); y = d.y + 6
for i, (t, n, s) in enumerate((("Mon", 1, "a target, 12,000, typed as a result"), ("Tue", 1, "the annual report"), ("Wed", 2, "the website, and a letter to a donor"), ("Thu", 3, "a radio interview"), ("Fri", 6, "newspapers, posts and a speech"))):
    d.text(20, y + 24, t, 14.5, 1, NAVY)
    for j in range(n): d.add(R(66 + j * 27, y + 8, 23, 24, GOLD if not i else STEEL, 0, NAVY, 1)); d.text(77.5 + j * 27, y + 24, "\u2715", 13, 0, RED, 20, "middle") if 0 else d.add(P(f"M{73+j*27:g} {y+15:g}l9 10M{82+j*27:g} {y+15:g}l-9 10", s=RED, sw=1.8))
    d.text(66, y + 50, s, 13.5, 0, INK, 314); y += 60
d.text(20, y + 14, "On Monday: four minutes to check.", 15, 1, OCHRE); d.text(20, y + 36, "On Friday: nine letters of apology.", 15, 1, RED)
end(d, y + 64, "Each cross is a place where the figure now stands in print.")

d = D("eight-claims-in-two-sentences", "Eight claims in two sentences"); y = d.y
y = sheet(d, y, "St Michael\u2019s, the {h1:oldest} secondary school in Anambra State, celebrated its {h2:75th anniversary} on {h3:Saturday.} The {h4:principal,} {h5:Rev. Sister Mary Okeke,} {h6:said} enrolment had {h7:doubled in five years,} making it the {h8:most popular} school in Onitsha.", 15.5)
end(d, notes(d, y + 4, "superlative: who says so?", "founded when?", "which date?", "does she still hold the office?", "spelling and title", "did she say it, and in those words?", "from what to what?", "who counted? Cut it."))

d = D("where-to-spend-an-hour", "Where to spend an hour"); y = d.y + 6
y = bars(d, y, (("High risk: 4 claims", 34, GOLD, "34 min"), ("Medium risk: 12 claims", 22, None, "22 min"), ("Low risk: 6 claims", 4, None, "4 min")), w=270, h=28)
d.text(20, y + 4, "Minutes for each claim:", 14.5, 1, NAVY); d.text(20, y + 26, "high 8\u00bd,  medium just under 2,  low less than 1", 14.5, 0, INK)
end(d, y + 54, "Start at the top. If the hour runs out, it is the bottom that suffers.")

d = D("what-was-lost-on-the-way", "What was lost on the way"); y = d.y
for h, s in (("The report", "In {h:2023,} {h:23 per cent} of {h:children aged 6 to 11} in {h:rural areas} of the {h:two states surveyed} were not in school."), ("The newspaper", "About {h:a quarter} of {h:rural children} are not in school. {x:2023} {x:aged 6 to 11} {x:two states}"), ("The post", "{h:1 in 4 children} are not in school! {x:rural} {x:2023} {x:aged 6 to 11} {x:two states}")): y = sheet(d, y, s, 15, head=h) - 8
end(d, y + 8, "In red: what fell off. The post is not quite a lie. It is a fact that has lost its address. (Invented figures.)")

d = D("four-doors-out-of-the-page", "Ten minutes with SIFT"); y = d.y + 20; X = lambda m: 20 + m * 36
for a, b, c, l in ((0, 1, RED, "S"), (1, 3, STEEL, "I"), (3, 7, STEEL, "F"), (7, 10, GOLD, "T")): d.add(R(X(a), y, (b - a) * 36, 44, c, 0, NAVY, 1.2)); d.text((X(a) + X(b)) / 2, y + 29, l, 18, 1, WHITE if c == RED else NAVY, 30, "middle")
for m in (0, 1, 3, 7, 10): d.text(X(m), y + 62, str(m), 13, 0, MUTED, 20, "middle")
y += 92
for l, q, a in (("Stop", "Why do I want to share this?", "I am worried for my mother."), ("Investigate", "Who runs the site?", "A shop that sells the leaf."), ("Find", "Who else says so?", "No health body. One checker says: false."), ("Trace", "Where is the study?", "Nowhere.")):
    d.text(20, y, l, 14.5, 1, NAVY); d.text(116, y, q, 14, 0, INK, 266); y = d.text(116, y + 19, a, 14, 1, OCHRE, 266) + 8
end(d, y + 4, "The strip shows minutes. She left the page after the first.")

d = D("what-a-figure-should-carry", "Six labels for one figure"); y = d.y + 6
d.add(P(f"M60 {y+8:g}H350V{y+72:g}H60L30 {y+40:g}z", GOLD, NAVY, 1.5) + C(56, y + 40, 6, WHITE, NAVY)); d.text(205, y + 52, "38.4%", 34, 1, NAVY, 200, "middle"); y += 100
y = notes(d, y, "Of what? Households with piped water", "Where? The urban areas of one state", "When was it measured? In 2024, not when it was printed", "How? A survey of 2,100 homes", "By whom? The state\u2019s bureau of statistics", "How sure? Within 3 points either way")
y = sheet(d, y + 6, "In a 2024 survey by the state\u2019s bureau of statistics, 38 per cent of urban homes had piped water.", 15)
end(d, y, "The reader needs four of the six. You need them all. (Invented figures.)")

d = D("points-and-per-cent", "Points, and per cent"); y = d.y + 14; k = 3.2; b = y + 60 * k
d.add(R(40, b - 45 * k, 70, 45 * k, STEEL, 0, NAVY, 1.2) + R(130, b - 45 * k, 70, 45 * k, STEEL, 0, NAVY, 1.2) + R(130, b - 60 * k, 70, 15 * k, GOLD, 0, NAVY, 1.2)); d.text(75, b - 45 * k - 10, "45%", 16, 1, NAVY, 60, "middle"); d.text(165, b - 60 * k - 8, "60%", 16, 1, NAVY, 60, "middle"); d.text(165, b - 52.5 * k + 5, "15", 15, 1, NAVY, 60, "middle")
for i in range(3): d.add(R(280, b - (i + 1) * 15 * k, 70, 15 * k, GOLD if i == 2 else WHITE, 0, NAVY, 1.2))
d.text(315, b - 45 * k - 10, "the first bar", 13.5, 0, MUTED, 110, "middle"); hline(d, 20, b, 380, NAVY, 1.4)
d.text(110, b + 24, "up 15 points", 15, 1, NAVY, 180, "middle"); d.text(315, b + 24, "up one third: 33%", 15, 1, NAVY, 150, "middle")
end(d, b + 54, "15 fits three times into 45. Always divide by the figure you started from.")

d = D("one-man-four-spellings", "One man, four names"); y = d.y
y = sheet(d, y, "\u2026 said {h1:Alh. Abubakar Sani.} \u2026 / \u2026 {h2:Mr Abubakr Sani} opened the meeting \u2026 / \u2026 a gift from {h3:Alhaji Sanni} \u2026 / \u2026 and {h4:Chief Sani} closed with thanks.", 15.5, head="The draft")
y = sheet(d, y, "{b:Alhaji Abubakar S. Sani} / Secretary, Traders\u2019 Association", 15.5, fill=CREAM, head="His card")
end(d, y, "Four people have come to the meeting. Only one was there. Ask him, and then use Find.")

d = D("does-the-picture-fit-the-place", "Does the picture fit the place?"); y = d.y + 4
d.add(R(20, y, 360, 200, "#eef2f5", 0, NAVY, 1.4) + R(21, y + 120, 358, 79, WATER) + P(f"M20 {y+84:g}H380V{y+100:g}H20z", STEEL, NAVY, 1.2))
for i in range(3): d.add(P(f"M{52+i*110:g} {y+146:g}V{y+128:g}A40 28 0 0 1 {132+i*110:g} {y+128:g}V{y+146:g}", "none", NAVY, 5))
for x in (52, 80, 330): d.add(P(f"M{x} {y+84:g}V{y+40:g}M{x} {y+56:g}l-14 -14M{x} {y+50:g}l13 -15M{x} {y+64:g}l12 -9", s=GREY, sw=2))
d.add(R(150, y + 44, 74, 26, WHITE, 0, NAVY, 1.4) + P(f"M187 {y+70:g}V{y+84:g}", s=NAVY, sw=2) + "".join(P(f"M{158+i*12:g} {y+62:g}l4 -10l4 10", s=NAVY, sw=1.4) for i in range(5)))
d.add(P(f"M240 {y+84:g}v-10l10 -12h28l10 12v10z", DEEP, NAVY, 1.2) + R(256, y + 76, 20, 7, WHITE, 0, NAVY, .8))
for x, yy, n in ((112, y + 118, 1), (236, y + 40, 2), (302, y + 66, 3), (106, y + 34, 4)): d.dot(x, yy, n, r=11)
y += 226; end(d, notes(d, y, "Round arches. Our bridge is flat.", "The sign is not in English, Hausa, Tiv or Idoma.", "The number plate is the wrong shape.", "Bare trees. In May?", "And the earliest copy on the web is six years old."))

d = D("the-ladder-of-the-law", "Words for each step"); y = d.y + 6
for i, (a, b) in enumerate((("Complaint", "accused of; alleged"), ("Police", "under investigation"), ("Court", "charged with"), ("Trial", "on trial for; denies it"), ("Verdict", "convicted of, or cleared of"))):
    x = 20 + i * 24; g = i == 4; d.add(R(x, y, 380 - x, 46, GOLD if g else (MIST if i % 2 else WHITE), 0, NAVY, 1.2)); d.text(x + 12, y + 28, a, 14.5, 1, NAVY, 90); d.text(x + 96, y + 28, b, 14, 0, INK, 276 - i * 24); y += 50
d.text(20, y + 20, "On the first four steps, never:", 14.5, 0, INK); d.text(20, y + 42, "thief", 16, 1, RED, 80, "start", 1); d.text(80, y + 42, "fraudster", 16, 1, RED, 120, "start", 1); d.text(180, y + 42, "criminal", 16, 1, RED, 120, "start", 1)
end(d, y + 72, "If he is cleared, say so as loudly as you said that he was charged.")

d = D("where-errors-hide", "Fifty errors, and where they hid"); y = d.y + 6
y = bars(d, y, (("Names and titles", 14, GOLD), ("Captions", 11), ("Figures and totals", 9), ("Near a late change", 8), ("Headlines", 5), ("Body of the text", 3)))
end(d, y + 2, "Most of us check only the last row. (Invented figures. Keep a log, and draw your own.)")

d = D("four-corrections", "How loud should it be?"); y = d.y + 4
end(d, table(d, y, ("The error", "What to do"), (("A missing comma", "Mend it."), ("Fee: N25,000, not N15,000", "Mend it. {b:Dated note.}"), ("Wrong name under a photograph", "Mend it. Dated note. {b:Apology, and a call.}"), ("\u201cHe stole the funds\u201d: false", "Take it down. Correct it {b:where it was first seen.} Apologise. {b:Ask a lawyer.}")), (20, 184), 14.5), "In no row does it say: change it quietly, and hope.")
