"""Lesson pictures for Rhetorical Analysis Essays. Run: python3 scripts/drawings/rhetorical-analysis-essays.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("rhetorical-analysis-essays")

import math
d = D("three-links", "Choice, effect, purpose"); y = d.y + 62
for x, t in ((82, "Choice"), (200, "Effect"), (318, "Purpose")): d.add(f'<ellipse cx="{x}" cy="{y}" rx="68" ry="44" fill="none" stroke="{GOLD if t == "Purpose" else NAVY}" stroke-width="7"/>'); d.text(x, y + 6, t, 15.5, 1, NAVY, 100, "middle")
y += 78
for a, b in (("Choice", "Paul quotes a Greek poet."), ("Effect", "Educated Athenians are surprised, and pleased."), ("Purpose", "He can lead them towards a God they do not know, without beginning from books they have not read.")): d.text(20, y, a, 14.5, 1, OCHRE, 80); y = d.text(98, y, b, 14.5, 0, INK, 284) + 8
end(d, y)

d = D("what-each-part-does", "Where does the speech go?"); y = d.y + 14; L = (y + 14, y + 66, y + 118)
for q, s in zip(L, ("the nation", "the field", "us")): hline(d, 96, q, 386, "#b8c0ca", 1); d.text(20, q + 5, s, 14, 0, MUTED, 74)
pts = [(120, 0), (172, 0), (224, 1), (276, 1), (328, 2), (376, 0)]
d.add(P("M" + "L".join(f"{a} {L[k]}" for a, k in pts), s=NAVY, sw=2.6))
for i, (a, k) in enumerate(pts, 1): d.add(C(a, L[k], 13, GOLD if i == 5 else WHITE, NAVY)); d.text(a, L[k] + 5, str(i), 15, 1, NAVY, 20, "middle")
y = L[2] + 44
for i, (a, b) in enumerate((("places us", "in a story that began in liberty"), ("tests", "whether such a nation can last"), ("agrees", "that the ceremony is proper"), ("refuses", "the dead have already done it"), ("hands over", "the unfinished work, to us"), ("enlarges", "so that the whole idea may live")), 1): d.text(20, y, str(i), 15, 1, OCHRE, 20); d.text(42, y, a, 15, 1, NAVY, 100); d.text(142, y, b, 14.5, 0, INK, 246); y += 25
end(d, y)

T_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../content-src/short/rhetorical-analysis-essays.md"), encoding="utf8").read()
g = T_[T_.find("> Four score and seven"):]; g = g[:g.find("from the earth.") + 15].replace(">", ""); W = re.findall(r"[A-Za-z']+", g)
d = D("one-word-through-the-speech", "One word, all the way through"); y = d.y + 6; n = 0; marks = []
for i, w in enumerate(W):
    x = 20 + i % 30 * 12; q = y + i // 30 * 30; l = w.lower()
    c = GOLD if l.startswith("dedicat") else ROYAL if l.startswith(("consecr", "hallow")) else GREY if l == "here" else "#e6ebf1"; h = 22
    d.add(R(x, q, 10, h, c, 0, NAVY if c in (GOLD, ROYAL) else "none", 1))
    if c == GOLD: n += 1; marks.append((n, x, q)); d.text(x + 5, q + 16, str(n), 11, 1, NAVY, 12, "middle")
y += (len(W) + 29) // 30 * 30 + 16
y = key(d, y, (GOLD, "dedicate, dedicated"), (ROYAL, "consecrate, consecrated, hallow"), (GREY, "here")) + 8
for a, s in (("1, 2", "The nation was dedicated to an idea."), ("3", "They have come to dedicate a field."), ("4", "They can not dedicate it."), ("5, 6", "It is for us to be dedicated.")): d.text(20, y, a, 15, 1, OCHRE, 40); d.text(64, y, s, 14.5, 0, INK, 320); y += 25
end(d, y - 4, f"Each bar is one of the {len(W)} words of the speech."); print(len(W), n) if n != 6 else None

d = D("before-he-stood-up", "Before he stood up"); y = d.y + 10
d.text(20, y, "Edward Everett", 15.5, 1, NAVY); d.add(R(20, y + 10, 360, 40, STEEL, 0, NAVY, 1.3)); d.text(32, y + 36, "about two hours: the battle, described", 14.5, 0, INK, 330); y += 86
d.text(20, y, "Abraham Lincoln", 15.5, 1, NAVY); d.add(R(20, y + 10, 6, 40, GOLD, 0, NAVY, 1.2)); d.text(38, y + 36, "about two minutes", 14.5, 0, INK, 200)
end(d, y + 82, "He does not describe the battle. That had been done. He asks what it was for.")

d = D("climb-to-the-purpose", "So what? So what? So what?"); y = d.y + 6; R_ = ("They are ready to be told: dedicate yourselves.", "They are left asking what they can do.", "The ceremony is beyond them.", "The three verbs grow holier.", "He says \u201cwe can not\u201d three times."); b = y + 296
d.add(P(f"M30 {y}V{b}M96 {y}V{b}", s=NAVY, sw=4))
for i, s in enumerate(R_):
    q = y + 28 + i * 60; d.add(P(f"M30 {q}H96", s=GOLD if i == 0 else STEEL, sw=6)); d.text(112, q + 5, s, 15, i == 0, NAVY if i == 0 else INK, 272)
    if i < 4: d.text(63, q + 36, "So what?", 13, 1, OCHRE, 66, "middle")
end(d, b + 22, "From the bottom: one mark. At the top: an essay.")

d = D("four-attempts-at-philemon", "Four attempts at one thesis"); y = d.y + 4
for i, (t, s) in enumerate((("4. A thesis", "By mentioning the debts that he will not claim, Paul leaves Philemon free, and makes refusal nearly impossible."), ("3. An idea", "He appeals to love and not to authority."), ("2. A list", "Paul uses ethos, pathos and wordplay."), ("1. A summary", "Paul asks Philemon to forgive Onesimus."))):
    w = 360 - i * 44; n = len(d.lines(s, 14.5, 0, w - 28)); h = 38 + n * 19.2; d.add(R(20, y, w, h, GOLD if i == 0 else STEEL if i == 1 else MIST if i == 2 else WHITE, 0, NAVY, 1.3)); d.text(34, y + 24, t, 15, 1, NAVY, w - 28); d.text(34, y + 46, s, 14.5, 0, INK, w - 28); y += h + 8
end(d, y + 14, "Read from the bottom. Each one holds more of the letter.")

d = D("by-device-by-idea", "Drawers, or steps?"); y = d.y + 10
d.text(20, y, "By device: four drawers", 15, 1, NAVY); y += 14
for i, s in enumerate(("Ethos", "Pathos", "Logos", "Questions")): x = 20 + i * 91; d.add(R(x, y, 86, 54, MIST, 0, NAVY, 1.3) + R(x + 33, y + 38, 20, 5, NAVY)); d.text(x + 43, y + 26, s, 14.5, 1, NAVY, 80, "middle")
y += 90; d.text(20, y, "By idea: three steps", 15, 1, NAVY); y += 14
for i, s in enumerate(("She tells what was saved before what was lost.", "The children gave first, so parents join them.", "Only then does she say what is needed.")): x = 20 + i * 34; d.add(R(x, y, 292, 46, GOLD if i == 2 else STEEL, 0, NAVY, 1.3)); d.text(x + 12, y + (28 if width(s, 14.5) < 270 else 20), s, 14.5, 0, INK, 270); y += 52
end(d, y + 18, "You could shuffle the drawers. You could not shuffle the steps.")

d = D("five-sentences-five-jobs", "Five sentences, five jobs"); y = d.y
y = sheet(d, y, "When Lincoln rose \u2026 {h1:a famous orator had just spoken for two hours, and thousands of men had fallen \u2026} {h2:The occasion required him to declare a cemetery open.} In about 270 words {h3:he did something stranger.} He {h4:agreed \u2026 announced that it was impossible, and gave his listeners another in its place.} {h5:By moving the word \u2018dedicate\u2019 \u2026 Lincoln turns a funeral into a recruitment of the living \u2026}", 14.5)
end(d, notes(d, y + 6, "Where we are, and after whom", "What was expected", "A puzzle", "What he did, in three verbs", "The thesis", size=14.5) - 6)

a = T_.find("Having gathered his audience for a ceremony"); para = T_[a:T_.find("ask what else it can offer.", a) + 26]
kinds = []; first = para.split(". ")[0] + "."
for seg in re.split(r"('[^']{6,}?'(?=[\s.,;:]))", para):
    k = 1 if seg.startswith("'") else 0; kinds += [k] * len(seg.split())
nc = len(first.split()); kinds = [2 if i < nc else k for i, k in enumerate(kinds)]; q_ = kinds.count(1); tot = len(kinds)
d = D("how-much-is-quotation", "How much is quotation?"); y = d.y + 6
for i, k in enumerate(kinds): d.add(R(20 + i % 20 * 18.1, y + i // 20 * 22, 15.5, 17, (STEEL, GOLD, NAVY)[k], 0, NAVY, .8))
y += (tot + 19) // 20 * 22 + 16
end(d, key(d, y, (NAVY, "the claim"), (GOLD, f"Lincoln\u2019s words: {q_}"), (STEEL, f"the writer\u2019s thinking: {tot-q_-nc}")) - 8, "Short quotations, far apart, and a great deal said about each."); QN = (q_, tot)

d = D("three-separate-questions", "Three separate questions"); y = d.y + 4
end(d, table(d, y, ("", "Fitted?", "Worked?", "Just?"), (("Paul at Athens", "{b:yes}", "in part", "{b:yes}"), ("The young men\u2019s advice", "{r:no}", "{r:no}", "{r:no}"), ("A rumour that empties a market", "{b:yes}", "{b:yes}", "{r:no}")), (20, 148, 232, 316), 14.5), "The last row is why you must never stop at the first question.")

d = D("two-answers-to-one-crowd", "Two answers to one crowd"); y = d.y + 6
d.add(R(20, y, 360, 42, MIST, 0, NAVY, 1.3)); d.text(200, y + 27, "\u201cMake thou it lighter unto us.\u201d", 15, 1, NAVY, 340, "middle"); y += 60
for x, t, s, r, c in ((108, "The old men", "\u201c\u2026 be a servant unto this people this day \u2026\u201d", "\u201c\u2026 thy servants for ever.\u201d", GOLD), (292, "The young men", "\u201c\u2026 I will chastise you with scorpions.\u201d", "\u201cWhat portion have we in David?\u201d", RED)):
    d.text(x, y + 8, t, 15.5, 1, NAVY, 170, "middle"); d.text(x, y + 34, s, 14.5, 0, INK, 160, "middle"); d.arrow(f"M{x} {y+96}V{y+122}"); d.add(R(x - 84, y + 126, 168, 58, c, 0, NAVY, 1.3)); n = len(d.lines(r, 14.5, 1, 150)); d.text(x, y + 160 - (n - 1) * 9.5, r, 14.5, 1, WHITE if c == RED else NAVY, 150, "middle")
end(d, y + 208, "The first speaks to them. The second speaks only about the king.")

d = D("the-folded-paper", "The folded paper"); y = d.y + 78
hline(d, 20, y, 380, NAVY, 2.2); X = lambda s: 20 + s * .9
d.add(R(20, y - 7, X(134) - 20, 14, STEEL, 0, NAVY, 1.1) + R(X(134), y - 34, 8, 68, GOLD, 0, NAVY, 1.2)); d.text(X(134) + 4, y - 44, "2.14", 15, 1, OCHRE, 60, "middle")
for i, h in enumerate((30, 14, 22, 12, 26, 16, 24, 14, 28, 18, 30, 20, 26, 32, 22, 30)): d.add(P(f"M{X(150)+i*14:g} {y-8}V{y-8-h}", s=ROYAL, sw=4))
d.text(82, y - 18, "silence", 13.5, 0, MUTED, 90, "middle"); d.text(278, y + 24, "voices from the seats", 13.5, 0, ROYAL, 200, "middle"); y += 64
for a, s in (("Before", "Eyes on the paper. English. The thanks in order."), ("2.14", "She stops, folds the paper, and puts it in her bag."), ("After", "No notes. Hausa. One name, and then another.")): d.text(20, y, a, 15, 1, OCHRE, 60); y = d.text(82, y, s, 14.5, 0, INK, 300) + 8
end(d, y)

d = D("forty-minutes", "Forty minutes"); y = d.y + 8
end(d, key(d, stack(d, y, (("One essay", "40 minutes", ((8, CREAM), (4, STEEL), (23, GOLD), (5, WHITE))),), h=54), (CREAM, "read the passage, twice"), (STEEL, "thesis and topic sentences"), (GOLD, "write"), (WHITE, "check names, tense, quotations")), "Twelve minutes before the first sentence. It feels long, and it is not.")
