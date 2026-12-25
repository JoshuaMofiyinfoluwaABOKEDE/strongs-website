"""Lesson pictures for Note-Taking for Writers. Run: python3 scripts/drawings/note-taking-for-writers.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("note-taking-for-writers")

d = D("six-pages-or-one", "Six pages, or one?"); y = d.y + 6
for h, w, u in (("Chidi: 1,500 words of notes", 1500, 90), ("Amina: 260 words of notes", 260, 220)):
    d.text(20, y + 6, h, 15, 1, NAVY); d.add(R(20, y + 16, w * .235, 34, STEEL, 0, NAVY, 1.1) + R(20, y + 16, u * .235, 34, GOLD, 0, NAVY, 1.1)); d.text(20, y + 70, f"{u} words of use to him" if w > 1000 else f"{u} words of use to her", 14, 1, OCHRE, 300); y += 98
end(d, y - 6, "Gold: what each could still use, three weeks later. He had worked harder. She had listened. (Invented figures.)")

d = D("one-talk-four-shapes", "One talk, four shapes"); y = d.y + 4
def lines(x, y, w, n, c="#aeb9c6"): [d.add(R(x, y + i * 11, w if i % 3 != 2 else w * .65, 3.5, c)) for i in range(n)]
for i, h in enumerate(("Cornell", "Outline", "Map", "Chart")):
    x, yy = 20 + i % 2 * 188, y + i // 2 * 186; page(d, x, yy, 172, 142, 0)
    if i == 0: d.add(P(f"M{x+54:g} {yy:g}v108M{x:g} {yy+108:g}h172", s=NAVY, sw=1.4)); lines(x + 64, yy + 14, 96, 8); lines(x + 10, yy + 18, 34, 2, GOLD); lines(x + 10, yy + 62, 34, 2, GOLD); lines(x + 12, yy + 119, 140, 2, NAVY)
    if i == 1:
        for k, t in enumerate((0, 1, 2, 2, 0, 1, 2, 1, 2)): d.add(R(x + 14 + t * 20, yy + 16 + k * 13, (104, 92, 72)[t], 4, (NAVY, OCHRE, "#aeb9c6")[t]))
    if i == 2:
        cx, cy = x + 86, yy + 71
        for a, b in ((-54, -42), (54, -42), (-60, 2), (60, 2), (-50, 44), (50, 44)): d.add(P(f"M{cx:g} {cy:g}L{cx+a:g} {cy+b:g}", s=NAVY, sw=1.5) + R(cx + a - 18, cy + b - 8, 36, 16, CREAM, 0, NAVY, .9))
        d.add(R(cx - 24, cy - 12, 48, 24, GOLD, 0, NAVY, 1.3)); d.text(cx, cy + 5, "bees", 13.5, 1, NAVY, 44, "middle")
    if i == 3:
        for r in range(5):
            for c in range(4): d.add(R(x + 12 + c * 37, yy + 12 + r * 24, 37, 24, NAVY if r == 0 else CREAM if c == 0 else WHITE, 0, NAVY, .9)); r and c and d.add(R(x + 18 + c * 37, yy + 22 + r * 24, 24, 3.5, "#aeb9c6"))
    d.text(x + 86, yy + 164, h, 14.5, 1, NAVY, 160, "middle")
end(d, y + 382, "To test yourself; for a numbered talk; for loose ideas; to compare.")

d = D("three-kinds-of-words", "Whose words are these?"); y = d.y
y = sheet(d, y, "{h1:\u201cA borehole without a maintenance committee is a gift with an expiry date.\u201d} (p. 42) / {b2:Many} pumps fail within five years; no money kept for repairs (p. 41) / {i3:[ME:} {i:compare the Oke-Ola story;} {i:ask the LGA]}", 15.5, head="Okoro (2020), Water and Health")
end(d, notes(d, y + 4, "Hers, word for word: marks and a page", "Hers, in my words: a page", "Mine: square brackets", size=14.5), "The three marks took four seconds. (The book and its author are invented.)")

d = D("how-fast-it-goes", "How fast it goes"); y = d.y + 14
a = ((0, 100), (1, 45), (2, 33), (4, 25), (7, 20)); b = ((0, 100), (.4, 78), (1, 80), (2, 75), (4, 69), (7, 65))
y1, X, Y = line(d, y, a, ((0, "the talk"), (1, "1 day"), (4, "4 days"), (7, "a week")), 190, (0, 7.4), (0, 105), ((50, "50"), (100, "100")), RED, 52, 372)
line(d, y, b, (), 190, (0, 7.4), (0, 105), (), OCHRE, 52, 372, 0)
d.text(200, Y(80) - 8, "ten minutes that evening", 14, 1, OCHRE, 176); d.text(216, Y(33) - 14, "no review at all", 14, 1, RED, 160)
end(d, y1 + 10, "How much one listener could still tell you, out of 100. (Invented figures. The shape is the lesson.)")

d = D("forty-five-notes-five-piles", "Forty-five notes, five piles"); y = d.y + 6
for h, n, c in (("rebuilding", 12, GOLD), ("opposition", 10, STEEL), ("prayer", 9, STEEL), ("leadership", 7, STEEL), ("community", 4, STEEL), ("set aside", 3, WHITE)):
    d.text(20, y + 21, h, 14.5, c == GOLD, NAVY if c == GOLD else INK, 92)
    for i in range(n): d.add(R(114 + i * 19.6, y, 15.6, 30, c, 0, NAVY, 1))
    d.text(380, y + 21, str(n), 14.5, 1, NAVY, 30, "end"); y += 40
end(d, y + 12, "\u201cCommunity\u201d is thin. He can read more, or share its four cards among the other weeks. (Invented figures.)")

d = D("from-three-notes-to-one-paragraph", "Three notes, one paragraph"); y = d.y
y = sheet(d, y, "{h1:Many village boreholes stop working within a few years,} largely because no one has {h:planned or paid for their upkeep} (Okoro, 2020, p. 41). In Oke-Ola, a resident admitted that when the pump broke, {h2:\u2018we didn\u2019t know who should fix it.\u2019} {i3:A small water committee,} funded by a modest monthly levy \u2026 {i:could give every borehole an owner.}", 15.5)
end(d, notes(d, y + 4, "From the book, in her own words, with a page", "From the recording, word for word", "From the square brackets: her own", size=14.5), "The first two are proof. The third is the reason for writing.")
