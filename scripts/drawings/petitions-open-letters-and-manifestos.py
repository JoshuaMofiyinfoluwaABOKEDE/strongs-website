"""Lesson pictures for Petitions, Open Letters and Manifestos. Run: python3 scripts/drawings/petitions-open-letters-and-manifestos.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("petitions-open-letters-and-manifestos")

d = D("who-speaks-to-whom", "Who speaks, and to whom?"); y = d.y + 8
def ppl(xs, b, c, r=9):
    for x in xs: bust(d, x, b, c, r)
for t, k in (("Petition", 0), ("Open letter", 1), ("Manifesto", 2)):
    d.text(20, y + 6, t, 15.5, 1, NAVY); b = y + 78
    if k == 0: ppl((34, 60, 86, 112, 138), b, ROYAL); bust(d, 340, b, OCHRE, 12); d.arrow(f"M164 {b-20}H306"); d.text(236, b - 28, "Will you do this?", 14, 0, INK, 150, "middle")
    if k == 1: bust(d, 50, b, ROYAL, 12); bust(d, 230, b, OCHRE, 12); d.arrow(f"M80 {b-20}H200"); d.text(140, b - 28, "Think again", 14, 0, INK, 120, "middle"); ppl((322, 346, 370), b, STEEL); d.add(P(f"M62 {b-46}C130 {b-84} 260 {b-84} 316 {b-46}", s=GREY, sw=1.6)); d.arrow(f"M306 {b-53}L320 {b-43}", 0, GREY); d.text(346, b + 18, "overhear", 13.5, 0, MUTED, 80, "middle")
    if k == 2: ppl((34, 60, 86), b, ROYAL); [d.arrow(f"M112 {b-20}L206 {b-20+j}") for j in (-34, 0, 34)]; ppl((232, 258, 284, 310, 336, 362), b, STEEL); d.text(296, b - 46, "Will you join us?", 14, 0, INK, 160, "middle")
    y = b + 42
end(d, y - 20)

d = D("six-rungs", "One rung at a time"); y = d.y + 6; b = y + 330
d.add(P(f"M34 {y}V{b}M112 {y}V{b}", s=NAVY, sw=4))
for i, (s, t) in enumerate((("A wider, lawful campaign", ""), ("Petition or letter, in public", ""), ("Petition, delivered privately", "17 April"), ("A meeting, with notes after", "20 March"), ("A private letter", "4 March"), ("A conversation", "2 March"))):
    q = y + 28 + i * 54; d.add(P(f"M34 {q}H112", s=GOLD if i > 1 else STEEL, sw=6)); d.text(73, q - 9, str(6 - i), 15, 1, NAVY, 30, "middle"); d.text(130, q + 1, s, 15, 1 if i > 1 else 0, NAVY if i > 1 else INK, 250)
    if t: d.text(130, q + 20, t, 14, 0, OCHRE, 150)
d.add(f'<path d="M20 {y+110}H380" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 5"/>'); d.text(380, y + 103, "above this line, it is public", 13.5, 0, RED, 220, "end"); end(d, b + 22, "Gold: climbed already, with a date to prove it.")

d = D("what-changed-and-why", "Safe, and stronger"); y = d.y
y = sheet(d, y, "\u201cDr Bello is a {r:wicked and corrupt} man \u2026 {r:Everybody knows} he is {r:killing patients} with fake drugs.\u201d", 15, head="Before")
y = sheet(d, y - 8, "{h1:\u201cBetween January and April,} {h2:eleven patients} \u2026 were asked to buy medicines from a shop outside the hospital \u2026 {h3:We hold copies of nine receipts.} We ask the board {h4:to investigate, and to report by 30 June.}\u201d", 15, head="After")
end(d, notes(d, y, "When", "How many", "What can be shown", "What should happen next", size=14.5) - 6)

d = D("the-petition-as-a-page", "One page, six parts"); y = d.y; d.add(R(70, y, 310, 430, WHITE, 0, NAVY, 1.6)); q = y + 16
def ln(q, w, n, c="#c3ccd6"):
    for i in range(n): d.add(R(86, q + i * 11, w * (.62 if i == n - 1 and n > 1 else 1), 4, c))
    return q + n * 11
marks = []
marks.append(q); d.add(R(86, q, 278, 16, NAVY)); q += 32; marks.append(q); q = ln(q, 170, 1) + 12; marks.append(q); q = ln(q, 278, 2) + 12; marks.append(q)
for i in range(4): d.text(86, q + 7, f"{i+1}.", 11, 1, NAVY, 20); [d.add(R(102, q + j * 11, 262 * (.7 if j else 1), 4, "#c3ccd6")) for j in range(2)]; q += 28
q += 6; q = ln(q, 278, 3) + 8; marks.append(q); d.add(R(80, q - 4, 290, 46, GOLD)); ln(q + 6, 270, 3, NAVY); q += 62; marks.append(q); q = ln(q, 200, 1) + 10
for i in range(5): d.add(P(f"M86 {q+8}q8 -10 14 0t16 0t12 -2", s=NAVY, sw=1.2) + R(200, q + 4, 90, 3, "#c3ccd6")); q += 16
for i, m in enumerate(marks): d.add(C(40, m + 5, 12, WHITE, NAVY)); d.text(40, m + 10, str(i + 1), 14.5, 1, NAVY, 20, "middle"); d.add(P(f"M53 {m+5}H70", s=NAVY, sw=1.2))
y += 456
end(d, notes(d, y, "Title: what is asked, and by when", "To whom", "Who we are, and how many", "The facts, numbered; then the reason", "The request", "Contact, signatures, date", size=14.5) - 6)

d = D("four-doubts", "Four doubts, four papers"); y = d.y + 6
for q, a in (("Is it real?", "A log, kept for thirty days"), ("Is it serious?", "96 women, two working toilets"), ("Is it mine to mend?", "The hostel handbook, page 12"), ("Can I afford it?", "The plumber\u2019s quotation")):
    d.add(R(20, y, 146, 54, STEEL, 0, NAVY, 1.4)); d.text(93, y + 32, q, 15, 1, NAVY, 140, "middle"); d.arrow(f"M208 {y+27}H168"); d.add(P(f"M212 {y}H366L380 {y+14}V{y+54}H212z", PALE, NAVY, 1.3) + P(f"M366 {y}V{y+14}H380", s=NAVY, sw=1.3)); ls = d.lines(a, 14.5, 0, 148); d.text(222, y + 33 - (len(ls) - 1) * 9.5, a, 14.5, 0, INK, 148); y += 66
end(d, y + 12, "Which paper is missing from your own file?")

d = D("forty-five-days", "Forty-five days"); y = d.y + 40; X = lambda t: 36 + (t - 1) * 7.4
hline(d, 20, y, 388, NAVY, 2.2)
for t in (1, 14, 30, 45): d.add(C(X(t), y, 14, GOLD if t == 45 else WHITE, NAVY)); d.text(X(t), y + 5, str(t), 14, 1, NAVY, 30, "middle")
y += 48
for t, a, s in ((1, "Day 1", "Thank them. Confirm the date and the reference."), (14, "Day 14", "Ask, politely, how it is going."), (30, "Day 30", "Ask for a meeting."), (45, "Day 45", "Decide together: climb a rung, or wait?")): d.text(20, y, a, 15, 1, OCHRE, 70); y = d.text(92, y, s, 14.5, 0, INK, 290) + 9
end(d, y)

d = D("every-sentence-twice", "Two readers for every sentence"); y = d.y + 4
end(d, table(d, y, ("The sentence", "Him", "The crowd"), (("\u201cYou said that nurses would not be safe.\u201d", "yes", "yes"), ("\u201cRemember what I told you at the wedding.\u201d", "yes", "{r:no}"), ("\u201cThis man should be ashamed.\u201d", "{r:no}", "yes"), ("\u201cThe road is dark from the clinic to the junction.\u201d", "yes", "yes")), (20, 246, 304), 15), "The second leaves the public out. The third talks about him as if he had left the room.")

d = D("the-same-fact-washed", "The same fact, washed"); y = d.y + 6
for a, b, c in (("\u201cYou have refused to pay.\u201d", "\u201cThe stipends for March to June have not been paid.\u201d", "a guess about his reasons"), ("\u201cYou people never listen.\u201d", "\u201cOur letters of 2 May and 9 June have not been answered.\u201d", "an insult"), ("\u201cI demand!\u201d", "\u201cI ask.\u201d", "a raised voice")):
    y = d.text(20, y + 8, a, 15, 0, RED); y = d.text(40, y + 4, b, 15.5, 1, NAVY, 340); d.text(40, y + 2, f"Washed out: {c}.", 14, 0, MUTED); hline(d, 20, y + 16, 380, "#b8c0ca", .9); y += 34
end(d, y - 16)

d = D("how-each-one-moves", "Three letters, three shapes"); y = d.y + 6
for t, w, s, p in (("Zola, 1898", 300, "Pages of facts, then the blows.", "C80 -8 170 -12 215 -16C240 -20 250 -70 300 -74"), ("Sassoon, 1917", 80, "A few short paragraphs, and stop.", "C30 -42 50 -42 80 -42"), ("King, 1963", 350, "Patience, one great wave, patience.", "C40 -22 70 -12 110 -26C140 -36 150 -84 180 -84C210 -84 220 -36 250 -30C290 -22 320 -34 350 -38")):
    d.text(20, y + 4, t, 15.5, 1, NAVY, 150); b = y + 112; y0 = {"Zola, 1898": -6, "Sassoon, 1917": -40, "King, 1963": -14}[t]; toks = p.replace("C", " C ").split(); out = f"M20 {b+y0}"; i = 0; n = 0
    for k in toks:
        if k == "C": out += "C"; continue
        out += (f"{20+float(k):g} " if n % 2 == 0 else f"{b+float(k):g} "); n += 1
    d.add(P(out, s=ROYAL, sw=3)); hline(d, 20, b, 20 + w, NAVY, 1.4); d.text(20, b + 20, s, 14, 0, INK); y = b + 46
end(d, y - 14, "Along: the length. Up: how strongly it is felt.")

d = D("three-movements", "Diagnosis, conviction, commitment"); y = d.y
y = sheet(d, y, "\u201cOur phones wake before we do. {h1:We scroll through the lives of strangers and have no time for the person at the table.} / {h2:We believe attention is a gift,} and that we owe it first to God and then to those beside us. \u2026 / So {h3:we will keep one hour each evening without screens.}\u201d", 15)
end(d, notes(d, y + 6, "Diagnosis: what is wrong", "Conviction: what we believe", "Commitment: what we will do", size=14.5) - 6)

d = D("believe-and-will", "Every belief has a partner"); y = d.y + 14
d.text(98, y, "We believe\u2026", 15.5, 1, NAVY, 160, "middle"); d.text(302, y, "So we will\u2026", 15.5, 1, NAVY, 160, "middle"); y += 14
for a, b in (("a promise is part of the garment", "write the date on every receipt, and keep it"), ("spoiled cloth should be paid for", "replace what we ruin"), ("an apprentice is a learner", "teach each one a complete skill every month")):
    d.add(R(20, y, 156, 64, STEEL, 0, NAVY, 1.3) + R(224, y, 156, 64, GOLD, 0, NAVY, 1.3)); d.arrow(f"M178 {y+32}H221")
    for x, s in ((98, a), (302, b)): d.text(x, y + 37 - (len(d.lines(s, 14.5, 0, 140)) - 1) * 9.5, s, 14.5, 0, INK, 140, "middle")
    y += 76
end(d, y + 10, "Cover the right-hand side. Would you still trust the tailor?")

d = D("three-lists", "What is yours to promise?"); y = d.y + 4; c = y + 160
d.add(C(200, c, 156, WHITE, NAVY) + C(200, c + 22, 120, MIST, NAVY) + C(200, c + 44, 74, GOLD, NAVY))
d.text(200, y + 24, "We cannot", 14.5, 1, RED, 160, "middle"); d.text(200, y + 43, "set the fees", 14.5, 0, INK, 160, "middle")
d.text(200, c - 64, "We will press for", 14.5, 1, NAVY, 170, "middle"); d.text(200, c - 45, "later library hours", 14.5, 0, INK, 170, "middle")
d.text(200, c + 6, "We will", 15.5, 1, NAVY, 130, "middle")
for i, s in enumerate(("post the accounts", "swap old books", "log dry taps")): d.text(200, c + 32 + i * 21, s, 14, 0, INK, 132, "middle")
end(d, c + 180, "A student union president. What are the rings for your office?")

d = D("draft-by-draft", "In and out of the crowd"); y = d.y + 12; hi, lo = y + 40, y + 150
d.text(20, y + 6, "one or two people", 14, 1, NAVY, 200); d.text(20, lo + 42, "everybody", 14, 1, NAVY, 200); hline(d, 20, hi, 380, "#b8c0ca", 1); hline(d, 20, lo, 380, "#b8c0ca", 1)
pts = [(44, hi), (106, lo), (168, hi), (230, hi), (292, hi), (354, lo)]
d.add(P("M" + "L".join(f"{a} {b}" for a, b in pts), s=GOLD, sw=4))
for i, (a, b) in enumerate(pts): d.add(C(a, b, 13, WHITE, NAVY)); d.text(a, b + 5, str(i + 1), 15, 1, NAVY, 20, "middle")
y = lo + 74
for i, s in enumerate(("Draft: does it say what we agreed?", "Everyone: what is wrong, or missing?", "Second draft", "Somebody else checks each fact.", "A cautious friend looks for harm.", "Everyone: will we sign it?"), 1): d.text(20, y, str(i), 15, 1, OCHRE, 20); d.text(42, y, s, 14.5, 0, INK, 340); y += 25
end(d, y)

d = D("where-replies-go", "What came back?"); y = d.y + 4
end(d, table(d, y, ("They send", "You"), (("{b:Yes}", "Thank them in public. Write down the date."), ("{b:Half}", "Welcome it. Name the rest."), ("{b:A true correction}", "Correct your text, and say that you did."), ("{b:An insult}", "Go back to the matter: \u201cToday four hundred traders are waiting.\u201d"), ("{r:A threat}", "{r:Do not reply.} Keep it, tell people you trust, report it.")), (20, 140), 15))

d = D("what-was-asked-what-came", "What was asked, and what came"); y = d.y + 4
y = table(d, y, ("Asked", "By", "Done?"), (("Replace the planks", "8 September", "{b:4 September}"), ("Fit a handrail", "8 September", "{r:Not yet}"), ("A promise in writing", "", "Asked for")), (20, 186, 290), 15) + 6
d.text(20, y, "Gifts received: \u20a638,000", 15, 1, NAVY); w = 360 * 31.5 / 38; d.add(R(20, y + 10, w, 34, STEEL, 0, NAVY, 1.3) + R(20 + w, y + 10, 360 - w, 34, GOLD, 0, NAVY, 1.3)); d.text(32, y + 32, "Printing and transport: \u20a631,500", 14, 1, NAVY, 280); d.text(380, y + 64, "\u20a66,500 held for the rail", 14.5, 0, INK, 240, "end"); end(d, y + 92, "Next check: 15 February.")
