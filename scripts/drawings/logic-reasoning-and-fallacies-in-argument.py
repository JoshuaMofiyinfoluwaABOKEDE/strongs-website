"""Lesson pictures for Logic, Reasoning and Fallacies. Run: python3 scripts/drawings/logic-reasoning-and-fallacies-in-argument.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("logic-reasoning-and-fallacies-in-argument")

d = D("the-stadium-letter", "What holds the roof up?"); y = d.y + 4
d.add(P(f"M12 {y+66}L200 {y}L388 {y+66}z", STEEL, NAVY, 1.6)); d.text(200, y + 44, "Stop funding the stadium", 15, 1, NAVY, 230, "middle"); y += 66
for i, (a, dash) in enumerate((("Schools lack toilets and furniture", 0), ("The budget cannot do both", 1), ("Children\u2019s needs come first", 0))):
    x = 24 + i * 121; d.add(f'<rect x="{x}" y="{y}" width="110" height="150" fill="{WHITE if dash else CREAM}" stroke="{RED if dash else NAVY}" stroke-width="{2.2 if dash else 1.4}"' + (' stroke-dasharray="7 5"' if dash else "") + "/>"); d.text(x + 55, y + 34, str(i + 1), 17, 1, OCHRE, 40, "middle"); d.text(x + 55, y + 62, a, 14, 0, INK, 98, "middle")
hline(d, 12, y + 150, 388, NAVY, 2.2); end(d, y + 176, "Dashed: said, but not proved. This is where an opponent will push.")

d = D("inside-the-circle", "Is she in the choir?"); y = d.y + 6
for x, t, dx, dy, s in ((104, "Valid", -18, 22, "In the choir, so a member."), (296, "Not valid", 48, -16, "A member, so in the choir?")):
    c = y + 112; d.text(x, y + 8, t, 16, 1, NAVY if x < 200 else RED, 160, "middle"); d.add(C(x, c, 88, PALE, NAVY) + C(x - 12, c + 24, 44, STEEL, NAVY)); d.text(x, c - 58, "members", 14, 0, INK, 120, "middle"); d.text(x - 12, c + 52, "choir", 14, 0, INK, 60, "middle")
    d.add(C(x + dx, c + dy, 6, GOLD, NAVY)); d.text(x + dx + 2, c + dy - 11, "Ngozi", 13.5, 1, NAVY, 60, "middle"); d.text(x, c + 116, s, 14, 0, INK, 172, "middle")
end(d, y + 262)

d = D("below-the-water", "Above and below the line"); y = d.y + 4
d.add(R(110, y, 180, 74, CREAM, 0, NAVY, 1.4)); d.text(200, y + 28, "She is the most responsible pupil, so choose her.", 14.5, 0, INK, 164, "middle"); w = y + 74
d.add(R(12, w, 376, 176, "#dfe7ee") + R(50, w, 300, 146, WHITE, 0, NAVY, 1.4)); hline(d, 12, w, 388, ROYAL, 2.6)
d.text(200, w + 32, "The most responsible pupil should be captain.", 15.5, 1, NAVY, 270, "middle"); d.text(200, w + 88, "Being responsible matters more than being popular, or loud, or senior.", 14.5, 0, INK, 270, "middle")
end(d, w + 200, "Above: what was said. Below: what you must believe for it to work.")

d = D("who-wears-the-mask", "Who wears a mask at night?"); y = d.y + 4; c = y + 150
d.add(C(200, c, 148, PALE, NAVY)); d.text(200, y + 36, "everyone in a mask", 14.5, 1, NAVY, 170, "middle")
for x, q, r, s, f in ((128, c - 40, 42, "thieves", RED), (268, c - 34, 48, "night guards", STEEL), (140, c + 62, 48, "people in dust", STEEL), (244, c + 78, 40, "welders", STEEL)): d.add(C(x, q, r, f, NAVY)); ls = d.lines(s, 14, 1, r * 2 - 14); [d.text(x, q + 5 - (len(ls) - 1) * 9 + i * 18, l, 14, 1, WHITE if f == RED else NAVY, 90, "middle") for i, l in enumerate(ls)]
d.add(C(196, c - 20, 7, GOLD, NAVY)); d.text(196, c + 6, "him?", 14.5, 1, NAVY, 50, "middle"); end(d, c + 172, "We were told about all thieves. We were told nothing about all masks.")

d = D("four-moves", "Four moves, two of them safe"); y = d.y + 4
d.text(20, y + 6, "\u201cIf the borehole is broken, the tanks will be empty.\u201d", 15, 1, OCHRE); y += 48
end(d, table(d, y, ("You find", "You say", "Valid?"), (("It is broken.", "So the tanks are empty.", "{b:Yes}"), ("They are not empty.", "So it is not broken.", "{b:Yes}"), ("They are empty.", "So it is broken.", "{r:No:} the fuel may be finished."), ("It is not broken.", "So they are not empty.", "{r:No:} perhaps nobody pumped.")), (20, 138, 264), 14))

d = D("rule-facts-application", "Rule, facts, application, request"); y = d.y
y = sheet(d, y, "{h1:Any vehicle carrying schoolchildren must have a valid roadworthiness certificate.} {h2:Two of the school\u2019s three buses have certificates that expired in January.} {h3:The school is therefore operating them in breach of the regulations.} {h4:We ask that they be withdrawn until they are recertified.}", 15)
end(d, notes(d, y + 6, "Rule: what must be so", "Facts: what is so", "Application: put the two together", "Request: what should now happen", size=14.5) - 6)

d = D("the-seven-oclock-survey", "Who was asked?"); y = d.y + 4
for i in range(100): d.add(R(20 + i % 20 * 18.1, y + i // 20 * 18.1 + (0 if i < 20 else 12), 14.5, 14.5, GOLD if i < 20 else STEEL, 0, NAVY, .9))
y += 124; y = key(d, y, (GOLD, "20 who come at 7 a.m. All were asked."), (STEEL, "80 who come at 9 or 11. Nobody asked them.")) + 8
d.text(20, y, "The report: \u201c90% of the church wants an earlier service.\u201d", 15, 0, RED, 360); end(d, y + 50, "The fact: 18 of the 20 early risers do. (Invented figures.)")

d = D("the-method-of-difference", "Two rooms, one difference"); y = d.y + 4
y = table(d, y, ("", "Room A", "Room B"), (("Pupils", "50", "50"), ("Lesson", "at noon", "at noon"), ("Breakfast", "the same", "the same"), ("{b:Fan}", "{r:none}", "{i:working}"), ("What happened", "4 fainted", "nobody fainted")), (20, 150, 270), 15)
end(d, y, "Only one row is different before the last. Look there first, then test it: put a fan in Room A.")

d = D("which-explanation-fits", "Which explanation fits?"); y = d.y + 4
cs = (214, 284, 354)
for x, s in zip(cs, ("the new church", "time and children", "unhappy members")): d.text(x, y + 6, s, 13, 1, NAVY, 66, "middle")
y += 50; hline(d, 20, y - 10, 380, NAVY, 1.4)
for f, v in (("The drop began in March", (1, 2, 0)), ("Mostly young families", (0, 2, 0)), ("Giving fell less than numbers", (0, 2, 0)), ("The new church opened in February", (2, 0, 0))):
    z = d.text(20, y + 10, f, 14, 0, INK, 160)
    for x, k in zip(cs, v): d.add(f'<circle cx="{x}" cy="{y+16:g}" r="11" fill="{GOLD if k==2 else CREAM if k else WHITE}" stroke="{NAVY if k else "#aab4c0"}" stroke-width="1.5"/>')
    y = max(z, y + 36) + 4; hline(d, 20, y - 12, 380, "#b8c0ca", .9)
end(d, key(d, y + 14, (GOLD, "explains it well"), (CREAM, "explains it in part"), (WHITE, "does not explain it")), "The middle one leaves least outside. The first may still be part of the story.")

d = D("does-it-touch-the-question", "Does it touch the question?"); y = d.y + 6
d.add(R(282, y + 20, 106, 196, STEEL, 0, NAVY, 1.5)); d.text(335, y + 84, "The refuse should be moved from the stream", 14.5, 1, NAVY, 92, "middle")
for s, ok in (("Typhoid was recorded downstream.", 1), ("Rain washes refuse into the water.", 1), ("The speaker is young.", 0), ("He came only five years ago.", 0)):
    d.add(R(12, y, 176, 50, CREAM if ok else WHITE, 0, NAVY if ok else GREY, 1.3)); ls = d.lines(s, 14, 0, 160); d.text(20, y + 30 - (len(ls) - 1) * 9, s, 14, 0, INK, 160)
    if ok: d.arrow(f"M190 {y+25}H280")
    else: d.arrow(f"M190 {y+25}H228", 1, GREY); d.add(P(f"M238 {y+17}l14 16M252 {y+17}l-14 16", s=RED, sw=2.4))
    y += 60
end(d, y + 14, "All four statements are true. Only two of them bear on the refuse.")

d = D("how-sure-is-each-step", "How sure is each step?"); y = d.y + 4
for i, (s, v) in enumerate((("We allow drums", 100), ("and then guitars", 60), ("and then the hymns go", 36), ("and then it is a disco", 4))):
    d.text(20, y + 8, s, 15, 1 if not i else 0, NAVY if not i else INK, 250); d.add(R(20, y + 16, 300, 24, WHITE, 0, "#aab4c0", 1) + R(20, y + 16, 3 * v, 24, RED if i == 3 else STEEL, 0, NAVY, 1.1)); d.text(330, y + 34, f"{v} in 100", 14, 1, NAVY, 66); y += 58
end(d, y - 4, "Invented figures: 6 in 10, then 6 in 10 of those, then 1 in 10 of those. The first step may still need discussing. The last one hardly does.")

d = D("two-graphs-one-fact", "Two graphs, one fact"); y = d.y + 200
for x0, t, lo, k in ((20, "Scale starts at 90", 90, 75), (214, "Scale starts at 0", 0, 1.65)):
    d.text(x0 + 82, d.y + 10, t, 14.5, 1, NAVY, 170, "middle")
    for i, v in enumerate((91, 92)): h = (v - lo) * k; d.add(R(x0 + 14 + i * 72, y - h, 56, h, GOLD if i else STEEL, 0, NAVY, 1.3)); d.text(x0 + 42 + i * 72, y - h - 8, f"{v}%", 15, 1, NAVY, 60, "middle"); d.text(x0 + 42 + i * 72, y + 20, ("last year", "this year")[i], 13.5, 0, INK, 70, "middle")
    hline(d, x0, y, x0 + 164, NAVY, 2); d.text(x0 + 4, y - 4, "", 12)
end(d, y + 46, "Pass rates in one school. Left: \u201cresults have doubled!\u201d Right: one per cent.")

d = D("two-questions-four-answers", "Two questions, four answers"); y = d.y + 8
d.text(236, y + 4, "Does the conclusion follow?", 14.5, 1, NAVY, 280, "middle"); d.text(168, y + 28, "Yes", 15, 1, OCHRE, 60, "middle"); d.text(310, y + 28, "No", 15, 1, OCHRE, 60, "middle"); y += 38
d.text(20, y + 88, "Are the", 14.5, 1, NAVY, 76); d.text(20, y + 107, "premises", 14.5, 1, NAVY, 76); d.text(20, y + 126, "true?", 14.5, 1, NAVY, 76)
for i, (a, b) in enumerate((("Accept it.", "Look for the missing step."), ("Ask for better evidence.", "Begin again."))):
    d.text(88, y + 56 + i * 108 if not i else y + 180, ("Yes", "No")[i], 15, 1, OCHRE, 40, "end") if 0 else None
    for j, s in enumerate((a, b)): d.add(R(100 + j * 142, y + i * 108, 138, 104, GOLD if (i, j) == (0, 0) else STEEL if i + j == 1 else WHITE, 0, NAVY, 1.4)); d.text(169 + j * 142, y + i * 108 + 48, s, 15, 1, NAVY, 120, "middle")
d.text(60, y + 40, "Yes", 15, 1, OCHRE, 40, "middle"); d.text(60, y + 176, "No", 15, 1, OCHRE, 40, "middle"); end(d, y + 238, "An argument must pass both.")

d = D("four-parts-one-reply", "Four parts, one reply"); y = d.y
y = sheet(d, y, "{h1:I understand the concern. None of us wants it to become about titles rather than service.} {h2:But I don\u2019t think supporting the constitution means wanting power;} {h3:several of us who support it have said we won\u2019t stand for any office.} \u2026 {h4:Could we discuss that part at Sunday\u2019s meeting?}", 15)
end(d, notes(d, y + 6, "Acknowledge what is right in it.", "Restate the argument, fairly.", "Explain the problem, in plain words.", "Redirect to the real issue.", size=14.5) - 6)

d = D("the-map-of-the-argument", "Before the paragraphs"); y = d.y + 10
y = tree(d, y, ("Close the footbridge until it is repaired.", [("Two of its five beams are rotten.", [("Carpenter\u2019s report, 2 February. One beam not reached.", [])]), ("Children cross in crowds.", [("Counted on three mornings: 188, 204, 211.", [])]), ("Such a path should be closed.", [("The rule. Say it openly.", [])]), ("There is another way.", [("Station Road, 11 minutes longer.", [])]), ("Objection: Station Road is busy.", [("Answer: a warden, twice each day.", [])])]))
end(d, y + 6)
