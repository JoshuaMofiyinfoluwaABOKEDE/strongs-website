"""Lesson pictures for Introduction to Writing. Run: python3 scripts/drawings/introduction-to-writing-becoming-a-writer.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("introduction-to-writing-becoming-a-writer")

d = D("how-far-words-travel", "Who knew about the new time?"); y = d.y + 6
for h, n in (("Announced once, in church", 17), ("Written down, and passed on", 38)):
    d.text(20, y + 6, h, 15, 1, NAVY); d.text(380, y + 6, f"{n} of 40", 14.5, 1, OCHRE, 90, "end"); y += 18
    for i in range(40): d.add(R(20 + i % 20 * 18.1, y + i // 20 * 18.1, 15, 15, GOLD if i < n else WHITE, 0, NAVY, .9))
    y += 62
end(d, y - 6, "Each square is one family. The voice reached those who were there. The note reached the others. (Invented figures.)")

d = D("four-doors-into-one-event", "One science fair, four ways in"); y = d.y
for h, s in (("To inform", "The annual science fair was held on {h:12 March} in the school hall. {h:Forty projects} were displayed \u2026"), ("To persuade", "Parents, {h:come and see} what your children have built."), ("To express", "{h:I had never felt so proud} as when my small solar oven finally boiled water \u2026"), ("To tell a story", "Kemi stared at the dead circuit board. {h:Ten minutes until the judges arrived} \u2026")): y = sheet(d, y, s, 15, head=h) - 14
end(d, y + 14, "Which would you read first? Which would a parent need?")

d = D("one-notice-one-reader", "Two notices, one grandmother"); y = d.y
y = sheet(d, y, "A {r:comprehensive} medical {r:screening exercise} shall be {r:undertaken in collaboration with} healthcare {r:partners.}", 16, head="First draft")
y = sheet(d, y, "{h:Free} health check {h:this Sunday after service,} in the church hall. Check your {h:blood pressure, sugar and eyes.} {h:Bring your family.}", 17, head="On the door")
end(d, y, "Red: words that she would have to ask about. Gold: words that she can use.")

d = D("franklins-seven-steps", "What Franklin did"); y = d.y + 14; s = ("Read it over and over", "Made short hints of each sentence", "Put them away for a few days", "Wrote it again, without looking", "Compared the two", "Corrected his faults", "Another time: mixed up the hints, and found the best order")
for i, t in enumerate(s, 1):
    if i < 7: d.add(P(f"M36 {y:g}v44", s=NAVY, sw=1.6))
    if i == 5: d.add(R(60, y - 18, 320, 36, GOLD, 0, NAVY, 1))
    d.dot(36, y, i, r=14); d.text(70, y + 5, t, 15, i == 5, NAVY if i == 5 else INK, 308); y += 44
end(d, y + 16, "Step 5 is where the learning is. Without it, he would only have been copying.")

d = D("two-hundred-words-a-day", "Two hundred words a day"); y = d.y + 14
y1, X, Y = line(d, y, [(i, i * 1400) for i in range(9)], [(i, str(i)) for i in range(0, 9, 2)], 200, (0, 8.2), (0, 12000), ((4000, "4,000"), (8000, "8,000"), (12000, "12,000")), OCHRE, 62, 372)
line(d, y, ((0, 0), (1, 0), (2, 3000), (3, 3000), (4, 3000), (5, 3000), (6, 4500), (7, 4500), (8, 4500)), (), 200, (0, 8.2), (0, 12000), (), RED, 62, 372, 0)
d.text(74, y + 56, "200 words, every evening", 14, 1, OCHRE, 150); d.text(372, y + 172, "free Saturdays", 14, 1, RED, 140, "end"); d.text(217, y1 - 4, "week", 13, 0, MUTED, 80, "middle")
end(d, y1 + 24, "There were eight Saturdays. Two of them turned out to be free. (Invented figures.)")

d = D("one-page-four-pieces", "One page, four pieces"); y = d.y
y = sheet(d, y, "{b1:Conductor} shouting \u2018Oshodi, enter with your change!\u2019 / {b2:Woman} selling roasted corn: same junction for 30 years / {b3:Why} do my friends fear public speaking? / {b4:Moses,} \u2018slow of speech\u2019 (Exodus 4:10)", 15.5, head="Tuesday")
end(d, notes(d, y + 4, "a sketch of a bus at seven in the morning", "a profile: thirty years at one junction", "a short article, with three things to try", "a devotional for somebody who has to speak on Sunday", size=14.5), "None of these was an idea on Tuesday. They were only things that he had not let go.")

d = D("where-bisis-time-went", "Where Bisi\u2019s three hours went"); y = d.y + 6; x = 20; ps = ((35, "Prepare", "asked who would read it", MIST), (15, "Plan", "five lines", STEEL), (40, "Draft", "620 rough words", GOLD), (60, "Revise", "cut, moved, asked again", STEEL), (30, "Edit", "tenses and two spellings", MIST))
for n, h, s, c in ps: d.add(R(x, y, n * 2, 48, c, 0, NAVY, 1.2)); d.text(x + n, y + 30, str(n), 14.5, 1, NAVY, 60, "middle"); x += n * 2
y += 78
for n, h, s, c in ps: d.add(R(20, y - 12, 14, 14, c, 0, NAVY, 1)); d.text(42, y, h, 14.5, 1, NAVY, 80); d.text(116, y, s, 14, 0, INK, 264); y += 26
end(d, y + 6, "Minutes. If you allow time only for the gold part, you will hand in a first draft. (Invented figures.)")

d = D("what-each-word-did", "What did each word do?"); y = d.y
y = sheet(d, y, "{x:It is hereby brought to the notice of all} {h:students} {x:that due to the fact that there has been an occurrence of} {h:misuse} {x:of the} {h:library} {x:facility, it has been decided that henceforth} {h:borrowing} {x:will be subject to the presentation of} {h:identity cards.}", 15.5, head="Before: 43 words")
y = sheet(d, y, "Some students have misused the library. From Monday, you must show your ID card to borrow a book.", 17, head="After: 18 words")
end(d, y, "Read only the gold words in the first. The whole message was in there, trying to get out.")

d = D("the-same-news-to-three-people", "One piece of news, three readers"); y = d.y
for h, s in (("To the principal", "Dear Sir, {b:I regret to inform you} that I will be unable to attend \u2026 as I will be writing my {h:WAEC practical} examination at that time."), ("To her class teacher", "Good afternoon, Ma. {b:I\u2019m sorry} I won\u2019t be at prize-giving on Friday because my {h:WAEC practical} is at the same time."), ("To a friend", "{b:Hey!} Can\u2019t make prize-giving on Friday, {h:WAEC practical} clashes.")): y = sheet(d, y, s, 15, head=h) - 12
end(d, y + 12, "Gold: the fact, which never moves. Bold: the first words, which always do.")

d = D("what-two-readers-saw", "Where two readers stopped"); y = d.y + 20
d.text(56, y - 6, "Reader 1", 13.5, 1, NAVY, 80, "middle"); d.text(344, y - 6, "Reader 2", 13.5, 1, NAVY, 80, "middle"); d.add(R(96, y + 4, 208, 262, WHITE, 0, NAVY, 1.4))
for i in range(6):
    b = y + 14 + i * 42; g = i in (0, 2)
    if g: d.add(R(102, b - 4, 196, 38, CREAM))
    d.text(110, b + 20, str(i + 1), 13.5, 1, NAVY)
    for k in range(3): d.add(R(130, b + 4 + k * 9, 158 if k < 2 else 100, 3.5, "#aeb9c6"))
    for x, st in ((56, (0, 2)), (344, (0, 2, 4))): i in st and d.add(C(x, b + 15, 11, GOLD if g else WHITE, NAVY) + P(f"M{x-4:g} {b+11:g}l8 8m0 -8l-8 8", s=NAVY, sw=1.8))
end(d, y + 294, "Paragraph 5 may be a matter of taste. Paragraphs 1 and 3 are not.")

d = D("five-words-for-thin", "Five words for thin"); y = d.y + 10
d.add(P(f"M34 {y:g}v232", s=NAVY, sw=1.6))
for i, (w, s) in enumerate((("slender", "thin, and graceful"), ("slim", "thin, and it suits you"), ("thin", "only a fact"), ("skinny", "too thin, and rather rude"), ("gaunt", "thin from hunger, illness or grief"))): yy = y + 12 + i * 50; d.add(C(34, yy, 8, GOLD if i < 2 else WHITE if i == 2 else RED, NAVY)); d.text(58, yy + 5.5, w, 17, 1, NAVY, 90); d.text(148, yy + 5, s, 14, 0, INK, 236)
end(d, y + 252, "A thesaurus prints them side by side. Your reader hears five different sentences.")

d = D("whose-words-are-these", "Whose words are these?"); y = d.y + 6
for s, a, g in (("Copied, and no name", "Taken.", 0), ("A few words changed, and no name", "Still taken.", 0), ("In quotation marks, with the name", "Honest.", 1), ("In my own words, with the name", "Honest.", 1)): d.add(R(20, y, 360, 58, GOLD if g else WHITE, 0, NAVY if g else RED, 1.3)); d.text(34, y + 24, s, 15, 0, INK, 336); d.text(34, y + 46, a, 14.5, 1, NAVY if g else RED, 336); y += 64
end(d, y + 14, "The name costs you four words. It tells the reader that you can be trusted with the rest.")
