"""Lesson pictures for Digital Tools and Workflows. Run: python3 scripts/drawings/digital-tools-and-workflows-for-writers.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("digital-tools-and-workflows-for-writers")

def bb(x, y, w, h, s, f, b=0, c=NAVY, size=14.5): d.add(R(x, y, w, h, f, 0, NAVY, 1.3)); d.text(x + w / 2, y + (h / 2 + 5 if len(s) * size * .52 < w - 12 else h / 2 - 5), s, size, b, c, w - 10, "middle")
d = D("the-road-of-one-essay", "The road of one essay"); y = d.y + 14
for i, (h, L) in enumerate((("Before", (("types it in phone notes", MIST), ("retypes it all, at the computer room", RED), ("formats it", MIST), ("sends it", MIST))), ("After", (("types it in one document", GOLD), ("opens the same one, and formats it", GOLD), ("sends it", GOLD))))):
    X = 20 + i * 190; d.text(X, y, h, 15, 1, NAVY, 160); q = y + 14
    for j, (s, f) in enumerate(L): bb(X, q, 170, 50, s, f, 0, WHITE if f == RED else NAVY); j < len(L) - 1 and d.arrow(f"M{X+85} {q+52}V{q+68}"); q += 72
end(d, y + 316, "The new way also leaves a copy in the cloud. She did not buy anything.")

d = D("two-hours-to-forty-minutes", "Six hundred words, in minutes"); y = d.y + 12
for h, r in (("Before: 120 minutes", ((95, "two fingers", STEEL), (25, "mending", MIST))), ("After: 40 minutes", ((8, "", GOLD), (32, "editing", MIST)))):
    d.text(20, y, h, 15, 1, NAVY, 300); x = 20
    for v, s, f in r: d.add(R(x, y + 12, v * 3, 44, f, 0, NAVY, 1.3)); s and d.text(x + v * 1.5, y + 39, s, 14, 0, INK, v * 3 - 2, "middle"); x += v * 3
    if x < 300: d.add(f'<rect x="{x+3}" y="{y+12}" width="{380-x-3}" height="44" fill="none" stroke="{OCHRE}" stroke-width="1.6" stroke-dasharray="5 4"/>'); d.text((x + 383) / 2, y + 39, "80 minutes saved", 14.5, 1, OCHRE, 200, "middle"); d.arrow(f"M32 {y+86}V{y+60}"); d.text(20, y + 102, "speaking it into the phone: 8", 14, 0, INK, 300)
    y += 92
end(d, y + 38, "He still edits every sentence. What he no longer does is hunt for the keys.")

d = D("what-got-the-red-line", "Who got the red line?"); y = d.y
y = sheet(d, y, "We received a letter {h1:form} the {h2:clinc} in {h3:Ikot Ansa} on {h4:31 June.} {h5:Their} are five nurses.", 17)
end(d, table(d, y + 6, ("", "Red line?", "Wrong?"), (("1  form", "no", "yes: from"), ("2  clinc", "yes", "yes: clinic"), ("3  Ikot Ansa", "yes", "no: a real place"), ("4  31 June", "no", "yes: June has 30 days"), ("5  Their", "perhaps", "yes: There")), (20, 140, 226), 15), "It was sure of only one of the four mistakes, and it was wrong about the town.")

d = D("one-tree-of-folders", "One tree of folders"); y = d.y + 14
for l, s, b in ((0, "Writing", 1), (1, "01 Admin", 0), (1, "02 Projects", 1), (2, "2027-01 Youth Camp Programme", 1), (3, "Drafts", 1), (4, "YouthCamp-v1-2027-01-06", 2), (4, "YouthCamp-v2-2027-01-11", 2), (4, "YouthCamp-v3-2027-01-14", 2), (3, "Sources", 0), (3, "Images", 0), (3, "Final", 0), (1, "03 Reference", 0), (1, "04 Archive", 0)):
    X = 20 + l * 22; l and d.add(P(f"M{X-14} {y-22}V{y+2}H{X-3}", s="#9fb0c3", sw=1.2))
    if b < 2: d.add(P(f"M{X} {y-7}h6l3 3h9v12h-18z", GOLD if b else MIST, NAVY, 1))
    else: d.add(R(X + 3, y - 7, 11, 14, WHITE, 0, NAVY, 1))
    d.text(X + 26, y + 5, s, 14.5, b == 1, NAVY if b < 2 else INK, 370 - X); y += 28
end(d, y + 6, "Every project gets the same four sub-folders, even if one of them stays empty.")

d = D("three-two-one", "Three copies, two kinds, one away"); y = d.y + 62
d.add(P(f"M20 {y}L118 {y-48}L216 {y}V{y+182}H20Z", PALE, NAVY, 1.6)); d.text(118, y - 10, "home", 14, 0, MUTED, 80, "middle")
for a, b, n, s, t, f in ((34, y + 8, "1", "Laptop", "where you work", MIST), (34, y + 96, "2", "External drive", "every Friday", STEEL), (244, y + 52, "3", "The cloud", "elsewhere", GOLD)): w = 168 if a < 100 else 136; d.add(R(a, b, w, 74, f, 0, NAVY, 1.4)); d.text(a + 12, b + 29, f"{n}  {s}", 15.5, 1, NAVY, w - 14); d.text(a + 30, b + 53, t, 14, 0, INK, w - 34)
d.arrow(f"M204 {y+45}H224V{y+80}H241")
y += 206; end(d, table(d, y, ("What goes wrong", "Reaches", "Safe"), (("a power surge", "1", "2, 3"), ("a thief in the house", "1, 2", "3"), ("a wrong deletion, synced", "1, 3", "2")), (20, 214, 300), 15), "In every row, at least one copy is left. That is the whole idea.")

d = D("one-inbox", "Many doors, one basket"); y = d.y + 6
for i, s in enumerate(("a sermon", "the market", "a book", "a voice note", "2 a.m.")): bb(20, y + i * 48, 104, 38, s, MIST); d.add(P(f"M126 {y+19+i*48}L160 {y+115}", s=NAVY, sw=1.4))
bb(162, y + 82, 84, 66, "INBOX", GOLD, 1); d.text(204, y + 168, "every Friday", 13.5, 0, MUTED, 90, "middle")
for i, s in enumerate(("project folder", "reference", "the bin")): bb(280, y + 28 + i * 66, 100, 42, s, STEEL if i < 2 else WHITE); d.arrow(f"M248 {y+115}L276 {y+49+i*66}")
end(d, y + 270, "An empty inbox on Friday evening is a very quiet kind of happiness.")

d = D("drag-one-heading", "Drag one heading"); y = d.y + 18
for i, (h, L) in enumerate((("Before", ("Background", "What we did", "What it cost", "Who was helped")), ("After", ("Who was helped", "Background", "What we did", "What it cost")))):
    X = 20 + i * 200; d.text(X, y, h, 15, 1, NAVY, 150)
    for j, s in enumerate(L): q = y + 14 + j * 66; g = s == "Who was helped"; d.add(R(X, q, 160, 58, GOLD if g else MIST, 0, NAVY, 1.2)); d.text(X + 10, q + 21, s, 14.5, 1, NAVY, 146); [d.add(R(X + 10, q + 32 + k * 8, 138 - k * 30, 3, NAVY if g else "#9fb0c3")) for k in range(3)]
d.arrow(f"M182 {y+240}C204 {y+230} 196 {y+60} 216 {y+46}"); end(d, y + 298, "The three lines under it stand for four pages. Nothing was cut, and nothing was pasted.")

d = D("where-the-words-were", "Where the words were"); y = d.y + 6
for s, a, b in (("Summary", 200, 180), ("Background", 780, 480), ("Activities", 760, 610), ("Results", 560, 460), ("Finance", 340, 255)): g = s == "Background"; d.text(20, y + 22, s, 15, g, NAVY, 100); d.add(R(116, y, a * .27, 17, "#c3ccd6", 0, NAVY, .9)); d.add(R(116, y + 18, b * .27, 17, GOLD if g else ROYAL, 0, NAVY, .9)); d.text(122 + a * .27, y + 13, str(a), 13.5, 0, MUTED, 50); d.text(122 + b * .27, y + 32, str(b), 13.5, 1, NAVY, 50); y += 50
key(d, y + 2, ("#c3ccd6", "v2: 2,640 words"), (ROYAL, "sent: 1,985 words")); end(d, y + 64, "Nearly half of the cutting was done in one section. (Gold: 300 words, now in a file called Cuttings.)")

d = D("twenty-files-or-one", "Twenty files, or one"); y = d.y + 14
d.text(20, y, "By attachment", 15, 1, NAVY, 200); y += 16
for i in range(20): X, Y = 20 + (i % 5) * 40, y + i // 5 * 40; d.add(P(f"M{X} {Y}h20l8 8v24h-28z", MIST, NAVY, 1)); [d.add(R(X + 5, Y + 13 + k * 6, 18, 2.5, "#9fb0c3")) for k in range(3)]
d.text(300, y + 62, "?", 56, 1, RED, 60, "middle"); d.text(300, y + 102, "Which one goes to the printer?", 14, 0, INK, 150, "middle"); y += 178
d.text(20, y, "By one shared link", 15, 1, NAVY, 200); y += 16; d.add(P(f"M20 {y}h62l18 18v68h-80z", GOLD, NAVY, 1.4)); [d.add(R(32, y + 28 + k * 12, 54, 4, NAVY)) for k in range(4)]
d.text(124, y + 24, "one document, at one address", 15, 1, NAVY, 256); d.text(124, y + 48, "Every change is kept in its history, with a name and a time.", 14.5, 0, INK, 250); end(d, y + 120, "Five people and four rounds of changes, in both.")

d = D("five-parts-of-a-delivery", "A delivery that needs no reply"); y = d.y
y = sheet(d, y, "Dear Mrs Bello, Please find attached {h1:my article \u2018Clean Water in Rural Kwara\u2019} {h2:(1,180 words)} for {h3:the April issue, as agreed on 3 March.} The two photographs are my own, and {h4:the people pictured gave permission.} Thank you, and I look forward to your comments. {h5:Adaeze Okafor, 0803 000 0000}", 15.5, head="Draft article: Clean Water in Rural Kwara")
end(d, notes(d, y + 4, "What it is", "How long it is", "What it is for, and what was agreed", "The question she would have asked", "How to reach the writer"), "The subject line at the top says it all again, for the day when she has to search for it.")

d = D("one-day-six-hours-of-light", "A day with six hours of power"); y = d.y + 14; X = lambda h: 20 + h * 15
d.add(R(20, y, 360, 48, NAVY, 0, NAVY, 1.4)); [d.add(R(X(a), y, X(b) - X(a), 48, GOLD, 0, NAVY, 1.4)) for a, b in ((5, 7), (18, 22))]
[d.text(X(h), y + 68, s, 13.5, 0, INK, 60, "middle") for h, s in ((5, "5"), (7, "7 a.m."), (12, "noon"), (18, "6 p.m."), (22, "10"))]; d.text(X(6), y + 30, "on", 14, 1, NAVY, 28, "middle"); d.text(X(20), y + 30, "on", 14, 1, NAVY, 60, "middle"); d.text(X(12.5), y + 30, "off", 14, 1, WHITE, 60, "middle"); y += 100
end(d, table(d, y, ("While it is on", "While it is off"), (("charge everything", "plan on paper"), ("type and format", "read printed notes"), ("send and sync, at 9 p.m.", "talk to people"), ("download for tomorrow", "mark up a printout")), (20, 210), 15), "He used to wait for the light in order to think. Now he thinks in the dark, and types in the light.")

d = D("one-bulletin-one-week", "One bulletin, one week"); y = d.y + 14
for i, (h, m) in enumerate((("Sun", 3), ("Mon", 3), ("Tue", 4), ("Wed", 40), ("Thu", 45), ("Fri", 25))): X = 20 + i * 61; d.add(R(X, y + 144 - m * 2.8, 54, m * 2.8, STEEL if m > 9 else MIST, 0, NAVY, 1.2)); d.text(X + 27, y + 137 - m * 2.8, str(m), 14.5, 1, NAVY, 40, "middle"); d.text(X + 27, y + 164, h, 14.5, 1, NAVY, 54, "middle"); m > 9 and d.add(R(X + 20, y + 174, 14, 14, GOLD, 0, NAVY, 1.1))
hline(d, 20, y + 144, 380, NAVY, 1.4); y += 214
end(d, notes(d, y + 6, "Sunday to Tuesday: drop each notice into one file", "Wednesday: template, fill it in, share it", "Thursday: accept changes, checklist, PDF", "Friday: print and post"), "Minutes: 120 in all. A gold square means a copy was saved. It used to take the whole of Thursday night.")
