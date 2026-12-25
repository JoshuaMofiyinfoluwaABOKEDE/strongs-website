"""Lesson pictures for Advanced English Usage and Style. Run: python3 scripts/drawings/advanced-english-usage-and-style.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("advanced-english-usage-and-style")

d = D("which-box", "Which box is it in?"); y = d.y + 6
for q, b, a, f in (("Is it wrong in every standard English?", "ERROR", "Correct it.", RED), ("Is it right in one country, not in another?", "VARIETY", "Choose; keep to it.", STEEL), ("Do the good guides disagree?", "DISPUTED", "Think of the reader.", MIST), ("Do the good guides say the rule is false?", "MYTH", "Leave it alone.", GOLD)):
    d.text(20, y + 24, q, 15, 1, NAVY, 158); d.arrow(f"M184 {y+34}H214"); d.add(R(222, y, 158, 68, f, 0, NAVY, 1.4)); d.text(232, y + 27, b, 15, 1, WHITE if f == RED else NAVY, 140); d.text(232, y + 48, a, 14, 0, WHITE if f == RED else INK, 146)
    if b != "MYTH": d.arrow(f"M40 {y+72}V{y+88}"); d.text(52, y + 85, "no", 13.5, 0, MUTED, 40)
    y += 92
end(d, y + 6, "He was / it don\u2019t \u00b7 programme / program \u00b7 data is / data are \u00b7 a preposition at the end.")

d = D("and-in-genesis", "How Genesis 1 begins its sentences"); y = d.y + 6
for i in range(31): a, b = 20 + (i % 8) * 45.5, y + i // 8 * 46; n = i + 1; d.add(R(a, b, 40, 40, WHITE if n in (1, 27) else GOLD, 0, NAVY, 1.3)); d.text(a + 20, b + 26, str(n), 15, 1, NAVY, 40, "middle")
y += 204; key(d, y, (GOLD, "begins with \u201cAnd\u201d: 29 verses"), (WHITE, "does not: 2 verses")); end(d, y + 58, "King James Version. Verse 1 opens \u201cIn the beginning\u201d, and verse 27 opens \u201cSo God created man\u201d.")

d = D("words-that-moved", "The word stayed; the meaning moved"); y = d.y + 4
end(d, table(d, y, ("The word", "In 1611", "Look it up"), (("meat", "food of any kind", "Genesis 1:29"), ("prevent", "go before", "1 Thessalonians 4:15"), ("suffer", "allow", "Mark 10:14"), ("conversation", "way of life", "Philippians 1:27"), ("let", "hinder (as well as allow)", "Romans 1:13")), (20, 134, 248), 15), "Quote the old words exactly. Explain them. Do not write in them.")

d = D("the-chain", "Handing on the new thing"); y = d.y + 6
S4 = (("The council approved", "a new market."), ("The market will have", "400 stalls."), ("Each stall will be allocated by", "ballot."), ("The ballot will take place", "in June."))
for i, (a, b) in enumerate(S4):
    d.add(R(20, y, 222, 44, WHITE, 0, NAVY, 1.3)); d.text(32, y + 28, a, 14.5, 0, INK, 206); d.add(R(242, y, 138, 44, GOLD, 0, NAVY, 1.3)); d.text(311, y + 28, b, 15, 1, NAVY, 130, "middle")
    if i < 3: d.arrow(f"M311 {y+46}V{y+58}H60V{y+72}")
    y += 76
d.text(20, y + 4, "given: the reader has it", 14, 0, MUTED, 200); d.text(380, y + 4, "new: at the end", 14, 1, OCHRE, 160, "end"); end(d, y + 34, "Read the gold words alone. They tell the whole story.")

d = D("words-before-the-verb", "Words to carry before the verb"); y = d.y + 6
for s, n, c in (("\u201cThe decision of the federal government to increase\u2026 foreign exchange has been criticised.\u201d", 23, RED), ("\u201cThe federal government has been criticised for\u2026\u201d", 3, STEEL), ("\u201cCritics have attacked\u2026\u201d", 1, GOLD)):
    q = d.text(20, y + 6, s, 14.5, 0, INK, 356); q = (q if isinstance(q, (int, float)) else y + 26) - 6
    [d.add(R(20 + i * 14, q, 11, 24, c, 0, NAVY, 1)) for i in range(n)]; d.text(26 + n * 14, q + 18, str(n), 16, 1, NAVY, 40); y = q + 52
end(d, y + 4, "Each mark is a word that you hold in your head, waiting to learn what happened.")

d = D("moving-the-light", "Moving the light"); y = d.y + 2
d.text(20, y + 4, "The fact: the treasurer found the error in May.", 15, 1, NAVY, 360); y += 22
y = sheet(d, y, "It was {h1:the treasurer} who found the error in May. / It was {h2:the error} that the treasurer found in May. / It was {h3:in May} that the treasurer found the error. / What the treasurer found in May was {h4:the error.}".replace(" / ", " \u00b7 "), 15.5)
end(d, notes(d, y + 4, "You thought it was the auditor.", "You thought it was something else, a theft perhaps.", "You thought it was June.", "The same light as 2, but kept back until the end."))

d = D("verbs-inside-nouns", "Verbs asleep in nouns"); y = d.y
y = sheet(d, y, "The {h1:implementation} of the {h2:recommendations} of the committee will be subject to the {h3:availability} of funds, and a {h4:determination} on the {h5:prioritisation} of projects will be made by the board.", 15.5)
end(d, notes(d, y + 4, "carry out", "recommend", "are available", "decide", "come first"), "\u201cThe board will decide which projects come first, and will carry out what the committee recommends if funds are available.\u201d")

d = D("nine-words-of-waiting", "Nine words of waiting"); y = d.y + 6
for i, s in enumerate(("federal", "government", "secondary", "school", "teacher", "recruitment", "exercise", "guidelines", "review", "committee")): x = 20 + i * 28; b = y + (9 - i) * 30; w = 380 - x if i == 9 else 26; d.add(R(x, b, 108, 28, GOLD if i == 9 else MIST, 0, NAVY, 1.1)); d.text(x + 54, b + 19, s, 14.5, i == 9, NAVY, 108, "middle")
end(d, y + 326, "Start at the bottom. Now begin with the last word: \u201cthe committee that reviews the guidelines for\u2026\u201d")

d = D("one-door-four-voices", "One locked door, four voices"); y = d.y + 4
end(d, table(d, y, ("Register", "The words"), (("Formal: a notice", "This entrance is closed until 4 p.m. Please use the gate on Hospital Road."), ("Consultative: to a colleague", "The front door is locked until four. Could you come round by Hospital Road?"), ("Casual: to a friend", "Front\u2019s locked. Come round the back!"), ("Inflated: to nobody", "Esteemed visitors are humbly intimated of the non-availability of this ingress.")), (20, 142), 15), "Only one of the four leaves the visitor standing at the door.")

d = D("five-places-to-decide", "Five places to decide"); y = d.y
y = sheet(d, y, "{h1:Pastor} Obi thanked every {h1:pastor} in the area. The {h2:program} began at nine, and the full {h2:programme} is printed overleaf. {h3:N2000} was given for fuel and {h3:\u20a62,000} for water. {h4:The Holy spirit} was at work. {h5:3} choirs sang, and {h5:twelve} people were baptised.", 15.5, head="From a church magazine")
end(d, notes(d, y + 4, "Capital before a name only", "programme (British)", "\u20a6, with a comma: \u20a62,000", "Holy Spirit, both capitals", "One to nine in words; 10 and above in figures"))

d = D("change-query-leave", "Change, query or leave?"); y = d.y
y = sheet(d, y, "I was born in 1981, and I joined the {h1:childrens} choir in 1987, {h2:when I was nine.} My grandmother was {h3:never wrong. She was never wrong.} On the night I {h4:recieved} my first robe, {h5:NEPA took light,} and we sang to {h6:the bishop} in the dark.", 15.5, head="From a memoir")
end(d, notes(d, y + 4, "Change: children\u2019s", "Query: nine, or six?", "Leave: it is her song", "Change: received", "Leave; for readers abroad, query a gloss", "Query: would he like to name him?"))

d = D("five-parts-of-a-note", "A usage note, in five parts"); y = d.y
y = sheet(d, y, "{h1:\u201cSend-forth\u201d, page 3.} {h2:Keep it, or write \u201cfarewell\u201d?} {h3:It is everyday Nigerian English, but many readers abroad will not know it.} {h4:Kept, with \u201ca farewell party\u201d added once.} {h5:Half of our copies go to members overseas, and they should be able to come to the party too.}", 15.5)
end(d, notes(d, y + 4, "The issue", "The options", "The evidence", "The decision", "The reason: it names a reader"))
