"""Lesson pictures for Book Writing and Self-Publishing. Run: python3 scripts/drawings/book-writing-and-self-publishing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("book-writing-and-self-publishing")

d = D("a-promise-in-three-parts", "A promise in three parts"); y = d.y
y = sheet(d, y, "This book helps {h1:Christian women in their twenties and thirties who carry hurt from family members} to {h2:forgive from the heart,} through {h3:clear Bible teaching, honest stories shared with permission, and a short practical exercise} at the end of each chapter.", 15.5)
end(d, notes(d, y + 6, "The reader", "The change", "What the book offers", size=14.5) - 6)

d = D("two-books-from-the-side", "Two books, from the side"); y = d.y + 20; k = 7.4
for mm, p, s, x in ((17, 300, "about 17 mm", 40), (7, 120, "about 7 mm", 230)):
    w, H = mm * k, 210
    d.add(R(x, y, w, H, WHITE, 0, NAVY, 2) + R(x, y, 4, H, ROYAL) + R(x + w - 4, y, 4, H, ROYAL) + "".join(P(f"M{x+4+i*(w-8)/(p/12):.1f} {y+3}V{y+H-3}", s="#b8c0ca", sw=.7) for i in range(1, int(p / 12)))); d.add(P(f"M{x} {y}h{w}v{H}h-{w}z", s=NAVY, sw=2))
    d.text(x + w / 2, y + H + 26, f"{p} pages", 15, 1, NAVY, 130, "middle"); d.text(x + w / 2, y + H + 46, s, 14, 0, INK, 130, "middle")
end(d, y + 280, "The same teaching: a 300-page book, and a 12-session workbook.")

d = D("six-chapters-one-promise", "Six chapters, one promise"); y = d.y + 14
d.add(R(20, y - 4, 360, 34, CREAM, 0, NAVY, 1.3)); d.text(200, y + 18, "from the wound to freedom", 15.5, 1, NAVY, 340, "middle"); y0 = y + 30
for i, s in enumerate(("The wound that stays", "What forgiveness is not", "Forgiven people forgive", "Forgiving family", "When trust must be rebuilt", "Living free", "Church discipline")):
    q = y0 + 30 + i * 34; out = i == 6
    d.add(P(f"M36 {y0}V{q-5}H52", s=NAVY if not out else GREY, sw=1.4) if not out else P(f"M36 {y0+30+5*34}V{q-5}H52", s=GREY, sw=1.2).replace("<path", '<path stroke-dasharray="4 4"'))
    if out: e = 62 + width(s, 15); d.text(62, q, s, 15, 0, RED, 220, strike=1); d.text(e + 14, q, "another book", 14, 1, RED, 130)
    else: d.text(62, q, f"{i+1}   {s}", 15, 0, INK, 300)
end(d, y0 + 30 + 6 * 34 + 24)

d = D("three-ways-to-forty-thousand", "Three ways to 40,000 words"); y = d.y + 26; H = 220
q, X, Y = line(d, y, ((0, 0), (10, 40)), [(i, str(i)) for i in (0, 5, 10, 15, 20, 25)], H, (0, 28), (0, 42), ((40, "40,000"), (20, "20,000")), c=GOLD, x0=72)
line(d, y, ((0, 0), (16, 40)), (), H, (0, 28), (0, 42), c=ROYAL, x0=72, axes=0); line(d, y, ((0, 0), (26.7, 40)), (), H, (0, 28), (0, 42), c=NAVY, x0=72, axes=0)
for v, s in ((10, "10"), (16, "16"), (26.7, "27")): d.text(X(v), Y(40) - 12, s, 15, 1, NAVY, 40, "middle")
d.text(222, q - 6, "weeks", 13, 0, MUTED, 80, "middle")
end(d, key(d, q + 22, (GOLD, "1,000 words, four times a week"), (ROYAL, "500 words, five times a week"), (NAVY, "300 words, five times a week")) - 8)

d = D("mama-nkechi-marked", "A chapter opening, marked"); y = d.y
y = sheet(d, y, "{h1:For three years Mama Nkechi prayed for her son in prison.} She prayed at dawn, at noon, {h2:on her knees on the cold floor of the church at Onitsha.} Nothing seemed to change. {h3:Then, one Thursday in March, a letter came} \u2026 {h4:If you have ever prayed and heard only silence, this chapter is for you.}", 15, head="When Heaven Seems Silent")
end(d, notes(d, y + 6, "A person", "A place", "Something has happened", "The reader", size=14.5) - 6)

d = D("the-journey-of-a-manuscript", "The journey of a manuscript"); y = d.y + 12; k = 21; Y = lambda v: y + (v - 1897) * k
d.add(P(f"M84 {Y(1897)}V{Y(1921)}", s=NAVY, sw=2)); d.add("".join(P(f"M80 {Y(v)}h8", s=NAVY, sw=1) for v in range(1897, 1922)))
for v, s, c in ((1897, "He signs his preface at Oyo.", GOLD), (1899, "Sent to a publisher in England.", STEEL), (1900, "It \u201ccannot be found\u201d.", RED), (1901, "The author dies.", RED), (1908, "His brother writes the book again, from the notes and rough copies.", STEEL), (1916, "It sails. The ship is captured.", RED), (1918, "It arrives. There is no paper: the war.", RED), (1921, "The book is printed.", GOLD)):
    r = {1900.6: 1900, 1902: 1901}.get(v, v)
    if v != 1908: d.add(C(84, Y(r), 6, c, NAVY)); d.text(70, Y(v) + 5, str(int(r)), 14, 1, NAVY, 60, "end")
    else: d.add(P(f"M96 {Y(1902)+6}V{Y(1915)}", s=GOLD, sw=2.5))
    d.text(108, Y(v) + 5, s, 14.5, 1 if c == GOLD else 0, NAVY if c == GOLD else INK, 274)
end(d, Y(1921) + 28)

d = D("one-out-and-one-moved", "One out, and one moved"); y = d.y + 12
for t, s in (("The draft", (1, 2, 3, 4, 5, 6, 7)), ("The new order", (2, 1, 3, 4, 5, 6))):
    d.text(20, y + 4, t, 15, 1, NAVY); y += 18
    for i, n in enumerate(s): d.add(R(20 + i * 52, y, 46, 58, GOLD if n == 2 else WHITE if n == 7 else STEEL, 0, RED if n == 7 else NAVY, 1.3)); d.text(43 + i * 52, y + 36, str(n), 19, 1, RED if n == 7 else NAVY, 40, "middle")
    if len(s) == 7: d.add(P(f"M332 {y}l46 58M378 {y}l-46 58", s=RED, sw=2))
    y += 98
end(d, key(d, y - 12, (GOLD, "What forgiveness is not"), (WHITE, "Church discipline: saved for another book")) - 8)

d = D("eight-readers-three-messages", "Eight readers, three messages"); y = d.y + 10
for s, n, p in (("Session 4 confused me", 5, (0, 1, 3, 5, 6)), ("The weekly tasks helped most", 6, (0, 2, 3, 4, 6, 7)), ("What if I have no income?", 3, (2, 5, 7))):
    d.text(20, y + 5, s, 14.5, 1, NAVY, 300); d.text(380, y + 5, f"{n} of 8", 14.5, 1, OCHRE, 70, "end")
    for i in range(8): d.add(R(20 + i * 45.4, y + 16, 40, 30, GOLD if i in p else WHITE, 0, NAVY, 1.1))
    y += 76
end(d, y - 12, "Each box is one reader. Gold means \u201cI said this.\u201d")

d = D("where-is-page-87", "Where is page 87?"); y = d.y + 4; w = 360
for t, a, n, u in (("In print", 87, 160, "page"), ("On a phone", 214, 390, "screen"), ("On a phone, with large letters", 341, 620, "screen")):
    d.text(20, y + 6, t, 14.5, 1, NAVY, 300); b = n / 620 * w; d.add(R(20, y + 16, b, 26, STEEL, 0, NAVY, 1.1)); x = 20 + a / 620 * w; d.add(R(x - 2, y + 11, 5, 36, RED)); d.text(x, y + 64, f"{u} {a} of {n}", 14, 0, INK, 160, "middle"); y += 90
end(d, y - 10, "The red mark is the same paragraph each time.")

d = D("company-a-and-company-b", "Six questions for two companies"); y = d.y + 4
end(d, table(d, y, ("The question", "Company A", "Company B"), (("What do you provide?", "{r:\u201cFull publishing\u201d}", "Edit, proofread, cover, layout, ISBN"), ("The prices?", "{r:One large sum}", "Each job listed"), ("Which rights?", "{r:All, for ten years}", "Print only"), ("Will I get my files?", "{r:No answer}", "Yes"), ("May I ask your authors?", "{r:No answer}", "Yes, two of them"), ("The promise?", "{r:A bestseller}", "A book")), (20, 150, 266), 14) - 6)

d = D("the-cover-laid-flat", "The cover, laid flat"); y = d.y + 6; H = 226; W = 160; s = 18
d.add(R(20, y, W, H, WHITE, 0, NAVY, 1.6) + R(20 + W, y, s, H, STEEL, 0, NAVY, 1.6) + R(20 + W + s, y, W, H, PALE, 0, NAVY, 1.6))
fx = 20 + W + s + W / 2; d.text(fx, y + 62, "KEEP THE", 20, 1, NAVY, 150, "middle"); d.text(fx, y + 88, "SHOP OPEN", 20, 1, NAVY, 150, "middle"); d.add(R(fx - 22, y + 112, 44, 58, NAVY) + R(fx - 18, y + 116, 26, 54, GOLD)); d.text(fx, y + 206, "Ladi Pam", 14.5, 1, NAVY, 130, "middle")
d.add("".join(R(34, y + 26 + i * 10, 132 if i % 5 != 4 else 80, 3, GREY) for i in range(9)) + "".join(R(34, y + 134 + i * 10, 132 if i < 2 else 90, 3, GREY) for i in range(3)) + R(112, y + 180, 54, 34, WHITE, 0, NAVY, 1) + "".join(R(116 + i * 3.4, y + 184, 1 + i % 3 * .7, 22, NAVY) for i in range(14)))
d.add(f'<g transform="translate({20+W+s/2-4.5} {y+36}) rotate(90)">' + T(0, 0, "KEEP THE SHOP OPEN", 10.5, 1, NAVY) + "</g>")
for n, a, b in ((1, 372, 38), (2, 372, 196), (3, 189, 18), (4, 28, 14), (5, 28, 122), (6, 96, 196)): d.dot(a - (6 if n < 3 else 0), y + b, n, r=11)
end(d, notes(d, y + H + 28, "The title, readable from far away", "The author\u2019s name", "The spine", "The description: 120 to 180 words", "About the author: two or three sentences", "The barcode, with the ISBN", size=14.5) - 6)

d = D("the-price-of-one-copy", "The price of one copy"); y = d.y + 14; H = 210
off = tuple((n, 300 / n + .9) for n in (45, 50, 60, 70, 83, 100, 130, 170, 230, 300, 400, 500, 650, 800, 1000))
q, X, Y = line(d, y, ((0, 4.5), (1000, 4.5)), [(v, f"{v:,}") for v in (0, 250, 500, 750, 1000)], H, (0, 1000), (0, 7.8), ((2, "\u20a62,000"), (4, "\u20a64,000"), (6, "\u20a66,000")), c=GOLD, x0=72, x1=366)
d.add(P("M" + "L".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in off), s=ROYAL, sw=2.8)); d.add(C(X(83), Y(4.5), 6, WHITE, RED)); d.text(X(83) + 12, Y(4.5) - 12, "about 83 copies", 14, 1, RED, 140)
d.text(219, q - 6, "copies printed", 13, 0, MUTED, 120, "middle")
end(d, key(d, q + 22, (ROYAL, "A press: \u20a6300,000 to set up, then \u20a6900 each"), (GOLD, "On demand: \u20a64,500 each, always")) - 8)

d = D("where-four-thousand-naira-goes", "Where \u20a64,000 goes"); y = d.y + 4
for t, ps in (("Sold at church", ((1800, STEEL), (2200, GOLD))), ("Sold in a bookshop", ((1600, WHITE), (1800, STEEL), (600, GOLD)))):
    d.text(20, y + 6, t, 14.5, 1, NAVY); x = 20
    for v, c in ps: b = v * .09; d.add(R(x, y + 16, b, 44, c, 0, NAVY, 1.2)); d.text(x + b / 2, y + 43, f"\u20a6{v:,}", 14 if v > 700 else 13, 1, NAVY, 100, "middle"); x += b
    y += 88
end(d, key(d, y - 4, (WHITE, "The shop\u2019s discount (40%)"), (STEEL, "Printing"), (GOLD, "Left for the author")) - 8)

d = D("what-a-reader-needs-to-know", "What a reader needs to know"); y = d.y
y = sheet(d, y, "For three years I\u2019ve met young women carrying wounds from family. Free Indeed is {h2:six short chapters} on {h1:forgiving from the heart,} {h:with an exercise after each.} It launches at {h3:Grace Chapel, Enugu, on Saturday 12 June at 4 p.m.} Copies are {h4:\u20a64,000, or \u20a63,000 each for groups of ten.} {h5:Details:} \u2026", 15)
end(d, notes(d, y + 6, "What it is about", "What you will get", "Where and when", "The price", "How to ask", size=14.5) - 6)

d = D("two-years-of-one-book", "Two years of one book"); y = d.y + 10; H = 180; b = y + H
v = (210, 60, 25, 12, 48, 10, 14, 62, 8, 40, 10, 9, 55, 12, 36, 10, 70, 9, 42, 11, 34, 58, 12, 46); conf = (4, 7, 9, 12, 14, 16, 18, 20, 21, 23)
d.add(P(f"M26 {b:g}H384", s=NAVY, sw=1.4))
for i, n in enumerate(v): h = n * .8; d.add(R(28 + i * 14.7, b - h, 11.5, h, NAVY if i == 0 else GOLD if i in conf else STEEL, 0, NAVY, .9))
d.text(46, b - 210 * .8 + 14, "210 at the launch", 14, 1, NAVY, 160)
for m in (1, 6, 12, 18, 24): d.text(34 + (m - 1) * 14.7, b + 18, str(m), 13, 0, INK, 30, "middle")
d.text(205, b + 38, "month", 13, 0, MUTED, 80, "middle"); print("conference copies", sum(v[i] for i in conf), "of", sum(v))
end(d, key(d, b + 64, (GOLD, "Months when the author spoke somewhere"), (STEEL, "Other months")) - 8)
