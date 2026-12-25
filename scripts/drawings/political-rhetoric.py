"""Lesson pictures for Political Rhetoric. Run: python3 scripts/drawings/political-rhetoric.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("political-rhetoric")

d = D("three-kinds-of-time", "Which way is the speaker looking?"); y = d.y + 84
hline(d, 20, y, 380, NAVY, 2.4); d.add(R(196, y - 16, 8, 32, GOLD, 0, NAVY, 1.2)); d.text(200, y + 36, "now", 14.5, 1, NAVY, 60, "middle")
d.arrow(f"M186 {y-26}H40"); d.arrow(f"M214 {y-26}H360"); d.text(108, y - 40, "back", 14, 0, MUTED, 90, "middle"); d.text(292, y - 40, "forward", 14, 0, MUTED, 90, "middle")
y += 66
for x, t, s in ((74, "Forensic", "What was done? Was it right?"), (200, "Epideictic", "What do we honour?"), (326, "Deliberative", "What shall we do?")): d.text(x, y, t, 15, 1, NAVY, 124, "middle"); d.text(x, y + 22, s, 14, 0, INK, 112, "middle")
end(d, y + 84, "When a speaker is asked about the future and answers with praise, he has turned his head.")

d = D("change-the-names", "Would you write it of the other side?"); y = d.y
y = sheet(d, y, "\u201cIn his {r:usual theatrical} manner, Candidate A wept \u2026 {r:hoping to win sympathy.} Candidate B {r:movingly} recalled her humble beginnings.\u201d", 15, head="Draft")
y = sheet(d, y - 8, "{h1:\u201cBoth candidates used family history.} \u2026 {h2:A connects his to a proposal on traders\u2019 loans.} {h3:B\u2019s is not connected to any policy in this speech.}\u201d", 15, head="After the symmetry test")
end(d, notes(d, y, "What is the same", "What A did", "What B did: a difference that is really there", size=14.5) - 6)

d = D("five-moves-at-the-gate", "Absalom at the gate"); y = d.y + 4
end(d, table(d, y, ("Move", "What he says"), (("1. The place", "He stands where justice is waited for."), ("2. A question", "\u201cOf what city art thou?\u201d"), ("3. A verdict, with no hearing", "{r:\u201cThy matters are good and right.\u201d}"), ("4. A lack", "\u201cThere is no man deputed of the king to hear thee.\u201d"), ("5. A wish", "\u201cOh that I were made judge!\u201d")), (20, 156), 15), "Every man goes home content. Not one of them has heard a plan.")

d = D("one-pavement-three-frames", "One pavement, three frames"); y = d.y + 6
for t, a, b in (("Disorder", "stalls, refuse, smoke", "clear it"), ("Livelihoods", "women awake since four", "protect them"), ("Small businesses", "forty shops with no papers", "register them")):
    d.add(R(20, y, 224, 84, WHITE, 0, NAVY, 5) + R(26, y + 6, 212, 72, PALE, 0, NAVY, 1)); d.text(132, y + 34, t, 15.5, 1, NAVY, 196, "middle"); d.text(132, y + 58, a, 14.5, 0, INK, 200, "middle"); d.arrow(f"M250 {y+42}H280"); d.text(288, y + 47, b, 15, 1, OCHRE, 104); y += 100
end(d, y + 8, "Each frame shows something true, and leaves something outside.")

d = D("where-did-the-people-go", "Put the people back"); y = d.y + 4
end(d, table(d, y, ("The statement", "In plain words", "Ask"), (("\u201c\u2026 concluded a decongestion exercise\u201d", "Officials demolished homes.", "{i:How many?}"), ("\u201cAffected persons were sensitised\u201d", "Residents were told.", "{i:When? In what language?}"), ("\u201cMinimal disruptions were recorded\u201d", "The authority says that there were few problems.", "{i:Do the residents agree?}")), (20, 152, 284), 14.5))

d = D("who-gets-what", "Who gets the credit?"); y = d.y
y = sheet(d, y, "\u2026 {b1:I} met an empty treasury. {r2:They} had eaten everything. {b1:I} have paid salaries. {b1:I} have built roads. But {i3:we} all know that these are difficult times, and {i3:we} must all make sacrifices. {r4:Those who do not love this state} will complain. {i5:You, my people,} know better.", 15)
end(d, notes(d, y + 6, "I: the credit", "They: the blame, and no name", "We: the cost", "Those who: anyone with a question", "You: praised for not asking", size=14.5) - 6)

d = D("what-stays-what-moves", "One speech, three towns"); y = d.y + 4
end(d, table(d, y, ("Part", "Town A", "Town B", "Town C"), (("Greeting", "{i:its rice}", "{i:its team}", "{i:its bridge}"), ("His story", "same", "same", "same"), ("What is wrong", "same", "same", "same"), ("His rival", "same", "same", "same"), ("{b:A university}", "{b:promised}", "{r:nothing}", "{r:nothing}"), ("The call to vote", "same", "same", "same")), (20, 154, 238, 316), 14.5), "Ask his office why, before you write a word about it.")

d = D("the-steps-of-sorry", "How far up does he climb?"); y = d.y + 6; b = y + 262
for i, s in enumerate(("It did not happen.", "It was an accident.", "It was not so bad.", "It has been mended.", "I was wrong. I am sorry.")): h = 44 + i * 46; d.add(R(20 + i * 72, b - h, 72, h, GOLD if i == 4 else STEEL if i == 3 else MIST, 0, NAVY, 1.3)); d.text(56 + i * 72, b - h + 22, str(i + 1), 15, 1, NAVY, 30, "middle")
bust(d, 128, b - 90, GREY, 10); bust(d, 344, b - 228, OCHRE, 10); hline(d, 12, b, 388, NAVY, 2); y = b + 28
for i, s in enumerate(("\u201cIt did not happen.\u201d", "\u201cIt was an act of God.\u201d (the first statement)", "\u201cIt was not so bad.\u201d", "\u201cIt has been mended.\u201d", "\u201cWe failed them.\u201d (the second statement)"), 1): d.text(20, y, str(i), 15, 1, OCHRE, 20); d.text(42, y, s, 14.5, i in (2, 5), NAVY if i in (2, 5) else INK, 340); y += 25
end(d, y)

d = D("the-smaller-question", "Ask a smaller question"); y = d.y + 6
for w, q, a, k, g in ((360, "\u201cHow many have been built?\u201d", "\u201cEducation is the bedrock\u2026\u201d", "No reply.", 0), (236, "\u201cHow many toilets?\u201d", "\u201cThere were no records at all.\u201d", "No reply, but a claim that can be checked.", 0), (170, "\u201cMore than fifty?\u201d", "\u201cForty-one schools. The rest are in court on the ninth.\u201d", "A reply.", 1)):
    d.add(R(20, y, w, 34, GOLD if g else STEEL, 0, NAVY, 1.3)); d.text(32, y + 22, q, 14.5, 1, NAVY, w - 14); z = d.text(36, y + 56, a, 14.5, 0, INK, 344); z = d.text(36, z + 1, k, 14.5, 1, OCHRE if g else MUTED, 344); y = z + 12
end(d, y - 6)

d = D("two-hours-and-five-sentences", "What ended the shouting?"); y = d.y + 6
d.add(R(20, y, 360, 34, RED, 0, NAVY, 1.3)); d.text(200, y + 22, "\u201cGreat is Diana of the Ephesians!\u201d", 15, 1, WHITE, 340, "middle"); d.text(20, y + 54, "about two hours", 14, 0, MUTED); y += 86
end(d, notes(d, y, "He honours what they love.", "He corrects a fact: \u201cneither robbers of churches, nor yet blasphemers\u201d.", "He points to a door: \u201cthe law is open\u201d.", "He names a danger: \u201cwe are in danger to be called in question\u201d.", "He sends them home.", size=15) - 4, "Not one insult in it.")

d = D("the-shrinking-double", "Doubled?"); y = d.y + 4
y = bars(d, y, (("Three years ago", 120, STEEL, "\u20a6120 million"), ("This year, on paper", 250, STEEL, "\u20a6250m"), ("This year, at the old prices", 139, GOLD, "\u20a6139 million")), top=270, h=30)
end(d, y + 2, "Prices rose by 80 per cent: 250 \u00f7 1.8 = 139. That is about a sixth more. Last year, 61 per cent of the money was released.")

d = D("can-anyone-answer", "Can a citizen still disagree?"); y = d.y + 14
for i, (t, s) in enumerate((("Shared ceremony", "a prayer at a memorial"), ("Witness", "\u201cI pray for this city.\u201d"), ("Moral argument", "\u201cEach prisoner bears God\u2019s image.\u201d"), ("Identity signal", "\u201cVote for your brother in the faith.\u201d"), ("Divine endorsement", "\u201cGod has already chosen me.\u201d"), ("Curse", "\u201cTo oppose this is to fight God.\u201d"))):
    c = (GOLD, GOLD, GOLD, CREAM, RED, RED)[i]; w = (330, 330, 330, 180, 40, 40)[i]; d.text(20, y, t, 15, 1, NAVY, 180); d.text(20, y + 20, s, 14.5, 0, INK, 360); d.add(R(20, y + 28, 360, 9, WHITE, 0, "#aab4c0", 1) + R(20, y + 28, w * 360 / 330 if i < 3 else w, 9, c, 0, NAVY, 1)); y += 64
end(d, y - 6, "The bar: how much room is left for someone who says no.")

d = D("wide-or-deep", "Wide, or deep?"); y = d.y + 4; b = y + 220
d.add(P(f"M56 {y}V{b}H384", s=NAVY, sw=1.6)); d.text(62, y + 12, "hours on each text", 13.5, 0, MUTED, 180); d.text(384, b + 20, "number of texts", 13.5, 0, MUTED, 180, "end")
for v in (1, 5, 10): d.text(56 + v * 30, b + 20 if v < 6 else b + 20, "" if v == 10 else str(v), 13.5, 0, INK, 30, "middle")
d.add(R(72, y + 34, 80, 62, STEEL, 0, NAVY, 1.4) + R(262, b - 60, 114, 44, CREAM, 0, NAVY, 1.4)); d.text(112, y + 60, "close", 14.5, 1, NAVY, 76, "middle"); d.text(112, y + 78, "reading", 14.5, 1, NAVY, 76, "middle"); d.text(319, b - 33, "coding ten", 14.5, 1, NAVY, 106, "middle")
d.add(f'<path d="M262 {b-44}C190 {b-60} 170 {y+130} 150 {y+102}" fill="none" stroke="{GOLD}" stroke-width="3.4" stroke-dasharray="7 5"/>'); d.arrow(f"M156 {y+112}L148 {y+99}"); d.text(196, y + 78, "both: code ten, then read two closely", 14, 0, INK, 180); end(d, b + 48)

d = D("thirteen-hundred-words", "Room for 1,300 words"); y = d.y + 4
for s, n, c in (("Opening", 150, CREAM), ("Method and position", 120, CREAM), ("Description", 250, STEEL), ("Analysis: two or three findings", 500, GOLD), ("What does not fit; limits", 130, RED), ("Conclusion", 150, CREAM)):
    h = n * .27; d.add(R(20, y, 290, h, c, 0, NAVY, 1.3)); d.text(34, y + h / 2 + 5, s, 15, 1, WHITE if c == RED else NAVY, 262); d.text(324, y + h / 2 + 5, str(n), 16, 1, OCHRE, 50); y += h
end(d, y + 24, "Red: the part that writers are most tempted to leave out.")

d = D("seven-gates", "Seven gates before you publish"); y = d.y + 14; d.add(P(f"M40 {y-8}V{y+7*46-30}", s=GOLD, sw=5))
for i, (t, s) in enumerate((("Accuracy", "Checked against the full text?"), ("Fairness", "Has the other side read it?"), ("Reply", "Were they asked?"), ("Law", "Could it break one?"), ("Safety", "Could it harm anybody?"), ("Timing", "Will it help people to judge?"), ("Purpose", "Am I settling a score?")), 1):
    d.add(P(f"M22 {y+6}V{y-14}H58V{y+6}", s=NAVY, sw=2.4) + C(40, y - 2, 10.5, WHITE, NAVY)); d.text(40, y + 3, str(i), 14, 1, NAVY, 20, "middle"); d.text(74, y + 3, t, 15.5, 1, NAVY, 90); d.text(168, y + 3, s, 14.5, 0, INK, 220); y += 46
end(d, y - 14)
