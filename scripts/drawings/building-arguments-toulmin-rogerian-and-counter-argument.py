"""Lesson pictures for Building Arguments. Run: python3 scripts/drawings/building-arguments-toulmin-rogerian-and-counter-argument.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("building-arguments-toulmin-rogerian-and-counter-argument")

def box(d, x, y, w, h, head, body, c=WHITE, f=NAVY, b=INK, sw=1.3):
    d.add(R(x, y, w, h, c, 0, NAVY, sw)); d.text(x + 12, y + 22, head, 14, 1, f, w - 20); d.text(x + 12, y + 42, body, 14, 0, b, w - 20)

d = D("an-argument-laid-out", "An argument, laid out"); y = d.y
box(d, 20, y, 146, 92, "Grounds", "18 of our 25 failed Mathematics", NAVY, WHITE, WHITE); box(d, 234, y, 146, 92, "Claim", "Start a Saturday class", NAVY, WHITE, WHITE)
d.arrow(f"M166 {y+60}H232"); d.text(200, y + 24, "Qualifier", 13, 1, OCHRE, 70, "middle"); d.text(200, y + 42, "for a term", 13, 0, INK, 70, "middle")
box(d, 60, y + 130, 180, 74, "Warrant", "Help your young, where you can", CREAM); d.arrow(f"M196 {y+130}V{y+66}")
box(d, 60, y + 234, 180, 58, "Backing", "Galatians 6:10", PALE); d.arrow(f"M150 {y+234}V{y+206}")
box(d, 262, y + 130, 118, 92, "Rebuttal", "Unless we find no tutors", WHITE); d.arrow(f"M321 {y+130}V{y+94}", 1)
end(d, y + 306)

d = D("same-facts-two-roads", "The same facts, two roads"); y = d.y
for x, c, w in ((20, "Teach more practical skills", "\u201cUniversities prepare people for work.\u201d"), (208, "Leave the courses as they are", "\u201cUniversities form minds.\u201d")):
    d.add(R(x, y, 172, 62, NAVY)); d.text(x + 86, y + 27, c, 14.5, 1, WHITE, 150, "middle"); d.add(R(x, y + 104, 172, 66, CREAM, 0, NAVY, 1.2)); d.text(x + 86, y + 126, w, 14.5, 0, INK, 156, "middle"); d.arrow(f"M{x+86} {y+104}V{y+64}"); d.add(P(f"M200 {y+232}C200 {y+204} {x+86} {y+206} {x+86} {y+170}", s=ROYAL, sw=2))
d.add(R(60, y + 232, 280, 40, STEEL, 0, NAVY, 1.2)); d.text(200, y + 257, "Many graduates are unemployed.", 15, 1, NAVY, 270, "middle")
for q, s in ((y + 88, "warrant"),): pass
end(d, y + 296, "From the bottom: grounds, warrant, claim.")

d = D("how-sure-are-you", "How sure are you?"); y = d.y + 14; X = (50, 125, 200, 275, 350)
d.add("".join(R(20 + i * 72, y + 26, 72, 26, c, 0, NAVY, 1.1) for i, c in enumerate((WHITE, MIST, STEEL, DEEP, NAVY))))
for i, (s, x) in enumerate(zip(("possibly", "perhaps", "probably", "very likely", "almost certainly"), (56, 128, 200, 272, 344))): d.text(x, y + (14 if i < 4 else -4), s, 13.5, 1, NAVY, 76, "middle")
y += 84
for n, s, c in (("possibly", "One man told me, at the bus stop.", WHITE), ("probably", "We asked every house in three streets.", STEEL), ("almost certainly", "Ten years of registers say so, and two other studies.", NAVY)):
    d.add(R(20, y - 12, 15, 15, c, 0, NAVY, 1.1)); d.text(44, y, n, 14.5, 1, NAVY, 330); y = d.text(44, y + 20, s, 14.5, 0, INK, 334) + 14
end(d, y - 14)

d = D("the-okada-letter-tested", "The okada letter, tested"); y = d.y + 6
for n, v, s in (("Claim", 1, "Ban them from all major roads"), ("Grounds", .5, "Two crashes, and \u201cmany\u201d"), ("Warrant", .5, "Never said, but we can guess it"), ("Backing", 0, "None"), ("Qualifier", 0, "\u201cAll\u201d, \u201cmust\u201d"), ("Rebuttal", 0, "The riders\u2019 living is not mentioned")):
    d.add(R(20, y, 40, 40, WHITE, 0, NAVY, 1.4) + (R(20, y + 40 * (1 - v), 40, 40 * v, GOLD, 0, NAVY, 1.4) if v else "")); d.text(76, y + 17, n, 15, 1, NAVY, 200); d.text(76, y + 36, s, 14, 0, INK, 306); y += 52
end(d, y + 10, "How much of each part the letter gives us.")

d = D("was-it-the-livestream", "Was it the livestream?"); y = d.y + 24; v = (96, 93, 91, 87, 85, 81, 79, 76, 73, 70, 68, 64)
q, X, Y = line(d, y, tuple((i + 1, n) for i, n in enumerate(v)), [(i, str(i)) for i in range(1, 13)], 190, (.5, 12.5), (0, 104), ((0, "0"), (100, "100")), x0=52)
d.add(P(f"M{X(6.5):g} {y-6}V{y+190}", s=RED, sw=2.2)); d.text(X(6.6) + 4, y + 130, "The livestream begins", 14, 1, RED, 120)
d.text(212, q - 6, "month", 13, 0, MUTED, 60, "middle"); end(d, q + 18, "Giving each month, with the first month before the fall as 100.")

d = D("three-legs-under-one-claim", "Three legs under one claim"); y = d.y
d.add(R(20, y, 360, 48, NAVY)); d.text(200, y + 30, "Run a weekly literacy class", 16.5, 1, WHITE, 340, "middle")
for x, h, s, c in ((20, "Need", "37 neighbours cannot read", STEEL), (145, "Means", "5 teachers, and a free hall on Thursdays", CREAM), (270, "Mission", "It is what we said we were for", STEEL)):
    d.add(R(x, y + 48, 110, 168, c, 0, NAVY, 1.3)); d.text(x + 55, y + 82, h, 16, 1, NAVY, 100, "middle"); d.text(x + 55, y + 108, s, 14, 0, INK, 92, "middle")
hline(d, 12, y + 216, 388, NAVY, 2.4); end(d, y + 230)

d = D("answer-the-tall-ones", "Answer the tall ones"); y = d.y
end(d, bars(d, y, (("\u201cGod looks on the heart\u201d (1 Samuel 16:7)", 9, GOLD), ("\u201cSome can\u2019t afford new clothes\u201d", 8, GOLD), ("\u201cIt may feel controlling\u201d", 5, GOLD), ("\u201cOther churches don\u2019t have one\u201d", 1)), 10, h=28), "Strength out of ten, for this congregation. Gold: answer these.")

d = D("one-paragraph-four-answers", "One paragraph, four answers"); y = d.y
y = sheet(d, y, "\u2026 the youth leader tells us that {h1:two members have already said they would leave.} But {h2:it covers only the choir when it ministers in the main service, and the choir members themselves proposed it.} Even if one or two are unhappy, {h3:a simple, shared standard will help the choir minister with unity.} And the question is not really whether young people will be controlled, but {h4:whether those who choose to minister publicly are willing to serve together.}", 14.5)
end(d, notes(d, y + 6, "Concede", "Refute a misunderstanding", "Outweigh", "Reframe", size=14.5) - 6)

d = D("first-or-last", "First, or last?"); y = d.y + 12
for t, s in (("For people who have not decided", (("claim", 0), ("safety", 1), ("running cost", 1), ("it works in a cut", 1), ("\u201cToo dear\u201d, and theft", 2), ("the vote", 0))), ("For people who have said no", (("\u201cToo dear\u201d", 2), ("five years of costs", 1), ("safety", 1), ("it works in a cut", 1), ("theft", 2), ("the vote", 0)))):
    d.text(20, y + 4, t, 15, 1, NAVY); y += 16
    for i, (w, k) in enumerate(s): x = 20 + i * 60.5; d.add(R(x, y, 57, 70, (WHITE, STEEL, GOLD)[k], 0, NAVY, 1.2)); n = len(d.lines(w, 12.5, 0, 52)); d.text(x + 28.5, y + 39 - (n - 1) * 8, w, 12.5, 1 if k == 2 and n < 3 and all(width(z, 12.5, 1) < 52 for z in w.split()) else 0, NAVY, 54, "middle")
    y += 102
end(d, key(d, y - 8, (GOLD, "Their objections"), (STEEL, "Your reasons")) - 8)

d = D("how-soon-is-the-blow", "How soon is the blow?"); y = d.y + 4
y = stack(d, y, (("\u201c\u2026 is greedy\u201d", "after 9 words", ((9, RED),)), ("\u201cOur concern is \u2026\u201d", "after 53 words", ((53, STEEL),))), 360)
end(d, y - 6, "Words before each opening disagrees.")

d = D("when-your-view-arrives", "When does your view arrive?"); y = d.y; k = .3
for n, v, c in (("The issue, in words both would use", 130, STEEL), ("Their position", 280, CREAM), ("Where they are right", 180, CREAM), None, ("Your position", 330, GOLD), ("Common ground, and a proposal", 280, STEEL)) if 0 else (("The issue, in words both would use", 130, STEEL), ("Their position", 280, CREAM), ("Where they are right", 180, CREAM), ("", 0, RED), ("Your position", 330, GOLD), ("Common ground, and a proposal", 280, STEEL)):
    if not v: d.add(P(f"M12 {y}H388", s=RED, sw=3)); d.text(384, y - 9, "your view begins here", 13.5, 1, RED, 200, "end"); continue
    d.add(R(20, y, 90, v * k, c, 0, NAVY, 1.2)); d.text(65, y + v * k / 2 + 5.5, str(v), 15, 1, NAVY, 60, "middle"); d.text(126, y + v * k / 2 + (5 if width(n, 14.5) < 250 else -3), n, 14.5, 0, INK, 254); y += v * k
end(d, y + 22, "Words, in a letter of 1,200.")

d = D("under-the-phone-quarrel", "Under the quarrel about phones"); y = d.y
for x, s in ((20, "\u201cBan them!\u201d"), (232, "\u201cLet us keep them!\u201d")): d.add(R(x, y, 148, 46, WHITE, 0, RED, 1.6)); d.text(x + 74, y + 29, s, 14.5, 1, RED, 146, "middle")
w = y + 70; d.add(R(12, w, 376, 210, "#e3eaf1")); d.add(P(f"M12 {w}q12 -7 24 0t24 0t24 0t24 0t24 0t24 0t24 0t24 0t24 0t24 0t24 0t24 0t24 0t24 0t24 0t16 0", s=ROYAL, sw=2))
for x, ss in ((74, ("attention in class", "no harmful content")), (326, ("research", "to be trusted"))):
    for i, s in enumerate(ss): d.text(x, w + 50 + i * 46, s, 14.5, 0, INK, 104, "middle")
d.add(R(132, w + 26, 136, 158, GOLD, 0, NAVY, 1.4)); d.text(200, w + 54, "both", 13.5, 1, NAVY, 100, "middle"); d.text(200, w + 86, "safe on the way home", 15, 1, NAVY, 116, "middle"); d.text(200, w + 140, "learning", 15, 1, NAVY, 116, "middle")
end(d, w + 230, "Above the line: what they demand. Below it: why.")

d = D("from-friend-to-foe", "How far must you walk?"); y = d.y + 10
d.add(P(f"M20 {y+92}L380 {y+20}V{y+92}z", CREAM, NAVY, 1.2)); d.text(372, y + 80, "about them, first", 13.5, 1, OCHRE, 150, "end")
d.add(P(f"M20 {y+92}H380", s=NAVY, sw=2)); y += 92
for x, n in ((40, 1), (146, 2), (252, 3), (358, 4)): d.dot(x, y, n)
y = y + 44
for n, a, s in ((1, "On your side", "Say it, and ask them to act."), (2, "Not decided", "Your case; then the objections."), (3, "Doubtful", "Their doubts; then your case."), (4, "Against you", "Their side, fairly; then yours.")): d.text(20, y, str(n), 14.5, 1, OCHRE, 20); d.text(42, y, a, 14.5, 1, NAVY, 100); d.text(146, y, s, 14.5, 0, INK, 238); y += 27
end(d, y)

d = D("one-road-three-models", "One road, three models"); y = d.y
for n, s, h, c in (("Opening", "Thanks for the culvert; we know that money is short", 58, CREAM), ("Background", "Eleven kilometres, and the rains", 46, STEEL), ("The case", "Crops, patients, pupils", 96, GOLD), ("Objections", "Cost, and speeding lorries", 58, GOLD), ("Common ground", "A safe town, and money well spent", 52, CREAM), ("Proposal", "The first five kilometres, this year", 52, STEEL)):
    d.add(R(20, y, 26, h, c, 0, NAVY, 1.2)); d.text(60, y + h / 2 - 3, n, 14.5, 1, NAVY, 300); d.text(60, y + h / 2 + 15, s, 14, 0, INK, 326); y += h
end(d, key(d, y + 24, (STEEL, "Classical"), (GOLD, "Toulmin"), (CREAM, "Rogerian")) - 8)
