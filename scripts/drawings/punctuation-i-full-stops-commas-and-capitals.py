"""Lesson pictures for Punctuation Essentials. Run: python3 scripts/drawings/punctuation-i-full-stops-commas-and-capitals.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("punctuation-i-full-stops-commas-and-capitals")

d = D("who-may-vote", "Who may vote on Sunday?"); y = d.y
for s, n in (("The {h:members,} who have paid their {h:dues,} will vote on Sunday.", 40), ("The members who have paid their dues will vote on Sunday.", 26)):
    y = mark(d, y + 8, s, 20, 360, 16, 1.45) - 6
    for i in range(40): d.add(R(20 + i % 20 * 18.1, y + i // 20 * 18.1, 15, 15, GOLD if i < n else WHITE, 0, NAVY, .9))
    y = d.text(20, y + 58, f"{n} votes", 14.5, 1, OCHRE) + 14
end(d, y, "Forty members, of whom twenty-six have paid. With two commas, the clause is only a compliment, paid to all of them.")

d = D("one-breath-or-five", "How long before she may rest?"); y = d.y + 6
A = "thank you for your letter of 3rd march, we are pleased to inform you that your application was successful, please report to Dr. Ade at 8:30am on monday, bring your documents e.g. certificates, ID card etc.."
B = ("Thank you for your letter of 3 March.", "We are pleased to inform you that your application was successful.", "Please report to Dr Ade at 8.30am on Monday.", "Bring your documents, such as your certificates and ID card.")
d.text(20, y + 6, "The first letter", 15, 1, NAVY); n = len(A.split()); d.add(R(20, y + 16, n * 9, 26, RED, 0, NAVY, 1)); d.text(28 + n * 9 if n < 36 else 312, y + 35, str(n), 15, 1, NAVY if n < 36 else WHITE, 50); y += 78
d.text(20, y, "The second letter", 15, 1, NAVY); y += 12
for s in B: n = len(s.split()); d.add(R(20, y, n * 9, 24, GOLD, 0, NAVY, 1)); d.text(28 + n * 9, y + 17.5, str(n), 15, 1, NAVY, 50); y += 32
end(d, y + 14, "Words between one full stop and the next. A full stop is a chair. Give her four.")

d = D("three-marks-three-voices", "Three marks, three voices"); y = d.y + 22
for m, w, s in ((".", "A clerk, telling you.", "It is a fact. He has said it forty times today."), ("?", "You, hoping that you heard wrongly.", "The words are a statement. The voice goes up."), ("!", "You, one second later.", "Now you have looked at the empty road.")):
    x = 20 + width("The bus has gone", 21, 1); d.text(20, y, "The bus has gone", 21, 1, NAVY); d.add(R(x + 1, y - 21, 17, 28, GOLD)); d.text(x + 9, y, m, 21, 1, NAVY, 20, "middle"); d.text(20, y + 28, w, 14.5, 1, OCHRE); d.text(20, y + 48, s, 14, 0, INK); hline(d, 20, y + 62, 380, "#b8c0ca", .9); y += 98
end(d, y - 26, "Three exclamation marks would not empty the road any further.")

d = D("two-people-or-four", "How many people were thanked?"); y = d.y
for s, n, q in (("I thanked my parents, Pastor Ade and Mrs Ade.", 2, "Two? The parents may be the Ades."), ("I thanked my parents, Pastor {h:Ade,} and Mrs Ade.", 4, "Four. Nobody can doubt it.")):
    y = mark(d, y + 8, s, 20, 360, 16, 1.45) + 48
    for i in range(n): bust(d, 48 + i * 62, y, (ROYAL, DEEP, "#5b4a2a", "#3f5a4a")[i])
    y = d.text(20, y + 24, q, 14.5, 1, OCHRE if n == 4 else RED) + 14
end(d, y, "Or move the words: \u201cI thanked Pastor Ade, Mrs Ade and my parents.\u201d")

d = D("cover-the-and", "Cover up to the \u201cand\u201d"); y = d.y + 10
for s, ok, t in (("they left the hall.", 1, "It stands. Put the comma: \u201cThe students finished the test, and they left the hall.\u201d"), ("left the hall.", 0, "Who did? It cannot stand. No comma: \u201cThe students finished the test and left the hall.\u201d")):
    d.add(R(20, y, 176, 40, GREY, 0, NAVY, 1.1)); d.text(108, y + 25, "covered", 13.5, 0, WHITE, 160, "middle"); d.add(R(200, y, 180, 40, GOLD if ok else WHITE, 0, NAVY, 1.4)); d.text(210, y + 26, s, 16, 1, NAVY, 168); y = d.text(20, y + 64, t, 14.5, 0, INK) + 18
end(d, y - 4, "A new clause brings its own subject. Look for the \u201cthey\u201d.")

d = D("where-the-sentence-really-begins", "Where does it really begin?"); y = d.y
y = mark(d, y + 8, "{r:After eating the children} \u2026", 20, 360, 17) - 4; y = d.text(20, y, "Stop! Who has eaten whom?", 14, 0, RED) + 16
for a, b, r in (("After eating,", "the children went to bed.", "a short phrase that could be misread"), ("Tired from the journey,", "the guests slept early.", "a participle phrase"), ("Unfortunately,", "the bus broke down.", "one word, about the whole sentence"), ("If you cannot come,", "please send a note.", "a dependent clause")):
    y = mark(d, y + 8, f"{{h:{a}}} {{b:{b}}}", 20, 360, 16, 1.4) - 2; y = d.text(20, y, r, 13.5, 0, MUTED) + 12
end(d, y, "Gold: the scene is being set. Bold: the sentence itself.")

d = D("lift-it-out", "Can you lift it out?"); y = d.y + 8
for up, a, b, c, t, col in (("who lives in Jos", "My uncle", "is a pharmacist.", GOLD, "It closes up, and it is still true. Extra: use two commas.", OCHRE), ("who arrive late", "Students", "will not be admitted.", WHITE, "Now nobody may come in! Essential: use no commas.", RED)):
    w = width(up, 15.5, 1) + 20; wa = width(a, 17, 1); xa = 20; x = xa + wa + 8
    d.add(R(x, y, w, 32, c, 0, NAVY if c == GOLD else RED, 1.4)); d.text(x + 10, y + 21, up, 15.5, 1, NAVY if c == GOLD else RED, w); d.arrow(f"M{x+w/2:g} {y+62:g}v-26"); y += 84
    d.text(xa, y, a, 17, 1, NAVY); d.text(x + 4, y, b, 17, 0, INK, 380 - x); hline(d, 20, y + 9, 380, NAVY, 1); y = d.text(20, y + 34, t, 14.5, 1, col) + 24
end(d, y - 10, "The two commas are a pair of handles.")

d = D("an-invitation-marked", "Conventions, not breaths"); y = d.y
y = sheet(d, y, "Dear Mrs {h1:Bello,} / The choir invites you to its concert on {h2:Saturday 14 March 2026} at the Civic Hall, {h3:Offa, Kwara State, at} {h4:2.30pm.} Last year {h5:1,200 people} came, and we raised {h5:\u20a6250,000} for the clinic. / Yours {h6:sincerely,} / Ruth Ojo", 15.5)
end(d, notes(d, y + 2, "A comma after the greeting \u2026", "None inside a British date.", "One on each side of the state.", "A full stop between hours and minutes.", "A comma for thousands. None in the year.", "\u2026 and, to match, a comma after the close."))

d = D("thirty-one-commas", "Thirty-one commas on a page"); y = d.y + 8; x = 20
rows = ((8, STEEL, "in lists"), (6, MIST, "after introductions"), (6, CREAM, "around extra information"), (5, GOLD, "between joined clauses"), (1, DEEP, "for a name: \u201cThank you, sir\u201d"), (5, RED, "for no reason that she could name"))
for n, c, s in rows: b = n * 360 / 31; d.add(R(x, y, b, 46, c, 0, NAVY, 1.1)); x += b
y += 74
for n, c, s in rows: d.add(R(20, y - 13, 16, 16, c, 0, NAVY, 1)); d.text(62, y, str(n), 15, 1, RED if c == RED else NAVY, 30, "end"); d.text(74, y, s, 14.5, 1 if c == RED else 0, RED if c == RED else INK, 306); y += 27
end(d, y + 10, "She took the five red ones out. Nobody could tell where they had been.")

d = D("a-river-or-the-benue", "Any one, or the one?"); y = d.y
y = table(d, y + 4, ("Any one of a kind", "The one with a name"), (("a river", "the {h:River Benue}"), ("a month", "{h:June}"), ("a language", "{h:Igbo, English}"), ("a festival", "{h:Easter}"), ("a school", "{h:Unity Model School}"), ("a book", "the {h:Book of Ruth}")), (20, 190), 16)
y = d.text(20, y + 4, "the Rainy Season", 16, 1, RED, 360, "start", 1); end(d, y + 6, "Nobody gave the rains a name. They come every year without one.")

d = D("pastor-or-pastor", "One man, four sentences"); y = d.y + 20
for a, g, b, r in (("", "P", "astor Musa spoke first.", "part of his name"), ("Musa, the ", "p", "astor, spoke first.", "his work"), ("Thank you, ", "P", "astor.", "standing in for his name"), ("Her son wants to be a ", "p", "astor.", "any one of many")):
    x = 20; z = 17; wa = width(a, z); d.text(x, y, a, z, 0, INK) if a.strip() else None; x += wa; wg = width(g, z, 1); d.add(R(x - 2, y - z * .95, wg + 4, z * 1.35, GOLD if g == "P" else STEEL)); d.text(x, y, g, z, 1, NAVY); d.text(x + wg + 1.5, y, b, z, 0, INK, 380); d.text(20, y + 23, r, 14, 0, OCHRE if g == "P" else MUTED); hline(d, 20, y + 36, 380, "#b8c0ca", .9); y += 68
end(d, y - 14, "The capital belongs to the name. It is not a salute.")

d = D("six-passes-one-notice", "Six passes, nineteen faults"); y = d.y + 6
y = bars(d, y, (("1  Ends of sentences", 1), ("2  Run-ons and splices", 1), ("3  Commas that are needed", 1), ("4  Commas that are not", 5), ("5  Capitals", 10, GOLD), ("6  One style throughout", 1)), 10, w=300)
end(d, y, "The notice had 46 words. The loudest fault was the capitals, and it hid the others.")
