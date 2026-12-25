"""Lesson pictures for Figurative Language. Run: python3 scripts/drawings/figurative-language-and-rhetorical-style.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("figurative-language-and-rhetorical-style")

d = D("two-families", "Trope or scheme?"); y = d.y
d.text(20, y + 8, "Trope: the meaning turns", 15, 1, OCHRE); y = sheet(d, y + 16, "Character is built one {h:block} at a time.", 17)
d.text(36, y + 2, "usual meaning: sand and cement", 14, 0, MUTED); d.text(36, y + 24, "here: one honest answer", 14.5, 1, NAVY); d.arrow(f"M26 {y-3}C12 {y+4} 12 {y+16} 26 {y+20}"); y += 58
d.text(20, y, "Scheme: the arrangement repeats", 15, 1, OCHRE); y = sheet(d, y + 8, "{h:We need the road} for our traders. / {h:We need the road} for our children. / {h:We need the road} for our sick.", 15.5)
end(d, y + 2, "Every word here keeps its usual meaning.")

d = D("one-point-many-images", "One message, four pictures"); y = d.y + 4
d.text(20, y + 6, "\u201cFinish the whole course of medicine.\u201d", 15.5, 1, OCHRE); y += 28
end(d, table(d, y, ("Audience", "The picture"), (("Farmers", "Weed the {b:whole} field, or the weeds come back."), ("Tailors", "Do not leave the hem {b:half} sewn."), ("Drivers", "Do not stop the repair at {b:three} wheel nuts."), ("Pupils", "Do not hand in {b:half} an exam paper.")), (20, 116), 15) , "The same point each time: what is left undone spoils what was done.")

d = D("the-shared-part", "What is carried across?"); y = d.y + 128
d.add(C(140, y, 118, CREAM, NAVY) + C(260, y, 118, "none", NAVY) + f'<circle cx="260" cy="{y}" r="118" fill="{STEEL}" fill-opacity=".55" stroke="{NAVY}" stroke-width="1.5"/>')
d.text(86, y - 58, "A thief", 15.5, 1, NAVY, 100, "middle"); d.text(306, y - 66, "The Lord\u2019s coming", 15, 1, NAVY, 86, "middle")
for i, s in enumerate(("takes what", "is not his", "does harm")): d.text(82, y - 20 + i * 22, s, 14, 0, INK, 110, "middle")
for i, s in enumerate(("justice", "glory", "every eye", "shall see")): d.text(320, y - 12 + i * 21, s, 14, 0, INK, 110, "middle")
for i, s in enumerate(("No", "warning", "is given")): d.text(200, y - 16 + i * 22, s, 15.5, 1, NAVY, 100, "middle")
end(d, y + 146, "\u201cBehold, I come as a thief\u201d (Revelation 16:15).")

d = D("tenor-vehicle-ground", "The LORD is my shepherd"); y = d.y + 4
d.add(R(12, y + 40, 92, 150, STEEL, 0, NAVY, 1.4) + R(296, y + 40, 92, 150, CREAM, 0, NAVY, 1.4))
d.text(58, y + 22, "Tenor", 16, 1, NAVY, 100, "middle"); d.text(342, y + 22, "Vehicle", 16, 1, NAVY, 100, "middle"); d.text(200, y + 22, "Ground", 16, 1, OCHRE, 120, "middle")
d.text(58, y + 120, "the LORD", 15.5, 0, INK, 86, "middle"); d.text(342, y + 120, "a shepherd", 15.5, 0, INK, 86, "middle")
for i, s in enumerate(("feeds", "guides", "guards", "stays at night")): d.add(R(104, y + 46 + i * 36, 192, 30, WHITE, 0, NAVY, 1.3)); d.text(200, y + 66 + i * 36, s, 15, 0, INK, 180, "middle")
end(d, y + 214, "If you cannot name the planks, the reader cannot cross.")

d = D("link-or-part", "Part, or neighbour?"); y = d.y + 6
d.text(20, y + 6, "Synecdoche: a part for the whole", 15.5, 1, NAVY); cy = y + 84
d.add(C(90, cy, 58, STEEL, NAVY) + P(f"M90 {cy}L{90+58*.5:g} {cy-58*.866:g}A58 58 0 0 1 {90+58*.5:g} {cy+58*.866:g}z", GOLD, NAVY, 1.4))
d.text(62, cy + 5, "worker", 14, 1, NAVY, 60, "middle"); d.text(125, cy + 5, "hands", 13, 1, NAVY, 50, "middle"); d.text(170, cy - 8, "\u201cWe need forty hands.\u201d", 15.5, 0, INK, 210); d.text(170, cy + 18, "The hands belong to the worker.", 14, 0, MUTED, 210)
y = cy + 92; hline(d, 20, y - 14, 380, "#b8c0ca", 1); d.text(20, y + 14, "Metonymy: a neighbour for the thing", 15.5, 1, NAVY); y += 34
d.add(R(20, y, 118, 54, GOLD, 0, NAVY, 1.4) + R(222, y, 158, 54, STEEL, 0, NAVY, 1.4) + P(f"M138 {y+27}H222", s=NAVY, sw=1.8)); d.text(79, y + 33, "Aso Rock", 15, 1, NAVY, 110, "middle"); d.text(301, y + 33, "the presidency", 15, 1, NAVY, 150, "middle"); d.text(180, y + 18, "stands in", 13, 0, MUTED, 80, "middle")
end(d, y + 82, "\u201cAso Rock has announced\u2026\u201d A rock is not part of a president.")

d = D("nathan-and-david", "When is his guard up?"); y = d.y + 10; b = y + 150
xs = (20, 112, 204, 296)
for i, (x, h, c) in enumerate(zip(xs, (26, 26, 26, 138), (STEEL, STEEL, STEEL, GOLD))): d.add(R(x, b - h, 84, h, c, 0, NAVY, 1.3)); d.text(x + 42, b + 24, str(i + 1), 16, 1, OCHRE, 30, "middle")
hline(d, 12, b, 388, NAVY, 2); d.text(20, y + 60, "David\u2019s guard is low.", 15, 0, INK, 220); d.text(338, y + 34, "up,", 15, 1, NAVY, 70, "middle"); d.text(338, y + 56, "too late", 15, 1, NAVY, 80, "middle"); y = b + 54
for n, s in ((1, "A story: a poor man and his one lamb"), (2, "\u201cDavid\u2019s anger was greatly kindled\u201d"), (3, "David gives judgment on the rich man"), (4, "\u201cThou art the man.\u201d")): d.text(20, y, str(n), 15, 1, OCHRE, 20); d.text(42, y, s, 15, 1 if n == 4 else 0, NAVY if n == 4 else INK, 340); y += 25
end(d, y)

d = D("who-hears-the-opposite", "Who will take it literally?"); y = d.y + 4
y = bars(d, y, (("Friends who heard you say it", 1, STEEL, "1 in 10"), ("Friends who read it", 3, STEEL, "3 in 10"), ("Strangers who read it", 6, GOLD, "6 in 10")), top=7, h=26)
end(d, y + 2, "Invented figures, to show the pattern: voice and friendship carry the wink. Paper does not.")

d = D("the-size-of-the-words", "The size of the words"); y = d.y + 20
rows = (("\u201cWe are swimming in there!\u201d", "hyperbole", 340, STEEL), ("\u201cThe roof leaks in two rooms.\u201d", "the plain fact", 220, GOLD), ("\u201cNot the driest of buildings.\u201d", "litotes", 120, STEEL), ("\u201cSome moisture opportunities.\u201d", "a euphemism that hides", 26, RED))
for s, n, w, c in rows: d.text(20, y, s, 15.5, 1 if c == GOLD else 0, NAVY if c == GOLD else INK); d.add(R(20, y + 10, w, 20, c, 0, NAVY, 1.2)); d.text(28 + w, y + 25, n, 14, 0, MUTED, 200) if w < 300 else d.text(32, y + 25, n, 14, 1, NAVY, 200); y += 62
end(d, y - 8, "Red: the reader can no longer see the leak.")

d = D("who-is-let-in", "Who holds the key?"); y = d.y + 4
for t, w, n in (("\u201cOur Red Sea moment\u201d", "read in a church", 10), ("\u201cOur Red Sea moment\u201d", "on a town notice board", 6), ("A line from a Latin poet", "on a town notice board", 1)):
    d.text(20, y + 6, t, 15.5, 1, NAVY); d.text(20, y + 27, w, 14, 0, MUTED)
    for i in range(10): d.add(f'<circle cx="{34+i*36.5:g}" cy="{y+54:g}" r="12" fill="{GOLD if i < n else WHITE}" stroke="{NAVY}" stroke-width="1.4"/>')
    y += 92
end(d, y - 4, "Gold: a reader who understands. Invented figures.")

d = D("where-the-word-falls", "Where does the word fall?"); y = d.y + 6
for t, rows in (("Anaphora", ((1, 0),) * 3), ("Epistrophe", ((0, 1),) * 3), ("Symploce", ((1, 1),) * 3)):
    d.text(20, y + 26, t, 15, 1, NAVY, 110)
    for a, z in rows: d.add(R(136, y, 244, 12, STEEL) + (R(136, y, 62, 12, GOLD) if a else "") + (R(318, y, 62, 12, GOLD) if z else "")); y += 19
    y += 20
d.text(20, y + 26, "Anadiplosis", 15, 1, NAVY, 110)
for i in range(3): x = 136 + i * 61; d.add(R(x, y, 122, 12, STEEL) + (R(x, y, 61, 12, GOLD) if i else "") + R(x + 61, y, 61, 12, GOLD if i < 2 else STEEL)); y += 19
end(d, y + 18, "Gold: the repeated word.")

d = D("the-crossing", "The words cross over"); y = d.y + 34
d.text(34, y, "The sabbath", 17, 1, NAVY, 150); d.text(366, y, "man", 17, 1, OCHRE, 100, "end"); d.text(200, y, "was made for", 14.5, 0, INK, 120, "middle")
d.add(P(f"M90 {y+14}L330 {y+120}", s=NAVY, sw=2.4) + P(f"M346 {y+14}L62 {y+120}", s=GOLD, sw=2.4)); y += 142
d.text(34, y, "not man", 17, 1, OCHRE, 110); d.text(200, y, "for", 14.5, 0, INK, 60, "middle"); d.text(366, y, "the sabbath", 17, 1, NAVY, 150, "end")
end(d, y + 32, "Mark 2:27. A, B, then B, A.")

d = D("the-same-gifts-two-speeds", "One list, two speeds"); y = d.y + 14
d.text(20, y, "Without \u201cand\u201d: quick", 15.5, 1, NAVY); y += 34; G = ("a job", "a home", "a child", "a new start")
for i, s in enumerate(G): x = 40 + i * 62; d.add(C(x, y, 9, GOLD, NAVY)); d.text(x, y + 28, s if i < 3 else "a start", 13.5, 0, INK, 60, "middle")
hline(d, 20, y + 42, 246, NAVY, 1.4); y += 84
d.text(20, y, "With \u201cand\u201d before each: slow", 15.5, 1, NAVY); y += 34
for i, s in enumerate(G):
    x = 40 + i * 100
    if i: d.add(C(x - 50, y, 5, WHITE, NAVY)); d.text(x - 50, y + 28, "and", 13, 0, MUTED, 40, "middle")
    d.add(C(x, y, 9, GOLD, NAVY)); d.text(x, y + 28, s if i < 3 else "a start", 13.5, 0, INK, 60, "middle")
hline(d, 20, y + 42, 372, NAVY, 1.4); end(d, y + 70, "The gifts are the same. The second asks you to stop at each one.")

d = D("the-long-way-round", "The long way round"); y = d.y + 10
d.add(R(110, y, 180, 58, CREAM, 0, NAVY, 1.4)); d.text(200, y + 24, "When two brothers fight,", 14, 0, INK, 176, "middle"); d.text(200, y + 44, "strangers reap.", 14, 0, INK, 176, "middle")
m = y + 170; bust(d, 48, m + 34, ROYAL); bust(d, 336, m + 34, DEEP); bust(d, 368, m + 34, OCHRE)
d.arrow(f"M60 {m-34}L112 {y+62}"); d.arrow(f"M288 {y+62}L334 {m-34}"); d.arrow(f"M84 {m+12}H214", 1, RED); d.add(R(222, m - 24, 12, 66, RED)); d.text(148, m - 2, "\u201cYou are selfish.\u201d", 14, 0, RED, 140, "middle")
end(d, m + 66, "Said straight, the words stop at the wall of offence. By the proverb, the family draws the conclusion.")

d = D("three-pictures-in-one-sentence", "Three pictures in one sentence"); y = d.y
y = sheet(d, y, "\u201c\u2026 the {h1:ship} of our union sails smoothly on the {h2:highway} of progress \u2026 to {h3:soar like an eagle} \u2026\u201d", 16)
y = notes(d, y + 6, "A ship needs water.", "A highway needs wheels.", "An eagle needs air.", size=15) + 8
d.text(20, y, "Mended, with no picture at all:", 14.5, 1, OCHRE); end(d, sheet(d, y + 8, "We will publish the union\u2019s accounts every term.", 16) - 8)

d = D("where-the-figures-stand", "Where do the figures stand?"); y = d.y + 6
G = [1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]
for i, g in enumerate(G): x = 20 + i % 8 * 45.4; q = y + i // 8 * 50; d.add(R(x, q, 41, 41, GOLD if g else WHITE, 0, NAVY, 1.3)); d.text(x + 20.5, q + 26, str(i + 1), 14.5, 1, NAVY, 30, "middle")
y += 172; end(d, key(d, y, (GOLD, "a sentence with a figure in it"), (WHITE, "a plain sentence")) , "The request, 15 to 19, is entirely plain.")
