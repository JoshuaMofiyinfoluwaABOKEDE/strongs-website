"""Lesson pictures for Revising for Structure and Argument. Run: python3 scripts/drawings/revising-for-structure-and-argument.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("revising-for-structure-and-argument")

d = D("two-days-of-polish", "Two days of polish"); y = d.y + 6
for i in range(25):
    x, yy = 20 + i % 9 * 40.5, y + i // 9 * 56; k = i < 4 or i > 17; d.add(R(x, yy, 34, 46, STEEL if k else WHITE, 0, NAVY if k else RED, 1.2)); d.text(x + 17, yy + 28, str(i + 1), 13.5, 1, NAVY if k else RED, 30, "middle")
    if not k: d.add(P(f"M{x+4:g} {yy+42:g}L{x+30:g} {yy+4:g}", s=RED, sw=1.4))
y += 3 * 56 + 16
end(d, key(d, y, (STEEL, "corrected, and kept"), (WHITE, "corrected, and then thrown away")) + 4, "Fourteen pages of perfect grammar, in the service of a policy that had already been rejected.")

d = D("reading-the-does-column", "What does each section do?"); y = d.y + 6
C4 = {"b": MIST, "s": STEEL, "t": CREAM, "p": GOLD, "c": WHITE}
for h, seq in (("Before: eleven sections", "bbsbttptspc"), ("After: nine sections", "sbppppppc")):
    d.text(20, y + 6, h, 15, 1, NAVY)
    for i, k in enumerate(seq): d.add(R(20 + i * 33, y + 18, 29, 52, C4[k], 0, NAVY, 1.1))
    y += 104
y = key(d, y - 6, (GOLD, "a practical step that parents can take"), (MIST, "background"), (STEEL, "Scripture"), (CREAM, "a story"), (WHITE, "closing"))
end(d, y + 6, "He had not left out the gold. He had buried it.")

d = D("where-the-thesis-was-hiding", "Where was the thesis hiding?"); y = d.y + 16
pts = [(1, 2), (3, 3), (6, 8), (8, 22), (10, 35), (12, 50), (14, 66), (17, 88), (20, 92)]
y1, X, Y = line(d, y, pts, [(1, "1"), (5, "5"), (10, "10"), (15, "15"), (20, "20")], 200, (1, 20), (0, 100), (), ROYAL, 34, 372)
d.add(C(X(17), Y(88), 8, GOLD, NAVY)); d.text(X(17) - 14, Y(90), "what she really meant", 14, 1, OCHRE, 190, "end"); d.text(X(1) + 8, Y(50), "the thesis as printed", 14, 1, ROYAL, 170); d.text(203, y1 - 2, "page", 13, 0, MUTED, 90, "middle")
end(d, y1 + 24, "The height shows how far each page has moved from page 1. Do not drag page 17 back. Bring page 1 forward.")

d = D("the-plank-that-was-missing", "Can the reader get across?"); y = d.y + 6
for ok in (0, 1):
    d.add(R(20, y + 34, 112, 86, STEEL, 0, NAVY, 1.2)); d.text(76, y + 62, "Families came to the clinic more often.", 13.5, 1, NAVY, 100, "middle"); d.add(R(268, y + 34, 112, 86, STEEL, 0, NAVY, 1.2)); d.text(324, y + 62, "So the scheme should be expanded.", 13.5, 1, NAVY, 100, "middle")
    d.add(P(f"M132 {y+118:g}q17 -8 34 0t34 0t34 0t34 0", s=WATER, sw=3))
    if ok:
        for i, s in enumerate(("treated earlier", "fewer sold goods to pay")): d.add(R(128, y + 32 + i * 0, 0, 0, GOLD)); 
        d.add(R(133, y + 26, 134, 34, GOLD, 0, NAVY, 1.4)); d.text(200, y + 48, "treated earlier", 14, 1, NAVY, 130, "middle"); d.add(R(133, y + 64, 134, 44, GOLD, 0, NAVY, 1.4)); d.text(200, y + 82, "fewer sold goods to pay for care", 13.5, 1, NAVY, 128, "middle")
        y += 146
    else:
        d.add(f'<rect x="133" y="{y+30:g}" width="134" height="46" fill="#fff" stroke="{RED}" stroke-width="1.5" stroke-dasharray="6 4"/>'); d.text(200, y + 49, "more visits mean better health?", 13.5, 1, RED, 132, "middle"); y = d.text(20, y + 144, "Or did they come more often because they were ill?", 14, 0, RED) + 10
end(d, y, "The first bridge was never on the page. The writers thought that everybody could see it.")

d = D("cut-the-claim-to-fit", "Cut the claim to fit"); y = d.y + 6
for c, w, e, v, ok in (("\u201cMost traders oppose the levy.\u201d", 340, "eight interviews", 40, 0), ("\u201cThe method raises results.\u201d", 300, "one school, one year", 60, 0), ("\u201cLending at this library has fallen.\u201d", 170, "its own records, six years", 170, 1)):
    d.text(20, y + 6, c, 14.5, 1, NAVY); d.add(R(20, y + 16, w, 22, GOLD if ok else WHITE, 0, NAVY if ok else RED, 1.4)); d.add(R(20, y + 42, v, 22, STEEL, 0, NAVY, 1.1)); d.text(28 + v, y + 58, e, 14, 0, INK, 200); y += 98
end(d, y - 8, "Above: how far the claim reaches. Below: how far the evidence does. The third writer claims least, and is the only one who is safe.")

d = D("one-exception", "One trader likes the levy"); y = d.y + 6
for t, col, st, n in (("All traders oppose the levy.", RED, 1, "One gold square, and it is false."), ("Nineteen of the twenty we asked oppose it.", NAVY, 0, "The gold square is already in it.")):
    y = d.text(20, y + 8, t, 16, 1, col, 360, "start", st) - 6
    for i in range(20): d.add(R(20 + i * 18.1, y, 15, 24, GOLD if i == 12 else STEEL, 0, NAVY, .9))
    y = d.text(20, y + 48, n, 14.5, 0, INK) + 16
end(d, y - 4, "A claim that counts its own exceptions cannot be ambushed by them.")

d = D("five-chapters-find-their-places", "Five chapters find their places"); y = d.y + 8
A = ("Introduction", "History", "Findings", "Literature", "Methods, discussion"); B = ("Introduction", "Literature, history", "Methods", "Findings", "Discussion")
d.text(20, y, "Before", 14.5, 1, NAVY); d.text(230, y, "After", 14.5, 1, NAVY); y += 14
for i in range(5):
    for x, s in ((20, A[i]), (230, B[i])): g = s == "Findings"; d.add(R(x, y + i * 48, 150, 36, GOLD if g else MIST, 0, NAVY, 1.1)); d.text(x + 75, y + i * 48 + 23, s, 13.5, g, NAVY, 146, "middle")
for a, b in ((0, 0), (1, 1), (2, 3), (3, 1), (4, 2), (4, 4)): g = a == 2; d.add(P(f"M170 {y+a*48+18:g}L230 {y+b*48+18:g}", s=GOLD if g else GREY, sw=3 if g else 1.5))
end(d, y + 5 * 48 + 16, "Two chapters became one, and one became two. Now the reader learns how the facts were found before she is asked to believe them.")

d = D("same-length-different-weight", "The same length, a new weight"); y = d.y + 8
y = stack(d, y, (("Before", "8,700 words", ((3100, MIST), (1400, WHITE), (2900, STEEL), (1300, GOLD))), ("After", "8,600 words", ((1200, MIST), (1400, WHITE), (2900, STEEL), (3100, GOLD)))), h=44)
end(d, key(d, y + 3, (MIST, "background"), (WHITE, "methods"), (STEEL, "findings"), (GOLD, "what it means, and what to do")) + 4, "She cut nineteen hundred words, and gave eighteen hundred of them to the reader.")

d = D("one-group-three-names", "How many groups are there?"); y = d.y
y = table(d, y + 4, ("Where", "Who", "How many"), (("Summary", "{r:beneficiaries}", "{r:1,200}"), ("Chapter 2", "trainees", ""), ("Chapter 3", "trainees", "1,150"), ("Chapter 4", "{r:graduates}", ""), ("{b:The records}", "{h:trainees}", "{h:1,150}")), (20, 140, 286), 16)
end(d, y + 4, "There was only ever one. Settle it from the records, and not from the chapter that you like best.")

d = D("sixty-four-comments", "Sixty-four comments"); y = d.y + 8; x = 20
for n, c in ((9, GOLD), (31, STEEL), (18, MIST), (6, WHITE)): b = n * 360 / 64; d.add(R(x, y, b, 46, c, 0, NAVY, 1.1)); d.text(x + b / 2, y + 29, str(n), 14.5, 1, NAVY, 40, "middle"); x += b
y = key(d, y + 72, (GOLD, "structure and argument: do these first"), (STEEL, "sentences"), (MIST, "facts, grammar, references"), (WHITE, "she disagreed, and said why")) + 18
d.text(20, y, "The 31, after the restructuring", 14.5, 1, NAVY); y += 14
for i in range(31):
    xx, yy = 20 + i % 16 * 22.6, y + i // 16 * 22.6; k = i < 19; d.add(R(xx, yy, 18, 18, STEEL if k else WHITE, 0, NAVY if k else RED, 1))
    if not k: d.add(P(f"M{xx+2:g} {yy+16:g}L{xx+16:g} {yy+2:g}", s=RED, sw=1.3))
end(d, y + 66, "Twelve had vanished. The sentences that they were about were no longer there.")

d = D("where-the-time-went", "Thirty days, spent twice"); y = d.y + 8
y = stack(d, y, (("As most of us do it", "30 days", ((11, MIST), (17, STEEL), (2, GOLD))), ("As planned", "30 days", ((10, MIST), (10, STEEL), (10, GOLD)))), h=44)
end(d, key(d, y + 3, (MIST, "planning and research"), (STEEL, "drafting"), (GOLD, "revising and editing")) + 4, "In the first plan, the gold is two nights with a red pen, and nobody has moved a chapter.")

d = D("the-report-rebuilt", "The report, rebuilt"); y = d.y + 8
y = stack(d, y, (("Before", "6,000 words", ((1800, MIST), (2400, MIST), (900, STEEL), (600, WHITE), (300, GOLD))), ("After", "5,400 words", ((400, GOLD), (500, MIST), (1400, STEEL), (1500, STEEL), (600, STEEL), (1000, GOLD)))), h=44)
end(d, key(d, y + 3, (GOLD, "what the board should do"), (STEEL, "what was found, and why"), (MIST, "history, aims, activities"), (WHITE, "the old conclusion")) + 4, "Before, the board had to read 5,700 words to reach its own question.")
