"""Lesson pictures for Inclusive and Respectful Language. Run: python3 scripts/drawings/inclusive-and-respectful-language.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

dash = lambda path, c: P(path, s=c, sw=2.2).replace("/>", ' stroke-dasharray="6 5"/>')

course("inclusive-and-respectful-language")

d = D("two-ways-to-introduce-a-child", "The same children, twice"); y = d.y
y = sheet(d, y, "This term we admitted some children from the IDP camp. {r:These poor children} are {r:mostly illiterate} and come from {r:backward villages,} but we are doing our best to {r:civilise them.}", 15, head="The first newsletter")
y = sheet(d, y, "This term we welcomed {h:23 children} whose families were {h:displaced by violence.} Many {h:missed two or more years} of school, so we have started a reading class. They have brought {h:energy and courage.}", 15, head="The second")
end(d, y, "Take out the red words, and the first has almost no facts left. The second is made of them.")

d = D("does-it-belong-in-the-story", "Does it belong in the story?"); y = d.y + 6
d.text(20, y + 6, "The detail: \u201cHe is seventy-four.\u201d", 16, 1, NAVY, 360); y += 26
for s, a, g in (("He was robbed at the market on Tuesday.", "Leave it out.", 0), ("He passed his first school examination.", "Keep it. It is the story.", 1), ("He wrote to the council about the drains.", "Leave it out.", 0)): d.add(R(20, y, 360, 60, GOLD if g else WHITE, 0, NAVY, 1.2)); d.text(32, y + 25, s, 15, 0, INK, 340); d.text(32, y + 47, a, 14.5, 1, NAVY, 340); y += 68
end(d, y + 10, "Now try it with his tribe, his church, and his limp. The detail is never wrong or right alone.")

d = D("from-soft-to-clear", "Harsh, clear, foggy"); y = d.y + 6
for i, (h, c) in enumerate((("Harsh", RED), ("Clear", NAVY), ("Foggy", GREY))): d.text((67, 195, 328)[i], y + 6, h, 15, 1, c if c != GREY else MUTED, 110, "middle")
y += 18
for a, b, c in (("thief", "spent \u20a6850,000 without approval", "irregular-ities"), ("cripple", "uses a wheelchair", "differently abled"), ("the wretched", "cannot pay the fees", "the less privileged"), ("useless", "failed three subjects", "has potential")):
    for i, s in enumerate((a, b, c)):
        x = 20 + (0, 100, 256)[i]; w = (94, 150, 104)[i]; s = s.replace("irregular-ities", "irregularities"); d.add(R(x, y, w, 56, (WHITE, GOLD, MIST)[i], 0, (RED, NAVY, NAVY)[i], 1)); ls = d.lines(s, 14, i == 1, w - 12); d.text(x + w / 2, y + (33 if len(ls) == 1 else 24), s, 14, i == 1, (RED, NAVY, MUTED)[i], w - 12, "middle")
    y += 62
end(d, y + 12, "The left side insults, and the right side hides. Only the middle can be checked.")

d = D("one-headline-taken-apart", "What did the reporter really know?"); y = d.y
y = sheet(d, y, "{r1:Fulani herdsmen} attacked Tiv farmers {r2:again,} as they {r3:always} do.", 17)
y = notes(d, y + 2, "Who says so? No arrests have been made.", "Since when? How many times?", "Millions of people, for ever?")
y = sheet(d, y + 6, "{h:Armed men} attacked {h:two farming villages} on {h:Tuesday night,} {h:according to} the local government chairman.", 16, head="What could be checked")
end(d, y, "The fair sentence is not softer. It has more facts in it.")

d = D("conviction-and-courtesy", "Firm, and courteous"); y = d.y + 6
for i, (h, s, g) in enumerate((("Firm and rude", "\u201cThose fools worship idols.\u201d", 0), ("Firm and courteous", "\u201cWe believe Jesus is the only way. May we tell you why?\u201d", 1), ("Vague and rude", "\u201cOh, those people\u2026\u201d", 0), ("Vague and courteous", "\u201cAll roads lead somewhere.\u201d", 0))):
    x, yy = 48 + i % 2 * 168, y + i // 2 * 122; d.add(R(x, yy, 164, 118, GOLD if g else WHITE, 0, NAVY, 1.4 if g else 1)); d.text(x + 10, yy + 26, h, 14, 1, NAVY, 152); d.text(x + 10, yy + 50, s, 14, 0, INK if not g else NAVY, 146)
d.arrow(f"M36 {y+240:g}V{y:g}"); d.arrow(f"M48 {y+252:g}H380"); d.add(f'<g transform="rotate(-90 26 {y+120:g})">' + T(26, y + 120, "plainer about belief", 13.5, 1, ROYAL, "middle") + "</g>"); d.text(214, y + 272, "more courteous", 13.5, 1, ROYAL, 160, "middle")
end(d, y + 302, "Paul at Athens stands in the gold square. Read Acts 17 again, and listen to how he begins.")

d = D("who-is-doing-what", "Who was given which work?"); y = d.y + 6
for h, ws, c in (("Six men", ("manager", "pastor", "engineer", "doctor", "farmer", "driver"), STEEL), ("Six women", ("nurse", "cook", "secretary", "cook", "mother", "cleaner"), GOLD)):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 18
    for i, w in enumerate(ws): x = 20 + i % 3 * 122; yy = y + i // 3 * 44; d.add(R(x, yy, 116, 38, c, 0, NAVY, 1)); d.text(x + 58, yy + 25, w, 15, 0, INK, 110, "middle")
    y += 106
end(d, y + 2, "Twelve examples from one set of lessons. (Invented.) Nobody said that women cannot be engineers. Nobody needed to.")

d = D("what-is-in-the-way", "What is in the way?"); y = d.y + 10
def chair(d, x, y): d.add(C(x, y - 15, 15, "none", NAVY) + C(x, y - 15, 14, "none", NAVY) + C(x + 22, y - 6, 6, "none", NAVY) + P(f"M{x-4:g} {y-50:g}v26h24l4 18M{x-4:g} {y-42:g}h-9", s=NAVY, sw=2.2))
g = y + 130
for x0, k in ((20, 0), (208, 1)):
    d.add(R(x0 + 118, g - 118, 50, 82, WHITE, 0, NAVY, 1.6) + C(x0 + 126, g - 76, 2, NAVY) + P(f"M{x0:g} {g:g}h172", s=NAVY, sw=1.6))
    if k: d.add(P(f"M{x0+50:g} {g:g}L{x0+112:g} {g-36:g}H{x0+172:g}V{g:g}Z", GOLD, NAVY, 1.5))
    else: d.add(P(f"M{x0+76:g} {g:g}v-12h14v-12h14v-12h68v36z", "#e7c9c4", RED, 1.6))
    chair(d, x0 + 20, g - 1)
d.text(106, g + 26, "\u201cShe cannot come in.\u201d", 14.5, 1, RED, 180, "middle"); d.text(294, g + 26, "\u201cWe can build a ramp.\u201d", 14.5, 1, NAVY, 180, "middle")
end(d, g + 58, "The chair is the same. The sentence on the left blames her, and it is the steps that are in the way.")

d = D("whose-news-is-it", "Whose news is it?"); y = d.y + 6
for s, a, g in (("Mr Audu himself", "may tell anyone he likes", 1), ("his wife", "asks him first", 0), ("his pastor", "asks him first", 0), ("the prayer group", "is not a noticeboard", 0), ("the newsletter", "asks him, and shows it first", 0)): d.add(R(20, y, 360, 38, GOLD if g else WHITE, 0, NAVY, 1.1)); d.text(32, y + 25, s, 14.5, 1, NAVY, 130); d.text(158, y + 25, a, 14, 0, INK, 220); y += 44
end(d, y + 12, "\u201cPlease pray for me\u201d is not the same as \u201cPlease tell everybody.\u201d")

d = D("where-will-he-sit", "Where will he sit?"); y = d.y + 6
d.add(R(20, y, 360, 236, WHITE, 0, NAVY, 1.8)); d.add(R(176, y + 232, 48, 8, WHITE)); d.text(200, y + 256, "one door", 13.5, 0, MUTED, 90, "middle")
for r in range(3):
    for c in range(7): c == 3 or d.add(R(52 + c * 45, y + 62 + r * 40, 26, 20, MIST, 0, NAVY, .8))
d.add(R(232, y + 22, 34, 26, GOLD, 0, NAVY, 1.4)); d.add(dash(f"M194 {y+230:g}V{y+35:g}H226", OCHRE)); d.add(dash(f"M208 {y+230:g}V{y+204:g}H322", RED)); d.add(R(326, y + 194, 34, 20, WHITE, 0, RED, 1.4))
d.text(272, y + 40, "gold ring", 13.5, 1, OCHRE, 90); d.text(364, y + 189, "the floor", 13.5, 1, RED, 90, "end")
y += 284
d.text(20, y, "\u201cSit thou here in a good place\u201d", 14.5, 1, OCHRE, 360); d.text(20, y + 24, "\u201cStand thou there, or sit here under my footstool\u201d", 14.5, 1, RED, 366)
end(d, y + 54, "James 2:3. Neither sentence has a rude word in it.")

d = D("who-has-the-verbs", "Who has the verbs?"); y = d.y
y = sheet(d, y, "{r:We} found Mrs Okon in great need. {r:We} gave her a machine and {r:we} rescued her from poverty. She wept.", 15.5, head="Before: ours 3, hers 1")
y = sheet(d, y, "{h:She came} to the office and {h:asked} for a loan. We lent her \u20a6120,000. {h:She repaid} it in nine months, and now {h:trains} two girls.", 15.5, head="After: hers 4, ours 1")
end(d, y, "The gift was the same size. Only the hero changed.")

d = D("the-same-notice-seen-four-ways", "What reached each reader?"); y = d.y + 4
for x, k in ((20, 0), (208, 1)):
    d.add(R(x, y, 172, 150, MIST if not k else WHITE, 0, NAVY, 1.3))
    if not k:
        for i in range(9): d.add(P(f"M{x+4:g} {y+16+i*16:g}q40 -14 82 0t82 0", s="#cfd6de", sw=5))
        d.text(x + 12, y + 34, "Youth Day!!", 17, 1, "#aab6c4", 150); d.text(x + 12, y + 70, "red = full", 13, 0, "#c98f8a", 150); d.text(x + 12, y + 100, "Click here", 13, 0, "#aab6c4", 150); d.text(x + 12, y + 130, "0800 000 0000", 11.5, 0, "#aab6c4", 150)
    else: d.text(x + 12, y + 30, "Youth Day", 17, 1, NAVY, 150); d.text(x + 12, y + 58, "Saturday 14 August, 9 a.m., Covenant Hall", 14, 0, INK, 150); d.text(x + 12, y + 104, "Morning: full. Afternoon: open.", 14, 0, INK, 150)
y += 176
for s, a in (("weak eyes", 0), ("hears the page", 0), ("an old phone", 0), ("a second language", 0)):
    d.text(200, y + 6, s, 13.5, 0, INK, 126, "middle"); d.add(P(f"M96 {y-4:g}l11 11m0 -11l-11 11", s=RED, sw=2.4) + P(f"M288 {y+1:g}l5 6l11 -14", s=NAVY, sw=2.4)); y += 27
end(d, y + 8, "The second notice is plainer. It is also the only one that four people could use.")

d = D("a-good-correction", "Four parts of a good correction"); y = d.y
y = sheet(d, y, "In our Tuesday edition, {h1:a headline described a boy as \u2018epileptic\u2019} and {h2:suggested he caused panic.} The boy, who has epilepsy, had a seizure, and {h3:traders helped him until his mother arrived.} We have {h4:changed the online headline} \u2026 and {b:apologise for the earlier wording.}", 15.5)
end(d, notes(d, y + 4, "What we said", "What was wrong with it", "What is true", "What we have done, and that we are sorry"), "It does not say \u201cif anybody was offended\u201d.")
