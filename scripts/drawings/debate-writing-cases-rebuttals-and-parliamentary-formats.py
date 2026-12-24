"""Lesson pictures for Debate Writing. Run: python3 scripts/drawings/debate-writing-cases-rebuttals-and-parliamentary-formats.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("debate-writing-cases-rebuttals-and-parliamentary-formats")

def timebar(d, y, parts, k):
    for n, v, t, c in parts:
        d.add(R(20, y, 90, v * k, c, 0, NAVY, 1.2)); d.text(65, y + v * k / 2 + 5.5, t, 15, 1, WHITE if c == NAVY else NAVY, 70, "middle"); d.text(126, y + v * k / 2 + 5, n, 15, 1 if c == GOLD else 0, NAVY if c == GOLD else INK, 250); y += v * k
    return y

d = D("the-one-they-never-answered", "The one they never answered"); y = d.y; W = 112
for i, h in enumerate(("1st Proposition", "1st Opposition", "2nd Proposition")): d.text(20 + i * 124, y + 6, h, 13.5, 1, OCHRE, W + 8)
hline(d, 12, y + 16, 388, NAVY, 1.8); y += 30
def cell(x, y, s, h=82, c=WHITE, st=NAVY): d.add(R(x, y, W, h, c, 0, st, 1.3)); d.text(x + 9, y + 22, s, 14, 0, INK, W - 14)
cell(20, y, "1 They hide who is poor"); cell(144, y, "They cost a poor family more"); cell(268, y, "Then give bursaries"); d.arrow(f"M144 {y+66}H134"); d.arrow(f"M268 {y+66}H258"); y += 100
cell(20, y, "2 They make us one school"); d.add(R(144, y, W, 82, "none", 0, RED, 2)); d.text(200, y + 46, "nothing", 14.5, 1, RED, 100, "middle"); cell(268, y, "No answer! And better order", 82, CREAM); end(d, y + 100)

d = D("how-big-is-the-field", "How big is the field?"); y = d.y
d.add(R(20, y, 360, 230, PALE, 0, NAVY, 1.6) + R(56, y + 52, 288, 150, STEEL, 0, NAVY, 1.6) + R(270, y + 144, 40, 28, WHITE, 0, RED, 2.2))
d.text(32, y + 24, "All schools with boarders, everywhere", 14.5, 0, INK, 340); d.text(68, y + 78, "Fair: public secondary boarding schools in Nigeria", 15, 1, NAVY, 260); d.text(68, y + 160, "One school, in one village: unfair", 14.5, 1, RED, 170); d.arrow(f"M226 {y+158}H266")
end(d, y + 254, "\u201cThis House would close boarding schools.\u201d")

d = D("eight-speeches-four-teams", "Eight speeches, four teams"); y = d.y
for i, (t, a, b) in enumerate((("Opening Government", (1, "Prime Minister"), (3, "Deputy PM")), ("Opening Opposition", (2, "Leader"), (4, "Deputy Leader")), ("Closing Government", (5, "Member"), (7, "Whip")), ("Closing Opposition", (6, "Member"), (8, "Whip")))):
    x = 20 + i % 2 * 184; q = y + i // 2 * 134; d.add(R(x, q, 176, 124, (PALE, CREAM)[i % 2], 0, NAVY, 1.4)); d.text(x + 12, q + 24, t, 14, 1, NAVY, 160)
    for j, (n, r) in enumerate((a, b)): d.dot(x + 26, q + 54 + j * 38, n, 13); d.text(x + 48, q + 59 + j * 38, r, 15, 0, INK, 124)
end(d, y + 288, "The numbers are the order of speaking.")

d = D("one-line-three-arguments", "One line, three arguments"); y = d.y
d.add(R(20, y, 360, 56, NAVY)); d.text(200, y + 24, "\u201cLeaders who use public schools will mend them.\u201d", 15, 1, WHITE, 330, "middle")
for i, (h, s) in enumerate((("Incentive", "They will feel it at home."), ("Fairness", "They should share what they run."), ("One nation", "Their children will sit together."))):
    x = 20 + i * 124; d.add(P(f"M{x+56} {y+56}v22", s=NAVY, sw=1.6) + R(x, y + 78, 112, 104, CREAM if i == 2 else STEEL, 0, NAVY, 1.3)); d.text(x + 10, y + 102, h, 14.5, 1, NAVY, 100); d.text(x + 10, y + 124, s, 14, 0, INK, 96)
y += 194; d.add(P(f"M20 {y}v8h236v-8M268 {y}v8h112v-8", s=NAVY, sw=1.5)); d.text(138, y + 28, "Speaker 1", 15, 1, NAVY, 150, "middle"); d.text(324, y + 28, "Speaker 2, and the rebuttal", 14.5, 1, NAVY, 124, "middle"); end(d, y + 62)

d = D("a-chain-of-four-links", "A chain of four links"); y = d.y
for i, s in enumerate(("The school arranges the work.", "Everybody goes, so nobody is laughed at.", "They see that it helped someone.", "They go on, when nobody makes them.")):
    c = RED if i == 3 else NAVY; d.add(f'<rect x="28" y="{y}" width="34" height="62" rx="17" fill="none" stroke="{c}" stroke-width="{6 if i < 3 else 4}"/>'); d.text(84, y + 36, s, 15, 1 if i == 3 else 0, RED if i == 3 else INK, 300); y += 54
end(d, y + 28, "Red: the link that they will pull. Strengthen it.")

d = D("fifteen-minutes", "Fifteen minutes"); y = d.y
y = timebar(d, y, (("Read it, and agree what it means", 2, "2", STEEL), ("Think, each alone", 4, "4", GOLD), ("Share, and choose", 3, "3", STEEL), ("Split, and outline", 3, "3", CREAM), ("Their best points, and our answers", 3, "3", NAVY)), 21); end(d, y + 22, "Minutes.")

d = D("what-is-left-of-their-argument", "What is left of their argument?"); y = d.y + 4; k = 17; x0 = 125
for t, a, b in (("As they said it", 8, 0), ("Denied", 0, 0), ("Mitigated", 3, 0), ("Turned", -5, 0), ("Outweighed", 8, 12)):
    d.text(20, y + 6, t, 14.5, 1 if t != "As they said it" else 0, NAVY if t != "As they said it" else INK, 200); y += 14
    if a > 0: d.add(R(x0, y, a * k, 22, STEEL, 0, NAVY, 1.1)); d.text(x0 + a * k + 8, y + 16, str(a), 14.5, 1, NAVY, 30)
    elif a < 0: d.add(R(x0 + a * k, y, -a * k, 22, GOLD, 0, NAVY, 1.1)); d.text(x0 + 10, y + 16, "it counts for you now", 14, 0, INK, 200)
    else: d.text(x0 + 10, y + 16, "nothing", 14, 0, INK, 100)
    if b: d.add(R(x0, y + 24, b * k, 22, GOLD, 0, NAVY, 1.1)); d.text(x0 + b * k + 8, y + 40, str(b), 14.5, 1, NAVY, 30); y += 24
    y += 38
d.add(P(f"M{x0} {d.y}V{y-12}", s=NAVY, sw=1.6)); end(d, key(d, y + 6, (STEEL, "Their point"), (GOLD, "Yours")) - 8)

d = D("when-may-i-stand", "When may I stand?"); y = d.y + 34; k = 360 / 7
d.add(R(20, y, k, 46, GREY, 0, NAVY, 1.3) + R(20 + k, y, 5 * k, 46, CREAM, 0, NAVY, 1.3) + R(20 + 6 * k, y, k, 46, GREY, 0, NAVY, 1.3)); d.text(200, y + 29, "points may be offered", 15, 1, NAVY, 240, "middle")
for i in range(8): d.text(20 + i * k, y + 66, str(i), 13.5, 0, INK, 30, "middle")
for m in (2.4, 4.6): d.arrow(f"M{20+m*k:g} {y-28}V{y-3}")
d.text(200, y - 22, "good places to accept", 14, 1, ROYAL, 100, "middle") if 0 else d.text(20 + 2.4 * k + 12, y - 14, "accept one", 13.5, 1, ROYAL, 90); d.text(20 + 4.6 * k + 12, y - 14, "accept one", 13.5, 1, ROYAL, 90)
end(d, key(d, y + 96, (GREY, "Protected: nobody may interrupt")) - 6, "Minutes of a seven-minute speech.")

d = D("in-the-balances", "In the balances"); y = d.y + 4
end(d, table(d, y, ("", "Their benefit", "Our harm"), (("How many?", "Most students", "Some students"), ("How likely?", "Perhaps", "Certain"), ("How much?", "A good habit", "Lost income, or lost study"), ("On whom?", "Everybody, a little", "Those who already work after school")), (20, 118, 250), 14.5) - 6)

d = D("seven-minutes-shared-out", "Seven minutes, shared out"); y = d.y
y = timebar(d, y, (("Opening", .5, "\u00bd", GOLD), ("What we mean, and our model", 1, "1", CREAM), ("Team line, and the split", .5, "\u00bd", CREAM), ("Argument 1", 2.25, "2\u00bc", STEEL), ("Argument 2", 2.25, "2\u00bc", STEEL), ("Close, with the team line", .5, "\u00bd", GOLD)), 48); end(d, y + 22, "Minutes. Gold: learn these by heart.")

d = D("one-hand-builds-one-hand-defends", "One hand builds, one defends"); y = d.y
y = timebar(d, y, (("Opening", .5, "\u00bd", WHITE), ("Answer their arguments", 2.5, "2\u00bd", NAVY), ("Rebuild your partner\u2019s", 1, "1", GOLD), ("Your own new arguments", 2.5, "2\u00bd", STEEL), ("Close", .5, "\u00bd", WHITE)), 46); end(d, y + 22, "Minutes, for a second speaker (Nehemiah 4:17).")

d = D("two-questions", "Two questions"); y = d.y + 4
end(d, table(d, y, ("The question", "They said", "We said"), (("Does it make a government more legitimate?", "More people will have voted.", "A forced vote is not a choice."), ("Is it fair?", "You may leave the paper blank.", "The fine falls on those who cannot leave work.")), (20, 150, 270), 14.5) - 6)

d = D("how-many-words-in-five-minutes", "How many words in five minutes?"); y = d.y + 26; k = 44; y0 = y - 8
for n in (500, 650, 900):
    m = n / 130; d.text(20, y + 6, f"{n} words", 14.5, 1 if n == 650 else 0, NAVY if n == 650 else INK, 180); d.add(R(20, y + 14, m * k, 30, GOLD if n == 650 else RED if m > 5.1 else STEEL, 0, NAVY, 1.2)); d.text(32, y + 34, f"{m:.1f}", 15, 1, WHITE if m > 5.1 else NAVY, 50); y += 66
d.add(P(f"M{20+5*k} {y0-4}V{y-10}", s=NAVY, sw=2.8)); d.text(20 + 5 * k, y0 - 10, "the bell", 14.5, 1, NAVY, 90, "middle"); end(d, y + 8, "Minutes, at 130 words a minute.")

d = D("the-judges-page", "The judge\u2019s page"); y = d.y
y = sheet(d, y, "{h1:I gave this debate to the Proposition.} There were two main clashes: {h2:health, and freedom.} On health, {h3:Proposition explained clearly how easy access and marketing lead to heavy use.} Freedom was closer. {h4:Because health harm was the larger and more certain impact,} and Proposition won it, Proposition won the debate. Opposition: {h5:next time, explain why freedom matters more here.}", 15)
end(d, notes(d, y + 6, "The decision", "The clashes", "A reason", "The comparison", "Advice that can be used", size=14.5) - 6)

d = D("won-and-true", "Won, and true"); y = d.y + 14
d.text(170, y, "It is true", 14.5, 1, OCHRE, 140, "middle"); d.text(306, y, "It is false", 14.5, 1, OCHRE, 140, "middle"); y += 12
for i, (r, a, b) in enumerate((("Argued well", ("It wins, and should.", STEEL), ("It may win. Beware!", GOLD)), ("Argued badly", ("It may lose. Learn!", GOLD), ("It loses.", STEEL)))):
    d.text(20, y + 46, r, 14.5, 1, OCHRE, 72)
    for j, (s, c) in enumerate((a, b)): x = 104 + j * 138; d.add(R(x, y, 134, 100, c, 0, NAVY, 1.4)); d.text(x + 67, y + (46 if width(s, 15) > 114 else 55), s, 15, 0, INK, 114, "middle")
    y += 104
end(d, y + 8)
