"""Lesson pictures for Scriptwriting for Stage and Screen. Run: python3 scripts/drawings/scriptwriting-for-stage-and-screen.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("scriptwriting-for-stage-and-screen")

d = D("one-worry-four-ways", "One worry, four ways"); y = d.y + 4
end(d, table(d, y, ("Form", "What the audience gets"), (("{b:A story}", "\u201cShe was worried about her son.\u201d"), ("{b:The stage}", "She lifts the cloth, looks at the cold food, and covers it again."), ("{b:The screen}", "Very close: her phone. 11.48 p.m. No messages."), ("{b:Radio}", "An okada comes near. A chair scrapes back. The okada goes by.")), (20, 130), 15) - 6)

d = D("a-logline-in-four-parts", "A logline in four parts"); y = d.y
y = sheet(d, y, "When {h1:a dying man\u2019s will leaves the family house to the son who walked out ten years ago,} {h2:his widow} must decide whether to {h3:fight her own child in court} or {h4:open the door she locked behind him.}", 16)
end(d, notes(d, y + 6, "The event that starts it", "The character", "The choice, and the obstacle", "What is at stake") - 6)

d = D("bartimaeus-will-not-stop", "He will not stop"); y = d.y + 200
for i in range(6):
    x = 24 + i * 59; h = 34 + i * 30; d.add(R(x, y - h, 57, h, (STEEL, NAVY, STEEL, GOLD, STEEL, GOLD)[i], 0, NAVY, 1.1)); d.dot(x + 28.5, y - h - 18, i + 1)
hline(d, 20, y, 382)
y = notes(d, y + 28, "He hears that it is Jesus, and cries out", "\u201cMany charged him that he should hold his peace\u201d", "\u201cHe cried the more a great deal\u201d", "Jesus stands still, and calls him", "He casts away his garment, and comes", "\u201cWhat wilt thou that I should do unto thee?\u201d", size=14.5)
end(d, key(d, y + 4, (NAVY, "The obstacle"), (STEEL, "What he does"), (GOLD, "The answer")) - 8)

d = D("the-last-bus-as-a-graph", "The trouble in \u201cThe Last Bus\u201d"); y = d.y + 26; H = 190
q, X, Y = line(d, y, ((0, 6), (10, 26), (25, 48), (50, 68), (74, 90), (86, 100), (93, 40), (100, 10)), (), H, (0, 100), (0, 108), x0=36)
for a, b, s in ((0, 25, "Act One"), (25, 75, "Act Two"), (75, 100, "Act Three")):
    d.text((X(a) + X(b)) / 2, y - 8, s, 13.5, 1, NAVY, 150, "middle")
    if b < 100: d.add(P(f"M{X(b):g} {y-20:g}V{y+H:g}", s=GREY, sw=1.2).replace("<path", '<path stroke-dasharray="4 4"'))
for i, (a, b, dx, dy) in enumerate(((10, 26, 0, -20), (25, 48, -16, -14), (50, 68, 0, -20), (74, 90, -20, -4), (86, 100, 22, 2)), 1): d.dot(X(a) + dx, Y(b) + dy, i)
d.text(200, y + H + 20, "from the first minute to the last", 13, 0, MUTED, 300, "middle")
end(d, notes(d, y + H + 50, "She misses the bus", "Rain. Her phone dies.", "Midpoint: his mother has died", "Crisis: \u201cWhy were you cruel to her?\u201d", "Climax: she tells the truth", size=14.5) - 6)

d = D("nehemiah-in-seven-beats", "How much danger is he in?"); y = d.y + 20
q, X, Y = line(d, y, ((1, 74), (2, 98), (3, 70), (4, 64), (5, 72), (6, 36), (7, 8)), [(i, str(i)) for i in range(1, 8)], 180, (.7, 7.3), (0, 100), ((96, "danger"), (8, "safety")), x0=70)
d.text(221, q - 6, "beat", 13, 0, MUTED, 80, "middle")
end(d, notes(d, q + 24, "The king notices his sad face", "\u201cThen I was very sore afraid\u201d", "\u201cFor what dost thou make request?\u201d", "\u201cSo I prayed to the God of heaven\u201d", "He asks to go and build", "\u201cHow long shall thy journey be?\u201d", "The king grants letters and timber", size=14.5) - 6)

d = D("eight-scenes-and-six", "Eight scenes, then six"); y = d.y + 12
for t, s in (("First outline", (0, 0, 0, 0, 0, 1, 2, 1)), ("After the rewrite", (0, 1, 3, 1, 2, 1))):
    d.text(20, y + 4, t, 15, 1, NAVY); y += 18
    for i, k in enumerate(s): d.add(R(20 + i * 45, y, 39, 50, (WHITE, STEEL, GOLD, CREAM)[k], 0, NAVY, 1.3)); d.text(39.5 + i * 45, y + 31, str(i + 1), 16, 1, NAVY, 30, "middle")
    y += 84
end(d, key(d, y - 6, (WHITE, "People are introduced; nothing is wrong"), (STEEL, "Trouble"), (CREAM, "A new complication"), (GOLD, "The turning point")) - 8)

d = D("forty-words-to-eight", "Who is speaking, and how much?"); y = d.y + 8
for t, a, b in (("Before", 43, 0), ("After", 8, 6)):
    d.text(20, y + 4, t, 15.5, 1, OCHRE); y += 24
    for n, v, c in (("Tola", a, STEEL), ("Ibrahim", b, GOLD)):
        d.text(20, y + 16, n, 14.5, 0, INK, 80); d.add(R(90, y, max(v * 5.8, 1.5), 24, c, 0, NAVY, 1.1)); d.text(98 + v * 5.8, y + 17.5, f"{v}", 14.5, 1, NAVY, 40); y += 33
    y += 14
end(d, y, "Words spoken by each. In the second version there is also a silence.")

d = D("one-scarf-three-scenes", "One scarf, three scenes"); y = d.y + 30
d.add(P(f"M66 {y:g}H334", s=NAVY, sw=2))
for x, t, w, s in ((66, "The ward, morning", "a nuisance", "Tola pushes it aside."), (200, "The car, that night", "a question", "On the back seat, reflected in the window."), (334, "The house, next day", "a person", "She lays her flowers beside it.")):
    d.add(P(f"M{x-19} {y+9}L{x} {y-17}L{x+19} {y+9}C{x+8} {y+3} {x-8} {y+3} {x-19} {y+9}z", ROYAL, NAVY, 1.3))
    q = d.text(x, y + 36, t, 13.5, 1, NAVY, 112, "middle"); q = d.text(x, max(q, y + 74), s, 13.5, 0, INK, 116, "middle"); d.text(x, y + 156, w, 15.5, 1, OCHRE, 120, "middle")
end(d, y + 176)

d = D("a-page-of-screenplay", "A page of screenplay"); y = d.y; d.add(R(20, y, 360, 300, WHITE, 0, NAVY, 1.4))
def ln(q, x, s, n=0, w=300):
    if n: d.dot(37, q - 5, n, r=11)
    return d.text(x, q, s, 14, 0, INK, w)
ln(y + 40, 58, "EXT. BUS STOP \u2013 NIGHT", 1); q = ln(y + 78, 58, "Rain. TOLA (30s, nurse\u2019s uniform) shelters under a broken roof. A car slows. IBRAHIM leans across.", 2, 306)
q += 14; ln(q, 200, "TOLA", 3); ln(q + 22, 164, "(not looking at him)", 4); ln(q + 44, 126, "I missed the bus.", 5)
ln(q + 82, 188, "IBRAHIM"); ln(q + 104, 126, "I know. I saw.")
end(d, notes(d, y + 328, "Scene heading: where, and when", "Action: only what we see and hear", "Character name, in capitals", "Parenthetical: use it rarely", "Dialogue, in a narrow column", size=14.5) - 6)

d = D("the-queue-from-above", "\u201cThe Queue\u201d, from above"); y = d.y + 4
d.add(R(20, y, 360, 210, PALE, 0, NAVY, 1.6)); d.add(R(166, y - 4, 68, 9, WHITE) + P(f"M166 {y}v-6M234 {y}v-6", s=NAVY, sw=1.6)); d.text(200, y + 24, "door", 13, 0, MUTED, 60, "middle")
for x in (300, 260, 220, 180): d.add(C(x, y + 112, 11, STEEL, NAVY))
d.add(R(326, y + 86, 40, 54, MIST, 0, NAVY, 1.2)); d.text(346, y + 162, "counter", 13, 0, MUTED, 60, "middle")
d.arrow(f"M30 {y+60}C120 {y+56} 200 {y+60} 288 {y+96}"); d.arrow(f"M300 {y+128}C290 {y+158} 268 {y+158} 262 {y+128}"); d.arrow(f"M176 {y+126}C170 {y+168} 140 {y+176} 110 {y+176}"); d.arrow(f"M200 {y+34}C196 {y+80} 140 {y+60} 128 {y+120}C126 {y+150} 190 {y+180} 238 {y+176}", 1)
d.dot(58, y + 58, 1); d.dot(282, y + 162, 2); d.dot(98, y + 178, 3); d.dot(128, y + 104, 4)
for r in range(2):
    for i in range(12): d.add(C(46 + i * 28, y + 236 + r * 20, 6, WHITE, GREY))
d.text(200, y + 284, "the audience", 13.5, 0, MUTED, 200, "middle")
end(d, notes(d, y + 312, "The businessman pushes in from the side", "The old woman is moved back", "The young man gives up his place", "The manager comes out to greet her", size=14.5) - 6)

d = D("how-close-is-the-camera", "How close is the camera?"); y = d.y
def frame(y, s, sub):
    d.add(R(20, y, 216, 122, MIST, 0, NAVY, 1.8)); d.text(250, y + 46, s, 15.5, 1, NAVY, 132); d.text(250, y + 72 if width(s, 15.5, 1) <= 132 else y + 92, sub, 14, 0, INK, 132)
frame(y, "The kitchen", "Where are we?")
d.add(R(44, y + 28, 38, 74, STEEL, 0, NAVY, 1.2) + P(f"M20 {y+102}H236", s=NAVY, sw=1.2) + R(110, y + 74, 62, 5, DEEP, 0, NAVY, 1) + P(f"M116 {y+79}V{y+102}M166 {y+79}V{y+102}", s=NAVY, sw=2) + R(188, y + 24, 34, 28, WHITE, 0, NAVY, 1.2) + P(f"M205 {y+24}v28", s=NAVY, sw=1) + P(f"M100 {y+64}V{y+102}M100 {y+84}h12M182 {y+64}V{y+102}M182 {y+84}h-12", s=NAVY, sw=2))
y += 140; frame(y, "The table", "Who is missing?")
d.add(P(f"M20 {y+92}H236", s=NAVY, sw=1.4) + R(20, y + 92, 216, 30, DEEP, 0, NAVY, 1.4) + P(f"M46 {y+92}V{y+26}M66 {y+92}V{y+26}M46 {y+40}H66M46 {y+58}H66M190 {y+92}V{y+26}M210 {y+92}V{y+26}M190 {y+40}H210M190 {y+58}H210", s=NAVY, sw=3) + f'<ellipse cx="98" cy="{y+92}" rx="24" ry="5" fill="#fff" stroke="{NAVY}" stroke-width="1.3"/>' + P(f"M134 {y+92}C140 {y+76} 178 {y+76} 184 {y+92}z", CREAM, NAVY, 1.3))
y += 140; frame(y, "The plate", "What has she done about it?")
d.add(R(20, y + 84, 216, 38, DEEP, 0, NAVY, 1.4) + f'<ellipse cx="128" cy="{y+90}" rx="94" ry="16" fill="#fff" stroke="{NAVY}" stroke-width="1.6"/>' + P(f"M44 {y+88}C60 {y+34} 196 {y+34} 212 {y+88}C200 {y+98} 180 {y+84} 164 {y+96}C146 {y+86} 124 {y+100} 104 {y+90}C84 {y+100} 60 {y+86} 44 {y+88}z", CREAM, NAVY, 1.6) + P(f"M96 {y+52}C90 {y+66} 86 {y+76} 84 {y+88}M150 {y+50}C158 {y+64} 164 {y+76} 164 {y+90}", s=OCHRE, sw=1.4))
end(d, y + 132)

d = D("twelve-seconds-of-market", "Twelve seconds of market"); y = d.y + 14; X = lambda s: 104 + s * 23
for s in range(0, 13, 2): d.add(P(f"M{X(s)} {y+6:g}V{y+206:g}", s="#d5dbe2", sw=1)); d.text(X(s), y, str(s), 13, 0, MUTED, 30, "middle")
for i, (n, bs) in enumerate((("Market", ((0, 3, 30, GREY), (3, 12, 14, STEEL))), ("Generator", ((0, 12, 10, STEEL),)), ("Mama Risi", ((2, 5, 26, GOLD), (7, 9, 26, GOLD))), ("Chidi", ((5, 7, 26, NAVY), (9, 12, 26, NAVY))))):
    q = y + 34 + i * 46; d.text(20, q + 5, n, 14, 1, NAVY, 84)
    for a, b, h, c in bs: d.add(R(X(a), q - h / 2, (b - a) * 23 - 1.5, h, c, 0, NAVY, 1))
y += 226; d.text(X(6), y, "seconds", 13, 0, MUTED, 80, "middle")
end(d, y + 30, "\u201cFresh tomatoes!\u201d  \u201cHave you heard?\u201d  \u201cWhat is it?\u201d  \u201cThey\u2019re closing the market.\u201d")

d = D("six-minutes-of-waiting", "Six minutes of waiting"); y = d.y + 4
y = stack(d, y, (("Before the table read", "20 minutes", ((6, CREAM), (14, STEEL))), ("After it", "16 minutes", ((2, CREAM), (14, STEEL)))), 360)
end(d, key(d, y, (CREAM, "Minutes before anything goes wrong"), (STEEL, "Minutes of story")) - 8)

d = D("what-was-agreed", "What was agreed"); y = d.y + 4
end(d, table(d, y, ("The question", "The answer, in writing"), (("How many rewrites?", "{b:Two}"), ("May the church perform it?", "{b:Yes,} at its own events, with no more to pay"), ("May another church?", "{b:Only} with the writer\u2019s licence"), ("Who keeps the copyright?", "{b:The writer}"), ("Is the writer named?", "{b:Yes,} in programmes and recordings")), (20, 200), 14.5) - 6)

d = D("thirty-seconds", "Thirty seconds"); y = d.y
y = sheet(d, y, "\u201c\u2018Two Plates\u2019 is {h1:a ten-minute short film set in one kitchen with two actors.} {h2:A widow who cooks for her absent son} every night {h3:invites a hungry water-seller in for dinner, and the meal changes them both.} It speaks to {h4:family breakdown and hospitality,} and could be shot in two days with a small crew. {h5:I have written three church dramas} \u2026\u201d", 14.5)
end(d, notes(d, y + 6, "What it is, and what it will cost", "Who", "What happens", "Why it matters", "Why you", size=14.5) - 6)
