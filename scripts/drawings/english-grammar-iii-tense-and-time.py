"""Lesson pictures for Tense, Agreement and Reference. Run: python3 scripts/drawings/english-grammar-iii-tense-and-time.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("english-grammar-iii-tense-and-time")

def tl(d, y, now=330):
    hline(d, 20, y, 380, NAVY, 1.4); now and (d.add(P(f"M{now:g} {y-16:g}V{y+16:g}", s=RED, sw=2)), d.text(now, y - 22, "now", 13, 1, RED, 50, "middle"))
band = lambda d, a, b, y, c=GOLD: d.add(R(a, y - 7, b - a, 14, c, 0, NAVY, 1.1))
dot = lambda d, x, y, c=GOLD: d.add(C(x, y, 7, c, NAVY))

d = D("two-stretches-of-time", "Five years, and five years"); y = d.y + 44
for a, b, c, l, s in ((150, 330, GOLD, ("2021", ""), "I have lived in Owerri for five years."), (40, 190, STEEL, ("2010", "2015"), "I lived in Owerri for five years.")):
    tl(d, y); band(d, a, b, y, c); d.text(a, y + 26, l[0], 13, 0, MUTED, 60, "middle"); l[1] and d.text(b, y + 26, l[1], 13, 0, MUTED, 60, "middle"); d.text(20, y + 54, s, 15.5, 1, NAVY); y += 116
end(d, y - 40, "Same length, same town. Only the first writer still has the key to the house.")

d = D("one-s-between-them", "One -s between them"); y = d.y + 8
for a, sa, b, sb in (("The pump", 0, "work", 1), ("The pump", 1, "work", 0), ("The trader", 0, "sell", 1), ("The trader", 1, "sell", 0)):
    for x, w, s in ((20, a, sa), (206, b, sb)):
        d.add(R(x, y, 174, 40, MIST, 0, NAVY, 1)); d.text(x + 16, y + 26, w, 16.5, 1, NAVY, 130); z = x + 18 + width(w, 16.5, 1)
        if s: d.add(R(z, y + 6, 18, 28, GOLD, 0, NAVY, 1)); d.text(z + 9, y + 26, "s", 16.5, 1, NAVY, 18, "middle")
    y += 48
end(d, y + 14, "The rule is for he, she, it and one thing or person, in the present.")

d = D("state-or-action", "Could you film it?"); y = d.y + 4
end(d, table(d, y, ("", "No: a state", "Yes: an action"), (("think", "I {b:think} you are right.", "I {h:am thinking} about it."), ("have", "She {b:has} a car.", "She {h:is having} lunch."), ("taste", "The soup {b:tastes} good.", "The cook {h:is tasting} it."), ("be", "He {b:is} rude. (Always.)", "He {h:is being} rude. (Today.)"), ("own", "She {b:owns} a farm.", "{m:never}")), (20, 72, 226), 14.5))

d = D("did-takes-the-past", "The past is shown once"); y = d.y + 8
for ws, ok in (((("She", 0), ("went.", 1)), 1), ((("Did", 1), ("she", 0), ("go?", 0)), 1), ((("She", 0), ("did", 1), ("not", 0), ("go.", 0)), 1), ((("Did", 2), ("she", 0), ("went?", 2)), 0)):
    x = 20
    for s, k in ws: w = width(s, 16, 1) + 22; d.add(R(x, y, w, 36, (WHITE, GOLD, WHITE)[k], 0, RED if k == 2 else NAVY, 1.6 if k == 2 else 1)); d.text(x + w / 2, y + 24, s, 16, 1, RED if k == 2 else NAVY, 120, "middle"); x += w + 6
    d.text(380, y + 24, "past, once" if ok else "past, twice", 14, 0 if ok else 1, MUTED if ok else RED, 120, "end"); y += 50
end(d, y + 12, "Gold: the word that carries the past.")

d = D("the-long-and-the-short", "The long one and the short one"); y = d.y + 40
for a, b, k in (("The lights went off", "while we were praying.", 1), ("When she arrived,", "we ate.", 0), ("When she arrived,", "we were eating.", 1)):
    tl(d, y, 0)
    if k: band(d, 70, 330, y, STEEL)
    else: dot(d, 260, y, STEEL)
    dot(d, 200, y); d.text(20, y + 34, a, 15, 1, OCHRE); d.text(24 + width(a, 15, 1) + 4, y + 34, b, 15, 0, INK, 220); y += 76
end(d, y - 14, "Gold: the short action. Blue: the other. In the second line she came first, and then we ate.")

d = D("is-the-time-shut", "Is the time shut, or open?"); y = d.y + 6
for h, ws, s, c in (("Shut: past simple", ("yesterday", "last week", "in 2019", "two days ago", "when I was ten"), "I saw him.", STEEL), ("Open: present perfect", ("today", "this month", "so far", "ever", "never", "yet", "since May"), "I have seen him.", GOLD)):
    d.text(20, y + 6, h, 15.5, 1, NAVY); y += 18; x = 20
    for w in ws:
        n = width(w, 14.5) + 20
        if x + n > 380: x = 20; y += 40
        d.add(R(x, y, n, 32, WHITE if c == GOLD else c, 0, NAVY, 1.1)); c == GOLD and d.add(P(f"M{x+n:g} {y:g}v32", s=WHITE, sw=3)); d.text(x + n / 2, y + 21, w, 14.5, 0, INK, 200, "middle"); x += n + 8
    d.text(20, y + 60, s, 17, 1, OCHRE); y += 92
end(d, y - 6, "One shut word in the sentence is enough: \u201cI saw him this morning, before nine.\u201d")

d = D("how-long-or-how-many", "How long, or how many?"); y = d.y + 40
tl(d, y); band(d, 60, 330, y); d.text(60, y + 28, "Monday", 13, 0, MUTED, 80, "middle"); d.text(20, y + 60, "How long?", 14, 0, INK); d.text(20, y + 82, "I have been writing all week.", 15.5, 1, NAVY); y += 116
for i in range(3): page(d, 60 + i * 62, y, 50, 64, 5); d.text(85 + i * 62, y + 82, str(i + 1), 14, 1, NAVY, 20, "middle")
d.text(20, y + 114, "How many?", 14, 0, INK); d.text(20, y + 136, "I have written three chapters.", 15.5, 1, NAVY)
end(d, y + 164, "A number in the sentence nearly always wants the short form.")

d = D("the-order-told-and-the-order-lived", "Lived in one order, told in another"); y = d.y + 8
B = lambda x, y, s, c: (d.add(R(x, y, 172, 42, c, 0, NAVY, 1.2)), d.text(x + 86, y + 27, s, 14.5, 1, NAVY, 168, "middle"))
d.text(20, y + 6, "What happened", 14, 0, MUTED); B(20, y + 16, "1  The bus left.", GOLD); B(208, y + 16, "2  We arrived.", STEEL)
d.text(20, y + 148, "What we write", 14, 0, MUTED); B(20, y + 158, "We arrived.", STEEL); B(208, y + 158, "The bus had left.", GOLD)
d.arrow(f"M106 {y+60:g}L286 {y+154:g}"); d.arrow(f"M294 {y+60:g}L112 {y+154:g}")
end(d, y + 228, "The lines cross, and so we need \u201chad\u201d. If you tell it in the order it happened, you do not.")

d = D("how-fixed-is-it", "How fixed is tomorrow?"); y = d.y + 6
for i, (s, n) in enumerate((("I think I will travel.", "a thought"), ("I am going to travel.", "a plan"), ("I am travelling at ten with Musa.", "arranged with someone"), ("The bus leaves at ten.", "a timetable"), ("I am about to leave.", "the bag is in my hand"))):
    for j in range(5): d.add(R(20 + j * 15, y + 6, 12, 22, GOLD if j <= i else WHITE, 0, NAVY, 1))
    d.text(108, y + 14, s, 15, 1, NAVY, 274); d.text(108, y + 34, n, 14, 0, INK, 270); y += 54
end(d, y + 10, "James would add, \u201cIf the Lord will\u201d, to every row.")

d = D("one-step-back-in-speech", "One step back"); y = d.y + 4
end(d, table(d, y, ("She said it", "We report it"), (("\u201cI {b:am} tired.\u201d", "She said she {h:was} tired."), ("\u201cWe {b:have finished.}\u201d", "She said they {h:had finished.}"), ("\u201cI {b:will} call.\u201d", "She said she {h:would} call."), ("\u201cI {b:can} help {b:tomorrow.}\u201d", "She said she {h:could} help {h:the next day.}"), ("{b:\u201cWhere do} you live?\u201d", "She asked where I {h:lived.}")), (20, 186), 15), "If it is still true, it may stay: She said that the earth goes round the sun.")

d = D("four-ifs", "Four kinds of \u201cif\u201d"); y = d.y + 4
for h, s, m in (("Always true", "If you {h:heat} ice, it melts.", 100), ("It may happen", "If it {h:rains,} we will move.", 50), ("It is not so now", "If I {h:had} a car, I would drive you.", 5), ("It did not happen", "If we {h:had left} early, we would have caught the bus.", 0)):
    d.text(20, y + 14, h, 15, 1, NAVY, 180); d.add(R(210, y + 4, 170, 12, WHITE, 0, NAVY, 1)); m and d.add(R(210, y + 4, 1.7 * m, 12, GOLD, 0, NAVY, 1)); y = mark(d, y + 38, s, 20, 360, 15) + 4
end(d, y + 6, "The bar is how likely it is. As the hope grows less, the verb goes further back.")

d = D("one-thread-of-the-past", "One thread of the past"); y = d.y + 6
vs = ("went", "fell", "stripped", "wounded", "departed", "came", "passed by", "came", "passed by", "came", "saw", "bound up", "brought", "took out")
hline(d, 20, y + 190, 380, NAVY, 1.6); d.text(20, y + 212, "the past simple", 14, 1, NAVY)
for i, v in enumerate(vs):
    x = 32 + i * 25.8; dot(d, x, y + 190, STEEL)
    g = f'<g transform="rotate(-60 {x:g} {y+176:g})">' + T(x, y + 180, v, 14.5) + "</g>"; d.add(g)
for x, s in ((262, "take care"), (352, "I will repay")): d.add(R(x - 48 if x > 300 else x - 40, y + 62, 84 if x > 300 else 80, 28, GOLD, 0, NAVY, 1.1)); d.text(x - 6 if x > 300 else x, y + 81, s, 13.5, 1, NAVY, 90, "middle")
d.text(222, y + 48, "in his own speech", 13.5, 0, MUTED, 160)
end(d, y + 244, "Not every verb is shown. All the others in the story\u2019s own voice are on the same thread.")

d = D("find-the-head", "Shut out the middle"); y = d.y
for t in ("The {h:list} {m:of candidates} {h:is} on the board.", "{h:One} {m:of the students} {h:has} been absent.", "The {h:price} {m:of the new books} {h:is} high.", "The {h:leader,} {m:together with his assistants,} {h:is} coming.", "{h:Where are} {m:Mrs Obi\u2019s} {h:keys?}"): y = sheet(d, y, t, 16, 1.5) - 12
end(d, y + 12, "Read only the gold words aloud. Does your ear agree?")

d = D("a-number-the-number", "A number of, the number of"); y = d.y + 8
d.text(20, y + 6, "A number of members are absent.", 16, 1, NAVY)
for i in range(24): d.add(C(32 + i % 12 * 30.4, y + 34 + i // 12 * 30, 9, GOLD if i in (2, 5, 8, 13, 16, 19, 22) else WHITE, NAVY))
d.text(20, y + 98, "Many people. So: are.", 14.5, 0, INK); y += 130
d.text(20, y + 6, "The number of members is growing.", 16, 1, NAVY); d.add(R(20, y + 20, 92, 58, GOLD, 0, NAVY, 1.4)); d.text(66, y + 60, "47", 30, 1, NAVY, 80, "middle"); d.text(130, y + 54, "One figure. So: is.", 14.5, 0, INK)
end(d, y + 104)

d = D("the-promise-of-a-pronoun", "Is the promise kept?"); y = d.y + 14
for a, b, r, ok in (("The hospital", "opened", "its new ward.", 1), ("The tailors", "lost", "their tapes.", 1), ("Every member", "must bring", "his or her card.", 1), ("A student", "must work if", "you want to pass.", 0)):
    c = ROYAL if ok else RED
    d.add(R(20, y + 20, 116, 34, STEEL, 0, NAVY, 1)); d.text(78, y + 42, a, 14.5, 1, NAVY, 114, "middle"); d.text(188, y + 42, b, 14, 0, INK, 100, "middle"); d.add(R(240, y + 20, 140, 34, GOLD if ok else WHITE, 0, NAVY if ok else RED, 1 if ok else 1.6)); d.text(310, y + 42, r, 14, 1, NAVY if ok else RED, 138, "middle")
    d.arrow(f"M300 {y+18:g}C260 {y-4:g} 130 {y-4:g} 84 {y+16:g}", c=c); y += 66
end(d, y + 14, "Number, person, gender. In the last line the student has turned into you.")

d = D("which-one-is-it", "Which one is \u201cit\u201d?"); y = d.y + 26
def bx(x, y, s, c, s2=NAVY): w = width(s, 15, 1) + 18; d.add(R(x, y, w, 32, c, 0, s2, 1.2)); d.text(x + w / 2, y + 21, s, 15, 1, s2, 200, "middle"); return x + w
d.text(20, y + 21, "When", 15); a = bx(64, y, "the lorry", STEEL); d.text(a + 8, y + 21, "hit", 15); b = bx(a + 34, y, "the bus,", STEEL); c = bx(b + 8, y, "it", WHITE, RED); d.text(c + 6, y + 21, "overturned.", 13.5, 0, INK, 100)
m = b + 24; d.arrow(f"M{m:g} {y+34:g}C{m-10:g} {y+70:g} 110 {y+76:g} 106 {y+36:g}", c=RED); d.arrow(f"M{m-4:g} {y-2:g}C{m-14:g} {y-18:g} {b-24:g} {y-18:g} {b-36:g} {y-3:g}", c=RED)
y += 112; a = bx(20, y, "The bus", STEEL); d.text(a + 8, y + 21, "overturned when the lorry hit", 15); z = a + 14 + width("overturned when the lorry hit", 15); bx(z, y, "it", GOLD); d.arrow(f"M{z+14:g} {y+34:g}C{z-20:g} {y+66:g} 80 {y+66:g} 58 {y+36:g}")
end(d, y + 90, "Two arrows: write it again. One arrow: the reader can go on.")

d = D("two-commas-one-brother", "Two commas, one brother"); y = d.y + 6
for t, n in (("My brother who lives in Kano is a doctor.", 4), ("My {b:brother,} who lives in {b:Kano,} is a doctor.", 1)):
    y = mark(d, y + 10, t, 20, 360, 16) + 60
    for i in range(n): person(d, 50 + i * 56, y + 12, GOLD if i == (2 if n > 1 else 0) else DEEP, 1.05)
    d.text(260 if n > 1 else 100, y - 18, "which one? The one in Kano." if n > 1 else "I have only one. By the way, he lives in Kano.", 14, 0, INK, 120 if n > 1 else 270); y += 40
end(d, y)

d = D("follow-one-woman", "Follow one woman"); y = d.y + 4
for h, x, c in (("the woman", 20, GOLD), ("the shop", 214, STEEL)): d.text(x, y + 6, h, 13.5, 0, MUTED)
y += 14
for i, (a, b) in enumerate((("Mrs Adewale", "a provision shop"), ("She", ""), ("its owner", "the shop"), ("The businesswoman", ""))):
    for x, s, c in ((20, a, GOLD), (214, b, STEEL)):
        if s: d.add(R(x, y, 166, 36, c, 0, NAVY, 1.2)); d.text(x + 83, y + 24, s, 15, 1, NAVY, 164, "middle")
        if i < 3 and (x == 20 or i < 2): d.add(P(f"M{x+83:g} {y+36 if s else y:g}V{y+56:g}", s=NAVY, sw=1.6))
    y += 56
d.add(P(f"M20 {y+4:g}H380", s=RED, sw=1.4)); d.text(20, y + 26, "new paragraph", 13.5, 0, RED); d.add(R(20, y + 36, 166, 36, GOLD, 0, NAVY, 1.2)); d.text(103, y + 60, "Mrs Adewale", 15, 1, NAVY, 164, "middle")
end(d, y + 100, "After the red line, start each chain again with a full name.")
