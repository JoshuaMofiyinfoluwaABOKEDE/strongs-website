"""Lesson pictures for Composition for Secondary School Leavers. Run: python3 scripts/drawings/composition-for-secondary-school-leavers-waec-neco-jamb.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("composition-for-secondary-school-leavers-waec-neco-jamb")

d = D("five-years-of-papers", "Five years of past papers"); y = d.y + 14
for s, n in (("Formal letter", 5), ("Informal letter", 5), ("Speech or debate", 5), ("Article", 4), ("Story", 3), ("Argument", 3), ("Report", 2), ("Description", 1)):
    d.text(20, y + 5, s, 14.5, 1 if n == 5 else 0, NAVY if n == 5 else INK, 150)
    for i in range(5): d.add(R(168 + i * 42, y - 13, 38, 26, (GOLD if n == 5 else STEEL) if i < n else WHITE, 0, NAVY, 1.1))
    y += 36
end(d, y, "One square for each year in which the type was set. Invented figures.")

d = D("where-fifty-marks-go", "Where fifty marks go"); y = d.y
cs = (STEEL, WHITE, GOLD, NAVY)
y = stack(d, y, (("The paper", "50 marks", tuple(zip((10, 10, 20, 10), cs))), ("Tola", "31", tuple(zip((8, 8, 13, 2), cs))), ("Sani", "36", tuple(zip((7, 9, 13, 7), cs)))))
end(d, key(d, y + 4, (STEEL, "Content"), (WHITE, "Organisation"), (GOLD, "Expression"), (NAVY, "Mechanical accuracy")) - 4)

d = D("question-taken-apart", "A question taken apart"); y = d.y
y = sheet(d, y, "{h1:As the senior prefect} of your school, {h1:write a speech} to be delivered at the send-forth ceremony of {h2:the graduating students,} {h3:reminding them} of {h4:the school\u2019s values} and {h3:advising them} on {h4:how to face life after secondary school.}", 15.5)
end(d, notes(d, y + 6, "Type: a speech, by a senior prefect", "Audience: students who are leaving", "Purpose: to remind, and to advise", "Content: two things, and both must be there") - 6)

d = D("two-layouts", "Two letters, two layouts"); y = d.y + 10; H = 322
for x, h, f in ((20, "Formal", 1), (208, "Informal", 0)):
    d.text(x, y, h, 15, 1, NAVY, 170); d.rect(x, y + 12, 172, H, WHITE, NAVY, sw=1.5)
    g = lambda a, b, w, c="#c3ccd6": d.add(R(a, b, w, 4.5, c))
    for i, w in enumerate((62, 54, 44)): g(x + 96, y + 28 + i * 11, w, NAVY)
    d.text(x + 96, y + 74, "date", 12.5, 0, MUTED, 60); q = y + 96
    if f:
        for i, w in enumerate((56, 70, 40)): g(x + 14, q + i * 11, w, OCHRE)
        d.text(x + 78 + 14, q + 16, "to whom", 12.5, 0, MUTED, 70); q += 50
    d.text(x + 14, q + 4, "Dear Sir," if f else "Dear Tunde,", 13, 1, NAVY, 140); q += 24
    if f: d.add(R(x + 30, q - 6, 112, 8, NAVY)); q += 16
    while q < y + 12 + H - 66: g(x + 14, q, 144 if (q // 10) % 4 else 100); q += 10.5
    q = y + 12 + H - 48; d.text(x + (76 if f else 82), q, "Yours faithfully," if f else "Your friend,", 11.5, 1, NAVY, 94)
    if f: d.add(P(f"M{x+80:g} {q+15:g}c6 -10 9 6 14 -3s8 6 14 -2s10 4 18 -2", s=ROYAL, sw=1.6))
    d.text(x + (76 if f else 82), q + (33 if f else 18), "Hauwa Musa" if f else "Musa", 12.5, 0, INK, 94)
end(d, y + H + 38, "Only the formal letter has the reader\u2019s address, a heading, a signature and a full name.")

d = D("debate-by-the-word", "450 words, spent two ways"); y = d.y
y = stack(d, y, (("First speech", "450 words", ((190, STEEL), (220, WHITE), (40, GREY))), ("Second speech", "450 words", ((70, STEEL), (270, WHITE), (70, GOLD), (40, GREY)))), h=42)
end(d, key(d, y + 4, (STEEL, "Greetings and introduction"), (WHITE, "Arguments"), (GOLD, "Answering the other side"), (GREY, "Close")) - 4)

d = D("facts-not-feelings", "Facts stay, feelings go"); y = d.y
end(d, sheet(d, y, "On {h:Tuesday 14 March, at about 8.15 p.m.,} a fire broke out in {h:Room 6.} {x:It was the most terrible night of my life.} The matron, {h:Mrs Bala,} {x:like a true heroine,} switched off the light at the meter. {h:Four mattresses} were burned. {h:Nobody was hurt.} {x:We thank God, for the wicked fire was defeated.}", 15.5, 1.7) - 4, "Shaded: when, where, who, what was lost.")

d = D("story-by-the-word", "A story in 450 words"); y = d.y + 14
pts = ((0, 12), (60, 30), (130, 36), (200, 62), (260, 70), (330, 96), (400, 40), (450, 22))
z, X, Y = line(d, y, pts, ((0, "0"), (60, "60"), (200, "200"), (330, "330"), (450, "450")), h=220, yr=(0, 104), x0=34, x1=368)
for v, q, s, a, dy in ((60, 30, ("He hides the", "fees in his sock"), "start", 24), (200, 62, ("The sock", "is empty"), "end", -26), (330, 96, ("He must tell", "his father"), "end", -8), (450, 22, ("\u201cI have learnt", "my lesson.\u201d"), "end", 24)):
    for i, t in enumerate(s): d.text(X(v) + (8 if a == "start" else 6 if v == 450 else -20 if v == 330 else -10), Y(q) + dy + i * 16, t, 13, 0, INK, 130, a)
d.text(18, y - 4, "tension", 12.5, 0, MUTED, 60); end(d, z, "Words from the start of the story.")

d = D("causes-meet-solutions", "Draw the lines first"); y = d.y; d.text(20, y + 6, "Causes", 15, 1, NAVY, 160); d.text(222, y + 6, "Solutions", 15, 1, NAVY, 160); y += 18
L = ("Blocked drains", "Houses on the water\u2019s path", "New streets with no drains"); RR = ("The council digs drains", "Bins, and a clean-up each month", "\u201cGovernment should create awareness\u201d", "Planning rules enforced")
for i, s in enumerate(L): d.rect(20, y + 12 + i * 78, 140, 52, MIST); d.text(90, y + (33 if len(s) > 15 else 42) + i * 78, s, 13.5, 0, INK, 128, "middle")
for i, s in enumerate(RR): m = i == 2; d.rect(222, y + i * 60, 158, 50, WHITE if m else CREAM, RED if m else NAVY); d.text(301, y + 21 + i * 60, s, 13.5, 0, RED if m else INK, 148, "middle")
for a, b in ((0, 1), (1, 3), (2, 0)): d.add(P(f"M160 {y+38+a*78:g}L222 {y+25+b*60:g}", s=NAVY, sw=1.8) + C(160, y + 38 + a * 78, 3.5, NAVY) + C(222, y + 25 + b * 60, 3.5, NAVY))
end(d, y + 256, "One solution has no line. It answers nothing on the left.")

d = D("one-breath-or-three", "One breath, or three"); y = d.y
end(d, bars(d, y, (("Weak: one sentence", 29, STEEL), ("Strong: \u201cWhen we arrived\u2026\u201d", 8, GOLD), ("\u201cParents, teachers and students\u2026\u201d", 13, GOLD), ("\u201cThe programme began\u2026\u201d", 19, GOLD))), "Words in each sentence of the worked example.")

d = D("fifty-minutes", "Fifty minutes, four rewards"); y = d.y
y = stack(d, y, (("The time", "50 minutes", ((5, STEEL), (5, GOLD), (32, WHITE), (8, NAVY))),), h=38)
y = key(d, y + 2, (STEEL, "Read and choose: 5"), (GOLD, "Plan: 5"), (WHITE, "Write: 32"), (NAVY, "Check: 8")) + 14
y = table(d, y, ("Area", "What the examiner finds"), (("{b:Content}", "4 problems, 4 suggestions that answer them"), ("{b:Organisation}", "Both addresses, a heading, one idea in each paragraph"), ("{b:Expression}", "\u201cby the light of a telephone\u201d"), ("{b:Accuracy}", "Verbs and full stops, read once each")), (20, 138), 14)
end(d, y - 12)

d = D("eight-in-one-sentence", "Eight errors in one sentence"); y = d.y
y = sheet(d, y, "{x1:Their} are many {x2:cause} of examination malpractice in our {x3:schools,} one of them {x4:are} the {x5:lazyness} of some students who {x6:does} not want to {x7:read,} they prefer to depend on {x8:expo.}", 15.5)
end(d, notes(d, y + 6, "There", "causes", "schools. (full stop)", "is", "laziness", "do", "read; (semicolon)", "leaked papers") - 6)

d = D("twelve-weeks", "Twelve weeks before the examination"); y = d.y + 116
for i in range(12):
    pl, wr = (3, 1) if i < 8 else (2, 2) if i < 11 else (2, 0); x = 22 + i * 30
    for j in range(wr): d.add(R(x, y - 24 - j * 26, 24, 22, NAVY, 0, NAVY, 1))
    for j in range(pl): d.add(R(x, y - 24 - (wr + j) * 26, 24, 22, CREAM, 0, NAVY, 1))
    d.text(x + 12, y + 18, str(i + 1), 13, 0, INK, 26, "middle")
d.text(200, y + 38, "week", 13, 0, MUTED, 60, "middle"); y += 66
y = key(d, y, (CREAM, "A question planned in five minutes: 32"), (NAVY, "A composition written in full: 14")); end(d, y - 6, "From week 9, every one is written against the clock.")
