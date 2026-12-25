"""Lesson pictures for Spelling for Writers. Run: python3 scripts/drawings/spelling-for-writers-rules-patterns-and-problem-words.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("spelling-for-writers-rules-patterns-and-problem-words")


def tiles(d, x, y, word, marks="", w=27, h=34):
    """One tile for each letter. marks: g gold, x struck out, o hardly heard, b blue, . plain."""
    for i, c in enumerate(word):
        m = marks[i] if i < len(marks) else "."; f = {"g": GOLD, "b": STEEL}.get(m, WHITE)
        d.add(f'<rect x="{x:g}" y="{y:g}" width="{w-2}" height="{h}" fill="{f}" stroke="{RED if m in "xo" else NAVY}" stroke-width="1.2"' + (' stroke-dasharray="4 3"' if m == "o" else "") + "/>")
        d.text(x + w / 2 - 1, y + h / 2 + 6.5, c, 17, 1, RED if m in "xo" else NAVY, 40, "middle")
        if m == "x": d.add(P(f"M{x+3:g} {y+h-4:g}L{x+w-5:g} {y+4:g}", s=RED, sw=2))
        x += w
    return x


d = D("one-sound-six-coats", "One sound, six coats"); y = d.y + 8
for w, m in (("see", ".gg"), ("sea", ".gg"), ("field", ".gg.."), ("receive", "...gg.."), ("people", ".gg..."), ("machine", "....g..")): tiles(d, 20, y, w, m); y += 44
end(d, y + 12, "Say them one after another. Your mouth does the same thing six times, and your pen never does.")

d = D("two-standards", "Two standards"); y = d.y + 8
d.text(20, y, "British", 14.5, 1, NAVY); d.text(214, y, "American", 14.5, 1, NAVY); y += 12
for a, ma, b, mb in (("colour", "....g.", "color", ""), ("centre", "....gg", "center", "....gg"), ("travelled", "......g..", "traveled", ""), ("organise", "......g.", "organize", "......g."), ("defence", ".....g.", "defense", ".....g."), ("cheque", "...ggg", "check", "...gg")): tiles(d, 20, y, a, ma, 20, 30); tiles(d, 214, y, b, mb, 20, 30); y += 40
end(d, y + 12, "Neither column is wrong. A page with some words from each of them is.")

d = D("a-net-with-holes", "A net with holes"); y = d.y
y = table(d, y + 4, ("Typed", "Meant", "The checker"), (("teh", "the", "{h:caught}"), ("recieve", "receive", "{h:caught}"), ("seperate", "separate", "{h:caught}"), ("commitee", "committee", "{h:caught}"), ("{r:their} is a car", "there is", "{r:let through}"), ("{r:hell} on Friday", "held", "{r:let through}"), ("a letter {r:form} Ada", "from", "{r:let through}"), ("the school {r:principle}", "principal", "{r:let through}")), (20, 172, 272), 15)
end(d, y + 4, "The four at the bottom are all good English words. It has no way to know that you did not want them.")

d = D("look-at-the-last-letters", "Look at the last letters"); y = d.y
y += 8
for x, s in ((20, "One"), (110, "It ends in"), (252, "Many")): d.text(x, y, s, 14, 1, NAVY)
hline(d, 20, y + 9, 380, NAVY, 1.4); y += 34
for a, r, s, e in (("church", "ch, sh, s, x or z", "church", "es"), ("city", "consonant + y", "cit", "ies"), ("day", "vowel + y", "day", "s"), ("knife", "fe, and most f", "kni", "ves"), ("roof", "f, but a rebel", "roof", "s"), ("tomato", "consonant + o", "tomato", "es"), ("photo", "a shortened word", "photo", "s")):
    d.text(20, y, a, 16, 0, INK); d.text(110, y, r, 14, 0, MUTED, 140); w = width(s, 17, 1); d.text(252, y, s, 17, 1, NAVY); we = width(e, 17, 1); d.add(R(252 + w, y - 16, we + 3, 23, GOLD)); d.text(253 + w, y, e, 17, 1, NAVY); hline(d, 20, y + 12, 380, "#b8c0ca", .9); y += 34
end(d, y - 4, "Do not ask what it means. Look at how it ends.")

d = D("drop-double-change", "Drop, double or change"); y = d.y + 6
for h, a, ma, b, mb, s in (("Drop the silent e", "hope", "...x", "ing", "bbb", "hoping"), ("Double the last letter", "stopp", "....g", "ing", "bbb", "stopping"), ("Change y to i", "carryi", "....xg", "ed", "bb", "carried")):
    d.text(20, y + 6, h, 14.5, 1, NAVY); x = tiles(d, 20, y + 18, a, ma, 25); x = tiles(d, x, y + 18, b, mb, 25); d.arrow(f"M{x+4:g} {y+35:g}h22"); d.text(x + 32, y + 41, s, 17, 1, NAVY, 380 - x - 30); y += 82
end(d, y, "All the trouble is at the join. The two ends of the word are quite safe.")

d = D("add-the-prefix-and-leave-it-alone", "Add it, and leave it alone"); y = d.y + 8
for a, ma, b, mb in (("dis", "bbg", "satisfied", "g"), ("un", "bg", "necessary", "g"), ("mis", "bbg", "spell", "g"), ("im", "bg", "mature", "g"), ("dis", "bbb", "appear", "")): x = tiles(d, 20, y, a, ma, 26); tiles(d, x + 8, y, b, mb, 26); y += 46
end(d, y + 10, "Gold: two of the same letter meet, and both of them stay. In the last row they do not meet, so there is only one.")

d = D("a-few-words-do-most-of-the-harm", "A few words do most of the harm"); y = d.y + 8
for s, n in (("separate", 11), ("committee", 9), ("definitely", 8), ("receive", 7), ("accommodate", 6), ("nine others", 19)):
    g = n != 19; d.text(126, y + 17, s, 14.5, g, NAVY if g else INK, 110, "end")
    for i in range(n): d.add(R(136 + i * 12.6, y + 2, 10, 20, GOLD if g else MIST, 0, NAVY, .9))
    d.text(142 + n * 12.6, y + 17, str(n), 14.5, 1, NAVY, 30) if n < 19 else None; y += 34
end(d, y + 14, "Sixty mistakes in a year. If she learns five words, forty-one of them will never happen again.")

d = D("letters-that-nobody-says", "Letters that nobody says"); y = d.y + 8
for w, m in (("government", ".....o"), ("library", "...o"), ("secretary", "...o"), ("wednesday", "..o"), ("february", "...o"), ("surprise", "..o")): tiles(d, 20, y, w.capitalize() if w[0] in "wf" else w, m, 30); y += 44
end(d, y + 12, "Dashed: written, and hardly ever heard. While you are learning, say every one of them.")

d = D("three-short-tests", "Three short tests"); y = d.y + 14
A = [(0, 10), (1, 6.4), (2, 5.2), (4, 4.2), (7, 3.6), (10, 3.2), (14, 3)]
y1, X, Y = line(d, y, A, [(0, "day 0"), (4, "4"), (7, "7"), (11, "11"), (14, "14")], 190, (0, 14), (0, 10.6), ((5, "5"), (10, "10")), GREY, 46, 372, 1, 1)
B = [(0, 10), (1, 6.4), (1, 9.6), (4, 7), (4, 9.9), (11, 8), (11, 10), (14, 9.4)]
d.add(f'<path d="M{"L".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in B)}" fill="none" stroke="{ROYAL}" stroke-width="2.8"/>')
for a, b in ((1, 9.6), (4, 9.9), (11, 10)): d.add(C(X(a), Y(b), 6.5, GOLD, NAVY))
d.text(X(14), Y(3) - 24, "read once, never tested", 14, 1, MUTED, 200, "end"); d.text(X(7.6), Y(7.4) + 20, "three short tests", 14, 1, ROYAL, 160, "middle")
end(d, y1 + 4, "Words remembered, out of ten. Each test takes two minutes.")
