"""Lesson pictures for Linguistics for Writers. Run: python3 scripts/drawings/linguistics-for-writers-syntax-semantics-and-pragmatics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("linguistics-for-writers-syntax-semantics-and-pragmatics")

d = D("one-notice-five-questions", "One notice, five questions"); y = d.y + 4
d.add(R(60, y, 280, 54, NAVY)); d.text(200, y + 34, "Visitors must report here.", 18, 1, WHITE, 270, "middle"); y += 78
for h, s in (("Morphology", "How is \u201cvisitors\u201d built? visit + or + s"), ("Syntax", "Who must report? Visitors must."), ("Semantics", "\u201cMust\u201d, and not \u201cmay\u201d."), ("Pragmatics", "Where is \u201chere\u201d? Who says so?"), ("Discourse", "Is there another notice beside it?")): d.text(20, y, h, 14.5, 1, NAVY, 100); y = max(y + 20, d.text(122, y, s, 14.5, 0, INK, 260)); hline(d, 20, y - 6, 380, "#b8c0ca", .9); y += 18
end(d, y - 6, "Four words. A visitor who is standing at the wrong gate needs the fourth question most.")

d = D("a-word-taken-apart", "Building one word"); y = d.y + 6
for i, (a, b, c, k) in enumerate((("nation", "", "a noun", MIST), ("nation", "al", "an adjective", MIST), ("national", "ise", "a verb: somebody does it", GOLD), ("nationalis", "ation", "a noun again", MIST))):
    x = 20; w = width(a, 17, 1) + 22; d.add(R(x, y, w, 40, k, 0, NAVY, 1.1)); d.text(x + 11, y + 27, a, 17, 1, NAVY); x += w
    if b: w2 = width(b, 17, 1) + 18; d.add(R(x, y, w2, 40, WHITE, 0, NAVY, 1.1)); d.text(x + 9, y + 27, b, 17, 1, OCHRE); x += w2
    d.text(20, y + 60, c, 14, k == GOLD, NAVY if k == GOLD else INK, 340); y += 80
end(d, y + 4, "In heavy prose, people climb to the last step and stay there. The third one has a person in it.")

d = D("how-sure-are-you", "How sure? How strongly?"); y = d.y + 6
for h, ws, s in (("How sure are you?", ("might", "may", "should", "will", "must"), "\u201cThat must be the postman.\u201d"), ("How strongly are they bound?", ("may", "could", "should", "will", "must"), "\u201cYou must sign it.\u201d")):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 20; b = y + 118
    for i, w in enumerate(ws): H = 26 + i * 22; x = 20 + i * 73; d.add(R(x, b - H, 67, H, GOLD if i == 4 else STEEL, 0, NAVY, 1)); d.text(x + 33.5, b + 19, w, 14.5, i == 4, NAVY, 70, "middle")
    d.text(20, y + 22, s, 14, 0, MUTED, 210); y = b + 52
end(d, y - 8, "The same little words climb both stairs. Context tells the reader which. (The heights are only a guide.)")

d = D("where-does-it-attach", "Where is the flooding?"); y = d.y + 4
def box(x, y, w, s, f=WHITE, c=NAVY, h=34, b=0): d.add(R(x, y, w, h, f, 0, c, 1.3)); d.text(x + w / 2, y + h / 2 + 5, s, 14, b, c if c == RED else NAVY, w - 4, "middle")
for h, k in (("Reading one: roads in the meeting", 0), ("Reading two: a discussion in the meeting", 1)):
    d.text(20, y + 8, h, 15, 1, RED if not k else NAVY, 360); y += 22; box(20, y + 12, 74, "discussed")
    if not k: d.add(R(102, y, 278, 58, "none", 0, RED, 1.8)); box(110, y + 12, 146, "the flooding of roads"); box(262, y + 12, 110, "in the meeting", "#f3dfdb", RED, 34, 1)
    else: box(104, y + 12, 146, "the flooding of roads"); d.add(P(f"M57 {y+48:g}v18H320v-18", s=OCHRE, sw=2)); box(262, y + 12, 118, "in the meeting", GOLD, NAVY, 34, 1)
    y += 92
end(d, y + 2, "A reader will choose the sensible one, but only after she has seen the other. Put the phrase first: \u201cIn the meeting, the council \u2026\u201d")

d = D("seven-patterns-one-line-each", "Seven patterns"); y = d.y + 4; F = {"S": STEEL, "V": NAVY, "O": CREAM, "C": GOLD, "A": MIST}
for ks, ws in (("SV", ("The rain", "fell")), ("SVO", ("She", "planted", "maize")), ("SVC", ("It", "was", "poor")), ("SVA", ("We", "met", "in Jos")), ("SVOO", ("He", "gave", "me", "rice")), ("SVOC", ("They", "made", "her", "chair")), ("SVOA", ("Put", "it", "on the shelf"))):
    d.text(20, y + 24, ks, 14.5, 1, NAVY, 60); x = 78
    for k, s in zip(ks if ks != "SVOA" else "VOA", ws): w = width(s, 15) + 24; d.add(R(x, y, w, 36, F[k], 0, NAVY, 1)); d.text(x + w / 2, y + 24, s, 15, 0, WHITE if k == "V" else INK, 140, "middle"); x += w + 4
    y += 42
y += 14; x = 20
for k, s in (("S", "subject"), ("V", "verb"), ("O", "object")): d.add(R(x, y - 12, 14, 14, F[k], 0, NAVY, 1)); d.text(x + 20, y, s, 13.5, 0, INK); x += 100
y += 24; x = 20
for k, s in (("C", "complement"), ("A", "adverbial")): d.add(R(x, y - 12, 14, 14, F[k], 0, NAVY, 1)); d.text(x + 20, y, s, 13.5, 0, INK); x += 130
end(d, y + 26, "In the last one, the subject is \u201cyou\u201d, and it is not written.")

d = D("the-end-of-the-sentence", "What do you go away with?"); y = d.y
for s, p in (("Musa found the money {h:under the altar.}", "So that is where it was!"), ("The money was found under the altar {h:by Musa.}", "Oh, it was Musa?"), ("Under the altar, Musa found {h:the money.}", "He was looking for a mop."), ("{h:It was Musa} who found the money under the altar.", "And not the treasurer.")): y = sheet(d, y, s, 16) - 6; y = d.text(20, y, p, 14, 1, OCHRE) + 8
end(d, y + 6, "The facts never changed. Only the last one puts its weight at the front, and it needs \u201cit was\u201d to do so.")

d = D("not-rich-is-not-poor", "Two kinds of opposite"); y = d.y + 6
d.text(20, y + 6, "Gradable: rich / poor", 15, 1, NAVY); y += 22
for i in range(12): d.add(R(20 + i * 30.2, y, 27, 40, GOLD if 2 <= i <= 9 else STEEL, 0, NAVY, 1))
d.text(20, y + 60, "poor", 14, 0, INK); d.text(200, y + 60, "neither: most of us", 14, 1, OCHRE, 200, "middle"); d.text(380, y + 60, "rich", 14, 0, INK, 60, "end"); y += 100
d.text(20, y + 6, "Complementary: passed / failed", 15, 1, NAVY); y += 22
d.add(R(20, y, 180, 40, STEEL, 0, NAVY, 1.2) + R(200, y, 180, 40, MIST, 0, NAVY, 1.2)); d.text(110, y + 26, "failed", 15, 0, INK, 150, "middle"); d.text(290, y + 26, "passed", 15, 0, INK, 150, "middle")
end(d, y + 70, "\u201cIf you are not with us, you are against us\u201d turns the first picture into the second.")

d = D("what-the-question-hides", "What the question hides"); y = d.y + 6
for a, b in (("When did you stop taking money?", "You took money."), ("Why is the new teacher so proud?", "He is proud."), ("Who told you our secret?", "There is a secret. And somebody told.")):
    d.add(R(20, y, 360, 36, WHITE, 0, NAVY, 1.2)); d.text(200, y + 24, a, 15, 0, INK, 350, "middle"); d.add(R(20, y + 36, 360, 36, NAVY)); d.text(200, y + 60, b, 15, 1, WHITE, 350, "middle"); y += 86
end(d, y + 6, "White: what is asked. Dark: what you accept if you answer at all.")

d = D("what-a-frame-leaves-out", "What a frame leaves out"); y = d.y + 6
for x, h, a, b in ((20, "War", ("enemy", "front line", "attack", "defeat"), ("patience", "laughter")), (208, "Garden", ("soil", "water", "season", "patience"), ("danger", "hurry"))):
    d.text(x + 86, y + 6, h, 15, 1, NAVY, 160, "middle"); d.add(R(x, y + 18, 172, 146, CREAM, 0, NAVY, 4) + P(f"M{x+86:g} {y+18:g}v146M{x:g} {y+91:g}h172", s=NAVY, sw=1.6))
    for i, s in enumerate(a): d.text(x + 43 + i % 2 * 86, y + 60 + i // 2 * 73, s, 14.5, 0, INK, 82, "middle")
    d.text(x + 86, y + 190, "not in view:", 13, 0, MUTED, 160, "middle"); d.text(x + 86, y + 210, b[0] + ", " + b[1], 14, 1, RED, 170, "middle")
end(d, y + 244, "Before you choose a picture for something, ask what will be left outside the window.")

d = D("said-and-understood", "Said, and understood"); y = d.y + 8
d.text(97, y + 6, "Said", 15, 1, NAVY, 150, "middle"); d.text(303, y + 6, "Understood", 15, 1, OCHRE, 150, "middle"); y += 18
for a, b in (("It\u2019s getting late.", "Please go home."), ("Some of the rice is cooked.", "Some of it is not."), ("Noted.", "I am not interested."), ("His writing is very neat.", "I can praise nothing else."), ("They have no wine.", "Please do something.")):
    for x, s, f in ((20, a, WHITE), (226, b, CREAM)): d.add(R(x, y, 154, 50, f, 0, NAVY, 1)); n = len(d.lines(s, 14.5, 0, 142)); d.text(x + 77, y + (30 if n == 1 else 21), s, 14.5, 0, INK, 142, "middle")
    d.arrow(f"M176 {y+25:g}H223"); y += 56
end(d, y + 12, "Nothing on the right was written. If you did not mean it, write something else on the left.")

d = D("the-same-order-in-five-dresses", "One request, in five dresses"); y = d.y + 8
for s, n in (("Close the door.", 20), ("Please close the door.", 20), ("Could you close the door?", 19), ("It is a little cold in here.", 9), ("Were you born in a tent?", 3)):
    d.text(20, y + 6, s, 15.5, 1, NAVY); y += 14
    for i in range(20): d.add(R(20 + i * 16.6, y, 13.5, 13.5, GOLD if i < n else WHITE, 0, NAVY, .9))
    d.text(380, y + 12, str(n), 14.5, 1, NAVY, 30, "end"); y += 40
end(d, y - 2, "Of twenty strangers, how many get up and close it? (Invented figures.) Choose the dress by who is wearing it, and who is looking.")

d = D("whose-tomorrow", "Whose tomorrow?"); y = d.y + 4
d.add(R(90, y, 220, 52, WHITE, 0, NAVY, 1.6)); d.text(200, y + 33, "Closed tomorrow", 20, 1, NAVY, 210, "middle"); d.text(200, y + 72, "written on Monday 9 March", 13.5, 0, MUTED, 300, "middle"); y += 92
for i, s in enumerate(("Mon", "Tue", "Wed", "Thu", "Fri")): d.text(152 + i * 50, y + 6, s, 14, 1, NAVY, 48, "middle")
y += 16
for i, s in enumerate(("Aisha", "Ben", "Chidi", "Dora")):
    d.text(20, y + 22, s, 15, 0, INK, 100)
    for k in range(5): d.add(R(129 + k * 50, y, 46, 32, (GOLD if i == 0 else "#e7c9c4") if k == i + 1 else MIST if k == i else WHITE, 0, RED if k == i + 1 and i else NAVY, 1.1)); k == i and d.text(152 + k * 50, y + 21, "reads", 13, 0, INK, 44, "middle"); k == i + 1 and d.text(152 + k * 50, y + 21, "stays", 13, 1, NAVY if not i else RED, 44, "middle")
    y += 37
end(d, y + 14, "Three of the four stayed at home on the wrong day. \u201cClosed on Tuesday 10 March\u201d has only one meaning.")

d = D("threads-through-a-paragraph", "Threads through a paragraph"); y = d.y + 8
d.text(100, y + 6, "Before", 15, 1, RED, 150, "middle"); d.text(290, y + 6, "After", 15, 1, NAVY, 180, "middle"); y += 20
ws = ("cassava", "prices", "farmers, pests", "government"); ts = ("\u201cits price\u201d", "\u201cone reason\u201d", "\u201cin response\u201d")
for i, s in enumerate(ws):
    d.add(R(30, y, 140, 38, WHITE, 0, RED, 1.1) + R(210, y, 160, 38, STEEL, 0, NAVY, 1.1)); d.text(100, y + 25, s, 15, 0, INK, 136, "middle"); d.text(290, y + 25, s, 15, 0, INK, 156, "middle")
    if i < 3: d.arrow(f"M230 {y+39:g}V{y+69:g}"); d.text(244, y + 60, ts[i], 14, 1, OCHRE, 136)
    y += 72
end(d, y - 14, "The four facts are the same. On the left the reader must tie them together, if she can.")

d = D("three-dials", "Three texts, three dials"); y = d.y + 6
for h, v in (("The insurance claim", (5, 5, 5)), ("The church announcement", (2, 2, 3)), ("The WhatsApp message", (1, 0, 0))):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 28
    for (a, n), k in zip((("field", 0), ("tenor", 0), ("mode", 0)), v): d.text(20, y + 5, a, 14, 0, INK, 60); d.add(P(f"M76 {y:g}H372", s=NAVY, sw=1.6)); [d.add(P(f"M{76+i*59.2:g} {y-4:g}v8", s=NAVY, sw=1.2)) for i in range(6)]; d.add(C(76 + k * 59.2, y, 8.5, GOLD, NAVY)); y += 25
    y += 14
d.text(76, y, "everyday, close, like speech", 13, 0, MUTED, 130); d.text(372, y, "technical, distant, like print", 13, 0, MUTED, 130, "end")
end(d, y + 46, "One storm, one roof. When a sentence sounds wrong, ask which dial has slipped.")

d = D("five-levels-one-letter", "Thirteen changes in one letter"); y = d.y + 6
y = bars(d, y, (("Discourse: what, why, what to do", 2), ("Pragmatics: a clear request, a date, a place", 4, GOLD), ("Semantics: no phones, or not every phone?", 2), ("Syntax: who signs? where is the verb?", 3), ("Words: nouns turned back into verbs", 2)))
end(d, y + 2, "A spell-checker would have found none of them. (Invented example.)")
