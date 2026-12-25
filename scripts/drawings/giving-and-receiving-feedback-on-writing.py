"""Lesson pictures for Giving and Receiving Feedback. Run: python3 scripts/drawings/giving-and-receiving-feedback-on-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("giving-and-receiving-feedback-on-writing")

tick = lambda d, x, y: d.add(P(f"M{x:g} {y:g}l5 6l10 -14", s=NAVY, sw=2.4))

d = D("what-a-comment-tells-you", "How much does it tell you?"); y = d.y + 8
for i, h in enumerate(("where", "why", "next")): d.text(258 + i * 44, y + 6, h, 13.5, 1, NAVY, 44, "middle")
y += 16
for s, t in (("\u201cWeak.\u201d", (0, 0, 0)), ("\u201cThe ending is awkward.\u201d", (1, 0, 0)), ("\u201cThe ending repeats the introduction.\u201d", (1, 1, 0)), ("\u201cThe ending repeats the introduction, and I still did not know what to do. Could it say what schools should do first?\u201d", (1, 1, 1))):
    n = len(d.lines(s, 14, 0, 206)); H = 20 + n * 18.5; g = sum(t) == 3; d.add(R(20, y, 212, H, CREAM if g else WHITE, 0, NAVY, 1)); d.text(28, y + 22, s, 14, 0, INK, 200)
    for i, v in enumerate(t): d.add(R(238 + i * 44, y, 40, H, (GOLD if g else STEEL) if v else WHITE, 0, NAVY, 1)); v and tick(d, 250 + i * 44, y + H / 2)
    y += H + 6
end(d, y + 14, "The last one took twenty seconds longer to write.")

d = D("right-help-at-the-right-time", "The right help at the right time"); y = d.y + 8
for h, v in (("First draft", (5, 5, 4, 1, 1)), ("Final draft", (1, 1, 2, 5, 5))):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 18
    for s, n in zip(("purpose", "order", "evidence", "sentences", "commas"), v): d.text(20, y + 15, s, 14, 0, INK, 80); d.add(R(104, y, n * 50, 20, GOLD if n > 3 else MIST, 0, NAVY, 1)); y += 27
    y += 20
end(d, y - 4, "The length is how much attention each deserves. On the first draft, let the commas sleep.")

d = D("honest-and-kind", "Honest, and kind"); y = d.y + 6
for i, (h, s, g) in enumerate((("Harsh", "\u201cThis is a mess.\u201d", 0), ("Truth in love", "\u201cThe need is clear. The budget has left out the training.\u201d", 1), ("Silent", "\u201cFine.\u201d", 0), ("Flattering", "\u201cExcellent! Send it as it is.\u201d", 0))):
    x, yy = 48 + i % 2 * 168, y + i // 2 * 122; d.add(R(x, yy, 164, 118, GOLD if g else WHITE, 0, NAVY, 1.4 if g else 1)); d.text(x + 12, yy + 26, h, 15, 1, NAVY, 144); d.text(x + 12, yy + 50, s, 14, 0, INK if not g else NAVY, 142)
d.arrow(f"M36 {y+240:g}V{y:g}"); d.arrow(f"M48 {y+252:g}H380"); d.add(f'<g transform="rotate(-90 26 {y+120:g})">' + T(26, y + 120, "more honest", 13.5, 1, ROYAL, "middle") + "</g>"); d.text(214, y + 272, "more caring", 13.5, 1, ROYAL, 160, "middle")
end(d, y + 302, "Most of us live in one of the lower corners. Which is yours?")

d = D("two-reads", "Twenty minutes with one page"); y = d.y + 10; x = 20
for n, s, c in ((6, "read", MIST), (2, "", GOLD), (9, "read again", STEEL), (3, "choose", CREAM)): b = n * 18; d.add(R(x, y, b, 50, c, 0, NAVY, 1.2)); s and d.text(x + b / 2, y + 30, s, 14, 1, NAVY, b, "middle"); x += b
for m in (0, 6, 8, 17, 20): d.text(max(20 + m * 18, 24), y + 68, str(m), 13, 0, MUTED, 24, "middle")
y += 100
for h, s, c in (("No pen.", "Where was I moved? Where was I lost?", MIST), ("One sentence.", "\u201cI think it is trying to \u2026\u201d", GOLD), ("With a pen.", "Large things first.", STEEL), ("Three only.", "Which matter most?", CREAM)): d.add(R(20, y - 12, 14, 14, c, 0, NAVY, 1)); d.text(42, y, h, 14.5, 1, NAVY, 110); d.text(150, y, s, 14, 0, INK, 232); y += 26
end(d, y + 6)

d = D("ten-comments-not-fifty", "Which would you rather get back?"); y = d.y + 4
import random
rnd = random.Random(7)
for k in (0, 1):
    x = 20 + k * 188; page(d, x, y, 172, 232, 0)
    for i in range(16): d.add(R(x + 14, y + 16 + i * 11, 140 if i % 5 != 4 else 90, 3.5, "#c3ccd6"))
for i in range(34):
    a, b = 30 + rnd.random() * 130, y + 14 + rnd.random() * 176; k = i % 3
    d.add(P(f"M{a:g} {b:g}h{14+rnd.random()*18:g}", s=RED, sw=2) if k == 0 else f'<ellipse cx="{a:g}" cy="{b:g}" rx="{9+rnd.random()*7:g}" ry="6" fill="none" stroke="{RED}" stroke-width="1.6"/>' if k == 1 else P(f"M{a:g} {b:g}l8 8M{a+8:g} {b:g}l-8 8", s=RED, sw=1.8))
d.text(32, y + 222, "See me.", 14, 1, RED)
for n, b in ((1, 22), (2, 66), (3, 121), (4, 165)): d.add(R(222, y + b - 6, 142, 16, CREAM)); d.add(R(222, y + b, 140, 3.5, "#c3ccd6")); d.dot(376, y + b, n, r=10)
for i in range(3): d.add(R(222, y + 200 + i * 9, 140 if i < 2 else 80, 3.5, ROYAL))
d.text(106, y + 258, "34 marks", 14.5, 1, RED, 160, "middle"); d.text(294, y + 258, "4 notes, and a word", 14.5, 1, NAVY, 172, "middle")
end(d, y + 288, "Both reviewers saw the same faults. One of them chose.")

d = D("the-same-truth-to-three-people", "One wrong date, three people"); y = d.y
for h, s in (("To a friend", "\u201cI think this date is wrong. The poster says 5 June.\u201d"), ("To a student", "\u201cLook at this date, and then at the poster. What do you notice?\u201d"), ("To the bishop", "\u201cMy lord, the poster has 5 June, and the letter has 4 June. Which should we print?\u201d")): y = sheet(d, y, s, 15.5, head=h) - 8
end(d, y + 8, "Nobody was left with the wrong date, and nobody was made to feel small.")

d = D("ask-small-get-much", "Ask small, get much"); y = d.y + 8
for q, n in (("\u201cWhat do you think?\u201d", 1), ("\u201cWhere did you stop? What is my point? Which word was strange?\u201d", 9)):
    y = d.text(20, y + 8, q, 15, 1, NAVY, 360) - 8
    for i in range(10): d.add(R(20 + i * 36, y, 31, 31, GOLD if i < n else WHITE, 0, NAVY, 1.1))
    d.text(20, y + 52, f"{n} useful answer" + ("s" if n > 1 else "") + " from ten readers", 14, 0, INK); y += 84
end(d, y - 6, "The readers were the same ten people. Only the question changed. (Invented figures.)")

d = D("a-day-between", "A day between"); y = d.y + 40
pts = ((0, 9), (1, 7), (2, 5), (3, 2)); y1, X, Y = line(d, y, pts, ((0, "at once"), (1, "an hour"), (2, "supper"), (3, "morning")), 170, (-.25, 3.3), (0, 10), (), RED, 36, 372)
for (a, b), s, dx, w in zip(pts, ("\u201cIt is unfair!\u201d", "\u201cWho is she?\u201d", "\u201cSome of it\u2026\u201d", "\u201cShe is right about the dates.\u201d"), (8, 8, 8, -30), (120, 120, 120, 120)): d.text(X(a) + dx, Y(b) - 12 if a < 3 else Y(b) - 34, s, 14, 1 if a == 3 else 0, NAVY if a == 3 else INK, w)
end(d, y1 + 6, "Height: how much it hurt. The comment did not change all night.")

d = D("from-guardian-angel-to-better-angels", "Seward\u2019s words, Lincoln\u2019s voice"); y = d.y
y = sheet(d, y, "I close. We are not, we must not be, {r:aliens} or {h:enemies,} but {r:fellow-countrymen and brethren.} Although {h:passion has strained} our {h:bonds of affection} {r:too hardly,} \u2026 The {h:mystic chords} which, {r:proceeding} from so many {h:battle-fields} and so many {h:patriot graves,} \u2026 will {h:yet} again {r:harmonize in their ancient music} when breathed upon by the {r:guardian} {h:angel} {r:of the nation.}", 14.5, head="Seward offered")
y = sheet(d, y, "I am {i:loath} to close. We are not {h:enemies,} but {i:friends.} We must not be enemies. Though {h:passion may have strained,} it must not {i:break} our {h:bonds of affection.} The {h:mystic chords} {i:of memory,} {i:stretching} from every {h:battle-field} and {h:patriot grave} \u2026 will {h:yet} {i:swell the chorus of the Union} when again {i:touched,} \u2026 by the {i:better} {h:angels} {i:of our nature.}", 14.5, head="Lincoln said")
end(d, key(d, y, (CREAM, "kept"), (RED, "let go"), (ROYAL, "his own")))

d = D("whose-turn-to-speak", "Whose turn is it to speak?"); y = d.y + 6; k = 14.4; x = 20
ps = ((6, "What stayed with us", MIST, "the group"), (5, "\u201cMay I ask you\u2026?\u201d", GOLD, "the writer"), (6, "Questions with no opinion in them", STEEL, "the group"), (6, "Opinions, if she would like them", MIST, "the group"), (2, "\u201cThank you.\u201d", GOLD, "the writer"))
for n, s, c, w in ps: d.add(R(x, y, n * k, 44, c, 0, NAVY, 1.2)); d.text(x + n * k / 2, y + 28, str(n), 15, 1, NAVY, 40, "middle"); x += n * k
y += 74
for n, s, c, w in ps: d.add(R(20, y - 12, 14, 14, c, 0, NAVY, 1)); d.text(42, y, w, 14, 1, NAVY, 90); d.text(130, y, s, 14, 0, INK, 254); y += 26
end(d, y + 6, "Minutes on one piece. In the second, third and fourth parts she writes notes, and does not defend.")

d = D("six-managers-or-four-jobs", "Six managers, or four jobs?"); y = d.y + 8
d.text(20, y + 6, "Before: 24 days", 15, 1, RED); y += 18
for i in range(6): d.add(R(20 + i * 60.5, y, 56, 50, WHITE, 0, RED, 1.3)); d.text(48 + i * 60.5, y + 22, "all", 13.5, 0, RED, 54, "middle"); d.text(48 + i * 60.5, y + 39, "of it", 13.5, 0, RED, 54, "middle")
y += 92; d.text(20, y + 6, "After: 8 days", 15, 1, NAVY); y += 18
for i, s in enumerate(("facts", "figures", "decision", "spelling")): d.add(R(20 + i * 91, y, 84, 50, GOLD, 0, NAVY, 1.3)); d.text(62 + i * 91, y + 31, s, 14.5, 1, NAVY, 82, "middle")
end(d, y + 80, "Two days for each reader. The report was better too: somebody had looked at the figures. (Invented figures.)")

d = D("answer-or-let-it-go", "Answer it, or let it go?"); y = d.y + 6
for s, a, c in (("\u201cIt was 1987, not 1978.\u201d", "Correct it. Thank him.", GOLD), ("\u201cI do not agree about fees.\u201d", "One calm reply, or none.", CREAM), ("\u201cSo parents are lazy?\u201d", "You never said so. Clarify once.", CREAM), ("\u201cYou are a fool.\u201d", "No answer.", WHITE), ("\u201cThis helped my son.\u201d", "\u201cThank you. I am glad.\u201d", CREAM)):
    d.add(R(20, y, 360, 54, c, 0, NAVY, 1.1)); d.text(32, y + 22, s, 14.5, 0, INK, 340); d.text(32, y + 43, a, 14.5, 1, NAVY, 340); y += 59
end(d, y + 14, "Ask before each reply: will it help a reader, or only me?")
