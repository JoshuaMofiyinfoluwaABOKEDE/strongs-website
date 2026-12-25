"""Lesson pictures for Advanced Punctuation. Run: python3 scripts/drawings/advanced-punctuation-colons-semicolons-dashes-and-brackets.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("advanced-punctuation-colons-semicolons-dashes-and-brackets")

d = D("cover-one-side", "Can each side stand alone?"); y = d.y + 6
for a, b, x, z, m, w in (("The rain stopped", "by two the road was dry.", 1, 1, ";", "semicolon"), ("Although the rain stopped", "the road stayed flooded.", 0, 1, ",", "comma"), ("We need three things", "prayer, planning and people.", 1, 0, ":", "colon")):
    for i, (s, k) in enumerate(((a, x), (b, z))): X = 20 + i * 204; d.add(R(X, y, 156, 58, MIST if k else WHITE, 0, NAVY, 1.3) if k else f'<rect x="{X}" y="{y}" width="156" height="58" fill="{WHITE}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5 4"/>'); d.text(X + 78, y + 25, s, 14.5, 0, INK, 146, "middle"); d.text(X + 78, y + 78, "stands" if k else "falls", 14, 1, NAVY if k else RED, 140, "middle")
    d.text(200, y + 36, m, 30, 1, OCHRE, 40, "middle"); d.text(200, y + 78, w, 13.5, 0, MUTED, 80, "middle"); y += 106
end(d, y, "Two that stand: a semicolon, or a full stop. The colon needs only its left side to stand.")

d = D("however-moves", "\u201cHowever\u201d moves about"); y = d.y + 14
d.add(R(186, y - 8, 20, 178, CREAM))
for r in (("however, ", "we arrived on time."), ("we arrived, ", "however,", " on time."), ("we arrived on time, ", "however.")):
    d.text(20, y + 16, "The road was flooded", 14.5, 0, INK, 170); d.text(196, y + 16, ";", 20, 1, OCHRE, 20, "middle"); k = [i for i, s in enumerate(r) if "however" in s][0]
    d.text(214, y + 16, "".join(r).replace("  ", " "), 14.5, 0, INK, 176); hw = 60; off = (0, 80, 130)[k if len(r) == 3 else (0 if k == 0 else 2)]; y += 58
d.text(20, y + 14, "Try it with \u201cbut\u201d: \u201cwe arrived, but, on time\u201d will not do.", 14.5, 1, NAVY, 360); end(d, y + 56, "If the word can move, it is an adverb, and the semicolon must hold the two clauses together.")

d = D("eight-or-four", "Eight delegations, or four?"); y = d.y + 8; L = ("Ilorin", "Kwara State", "Ibadan", "Oyo State", "Osogbo", "Osun State", "Akure", "Ondo State")
d.text(20, y + 4, "With commas only", 15, 1, NAVY); y += 16
for i, s in enumerate(L): a, b = 20 + (i % 4) * 91, y + i // 4 * 42; d.add(R(a, b, 86, 36, WHITE, 0, NAVY, 1.2)); d.text(a + 43, b + 23, s, 13.5, 0, INK, 86, "middle")
y += 112; d.text(20, y + 4, "With semicolons between them", 15, 1, NAVY); y += 16
for i in range(4): a, b = 20 + (i % 2) * 182, y + i // 2 * 42; d.add(R(a, b, 177, 36, GOLD, 0, NAVY, 1.2)); d.text(a + 88, b + 23, f"{L[2*i]}, {L[2*i+1]}", 14, 1, NAVY, 172, "middle")
end(d, y + 116, "The words have not changed. Only the caterer can now sleep.")

d = D("stop-at-the-colon", "Stop. Is it a sentence?"); y = d.y + 4
end(d, table(d, y, ("The words before", "Finished?", "So"), (("The kit contains", "No", "no colon"), ("The kit contains three items", "Yes", "colon"), ("The speakers are", "No", "no colon"), ("There are three speakers", "Yes", "colon"), ("We need chairs, such as", "No", "no colon"), ("The rule is simple", "Yes", "colon")), (20, 222, 304), 15), "A colon is a door, and it may be opened only when the room behind you is complete.")

d = D("a-programme-marked", "Reading the small marks"); y = d.y
y = sheet(d, y, "{h1:Date:} Saturday 14 March. Time: {h2:9.30} a.m. {h3:\u2013} 1.00 p.m. Readings: John {h4:3:16;} Romans 8:28. Theme: The Open {h5:Door: A} Study.", 16, head="A church programme")
end(d, notes(d, y + 4, "Colon after a label", "Full stop in a British clock time", "En dash for a range", "Colon from chapter to verse; semicolon before the next reference", "Colon before a subtitle"))

d = D("the-marks-in-of-studies", "The marks in \u201cOf Studies\u201d"); y = d.y + 6
for s, m, v, c in (("Commas", ",", 47, STEEL), ("Semicolons", ";", 30, GOLD), ("Full stops", ".", 19, STEEL), ("Colons", ":", 2, STEEL)): d.text(34, y + 22, m, 28, 1, NAVY, 30, "middle"); d.text(56, y + 20, s, 15, 1 if c == GOLD else 0, NAVY, 100); d.add(R(156, y, v * 4.0, 30, c, 0, NAVY, 1.2)); d.text(164 + v * 4.0, y + 21, str(v), 16, 1, NAVY, 50); y += 46
end(d, y + 10, "Counted in the text printed in this lesson. Count the semicolons on a page of your own.")

d = D("three-widths", "Hyphen, en dash, em dash"); y = d.y + 14
for w, n, e, u in ((34, "hyphen", "well-known, twenty-one", "joins words"), (62, "en dash", "pages 45\u201360; late \u2013 again", "ranges; British sentences"), (124, "em dash", "late\u2014again", "American sentences")):
    d.add(R(20, y, w, 11, GOLD, 0, NAVY, 1.2)); d.text(160, y + 6, n, 16, 1, NAVY, 220); d.text(160, y + 27, e, 15, 0, INK, 224); d.text(160, y + 48, u, 14, 0, MUTED, 224); y += 84
end(d, y + 2, "The en dash is about as wide as a letter n, and the em dash as wide as a letter m.")

d = D("three-voices", "One aside, three voices"); y = d.y + 14
for m, a, sz, bo, co, z, n in ((",", "who arrived late,", 16, 0, INK, "The bishop,", "Commas: in the same voice"), ("\u2013", "who arrived late \u2013", 23, 1, RED, "The bishop \u2013", "Dashes: a raised voice"), ("(", "(who arrived late)", 13, 0, MUTED, "The bishop", "Brackets: a lowered voice")):
    d.add(R(20, y, 360, 84, PALE, 0, NAVY, 1.1)); d.text(34, y + 24, n, 14, 1, OCHRE, 330); d.text(34, y + 57, z, 16, 0, INK, 110); X = 34 + (92 if m != "\u2013" else 104) - (2 if m == "(" else 0); d.text(X, y + 57 + (2 if sz > 20 else 0), a, sz, bo, co, 230); d.text(376, y + 76, "apologised.", 14, 0, INK, 90, "end"); y += 96
end(d, y + 14, "The words are the same. The writer\u2019s opinion of them is not.")

d = D("honest-and-dishonest-cuts", "Two cuts in one sentence"); y = d.y
y = sheet(d, y, "\u201cThe council will not, in any circumstances, sell the land on which the school stands.\u201d", 16, head="What she said")
for h, s, c in (("A fair cut", "\u201cThe council will not \u2026 sell the land\u201d", NAVY), ("A dishonest cut", "\u201cThe council will \u2026 sell the land\u201d", RED)): d.text(20, y + 10, h, 15, 1, c); d.add(R(20, y + 20, 360, 44, WHITE, 0, c, 1.6)); d.text(34, y + 48, s, 15.5, 0, INK, 336); y += 86
end(d, y + 8, "Before you publish a cut, read it to the person you have quoted, or imagine her reading it.")
