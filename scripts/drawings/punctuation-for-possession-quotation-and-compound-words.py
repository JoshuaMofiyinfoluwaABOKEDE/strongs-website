"""Lesson pictures for Punctuation for Possession, Quotation and Compound Words. Run: python3 scripts/drawings/punctuation-for-possession-quotation-and-compound-words.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("punctuation-for-possession-quotation-and-compound-words")


def big(d, x, y, parts, size=26):
    """Large words; parts marked 1 stand on gold. Returns the x where they end."""
    for s, g in parts:
        k = len(s) - len(s.lstrip()); x += k * size * .27; s = s.lstrip()
        if not s: continue
        w = width(s, size, 1)
        if g: d.add(R(x - 1, y - size * .95, w + 2, size * 1.3, GOLD))
        d.text(x, y, s, size, 1, NAVY, 390); x += w
    return x


def span(d, x1, x2, y, c=NAVY):
    d.add(P(f"M{x1:g} {y:g}v8H{x2:g}v-8", s=c, sw=2))


d = D("where-the-mark-stands", "Where does the mark stand?"); y = d.y + 24
for own, n, add, why in (("teacher", "one owner", "\u2019s", "No s at the end: add the mark and an s."), ("teachers", "many owners", "\u2019", "It ends in s: add only the mark."), ("children", "many owners", "\u2019s", "Many, but no s at the end: add both.")):
    x = big(d, 20, y, ((own, 0), (add, 1))); d.text(380, y - 4, n, 14, 0, MUTED, 120, "end"); d.text(20, y + 28, why, 14, 0, INK); hline(d, 20, y + 42, 380, "#b8c0ca", .9); y += 82
end(d, y - 26, "It is not \u201cone or many?\u201d that decides. It is the last letter of the owner.")

d = D("one-wedding-two-phones", "One wedding, two phones"); y = d.y + 28
x = big(d, 20, y, (("Tunde and Kemi", 0), ("\u2019s", 1)), 21); d.text(x + 8, y, "wedding", 18, 0, INK); span(d, 20, x, y + 14); d.text(20, y + 44, "One pair, one mark, one wedding.", 14, 0, INK); y += 100
x = big(d, 20, y, (("Tunde", 0), ("\u2019s", 1)), 21); span(d, 20, x, y + 14); d.text(x + 8, y, "and", 18, 0, INK); x2 = x + 50; x = big(d, x2, y, (("Kemi", 0), ("\u2019s", 1)), 21); span(d, x2, x, y + 14); d.text(x + 8, y, "phones", 18, 0, INK); d.text(20, y + 44, "Two owners, two marks, two phones.", 14, 0, INK)
end(d, y + 74, "Ask how many things there are. Then give each owner, or each pair, a mark.")

d = D("the-letter-that-fell-out", "The letter that fell out"); y = d.y + 24
for a, g, b, r in (("it ", "i", "s", "it\u2019s"), ("do n", "o", "t", "don\u2019t"), ("they ", "a", "re", "they\u2019re")):
    x = big(d, 20, y, ((a, 0), (g, 1), (b, 0)), 24); d.arrow(f"M190 {y-8:g}h40"); big(d, 248, y, ((r, 0),), 24); y += 50
y += 14; big(d, 20, y, (("egg\u2019s", 0),), 24); d.add(P(f"M16 {y-9:g}H{24+width('egg\u2019s', 24, 1):g}", s=RED, sw=2.4)); y = d.text(120, y - 10, "What fell out? Nothing. Who owns it? Nobody. Then it is only \u201ceggs\u201d.", 14.5, 0, RED, 262)
end(d, y + 14, "Gold: the letter that is lost. The mark stands exactly where it was.")

d = D("a-sentence-with-an-interruption", "One sentence, interrupted"); y = d.y
y = sheet(d, y, "{h1:\u201cIf} the rain {h2:stops,\u201d} said the {h3:pastor,} {h4:\u201cwe} will continue {h5:outside.\u201d}", 20, 1.7)
end(d, notes(d, y + 4, "The marks open just before the first spoken word.", "A comma, inside, where he paused.", "Another comma: he is about to go on.", "A small w. It is still the same sentence.", "His full stop, so it stays inside."))

d = D("whose-full-stop", "Whose full stop is it?"); y = d.y + 6
for h, a, b in (("British style", "\u201ca death trap\u201d", "."), ("American style", "\u201ca death trap", ".\u201d")):
    d.text(20, y + 6, h, 14.5, 1, NAVY); d.text(20, y + 34, "The report called the road", 16, 0, INK); x = big(d, 20, y + 66, ((a, 0), (b, 1)), 23); y += 100
d.text(20, y + 6, "Both styles", 14.5, 1, NAVY); d.text(20, y + 34, "Did the minister really say", 16, 0, INK); big(d, 20, y + 66, (("\u201cno more strikes\u201d", 0), ("?", 1)), 23)
end(d, y + 100, "The question is yours, not the minister\u2019s. So the mark stands outside, on both sides of the Atlantic.")

d = D("the-whole-and-the-part", "The whole and the part"); y = d.y + 8
def lean(x, y, s, size=16.5): d.add(f'<g transform="translate({x} {y:g}) skewX(-12)">' + T(0, 0, s, size, 1, NAVY) + "</g>")
for k, w, p, q in (("a hymnal", "Songs of Praise", "a hymn", "\u201cAmazing Grace\u201d"), ("a book", "The Story of Our Town", "a chapter", "\u201cThe Year of the Flood\u201d"), ("a newspaper", "The Morning Post", "an article", "\u201cBridge Opens at Last\u201d")):
    d.add(R(20, y, 360, 92, MIST, 0, NAVY, 1.3)); lean(34, y + 26, w); d.text(366, y + 25, k, 13.5, 0, MUTED, 120, "end"); d.add(R(48, y + 40, 318, 40, WHITE, 0, NAVY, 1.1)); d.text(60, y + 65, q, 15.5, 1, NAVY, 210); d.text(356, y + 65, p, 13.5, 0, MUTED, 90, "end"); y += 104
end(d, y + 14, "In handwriting, underline what leans here. The Bible and its books need neither.")

d = D("which-words-hold-hands", "Which words hold hands?"); y = d.y + 28
for ps, a, b, n in ((("a ", "man-eating", " fish"), 1, 2, "Get out of the water."), (("a man ", "eating fish", ""), 1, 2, "Do not disturb his lunch.")):
    x = 20; xs = []
    for i, s in enumerate(ps): xs.append(x); x = big(d, x, y, ((s, i == 1 and "-" in s),), 24)
    span(d, xs[1], xs[2], y + 14); d.text(20, y + 48, n, 14.5, 0, INK); y += 96
hline(d, 20, y - 30, 380, "#b8c0ca", 1)
big(d, 20, y, (("a two-day", 1), (" workshop", 0)), 19); d.text(20, y + 24, "before the noun: tied together, and \u201cday\u201d is singular", 13.5, 0, INK); y += 62
big(d, 20, y, (("The workshop lasts two days.", 0),), 17); d.text(20, y + 24, "after the noun: free, and \u201cdays\u201d is plural", 13.5, 0, INK)
end(d, y + 54)

d = D("sign-or-resign", "Is he staying, or going?"); y = d.y
y = table(d, y + 4, ("With the hyphen", "Without it"), (("The coach will {h:re-sign.} / {m:He signs again. He stays.}", "The coach will {b:resign.} / {m:He goes.}"), ("We must {h:re-cover} the chair. / {m:It needs new cloth.}", "We must {b:recover} the chair. / {m:Somebody has stolen it.}"), ("Let us {h:re-form} the choir. / {m:Call them all together again.}", "Let us {b:reform} the choir. / {m:They have been singing badly.}")), (20, 208), 15)
end(d, y + 4, "Say the first of each pair slowly: re, and then sign. You can hear the hyphen.")

d = D("three-passes", "Three passes, seven faults"); y = d.y + 6
for h, n, fs in (("1  Apostrophes", 4, ("Childrens \u2192 Children\u2019s", "Pastor James\u2019 \u2192 Pastor James\u2019s", "the Adeyemi\u2019s family \u2192 the Adeyemi family", "Refreshment\u2019s \u2192 Refreshments")), ("2  Quotation marks and titles", 2, ("\u2018Jesus loves me\u2019 \u2192 \u201cJesus Loves Me\u201d", "\u201cLet the little\u2026\u201d \u2192 \u201cLet the Little\u2026\u201d")), ("3  Hyphens", 1, ("newly-renovated \u2192 newly renovated",))):
    d.text(20, y + 6, h, 15, 1, NAVY)
    for i in range(n): d.add(R(300 + i * 20, y - 7, 16, 16, GOLD, 0, NAVY, 1))
    y += 30
    for s in fs: d.text(34, y, s, 14, 0, INK, 344); y += 22
    y += 14
end(d, y, "One reading for everything would have found perhaps four of them.")
