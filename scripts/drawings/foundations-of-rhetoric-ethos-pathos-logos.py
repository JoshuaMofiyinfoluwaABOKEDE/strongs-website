"""Lesson pictures for Foundations of Rhetoric. Run: python3 scripts/drawings/foundations-of-rhetoric-ethos-pathos-logos.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("foundations-of-rhetoric-ethos-pathos-logos")

d = D("five-means-in-one-notice", "Five means in one notice"); y = d.y
y = sheet(d, y, "This Saturday at 7am, we are clearing the gutter behind the church {h1:that flooded the children\u2019s classroom in July.} It takes {h2:two hours if thirty of us come, and most of a day if only ten do.} Brother Chidi {h3:has borrowed shovels} and Sister Ada {h4:is bringing breakfast.} {h5:Please come} in work clothes.", 15.5)
end(d, notes(d, y + 6, "A reason", "A sum that the reader can do", "Somebody has planned this", "Somebody cares about me", "A request, and not a threat") - 6)

d = D("only-three-left", "Only three places left?"); y = d.y + 8
d.text(20, y + 4, "\u201cONLY THREE PLACES LEFT!\u201d", 16.5, 1, RED, 350); y += 24
for i in range(40): x, q = 20 + (i % 8) * 45.4, y + (i // 8) * 40; d.add(R(x, q, 40, 32, STEEL if i < 10 else WHITE, 0, NAVY, 1.2)); d.add(R(x + 6, q + 26, 28, 4, NAVY if i < 10 else "#c3ccd6"))
y += 216; end(d, key(d, y, (STEEL, "Taken: 10"), (WHITE, "Empty: 30")) - 4, "The plan of the hall on the day the advert went out. Invented figures.")

d = D("three-corners", "Three corners"); y = d.y + 96
d.add(P(f"M200 {y:g}L92 {y+186:g}H308z", MIST, NAVY, 1.8)); d.add(f'<ellipse cx="200" cy="{y+118:g}" rx="172" ry="128" fill="none" stroke="{OCHRE}" stroke-width="1.6" stroke-dasharray="6 5"/>')
for x, q, a, b, c in ((200, -58, "The message", "LOGOS", "Does it make sense?"), (72, 206, "The writer", "ETHOS", "Can I trust you?"), (328, 206, "The reader", "PATHOS", "Do I care?")):
    d.add(R(x - 68, y + q - 16, 136, 62, WHITE)); d.text(x, y + q, a, 14, 0, INK, 140, "middle"); d.text(x, y + q + 21, b, 17, 1, NAVY, 140, "middle"); d.text(x, y + q + 39, c, 13.5, 0, ROYAL, 150, "middle")
d.add(R(152, y + 262, 96, 26, WHITE)); d.text(200, y + 280, "Why now?", 16, 1, OCHRE, 140, "middle"); d.save(y + 288)

d = D("two-lines-of-trust", "Two lines of trust"); y = d.y + 14
z, X, Y = line(d, y, [(0, 84), (1, 70), (2, 52), (3, 38), (4, 28)], [(0, "greeting"), (4, "last line")], h=230, yr=(0, 104), x0=34, x1=350, c=RED)
line(d, y, [(0, 22), (1, 40), (2, 58), (3, 72), (4, 86)], [], h=230, yr=(0, 104), x0=34, x1=350, axes=0)
d.text(20, y - 6, "the reader\u2019s trust", 13, 0, MUTED, 130); d.text(X(0) + 12, Y(84) - 6, "A famous professor", 14, 1, RED, 180); d.text(X(0) + 12, Y(22) + 20, "An unknown graduate", 14, 1, ROYAL, 180); d.text(X(4), Y(28) + 20, "rude, and careless", 13, 0, RED, 140, "end"); d.text(X(4), Y(86) - 10, "exact, and open", 13, 0, ROYAL, 140, "end")
end(d, z + 2, "The lines cross well before the end of the letter.")

d = D("five-reasons-to-trust", "Five reasons to trust him"); y = d.y
y = sheet(d, y, "At the general meeting on 4 May, {h1:members voted 41 to 9} to propose raising monthly dues. The cost of the audit and of our office rent has risen by {h2:about 60% since 2022} {h3:(see the attached statement).} We know that \u20a61,000 more each month {h4:is a real burden for some families.} {h5:The final decision rests with the next general meeting.}", 15)
end(d, notes(d, y + 6, "He counts the nine who said no", "How much, and since when", "You can check", "He knows what it costs them", "He claims no power that is not his") - 6)

d = D("how-trust-comes-back", "How trust comes back"); y = d.y + 14; M = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct")
z, X, Y = line(d, y, [(0, 84), (1, 80), (2, 58), (3, 42), (4, 30), (5, 18), (6, 28), (7, 44), (8, 58), (9, 80)], [(i, m) for i, m in enumerate(M)], h=220, yr=(0, 104), x0=34, x1=368)
d.text(20, y - 6, "trust", 13, 0, MUTED, 60); d.text(X(0) + 10, Y(84) - 12, "The promise", 14, 1, NAVY, 120); d.text(X(5.7), Y(28) + 30, "The honest letter", 14, 1, NAVY, 150); d.text(X(6.9), Y(58) - 6, "A notice every", 13, 0, INK, 110, "end"); d.text(X(6.9), Y(58) + 10, "Friday", 13, 0, INK, 110, "end"); d.text(X(9), Y(80) - 12, "Water", 14, 1, NAVY, 80, "end"); d.save(z - 12)

d = D("one-among-two-thousand", "One among two thousand"); y = d.y + 2
for i in range(400): x, q = 25 + (i % 25) * 14.6, y + (i // 25) * 14.6; d.add(f'<circle cx="{x:g}" cy="{q:g}" r="4.6" fill="{STEEL}"/>' if i != 212 else "")
gx, gy = 25 + (212 % 25) * 14.6, y + (212 // 25) * 14.6; d.add(C(gx, gy, 11, GOLD, NAVY)); d.add(R(gx + 14, gy - 13, 66, 25, WHITE, 0, NAVY, 1)); d.text(gx + 47, gy + 5, "Hauwa", 15, 1, NAVY, 70, "middle")
end(d, y + 16 * 14.6 + 6, "Each dot is five pupils. Two thousand will be screened.")

d = D("six-words-one-scene", "Six words for one scene"); y = d.y + 6
d.add(P(f"M60 {y:g}V{y+262:g}", s=NAVY, sw=2)); d.text(60, y - 8, "cold", 13.5, 0, MUTED, 60, "middle"); d.text(60, y + 282, "warm", 13.5, 0, MUTED, 60, "middle")
for q, s, c in ((14, "loitering", RED), (62, "hanging about", RED), (118, "standing", INK), (154, "waiting", INK), (200, "gathered", ROYAL), (248, "keeping watch for the shopkeeper", ROYAL)): d.add(C(60, y + q, 6, GOLD, NAVY)); d.text(82, y + q + 6, s, 17, 1 if c != INK else 0, c, 300)
end(d, y + 300, "\u201cSome young men were \u2026 outside the shop.\u201d")

d = D("four-signs", "Four signs in two sentences"); y = d.y
y = sheet(d, y, "{r1:URGENT!!!} Forward this to 20 people {h2:in the next hour} or {h3:a terrible thing will happen to your family.} {h4:A woman in Ikeja} ignored it and lost her son the next day!!!", 16)
end(d, notes(d, y + 6, "Pressure", "No time to think", "Fear, with no cause given", "Who? A story that nobody can check") - 4, "And no reason anywhere. Do not forward it.")

d = D("what-holds-it-up", "What holds the claim up"); y = d.y + 2
d.add(R(60, y, 280, 44, NAVY)); d.text(200, y + 28, "Move the service to 10am", 16.5, 1, WHITE, 270, "middle"); y += 44
d.add(P(f"M112 {y:g}v26M288 {y:g}v26", s=NAVY, sw=1.6)); y += 26
for x, s in ((20, "Fewer people come in the evening"), (206, "It is hard to travel after dark")): d.rect(x, y, 174, 54, CREAM); d.text(x + 87, y + 23, s, 14.5, 1, NAVY, 160, "middle")
y += 54; d.add(P(f"M112 {y:g}v26M288 {y:g}v26", s=NAVY, sw=1.6)); y += 26
for x, s in ((20, "61 came last year, 38 this year"), (206, "19 of 45 have no transport after 6pm")): d.rect(x, y, 174, 54, WHITE); d.text(x + 87, y + 23, s, 14, 0, INK, 158, "middle")
y += 72; d.add(R(20, y, 360, 34, WHITE, 0, RED, 1.4)); d.text(200, y + 22, "Against: 8 of 45 prefer the evening", 14.5, 1, RED, 350, "middle")
end(d, y + 56, "Claim, reasons, evidence. The red box belongs in the letter too.")

d = D("seven-paragraphs", "Seven paragraphs"); y = d.y
for n, (s, k, w) in enumerate((("Who I am, and the class", "E", 29), ("Mama Funke", "P", 44), ("Fourteen chairs, twenty-six people", "L", 53), ("The sum, and three quotations", "LE", 44), ("\u201cYou may ask why\u2026\u201d", "LE", 56), ("The term begins on 6 January", "K", 25), ("Come and see us", "P", 23)), 1):
    h = 16 + w * .62; cs = {"E": STEEL, "P": GOLD, "L": NAVY, "K": WHITE}
    for i, c in enumerate(k): d.add(R(20, y + i * h / len(k), 34, h / len(k), cs[c], 0, NAVY, 1))
    d.text(66, y + h / 2 + 5, f"{n}. {s}", 14.5, 0, INK, 316); y += h + 4
end(d, key(d, y + 20, (STEEL, "Ethos"), (GOLD, "Pathos"), (NAVY, "Logos"), (WHITE, "Why now")) - 4, "The height shows the length of each paragraph.")

d = D("abigails-speech", "Abigail\u2019s speech, measured"); y = d.y
end(d, bars(d, y, (("\u201cUpon me\u201d: hear me", 28), ("Nabal is a fool. I was not told.", 47), ("God has held you back. Here is food.", 72), ("Who you are, and what God will do", 91, GOLD), ("When you are king, you will be glad", 78, GOLD))), "Number of words, 1 Samuel 25:24\u201331.")
