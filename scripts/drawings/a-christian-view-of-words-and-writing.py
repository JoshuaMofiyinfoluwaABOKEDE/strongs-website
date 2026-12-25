"""Lesson pictures for A Christian View of Words and Writing. Run: python3 scripts/drawings/a-christian-view-of-words-and-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("a-christian-view-of-words-and-writing")

d = D("spoken-and-so", "\u201cAnd God said\u2026\u201d"); y = d.y + 8
for n, s, k in ((1, "light", 1), (2, "the firmament", 1), (3, "dry land; grass and trees", 2), (4, "lights in the heaven", 1), (5, "creatures of sea and air", 1), (6, "beasts of the earth; man", 2)):
    d.text(20, y + 18, f"Day {n}", 15, 1, NAVY, 60); [d.add(R(84 + i * 28, y, 22, 26, GOLD, 0, NAVY, 1.2)) for i in range(k)]; d.text(152, y + 18, s, 15, 0, INK, 236); hline(d, 20, y + 36, 380, "#d5dbe2", .9); y += 46
end(d, y + 10, "Each gold mark: God speaks, and it is so. Then he sees that it is good, and he gives it a name.")

d = D("how-far-a-word-goes", "How far does a word go?"); y = d.y + 14; X = lambda t: 24 + t * .174
d.text(20, y, "A sermon, spoken in Rome, AD 57", 15, 1, NAVY); d.add(R(X(57), y + 12, 5, 26, GREY, 0, NAVY, 1)); d.text(X(57) + 14, y + 30, "gone by evening", 14.5, 0, MUTED); y += 72
d.text(20, y, "A letter, written to Rome, about AD 57", 15, 1, NAVY); d.add(R(X(57), y + 12, X(2026) - X(57), 26, GOLD, 0, NAVY, 1.2)); d.text(X(57) + 12, y + 30, "still being read this morning", 14.5, 1, NAVY, 300); y += 62
hline(d, 24, y, 384, NAVY, 1.6)
for t in (0, 500, 1000, 1500, 2000): d.add(P(f"M{X(t)} {y-4}v8", s=NAVY, sw=1.5)); d.text(X(t), y + 22, str(t) if t else "AD 1", 13.5, 0, INK, 60, "middle") if t else d.text(20, y + 22, "AD 1", 13.5, 0, INK, 60)
end(d, y + 52, "Both were heard by the same people. Only one of them has reached you.")

d = D("starting-where-they-were", "What was in their hands"); y = d.y + 4
end(d, table(d, y, ("To", "In their hands", "What he gave them"), (("Fishermen", "nets", "\u201cI will make you fishers of men.\u201d"), ("A woman at a well", "a waterpot", "\u201cliving water\u201d"), ("Farmers", "seed", "\u201cA sower went forth to sow.\u201d"), ("Mothers", "bread, and leaven", "The kingdom, working quietly in the dough")), (20, 124, 228), 15), "Matthew 4:19; John 4:10, 28; Matthew 13:3, 33.")

d = D("one-sentence-in-a-group", "One sentence, by evening"); y = d.y + 6
for w, n, s in ((10, "1", "She writes it, at noon."), (92, "250", "It is in the group at one minute past."), (206, "1,250", "Ten people each send it to another hundred.")): h = w; d.add(R(20, y, w, h, GOLD if n == "1" else STEEL if n == "250" else RED, 0, NAVY, 1.3)); x = 20 + w + 16; d.text(x, y + max(h / 2, 6) - 2, n, 19, 1, NAVY, 100); d.text(x, y + max(h / 2, 6) + 20, s, 14.5, 0, INK, 384 - x); y += max(h, 34) + 18
end(d, y + 4, "The areas are in proportion. She cannot now walk round to 1,250 houses. (James 3:5)")

d = D("six-hundred-to-thirty-seven", "What really happened"); y = d.y + 6
for s, v, c in (("Spoke with us", 600, STEEL), ("Filled in a card", 143, STEEL), ("Came to the class", 37, GOLD)): d.text(20, y + 6, s, 15, 1 if c == GOLD else 0, NAVY); d.add(R(20, y + 14, v * .34, 30, c, 0, NAVY, 1.2)); d.text(28 + v * .34, y + 35, str(v), 16, 1, NAVY, 60); y += 64
d.text(20, y + 6, "The first draft said: \u201cOver 1,000 saved!\u201d", 15, 0, RED); d.add(f'<rect x="20" y="{y+14}" width="340" height="30" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="6 5"/>'); end(d, y + 74, "Thirty-seven is the smallest number here. It is also the one with names and faces.")

d = D("both-at-once", "True, and kind"); y = d.y + 8
d.text(238, y + 4, "Is it true?", 14.5, 1, NAVY, 290, "middle"); d.text(170, y + 28, "No", 15, 1, OCHRE, 60, "middle"); d.text(312, y + 28, "Yes", 15, 1, OCHRE, 60, "middle"); y += 38
for i, (a, b) in enumerate(((("Flattery", "She stays where she is."), ("Truth in love", "She can grow.")), (("Slander", "She is wounded for nothing."), ("Cruelty", "She stops listening.")))):
    for j, (s, t) in enumerate((a, b)): f = (MIST, GOLD, RED, STEEL)[i * 2 + j]; c = WHITE if f == RED else NAVY; d.add(R(100 + j * 142, y + i * 104, 138, 100, f, 0, NAVY, 1.4)); d.text(169 + j * 142, y + i * 104 + 36, s, 15.5, 1, c, 128, "middle"); d.text(169 + j * 142, y + i * 104 + 60, t, 14, 0, WHITE if f == RED else INK, 122, "middle")
d.text(20, y + 26, "Is it", 14.5, 1, NAVY, 70); d.text(20, y + 45, "kind?", 14.5, 1, NAVY, 70); d.text(20, y + 74, "Yes", 15, 1, OCHRE, 60); d.text(20, y + 158, "No", 15, 1, OCHRE, 60); end(d, y + 230, "\u201cSpeaking the truth in love\u201d (Ephesians 4:15).")

d = D("what-the-spirit-filled-him-for", "Filled, for what?"); y = d.y
y = sheet(d, y, "And I have filled him with the spirit of God, in {h1:wisdom,} and in {h2:understanding,} and in {h3:knowledge,} and in {h4:all manner of workmanship,} To devise cunning works, to work in gold, and in silver, and in brass, And in {h5:cutting of stones,} to set them, and in {h6:carving of timber} \u2026", 15.5)
end(d, y + 4, "Exodus 31:3\u20135. The list begins in the mind and ends with a chisel. \u201cCunning\u201d here means skilful.")

d = D("before-and-after-halima", "Two sets of minutes"); y = d.y + 20
d.text(105, y, "Before", 15, 1, NAVY, 160, "middle"); d.text(295, y, "After", 15, 1, NAVY, 160, "middle"); y += 12
page(d, 20, y, 170, 224, 20); d.add(R(210, y, 170, 224, WHITE, 0, NAVY, 1.4)); q = y + 24
for t, n in (("Present", 1), ("Decided", 3), ("Who does what", 3), ("By when", 2)):
    d.text(222, q, t, 14, 1, OCHRE, 150); d.add("".join(R(222, q + 8 + i * 10, 146 * (.6 if i == n - 1 else 1), 3, "#c3ccd6") for i in range(n))); q += 24 + n * 10
d.text(105, y + 248, "sent after five weeks", 14.5, 0, RED, 170, "middle"); d.text(295, y + 248, "sent after three days", 14.5, 1, OCHRE, 170, "middle"); end(d, y + 280, "Try to find the date of the next meeting in each.")

d = D("the-road-from-the-altar", "From their altar to his message"); y = d.y + 8; pts = [(48, y + 200), (120, y + 160), (192, y + 122), (268, y + 80), (346, y + 38)]
d.add(R(20, y + 2, 212, 232, CREAM)); d.text(30, y + 24, "ground they already", 14.5, 0, INK, 190); d.text(30, y + 43, "stood on", 14.5, 0, INK, 190)
d.add(P("M" + "L".join(f"{a} {b}" for a, b in pts), s=NAVY, sw=3)); [(d.add(C(a, b, 14, GOLD if i == 5 else WHITE, NAVY)), d.text(a, b + 5, str(i), 15, 1, NAVY, 20, "middle")) for i, (a, b) in enumerate(pts, 1)]
y += 262
for i, s in enumerate(("Their altar: \u201cTo the unknown God\u201d", "The God that made the world", "Their poets: \u201cWe are also his offspring\u201d", "\u201cHe commandeth all men every where to repent\u201d", "The resurrection"), 1): d.text(20, y, str(i), 15, 1, OCHRE, 20); d.text(42, y, s, 14.5, i == 5, NAVY if i == 5 else INK, 344); y += 25
end(d, y, "Some mocked at the last step. He had taken it all the same.")
