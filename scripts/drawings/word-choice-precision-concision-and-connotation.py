"""Lesson pictures for Word Choice. Run: python3 scripts/drawings/word-choice-precision-concision-and-connotation.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("word-choice-precision-concision-and-connotation")

d = D("who-implies-who-infers", "Who implies, and who infers?"); y = d.y + 4
d.add(R(20, y + 40, 100, 70, STEEL, 0, NAVY, 1.3), R(280, y + 40, 100, 70, GOLD, 0, NAVY, 1.3), R(130, y - 2, 140, 34, CREAM, 0, NAVY, 1.1))
d.text(70, y + 80, "the host", 15.5, 1, NAVY, 90, "middle"); d.text(330, y + 80, "the guest", 15.5, 1, NAVY, 90, "middle"); d.text(200, y + 20, "\u201cIt\u2019s getting late.\u201d", 14, 0, INK, 136, "middle"); d.arrow(f"M124 {y+75}H274", 0, OCHRE)
d.text(20, y + 142, "He implies:", 15.5, 1, NAVY); d.text(20, y + 163, "he puts it in.", 15.5, 0, INK); d.text(380, y + 142, "She infers:", 15.5, 1, NAVY, 150, "end"); d.text(380, y + 163, "she takes it out.", 15.5, 0, INK, 150, "end")
end(d, y + 192, "If you write that the guest \u201cimplied\u201d it, you have sent her home for the wrong reason.")

d = D("down-the-ladder", "Down the ladder"); y = d.y + 6; y0 = y
for i, (s, w) in enumerate((("wealth", 120), ("farm assets", 150), ("livestock", 180), ("goats", 210), ("Mama Bisi\u2019s three brown goats, tied behind her shop", 280))):
    h = 38 if i < 4 else 58; g = i == 4; d.add(R(200 - w / 2, y, w, h, GOLD if g else STEEL if i > 1 else MIST, 0, NAVY, 1.2)); d.text(200, y + 24, s, 15.5, g, NAVY, w - 14, "middle"); y += h + 10
d.arrow(f"M36 {y0+4}V{y-16}", 0, OCHRE); d.arrow(f"M364 {y-16}V{y0+4}"); d.text(20, y + 12, "down: show it", 14, 1, OCHRE); d.text(380, y + 12, "up: say what it means", 14, 1, ROYAL, 200, "end")
end(d, y + 40, "You can count the last one. You could trip over them. Nobody has ever tripped over wealth.")

d = D("which-sunday", "Which Sunday?"); y = d.y + 6
for i, s in enumerate("SMTWTFS"): d.text(44 + i * 52, y + 4, s, 14, 1, MUTED, 40, "middle")
for r, a in enumerate((7, 14, 21)):
    for i in range(7):
        n = a + i; g = n in (14, 21); x, t = 20 + i * 52, y + 14 + r * 52; d.add(R(x, t, 48, 48, GOLD if g else WHITE, 0, RED if n == 10 else NAVY, 3 if n == 10 else 1)); d.text(x + 24, t + 30, str(n) + ("?" if g else ""), 16, g or n == 10, RED if n == 10 else NAVY, 46, "middle")
end(d, y + 196, "Red: today. \u201cThis coming Sunday\u201d is the 14th. \u201cNext Sunday\u201d is the 14th in one house, and the 21st in the house beside it.")

d = D("what-the-verb-says-about-him", "What does the verb say about him?"); y = d.y
y = table(d, y, ("The treasurer\u2026", "\u2026and what we now think of him"), (("said", "Nothing. We are waiting for the rest."), ("explained", "He had a reason, and he gave it."), ("admitted", "It was his fault."), ("claimed", "The writer does not believe him."), ("insisted", "Somebody had said that they were not late.")), (20, 146), 15)
end(d, y, "\u201c\u2026that the accounts were late.\u201d One fact, and five treasurers. Four of these verbs need evidence.")

d = D("what-the-baker-can-prove", "What can the baker prove?"); y = d.y
y = sheet(d, y, "Our {x:very} delicious, {x:extremely} soft, {x:super} {x:amazing} and {x:totally} fresh bread is {x:truly the best bread you will ever eat.}", 17, head="Before")
y = sheet(d, y, "{h:Baked before dawn} each morning {h:in Surulere,} our bread reaches your table {h:soft and warm.} Try it with {h:akara} on Saturday mornings.", 17, head="After")
end(d, y, "Struck out: anybody could say it. Gold: you could go there at five in the morning, and see.")

d = D("how-loud-is-the-claim", "How loud is the claim?"); y = d.y + 8
for s, w, e, c in (("\u201cMy cough went after I drank it.\u201d", 60, "you need only yourself", STEEL), ("\u201cMany people here use it for coughs.\u201d", 140, "you must have asked them", STEEL), ("\u201cIt may help with a cough.\u201d", 230, "you need somebody\u2019s careful study", STEEL), ("\u201cIt cures coughs.\u201d", 360, "you need proof, and there is none here", RED)):
    d.text(20, y + 5, s, 15, 1, RED if c == RED else NAVY); d.add(R(20, y + 14, w, 18, c, 0, NAVY, 1.1)); d.text(20, y + 50, e, 14, 0, INK); y += 74
end(d, y, "The longer the bar, the more you must be able to show. People act on the last one.")

d = D("cut-by-half", "Half of it was not needed"); y = d.y
y = sheet(d, y, "{x:Each and} every member {x:is hereby reminded to} {b:should} return {x:back} the {b:green} forms, {x:which are green in colour, at this point in time.} {b:now.} Please {x:revert back} {b:let us know} if you {x:have any future plans} {b:plan} to travel.", 17.5)
end(d, y, "Struck out: gone. Bold: what the editor put in. Nobody lost a fact, and everybody will read to the end.")


def squares(d, y, title, n, G):
    d.text(20, y + 4, title, 15, 1, NAVY); y += 14
    for i in range(n): d.add(R(20 + i % 20 * 18, y + i // 20 * 18, 14, 14, GOLD if i in G else MIST, 0, NAVY, .9))
    return y + (n + 19) // 20 * 18 + 26


A = "We would like to take this opportunity to inform you that due to the fact that the *funding situation is basically *uncertain at the present time, it is necessary that we *postpone *the *training *workshop that was scheduled for the purpose of building capacity in the area of *record-keeping.".split()
B = "*Because *our *funding is *uncertain, we must *postpone the *record-keeping *workshop. We *will *send *a *new *date by *30 *May.".split()
d = D("every-word-a-square", "One square for each word"); y = d.y + 6
for h, v in (("Before", A), ("After", B)): y = squares(d, y, f"{h}: {len(v)} words", len(v), {i for i, w in enumerate(v) if w[0] == "*"})
end(d, y + 2, "Gold: words that tell the reader something. The second letter has more gold in it than the first, because there was room for a date.")

d = D("too-short-too-long", "Too short, too long"); y = d.y + 24
d.add(P(f"M40 {y}V{y+190}H380", s=NAVY, sw=1.5), P(f"M50 {y+168}C96 {y+40} 118 {y+8} 158 {y+8}S290 {y+70} 372 {y+166}", s=OCHRE, sw=3))
for a, b, g in ((56, 152, 0), (158, 8, 1), (356, 146, 0)): d.add(C(a, y + b, 8, GOLD if g else STEEL, NAVY))
d.text(72, y + 158, "\u201cSend the report.\u201d", 14, 1, NAVY, 150); d.text(158, y - 10, "\u201cGood morning, sir. Please could you\u2026\u201d", 14, 1, NAVY, 300, "middle"); d.text(300, y + 122, "\u201cI most humbly\u2026\u201d", 14, 1, NAVY, 130, "end")
d.text(46, y + 208, "few words", 13, 0, MUTED); d.text(380, y + 208, "many words", 13, 0, MUTED, 100, "end"); d.text(46, y + 36, "\u2191 respect", 13, 0, MUTED, 70)
end(d, y + 238, "On the left he feels ordered about. On the right he feels tired, and is not sure what you wanted.")

d = D("one-crowd-three-reporters", "One morning, three reporters"); y = d.y
for h, s in (("Against them", "A {r:mob} of {r:disgruntled} traders {r:stormed} the council office, {r:demanding} a reversal of the levy."), ("Neither", "A group of traders who opposed the levy went to the council office to ask for it to be reversed."), ("For them", "Hundreds of market {h:women marched} {h:peacefully} to the council office to {h:appeal} against the new levy.")): y = sheet(d, y, s, 16, head=h) - 8
end(d, y + 8, "Before you choose, ask what they did when they got there. If they sat down and waited, \u201cstormed\u201d is a lie.")

d = D("kind-or-hiding", "Kind, or hiding?"); y = d.y + 22
d.text(119, y - 6, "gentle", 15, 1, NAVY, 160, "middle"); d.text(299, y - 6, "not gentle", 15, 1, NAVY, 160, "middle")
for i, (h, a, ca, b, cb) in enumerate((("It tells us", "\u201cShe has passed on.\u201d", GOLD, "\u201cYour contract ends in May.\u201d", STEEL), ("It hides it", "\u201cWe are exploring new futures for you.\u201d", RED, "\u201cnegative growth\u201d \u201ccollateral damage\u201d", RED))):
    d.text(20, y + 14, h, 14.5, 1, NAVY)
    for x, s, c in ((20, a, ca), (202, b, cb)): d.add(R(x, y + 22, 178, 86, c, 0, NAVY, 1.2)); d.text(x + 89, y + 56, s, 15, c == GOLD, WHITE if c == RED else NAVY, 160, "middle")
    y += 124
end(d, y + 4, "The upper row is honest. The box at the lower left is the dangerous one, because we thank people for it.")

d = D("who-could-this-be-about", "Who could this be about?"); y = d.y
y = sheet(d, y, "{m:Our dear father is a pillar of the community, a man of timber and calibre who always goes the extra mile. Words cannot express how much he means to us.}", 16, head="Anybody\u2019s father")
y = sheet(d, y, "Our father {h:has repaired every broken chair in St Peter\u2019s church hall} at least once, {h:without charging a kobo.} When {h:our neighbour\u2019s shop burned down,} he was there {h:before the fire service, carrying out her stock.}", 16, head="This one")
end(d, y, "Put another man\u2019s name into each of them. The first still fits.")
