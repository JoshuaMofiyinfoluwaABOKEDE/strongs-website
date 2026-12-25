"""Lesson pictures for Opinion Writing. Run: python3 scripts/drawings/opinion-writing-op-eds-and-letters-to-the-editor.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("opinion-writing-op-eds-and-letters-to-the-editor")

d = D("how-long-is-each", "How long, and how soon?"); y = d.y + 6; k = .36
for t, a, b, m, s in (("Letter to the editor", 150, 300, 30, "the point: second sentence"), ("Editorial", 300, 700, 70, "the point: first paragraph"), ("Op-ed", 600, 900, 130, "the point: by the third or fourth paragraph")):
    d.text(20, y + 6, t, 15.5, 1, NAVY, 220); d.text(380, y + 6, f"{a}\u2013{b} words", 14.5, 0, INK, 160, "end"); d.add(R(20, y + 16, b * k, 26, MIST, 0, NAVY, 1) + R(20, y + 16, a * k, 26, STEEL, 0, NAVY, 1.2) + R(20 + m * k - 4, y + 10, 8, 38, GOLD, 0, NAVY, 1.2)); d.text(20, y + 64, s, 14, 0, INK); y += 92
end(d, y - 8, "Gold: where the argument should have arrived.")

d = D("from-topic-to-argument", "From a topic to an argument"); y = d.y + 4
for s, a, b, c, bo in (("Literacy", 0, 24, MIST, 0), ("Reading in primary school", 24, 48, STEEL, 0), ("The first years, in the language of home", 48, 72, STEEL, 0)): d.add(P(f"M{12+a} {y}H{388-a}L{388-b} {y+58}H{12+b}z", c, NAVY, 1.4)); d.text(200, y + 34, s, 15, 1, NAVY, 330 - 2 * b, "middle") if width(s, 15, 1) < 376 - 2 * b else d.text(200, y + 25, s, 14.5, 1, NAVY, 380 - 2 * b, "middle"); y += 62
d.add(R(72, y, 256, 98, GOLD, 0, NAVY, 1.5)); d.text(200, y + 26, "Give the first 30 minutes of each day to reading aloud, in the language pupils speak at home.", 15, 1, NAVY, 232, "middle"); end(d, y + 122, "Only the last one can be argued with.")

d = D("a-week-of-one-page", "A week of one opinion page"); y = d.y + 6; k = .24
for n, w, s in (("Mon", 720, ""), ("Tue", 810, ""), ("Wed", 690, ""), ("Thu", 760, ""), ("Fri", 1150, "a former minister"), ("Sat", 740, ""), ("Sun", 700, "")):
    d.text(20, y + 16, n, 14.5, 1, NAVY, 44); d.add(R(64, y, w * k, 22, GREY if w > 1000 else STEEL, 0, NAVY, 1.1)); d.text(72, y + 16.5, f"{w:,}", 14, 1, WHITE if w > 1000 else NAVY, 60)
    if s: d.text(130, y + 16.5, s, 14, 0, WHITE, 200)
    y += 30
d.add(P(f"M{64+750*k:g} {d.y}V{y}", s=GOLD, sw=3)); d.text(64 + 750 * k, y + 18, "aim here: 750", 14.5, 1, OCHRE, 140, "middle"); y += 46
end(d, notes(d, y, "Six of the seven begin with something that happened that week.", "Five are about one state.", "None is about sport.", size=14.5) - 6)

d = D("where-does-the-point-arrive", "When does the point arrive?"); y = d.y + 6; k = 9.2
for t, rows in (("The draft", ((11, 0), (11, 0), (10, 0), (24, 0))), ("The revision", ((13, 0), (13, 0), (7, 0), (21, 1)))):
    d.text(20, y + 8, t, 15.5, 1, NAVY); y += 18
    for n, g in rows: d.add(R(20, y, n * k, 22, GOLD if g else GREY if t == "The draft" else STEEL, 0, NAVY, 1.1)); d.text(28 + n * k, y + 16, "the argument" if g else f"{n} words", 14, g, OCHRE if g else INK, 120); y += 28
    y += 22
end(d, y - 6, "The draft uses 56 words and never says what should be done.")

d = D("seven-hundred-words", "A budget of 700 words"); y = d.y + 4
for s, n, c in (("Opening and argument", 120, CREAM), ("Reason one", 140, STEEL), ("Reason two", 140, STEEL), ("A development", 110, STEEL), ("The other side, answered", 110, GOLD), ("Ending", 80, CREAM)):
    h = n * .5; d.add(R(20, y, 290, h, c, 0, NAVY, 1.3)); d.text(34, y + h / 2 + 5, s, 15, 1, NAVY, 262); d.text(324, y + h / 2 + 5, str(n), 16, 1, OCHRE, 50); y += h
end(d, y + 24, "The heights are in proportion. Where would you put two paragraphs of history?")

d = D("the-ends-of-the-rope", "The two ends of the rope"); y = d.y + 4
d.add(R(20, y, 360, 66, CREAM, 0, NAVY, 1.5)); d.text(200, y + 27, "At 6 a.m., eleven-year-old Hauwa sets out on the four-kilometre walk to school.", 15, 0, INK, 336, "middle"); a = y + 66; b = a + 156
d.add(P(f"M44 {a}V{b}M356 {a}V{b}", s=GOLD, sw=4))
for i, s in enumerate(("the distance", "the girls who will stay at home", "the money", "a transport plan first")): d.text(200, a + 34 + i * 32, s, 14.5, 0, MUTED, 280, "middle")
d.add(R(20, b, 360, 46, CREAM, 0, NAVY, 1.5)); d.text(200, b + 29, "Hauwa\u2019s walk is long enough already.", 15.5, 1, NAVY, 336, "middle"); end(d, b + 70, "Read the two ends without the middle. They should still belong together.")

d = D("between-two-ditches", "Between two ditches"); y = d.y + 8
d.text(20, y + 4, "too weak", 14, 1, MUTED, 100); d.text(380, y + 4, "too strong", 14, 1, MUTED, 100, "end"); y += 34
for l, r, m in (("\u201cit might perhaps\u201d", "\u201cany fool can see\u201d", "\u201cthe plan should be paused\u201d"), ("no feeling at all", "fury", "anger, held in facts"), ("never says \u201cI\u201d", "\u201cI\u201d in every line", "\u201cI\u201d where you were there"), ("grants everything", "grants nothing", "grants what is true")):
    d.text(20, y, l, 13.5, 0, INK, 150); d.text(380, y, r, 13.5, 0, INK, 150, "end"); hline(d, 20, y + 16, 380, NAVY, 1.6); d.add(R(192, y + 8, 16, 16, GOLD, 0, NAVY, 1.3)); d.text(200, y + 43, m, 14.5, 1, NAVY, 300, "middle"); y += 76
end(d, y - 20)

import re as _re
draft = "It is important to note that at this point in time, there is a large number of young people in our society who are unemployed, and this is due to the fact that the educational system has not been able to equip them with the necessary skills that are required in order to be able to compete effectively in the labour market of today, which has become increasingly competitive.".split()
gold_d = set("young people unemployed educational system has not equip them skills compete labour market competitive.".split()) ; gold_n = 0
d = D("from-seventy-to-thirty-two", f"From {len(draft)} words to 32"); y = d.y + 8
def grid(y, marks):
    for i, g in enumerate(marks): d.add(R(20 + i % 16 * 22.6, y + i // 16 * 22.6, 18, 18, GOLD if g else "#d5dbe2", 0, NAVY, .9))
    return y + (len(marks) + 15) // 16 * 22.6
d.text(20, y, "The draft", 15, 1, NAVY); y = grid(y + 10, [w.strip(",") in gold_d for w in draft]) + 26
d.text(20, y, "The revision", 15, 1, NAVY); y = grid(y + 10, [w not in ("a", "if", "or", "the") for w in "Millions of young Nigerians cannot find work. Many left school without the skills employers want. A degree certificate means little if its holder cannot write a clear report or use a spreadsheet.".split()]) + 24
end(d, key(d, y, (GOLD, "words that say something"), ("#d5dbe2", "words that introduce, repeat or join")) - 8)

d = D("what-can-you-stand-behind", "What can you stand behind?"); y = d.y
y = sheet(d, y, "{h1:In March, the ward council approved \u20a64.5 million for repairing the Oke-Odo borehole.} Six months later, {h2:the borehole is still broken,} and the council {h3:has published no account} of how the money was spent. \u2026 {h4:The council should publish the accounts now.}", 15)
end(d, notes(d, y + 6, "A record: the minutes say so.", "Anyone can go and look.", "Something missing: ask for it, in writing, first.", "An opinion, resting on 1, 2 and 3.", size=14.5) - 6)

d = D("one-letter-four-parts", "A letter in four parts"); y = d.y
y = sheet(d, y, "{h1:Your report on \u2018Rains wash away Ilesa road\u2019 (14 June)} rightly highlights the damage. But {h2:it misses the cause local residents know well:} the drainage channels {h3:were filled in by roadside construction two years ago.} \u2026 {h4:Otherwise, it will pay twice for the same road.}", 15)
end(d, notes(d, y + 6, "Reference: which article, which day", "Point: one, and only one", "Support: what the paper did not know", "Close: what will happen if nobody listens", size=14.5) - 6)

d = D("faradays-card", "Faraday\u2019s white card"); y = d.y + 20; s = y + 74
d.add(R(20, s, 216, 130, "#a08a63", 0, NAVY, 1.3)); d.add(f'<g transform="rotate(14 128 {s})"><rect x="102" y="{s-56}" width="52" height="58" fill="#fff" stroke="{NAVY}" stroke-width="1.5"/><path d="M102 {s+2}V{s+52}H154V{s+2}" fill="none" stroke="#7d6a48" stroke-width="1.2" stroke-dasharray="4 4"/></g>'); hline(d, 20, s, 236, NAVY, 2)
d.text(176, s - 36, "still dry", 14, 0, INK, 64); d.text(128, s + 92, "under water:", 14, 1, WHITE, 180, "middle"); d.text(128, s + 111, "it cannot be seen", 14, 1, WHITE, 200, "middle")
d.text(252, y, "He tried it at", 14.5, 1, NAVY, 140); [d.text(252, y + 24 + i * 34, t, 14, 0, INK, 134) for i, t in enumerate(("St Paul\u2019s Wharf", "Blackfriars Bridge", "Temple Wharf", "Southwark Bridge", "Hungerford"))]
end(d, s + 156, "Bright sunshine, 7 July 1855. The lower edge was gone before the upper edge was wet.")

d = D("should-i-reply", "Should I reply?"); y = d.y + 4
for q, a, b in (("Have I read all of it?", "No", "Read it."), ("Is a fact wrong?", "Yes", "Send two sentences, with proof."), ("Have I anything new to add?", "No", "Say nothing."), ("Am I still angry?", "Yes", "Wait until tomorrow.")):
    d.add(R(20, y, 172, 48, CREAM, 0, NAVY, 1.4)); ls = d.lines(q, 14.5, 1, 154); d.text(106, y + 30 - (len(ls) - 1) * 9.5, q, 14.5, 1, NAVY, 154, "middle"); d.arrow(f"M194 {y+24}H248"); d.text(220, y + 17, a, 13.5, 1, OCHRE, 40, "middle"); d.text(256, y + (29 if width(b, 14.5) < 128 else 20), b, 14.5, 0, INK, 132)
    d.arrow(f"M106 {y+50}V{y+72}"); y += 76
d.add(R(20, y, 172, 42, GOLD, 0, NAVY, 1.5)); d.text(106, y + 27, "Write the letter.", 15.5, 1, NAVY, 160, "middle"); end(d, y + 56)

d = D("what-the-estate-can-check", "Can the neighbours check it?"); y = d.y
y = sheet(d, y, "{h1:Three times this month, the main gate has been left unattended after 10 p.m.} \u2026 {h2:the same six people have carried it for a year.} \u2026 {h3:every household should take one night a quarter.} \u2026 {h4:the general meeting on 2 August.} Please come and vote.", 15)
end(d, notes(d, y + 6, "Seen: ask the night rota.", "Counted: the six names are on it.", "To do: small, and the same for all.", "When: put it in your diary.", size=14.5) - 6)

d = D("when-to-send", "Work back from the date"); y = d.y + 16; xs = [44, 102, 218, 296, 334] ; X = lambda t: 40 + (t - 5) * 38
d.add(R(X(12), y - 8, 388 - X(12), 40, "#eadada")); hline(d, 20, y + 12, 388, NAVY, 2)
for t, n in ((5, 1), (6, 2), (9, 3), (11, 4), (12, 5)): d.add(C(X(t), y + 12, 11.5, GOLD if n == 5 else WHITE, NAVY)); d.text(X(t), y + 17, str(n), 14, 1, NAVY, 20, "middle"); d.text(X(t), y + 46, str(t), 13.5, 0, INK, 30, "middle")
d.text(X(13.1), y + 62, "too late", 14, 1, RED, 70, "middle"); y += 92
for n, a, s in ((1, "Thu 5 June", "The draft is finished."), (2, "Fri 6", "Facts checked. A friend reads it."), (3, "Mon 9", "Sent to the first outlet."), (4, "Wed 11", "One polite follow-up."), (5, "Thu 12", "The council votes.")): d.text(20, y, str(n), 15, 1, OCHRE, 20); d.text(42, y, a, 14.5, 1, NAVY, 90); d.text(138, y, s, 14.5, 0, INK, 250); y += 26
end(d, y)

d = D("what-to-do-with-each", "Eight comments. Which need you?"); y = d.y + 6
for t, n, s, c in (("Abuse", 3, "Leave it.", GREY), ("Praise", 2, "Be thankful, and quiet.", STEEL), ("A misreading", 1, "Is my sentence unclear?", STEEL), ("A real point", 2, "Answer one; correct the other.", GOLD)):
    d.text(20, y + 10, t, 15.5, 1, NAVY, 130)
    for i in range(n): d.add(P(f"M{150+i*36} {y-8}h28v20h-16l-6 7v-7h-6z", c, NAVY, 1.2))
    d.text(20, y + 34, s, 14.5, 0, INK, 340); hline(d, 20, y + 48, 380, "#b8c0ca", .9); y += 74
end(d, y - 14)

d = D("same-facts-two-endings", "Two ways to end"); y = d.y
y = sheet(d, y, "\u201cOnce again, the governor has shown that he {r:cares nothing} for the people of the south \u2026 as {r:everyone from his tribe} has {r:always} done.\u201d", 15, head="Settling a score")
y = sheet(d, y - 8, "\u201c\u2026 {h1:the new maternity wing in the capital is a real achievement.} But {h2:the people of the southern villages need the same attention.} {h3:A transport plan for their children} would show that every part of the state matters.\u201d", 15, head="Just, and merciful")
end(d, notes(d, y, "What is good", "What is missing", "What would mend it", size=14.5) - 6)
