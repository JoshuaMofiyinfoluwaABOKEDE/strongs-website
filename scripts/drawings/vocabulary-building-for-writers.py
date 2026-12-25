"""Lesson pictures for Vocabulary Building for Writers. Run: python3 scripts/drawings/vocabulary-building-for-writers.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("vocabulary-building-for-writers")

d = D("two-rooms", "Two rooms, and a door"); y = d.y + 6
d.add(R(20, y, 360, 262, MIST, 0, NAVY, 1.3), R(48, y + 118, 304, 122, GOLD, 0, NAVY, 1.4)); d.text(34, y + 26, "Words that you understand", 15.5, 1, NAVY); d.text(62, y + 144, "Words that you use", 15.5, 1, NAVY)
for a, b, s in ((34, 58, "ameliorate"), (150, 74, "protracted"), (270, 52, "makeshift"), (290, 98, "ratify"), (62, 178, "begin"), (150, 200, "good"), (236, 176, "broken"), (76, 222, "roof"), (290, 220, "goat")): d.text(a, y + b, s, 15, 0, NAVY)
d.text(228, y + 104, "candid", 16, 1, OCHRE); d.arrow(f"M250 {y+110:g}V{y+150:g}", 0, OCHRE)
end(d, y + 290, "The outer room is always bigger. Every good sentence that you write carries something through the door.")

d = D("the-clue-is-next-door", "The clue is next door"); y = d.y
y = sheet(d, y, "The flood {h1:displaced} over two hundred families in Lokoja. {u:Many now live in} {h2:makeshift} {u:shelters of tarpaulin and wood,} and relief workers fear that {h3:sanitation} {u:will soon become a serious problem.}", 17.5)
y = notes(d, y, "They live somewhere else now: driven out", "Tarpaulin and wood: put together in a hurry", "Hundreds of people, and no taps: keeping clean")
end(d, y, "Gold: the stranger. Underlined: the neighbour who knows him.")

d = D("one-root-many-branches", "One root, many branches"); y = d.y + 6
for i, (s, m) in enumerate((("import", "carry in"), ("export", "carry out"), ("transport", "carry across"), ("report", "carry back"), ("support", "carry from below"), ("portable", "easy to carry"))):
    x, t = (20 if i % 2 == 0 else 236), y + i // 2 * 72; d.add(R(x, t, 144, 56, STEEL, 0, NAVY, 1.1)); d.text(x + 72, t + 24, s, 16, 1, NAVY, 136, "middle"); d.text(x + 72, t + 45, m, 14, 0, NAVY, 140, "middle"); hline(d, 164 if i % 2 == 0 else 200, t + 28, 200 if i % 2 == 0 else 236, NAVY, 2)
d.add(R(198, y + 28, 4, 208, NAVY, 0), R(130, y + 226, 140, 58, GOLD, 0, NAVY, 1.4)); d.text(200, y + 251, "port", 18, 1, NAVY, 100, "middle"); d.text(200, y + 273, "carry", 14.5, 0, NAVY, 100, "middle")
end(d, y + 312, "A report carries something back to those who were not there. The root still knows what the word is for.")

d = D("read-the-whole-entry", "Read the whole entry"); y = d.y
y = sheet(d, y, "{b1:cope} {m:/k\u0259\u028ap/} {u2:verb [intransitive]} / {m3:to deal successfully with something difficult} / {h4:cope with something} / {m5:\u201cShe coped well with the pressure of exams.\u201d}", 17, 1.8)
y = notes(d, y, "How to spell it, and how to say it", "How it behaves in a sentence", "What it means", "What it goes with: \u201cwith\u201d, and never \u201cup with\u201d", "The word at work")
end(d, y, "Most of us read number 1, and shut the book. The mistake was waiting at number 4.")

d = D("a-map-of-careful-with-money", "Six words for one habit"); y = d.y + 18; H = 250
d.add(P(f"M200 {y}V{y+H}", s=GREY, sw=1.2), P(f"M20 {y+H/2:g}H380", s=GREY, sw=1.2))
d.text(200, y - 6, "formal", 13, 1, MUTED, 80, "middle"); d.text(200, y + H + 16, "informal", 13, 1, MUTED, 80, "middle"); d.text(20, y + H / 2 - 7, "blame", 13, 1, MUTED); d.text(380, y + H / 2 - 7, "praise", 13, 1, MUTED, 60, "end")
for a, b, s, c in ((322, 34, "prudent", STEEL), (280, 76, "frugal", STEEL), (318, 164, "thrifty", STEEL), (92, 88, "parsimonious", CREAM), (72, 162, "stingy", CREAM), (112, 212, "tight-fisted", CREAM)):
    w = width(s, 15, 1) + 20; d.add(R(a - w / 2, y + b - 16, w, 32, c, 0, NAVY, 1.1)); d.text(a, y + b + 5, s, 15, 1, NAVY, w, "middle")
end(d, y + H + 46, "Nobody has changed his spending. Only the speaker has moved.")

d = D("catch-it-before-it-falls", "Catch it before it falls"); y = d.y + 14
X = lambda t: 40 + t / 32 * 336
Y = lambda v: y + 200 - v * 1.9
d.add(P(f"M40 {y}V{y+200}H380", s=NAVY, sw=1.5))


def fall(a, b, k, c, w):
    """The fading of a memory from day a to day b, with half-life k."""
    ts = [a + (b - a) * i / 24 for i in range(25)]; d.add(P("M" + "L".join(f"{X(t):.1f} {Y(100 * .5 ** ((t - a) / k)):.1f}" for t in ts), s=c, sw=w))


fall(0, 32, 1.6, GREY, 2.4); D0 = (0, 1, 3, 7, 14, 30, 32)
for i, k in enumerate((1.6, 4, 9, 18, 40, 80)):
    fall(D0[i], D0[i + 1], k, OCHRE, 3)
    if 0 < i: d.add(C(X(D0[i]), Y(100), 6, GOLD, NAVY))
for t in (1, 3, 7, 14, 30): d.text(X(t), y + 218, str(t), 13, 0, INK, 30, "middle")
d.text(380, y + 236, "days", 13, 0, MUTED, 60, "end"); d.text(X(6.2), Y(12), "never seen again", 14, 1, MUTED, 150); d.text(X(16), Y(52), "seen five times", 14, 1, OCHRE, 150)
end(d, y + 262, "How well you remember one word. Each time you catch it, it falls more slowly. After the fifth, it is yours.")

d = D("which-shelf", "Which shelf?"); y = d.y + 6
for h, v, c in (("Formal", ("obtain", "ascertain", "defer", "solicit"), STEEL), ("Neutral", ("receive", "discover", "delay", "request"), GOLD), ("Informal", ("get", "find out", "put off", "ask for"), MIST)):
    d.text(20, y + 6, h, 14.5, 1, NAVY)
    for i, s in enumerate(v): d.add(R(20 + i * 91, y + 14, 87, 42, c, 0, NAVY, 1.1)); d.text(63.5 + i * 91, y + 40, s, 14.5, c == GOLD, NAVY, 84, "middle")
    d.add(R(16, y + 57, 368, 5, NAVY, 0)); y += 86
end(d, y + 2, "Go up when the occasion asks for it, and down among friends. If you are not sure, the middle shelf has never embarrassed anybody.")

d = D("three-layers-in-one-sentence", "Three layers in one sentence"); y = d.y
y = sheet(d, y, "In our clinic, {u:evidence} from the last two years {u:suggests} that early {h:referral} of mothers with {h:hypertension} is a {u:significant} {u:factor} in the {h:safe} births that we have seen.".replace("{h:safe}", "safe"), 18)
y = key(d, y, (WHITE, "plain: the words of any day"), (STEEL, "underlined: words of all serious writing"), (GOLD, "gold: words of the clinic"))
end(d, y + 6, "Learn the gold ones first. They are few, and the people you work with use them every day. Then learn the underlined ones, because they will go with you to your next job.")

d = D("five-steps-with-one-word", "One word, five steps"); y = d.y + 6
for i, (h, s) in enumerate((("Use", "\u201cDrains mitigate flooding.\u201d"), ("Adapt", "\u201cTrees mitigate the heat in our yard.\u201d"), ("Copy", "\u201cto mitigate the effects of flooding\u201d"), ("Understand", "make a bad thing less serious"), ("Recognise", "seen in a flood report"))):
    x = 20 + (4 - i) * 18; d.add(R(x, y, 380 - x, 52, GOLD if i == 0 else STEEL if i < 3 else MIST, 0, NAVY, 1.1)); d.text(x + 12, y + 21, f"{5-i}  {h}", 14.5, 1, NAVY); d.text(x + 12, y + 41, s, 14, 0, NAVY, 364 - x); y += 55
end(d, y + 18, "Begin at the bottom. Most words that we \u201cknow\u201d have stopped at the second step, and are waiting there.")
