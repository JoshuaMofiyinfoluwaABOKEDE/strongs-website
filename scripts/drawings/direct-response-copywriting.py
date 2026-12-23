"""Lesson pictures for Direct Response Copywriting. Run: python3 scripts/drawings/direct-response-copywriting.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("direct-response-copywriting")
GREY, RULE, STEEL, PALE, OCHRE = "#8a95a3", "#d3dae2", "#b9c8d8", "#f3ead0", "#7a5a10"


def axes(d, y, b, up="", x0=44, x1=380):
    d.add(P(f"M{x0} {y:g}V{b:g}H{x1}", s=NAVY, sw=1.4))
    if up: d.text(x0, y - 8, up, 12.5, 0, MUTED, 320)


def end(d, y, s):
    d.save(d.text(20, y, s, 14, 0, INK, 360) - 8)


def dash(p, c=GREY, sw=1.6, a="6 5"):
    return P(p, s=c, sw=sw).replace("/>", f' stroke-dasharray="{a}"/>')


# 1.1
d = D("what-the-code-told", "What the code told her"); y = d.y
for k, paper, cost, n in (("A", "Saturday newspaper", 60000, 30), ("B", "Weekday newspaper", 40000, 8), ("C", "Church bulletin", 5000, 10)):
    d.add(dash(f"M20 {y:g}H200V{y+92:g}H20z", NAVY, 1.4, "7 4")); d.text(32, y + 22, "Free eye test", 14, 1, NAVY, 150)
    for i in (42, 58): hline(d, 32, y + i, 150, GREY, 1)
    d.text(32, y + 80, "Dept.", 12, 0, MUTED, 60); d.add(C(80, y + 76, 11, WHITE, GOLD)); d.text(80, y + 81, k, 14, 1, NAVY, 20, "middle")
    d.text(214, y + 14, paper, 14, 1, NAVY, 170); d.text(214, y + 36, f"Cost \u20a6{cost:,}", 14, 0, INK, 170); d.text(214, y + 57, f"{n} replies", 14, 0, INK, 170)
    d.text(214, y + 84, f"\u20a6{cost//n:,} a reply", 16, 1, ROYAL if k == "C" else NAVY, 170); y += 114
end(d, y + 6, "The advert was the same. Only the letter in the corner changed.")

# 1.2
d = D("one-letter-three-lists", "One letter, three lists"); y = d.y
for s, n in (("Strangers", 3), ("Asked the price once", 24), ("Bought before", 61)):
    d.text(20, y + 6, s, 14.5, 1, NAVY, 300); d.add(R(20, y + 16, n * 5, 30, GOLD if n == 61 else STEEL, 0, NAVY, 1)); d.text(28 + n * 5, y + 37, str(n), 16, 1, NAVY, 50); y += 72
end(d, y + 8, "Replies from every 1,000 letters.")

# 1.3
d = D("the-fourth-sale", "The fourth sale begins to pay"); y = d.y + 22; b = y + 210
X = lambda n: 62 + n * 24; Y = lambda v: y + 150 - v * .1
d.add(P(f"M{X(0)} {y:g}V{b:g}", s=NAVY, sw=1.4)); hline(d, X(0), Y(0), 380); d.text(20, y - 8, "Profit, in thousands of naira", 12.5, 0, MUTED, 300)
d.add(P(f"M{X(0)} {Y(-500):g}L{X(10/3):g} {Y(0):g}V{Y(0):g}H{X(0)}z", "#ecdcdc")); d.add(P(f"M{X(0)} {Y(-500):g}L{X(13)} {Y(1450):g}", s=ROYAL, sw=3))
for v in (-500, 0, 500, 1000): d.text(56, Y(v) + 4, f"{v:,}".replace("-", "\u2212"), 12, 0, INK, 50, "end")
for n in (4, 10, 12): d.add(C(X(n), Y(n * 150 - 500), 5, WHITE if n == 4 else GOLD, NAVY))
d.text(X(4) + 10, Y(100) + 3, "4 sales: +100", 13.5, 1, NAVY, 130); d.text(X(10) - 10, Y(1000) - 4, "A, 10 sales: 1,000", 13.5, 1, NAVY, 170, "end"); d.text(X(12) - 10, Y(1300) - 4, "B, 12 sales: 1,300", 13.5, 1, NAVY, 170, "end")
d.text(X(3), Y(-420), "Loss", 14, 1, RED, 60)
for n in range(0, 13, 2): d.text(X(n) + (8 if n == 0 else 0), Y(0) + 17, str(n), 12, 0, INK, 30, "middle")
d.text(380, Y(0) + 34, "sales", 12.5, 0, MUTED, 60, "end")
end(d, b + 26, "Each sale brings \u20a6150,000. The advert cost \u20a6500,000.")

# 2.1
d = D("four-jobs-one-line", "Four jobs in one line"); y = d.y + 10
rows = (("Attention Ibadan shop owners:", 1), ("your generator", 2), ("could be costing you", 3), ("\u20a660,000 a month", 4))
d.rect(20, y - 10, 360, 176, WHITE, NAVY)
for i, (s, n) in enumerate(rows):
    yy = y + 22 + i * 39; d.text(36, yy, s, 19, 1, NAVY, 310); w = width(s, 19, 1); d.add(P(f"M36 {yy+7:g}h{w:g}", s=GOLD, sw=2.4)); d.dot(36 + w + 18, yy - 6, n, r=11.5)
y += 196
for n, h, s in ((1, "Who", "Others may pass by."), (2, "What", "A thing she pays for each day."), (3, "How sure", "He has not seen her bill."), (4, "How much", "A sum she can check.")):
    d.dot(32, y - 5, n, r=11.5); d.text(52, y, h, 14.5, 1, NAVY, 90); d.text(142, y, s, 14, 0, INK, 240); y += 29
d.save(y - 18)

# 2.2
d = D("the-more-she-knows", "The more she knows, the sooner you ask"); y = d.y + 22; b = y + 250; axes(d, y, b, "More direct", 34)
pts = ((66, 222, "Story"), (100, 188, "Proclamation"), (158, 148, "Big secret"), (212, 108, "Problem and solution"), (288, 66, "Promise"), (346, 26, "Offer"))
d.add(dash("M" + "L".join(f"{x} {y+q:g}" for x, q, _ in pts), STEEL, 2))
for i, (x, q, s) in enumerate(pts):
    d.add(C(x, y + q, 6.5, GOLD, NAVY)); left = i >= 3
    d.text(x - 12 if left else x + 13, y + q + (-2 if left else 9), s, 14, 1, NAVY, 180, "end" if left else "start")
for x, a, s in ((34, "start", "Unaware"), (207, "middle", "Knows the problem"), (380, "end", "Wants it now")): d.text(x, b + 20, s, 13, 0, INK, 150, a)
d.save(b + 22)

# 2.3
d = D("one-in-ten-gives-up", "One in ten gives up at every step"); y = d.y + 22; b = y + 200; axes(d, y, b, "Still trying, of 100 willing people"); f = lambda n: 100 * .9 ** n; X = lambda n: 56 + n * 42; Y = lambda v: b - v * 1.72
for n in range(8):
    v = f(n); c = GOLD if n in (3, 7) else STEEL; d.add(R(X(n) - 6, Y(v), 32, b - Y(v), c, 0, NAVY, 1)); d.text(X(n) + 10, Y(v) - 7, f"{v:.0f}", 14, 1, NAVY, 40, "middle"); d.text(X(n) + 10, b + 18, str(n), 13, 0, INK, 30, "middle")
d.text(380, b + 36, "steps to reply", 12.5, 0, MUTED, 140, "end")
end(d, b + 62, "Three steps: name, number, send. Seven steps: the website with Form B.")

# 3.1
parts = (("Why he writes, and what for", "Dear Sir: Complying with the request which you made of me when I saw you at your residence a few days ago, I now submit in writing an appeal for a library building for our institution."), ("Who will use it", "We have 1100 students, 86 officers and instructors, together with their families, and about 200 coloured people living near the school, all of whom would make use of the library building."), ("What is missing", "We have over 12,000 books, periodicals, etc., gifts from our friends, but we have no suitable place for them, and we have no suitable reading-room."), ("Who else will gain", "Our graduates go to work in every section of the South, and whatever knowledge might be obtained in the library would serve to assist in the elevation of the whole Negro race."), ("The cost, and what it will also do", "Such a building as we need could be erected for about $20,000. All of the work for the building, such as brickmaking, brick-masonry, carpentry, blacksmithing, etc., would be done by the students. The money which you would give would not only supply the building, but the erection of the building would give a large number of students an opportunity to learn the building trades, and the students would use the money paid to them to keep themselves in school. I do not believe that a similar amount of money often could be made go so far in uplifting a whole race."), ("The close", "If you wish further information, I shall be glad to furnish it."))
d = D("where-the-words-went", "Where the words went"); y = d.y; tot = 0
for s, t in parts:
    n = len(t.split()); tot += n; d.text(20, y + 6, s, 14, 1, NAVY, 340); d.add(R(20, y + 14, n * 2.9, 20, GOLD if n > 60 else STEEL, 0, NAVY, 1)); d.text(27 + n * 2.9, y + 30, str(n), 14.5, 1, NAVY, 40); y += 52; print("  ", n, s)
print("   total", tot); end(d, y + 6, f"{tot} words, and one gift of $20,000.")

# 3.2
d = D("if-you-stop-at-two", "If you stop after two messages"); y = d.y + 22; b = y + 170; axes(d, y, b, "Buyers who said yes at this message", 30)
for i, n in enumerate((6, 9, 8, 6, 5, 4, 2)):
    x = 42 + i * 48 + (12 if i > 1 else 0); d.add(R(x, b - n * 16, 34, n * 16, GOLD if i < 2 else STEEL, 0, NAVY, 1)); d.text(x + 17, b - n * 16 - 7, str(n), 14.5, 1, NAVY, 30, "middle"); d.text(x + 17, b + 18, str(i + 1), 13, 0, INK, 30, "middle")
d.add(dash(f"M137 {y+4:g}V{b+22:g}", RED, 1.6)); d.text(212, y + 14, "25 buyers still to come", 14, 1, RED, 175); d.text(380, b + 36, "message", 12.5, 0, MUTED, 80, "end")
end(d, b + 62, "15 of the 40 bought at the first or second message.")

# 3.3
d = D("who-is-still-watching", "Who is still watching?"); y = d.y + 22; b = y + 200; axes(d, y, b, "Viewers left, of 100"); X = lambda m: 44 + m * 27; Y = lambda v: b - v * 1.9; v = (100, 74, 60, 51, 45, 39, 33, 28, 24, 20, 17, 15, 14)
d.add(P("M" + "L".join(f"{X(i)} {Y(q):g}" for i, q in enumerate(v)), s=ROYAL, sw=3))
for m, c in ((4, GOLD), (10, RED)): d.add(dash(f"M{X(m)} {b:g}V{Y(v[m]):g}", c, 1.8)); d.add(C(X(m), Y(v[m]), 5, WHITE, NAVY))
d.text(X(4) + 8, Y(45) - 26, "Price told here:", 13.5, 0, INK, 130); d.text(X(4) + 8, Y(45) - 9, "45 hear it", 14.5, 1, NAVY, 120); d.text(380, Y(17) - 32, "Price told here:", 13.5, 0, INK, 130, "end"); d.text(380, Y(17) - 15, "17 hear it", 14.5, 1, RED, 120, "end")
for m in range(0, 13, 2): d.text(X(m), b + 18, str(m), 13, 0, INK, 30, "middle")
d.text(380, b + 36, "minutes", 12.5, 0, MUTED, 80, "end"); d.save(b + 36)

# 4.1
d = D("nine-tests-two-winners", "Nine tests, two winners"); y = d.y + 22; b = y + 210; axes(d, y, b, "Cost of winning one customer, in naira", 52); X = lambda i: 60 + i * 33; Y = lambda v: b - (v - 3000) * .04
t = (6900, 6300, 4800, 5600, 7400, 5100, 3900, 4700, 4200); cur = 6000; p = f"M{X(0)-8} {Y(cur):g}"
for i, q in enumerate(t, 1):
    if q < cur: p += f"H{X(i)}V{Y(q):g}"; cur = q
d.add(P(p + "H380", s=ROYAL, sw=3)); cur = 6000
for i, q in enumerate(t, 1): d.add(C(X(i), Y(q), 6, GOLD if q < cur else WHITE, NAVY if q < cur else GREY)); cur = min(cur, q); d.text(X(i), b + 18, str(i), 13, 0, INK, 20, "middle")
for q in (4000, 6000, 8000): d.text(46, Y(q) + 4, f"{q:,}", 12, 0, INK, 44, "end")
d.text(X(3) - 10, Y(4800) + 20, "\u20a64,800", 14, 1, NAVY, 70, "end"); d.text(X(7) - 10, Y(3900) + 16, "\u20a63,900", 14, 1, NAVY, 70, "end"); d.text(380, b + 36, "test", 12.5, 0, MUTED, 60, "end")
d.add(P(f"M20 {b+56:g}h26", s=ROYAL, sw=3)); d.text(54, b + 61, "The control", 14, 0, INK, 110); d.add(C(178, b + 56, 6, WHITE, GREY)); d.text(190, b + 61, "Lost", 14, 0, INK, 60); d.add(C(252, b + 56, 6, GOLD, NAVY)); d.text(264, b + 61, "New control", 14, 0, INK, 110); d.save(b + 62)

# 4.2
d = D("the-second-order", "The second order pays for the advert"); y = d.y + 22; X = lambda n: 60 + n * 26; Y = lambda v: y + 186 - v * 5.6; b = Y(-5) + 8
d.add(P(f"M{X(0)-6} {y:g}V{b:g}", s=NAVY, sw=1.4)); hline(d, X(0) - 6, Y(0), 380); d.text(20, y - 8, "What she has brought, in thousands of naira", 12.5, 0, MUTED, 340); p = f"M{X(0)} {Y(-5):g}"
for n in range(1, 13): p += f"H{X(n)}V{Y(3*n-5):g}"
d.add(P(p, s=ROYAL, sw=2.6))
for n in (0, 1, 2, 12): v = 3 * n - 5; d.add(C(X(n), Y(v), 5, GOLD if n == 2 else WHITE, NAVY))
d.text(X(0) + 2, Y(17), "2 orders: +1", 14, 1, NAVY, 120); d.add(P(f"M{X(2)} {Y(16):g}V{Y(1)-6:g}", s=GREY, sw=1.2)); d.text(X(12) - 12, Y(31) + 5, "12 orders: +31", 14, 1, NAVY, 130, "end"); d.text(X(1) + 10, Y(-2) + 14, "1 order: \u22122", 13.5, 1, RED, 120)
for v in (0, 10, 20, 30): d.text(48, Y(v) + 4, str(v), 12.5, 0, INK, 30, "end")
for n in (6, 8, 10, 12): d.text(X(n), Y(0) + 17, str(n), 12.5, 0, INK, 30, "middle")
d.text(380, Y(0) + 34, "orders", 12.5, 0, MUTED, 60, "end"); d.save(b + 4)

# 4.3
d = D("what-free-cost", "What \u201cfree\u201d cost"); y = d.y + 22; b = y + 190; axes(d, y, b, "Paid so far")
for i, v in enumerate((1500, 26500, 51500, 76500)):
    x = 58 + i * 82; h = v / 430; d.add(R(x, b - h, 36, h, RED, 0, NAVY, 1)); d.text(x + 18, b - max(h, 16) - 8, f"\u20a6{v:,}", 13.5, 1, RED, 80, "middle"); h = 6500 / 430; d.add(R(x + 40, b - h, 26, h, STEEL, 0, NAVY, 1)); d.text(x + 32, b + 18, ("Day 1", "Month 1", "Month 2", "Month 3")[i], 13, 0, INK, 80, "middle")
d.add(R(20, b + 38, 14, 14, RED) + R(20, b + 62, 14, 14, STEEL, 0, NAVY, 1)); d.text(42, b + 50, "\u201cFREE tea! Only pay delivery!\u201d", 14, 0, INK, 330); d.text(42, b + 74, "\u201c\u20a66,500 for a month\u2019s supply. No subscription.\u201d", 14, 0, INK, 340); d.save(b + 74)
