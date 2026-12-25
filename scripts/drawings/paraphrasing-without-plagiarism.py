"""Lesson pictures for Paraphrasing Without Plagiarism. Run: python3 scripts/drawings/paraphrasing-without-plagiarism.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("paraphrasing-without-plagiarism")

TICK = lambda x, y: P(f"M{x-8:g} {y:g}l6 7l12 -15", s=NAVY, sw=2.6)

d = D("three-students-one-source", "Three students, one source"); y = d.y + 8
d.text(262, y + 4, "own words", 13.5, 1, NAVY, 90, "middle"); d.text(342, y + 4, "credit", 13.5, 1, NAVY, 70, "middle"); y += 16
for n, s, a, b in (("A", "Copies the sentence", 0, 0), ("B", "Rewords it, and says nothing", 1, 0), ("C", "Rewords it: \u201cAccording to Okafor\u2026\u201d", 1, 1)):
    d.text(20, y + 26, n, 17, 1, NAVY); d.text(42, y + 25 if d and len(s) < 22 else y + 18, s, 14, 0, INK, 168)
    for x, k in ((222, a), (302, b)): d.add(R(x, y, 78, 44, (GOLD if a and b else STEEL) if k else WHITE, 0, NAVY, 1.1)); k and d.add(TICK(x + 39, y + 23))
    y += 50
end(d, y + 14, "B has worked harder than A, and is still in debt.")

d = D("how-many-words-are-theirs", "How many words are theirs?"); y = d.y + 6
for h, n, g in (("The source", 23, range(23)), ("Quotation", 17, range(5, 13)), ("Paraphrase", 33, ()), ("Summary", 8, ())):
    d.text(20, y + 6, h, 14.5, 1, NAVY, 200); d.text(380, y + 6, f"{n} words", 14, 0, INK, 120, "end"); y += 17
    for i in range(n): d.add(R(20 + i % 17 * 21.3, y + i // 17 * 21.3, 18, 18, GOLD if i in g else MIST, 0, NAVY, .9))
    y += (n - 1) // 17 * 21.3 + 42
end(d, y, "All of the last three need the report\u2019s name. Only the gold squares need quotation marks.")

d = D("what-needs-a-name", "What needs a name beside it?"); y = d.y
y = sheet(d, y, "{1:} Rice is a staple food in Nigeria, {b1:and it needs a great deal of water.} {h2:In one trial, yields rose by a fifth when canals were lined.} {i3:In my own village the canal is dry by January,} because nobody has the task of clearing it.".replace("{1:} ", ""), 15.5)
end(d, notes(d, y + 4, "Common knowledge. Any general book will tell you.", "A finding. Somebody measured it. Who? When? Where?", "The writer\u2019s own observation. She is the source."))

d = D("through-the-closed-book", "Through the closed book"); y = d.y
y = sheet(d, y, "Churches in rural communities often serve as more than places of worship; they are centres for education, health campaigns and the settlement of disputes, and their leaders are frequently consulted on matters far beyond religion.", 14, head="1  Read, and then shut the book") - 8
d.arrow(f"M200 {y-18:g}v24"); y += 10
d.add(R(70, y, 260, 82, GOLD, 0, NAVY, 1.6)); mark(d, y + 24, "rural ch: worship + schools, health, disputes / leaders asked abt many things", 84, 236, 14.5, 1.5); d.text(20, y - 4, "", 14); y += 82
d.arrow(f"M200 {y+2:g}v24"); y += 30
y = sheet(d, y, "In many villages, the church does far more than hold services. It may run a school, host health campaigns and help settle quarrels, and people turn to its pastor for advice on all kinds of matters {b:(Eze, 2021).}", 14, head="2  Write from the card, and credit")
end(d, y, "The source has 35 words. The card has 11. The other sentence is yours.")

d = D("the-same-skeleton", "Whose sentence is it?"); y = d.y
for h, s in (("The source", "The rapid growth of mobile money services in Nigeria has allowed many small traders who previously had no bank account to receive payments, save money and access small loans."), ("Patchwriting", "{h:The} fast {h:growth of mobile money services in Nigeria has} enabled {h:many small traders who} formerly {h:had no bank account to} get {h:payments, save money and} obtain {h:small loans.}"), ("Paraphrase", "{h:Many small traders} in Nigeria who never had a {h:bank account} can now be paid, put money aside and even borrow small sums, thanks to the swift spread of {h:mobile money} (Bello, 2022).")): y = sheet(d, y, s, 14.5, head=h) - 8
end(d, y + 8, "Five words changed out of twenty-nine. The writer has painted the source\u2019s house, and moved in.")

d = D("how-a-maybe-became-a-fact", "How a \u201cmay\u201d became a fact"); y = d.y + 6
for h, s, w, c in (("The study", "Early signs from two schools suggest that meals may help attendance.", 70, STEEL), ("A student", "Meals may help attendance.", 140, STEEL), ("A leaflet", "Meals help attendance.", 235, GOLD), ("A speech", "Meals raise attendance everywhere.", 360, RED)):
    d.text(20, y + 6, h, 14.5, 1, NAVY); y = d.text(20, y + 27, s, 14.5, 0, INK) - 8; d.add(R(20, y, w, 18, c, 0, NAVY, 1)); y += 44
end(d, y - 4, "The bar shows how much is being claimed. Nobody lied on purpose. Each one only tidied.")

d = D("where-the-source-stops", "Where does the source stop?"); y = d.y
y = sheet(d, y, "{i1:According to the 2021 survey} {i:by the Abeokuta Farmers\u2019 Cooperative, most members now receive market prices by text message.} {i2:The survey also notes} {i:that older farmers use the service less.} {h3:This gap suggests} {h:that the cooperative should offer training sessions for older members.}", 15.5)
end(d, notes(d, y + 4, "Says whose words are coming.", "Reminds us, in the second sentence, that it is still the survey speaking.", "The frontier. From here the writer answers for it."))

d = D("same-debt-three-coins", "One debt, paid three ways"); y = d.y
y = table(d, y + 4, ("Where", "What the credit looks like"), (("A thesis", "\u2026 even in the moment of decision {h:(Adewale, 2015, p. 62).} And a full entry at the end."), ("A sermon", "{h:One commentator points out} that he prayed before he spoke."), ("A bulletin", "{h:(Adapted from Adewale,} {h:Studies in Nehemiah.)}"), ("A post", "{h:From Adewale\u2019s book on Nehemiah.} Do read it.")), (20, 118), 15)
end(d, y + 4, "Ask one question of all four: if someone wanted to find Adewale, could he?")

d = D("what-the-score-hides", "What the score hides"); y = d.y + 8
d.text(20, y + 6, "Essay 1: 18% matches", 15, 1, NAVY); x = 20
for n, c in ((9, STEEL), (6, MIST), (3, WHITE)): d.add(R(x, y + 16, n * 19, 34, c, 0, NAVY, 1.1)); d.text(x + n * 9.5, y + 38, str(n), 14.5, 1, NAVY, 40, "middle"); x += n * 19
y = key(d, y + 74, (STEEL, "quotations, in quotation marks, with names"), (MIST, "the list of references"), (WHITE, "phrases such as \u201cin the last ten years\u201d")) + 16
d.text(20, y + 6, "Essay 2: 6% matches", 15, 1, NAVY); d.add(R(20, y + 16, 6 * 19, 34, RED, 0, NAVY, 1.1)); d.text(77, y + 38, "6", 14.5, 1, WHITE, 40, "middle")
y = key(d, y + 74, (RED, "one paragraph from a website, with no credit"))
end(d, y + 10, "Essay 1 is honest. Essay 2 is not. The numbers say the opposite.")
