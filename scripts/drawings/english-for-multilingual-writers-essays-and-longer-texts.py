"""Lesson pictures for Essays and Longer Texts. Run: python3 scripts/drawings/english-for-multilingual-writers-essays-and-longer-texts.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("english-for-multilingual-writers-essays-and-longer-texts")

d = D("when-the-point-arrives", "When does the point arrive?"); y = d.y + 6
for h, s, f in (("The slow approach", "The reader waits eight paragraphs.", lambda i: GOLD if i == 8 else WHITE), ("What English readers expect", "The point first. Every other paragraph serves it.", lambda i: GOLD if i == 0 else CREAM)):
    d.text(20, y + 6, h, 15, 1, NAVY)
    for i in range(10): d.add(R(20 + i * 36, y + 18, 33, 46, f(i), 0, NAVY, 1.1)); d.text(36.5 + i * 36, y + 46, str(i + 1), 13, 0, INK, 30, "middle")
    d.text(20, y + 84, s, 14, 0, INK); y += 116
end(d, y, "Gold: the paragraph that states the main point. Pale gold: a paragraph that clearly serves it.")

d = D("an-essay-in-paragraphs", "1,500 words, drawn to scale"); y = d.y + 4
for n, s, c in ((150, "Introduction: context, thesis, plan", GOLD), (280, "Benefit 1: fewer journeys to the bank", STEEL), (270, "Benefit 2: less cash to steal", STEEL), (250, "Limit 1: weak network", MIST), (250, "Limit 2: skills, above all for older traders", MIST), (150, "Objection: agents' fees. Reply.", CREAM), (150, "Conclusion: judgement and advice", GOLD)):
    h = n * .24; d.add(R(20, y, 64, h, c, 0, NAVY, 1.1)); d.text(52, y + h / 2 + 5, str(n), 14, 1, NAVY, 60, "middle"); d.text(98, y + h / 2 + 5, s, 14, 0, INK, 284); y += h
end(d, y + 22, "The ends are short. If your first bar is taller than the second, start cutting.")

d = D("the-shape-of-both-ends", "Narrow in, open out"); y = d.y + 4
rows = [(360, "Context: many small traders carry cash", MIST), (290, "Focus: it is often stolen", STEEL), (220, "Thesis: move fees to phones", GOLD)]
Q = lambda w1, w2, y, h, c: d.add(P(f"M{200-w1/2:g} {y:g}H{200+w1/2:g}L{200+w2/2:g} {y+h:g}H{200-w2/2:g}z", c, NAVY, 1.2))
for i, (w, s, c) in enumerate(rows): Q(w, w - 70 if i < 2 else w, y, 52, c); d.text(200, y + 24, s, 14, 1 if c == GOLD else 0, NAVY, w - 96 if i < 2 else 180, "middle"); y += 52
d.add(R(90, y, 220, 70, WHITE, 0, NAVY, 1.2)); d.text(200, y + 40, "the body", 15, 0, MUTED, 150, "middle"); y += 70
for i, (w, s, c) in enumerate(((220, "Answer: the bag should go", GOLD), (220, "What it means: safer Fridays", STEEL), (290, "What next: try it for three months", MIST))): Q(w, w + 70 if i else w, y, 52, c); d.text(200, y + 24, s, 14, 1 if c == GOLD else 0, NAVY, w - 30 if i else 180, "middle"); y += 52
end(d, y + 22)

d = D("the-missing-link", "The missing link"); y = d.y
y = sheet(d, y, "Evening classes should start at six.", 15.5, head="Claim") - 14
d.add(R(20, y - 4, 360, 78, GOLD, 0, NAVY, 1.4)); d.text(34, y + 18, "Explanation", 14.5, 1, NAVY); d.text(34, y + 40, "At five, they must choose between the shop and the class. At six, they need not.", 14.5, 0, NAVY, 332); y += 86
y = sheet(d, y, "41 of the 60 parents we asked close their shops at half past five.", 15.5, head="Evidence")
end(d, y, "Cover the gold band. Do the other two still hold together?")

d = D("how-far-will-the-evidence-go", "How far will the evidence go?"); y = d.y + 6
for e, w, v in (("One school, one term", 60, "\u201cmay help\u201d"), ("Six schools, one year", 150, "\u201csuggests that it helps\u201d"), ("Forty schools, three years", 240, "\u201cshows that it helped there\u201d")):
    d.text(20, y + 6, e, 14, 0, INK); d.add(R(20, y + 14, w, 24, STEEL, 0, NAVY, 1.1)); d.text(20, y + 57, v, 15, 1, NAVY); y += 84
d.text(20, y + 6, "No amount of schools", 14, 0, INK); d.add(f'<rect x="20" y="{y+14:g}" width="360" height="24" fill="none" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5 4"/>'); d.text(20, y + 57, "\u201cproves that it always helps\u201d", 15, 1, RED); y += 80
end(d, y + 6, "Invented studies. The more you have seen, the more you may say.")

d = D("whose-voice", "Whose voice is this?"); y = d.y + 6
for h, rs in (("Five reports", (("Adebayo says\u2026", 0, 250), ("Musa says\u2026", 0, 220), ("Chukwu says\u2026", 0, 260), ("Eze also says\u2026", 0, 200), ("Bello says\u2026", 0, 240))), ("A writer with sources", (("Explanations fall into two groups.", 1, 300), ("Adebayo looks at schooling.", 0, 250), ("The others look at jobs, and here they are stronger.", 1, 360), ("Musa counts factories closed.", 0, 260), ("I argue that we need both.", 1, 250)))):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 16
    for s, m, w in rs: d.add(R(20, y, w, 25, GOLD if m else STEEL, 0, NAVY, 1)); d.text(28, y + 17, s, 13.5, 0, NAVY, w - 10); y += 30
    y += 20
end(d, key(d, y, (GOLD, "the writer\u2019s own sentence"), (STEEL, "a sentence that reports a source")))

d = D("verbs-turned-into-nouns", "One fact, three weights"); y = d.y
for h, s in (("Light", "They {b:cut} the subsidy, and prices {b:rose}."), ("Balanced", "The {h:cut} in the subsidy {b:raised} prices."), ("Heavy", "The {h:implementation} of the {h:reduction} of the {h:subsidisation} of fuel resulted in an {h:escalation} of prices.")): y = sheet(d, y, s, 15.5, head=h) - 8
end(d, y + 8, "Gold: a noun made from a verb. Bold: a verb that is still working. One gold word can help. Four sink the boat.")

d = D("how-much-was-copied", "How much was copied?"); y = d.y
for h, s in (("The source", "Small-scale farmers in West Africa have adapted to unpredictable rainfall by diversifying crops, adjusting planting dates and joining cooperatives that share information about weather."), ("Patchwriting", "Small {h:farmers in West Africa have} adjusted {h:to} unreliable rain {h:by diversifying crops,} changing {h:planting dates and joining cooperatives that share} weather {h:information} (Eze, 2022)."), ("Paraphrase", "West African smallholders respond in three ways, says Eze (2022): they grow more kinds of crop, plant at other times, and pool {h:weather} knowledge through {h:cooperatives.}")): y = sheet(d, y, s, 14.5, head=h) - 8
end(d, y + 8, "Gold: words taken straight from the source. (All three are invented.)")

d = D("the-skeleton-test", "The skeleton test"); y = d.y; a = y; at = len(d.e); y += 28
for s, n in (("This report recommends moving the market gate.", 3), ("1  The present gate is blocked by nine each day.", 4), ("2  A north gate would clear the road.", 3), ("3  The cost can be met from stall fees.", 4)):
    y = d.text(36, y, s, 15, 1, NAVY, 328) - 4
    for i in range(n): d.add(R(36, y, 328 if i < n - 1 else 200, 4, "#d5dbe2")); y += 11
    y += 22
d.e.insert(at, R(20, a, 360, y - a - 8, PALE, 0, NAVY, 1.4))
end(d, y + 16, "Read only the dark lines. If a stranger can follow them, your guidance is working.")

d = D("read-it-from-geneva", "Read it from Geneva"); y = d.y
y = sheet(d, y, "Our work in {h1:the LGA} has grown {h2:since inception.} Six {h3:NYSC members} help on Fridays, except when {h4:the go-slow} is bad. The next clinic holds {h5:next tomorrow} and will cost {h6:N2.5m.}", 15.5)
end(d, notes(d, y + 4, "Which one? \u201cOgbomoso North Local Government Area, Oyo State\u201d", "Since when? \u201csince 2019\u201d", "\u201cgraduates on national youth service (NYSC)\u201d", "\u201cheavy traffic\u201d", "\u201con 14 May 2027\u201d", "\u201c\u20a62.5 million\u201d, with the rate on that day in dollars"))

d = D("five-passes", "Five passes, largest first"); y = d.y + 4
for i, (h, s) in enumerate((("Whole text", "Does it answer the question?"), ("Section, paragraph", "One idea each? In the right order?"), ("Sentence", "Clear? Complete?"), ("Word", "Exact? Academic where needed?"), ("Surface", "Spelling, commas, references"))):
    d.add(R(20, y, 118 - i * 23, 44, (GOLD, CREAM, STEEL, MIST, WHITE)[i], 0, NAVY, 1.2)); d.text(31, y + 28, str(i + 1), 15, 1, NAVY, 20, "middle"); d.text(152, y + 18, h, 15, 1, NAVY, 230); d.text(152, y + 37, s, 13.5, 0, INK, 236); y += 54
end(d, y + 10, "The width shows how much of the text each pass can change.")

d = D("four-weeks-of-small-writing", "Four weeks of small writing"); y = d.y + 6
for w, n in (("Week 1", 140), ("Week 2", 165), ("Week 3", 190), ("Week 4", 230)):
    d.text(20, y + 17, w, 14, 1, NAVY, 60); d.add(R(84, y, n * 1.05, 24, STEEL if n < 230 else GOLD, 0, NAVY, 1.1)); d.text(92 + n * 1.05, y + 17, str(n), 14.5, 1, NAVY, 50)
    for i in range(5): d.add(R(84 + i * 24, y + 31, 16, 16, WHITE, 0, NAVY, 1))
    y += 66
end(d, y + 6, "Words written in twenty minutes, on the best day of each week. Tick one box for each day. (Invented figures: yours will differ.)")
