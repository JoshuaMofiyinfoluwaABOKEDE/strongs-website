"""Lesson pictures for Writing Responsibly with AI Tools. Run: python3 scripts/drawings/writing-responsibly-with-ai-tools.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("writing-responsibly-with-ai-tools")
TICK = lambda x, y, c=NAVY: P(f"M{x-8:g} {y:g}l6 7l12 -15", s=c, sw=2.6)
CROSS = lambda x, y, c=RED: P(f"M{x-7:g} {y-7:g}l14 14m0 -14l-14 14", s=c, sw=2.6)

d = D("the-next-word", "\u201cThe pastor opened his\u2026\u201d"); y = d.y + 8
for s, v, c in (("Bible", 72, GOLD), ("eyes", 11, STEEL), ("mouth", 8, STEEL), ("umbrella", 2, STEEL), ("shop", 1, STEEL)):
    d.text(20, y + 21, s, 15.5, 1, NAVY, 80); d.add(R(104, y, max(3, v * 3.2), 30, c, 0, NAVY, 1.1)); d.text(112 + v * 3.2, y + 21, str(v), 14.5, 0, INK, 50); y += 42
end(d, y + 14, "How often each word might come next, out of 100. (Illustrative figures.) It was raining, and it was his umbrella. The tool could not have known that. It was not there.")

d = D("harm-and-checking", "How bad? How easy to check?"); y = d.y + 6
for i, c in enumerate((CREAM, WHITE, GOLD, CREAM)): d.add(R(20 + i % 2 * 180, y + 24 + i // 2 * 150, 180, 150, c, 0, NAVY, 1.1))
d.add(f'<rect x="201.5" y="{y+25.5}" width="177" height="147" fill="none" stroke="{RED}" stroke-width="3"/>')
d.text(20, y + 14, "GREAT HARM IF IT IS WRONG", 12.5, 1, MUTED, 360); d.text(20, y + 342, "LITTLE HARM", 12.5, 1, MUTED, 200)
for x, t, w, c in ((34, 58, "a date on a notice", NAVY), (34, 94, "a summary of a report that I have read", NAVY), (214, 58, "a dose for a child", RED), (214, 92, "a point of law", RED), (214, 126, "what a man said", RED), (34, 208, "ten titles", NAVY), (34, 242, "questions to ask", NAVY), (34, 276, "my spelling", NAVY), (214, 208, "is this funny?", NAVY), (214, 242, "a Hausa greeting", NAVY)): d.text(x, y + t, w, 14.5, 1, c, 158)
d.text(20, y + 362, "I can check it", 14, 1, NAVY, 170); d.text(380, y + 362, "I cannot check it", 14, 1, NAVY, 170, "end")
end(d, y + 390, "Bottom left: ask away. Top right: ask a person. For the other two, go slowly.")

d = D("five-questions-one-letter", "Five questions, two letters"); y = d.y + 6
d.text(262, y + 4, "Invented", 14, 1, NAVY, 80, "middle"); d.text(342, y + 4, "Real", 14, 1, NAVY, 76, "middle"); y += 14
for q, a, b in (("Do the rules allow it?", None, 1), ("Would I tell the reader?", 0, 1), ("Can I verify it?", 0, 1), ("Is everybody\u2019s privacy safe?", 1, 1), ("Will I grow by doing it?", 0, 1)):
    d.text(20, y + 27, q, 14.5, 0, INK, 200)
    for x, v in ((262, a), (342, b)): d.add(R(x - 38, y, 76, 42, GOLD if v else WHITE, 0, NAVY, 1.1)); v is None and d.text(x, y + 28, "?", 17, 1, NAVY, 30, "middle"); v is not None and d.add((TICK if v else CROSS)(x, y + 22))
    y += 46
end(d, y + 14, "A tick means that all is well. The invented widow\u2019s privacy is quite safe, for there is nobody there. That was the trouble with her.")

d = D("two-courses-two-rules", "Two courses, two rules"); y = d.y + 6
d.text(256, y + 4, "Sociology", 14, 1, NAVY, 90, "middle"); d.text(338, y + 4, "History", 14, 1, NAVY, 80, "middle"); y += 14
for q, a, b in (("Think of topics", 1, 0), ("Check my grammar", 1, 0), ("Write a paragraph", 0, 0)):
    d.text(20, y + 27, q, 15, 0, INK, 190)
    for x, v in ((256, a), (338, b)): d.add(R(x - 38, y, 76, 42, GOLD if v else WHITE, 0, NAVY, 1.1), (TICK if v else CROSS)(x, y + 22))
    y += 46
d.text(20, y + 27, "Say what I used", 15, 0, INK, 190); d.add(R(218, y, 76, 42, GOLD, 0, NAVY, 1.1), R(300, y, 76, 42, WHITE, 0, NAVY, 1.1)); d.text(256, y + 27, "must", 14.5, 1, NAVY, 70, "middle"); d.text(338, y + 27, "\u2014", 15, 0, MUTED, 70, "middle")
end(d, y + 66, "It is the same student and the same tool, in the same week. Only the column has changed.")

d = D("must-i-say-so", "Must I say so?"); y = d.y + 6
for i, (a, b, c) in enumerate((("It found a spelling mistake", "usually not", WHITE), ("It explained, and I wrote", "often not", MIST), ("It suggested the order", "usually yes", CREAM), ("It rewrote my page", "yes", GOLD), ("My rules ask me to", "always", GOLD))):
    d.add(R(20, y, 246, 44, c, 0, NAVY, 1.1)); d.text(32, y + 28, a, 14.5, i > 3, NAVY, 230); d.text(380, y + 28, b, 15, i > 2, NAVY, 106, "end"); y += 50
end(d, y + 10, "If you are in doubt between two steps, take the lower one. No reader has ever complained that he was told too much truth in one line.")

d = D("washed-out", "Washed out"); y = d.y
y = sheet(d, y, "{h:Mama Iyabo} has sold {h:pepper} in {h:Bodija market} for {h:thirty-one years.} She knows the price of {h:tatashe} before {h:the lorries} arrive.", 17, head="Femi\u2019s")
y = sheet(d, y, "{m:In the vibrant heart of} {h:Bodija market,} {m:a dedicated trader has spent decades navigating the dynamic world of fresh produce.}", 17, head="The \u201cimprovement\u201d")
end(d, y, "Six things that you could go and look at. Then one. The second is longer, and nobody is in it.")

d = D("twelve-angles-one-story", "Twelve angles, one story"); y = d.y + 6
d.text(20, y + 4, "The tool gave twelve", 14.5, 1, NAVY)
for i in range(12): d.add(R(20 + i * 30.2, y + 14, 27, 27, GOLD if i == 4 else STEEL if i in (1, 8) else WHITE, 0, NAVY, 1.1))
y += 70; d.text(20, y, "She kept three, and chose one:", 14.5, 1, NAVY); d.text(20, y + 22, "the loneliness after the children go abroad", 14.5, 0, INK); y += 40
d.arrow(f"M200 {y}v14"); y += 22
d.add(R(20, y, 360, 112, GOLD, 0, NAVY, 1.4)); d.text(200, y + 28, "Then she put on her shoes", 16, 1, NAVY, 340, "middle")
for i, s in enumerate(("real parishioners, at home, with tea", "every story, every quotation, every fact", "checked, and read back to them")): d.text(200, y + 54 + i * 21, s, 14.5, 0, NAVY, 340, "middle")
end(d, y + 140, "The tool gave her a word: loneliness. An old man gave her the feature.")

d = D("a-prompt-in-five-parts", "A prompt, in five parts"); y = d.y
y = sheet(d, y, "{b1:Tell me which sentences here are hard to follow.} {m2:It} is a notice for parents at a primary school in Ilorin. {m3:Many} of them read on phones, and some do not read English easily. {h4:Do not rewrite it, and do not add anything.} {m5:Give} me a list, with one line for each.", 16)
y = notes(d, y, "Task: what I want", "Context: what it is", "Audience: who will read it", "Limits: the pen stays here", "Format: how to answer")
end(d, y, "The gold line is the one that people forget. Without it you will be handed a new notice, by somebody who has never met a parent.")

d = D("comments-in-pen-in-hand", "Four comments, one pen"); y = d.y + 6
d.text(20, y + 4, "The tool said", 14, 1, MUTED); d.text(208, y + 4, "Aminu did", 14, 1, MUTED); y += 14
for a, b, ok in (("How many people will it reach?", "Looked in his plan, and put it in", 1), ("\u201cCapacity building\u201d is vague", "\u201cTraining 40 health volunteers\u201d", 1), ("The end repeats the beginning", "Wrote a new end", 1), ("Add a compelling statistic", "No. He had none that he could prove", 0)):
    d.add(R(20, y, 172, 60, MIST, 0, NAVY, 1.1), R(202, y, 178, 60, GOLD if ok else WHITE, 0, NAVY if ok else RED, 1.1 if ok else 2.4))
    d.text(30, y + 25, a, 14, 0, NAVY, 154); d.text(212, y + 25, b, 14, 1, NAVY if ok else RED, 160); y += 66
end(d, y + 14, "Three were right, and one was not. The tool could not have told him which.")

d = D("fourteen-claims", "Fourteen claims"); y = d.y + 6
for i in range(14):
    x, t = 20 + i % 7 * 52, y + i // 7 * 52; k = "g" if i < 9 else "r" if i < 12 else "b"
    d.add(R(x, t, 46, 46, {"g": GOLD, "r": WHITE, "b": STEEL}[k], 0, RED if k == "r" else NAVY, 2 if k == "r" else 1.1), (CROSS if k == "r" else TICK)(x + 23, t + 24))
end(d, key(d, y + 124, (GOLD, "9 found in an official source"), (RED, "3 taken out: two figures, one quotation"), (STEEL, "2 mended: one was old, one needed a caution")) + 4, "All fourteen had been written in the same calm voice. She could not have told them apart by listening.")

d = D("before-you-paste", "Before you paste"); y = d.y
y = sheet(d, y, "{x:Ibrahim Sule,} {x:0803 555 0123,} of {x:9 Mission Road, Lokoja,} has been told that he has {x:sickle cell disease.} How should we write to {x:his sister?}", 16, head="What Musa had on his desk")
y = sheet(d, y, "{h:A patient} has been told that he has {h:a long illness.} How should we write to {h:a relative?}", 16, head="What he typed")
end(d, y, "An invented patient and an invented number. The question is the same, and the answer will be just as good. Nobody has been given away.")

d = D("who-gets-which-part", "Who gets which part?"); y = d.y + 6
d.text(20, y + 4, "The tool\u2019s version", 14, 1, MUTED); d.text(208, y + 4, "The editor\u2019s", 14, 1, MUTED); y += 14
for a, b in (("Musa, a poor farmer who cannot read", "a woman who runs a cooperative in Kano"), ("Chidi, a clever trader", "a graduate opening a business in Enugu"), ("Mama Bisi, a gossip in the market", "a retired teacher with a pension in Ibadan")):
    d.add(R(20, y, 172, 66, WHITE, 0, RED, 1.6), R(202, y, 178, 66, GOLD, 0, NAVY, 1.1)); d.text(30, y + 27, a, 14, 0, RED, 154); d.text(212, y + 27, b, 14, 1, NAVY, 160); y += 72
end(d, y + 14, "On the left there are three jokes that everybody has heard. On the right there are three people who might be sitting in the room.")

d = D("thirty-questions", "Thirty questions"); y = d.y + 6
d.text(20, y + 4, "First: two weeks with the book, by himself", 14.5, 1, NAVY); d.add(R(20, y + 14, 360, 34, GOLD, 0, NAVY, 1.2)); d.text(200, y + 36, "Nehemiah, his notes, his outline", 14.5, 1, NAVY, 350, "middle")
y += 78; d.text(20, y, "Then: thirty suggestions", 14.5, 1, NAVY); y += 12
for i in range(30): x, t = 20 + i % 10 * 36.2, y + i // 10 * 36; c = GOLD if i < 14 else RED if i < 17 else WHITE; d.add(R(x, t, 32, 32, c, 0, NAVY, 1.1))
end(d, key(d, y + 128, (GOLD, "14 kept, and several rewritten"), (RED, "3 refused: they were not in the text"), (WHITE, "13 not needed")) + 4, "He could see that the three did not belong, because he had done what is in the bar above.")

d = D("the-quotation-nobody-said", "Looking for the commissioner"); y = d.y + 6
d.add(R(20, y, 360, 46, MIST, 0, NAVY, 1.1)); d.text(200, y + 29, "The summary says that he said it", 15, 1, NAVY, 340, "middle"); d.arrow(f"M200 {y+48}v12"); y += 68
for i, s in enumerate(("press releases", "the report", "recordings")): x = 20 + i * 123; d.add(R(x, y, 114, 66, WHITE, 0, RED, 1.6), CROSS(x + 57, y + 46)); d.text(x + 57, y + 24, s, 14, 0, INK, 110, "middle")
d.arrow(f"M200 {y+68}v12"); y += 88
d.add(R(20, y, 360, 46, STEEL, 0, NAVY, 1.1)); d.text(200, y + 29, "She rang the ministry", 15, 1, NAVY, 340, "middle"); d.arrow(f"M200 {y+48}v12"); y += 68
d.add(R(20, y, 360, 46, GOLD, 0, NAVY, 1.4)); d.text(200, y + 29, "A statement, with a name and a title", 15, 1, NAVY, 340, "middle")
end(d, y + 74, "The telephone call took nine minutes. It is not certain that the commissioner ever knew what he had been saved from.")

d = D("one-page-on-the-wall", "One page, on the wall"); y = d.y + 4
for h, s, c in (("I may", "ask for questions; check spelling; hear what is weak", WHITE), ("I never", "hand in its words; invent a person, a figure or a verse", CREAM), ("I check", "every name, number, quotation and reference, somewhere else", GOLD), ("I take out", "names, numbers, places, illnesses", WHITE), ("I say so", "when the rules ask, or a reader would mind", WHITE), ("Again in", "June", WHITE)):
    b = 56 if width(s, 14, 0) > 250 else 40; d.add(R(20, y, 360, b, c, 0, NAVY, 1)); d.text(30, y + 25, h, 14.5, 1, NAVY, 86); d.text(120, y + 25, s, 14, 0, INK, 252); y += b
end(d, y + 24, "It has no long words in it, and it can be read in the time that it takes the computer to start.")
