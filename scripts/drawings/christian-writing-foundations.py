"""Lesson pictures for Christian Writing Foundations. Run: python3 scripts/drawings/christian-writing-foundations.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("christian-writing-foundations")
NIGHT, DUSK, WOOD, GREY = "#16294a", "#24406b", "#6d4c2f", "#8a95a3"


# 1.1
d = D("how-far-a-page-travels", "The voice stops. The page goes on."); y = d.y; b = y + 200
d.add(P(f"M48 {y:g}V{b:g}H376", s=NAVY, sw=1.4)); d.text(48, y - 6, "People reached", 12.5, 0, MUTED, 120)
d.add(P(f"M48 {b:g}L64 {b-70:g}H372", s=GREY, sw=3) + P(f"M48 {b:g}L64 {b-14:g}C130 {b-40:g} 170 {b-74:g} 210 {b-100:g}S310 {b-160:g} 372 {b-182:g}", s=ROYAL, sw=3.5))
d.text(370, b - 50, "Sermon: those in the hall", 13.5, 1, MUTED, 220, "end"); d.text(66, b - 124, "Page: passed on, reprinted, kept", 13.5, 1, ROYAL, 140)
for x, s in ((64, "Sunday"), (164, "A month"), (264, "A year"), (356, "Ten years")): d.add(P(f"M{x} {b:g}v5", s=NAVY, sw=1.4)); d.text(x, b + 20, s, 12.5, 0, INK, 80, "middle")
y = d.text(20, b + 50, "This is a sketch, not measured data. A page can also be forgotten: it travels only if somebody finds it worth passing on.", 14, 0, INK, 360); d.save(y - 8)

# 1.2
d = D("truth-and-love", "What do you say to a man who has lost his job?"); y = d.y
b = y + 262
d.add(R(48, y, 166, 131, "#f4f4f2") + R(214, y, 166, 131, CREAM) + R(48, y + 131, 166, 131, MIST) + R(214, y + 131, 166, 131, "#f4f4f2") + P(f"M48 {y:g}V{b:g}H380M214 {y:g}V{b:g}M48 {y+131:g}H380", s=NAVY, sw=1.3))
for x, yy, h, s, c in ((58, y, "True, not kind", "\u201cYou were late to work every week.\u201d", RED), (224, y, "True and kind", "\u201cThis is hard. Shall we work on your CV on Saturday?\u201d", ROYAL), (58, y + 131, "Neither", "\u201cYou must have a secret sin.\u201d", RED), (224, y + 131, "Kind, not true", "\u201cYou will have a better job by Friday.\u201d", RED)):
    z = d.text(x, yy + 26, h, 14, 1, c, 150); d.text(x, z + 6, s, 14, 0, INK, 146)
d.add(f'<g transform="rotate(-90 34 {y+131:g})">' + T(34, y + 131, "More true \u2192", 13, 1, NAVY, "middle") + "</g>"); d.text(214, b + 20, "More kind \u2192", 13, 1, NAVY, 200, "middle")
y = d.text(20, b + 48, "Paul asks for both at once: \u201cspeaking the truth in love\u201d (Ephesians 4:15).", 14, 0, INK, 360); d.save(y - 8)

# 1.3
d = D("how-an-error-spreads", "One careless line, forwarded three times"); y = d.y
rows = [(1, y + 20), (3, y + 92), (9, y + 164), (27, y + 236)]
pos = [[200], [80, 200, 320], [40 + i * 40 for i in range(9)], [26.6 + i * 13.33 for i in range(27)]]
for k in range(3):
    for i, x in enumerate(pos[k]):
        for j in range(3): d.add(P(f"M{x:g} {rows[k][1]:g}L{pos[k+1][i*3+j]:g} {rows[k+1][1]:g}", s="#b3bec9", sw=1.1))
told = [{0}, {0, 1}, {0, 1, 3}, {0, 1, 4, 10}]
for k, (n, yy) in enumerate(rows):
    for i, x in enumerate(pos[k]): d.add(C(x, yy, (11, 9, 7, 5)[k], GOLD if i in told[k] else NAVY, NAVY))
    if k < 2: d.text(24, yy - 12 if k else yy + 5, ("You", "3 friends")[k], 13.5, 1, NAVY, 120)
d.text(24, rows[2][1] - 14, "9", 13.5, 1, NAVY, 40); d.text(24, rows[3][1] + 24, "27 people at the third step", 13.5, 1, NAVY, 300)
yy = rows[3][1] + 50; d.add(C(28, yy, 6, NAVY, NAVY) + C(28, yy + 24, 6, GOLD, NAVY)); d.text(42, yy + 5, "Still believes the false number", 14, 0, INK, 330); d.text(42, yy + 29, "Later saw your correction", 14, 0, INK, 330)
d.save(yy + 30)

# 2.1
d = D("one-target", "Five good things, two different results"); y = d.y
parts = ("Story", "Verse", "Reason", "Example", "Prayer")
for x, ok in ((110, 0), (292, 1)):
    d.text(x, y + 6, "One clear message" if ok else "No single message", 14.5, 1, ROYAL if ok else RED, 176, "middle"); cy = y + 104
    for r, f in ((62, WHITE), (42, MIST), (22, CREAM)): d.add(C(x, cy, r, f, NAVY))
    ends = [(x - 6, cy - 5), (x + 5, cy - 7), (x, cy + 1), (x - 7, cy + 6), (x + 7, cy + 5)] if ok else [(x - 72, cy - 46), (x - 14, cy - 76), (x + 66, cy - 44), (x - 70, cy + 34), (x + 72, cy + 30)]
    for (ex, ey), p, k in zip(ends, parts, range(5)):
        sx, sy = x - 68 + k * 34, cy + 116
        d.add(P(f"M{sx} {sy}L{ex:g} {ey:g}", s=ROYAL if ok else GREY, sw=1.8) + C(ex, ey, 3, GOLD if ok else RED)); d.add(C(sx, sy, 3, NAVY))
        d.add(f'<g transform="rotate(-58 {sx} {sy+52:g})">' + T(sx + 2, sy + 52, p, 12.5, 0, INK, "start") + "</g>")
y = d.text(20, y + 306, "The parts are the same. What changed is that the writer chose where they should land.", 14, 0, INK, 360); d.save(y - 8)

# 2.2
d = D("same-message-two-readers", "\u201cGod is with us while we wait\u201d"); y = d.y
for x in (20, 206): d.add(R(x, y, 174, 200, NIGHT) + R(x, y + 164, 174, 36, "#0c1930"))
d.add(R(36, y + 20, 40, 48, DUSK, 0, GREY) + C(62, y + 36, 7, "#f5e6b8") + R(34, y + 148, 146, 22, WOOD) + R(34, y + 136, 146, 14, ROYAL) + R(30, y + 118, 6, 58, WOOD))
head(d, 92, y + 88, 13); d.add(P(f"M72 {y+138:g}q0 -34 20 -36q20 2 20 36z", GOLD) + P(f"M106 {y+116:g}L124 {y+110:g}", s=SKIN, sw=6))
d.add(R(118, y + 74, 54, 44, WHITE, 3, GREY)); d.text(145, y + 92, "Results:", 11, 1, NAVY, 50, "middle"); d.text(145, y + 107, "not yet", 11, 0, RED, 50, "middle")
d.add(R(226, y + 132, 134, 7, WOOD) + R(236, y + 139, 6, 40, WOOD) + R(344, y + 139, 6, 40, WOOD) + P(f"M293 {y:g}V{y+30:g}", s=GREY, sw=1.5) + P(f"M278 {y+44:g}L286 {y+30:g}H300L308 {y+44:g}z", GOLD))
for x, c, hr in ((244, ROYAL, NAVY), (342, GOLD, NAVY)): head(d, x, y + 86, 13, hr); d.add(P(f"M{x-19} {y+132:g}q0 -30 19 -32q19 2 19 32z", c))
d.add(P(f"M326 {y+84:g}q-3 -22 16 -24q20 2 16 24q-16 -8 -32 0z", "#7d4a33") + P(f"M352 {y+66:g}l13 -7l-3 14z", "#7d4a33")); d.add(R(281, y + 96, 24, 5, WOOD) + R(281, y + 96, 4, 36, WOOD) + R(301, y + 96, 4, 36, WOOD) + R(281, y + 110, 24, 4, WOOD) + C(252, y + 129, 7, WHITE, GREY) + C(334, y + 129, 7, WHITE, GREY))
for x, h, s in ((20, "Waiting for WAEC", "\u201cYou refresh the page again.\u201d"), (206, "Waiting for a child", "\u201cThe house is quiet after supper.\u201d")):
    z = d.text(x, y + 222, h, 14.5, 1, NAVY, 174); d.text(x, z + 1, s, 14, 0, INK, 170)
d.save(y + 264)

# 2.3
d = D("where-the-words-go", "A 900-word article, drawn to scale"); y = d.y
seg = (("Opening", 120, MIST), ("Message", 40, GOLD), ("Point one", 230, WHITE), ("Point two", 230, WHITE), ("Point three", 160, WHITE), ("Closing", 120, MIST))
yy = y; k = .36
for n, w, f in seg:
    h = w * k; d.add(R(20, yy, 130, h, f, 0, NAVY, 1.3))
    if f == WHITE: d.add("".join(R(32, yy + 10 + i * 9, 106 if i % 4 != 3 else 60, 2.5, "#c3ccd6") for i in range(int((h - 12) / 9))))
    d.text(166, yy + h / 2 + 5, n, 14.5, 1, NAVY, 100); d.text(376, yy + h / 2 + 5, f"{w} words", 14, 0, INK, 100, "end"); yy += h
y = d.text(20, yy + 28, "If your opening takes half the page, your help will not fit.", 14, 0, INK, 360); d.save(y - 8)

# 3.1
d = D("fog-and-raven", "Come down the ladder until we can see it"); y = d.y
for i, (s, w, n) in enumerate((("God\u2019s provision", 360, "No picture"), ("He gives us food", 300, "Faint"), ("Bread and meat", 240, "Clear"), ("Ravens bring bread and meat, morning and evening", 180, "We are there"))):
    ls = len(d.lines(s, 14.5, 1, w - 84 if w > 200 else 160)); h = 26 + ls * 19; d.rect(20, y, w if w > 200 else 200, h, (WHITE, MIST, "#b9c8d8", NAVY)[i], NAVY, 0, 1.3)
    d.text(32, y + 28, s, 14.5, 1, WHITE if i == 3 else NAVY, w - 84 if w > 200 else 170); d.text(368 if i == 0 else 20 + (w if w > 200 else 200) + 10, y + 28, n, 13, 0, MUTED, 130, "end" if i == 0 else "start"); y += h + 8
d.arrow(f"M388 {d.y+30:g}V{y-14:g}")
y = d.text(20, y + 20, "1 Kings 17:6 stands on the lowest rung. State a truth at the top if you must, but do not leave the reader there.", 14, 0, INK, 360); d.save(y - 8)

# 3.2
d = D("return-to-the-opening", "Open with a picture. Come back to it."); y = d.y
for n, (lab, full) in enumerate((("Opening: \u201cIn the dark, someone began to sing.\u201d", 0), ("Closing: \u201cBy the last verse nobody missed the light.\u201d", 1))):
    d.add(R(20, y, 360, 118, NIGHT) + R(20, y + 100, 360, 18, "#0c1930") + "".join(R(44 + i * 82, y + 14, 34, 30, DUSK, 0, "#3b5a8a") for i in range(4)) + P(f"M200 {y:g}V{y+14:g}", s=GREY, sw=1.5) + C(200, y + 20, 6, "#3a4657", GREY))
    for i in range(9):
        x = 48 + i * 38; on = full or i == 5
        d.add(C(x, y + 70, 9, SKIN if on else "#26364f") + P(f"M{x-14} {y+102:g}q0 -20 14 -22q14 2 14 22z", (ROYAL, GOLD, "#8fa3ba")[i % 3] if on else "#1d2c45"))
        if on: d.add(C(x, y + 73, 2.4, NAVY) + P(f"M{x+12} {y+58:g}v-13l7 -2v12", s=WHITE, sw=1.5) + C(x + 10, y + 58, 2.6, WHITE) + C(x + 17, y + 55, 2.6, WHITE))
    y = d.text(20, y + 138, lab, 14, 1, NAVY, 360) + 6
d.save(y - 16)

# 3.3
d = D("verse-in-its-place", "Jeremiah 29: read what stands above verse 11"); y = d.y
d.add(R(20, y, 172, 286, WHITE, 0, NAVY, 1.4)); d.text(106, y + 24, "Jeremiah 29", 13, 1, NAVY, 150, "middle")
def vl(n, yy, k, c="#c3ccd6"):
    d.text(32, yy + 5, str(n), 11.5, 1, NAVY, 20)
    for i in range(k): d.add(R(50, yy - 1 + i * 9, 128 if i < k - 1 else 84, 3, c))
Y = {4: 44, 5: 68, 6: 92, 7: 116, 8: 150, 9: 174, 10: 198, 11: 232, 12: 266}
for n, o in Y.items():
    hi = n in (5, 7, 10); 
    if n == 11: d.add(R(28, y + 220, 156, 32, CREAM, 0, NAVY, 1.4))
    vl(n, y + o, 2, NAVY if hi or n == 11 else "#c3ccd6")
for n, h, s in ((5, "Verse 5", "\u201cBuild ye houses\u201d: settle down"), (7, "Verse 7", "\u201cSeek the peace of the city\u201d that holds you captive"), (10, "Verse 10", "\u201cAfter seventy years\u201d God will bring them home"), (11, "Verse 11", "\u201cThoughts of peace, and not of evil\u201d")):
    off = {5: 46, 7: 104, 10: 178, 11: 250}[n]; d.add(P(f"M186 {y+Y[n]:g}L212 {y+off:g}", s=GOLD if n == 11 else ROYAL, sw=1.5)); z = d.text(216, y + off, h, 14, 1, NAVY, 164); d.text(216, z - 1, s, 13.5, 0, INK, 164)
y = d.text(20, y + 314, "Most who heard this letter would not live to see the return. It is a promise to a people, given for a long wait.", 14, 0, INK, 360); d.save(y - 8)

# 4.1
d = D("revise-like-a-builder", "Revise in the order a house is built"); y = d.y
d.add(R(20, y, 360, 226, SKY) + R(20, y + 196, 360, 30, "#c9b48a"))
d.add(R(62, y + 178, 214, 24, "#9aa5b1", 0, NAVY, 1.4) + "".join(P(f"M{62+i*36} {y+178:g}v24", s=NAVY, sw=1) for i in range(1, 6)))
d.add(R(74, y + 84, 190, 94, WHITE, 0, NAVY, 1.4) + "".join(P(f"M74 {y+84+i*13:g}H264", s="#c7b59a", sw=1) for i in range(1, 7)) + R(170, y + 84, 94, 94, "#c9d8e8", 0, NAVY, 1.4) + P(f"M58 {y+84:g}L169 {y+28:g}L280 {y+84:g}z", ROYAL, NAVY, 1.4))
d.add(R(92, y + 106, 34, 34, "#eef4fa", 0, NAVY, 2) + P(f"M109 {y+106:g}v34M92 {y+123:g}h34", s=NAVY, sw=1.5) + R(140, y + 120, 26, 58, WOOD, 0, NAVY, 1.5) + C(161, y + 150, 2, GOLD) + R(222, y + 106, 28, 34, "#eef4fa", 0, NAVY, 2))
person(d, 306, y + 202, GOLD, 1, "down"); d.add(P(f"M291 {y+182:g}L272 {y+150:g}", s=SKIN, sw=5) + R(258, y + 140, 18, 9, NAVY) + R(316, y + 186, 18, 16, "#c9d8e8", 0, NAVY, 1.4))
d.dot(46, y + 190, 1); d.dot(58, y + 110, 2); d.dot(109, y + 156, 3); d.dot(196, y + 126, 4)
y += 250
for n, s, t in ((1, "Foundation", "message and reader"), (2, "Walls", "order and structure"), (3, "Doors and windows", "paragraphs and sentences"), (4, "Paint", "facts, verses, spelling")):
    d.dot(34, y, n); d.text(56, y + 5, s, 14, 1, NAVY, 150); d.text(202, y + 5, t, 14, 0, INK, 190); y += 31
d.save(y - 24)

# 4.2
d = D("look-for-the-pattern", "Where did each reader stop reading?"); y = d.y
for i in range(6): d.text(136 + i * 44, y + 8, str(i + 1), 14, 1, NAVY, 40, "middle")
d.text(20, y + 8, "Paragraph", 13, 0, MUTED, 90); d.add(R(246, y + 18, 44, 196, CREAM))
stop = (("Student", 4), ("Trader", 4), ("Pastor", 6), ("Nurse", 4), ("Teacher", 4))
for k, (n, s) in enumerate(stop):
    yy = y + 38 + k * 39; d.text(20, yy + 5, n, 14, 0, INK, 90); hline(d, 118, yy, 136 + (s - 1) * 44 - 9, ROYAL, 5); hline(d, 136 + (s - 1) * 44, yy, 378, "#d3dae2", 2)
    x = 136 + (s - 1) * 44; d.add(P(f"M{x-6} {yy-6:g}l12 12M{x+6} {yy-6:g}l-12 12", s=RED, sw=3))
y = d.text(20, y + 244, "The student, trader, nurse and teacher do not know one another. Read paragraph four aloud and find out why.", 14, 0, INK, 360); d.save(y - 8)

# 4.3
d = D("how-long-is-it", "How long should it be?"); y = d.y
x0, sc = 150, 226 / 1500
for v in (0, 500, 1000, 1500): d.add(P(f"M{x0+v*sc:g} {y+4:g}V{y+232:g}", s="#d3dae2", sw=1)); d.text(x0 + v * sc, y + 250, f"{v:,}", 13, 0, MUTED, 50, "middle")
for k, (n, a, b) in enumerate((("WhatsApp devotional", 150, 400), ("Church bulletin", 150, 600), ("Campus magazine", 600, 1500), ("Blog or website", 600, 1500), ("Magazine column", 800, 1500))):
    yy = y + 14 + k * 44; ls = d.lines(n, 14, 1, 120); d.text(20, yy + 15 - (len(ls) - 1) * 9, n, 14, 1, NAVY, 120); d.add(R(x0 + a * sc, yy, (b - a) * sc, 20, GOLD if k == 1 else ROYAL)); 
d.text(x0 + 113, y + 270, "Words", 13, 0, MUTED, 60, "middle")
y = d.text(20, y + 298, "The model article in this lesson is written for the ochre bar.", 14, 0, INK, 360); d.save(y - 8)
