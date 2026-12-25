"""Lesson pictures for Writing for Speakers of Nigerian Languages. Run: python3 scripts/drawings/writing-for-speakers-of-nigerian-languages-avoiding-transfer-errors.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("writing-for-speakers-of-nigerian-languages-avoiding-transfer-errors")

d = D("where-each-one-came-from", "Where did each one come from?"); y = d.y
y = sheet(d, y, "My {h1:senior} brother {h2:he} went to Lagos yesterday, {h3:she} said she will come back {h4:next} {h:tomorrow} with {h5:plenty} {h:book} for me.", 19, 1.8)
y = notes(d, y, "Nigerian English: \u201colder\u201d, for a reader abroad", "Speech: we name him, and then point to him", "A language with one word for \u201che\u201d and \u201cshe\u201d", "Nigerian English: \u201cthe day after tomorrow\u201d", "Pidgin: \u201cplenty\u201d has already said \u201cmany\u201d")
end(d, y, "None of the five is carelessness. Each has come from somewhere, and has an address where you can go and look for it.")

d = D("the-checker-sees-nothing", "The checker sees nothing wrong"); y = d.y + 6
for a, w1, b, w2 in (("The bus will", "live", "The bus will", "leave"), ("The jug is", "fool", "The jug is", "full"), ("He bought a", "ship", "He bought a", "sheep"), ("Sit down and", "it", "Sit down and", "eat")):
    for x, s, w, g in ((20, a, w1, 0), (206, b, w2, 1)): d.add(R(x, y, 174, 44, GOLD if g else MIST, 0, NAVY, 1.1)); d.text(x + 12, y + 28, s, 14.5, 0, NAVY, 110); d.text(x + 18 + width(s, 14.5), y + 28, w, 15.5, 1, NAVY if g else RED, 60)
    y += 52
end(d, y + 14, "Eight sentences, and no red lines. Every word in the left-hand column is a real one. Only you can see that he did not buy a ship.")

d = D("who-is-my-brother", "Who is \u201cmy brother\u201d?"); y = d.y + 6
B = lambda x, t, s, c, b=0: (d.add(R(x, y + t, 82, 46, c, 0, NAVY, 1.2)), d.text(x + 41, y + t + (28 if width(s, 13.5, b) < 78 else 19), s, 13.5, b, NAVY, 78, "middle"))
d.add(P(f"M200 {y+46}V{y+66}M108 {y+66}H292M108 {y+66}V{y+84}M292 {y+66}V{y+84}M108 {y+130}V{y+152}M66 {y+152}H156M66 {y+152}V{y+176}M156 {y+152}V{y+176}M292 {y+130}V{y+152}M247 {y+152}H338M247 {y+152}V{y+176}M338 {y+152}V{y+176}", s=NAVY, sw=1.4))
d.add(f'<rect x="108" y="{y+168}" width="278" height="62" fill="none" stroke="{OCHRE}" stroke-width="2.4" stroke-dasharray="7 5"/>')
B(159, 0, "Grandfather", MIST); B(67, 84, "my father", MIST); B(251, 84, "my uncle", MIST); B(20, 176, "ME", STEEL, 1); B(115, 176, "his son", GOLD, 1); B(206, 176, "his son", CREAM); B(297, 176, "his daughter", CREAM)
end(d, key(d, y + 262, (GOLD, "\u201cmy brother\u201d, in English"), (CREAM, "\u201cmy cousins\u201d, in English")) + 4, "Dashed line: in many of our homes, they are all my brothers and sisters. Neither language is wrong. But a will, or a visa form, must know which one it is in.")

d = D("where-does-the-many-go", "Where does the \u201cmany\u201d go?"); y = d.y + 8
for h, v in (("Yoruba", (("\u00e0w\u1ecdn", 1, 90), ("\u1ecdm\u1ecd", 0, 90))), ("Pidgin", (("di pikin", 0, 100), ("dem", 1, 70))), ("English", (("the boy", 0, 90), ("s", 1, 34))), ("English, again", (("two", 1, 60), ("boy", 0, 60), ("s", 1, 34)))):
    d.text(20, y + 28, h, 14.5, 1, NAVY, 110); x = 134
    for s, g, w in v: d.add(R(x, y, w, 44, GOLD if g else MIST, 0, NAVY, 1.2)); d.text(x + w / 2, y + 28, s, 16, g, NAVY, w, "middle"); x += w + (0 if s in ("the boy", "boy") else 4)
    y += 56
end(d, y + 14, "The first two say it once, with a separate word. English glues it to the end, where it is easily lost, and says it even when there is already a \u201ctwo\u201d.")

d = D("how-many-for-he-and-she", "How many words for \u201che\u201d and \u201cshe\u201d?"); y = d.y + 8
for x, s in ((126, "a man"), (212, "a woman"), (298, "a goat")): d.text(x + 41, y + 4, s, 14, 1, NAVY, 82, "middle")
y += 16
for h, v in (("Yoruba", (("\u00f3", 3),)), ("Igbo", (("\u1ecd", 3),)), ("Hausa", (("shi", 1), ("ita", 1), ("shi, or ita", 1))), ("English", (("he", 1), ("she", 1), ("it", 1)))):
    d.text(20, y + 29, h, 15, 1, NAVY); x = 126
    for s, n in v: w = n * 86 - 4; d.add(R(x, y, w, 46, GOLD if n == 3 else STEEL, 0, NAVY, 1.2)); d.text(x + w / 2, y + 29, s, 17 if n == 3 or h == "English" or len(s) < 4 else 14, 1, NAVY, w, "middle"); x += n * 86
    y += 54
end(d, y + 14, "If your first language has one box, your hand has had no practice in choosing. Check every one, for two minutes, at the end.")

d = D("who-carries-the-time", "Who carries the time?"); y = d.y + 8
d.text(105, y + 4, "Pidgin", 15, 1, NAVY, 160, "middle"); d.text(295, y + 4, "English", 15, 1, NAVY, 160, "middle"); y += 16
for a, b in (((("I", 0), ("dey", 1), ("go", 0)), (("I", 0), ("am", 1), ("going", 1))), ((("I", 0), ("don", 1), ("go", 0)), (("I", 0), ("have", 1), ("gone", 1))), ((("I", 0), ("bin", 1), ("go", 0)), (("I", 0), ("went", 1))), ((("I", 0), ("go", 1), ("go", 0)), (("I", 0), ("will", 1), ("go", 0)))):
    for x, v in ((20, a), (206, b)):
        for s, g in v: w = 30 if s == "I" else 144 if s == "went" else 70; d.add(R(x, y, w, 42, GOLD if g else MIST, 0, NAVY, 1.1)); d.text(x + w / 2, y + 27, s, 15, g, NAVY, w, "middle"); x += w + 2
    y += 50
end(d, y + 14, "In Pidgin the verb never moves, and a small word tells us when. In English the verb itself has to change its clothes, and sometimes its whole face: go, went.")

d = D("a-different-very-for-each", "A different \u201cvery\u201d for each"); y = d.y + 8
for x, w, s in ((20, 128, "What is it?"), (152, 90, "English"), (246, 134, "Yoruba, 1852")): d.text(x + w / 2, y + 4, s, 14, 1, NAVY, w, "middle")
y += 16
for a, b in (("a tree, high", "fiofio"), ("a bird, high", "tiantian"), ("a cloth, yellow", "rokiroki"), ("scarlet, red", "roro"), ("glass, bright", "maranmaran")):
    d.add(R(20, y, 128, 42, MIST, 0, NAVY, 1.1), R(152, y, 90, 42, WHITE, 0, GREY, 1.1), R(246, y, 134, 42, GOLD, 0, NAVY, 1.2)); d.text(84, y + 27, a, 14.5, 0, NAVY, 124, "middle"); d.text(197, y + 27, "very", 15, 0, MUTED, 86, "middle"); d.text(313, y + 27, b, 15.5, 1, NAVY, 130, "middle"); y += 48
end(d, y + 14, "One of these two columns was called \u201cfar more\u201d precise, by an English bishop. It was not the English one.")

d = D("keep-it-or-trim-it", "Keep it, or trim it?"); y = d.y
y = sheet(d, y, "{x:I humbly bring you} {h:warm greetings} from {x:the entire family of} {h:Greenfield Grammar School.} {x:This is to bring to your notice that} we {x:wish to humbly} request {x:your esteemed institution to kindly consider} {h:our final-year students} for {h:your scholarship.} {x:Thanks for your anticipated cooperation.} {b:Thank you.}", 17)
end(d, y, "Struck out: what every school sends. What is left is still warm, and now he can see who is asking, and for what.")

d = D("seventeen-to-four", "She began with the longest bar"); y = d.y + 6
y = bars(d, y, (("\u201cThe\u201d: missing, or not wanted", 17, GOLD), ("The same, a month later", 4, GOLD), ("\u201cInformations\u201d, \u201cadvices\u201d", 6), ("\u201cThe director, he\u2026\u201d", 5), ("\u201cDiscuss about\u201d", 4), ("Past and present mixed", 3)), 17, w=290)
end(d, y, "Mistakes in 2,400 words. Thirty-five things were wrong with her essays, and there were five things to learn.")
