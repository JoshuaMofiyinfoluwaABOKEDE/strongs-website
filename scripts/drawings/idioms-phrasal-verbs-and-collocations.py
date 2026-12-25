"""Lesson pictures for Idioms, Phrasal Verbs and Collocations. Run: python3 scripts/drawings/idioms-phrasal-verbs-and-collocations.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("idioms-phrasal-verbs-and-collocations")

d = D("which-words-shake-hands", "Which words go together?"); y = d.y + 6
L = {"heavy": 40, "strong": 130, "high": 220}; Rr = {"rain": 14, "traffic": 58, "tea": 102, "wind": 146, "price": 190, "standard": 234}
for a, bs, c in (("heavy", ("rain", "traffic"), GOLD), ("strong", ("tea", "wind"), STEEL), ("high", ("price", "standard"), CREAM)):
    for b in bs: d.add(P(f"M136 {y+L[a]+18:g}C190 {y+L[a]+18:g} 200 {y+Rr[b]+18:g} 254 {y+Rr[b]+18:g}", s=NAVY, sw=1.8))
    d.add(R(20, y + L[a], 116, 38, c, 0, NAVY, 1.3)); d.text(78, y + L[a] + 25, a, 16, 1, NAVY, 110, "middle")
    for b in bs: d.add(R(254, y + Rr[b], 126, 36, c, 0, NAVY, 1.1)); d.text(317, y + Rr[b] + 24, b, 15.5, 0, INK, 120, "middle")
end(d, y + 300, "Draw a line from \u201cstrong\u201d to \u201crain\u201d in your mind. Everyone would understand you. Nobody would say it.")

d = D("the-small-verbs", "Which small verb?"); y = d.y + 8
for i, h in enumerate(("make", "do", "take", "give")): d.text(170 + i * 58, y + 6, h, 14.5, 1, NAVY, 58, "middle")
y += 16
for s, t in (("a mistake", 0), ("a decision", 0), ("homework", 1), ("a favour", 1), ("a photograph", 2), ("a risk", 2), ("a speech", 3), ("advice", 3)):
    d.text(20, y + 22, s, 15, 0, INK, 118)
    for i in range(4): d.add(R(143 + i * 58, y, 54, 32, GOLD if i == t else WHITE, 0, NAVY, 1)); i == t and d.add(P(f"M{162+i*58:g} {y+16:g}l5 6l11 -14", s=NAVY, sw=2.4))
    y += 35
end(d, y + 14, "British writers also take a decision, and people make speeches as well as give them. A dictionary will show you both.")

d = D("the-little-word-after", "The little word after"); y = d.y + 6
for x, h, ws, c in ((20, "It needs one", (("interested", "in"), ("responsible", "for"), ("depend", "on"), ("capable", "of"), ("married", "to")), NAVY), (208, "It needs none", (("discuss", "about"), ("emphasise", "on"), ("request", "for"), ("contact", "with"), ("mention", "about")), RED)):
    q = y; d.text(x, q + 6, h, 15, 1, c); q += 20
    for a, b in ws: d.add(R(x, q, 172, 36, WHITE, 0, NAVY, 1)); d.text(x + 12, q + 24, a, 15, 0, INK, 110); w = width(a, 15) + 20; c == NAVY and d.add(R(x + w - 4, q + 6, width(b, 15, 1) + 10, 24, GOLD)); d.text(x + w + 1, q + 24, b, 15, 1, c, 60, "start", 1 if c == RED else 0); q += 42
end(d, y + 246, "\u201cRequest\u201d changes sides: we request help, but we make a request for help.")

d = D("where-may-it-stand", "Where may \u201cit\u201d stand?"); y = d.y + 8
for ws, ok in ((("Switch", "off", "the light"), 1), (("Switch", "the light", "off"), 1), (("Switch", "it", "off"), 1), (("Switch", "off", "it"), 0)):
    x = 20
    for s in ws: w = width(s, 16, 1) + 24; g = s == "it"; d.add(R(x, y, w, 38, (GOLD if ok else WHITE) if g else MIST, 0, NAVY if ok else RED, 1.2)); d.text(x + w / 2, y + 25, s, 16, 1, NAVY if ok else RED, 140, "middle"); x += w + 6
    d.text(380, y + 25, "yes" if ok else "never", 15, 1, NAVY if ok else RED, 80, "end"); y += 50
end(d, y + 12, "\u201cLook after\u201d is different. It never opens: look after the child, look after her.")

d = D("the-same-news-warm-and-formal", "The same news, warm and formal"); y = d.y + 6
d.text(20, y + 6, "Newsletter", 15, 1, OCHRE); d.text(226, y + 6, "Report", 15, 1, NAVY); y += 18
for a, b in (("found out", "discovered"), ("dropped out", "left school"), ("looked into", "investigated"), ("came up with", "proposed"), ("picked up", "rose from 61% to 78%")):
    d.add(R(20, y, 154, 38, CREAM, 0, NAVY, 1) + R(226, y, 154, 38, MIST, 0, NAVY, 1)); d.text(97, y + 25, a, 15, 0, INK, 150, "middle"); d.text(303, y + 25, b, 14.5 if len(b) < 14 else 13.5, 0, INK, 152, "middle"); d.arrow(f"M174 {y+19:g}H224"); y += 45
end(d, y + 14, "In the last line, the report needed a figure and not only a new verb.")

d = D("who-will-understand", "How far does it travel?"); y = d.y + 8
for i, h in enumerate(("Nigeria", "Britain", "nearly", )): d.text(210 + i * 62, y + 6, h, 13.5, 1, NAVY, 64, "middle")
d.text(334, y + 22, "everywhere", 12.5, 1, NAVY, 90, "middle"); y += 32
for s, t in (("on seat", (1, 0, 0)), ("off the light", (1, 0, 0)), ("flash me", (1, 0, 0)), ("fill in a form", (1, 1, 0)), ("switch off the light", (1, 1, 1)), ("answer the phone", (1, 1, 1))):
    d.text(20, y + 23, s, 15, 0, INK, 160)
    for i, v in enumerate(t): d.add(R(182 + i * 62, y, 56, 34, GOLD if v else WHITE, 0, NAVY, 1)); v and d.add(P(f"M{202+i*62:g} {y+17:g}l5 6l11 -14", s=NAVY, sw=2.4))
    y += 38
end(d, y + 14, "A short journey is not a fault. Ask only how far your readers are.")

d = D("idiom-or-collocation", "Can you see the meaning?"); y = d.y + 6
for s, n, m in (("heavy rain", 5, "a great deal of rain"), ("raise money", 4, "collect it, for a purpose"), ("break the ice", 2, "start people talking"), ("under the weather", 0, "a little ill"), ("by the skin of my teeth", 0, "only just")):
    g = n == 0; d.text(20, y + 8, s, 15.5, 1, NAVY, 230)
    for i in range(5): d.add(R(256 + i * 25, y - 8, 21, 21, STEEL if i < n else WHITE, 0, NAVY, 1))
    d.text(20, y + 28, m, 14, 0, INK if not g else OCHRE, 340); y += 52
end(d, y, "Full boxes: the words tell you. Empty boxes: somebody has to. The top two are collocations, and the rest are idioms.")

d = D("four-pictures-at-once", "Too many pictures"); y = d.y
y = sheet(d, y, "\u2026 we need to {h1:bite the bullet} and {h2:take the bull by its horn.} \u2026 the project is {h3:dead in the water,} but if we {h4:put our shoulders to the wheel} we can still {h5:hit the ground running} and {h6:kill two birds with one stone.}", 15.5)
end(d, notes(d, y + 4, "a wounded soldier", "a farm (and it should be \u201cthe horns\u201d)", "a ship", "a cart in the mud", "a parachute, or a race", "a hunter"), "Try to paint it. If you cannot, the reader cannot either.")

d = D("carrying-a-proverb-across", "Carrying a proverb across"); y = d.y
for h, s, p in (("Word for word", "A single broomstick cannot sweep.", "Abroad: \u201cWhy not? Mine has a handle.\u201d"), ("With its other half", "A single broomstick cannot sweep, {h:but a bundle of broomsticks sweeps clean.}", "Now she can see our kind of broom."), ("With its meaning", "\u2026 sweeps clean. {h:Alone, we can do little; together, we can change our street.}", "Now she can use it.")): y = sheet(d, y, s, 15.5, head=h) - 6; y = d.text(20, y, p, 14, 1, OCHRE) + 14
end(d, y, "The middle one is often enough. Give as little help as will do.")

d = D("asking-a-million-readers", "Who stands beside \u201crain\u201d?"); y = d.y + 6
y = bars(d, y, (("heavy", 61, GOLD), ("light", 14), ("torrential", 12), ("pouring", 9), ("strong", 1, RED)))
end(d, y + 2, "Out of a hundred. (Invented figures, to show the idea. Search for the word in a free corpus and see the real ones.)")

d = D("how-the-mix-changes", "How the mix changes"); y = d.y + 6
for h, v in (("Minutes", (9, 1, 0)), ("Newsletter", (8, 5, 1)), ("Group message", (6, 8, 3))):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 18
    for n, c in zip(v, (STEEL, GOLD, RED)): [d.add(R(20 + i * 30, y, 26, 18, c, 0, NAVY, 1)) for i in range(n)]; n or d.text(20, y + 14, "none", 13.5, 0, MUTED); y += 23
    y += 20
end(d, key(d, y, (STEEL, "collocations"), (GOLD, "phrasal verbs"), (RED, "idioms")), "In a hundred words of each. (Invented figures.)")

d = D("one-announcement-five-passes", "One announcement, five passes"); y = d.y + 6
y = bars(d, y, (("1  Collocations: strong traffic; made emphasis", 2), ("2  Prepositions: interested on", 1), ("3  Phrasal verbs: fill the form; to see", 2), ("4  Idioms: three sayings in a row", 3, GOLD), ("5  Consistency: revert back", 1)), w=270)
end(d, y + 2, "Nine faults in three sentences, and every one was easy to mend once it was alone.")
