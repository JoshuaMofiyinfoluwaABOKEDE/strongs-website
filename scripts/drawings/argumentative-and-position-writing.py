"""Lesson pictures for Argumentative and Position Writing. Run: python3 scripts/drawings/argumentative-and-position-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("argumentative-and-position-writing")

d = D("where-the-line-is", "Where the line is"); y = d.y + 26; k = 4; y0 = y - 6
for s, n in (("JSS1 today", 68), ("JSS2 today", 72), ("JSS1 in three arms", 23), ("JSS2 in three arms", 24)):
    d.text(20, y + 6, s, 14.5, 0, INK, 180); d.add(R(20, y + 14, n * k, 26, RED if n > 50 else STEEL, 0, NAVY, 1.1)); d.text(28 + n * k, y + 33, str(n), 15, 1, NAVY, 40); y += 62
d.add(P(f"M{20+50*k} {y0-6}V{y-12}", s=GOLD, sw=2.6)); d.text(20 + 50 * k, y0 - 12, "50 pupils", 14, 1, OCHRE, 100, "middle")
end(d, y + 6, "Pupils in one class.")

d = D("before-james-spoke", "Before James spoke"); y = d.y + 12; y0 = y
for v, s, c in (("5", "The other side is heard", STEEL), ("7", "\u201cmuch disputing\u201d", STEEL), ("7\u201311", "Peter: what he saw", STEEL), ("12", "Barnabas and Paul: what God did", STEEL), ("13\u201318", "James opens the prophets", STEEL), ("19", "\u201cWherefore my sentence is \u2026\u201d", GOLD), ("23\u201329", "The letter", GOLD)):
    d.add(C(94, y, 7, c, NAVY)); d.text(78, y + 5, v, 14.5, 1, NAVY, 70, "end"); d.text(114, y + 5, s, 15.5 if c == GOLD else 14.5, 1 if c == GOLD else 0, NAVY if c == GOLD else INK, 270); y += 42
d.e.insert(1, P(f"M94 {y0}V{y-42}", s=NAVY, sw=1.8)); end(d, y - 8, "The numbers are verses of Acts 15.")

d = D("five-answers-in-eighty-words", "Five answers"); y = d.y
y = sheet(d, y, "{h1:The Christian Teachers\u2019 Fellowship} {h3:supports with amendments} the Ministry\u2019s {h2:draft policy on religious instruction.} We welcome its aim of teaching respect between faiths. {h:We oppose, however, section 4,} which would reduce two subjects to one weekly period, because {h4:it would not allow either syllabus to be taught adequately.} We call on the Ministry to {h5:retain separate periods and to consult teachers.}", 15)
end(d, notes(d, y + 6, "Who?", "On what?", "Where do we stand?", "Why?", "What do we ask?", size=14.5) - 6)

d = D("two-thousand-words-shared-out", "Two thousand words, shared out"); y = d.y; k = .19
for n, v, c in (("Summary", 200, GOLD), ("Introduction", 130, STEEL), ("Background", 400, MIST), ("Position", 130, GOLD), ("Arguments", 700, STEEL), ("Other positions", 250, MIST), ("Recommendations", 140, GOLD), ("Conclusion", 50, STEEL)):
    h = max(v * k, 18); d.add(R(20, y, 90, h, c, 0, NAVY, 1.2)); d.text(65, y + h / 2 + 5, str(v), 14, 1, NAVY, 60, "middle"); d.text(126, y + h / 2 + 5, n, 14.5, 1 if c == GOLD else 0, NAVY if c == GOLD else INK, 240); y += h
end(d, y + 22, "Gold: the parts that a busy reader will read.")

d = D("a-quiet-fact", "A quiet fact"); y = d.y + 6
for i in range(25): d.add(R(20 + i % 5 * 72, y + i // 5 * 46, 66, 40, STEEL if i < 18 else WHITE, 0, NAVY if i < 18 else RED, 1.4))
end(d, key(d, y + 250, (STEEL, "1,800 traders with a stall at Aba-Ode"), (WHITE, "700 traders without one")) - 8, "One square is 100 traders.")

d = D("every-argument-leads-somewhere", "Every argument leads somewhere"); y = d.y + 14
d.text(20, y, "Because \u2026", 14.5, 1, OCHRE, 150); d.text(222, y, "\u2026 we ask", 14.5, 1, OCHRE, 150); y += 12
for a, b in (("no bus reaches the new site", "open a bus route before anyone moves"), ("there are 1,800 stalls for 2,500 traders", "build 700 more, or keep one lane open"), ("nobody knows who will get a stall", "hold a ballot in public")):
    d.add(R(20, y, 162, 80, PALE, 0, NAVY, 1.2) + R(222, y, 158, 80, CREAM, 0, NAVY, 1.2)); d.text(32, y + 27, a, 14.5, 0, INK, 142); d.text(234, y + 27, b, 14.5, 1, NAVY, 138); d.arrow(f"M182 {y+40}H220"); y += 92
end(d, y + 2)

d = D("who-has-said-yes", "Who has said yes?"); y = d.y + 12; y0 = y
ev = (("1 March", "The draft, marked \u201cdraft\u201d"), ("4 March", "Sent to every council member"), ("11 March", "Changes are made"), ("14 March", "Adopted by vote, and minuted"), None, ("15 March", "Published, with the date and the name"), ("16 March", "One spokesman, with one page"))
for e in ev:
    if e is None: d.add(P(f"M20 {y-8}H380", s=RED, sw=3)); y += 26; continue
    g = "Adopted" in e[1]; d.add(C(112, y, 7, GOLD if g else STEEL, NAVY)); d.text(98, y + 5, e[0], 14.5, 1, NAVY, 80, "end"); d.text(130, y + 5, e[1], 14.5, 1 if g else 0, NAVY if g else INK, 254); y += 40
end(d, y - 8)

d = D("whose-voice-is-it", "Whose voice is it?"); y = d.y + 4
end(d, table(d, y, ("As herself", "For her country"), (("\u201cI think dams are wrong.\u201d", "\u201cThe delegation supports small dams, agreed with those downstream.\u201d"), ("\u201cRich countries should pay for everything.\u201d", "\u201cWe propose a shared fund, to which we will also contribute.\u201d"), ("\u201cI read somewhere that \u2026\u201d", "\u201cIn its statement to the General Assembly, my government said \u2026\u201d")), (20, 178), 14.5) - 6)

d = D("thirty-days-to-ninety", "From thirty days to ninety"); y = d.y
y = sheet(d, y, "Every cooperative shall register {x:online} {b:online or in person at a local government office} within {x:30} {b:90} days.", 17, 1.7, head="Clause 7(2)")
d.text(20, y + 6, "The reason", 14.5, 1, OCHRE); y += 20
for i in range(46): d.add(R(20 + i % 23 * 15.7, y + i // 23 * 22, 12, 17, RED if i < 31 else STEEL, 0, NAVY, 1))
end(d, y + 62, "31 of our 46 cooperatives have no internet.")

d = D("what-a-ten-per-cent-cap-leaves-out", "What a 10% cap leaves out"); y = d.y + 26; k = 6.4; y0 = y - 8
for s, n in (("Teachers\u2019 salaries", 22), ("Textbooks", 31), ("Diesel", 48)):
    d.text(96, y + 6, s, 14.5, 0, INK, 200)
    d.add(R(20, y + 14, n * k, 28, STEEL, 0, NAVY, 1.1)); d.text(28 + n * k, y + 34, f"{n}%", 15, 1, NAVY, 50); y += 66
d.add(P(f"M{20+10*k} {y0-4}V{y-12}", s=RED, sw=2.8)); d.text(20 + 10 * k, y0 - 10, "10%", 14.5, 1, RED, 60, "middle")
end(d, y + 6, "Rise in one year, from members\u2019 audited accounts.")

d = D("what-the-bus-costs-in-six-years", "Buy, hire or share?"); y = d.y + 16; H = 220; kw = dict(xr=(0, 8.2), yr=(0, 22))
q, X, Y = line(d, y, ((0, 9), (8, 18.6)), [(i, str(i)) for i in range(0, 9, 2)], H, ylab=((5, "\u20a65m"), (10, "\u20a610m"), (15, "\u20a615m"), (20, "\u20a620m")), c=ROYAL, x0=66, **kw)
line(d, y, ((0, 0), (8, 20.8)), (), H, c=GOLD, x0=66, axes=0, **kw); line(d, y, ((0, 0), (8, 2.4)), (), H, c=GREY, x0=66, axes=0, **kw)
d.add(C(X(6.43), Y(16.7), 6, WHITE, RED)); d.text(X(6.3) - 10, Y(16.7) - 12, "6\u00bd years", 14, 1, RED, 90, "end")
d.text(219, q - 6, "years", 13, 0, MUTED, 60, "middle")
end(d, key(d, q + 22, (ROYAL, "A: buy a bus"), (GOLD, "B: hire one on Sundays"), (GREY, "C: a car pool, if the volunteers last")) - 8)

d = D("from-no-to-yes", "From no to yes"); y = d.y + 12; y0 = y
for t, s, c in (("March 2025", "\u201cWe oppose the move.\u201d", RED), ("August 2025", "The access road is built", STEEL), ("January 2026", "A bus route is agreed", STEEL), ("March 2026", "700 more stalls", STEEL), ("June 2026", "\u201cWe support it, with conditions.\u201d", GOLD)):
    b = c != STEEL; d.add(C(134, y, 7.5, c, NAVY)); d.text(118, y + 5, t, 14.5, 1, NAVY, 100, "end"); d.text(154, y + 5, s, 15, b, c if c == RED else NAVY if b else INK, 232); y += 48
d.e.insert(1, P(f"M134 {y0}V{y-48}", s=NAVY, sw=1.8)); end(d, y - 20)
