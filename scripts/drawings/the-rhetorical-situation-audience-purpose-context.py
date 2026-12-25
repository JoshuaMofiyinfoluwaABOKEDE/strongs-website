"""Lesson pictures for The Rhetorical Situation. Run: python3 scripts/drawings/the-rhetorical-situation-audience-purpose-context.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("the-rhetorical-situation-audience-purpose-context")

d = D("around-the-text", "The same words, twice"); y = d.y + 6
for t, c, a, b in (("From a friend, before lunch", STEEL, "\u201cShe wants to share her rice.\u201d", "She smiles."), ("From her manager, after a mistake", RED, "\u201cI am going to lose my job.\u201d", "She cannot eat.")):
    d.text(20, y + 8, t, 15, 1, NAVY); y += 18; d.add(R(20, y, 150, 74, WHITE, 0, NAVY, 1.4)); d.text(95, y + 32, "Please see me after the meeting.", 14.5, 0, INK, 130, "middle"); d.arrow(f"M174 {y+37}H204"); d.add(R(210, y, 170, 74, c if c != RED else "#e3c4c4", 0, NAVY, 1.4)); d.text(295, y + 28, a, 14.5, 0, INK, 154, "middle"); d.text(295, y + 64 if width(a, 14.5) > 154 else y + 52, b, 14.5, 1, NAVY, 154, "middle"); y += 100
end(d, y, "Nothing on the paper is different.")

d = D("when-to-ask-this-family", "When can this family give?"); y = d.y + 190; V = (18, 40, 48, 20, 42, 46, 40, 44, 10, 62, 92, 66)
for i, (m, v) in enumerate(zip("JFMAMJJASOND", V)): x = 22 + i * 30.2; h = v * 1.7; d.add(R(x, y - h, 24, h, GOLD if i == 10 else RED if i == 8 else STEEL, 0, NAVY, 1.1)); d.text(x + 12, y + 18, m, 14, i in (8, 10), NAVY if i in (8, 10) else INK, 24, "middle")
hline(d, 12, y, 388, NAVY, 2); y += 46
end(d, key(d, y, (GOLD, "November: the harvest has been sold"), (RED, "September: school fees")) - 8, "Money to spare, month by month. Invented figures. Draw your own readers\u2019 year.")

d = D("how-much-to-lean", "Raising it from below"); y = d.y
y = sheet(d, y, "\u201c{h1:In reconciling last month\u2019s payments,} I noticed that we are paying {h2:\u20a6380,000 a year for 12 licences} \u2026 only three have been used since January. {h3:I may be missing information} about planned use. {h4:Would it be helpful if I prepared a short summary} \u2026 for you to review?\u201d".replace("\u201c{h1:", "{h1:\u201c"), 15)
end(d, notes(d, y + 6, "How I came to see it: my own work", "Evidence: three out of twelve", "Room for what I do not know", "An offer, and not a verdict", size=14.5) - 6)

d = D("from-profile-to-page", "From the profile to the page"); y = d.y + 14
d.text(98, y, "The farmers\u2026", 15, 1, NAVY, 160, "middle"); d.text(302, y, "so the leaflet\u2026", 15, 1, NAVY, 160, "middle"); y += 14
for a, b in (("read Yoruba more easily", "is in both languages"), ("may have it read to them by a child", "has short sentences and pictures"), ("know pesticides well", "does not explain what they are"), ("distrust officials", "gives the number of the officer they know"), ("care for their families", "has a family on the cover")):
    d.add(R(20, y, 160, 50, STEEL, 0, NAVY, 1.2) + R(220, y, 160, 50, CREAM, 0, NAVY, 1.2)); d.arrow(f"M182 {y+25}H217")
    for x, s in ((100, a), (300, b)): d.text(x, y + 30 - (len(d.lines(s, 14, 0, 148)) - 1) * 9, s, 14, 0, INK, 148, "middle")
    y += 58
end(d, y + 14, "A fact that changes nothing on the right can be left out of the profile.")

d = D("how-far-it-travels", "How far can it travel?"); y = d.y + 4; c = y + 158
d.add(f'<circle cx="200" cy="{c}" r="156" fill="#fff" stroke="{NAVY}" stroke-width="1.6" stroke-dasharray="6 5"/>' + C(200, c + 14, 122, PALE, NAVY) + C(200, c + 30, 86, STEEL, NAVY) + C(200, c + 50, 46, GOLD, NAVY))
d.text(200, y + 24, "anyone, later", 14, 0, INK, 190, "middle"); d.text(200, c - 82, "a tribunal", 14.5, 0, INK, 180, "middle"); d.text(200, c - 24, "his family,", 14.5, 0, INK, 150, "middle"); d.text(200, c - 5, "the other tenants", 14.5, 0, INK, 150, "middle"); d.text(200, c + 48, "the", 15, 1, NAVY, 80, "middle"); d.text(200, c + 67, "landlord", 15, 1, NAVY, 86, "middle")
end(d, c + 178, "You choose the gold ring. The others choose themselves.")

d = D("two-chairs", "What is the reader offered?"); y = d.y
y = sheet(d, y, "\u201cWe need volunteers. Please come {x:if you are free} on Saturdays.\u201d", 15, head="Version A")
d.text(34, y - 4, "He is offered: a gap to fill.", 14.5, 1, MUTED); y += 14
y = sheet(d, y, "\u201cWe are looking for {h1:patient, faithful people} \u2026 {h2:You do not need to be a teacher; we will train you.} You need only {h3:to be willing to keep coming.}\u201d", 15, head="Version B")
d.text(34, y - 4, "He is offered: work that needs him.", 14.5, 1, OCHRE); end(d, notes(d, y + 28, "A good name, and a true one", "A fear taken away", "What is really asked", size=14.5) - 6)

d = D("every-line-has-work", "Know, feel, do"); y = d.y
y = sheet(d, y, "{h1:From 1 April, antenatal clinic moves from Tuesday to Thursday, 8am\u20131pm.} {h2:We have added a second midwife on Thursdays, so waiting times should be shorter.} {h3:Please bring your antenatal card.} {h4:If you have an appointment on Tuesday 1 April or later, come on the Thursday of the same week.}", 15)
end(d, notes(d, y + 6, "Know: the new day", "Feel: this was done for me", "Do: bring the card", "Do: and if I had a Tuesday?", size=14.5) - 6)

d = D("who-is-carrying-whom", "Is it still a thank-you letter?"); y = d.y + 8
end(d, key(d, stack(d, y, (("The first letter", "90 words", ((20, GOLD), (60, STEEL), (10, WHITE))), ("The second letter", "90 words", ((10, GOLD), (80, RED)))), h=44), (GOLD, "thank you"), (STEEL, "what your gift did"), (WHITE, "one line about next year"), (RED, "please give again")), "Would you feel thanked by the second?")

d = D("voice-or-paper", "A voice, or a paper?"); y = d.y + 4; b = y + 250
d.add(P(f"M36 {y}V{b}H384", s=NAVY, sw=1.8)); d.text(44, y + 12, "how much it may hurt", 13.5, 0, MUTED, 180); d.text(384, b + 20, "how long it must be kept", 13.5, 0, MUTED, 200, "end")
for x, q, t, s, c in ((112, y + 70, "A broken arm", "telephone, now", CREAM), (302, y + 70, "A job is lost", "a talk, then a letter", GOLD), (112, y + 196, "The bus is early", "a message", WHITE), (302, y + 196, "A committee vote", "minutes", STEEL)): d.add(R(x - 76, q - 32, 152, 66, c, 0, NAVY, 1.4)); d.text(x, q - 6, t, 14.5, 1, NAVY, 148, "middle"); d.text(x, q + 16, s, 14, 0, INK, 146, "middle") if width(s, 14) < 146 else d.text(x, q + 11, s, 14, 0, INK, 130, "middle")
end(d, b + 48)

d = D("what-they-remember", "What the readers remember"); y = d.y + 62; X = lambda t: 44 + (t - 2016) * 30.5
hline(d, 20, y, 388, NAVY, 2.2)
for t, c in ((2016, RED), (2019, RED), (2026, GOLD)): d.add(C(X(t), y, 11, c, NAVY)); d.text(X(t), y + 32, str(t), 14.5, 1, NAVY, 60, "middle")
d.add(P(f"M{X(2016)} {y-20}v-12H{X(2026)}v12", s=RED, sw=2)); d.text((X(2016) + X(2026)) / 2, y - 40, "what they remember", 14.5, 1, RED, 220, "middle"); y += 64
for a, s in (("2016", "\u20a6500 from each house. No report."), ("2019", "\u20a6800. The treasurer moved away."), ("2026", "\u201cWe ask for only \u20a61,000.\u201d")): d.text(20, y, a, 15, 1, OCHRE, 50); d.text(76, y, s, 14.5, 0, INK, 306); y += 26
end(d, y + 4, "The writer thinks that he is beginning. For the readers, this is the third time.")

d = D("squeezed-to-the-truth", "The room gets smaller"); y = d.y + 6
for w, h, t, s, c in ((360, 86, "A page", "why, who decided, thanks to the hall committee, what we shall discuss, date, place, time", WHITE), (290, 64, "A notice", "why, date, place, time", MIST), (216, 64, "An SMS", "date, place, time", STEEL), (150, 64, "A shout", "\u201cSaturday, ten!\u201d", GOLD)): d.add(R(20, y, w, h, c, 0, NAVY, 1.4)); d.text(34, y + 24, t, 15, 1, NAVY, w - 26); d.text(34, y + 46, s, 14.5, 0, INK, w - 24); y += h + 10
end(d, y + 14, "What is left at the bottom is what the message was for.")

d = D("what-may-change", "What may change, and what may not"); y = d.y + 4
end(d, table(d, y, ("", "Parents", "Teachers", "Board"), (("{b:The fact}", "{b:15%, from September}", "{b:15%, from September}", "{b:15%, from September}"), ("First line", "Thank you", "The review you asked for", "The costings"), ("Form", "A letter", "A meeting, then a memo", "One page"), ("Request", "See the bursar", "Send parents to him", "Approve it")), (20, 98, 196, 300), 14), "The top row is copied, never retyped.")
