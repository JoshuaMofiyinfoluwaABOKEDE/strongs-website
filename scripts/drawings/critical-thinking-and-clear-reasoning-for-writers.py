"""Lesson pictures for Critical Thinking and Clear Reasoning. Run: python3 scripts/drawings/critical-thinking-and-clear-reasoning-for-writers.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("critical-thinking-and-clear-reasoning-for-writers")

d = D("what-the-board-got", "What the board received"); y = d.y + 12
for h, r in (("First draft", (("History", 6, STEEL), ("The decision", 0, RED))), ("After one telephone call", (("Recommendation", 1, GOLD), ("Results so far", 1, STEEL), ("Costs and funding", 2, STEEL), ("Risks and dates", 1, STEEL), ("History", .2, STEEL)))):
    d.text(20, y, h, 15, 1, OCHRE, 300); y += 12
    for s, v, c in r: d.text(20, y + 17, s, 14.5, c != STEEL, NAVY, 140); d.add(R(164, y, max(v * 26, 2.5), 24, c, 0, NAVY if v else RED, 1)); d.text(174 + v * 26, y + 17, f"{v} page" + ("" if v == 1 else "s") if v not in (.2, 0) else ("one paragraph" if v else "not a word"), 14, 0, INK, 120); y += 32
    y += 24
end(d, y - 6, "He had asked the chairman, \u201cWhat decision is the board facing?\u201d")

d = D("five-words-four-questions", "Four places to put a finger"); y = d.y
y = sheet(d, y, "{h1:\u201cYoung people} {h2:today} {h3:do not} {h4:read.\u201d}", 20)
end(d, notes(d, y + 6, "Which ones? All of them? In this town?", "Compared with when? Were you there?", "How do I know? Whom did I ask?", "Books, news, Scripture, messages?"), "She ended with a longer sentence that was true, and a better article.")

d = D("what-the-plan-stands-on", "What the plan stands on"); y = d.y + 8
d.add(R(20, y, 360, 48, NAVY, 0)); d.text(200, y + 30, "\u201cTablets will improve results.\u201d", 16, 1, WHITE, 340, "middle"); y += 48
for i, (s, t, k) in enumerate((("charged at home", "many homes have little power", 0), ("teachers trained", "no plan for it", 0), ("not lost or broken", "nobody knows", 1), ("books were the cause", "nobody knows", 1), ("results measured", "no plan for it", 0))):
    X = 20 + i * 73; d.add(R(X, y + 3, 68, 92, MIST, 0, NAVY, 1.2) if k else f'<rect x="{X}" y="{y+3}" width="68" height="92" fill="{WHITE}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="5 4"/>'); d.text(X + 34, y + 38, s, 12.5, 1, NAVY if k else RED, 67, "middle"); d.text(X + 34, y + 116, t, 13, 0, INK, 71, "middle")
end(d, y + 196, "Three legs are missing, and two have not been tried. So they began with two schools, sockets and training.")

d = D("what-else-happened", "Who emptied Wednesday?"); y = d.y + 16; y0 = y
P0 = [(1, 60), (2, 59), (3, 57), (4, 42), (5, 36), (6, 31), (7, 27), (8, 25)]
y, X, Y = line(d, y, P0, [(i, str(i)) for i in range(1, 9)], h=180, yr=(0, 70), ylab=((0, "0"), (20, "20"), (40, "40"), (60, "60")))
for n, t in ((1, 2), (2, 3), (3, 4), (4, 5)): v = dict(P0)[t]; d.add(P(f"M{X(t)} {Y(v)+6}V{Y(8)-11}", s=GREY, sw=1.2)); d.add(C(X(t), Y(8), 11, WHITE, NAVY)); d.text(X(t), Y(8) + 5, str(n), 13.5, 1, NAVY, 18, "middle")
d.text(210, y - 4, "months", 13.5, 0, MUTED, 90, "middle")
end(d, notes(d, y + 22, "A new pastor arrives", "The meeting is moved from six to five o\u2019clock", "The rains begin", "The price of fuel goes up"), "The steepest fall came after number 2. It is still only a clue. Ask the thirty-five who stopped coming.")

d = D("chain-or-pillars", "Together, or each alone?"); y = d.y + 14
def bb(x, y, w, h, s, f, b=0): d.add(R(x, y, w, h, f, 0, NAVY, 1.3)); d.text(x + w / 2, y + (24 if h > 34 else 21), s, 14.5, b, NAVY, w - 12, "middle")
d.text(20, y, "Linked", 15, 1, OCHRE); y += 12; bb(90, y, 220, 34, "We need another hall.", GOLD, 1); d.add(P(f"M200 {y+34}V{y+56}M112 {y+56}H288V{y+76}M112 {y+56}V{y+76}", s=NAVY, sw=1.8)); bb(24, y + 76, 176, 40, "The hall seats 300.", MIST); bb(200, y + 76, 176, 40, "450 have registered.", MIST); d.text(200, y + 138, "Either one alone proves nothing.", 14, 0, MUTED, 300, "middle"); y += 172
d.text(20, y, "Independent", 15, 1, OCHRE); y += 12; bb(90, y, 220, 34, "Let us meet online.", GOLD, 1)
for i, s in enumerate(("saves fares", "helps those abroad", "no fee for the hall")): x = 20 + i * 123; d.add(P(f"M{x+57} {y+74}V{y+54}L{200+(i-1)*50} {y+36}", s=NAVY, sw=1.8)); bb(x, y + 74, 114, 60, s, MIST)
d.text(200, y + 156, "Take one away, and two still stand.", 14, 0, MUTED, 300, "middle"); end(d, y + 188)

d = D("how-far-can-it-reach", "How far may one survey reach?"); y = d.y + 6
for i, (h, s, f) in enumerate((("Nigeria", "Say nothing yet.", WHITE), ("Aba", "\u201cIt would be worth asking.\u201d", MIST), ("This market\u2019s customers", "\u201cIt suggests\u2026\u201d", STEEL), ("The 25 who were asked", "\u201c20 of the 25 preferred local shoes.\u201d", GOLD))): X = 20 + i * 22; Y = y + i * 62; d.add(R(X, Y, 360 - i * 44, 300 - i * 74, f, 0, NAVY, 1.4)); d.text(X + 12, Y + 24, h, 15, 1, NAVY, 330 - i * 44); d.text(X + 12, Y + 46, s, 14.5, 0, INK, 336 - i * 44)
end(d, y + 330, "The further out you go, the weaker the verb. Her first draft had begun with the outside box.")

d = D("the-road-and-the-rain", "The road, and the rain"); y = d.y + 14; rain = (1, 2, 6, 10, 15, 21, 25, 24, 23, 14, 4, 1); cas = (22, 20, 20, 26, 38, 55, 78, 92, 90, 74, 48, 28); b = y + 180; X = lambda i: 30 + i * 29
d.add(P(f"M22 {y}V{b}H380", s=NAVY, sw=1.4))
for i, v in enumerate(rain): d.add(R(X(i), b - v * 6, 22, v * 6, STEEL, 0, NAVY, .8)); d.text(X(i) + 11, b + 18, "JFMAMJJASOND"[i], 13.5, 0, INK, 20, "middle")
d.add(f'<path d="M' + "L".join(f"{X(i)+11} {b-v*1.75}" for i, v in enumerate(cas)) + f'" fill="none" stroke="{RED}" stroke-width="3"/>'); d.add(f'<path d="M{X(5)-3} {y-4}V{b}" stroke="{NAVY}" stroke-width="1.8" stroke-dasharray="5 4"/>'); d.text(X(5) - 9, y + 12, "road opens", 14, 1, NAVY, 90, "end")
key(d, b + 34, (STEEL, "rainfall"), (RED, "malaria cases")); end(d, b + 94, "The report blamed the road. The cases rose with the water, about a month behind, and fell with it too.")

d = D("gone-and-to-come", "What can still be decided?"); y = d.y + 10
for s, v, c, t in (("\u20a618 million", 18, GREY, "spent, whatever we decide"), ("\u20a612 million", 12, GOLD, "still in our hands")): d.text(20, y + 6, s, 16, 1, NAVY, 150); d.text(140, y + 6, t, 14.5, 0, MUTED, 240); d.add(R(20, y + 16, v * 20, 40, c, 0, NAVY, 1.3)); y += 86
d.text(20, y + 2, "The \u20a612 million could:", 15, 1, OCHRE, 300); end(d, notes(d, y + 26, "finish the building", "finish one floor, and use it", "wait, and rent a hall for some years"), "\u201cIf we were starting today, with \u20a612 million, what would we do?\u201d")

d = D("five-weak-places", "Weak places in one paragraph"); y = d.y
y = sheet(d, y, "Anyone who supports the new levy {h1:clearly does not care about the poor.} The government {h2:always wastes money,} and if this levy passes, {h3:next they will tax the air we breathe.} {h4:Everyone I know is against it.}", 15.5)
end(d, notes(d, y + 4, "Attacks the people, and not their reason", "\u201cAlways\u201d: hasty generalisation", "Slippery slope", "Appeal to popularity", "And the one that is missing: why do its supporters support it?"))

d = D("what-successful-meant", "120 graduates, six months later"); y = d.y + 8
for i in range(120): d.add(R(20 + i % 20 * 18.1, y + i // 20 * 24 + (12 if i >= 60 else 0), 15.5, 20, GOLD if i < 74 else WHITE, 0, NAVY, .9))
d.add(P(f"M16 {y+75}H384", s=RED, sw=2.2)); y += 176; d.text(20, y, "Red line: the target, 60 (50%)", 14, 1, RED, 300); key(d, y + 22, (GOLD, "74 earn from the skill (62%)"), (WHITE, "46 do not, so far")); end(d, y + 84, "\u201cSuccess\u201d was defined before the counting. Confidence was not measured, and the report says so.")

d = D("where-the-point-was", "Where was the point?"); y = d.y + 18
B = [("background", MIST)] * 3 + [("option", STEEL)] * 4 + [("WHAT I ADVISE", GOLD)]; A = [("WHAT I ADVISE", GOLD), ("reason", MIST), ("reason", MIST), ("reason", MIST), ("options compared", STEEL), ("risks", STEEL), ("next steps", STEEL)]
for i, (h, L) in enumerate((("Before", B), ("After", A))): X = 20 + i * 190; d.text(X, y, h, 15, 1, NAVY, 170); [(d.add(R(X, y + 12 + j * 34, 170, 30, f, 0, NAVY, 1.1)), d.text(X + 85, y + 32 + j * 34, s, 14, f == GOLD, NAVY, 160, "middle")) for j, (s, f) in enumerate(L)]
end(d, y + 312, "The director reads the first of these on Monday, and the second in the lift.")

d = D("how-much-is-most", "How much is \u201cmost\u201d?"); y = d.y + 10; X = lambda v: 124 + v * 2.52
[d.add(P(f"M{X(v)} {y-2}V{y+262}", s="#d5dbe2", sw=1)) for v in (0, 25, 50, 75, 100)]
for s, a, b, c in (("all", 99, 100, NAVY), ("nearly all", 90, 99, STEEL), ("most", 51, 89, GOLD), ("about half", 45, 55, STEEL), ("some", 10, 45, STEEL), ("few", 1, 10, STEEL), ("none", 0, 1, NAVY)): d.text(20, y + 22, s, 15.5, c == GOLD, NAVY, 100); d.add(R(X(a), y + 4, max((b - a) * 2.52, 5), 26, c, 0, NAVY, 1.1)); y += 37
[d.text(X(v), y + 20, f"{v}%", 13, 0, INK, 44, "middle") for v in (0, 50, 100)]; end(d, y + 50, "Writers differ about the edges. Nobody differs about \u201c74 of 120\u201d.")

d = D("one-market-five-places", "One move, five places to stand"); y = d.y + 4
end(d, table(d, y, ("Who", "What it means to them"), (("The council", "A clear road"), ("A trader", "No shade, and nobody passing before noon"), ("A mother who sells", "Too far from the children\u2019s school"), ("A bus driver", "Twenty minutes saved on each journey"), ("A buyer", "One more fare")), (20, 158), 15), "All five are telling the truth. The first draft had asked only one of them.")

d = D("down-to-the-root", "Why? Why? Why? Why? Why?"); y = d.y + 6; L = ("Pupils arrive late.", "They walk a long way.", "There is no transport.", "The bus broke down a year ago.", "There was no money to mend it.", "The budget has no line for repairs.")
for i, s in enumerate(L): d.add(R(20, y, 300, 38, GOLD if i == 5 else WHITE if i else MIST, 0, NAVY, 1.4)); d.text(34, y + 25, s, 15, i in (0, 5), NAVY, 276); (i < 5 and (d.arrow(f"M60 {y+40}V{y+62}"), d.text(76, y + 57, "Why?", 14, 1, OCHRE, 60))); y += 66
end(d, y + 2, "Punishment works on the top box. One line in the budget works on the bottom one.")

d = D("a-line-down-the-middle", "A line down the middle"); y = d.y + 14
d.add(R(20, y, 360, 268, PALE, 0, NAVY, 1.4)); d.add(P(f"M200 {y}V{y+268}M20 {y+36}H380", s=NAVY, sw=1.5)); d.text(110, y + 25, "Pro: take the post", 15, 1, NAVY, 170, "middle"); d.text(290, y + 25, "Con: stay", 15, 1, NAVY, 170, "middle"); q = y + 64
for x, L in ((34, (("a better salary", 1), ("work I do well", 0), ("a school for Ruth", 2), ("time to study", 3), ("a new start", 3))), (214, (("leaving my mother", 2), ("higher rent", 1), ("losing the choir", 3), ("a longer journey", 0))) ):
    k = 0
    for s, g in L: struck = not (x == 34 and g == 0) and not (x == 214 and g == 0 and False); d.text(x, q + k * 42, s, 15, not struck, NAVY if not struck else INK, 160); struck and d.add(P(f"M{x-3} {q-5+k*42}h{len(s)*7.4+4}", s=RED, sw=2)); (struck and d.text(x + 158 if x == 34 else x + 156, q + k * 42, "ABCD"[g], 13.5, 1, RED, 20, "end")); k += 1
end(d, y + 300, "Struck out together: B, one for one; C, one for one; D, two for one; A, too small to matter. One reason is left.")

d = D("says-infers-applies", "John 6:1\u201313, in three columns"); y = d.y + 4
end(d, table(d, y, ("It says", "We may infer", "It does not say"), (("He fed about five thousand men with five loaves.", "He cares that people are hungry.", "that a gift returns five times over"), ("Twelve baskets were left.", "What he gives is enough.", "that we shall all be rich"), ("\u201cI am the bread of life\u201d (6:35).", "The sign points to him.", "that the bread was the point")), (20, 144, 264), 14.5), "The first draft had been built entirely out of the third column.")
