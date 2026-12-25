"""Lesson pictures for Argumentative and Persuasive Essays. Run: python3 scripts/drawings/argumentative-and-persuasive-essays.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("argumentative-and-persuasive-essays")

d = D("five-words-to-lose", "Where the reader stops listening"); y = d.y
y = sheet(d, y, "The {h1:useless} council has {h2:again} shown its {h3:wickedness} by abandoning our road. {h4:These people} {h5:don\u2019t care about anybody.}", 16, head="A letter to the newspaper")
end(d, notes(d, y + 4, "An insult, before any fact", "A grudge, with no date", "A charge that nobody can check", "Contempt", "Not true; one kind official defeats it"), "Take the five away, and ask what the letter says. It says that a road has been abandoned.")

d = D("narrowing-the-thesis", "Narrowing a thesis"); y = d.y + 6
for w, h, s, n, f in ((360, 46, "Examination malpractice is bad.", "Nobody disagrees. Nothing to write.", WHITE), (320, 46, "Malpractice harms students.", "True, but how, and which students?", MIST), (280, 64, "Schools that help candidates cheat harm those candidates most.", "Now somebody will argue.", STEEL), (240, 64, "So parents should refuse \u201cspecial centres\u201d for WAEC.", "And somebody could act.", GOLD)): X = 200 - w / 2; d.add(R(X, y, w, h, f, 0, NAVY, 1.4)); d.text(200, y + (28 if h < 50 else 27), s, 14.5, 1, NAVY, w - 18, "middle"); d.text(200, y + h + 20, n, 14, 0, MUTED, 360, "middle"); y += h + 38
end(d, y + 4, "Narrow the claim until one real person on your street would say, \u201cI don\u2019t agree.\u201d")

d = D("the-readers-who-can-move", "Which readers can move?"); y = d.y + 8
for s, v, c in (("Hostile", 15, MIST), ("Sceptical", 25, GOLD), ("Undecided", 30, GOLD), ("Leaning to you", 20, GOLD), ("Convinced", 10, MIST)): d.text(20, y + 20, s, 15, c == GOLD, NAVY, 120); d.add(R(136, y, v * 6.6, 30, c, 0, NAVY, 1.2)); d.text(144 + v * 6.6, y + 21, str(v), 16, 1, NAVY, 40); y += 42
end(d, y + 14, "75 of the 100 might move. Most angry letters are written to the first bar, and applauded by the last.")

d = D("who-was-asked", "240 pupils: who was asked?"); y = d.y + 14
for k, (h, f) in enumerate((("Three prefects, from the front row", lambda i, j: j == 0 and 10 <= i <= 12), ("Every tenth name in the register", lambda i, j: (j * 24 + i) % 10 == 3))):
    d.text(20, y, h, 15, 1, NAVY); y += 18
    for j in range(10): [d.add(C(26 + i * 15.1, y + j * 11.5, 4.6, ((RED, GOLD)[k] if f(i, j) else WHITE), GREY if not f(i, j) else NAVY)) for i in range(24)]
    y += 150
end(d, y - 8, "The first asked 3 and the second 24. The second is better mostly because of who they are.")

d = D("the-bridge", "The plank nobody mentions"); y = d.y + 10
d.add(R(20, y, 150, 100, MIST, 0, NAVY, 1.4)); d.text(95, y + 24, "Evidence", 15, 1, NAVY, 140, "middle"); d.text(95, y + 47, "It is the only road to three schools and a clinic.", 14.5, 0, INK, 134, "middle")
d.add(R(230, y, 150, 100, MIST, 0, NAVY, 1.4)); d.text(305, y + 24, "Claim", 15, 1, NAVY, 140, "middle"); d.text(305, y + 47, "The council should repair it this year.", 14.5, 0, INK, 134, "middle")
d.arrow(f"M174 {y+50}H226"); d.add(P(f"M200 {y+58}V{y+128}", s=NAVY, sw=1.4)); d.add(R(60, y + 128, 280, 74, GOLD, 0, NAVY, 1.6)); d.text(200, y + 152, "The warrant", 15, 1, NAVY, 260, "middle"); d.text(200, y + 175, "The only road to a school or a clinic should be mended before other roads.", 14.5, 0, INK, 264, "middle")
end(d, y + 232, "If your reader shrugs at the gold box, more evidence about the road will not help. Defend the box.")

d = D("is-the-objection-true", "Four ways to answer"); y = d.y + 6
def bx(x, y, w, h, t, s, f): d.add(R(x, y, w, h, f, 0, NAVY, 1.4)); d.text(x + w / 2, y + 23, t, 15, 1, WHITE if f == NAVY else NAVY, w - 10, "middle"); s and d.text(x + w / 2, y + 45, s, 14, 0, INK, w - 14, "middle")
bx(90, y, 220, 38, "Is the objection true?", "", NAVY); d.arrow(f"M120 {y+40}V{y+76}"); d.text(110, y + 62, "no", 14, 0, MUTED, 30, "end"); d.arrow(f"M280 {y+40}V{y+76}"); d.text(290, y + 62, "yes, or partly", 14, 0, MUTED, 110)
bx(20, y + 80, 160, 82, "REFUTE", "Show the better evidence.", STEEL); bx(20, y + 176, 160, 82, "REFRAME", "if it answers what you did not say", STEEL)
bx(210, y + 80, 170, 58, "Can the plan be changed?", "", NAVY); d.arrow(f"M295 {y+140}V{y+172}"); d.text(305, y + 162, "yes", 14, 0, MUTED, 40)
bx(210, y + 176, 170, 82, "ADAPT", "\u201cThat is why the plan includes\u2026\u201d", GOLD); d.arrow(f"M295 {y+260}V{y+292}"); d.text(305, y + 281, "no", 14, 0, MUTED, 40); bx(210, y + 296, 170, 82, "OUTWEIGH", "\u201cTrue. Even so, we gain more.\u201d", GOLD)
end(d, y + 408, "The two gold answers begin by agreeing. They usually persuade more people than the other two.")

d = D("not-only-two", "Not only two choices"); y = d.y + 14
d.add(P(f"M34 {y}V{y+330}", s=NAVY, sw=2))
for i, s in enumerate(("Ban all phones", "Keep them at the gate until closing", "Switched off, in bags", "Allowed after lessons", "Allowed in one class, for research", "A trial for one term", "Accept failure")): e = i in (0, 6); d.add(C(34, y + i * 55, 11, RED if e else GOLD, NAVY)); d.text(58, y + i * 55 + 5, s, 16, 1 if e else 0, RED if e else INK, 320)
end(d, y + 372, "The speaker showed you only the red ones. A false dilemma is mended by counting.")

d = D("three-appeals-marked", "Three appeals in one paragraph"); y = d.y
y = sheet(d, y, "{h1:I have recorded every incident reported to us this year.} Station Road is unlit for most of its length, and {h2:most of the incidents happened there after dark.} Many of those affected are {h3:women returning from the market at night with the day\u2019s takings.} {h4:Lighting the road would protect them.}", 15.5)
end(d, notes(d, y + 4, "Character: he has kept a record", "Reason, with evidence", "Emotion: we can see them", "Reason: the claim itself"), "Notice that number 3 contains no emotional word at all.")

d = D("three-months-of-twelve", "\u201cAttendance has doubled!\u201d"); y = d.y + 14; ys = y
pts = list(enumerate((160, 158, 150, 128, 100, 80, 110, 140, 160, 157, 156, 155), 1)); X0 = lambda v: 48 + (v - 1) / 11 * 324
d.add(R(X0(6), y, X0(9) - X0(6), 190, CREAM)); y, _, _ = line(d, y, pts, [(1, "Jan"), (3, "Mar"), (6, "Jun"), (9, "Sep"), (12, "Dec")], h=190, xr=(1, 12), yr=(0, 200), ylab=((0, "0"), (100, "100"), (200, "200")))
d.text((X0(6) + X0(9)) / 2, ys + 20, "the poster", 13.5, 1, OCHRE, 96, "middle"); end(d, y + 6, "From June to September it doubled: 80 to 160. From January to December it fell: 160 to 155. Tell both.")

d = D("the-shares-of-an-essay", "A thousand words, two shapes"); y = d.y + 18
for i, (h, r) in enumerate((("Classical", (("Introduction", 100), ("Background", 100), ("Reasons", 500), ("Answers", 200), ("Conclusion", 100))), ("Rogerian", (("Shared problem", 150), ("Their view", 250), ("My view", 250), ("What they gain", 200), ("A way forward", 150))))):
    X = 20 + i * 188; d.text(X, y, h, 15, 1, NAVY, 170); q = y + 14
    for j, (s, v) in enumerate(r): H = v * .36; d.add(R(X, q, 172, H, (MIST, STEEL, GOLD, STEEL, MIST)[j] if i == 0 else (MIST, GOLD, STEEL, STEEL, MIST)[j], 0, NAVY, 1.2)); d.text(X + 10, q + H / 2 + 5, s, 14.5, 0, NAVY, 130); d.text(X + 164, q + H / 2 + 5, str(v), 14, 1, NAVY, 40, "end"); q += H
end(d, y + 402, "In the second, the other person speaks before you do, and gets as many words. (Rough shares.)")

d = D("a-strong-ending", "Four jobs for an ending"); y = d.y
y = sheet(d, y, "{h1:Licensing would} {h2:keep young riders in honest work, give residents a way to the market and the hospital, and give the council the safety controls} that the ban was meant to provide. {h3:A ban that leaves people stranded is not the only way to make roads safe.} {h4:Councillors should debate a licensing bye-law at their next session.}", 15.5)
end(d, notes(d, y + 4, "The thesis, in fresh words", "The reasons, gathered into a three", "What is at stake", "Who should do what, and when"))

d = D("forty-five-minutes", "Forty-five minutes"); y = d.y + 8; x = 20
for s, m, f in (("Read", 5, GOLD), ("Plan", 5, GOLD), ("Write", 28, STEEL), ("Check", 7, MIST)): w = m * 8; d.add(R(x, y, w, 60, f, 0, NAVY, 1.4)); d.text(x + w / 2, y + 28, s, 13.5, 1, NAVY, w + 6, "middle"); d.text(x + w / 2, y + 48, str(m), 15, 1, NAVY, w, "middle"); x += w
d.add(P(f"M100 {y+64}L20 {y+92}M324 {y+64}L380 {y+92}", s=GREY, sw=1.2)); y += 92; x = 20
for s, m, f in (("Open", 4, MIST), ("Reasons", 14, STEEL), ("Objection, answer", 6, STEEL), ("End", 4, MIST)): w = m * 360 / 28; d.add(R(x, y, w, 68, f, 0, NAVY, 1.4)); d.text(x + w / 2, y + 24, s, 13.5, 1, NAVY, w - 2, "middle"); d.text(x + w / 2, y + 60, str(m), 15, 1, NAVY, w, "middle"); x += w
end(d, y + 98, "Minutes. The gold ten look like idleness to the candidate at the next desk. (Adjust to the time you have.)")
