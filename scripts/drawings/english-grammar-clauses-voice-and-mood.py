"""Lesson pictures for Clauses, Voice and Mood. Run: python3 scripts/drawings/english-grammar-clauses-voice-and-mood.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("english-grammar-clauses-voice-and-mood")

def row(d, y, ws, h=34):
    x = 20
    for s, c in ws: w = width(s, 15, 1) + 18; d.add(R(x, y, w, h, c, 0, NAVY, 1.1)); d.text(x + w / 2, y + h / 2 + 5, s, 15, 1, NAVY, 300, "middle"); x += w + 6
    return y + h

d = D("the-question-turns-round", "The question turns round"); y = d.y + 6
for a, b, s in ((("Where", MIST), ("is", GOLD), ("the bursar?", MIST)), (("where", MIST), ("the bursar", MIST), ("is.", GOLD)), "Tell me"), ((("When", MIST), ("does", GOLD), ("the bus", MIST), ("leave?", MIST)), (("when", MIST), ("the bus", MIST), ("leaves.", GOLD)), "I asked"):
    d.text(20, y + 6, "A question", 13.5, 0, MUTED); y = row(d, y + 14, a) + 24; d.text(20, y, s + "\u2026", 14.5, 1, OCHRE); y = row(d, y + 10, b) + 34
end(d, y - 6, "In the second, \u201cdoes\u201d has gone, and its -s has moved to \u201cleaves\u201d.")

d = D("what-each-joining-word-claims", "What each word claims"); y = d.y + 4
end(d, table(d, y, ("We write", "We claim"), (("{b:Because} it rained, we moved indoors.", "Rain was the reason."), ("{b:Although} it rained, we stayed outside.", "Rain did not stop us."), ("{b:If} it rains, we will move.", "We do not know yet."), ("{b:Unless} it rains, we will stay out.", "Only rain will move us."), ("We have hired a tent {b:in case} it rains.", "We are ready before we know.")), (20, 222), 14.5))

d = D("who-is-doing-it", "Who is doing it?"); y = d.y + 14
for n, c, note in (("the report was written.", RED, "A report cannot audit."), ("the accountant wrote it.", ROYAL, "She did the audit. All is well.")):
    d.add(R(20, y + 18, 164, 38, CREAM, 0, NAVY, 1.1)); d.text(102, y + 42, "Having finished the audit,", 13, 0, NAVY, 162, "middle"); d.add(R(196, y + 18, 184, 38, WHITE, 0, c, 1.6)); d.text(288, y + 42, n, 14, 1, c, 180, "middle")
    d.arrow(f"M102 {y+18:g}C130 {y-10:g} 220 {y-10:g} 248 {y+14:g}", c=c); d.text(20, y + 78, note, 14.5, 1, c); y += 108
end(d, y, "The opening words have no doer of their own. They seize the first noun after the comma.")

d = D("four-places-for-only", "Four places for \u201conly\u201d"); y = d.y + 6
for t, s in (("{h:Only} the pastor visited the patient on Sunday.", "Nobody else came."), ("The pastor {h:only} visited the patient on Sunday.", "He did nothing more than visit."), ("The pastor visited {h:only} the patient on Sunday.", "He saw nobody else."), ("The pastor visited the patient {h:only} on Sunday.", "He came on no other day.")): y = mark(d, y + 8, t, 20, 360, 15.5) - 4; y = d.text(20, y, s, 14.5, 1, OCHRE) + 12
end(d, y)

d = D("which-fact-stands-in-front", "Which fact stands in front?"); y = d.y + 6
for a, b, s in (("although the hall was small", "Everyone found a seat", "The reader remembers the seats."), ("although everyone found a seat", "The hall was small", "The reader remembers the hall.")):
    d.add(R(110, y, 270, 44, WHITE, 0, GREY, 1.1)); d.text(370, y + 19, a, 13.5, 0, MUTED, 250, "end"); d.add(R(20, y + 28, 300, 60, GOLD, 0, NAVY, 1.4)); d.text(34, y + 64, b, 18, 1, NAVY, 280); d.text(20, y + 110, s, 14.5, 0, INK); y += 142
end(d, y - 6)

d = D("where-one-sentence-ends", "Where does each one end?"); y = d.y
y = sheet(d, y, "The youth camp was a {h1:success, over} two hundred attended. {h2:Especially from the rural branches.} The speakers were {h3:excellent however} the food ran out on the second day. {h4:Which upset some campers.}", 15.5, head="Camp report")
end(d, notes(d, y + 4, "Splice: a comma is holding two sentences.", "Fragment: no verb. Who did what?", "\u201cHowever\u201d needs a semicolon or full stop before it.", "Fragment: \u201cwhich\u201d has lost the sentence it belongs to."), "Mend number 1 five ways: full stop; comma and \u201cfor\u201d; semicolon; semicolon and adverb; or \u201cbecause\u201d.")

d = D("be-carries-the-time", "\u201cBe\u201d carries the time"); y = d.y + 6
for t, b in (("every Friday", "is"), ("at this moment", "is being"), ("last year", "was"), ("already", "has been"), ("before the wedding", "had been"), ("next week", "will be"), ("it is a rule", "must be")):
    d.text(20, y + 22, "The hall", 14.5, 0, INK, 60); d.add(R(84, y, 80, 32, GOLD, 0, NAVY, 1.1)); d.text(124, y + 21, b, 14.5, 1, NAVY, 78, "middle"); d.text(174, y + 22, "painted", 14.5, 1, NAVY, 70); d.text(380, y + 22, t, 13.5, 0, MUTED, 140, "end"); y += 40
end(d, y + 14, "\u201cBeing\u201d: they are still at it. \u201cBeen\u201d: it is over.")

d = D("keep-it-or-change-it", "Keep it, or change it?"); y = d.y + 6
for h, rs, c in (("Keep: the reader does not need a name", (("The church was burgled.", "Nobody knows who."), ("Mrs Okoro was elected.", "It is about her."), ("The samples were dried.", "The method matters.")), MIST), ("Change: the reader has a right to know", (("The funds were misapplied.", "By whom?"), ("Errors were made in your account.", "By you?"), ("It has been decided to end your contract.", "Who decided?")), WHITE)):
    red = c == WHITE; d.text(20, y + 6, h, 14.5, 1, RED if red else NAVY); y += 18
    for a, b in rs: t = len(d.lines(a, 14.5, 0, 190)); H = 20 + t * 18; d.add(R(20, y, 360, H, c, 0, RED if red else NAVY, 1.1)); d.text(32, y + 24, a, 14.5, 0, INK, 190); d.text(370, y + 24, b, 14, 1, RED if red else NAVY, 150, "end"); y += H + 6
    y += 20
end(d, y - 14)

d = D("made-let-got-had", "Which verb needs \u201cto\u201d?"); y = d.y + 4
end(d, table(d, y, ("Verb", "Pattern", "How?"), (("{b:make}", "She made them rewrite it.", "by force"), ("{b:let}", "She let them leave.", "by permission"), ("{b:have}", "She had the clerk send it.", "by arrangement"), ("{b:get}", "She got the councillor {h:to visit.}", "by persuasion")), (20, 84, 274), 14.5), "Turn it round and \u201cto\u201d comes back: They were made to rewrite it.")

d = D("one-request-five-doors", "One request, five distances"); y = d.y + 4
for w, s, t in (("a brother", "Send me the report.", 60), ("a colleague", "Please send me the report.", 120), ("a lecturer", "Could you send me the report?", 180), ("an office", "I would be grateful if you could send me the report.", 250), ("a ministry", "I should be most grateful if you would kindly send me the report.", 330)):
    d.add(P(f"M20 {y+8:g}H{20+t:g}", s=GOLD, sw=5) + C(20 + t, y + 8, 6, WHITE, NAVY)); d.text(20, y + 32, "to " + w, 13.5, 1, OCHRE); y = d.text(20, y + 52, s, 15, 0, INK, 360) + 12
end(d, y, "The gold line is the distance between you and the reader.")

d = D("is-or-be", "What is, and what is asked for"); y = d.y + 4
end(d, table(d, y, ("What is so", "What we ask"), (("He {b:signs} the cheque.", "We ask that he {h:sign} the cheque."), ("The fee {b:is} reduced.", "They propose that the fee {h:be} reduced."), ("She {b:rests} on Fridays.", "The doctor insists that she {h:rest.}"), ("The hall {b:is not} locked.", "We ask that the hall {h:not be} locked."), ("God {b:saves} his people.", "God {h:save} our school.")), (20, 190), 15), "No -s on the right. It has not happened yet.")

d = D("one-step-back", "One step back"); y = d.y + 14
for i, (h, s) in enumerate((("Real, now", "I have a car."), ("Not real, now", "I wish I had a car."), ("Not real, then", "I wish I had had a car last year."))):
    x = 20 + (2 - i) * 46; d.add(R(x, y, 380 - x, 62, (GOLD, CREAM, WHITE)[i], 0, NAVY, 1.3)); d.text(x + 12, y + 24, h, 14, 1, NAVY, 240); d.text(x + 12, y + 46, s, 15, 0, INK, 340 - (2 - i) * 46); y += 62
    if i < 2: d.arrow(f"M{x-8:g} {y-24:g}V{y+6:g}H{x-24:g}V{y+20:g}")
end(d, y + 24, "The verb goes back in time. The meaning does not. The second wish is about today.")

d = D("a-scale-of-sureness", "Is someone in the office?"); y = d.y + 6
for m, w, e in (("is", 300, "I can see her."), ("must be", 250, "The light is on, and the key is in the door."), ("should be", 190, "She starts at eight. It is nine."), ("may be", 130, "She comes on some days, not all."), ("might be", 80, "It is a holiday, but she works hard."), ("can\u2019t be", 0, "She is standing beside me.")):
    d.text(20, y + 16, m, 15, 1, RED if not w else NAVY, 90); w and d.add(R(104, y, w * .92, 22, STEEL, 0, NAVY, 1)); w or d.add(P(f"M108 {y+4:g}l14 14M122 {y+4:g}l-14 14", s=RED, sw=2.4)); d.text(104, y + 40, e, 13.5, 0, INK, 280); y += 58
end(d, y + 4, "The opposite of \u201cmust be\u201d is not \u201cmustn\u2019t be\u201d.")

d = D("five-doors", "Five words at one door"); y = d.y + 4
end(d, table(d, y, ("Word", "The rule", "If you do not?"), (("{b:must}", "Visitors must sign in.", "You may not enter."), ("{r:must not}", "You must not smoke here.", "Good. That is the rule."), ("{b:may}", "You may bring a guest.", "Nothing. It is your choice."), ("{b:need not}", "You need not move the chairs.", "Nothing. We will do it."), ("{b:should}", "You should come early.", "You may have to stand.")), (20, 106, 252), 14.5), "Test every rule with the third column.")

d = D("data-reading-advice", "Three kinds of sentence"); y = d.y
y = sheet(d, y, "Attendance fell from 80 in January to 52 in March. / {h:The new time may have caused this,} since most of those who left work until six. / {i:Move the class back to half past six,} and count again in June.", 15.5, head="Findings")
end(d, key(d, y, (WHITE, "data: a plain verb (fell, work)"), (CREAM, "interpretation: a hedge (may have)"), (ROYAL, "advice: a clear order (move, count)")), "(Invented figures.)")
