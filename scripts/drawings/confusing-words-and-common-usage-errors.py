"""Lesson pictures for Confusing Words. Run: python3 scripts/drawings/confusing-words-and-common-usage-errors.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("confusing-words-and-common-usage-errors")

d = D("seven-the-checker-passed", "Seven that the checker passed"); y = d.y
y = sheet(d, y, "Parents {h1:who\u2019s} children are in JSS1 should note that {h2:there} going to the excursion on Friday. {h3:Its} compulsory to bring {h4:you\u2019re} own lunch, and the {h5:principle} has asked that we buy {h6:stationary} before {h7:than.}", 15.5, head="A school notice")
end(d, notes(d, y + 4, "whose", "they\u2019re", "It\u2019s", "your", "principal", "stationery", "then"), "Every wrong word is a real word. That is why no red line appears under it.")

d = D("where-they-part", "Where the pairs part"); y = d.y + 6
for a, b, m in (("CALVARY", "CAVALRY", "the cross / horsemen"), ("ACCEPT", "EXCEPT", "receive / leave out"), ("LOSE", "LOOSE", "fail to keep / not tight"), ("LATER", "LATTER", "afterwards / the second"), ("ADVICE", "ADVISE", "the thing / the act"), ("PRECEDE", "PROCEED", "go before / go on")):
    if len(a) < len(b): k = next(i for i in range(len(b)) if a[:i] + b[i] + a[i:] == b); a = a[:k] + " " + a[k:]
    for r, w in enumerate((a, b)): [(d.add(R(20 + i * 24, y + r * 27, 23, 25, GOLD if a[i] != b[i] else PALE, 0, NAVY, .9)), ch != " " and d.text(31.5 + i * 24, y + 18 + r * 27, ch, 15, 1, NAVY, 22, "middle")) for i, ch in enumerate(w)]
    p, q = m.split(" / "); d.text(204, y + 18, p, 14.5, 0, INK, 176); d.text(204, y + 45, q, 14.5, 0, INK, 176); y += 68
end(d, y + 4, "Copy the pairs that trouble you. Colour the gold letters yourself.")

d = D("sometime-and-some-time", "Fourteen days"); y = d.y + 8
for h, t, s in (("every day", range(14), "each one of them"), ("sometime", (8,), "one of them; we do not say which"), ("some time", (3, 4, 5, 6, 7), "a stretch of it")):
    d.text(20, y + 8, h, 16, 1, NAVY, 110); d.text(130, y + 8, s, 14, 0, MUTED, 250); [d.add(R(20 + i * 25.8, y + 18, 23, 30, GOLD if i in t else WHITE, 0, NAVY, 1)) for i in range(14)]
    if h == "sometime": d.text(20 + 8 * 25.8 + 11.5, y + 39, "?", 16, 1, NAVY, 20, "middle")
    y += 78
end(d, y + 2, "And \u201ceveryday\u201d, in one word, is not a time at all. It means ordinary: everyday shoes.")

d = D("lay-is-in-both", "Two verbs that share a word"); y = d.y + 6
for i, h in enumerate(("Today", "Yesterday", "I have\u2026")): d.text(128 + i * 90, y, h, 14, 1, NAVY, 80, "middle")
y += 14
for h, s, r in (("To rest", "nothing after it", ("I lie", "I lay", "lain")), ("To put down", "something after it", ("I lay it", "I laid it", "laid it"))):
    for i, w in enumerate(r): g = w in ("I lay", "I lay it"); d.add(R(86 + i * 90 if i else 86, y, 84, 56, GOLD if g else MIST, 0, NAVY, 1.4)); d.text(128 + i * 90, y + 35, w, 16.5, 1, NAVY, 80, "middle")
    d.text(20, y + 24, h, 14.5, 1, NAVY, 62) ; y += 62; d.text(86, y + 14, s, 14, 0, MUTED, 260); y += 34
end(d, y + 6, "Ask, \u201cLay what?\u201d If there is an answer, you are in the second row. (I lay down: no answer.)")

d = D("one-in-ten", "What \u201cdecimate\u201d means"); y = d.y + 8
for h, n, s in (("Long ago", 10, "One in ten was destroyed."), ("Usually now", 62, "A large part was destroyed."), ("Not this", 100, "Everything. Say \u201cdestroyed\u201d.")):
    [d.add(R(20 + i % 20 * 11, y + i // 20 * 11, 9.6, 9.6, (RED if (i * 37) % 100 < n else WHITE), 0, NAVY, .7)) for i in range(100)]; d.text(254, y + 16, h, 15, 1, NAVY, 130); d.text(254, y + 37, s, 14, 0, INK, 130); y += 84
end(d, y + 6, "The word comes from the Latin for \u201ctenth\u201d. Few readers know it now. Give the number instead.")

d = D("take-the-others-away", "Take the other person away"); y = d.y
for t, s in (("The pastor thanked {x:Ada and} me.", "\u201cThe pastor thanked I\u201d? No: me."), ("{x:Ada and} I led the meeting.", "\u201cMe led\u201d? No: I."), ("Please send it to {x:Mr Okoro or} me.", "\u201cSend it to myself\u201d? No: me.")): y = sheet(d, y, t, 17); d.text(20, y + 4, s, 14.5, 1, OCHRE, 360); y += 24
end(d, y + 4, "Put the other person back afterwards, and first. That is only good manners.")

d = D("what-the-ear-writes", "Ear and hand"); y = d.y + 4
end(d, table(d, y, ("The ear hears", "Write", "As in"), (("\u201ccould of\u201d", "could have", "We could have rung."), ("\u201cuse to\u201d", "used to", "We used to sing."), ("\u201csuppose to\u201d", "supposed to", "He was supposed to come."), ("\u201cpast\u201d", "passed", "She passed the exam."), ("\u201cled\u201d", "led, not lead", "He led us home.")), (20, 128, 226), 15), "Speech is not wrong to be quick. Writing has to put the letters back.")

d = D("seven-in-one-programme", "One programme, four fields"); y = d.y
y = sheet(d, y, "Special prayers at the {h1:alter} for all {h2:personal} of the clinic. {h3:Complementary} refreshments will be served. The Revd. will {h4:prophecy} and a lawyer from the church {h5:counsel} will speak on how bye-laws {h6:affect} members. Patients should not miss a {h7:doze.}", 15.5)
end(d, notes(d, y + 4, "altar (church)", "personnel (administration)", "Complimentary: free (business)", "prophesy: the verb (church)", "council: the body (law)", "affect: this one was right!", "dose (health)"))

d = D("which-step-caught-it", "Which step caught the errors?"); y = d.y + 6
for s, n, e in (("Spell-checker", 0, "nothing"), ("Reading aloud, slowly", 1, "\u201chere\u201d for \u201chear\u201d"), ("Searching for watch words", 2, "\u201cits\u201d for \u201cit\u2019s\u201d, twice"), ("Checking names", 1, "\u201cCavalry\u201d"), ("A second reader", 1, "\u201cRevelations\u201d")):
    d.text(20, y + 8, s, 15, 1, NAVY, 230)
    for i in range(n): d.add(R(20 + i * 62, y + 18, 58, 26, GOLD, 0, NAVY, 1.2))
    n or d.add(R(20, y + 18, 3, 26, RED, 0, RED, 1)); d.text(32 + n * 62, y + 36, e, 14, 0, INK, 340 - n * 62); y += 58
end(d, y + 8, "Five errors, five minutes, two hundred flyers. No single step would have caught them all.")
