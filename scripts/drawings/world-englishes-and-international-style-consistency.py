"""Lesson pictures for World Englishes. Run: python3 scripts/drawings/world-englishes-and-international-style-consistency.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("world-englishes-and-international-style-consistency")

d = D("three-circles", "Whose English is it?"); y = d.y + 174
d.add(C(200, y, 170, MIST, NAVY), C(200, y + 34, 128, GOLD, NAVY), C(200, y + 72, 74, STEEL, NAVY))
for t, s, b in ((-128, "A foreign language", 1), (-107, "China, Brazil, Japan, Germany", 0), (-56, "One of several", 1), (-34, "Nigeria, Ghana, India,", 0), (-15, "Kenya, Singapore", 0), (40, "The first", 1), (64, "United Kingdom,", 0), (82, "United States,", 0), (100, "Australia", 0)): d.text(200, y + t, s, 14.5 if b else 14, b, NAVY, 250, "middle")
end(d, y + 200, "After Braj Kachru. The circles are not a ladder. A reader in any of them may be the one who opens your letter.")

d = D("one-story-two-suits", "One story, two suits"); y = d.y
y = sheet(d, y, "I {h:organised} a {h:programme} for 200 young people {h:at the weekend,} and {h:travelled} to three villages to learn about their {h:favourite} crops.", 17, head="For Leeds")
y = sheet(d, y, "I {h:organized} a {h:program} for 200 young people {h:on the weekend,} and {h:traveled} to three villages to learn about their {h:favorite} crops.", 17, head="For Texas")
end(d, y, "Five changes in twenty-two words. The villages, the crops and the young people have not noticed.")

d = D("feature-error-or-mismatch", "Feature, error or mismatch?"); y = d.y + 6
d.add(R(60, y, 280, 50, CREAM, 0, NAVY, 1.2)); d.text(200, y + 21, "Do careful writers there use it regularly?", 14.5, 1, NAVY, 260, "middle")
d.arrow(f"M120 {y+52}V{y+92}"); d.arrow(f"M280 {y+52}V{y+92}"); d.text(110, y + 76, "no", 14, 1, RED, 40, "end"); d.text(290, y + 76, "yes", 14, 1, ROYAL)
d.add(R(20, y + 96, 150, 78, RED, 0, NAVY, 1.2)); d.text(95, y + 124, "Error", 16, 1, WHITE, 130, "middle"); d.text(95, y + 150, "Put it right.", 14, 0, WHITE, 140, "middle")
d.add(R(196, y + 96, 184, 50, CREAM, 0, NAVY, 1.2)); d.text(288, y + 117, "Will this reader understand it?", 14.5, 1, NAVY, 170, "middle"); y += 148
d.arrow(f"M236 {y}V{y+40}"); d.arrow(f"M340 {y}V{y+40}"); d.text(228, y + 24, "no", 14, 1, RED, 40, "end"); d.text(350, y + 24, "yes", 14, 1, ROYAL)
d.add(R(164, y + 44, 110, 78, GOLD, 0, NAVY, 1.2), R(280, y + 44, 100, 78, STEEL, 0, NAVY, 1.2)); d.text(219, y + 72, "Mismatch", 15, 1, NAVY, 108, "middle"); d.text(219, y + 98, "Gloss it.", 14, 0, NAVY, 100, "middle"); d.text(330, y + 72, "Feature", 15, 1, NAVY, 96, "middle"); d.text(330, y + 98, "Leave it.", 14, 0, NAVY, 96, "middle")
end(d, y + 150, "Only one of the three is a mistake. Many red pens have never asked the second question.")

d = D("table-the-motion", "\u201cLet us table it\u201d"); y = d.y + 6
d.add(R(110, y, 180, 46, CREAM, 0, NAVY, 1.3)); d.text(200, y + 29, "\u201cLet us table it.\u201d", 16, 1, NAVY, 170, "middle"); d.arrow(f"M150 {y+48}L104 {y+84}"); d.arrow(f"M250 {y+48}L296 {y+84}"); y += 90
for x, h, a, b, c in ((20, "London, Lagos", "Put it on the table.", "NOW", GOLD), (206, "New York", "Put it aside.", "LATER", STEEL)): d.add(R(x, y, 174, 116, c, 0, NAVY, 1.2)); d.text(x + 87, y + 28, h, 14.5, 1, NAVY, 166, "middle"); d.text(x + 87, y + 54, a, 14, 0, NAVY, 166, "middle"); d.text(x + 87, y + 94, b, 22, 1, NAVY, 166, "middle")
end(d, y + 144, "Both of them have understood every word. In the minutes, write \u201cdiscuss it today\u201d or \u201cleave it until June\u201d.")

d = D("the-shared-road", "The road in the middle"); y = d.y
rows = (("at the weekend", "on Saturday", "on the weekend"), ("the team are ready", "the players are ready", "the team is ready"), ("I\u2019ve just eaten", "I ate at noon", "I just ate"), ("5 June 2026", "5 June 2026", "June 5, 2026"))
for x, s in ((20, "British"), (142, "Anybody\u2019s"), (264, "American")): d.text(x + 58, y + 14, s, 14.5, 1, NAVY, 116, "middle")
y += 26
for r in rows:
    for i, s in enumerate(r): x = 20 + i * 122; d.add(R(x, y, 116, 52, GOLD if i == 1 else MIST, 0, NAVY, 1.1)); d.text(x + 58, y + (32 if width(s, 14, i == 1) < 104 else 22), s, 14, i == 1, NAVY, 104, "middle")
    y += 58
end(d, y + 16, "Writing for one country, use its column. Writing for everybody, look for the gold one. It is nearly always there.")

d = D("a-month-apart", "One date, two days"); y = d.y + 8
d.add(R(110, y, 180, 50, CREAM, 0, NAVY, 1.3)); d.text(200, y + 33, "05/06/2026", 20, 1, NAVY, 170, "middle"); y += 110
X = lambda n: 30 + n * 340 / 365
hline(d, 30, y, 370, NAVY, 2)
for i, s in enumerate("JFMAMJJASOND"): d.add(R(30 + i * 340 / 12 - .7, y - 6, 1.4, 12, NAVY, 0)); d.text(44 + i * 340 / 12, y + 24, s, 13, 0, MUTED, 20, "middle")
for n, x, s, t, c in ((126, 92, "May 6", "in New York", STEEL), (156, 262, "5 June", "in Lagos", GOLD)):
    d.arrow(f"M{x} {y-58}L{X(n):g} {y-12}"); d.add(C(X(n), y, 8, c, NAVY)); d.add(R(x - 60, y + 46, 120, 54, c, 0, NAVY, 1.1)); d.text(x, y + 69, s, 16, 1, NAVY, 110, "middle"); d.text(x, y + 90, t, 14, 0, NAVY, 110, "middle"); d.add(P(f"M{X(n):g} {y+10}L{x} {y+44}", s=GREY, sw=1.2))
end(d, y + 128, "They are thirty days apart. The visa had been good for either of them, and not for both.")

d = D("who-has-the-last-word", "Who has the last word?"); y = d.y + 6
for i, (h, s) in enumerate((("The one who will publish it", "a journal, a funder, a newspaper"), ("Your own organisation", "if it has a house style"), ("Your main readers", "what do they expect?"), ("You", "choose one, and keep to it"))):
    x = 20 + i * 16; d.add(R(x, y, 380 - x - (3 - i) * 0, 56, GOLD if i == 0 else STEEL if i == 1 else MIST, 0, NAVY, 1.2)); d.text(x + 14, y + 36, str(i + 1), 20, 1, NAVY); d.text(x + 42, y + 24, h, 15, 1, NAVY, 330 - x); d.text(x + 42, y + 45, s, 14, 0, NAVY, 330 - x); y += 62
end(d, y + 14, "Go down only if the one above has nothing to say. Most quarrels about commas begin at number 4.")

d = D("five-decisions-in-one-pass", "Five decisions, one pass"); y = d.y
y = sheet(d, y, "The {h1:Organisation} reached 1,200 beneficiaries in 2025. Our {h:organization\u2019s} {h2:clients} received {h3:follow up} visits. {h4:Five hundred and twenty} recipients attended the Follow-up Clinic on {h5:03/04/25.}", 17)
y = notes(d, y, "One spelling, and a small o", "One name: beneficiaries", "One hyphen: follow-up", "Figures from 10 upwards: 520", "The month as a word: 3 April 2025")
end(d, y, "Nobody had made a mistake. Three people had each been right in a different way.")

d = D("what-the-search-found", "What the search found"); y = d.y + 6
y = bars(d, y, (("\u201cour\u201d for \u201cor\u201d: colour, labour", 31, GOLD), ("\u201cise\u201d for \u201cize\u201d", 22), ("two names for one thing", 14), ("\u201cDr\u201d for \u201cDr.\u201d", 9), ("dates with a slash", 3), ("\u201ctable\u201d, meaning \u201cdiscuss\u201d", 1, RED)), 31, w=270)
end(d, y, "British to American, twenty pages. The shortest bar took the longest to find, and it is the only one that would have cost money.")

d = D("what-the-machine-heard", "What the dictionary said"); y = d.y
y = table(d, y, ("He wrote", "She looked it up", "He meant"), (("Hit the road", "Strike the street", "Set out"), ("Chop something", "Cut a thing", "Eat"), ("Shine your eyes", "Polish them", "Be careful"), ("The go-slow is crazy", "The slowness is mad", "Traffic is heavy"), ("Holler", "Shout", "Ring us")), (20, 140, 268), 14.5)
end(d, y, "She knew every word in it. She cut nothing, polished nothing, and waited politely in the street.")

d = D("which-is-the-family-name", "Which is the family name?"); y = d.y + 6
for a, b, g, c, s in (("Grace", "Adeyemi", 1, "Nigeria", "Mrs Adeyemi"), ("Wang", "Wei", 0, "China", "Mr Wang"), ("Tanaka", "Hiroshi", 0, "Japan", "Dr Tanaka"), ("Horv\u00e1th", "Anna", 0, "Hungary", "Ms Horv\u00e1th")):
    d.text(20, y + 26, c, 14, 0, MUTED, 74)
    for i, n in enumerate((a, b)): d.add(R(94 + i * 88, y, 84, 42, GOLD if i == g else MIST, 0, NAVY, 1.1)); d.text(136 + i * 88, y + 27, n, 15, i == g, NAVY, 80, "middle")
    d.text(380, y + 26, s, 14.5, 1, NAVY, 108, "end"); y += 52
end(d, y + 14, "\u201cDear Mr Wei\u201d is \u201cDear Mr Grace\u201d. If you are not sure, look at how the person signs, or ask.")

d = D("three-ways-to-hold-the-door", "Three ways to hold the door"); y = d.y
for h, s in (("Beside it", "We ate {h:amala,} {u:a soft dough made from yam flour.}"), ("All round it", "She {u:poured} the {h:palm wine} {u:into calabash cups, and the elders drank slowly.}"), ("In brackets", "He served with the {h:NYSC} ({u:a year of national service for graduates).}".replace("({u:a", "{u:(a"))): y = sheet(d, y, s, 16.5, head=h) - 8
end(d, y + 8, "Open it once. A reader who has met amala on page 1 does not wish to be introduced again on page 2.")
