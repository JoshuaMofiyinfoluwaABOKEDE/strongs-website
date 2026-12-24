"""Lesson pictures for Nigerian English. Run: python3 scripts/drawings/common-errors-in-nigerian-english.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("common-errors-in-nigerian-english")

d = D("one-message-twice", "One message, two readers"); y = d.y
y = sheet(d, y, "{u1:Bros}, the meeting {u2:will hold} {u3:by} 2pm. Abeg {u4:flash} me when you reach junction.", 15.5, 1.75, WHITE, "WhatsApp, to a colleague")
y = sheet(d, y, "{u1:Dear Mrs Bello}, / The meeting {u2:will take place} {u3:at} 2pm. Please {u4:call} me when you arrive at the junction.", 15.5, 1.75, PALE, "Email, to the head of department")
end(d, y, "The place and the time are the same. The English is not.")

d = D("a-rule-stretched", "One rule, stretched"); y = d.y + 4
d.add(R(70, y, 260, 34, NAVY)); d.text(200, y + 22, "Add -s for more than one", 15, 1, WHITE, 250, "middle"); y += 34
d.add(P(f"M200 {y:g}v18M105 {y+34:g}v-16H295v16", s=NAVY, sw=1.4)); y += 50
d.text(105, y, "Where it works", 14.5, 1, NAVY, 170, "middle"); d.text(295, y, "Stretched too far", 14.5, 1, RED, 170, "middle"); y += 28
for a, b in zip(("chairs", "tables", "bags", "ideas", "tools", "rings"), ("furnitures", "equipments", "luggages", "advices", "informations", "jewelleries")):
    d.text(105, y, a, 15.5, 0, INK, 150, "middle"); d.text(295, y, b, 15.5, 0, RED, 150, "middle", strike=1); y += 27
end(d, y, "One mistake in thinking, six on the page.")

d = D("eight-weeks-of-a-log", "Eight weeks of an error log"); y = d.y + 8
z, X, Y = line(d, y, [(i + 1, v) for i, v in enumerate((14, 13, 11, 11, 8, 6, 5, 4))], [(i, str(i)) for i in range(1, 9)], yr=(0, 15), ylab=((5, "5"), (10, "10"), (15, "15")))
line(d, y, [(1, 4), (2, 3), (3, 1), (4, 0), (8, 0)], [], yr=(0, 15), xr=(1, 8), axes=0, c=OCHRE, dash=1)
d.text(X(4) + 8, Y(11) - 9, "All errors", 14, 1, ROYAL, 120); d.text(X(4) + 10, Y(0) - 12, "\u201cwill hold\u201d alone", 14, 1, OCHRE, 150)
d.text(210, z - 6, "week", 13, 0, MUTED, 60, "middle"); end(d, z + 14, "Errors in each 300 words of one learner\u2019s writing. Invented figures.")

d = D("three-time-lines", "Three times, three tenses"); y = d.y
def tl(y, s, h):
    d.text(20, y + 6, s, 15.5, 1, NAVY, 360); q = y + 48; d.add(P(f"M24 {q:g}H350", s=NAVY, sw=1.6) + P(f"M350 {q-18:g}v30", s=NAVY, sw=2)); d.text(350, q + 27, "now", 13, 1, NAVY, 40, "middle"); h(q); return y + 98
def a(q): d.add(C(150, q, 7, GOLD, NAVY)); d.text(150, q + 26, "Monday", 13.5, 0, INK, 80, "middle")
def b(q): d.add(R(90, q - 8, 260, 16, GOLD, 0, NAVY, 1.2)); d.text(90, q + 27, "3 years ago", 13.5, 0, INK, 100, "middle")
def c(q): d.add(C(150, q, 7, NAVY, NAVY) + C(215, q, 7, GOLD, NAVY)); d.text(140, q + 26, "8.00 bus left", 13, 0, INK, 110, "middle"); d.text(240, q + 26, "8.10 I came", 13, 0, INK, 100, "middle")
y = tl(y, "I paid on Monday.", a); y = tl(y, "I have lived here for three years.", b); y = tl(y, "When I came, the bus had left.", c); end(d, y - 6)

d = D("six-in-two-sentences", "Six in two sentences"); y = d.y
y = sheet(d, y, "I wish to apply for the post of {x1:a staff} in your organisation. {x2:Myself and} my {x3:brother-in-laws} run a small business selling {x4:furnitures} and electrical {x5:equipments}, and I have gained {x6:many experiences}.", 15.5, 1.8)
end(d, notes(d, y + 6, "a position (or: a member of staff)", "My brothers-in-law and I", "brothers-in-law", "furniture", "equipment", "a great deal of experience") - 6)

d = D("in-on-at", "In, on, at, by"); y = d.y + 2
d.add(R(20, y, 360, 200, WHITE, 0, NAVY, 1.5) + R(84, y + 58, 280, 126, MIST, 0, NAVY, 1.5) + R(190, y + 112, 160, 60, GOLD, 0, NAVY, 1.5))
d.text(32, y + 26, "in", 19, 1, NAVY, 40); d.text(66, y + 26, "March, 2027, the morning", 14.5, 0, INK, 300); d.text(96, y + 84, "on", 19, 1, NAVY, 40); d.text(132, y + 84, "Friday, 12 March", 14.5, 0, INK, 220); d.text(202, y + 138, "at", 19, 1, NAVY, 40); d.text(230, y + 138, "2pm, noon", 14.5, 0, NAVY, 120)
y += 246; X = lambda h: 40 + (h - 9) * 54
d.add(P(f"M{X(9):g} {y:g}H{X(15):g}", s=NAVY, sw=1.5) + R(X(9), y - 9, X(14) - X(9), 18, STEEL, 0, NAVY, 1) + C(X(14), y, 8, GOLD, NAVY)); d.text(X(9), y + 27, "9am", 13, 0, INK, 50, "middle"); d.text(X(14), y + 27, "2pm", 13, 1, NAVY, 50, "middle"); d.text(X(11.4), y - 17, "by 2pm: any time in here", 14, 0, INK, 220, "middle"); d.text(X(14), y - 17, "at 2pm", 14, 1, NAVY, 80, "middle"); d.save(y + 34)

d = D("next-tomorrow", "Which day is \u201cnext tomorrow\u201d?"); y = d.y + 44
for i, s in enumerate(("Mon", "Tue", "Wed", "Thu", "Fri")): d.add(R(20 + i * 72, y, 72, 62, NAVY if i == 0 else GOLD if i == 2 else WHITE, 0, NAVY, 1.4)); d.text(56 + i * 72, y + 26, s, 15.5, 1, WHITE if i == 0 else NAVY, 60, "middle"); d.text(56 + i * 72, y + 48, str(12 + i) + " Apr", 13.5, 0, WHITE if i == 0 else INK, 66, "middle")
d.text(56, y - 12, "today", 14, 1, NAVY, 70, "middle"); d.arrow(f"M56 {y-28:g}C80 {y-50:g} 180 {y-50:g} 200 {y-6:g}"); d.text(214, y - 24, "what the writer means", 13.5, 1, NAVY, 170)
d.arrow(f"M56 {y+66:g}C60 {y+100:g} 122 {y+100:g} 128 {y+70:g}", 1, RED); d.arrow(f"M56 {y+66:g}C70 {y+132:g} 190 {y+130:g} 200 {y+70:g}", 1, RED); d.text(214, y + 104, "what a stranger", 13.5, 1, RED, 170); d.text(214, y + 121, "has to guess", 13.5, 1, RED, 170)
end(d, y + 150, "Write \u201con Wednesday 14 April\u201d. Nobody has to guess.")

d = D("one-pen-two-verbs", "One pen, two verbs"); y = d.y + 130
person(d, 70, y, ROYAL, 1.75); person(d, 330, y, OCHRE, 1.75); d.text(70, y + 22, "Ada", 15.5, 1, NAVY, 80, "middle"); d.text(330, y + 22, "Bola", 15.5, 1, NAVY, 80, "middle")
d.arrow(f"M112 {y-66:g}H288"); d.add(P(f"M176 {y-86:g}l40 -10l7 4l-6 6l-40 10z", NAVY)); d.text(200, y - 44, "the pen", 14, 0, INK, 100, "middle")
y += 48; d.text(20, y, "lends it", 17, 1, ROYAL, 160); d.text(20, y + 21, "to Bola", 15, 0, INK, 160); d.text(380, y, "borrows it", 17, 1, OCHRE, 160, "end"); d.text(380, y + 21, "from Ada", 15, 0, INK, 160, "end")
end(d, y + 54, "Bola says: \u201cPlease lend me your pen.\u201d Or: \u201cMay I borrow your pen?\u201d")

d = D("what-can-go", "What can go"); y = d.y
y = sheet(d, y, "{x:I wish to use this medium to inform all and sundry that at this point in time}, {x:each and} every member {x:is expected to} should pay their dues {x:on or before} by Friday. {x:The reason is} because the hall rent must be paid {x:in advance} before the end of the month. {x:Please kindly note that} late payment will not be accepted. Members who have not paid should {x:revert back} speak to the treasurer.", 14.5, 1.55)
end(d, bars(d, y + 6, (("The notice as it was", 70, STEEL, "70 words"), ("The notice in the lesson, rewritten", 35, GOLD, "35 words")), w=230))

d = D("the-hard-spot", "The hard spot in each word"); y = d.y + 12
for w in ("a|cc|o|mm|odation", "co|mm|i|tt|ee", "sep|a|rate", "gover|n|ment", "priv|i|l|e|ge", "defin|ite|ly", "o|cc|u|rr|ed", "emba|rr|a|ss"):
    x = 40
    for i, s in enumerate(w.split("|")):
        b = i % 2; ww = width(s, 23, b)
        if b: d.add(R(x - 1, y - 21, ww + 2, 29, CREAM))
        d.text(x, y, s, 23, b, NAVY if b else INK, 340); x += ww
    y += 38
end(d, y - 10, "Learn the shaded letters. The rest you know already.")

d = D("a-letter-part-by-part", "A letter, part by part"); y = d.y
y = sheet(d, y, "{b1:Subject: Request to move Ruth Danjuma (JSS 2B) to the 7.30am bus} / {h2:Dear Mr Okafor,} / {h3:I am writing to ask whether} my daughter can move to the 7.30am bus {h:from Monday 10 May.} / {h4:The 6.45am bus does not come to our new street.} The driver tells me he has {h:two empty seats.} / {h5:I am ready to pay the difference.} / I would be grateful for a reply {h6:by Thursday 6 May,} so that I can arrange her transport. / {h7:Yours sincerely,} / Grace Danjuma (Mrs)", 14, 1.85)
end(d, notes(d, y + 4, "Who and what, before it is opened", "A name, not \u201cDear Sir\u201d", "The request first, with a date", "Two facts the school can check", "The difficulty, already solved", "A polite deadline, with a reason", "Named above, so \u201csincerely\u201d") - 6)

d = D("what-the-king-asked", "Where the king\u2019s words go"); y = d.y
end(d, bars(d, y, (("Thanks, and good wishes", 37), ("The broken promise and the French ship", 63), ("Work and trade instead of selling people", 60, GOLD), ("Teachers \u201cof book\u201d and of God", 39, GOLD), ("The goods he wants for trade", 36))), "Number of words. The whole letter has 235.")
