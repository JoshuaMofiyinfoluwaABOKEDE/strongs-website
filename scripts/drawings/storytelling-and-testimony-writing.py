"""Lesson pictures for Storytelling and Testimony Writing. Run: python3 scripts/drawings/storytelling-and-testimony-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("storytelling-and-testimony-writing")
GREY, STEEL, OCHRE = "#8a95a3", "#b9c8d8", "#7a5a10"


def end(d, y, s):
    d.save(d.text(20, y, s, 14, 0, INK, 360) - 8)


def key(d, x, y, c, s, w=320):
    d.add(R(x, y - 12, 14, 14, c, 0, NAVY, 1)); return d.text(x + 22, y, s, 14, 0, INK, w)


# 1.1
d = D("one-psalm-four-stories", "One psalm, four stories"); y = d.y
for s, a, b, cry, praise in (("Travellers", 4, 9, 6, 8), ("Prisoners", 10, 16, 13, 15), ("The sick", 17, 22, 19, 21), ("Sailors", 23, 32, 28, 31)):
    d.text(20, y + 6, s, 14.5, 1, NAVY, 200)
    for i, v in enumerate(range(a, b + 1)):
        c = NAVY if v == cry else GOLD if v == praise else WHITE
        d.add(R(20 + i * 36, y + 15, 33, 30, c, 0, NAVY, 1.2)); d.text(36.5 + i * 36, y + 35, str(v), 14, 1 if c != WHITE else 0, WHITE if c == NAVY else NAVY, 32, "middle")
    y += 70
y = key(d, 20, y + 2, NAVY, "\u201cThey cried unto the LORD\u201d (or \u201ccry\u201d)"); y = key(d, 20, y + 5, GOLD, "\u201cOh that men would praise the LORD\u201d"); end(d, y + 5, "Each number is a verse of Psalm 107.")

# 1.2
d = D("josephs-line", "Joseph\u2019s story as a line"); y = d.y + 8; b = y + 230; X = lambda a: 44 + (a - 16) * 14
d.add(P(f"M36 {y:g}V{b:g}H384", s=NAVY, sw=1.4))
pts = ((17, 40), (17.6, 180), (20, 118), (23, 100), (24, 205), (29.6, 196), (30, 30), (39, 14)); d.add(P("M" + "L".join(f"{X(a):g} {y+q:g}" for a, q in pts), s=ROYAL, sw=3))
for a, q in ((17, 40), (17.6, 180), (23, 100), (24, 205), (30, 30), (39, 14)): d.add(C(X(a), y + q, 5, GOLD, NAVY))
d.text(X(17) + 11, y + 40, "His father\u2019s", 13.5, 0, INK, 120); d.text(X(17) + 11, y + 57, "favourite", 13.5, 0, INK, 120); d.text(X(17.6) + 6, y + 200, "Sold", 14, 1, NAVY, 60); d.text(X(21.4), y + 88, "Potiphar\u2019s house", 13.5, 0, INK, 130, "middle"); d.text(X(24) + 6, y + 224, "Prison", 14, 1, NAVY, 60); d.text(X(30) + 10, y + 54, "Stands before", 13.5, 1, NAVY, 130); d.text(X(30) + 10, y + 71, "Pharaoh", 13.5, 1, NAVY, 130); d.text(X(39) + 6, y - 3, "Meets his brothers", 13.5, 0, INK, 150, "end")
for a in (17, 30, 39): d.text(X(a), b + 18, str(a), 13.5, 1, NAVY, 40, "middle")
d.text(X(23.5), b + 18, "his age", 13, 0, MUTED, 80, "middle")
end(d, b + 46, "Height shows how well things were going for him. The years between 17 and 30 are placed by guesswork.")

# 1.3
d = D("where-his-words-go", "Where his words go"); y = d.y
for s, n in (("The day\u2019s text, and why it mattered", 40), ("Twenty-five years, and her coming", 20), ("The meeting", 118), ("His sisters, and where they live", 31), ("What it means", 22)):
    m = n == 118; d.text(20, y + 6, s, 14.5, m, NAVY if m else INK, 350); d.add(R(20, y + 15, n * 2.6, 24, GOLD if m else STEEL, 0, NAVY, 1)); d.text(28 + n * 2.6, y + 33, str(n), 15, 1, NAVY, 50); y += 60
end(d, y + 6, "Words in Crowther\u2019s journal entry for 21 August 1846. The whole entry has 231.")

# 2.1
d = D("seven-hundred-words", "700 words, spent two ways"); y = d.y
for h, v in (("First draft", (500, 50, 150)), ("Second draft", (150, 300, 250))):
    d.text(20, y + 6, h, 14.5, 1, NAVY, 200); x = 20
    for n, c in zip(v, (STEEL, GOLD, WHITE)):
        w = n * 360 / 700; d.add(R(x, y + 16, w, 46, c, 0, NAVY, 1.2)); d.text(x + w / 2, y + 45, str(n), 15 if n > 60 else 13, 1, NAVY, 60, "middle"); x += w
    y += 92
y = key(d, 20, y + 2, STEEL, "The old life"); y = key(d, 20, y + 5, GOLD, "How Christ met him"); y = key(d, 20, y + 5, WHITE, "Life since then"); d.save(y - 14)

# 2.2
d = D("three-lengths", "One testimony, three lengths"); y = d.y
for h, v in (("One minute", (25, 75, 35)), ("A page", (70, 140, 90)), ("The full story", (190, 380, 280))):
    d.text(20, y + 6, h, 14.5, 1, NAVY, 200); d.text(380, y + 6, f"{sum(v)} words", 14, 0, INK, 120, "end"); x = 20
    for n, c in zip(v, (STEEL, GOLD, WHITE)): w = n * 360 / 850; d.add(R(x, y + 16, w, 36, c, 0, NAVY, 1.2)); x += w
    y += 80
y = key(d, 20, y + 2, STEEL, "Before"); y = key(d, 20, y + 5, GOLD, "Meeting Christ"); y = key(d, 20, y + 5, WHITE, "After"); d.save(y - 14)

# 2.3
d = D("what-the-card-says", "Check it against the card"); y = d.y
d.rect(20, y, 360, 190, "#fbf8ef", NAVY, sw=1.6); d.text(200, y + 26, "GENERAL HOSPITAL", 14.5, 1, NAVY, 300, "middle"); d.text(200, y + 45, "In-patient card", 13, 0, MUTED, 300, "middle"); hline(d, 34, y + 56, 366, NAVY, 1)
for i, (a, s) in enumerate((("Admitted", "4 May 2021"), ("On arrival", "Unconscious"), ("5 May", "Awake, talking"), ("Seen by doctor", "Daily"), ("Discharged", "18 May 2021"))): d.text(34, y + 78 + i * 24, a, 14, 0, MUTED, 130); d.text(160, y + 78 + i * 24, s, 14.5, 1, NAVY, 200); hline(d, 34, y + 84 + i * 24, 366, "#d3cdb8", .8)
y += 222
for a, s in (("I was dead for two days.", "I was unconscious until the next morning."), ("The doctors gave up.", "A doctor came every day."), ("I was there for months.", "I was there for two weeks.")): d.text(20, y, a, 15, 0, RED, 350, strike=1); d.text(20, y + 21, s, 15, 1, NAVY, 360); y += 56
d.save(y - 40)

# 3.1
d = D("six-questions", "How many words came back?"); y = d.y
for h, rows, c in (("Closed questions", (("Were you scared?", 1), ("Did the church help you?", 3), ("Was God faithful?", 2)), STEEL), ("Open questions", (("What was going through your mind that night?", 46), ("Who stood with you, and what did they do?", 58), ("When did you first sense that God was at work?", 37)), GOLD)):
    d.text(20, y + 6, h, 15, 1, NAVY, 300); y += 30
    for s, n in rows: z = d.text(20, y, s, 14, 0, INK, 360); d.add(R(20, z - 9, n * 5.4, 20, c, 0, NAVY, 1)); d.text(27 + n * 5.4, z + 6, str(n), 14.5, 1, NAVY, 40); y = z + 36
    y += 10
d.save(y - 42)

# 3.2
d = D("two-books", "One journal, two books"); y = d.y
def marked(d, x, y, parts, w):
    x0 = x
    for s, m in parts:
        for word in s.split():
            ww = width(word, 14.5)
            if x + ww > x0 + w: x = x0; y += 23
            d.text(x, y, word, 14.5, 0, INK, w)
            if m: d.add(P(f"M{x:g} {y+4.5:g}h{ww:g}", s=GOLD, sw=2.6))
            x += ww + 4.4
    return y
d.text(20, y + 6, "Tucker, 1854", 14.5, 1, NAVY, 160); d.text(208, y + 6, "Page, about 1892", 14.5, 1, NAVY, 172); y += 18; top = y
for a, b in (((("casting", 0), ("many", 1), ("an affectionate look towards each other", 0)), (("cast", 0), ("now and then", 1), ("an affectionate look at each other", 0))),
             ((("an affection which twenty-five years", 0), ("had not extinguished", 1)), (("an affection which", 0), ("had nearly been extinguished", 1), ("by the long space of twenty-five years", 0))),
             ((("without any plan or device of mine,", 1), ("we are brought together again!", 0)), (("God has brought us", 1), ("together again, and", 0), ("turned our sorrow into joy", 1)))):
    hline(d, 20, y, 380, NAVY, 1); z = max(marked(d, 20, y + 24, a, 166), marked(d, 208, y + 24, b, 172)); y = z + 18
hline(d, 20, y, 380, NAVY, 1); d.add(P(f"M196 {top:g}V{y:g}", s=NAVY, sw=1)); d.save(y - 4)

# 3.3
d = D("what-gives-her-away", "What gives her away?"); y = d.y; h = 270
d.add(R(20, y, 360, h, SKY, 0, NAVY, 1.8) + R(20, y + 206, 360, h - 206, GRASS))
d.add(R(20.9, y + 92, 74, 114, "#dcd3bd", 0, NAVY, 1.2) + R(26, y + 104, 64, 34, NAVY) + R(36, y + 150, 42, 56, "#7d8a98", 0, NAVY, 1)); d.text(58, y + 119, "BLESSED", 11, 1, WHITE, 60, "middle"); d.text(58, y + 132, "HAIR", 11, 1, WHITE, 60, "middle")
d.add(P(f"M112 {y+82:g}L206 {y+46:g}L300 {y+82:g}z", "#8f7f6b", NAVY, 1.4) + R(120, y + 82, 172, 124, "#efe9da", 0, NAVY, 1.4) + R(184, y + 120, 44, 86, "#6b5136", 0, NAVY, 1.2) + R(134, y + 108, 34, 34, STEEL, 0, NAVY, 1.2) + P(f"M151 {y+108:g}v34M134 {y+125:g}h34", s=NAVY, sw=1) + R(191, y + 92, 30, 19, WHITE, 0, NAVY, 1.2)); d.text(206, y + 107, "14", 14, 1, NAVY, 30, "middle")
d.add(P(f"M344 {y+206:g}V{y+40:g}", s="#5b6470", sw=4) + R(304, y + 28, 70, 24, "#2f5d46", 0, NAVY, 1)); d.text(339, y + 45, "Eke St", 13, 1, WHITE, 66, "middle")
# shirt on a line
d.add(P(f"M292 {y+104:g}L344 {y+98:g}", s=NAVY, sw=1.2) + P(f"M306 {y+103:g}L296 {y+116:g}L303 {y+121:g}V{y+146:g}H333V{y+119:g}L339 {y+113:g}L329 {y+100:g}L318 {y+106:g}z", WHITE, NAVY, 1.2) + R(320, y + 114, 9, 10, ROYAL))
person(d, 160, y + 244, OCHRE, 1.7)
d.add(P(f"M147 {y+203:g}H173L178 {y+240:g}H142z", "#23486b", NAVY, 1) + P(f"M151 {y+146:g}C149 {y+130:g} 171 {y+128:g} 169 {y+146:g}C164 {y+141:g} 156 {y+141:g} 151 {y+146:g}z", "#23486b", NAVY, 1))
# car
d.add(P(f"M236 {y+240:g}V{y+214:g}L250 {y+210:g}L264 {y+190:g}H318L334 {y+210:g}L352 {y+214:g}V{y+240:g}z", "#8a95a3", NAVY, 1.4) + P(f"M262 {y+209:g}L271 {y+195:g}H311L322 {y+209:g}z", SKY, NAVY, 1) + R(246, y + 236, 20, 16, "#1c2735", 2) + R(322, y + 236, 20, 16, "#1c2735", 2) + R(262, y + 218, 64, 17, WHITE, 0, NAVY, 1)); d.text(294, y + 231, "ABC 123", 12, 1, NAVY, 62, "middle")
for i, (x, q) in enumerate(((240, 101), (290, 40), (246, 227), (58, 86), (352, 124)), 1): d.dot(x, y + q, i, r=12)
y += h + 30
for i, s in enumerate(("The number on the house", "The street sign", "The number plate", "The shop next door", "The badge on the school shirt"), 1): d.dot(32, y - 5, i, r=11.5); d.text(52, y, s, 14.5, 0, INK, 330); y += 28
d.save(y - 18)

# 4.1
d = D("one-hundred-and-twelve", "Where are the 112 now?"); y = d.y
for i in range(112): c = GOLD if i < 23 else STEEL if i < 61 else WHITE; d.add(C(31 + (i % 14) * 26, y + 8 + (i // 14) * 26, 9.5, c, NAVY))
y += 236
for c, n, s in ((GOLD, 23, "visited, and came to church"), (STEEL, 38, "visited"), (WHITE, 51, "not yet reached")): d.add(C(29, y - 5, 8, c, NAVY)); d.text(74, y, str(n), 15.5, 1, NAVY, 40, "end"); d.text(84, y, s, 14.5, 1 if n == 51 else 0, NAVY if n == 51 else INK, 290); y += 27
d.save(y - 18)

# 4.2
d = D("open-and-return", "Open with it, come back to it"); y = d.y; H = 300
for x, rows in ((20, "TSSSSS.MMMMMMM.MMMMMMMM"), (208, "MMMMMMM.MMMMMMM.MM.SS.P")):
    d.add(R(x, y, 172, H, WHITE, 0, NAVY, 1.5)); q = y + 18
    for i, k in enumerate(rows):
        if k != ".": last = i + 1 == len(rows) or rows[i + 1] == "."; d.add(R(x + 14, q, (100 if k == "T" else 144) * (.62 if last and k != "T" else 1), 8 if k == "T" else 5, {"T": NAVY, "S": GOLD, "M": "#c3ccd6", "P": ROYAL}[k]))
        q += 16 if k == "T" else 11.4
y += H + 30
y = key(d, 20, y, GOLD, "The story: 150 words, and 40 at the end"); y = key(d, 20, y + 5, "#c3ccd6", "The message: 700 words"); y = key(d, 20, y + 5, ROYAL, "The prayer"); d.save(y - 14)

# 4.3
d = D("what-stays", "What stays when you cut"); y = d.y + 6; x = 20
draft = (("It was a day that none of us will ever forget.", 1), ("The rain started at four. By five the poles had gone and the choir was holding the canopy up with their hands.", 0), ("It was so touching and emotional to see.", 1), ("Mama Iye went on frying akara.", 0), ("Truly, God was at work in that place.", 1))
for s, cut in draft:
    for w_ in s.split():
        ww = width(w_, 16)
        if x + ww > 380: x = 20; y += 30
        d.text(x, y, w_, 16, 0, RED if cut else INK, 360)
        if cut: d.add(P(f"M{x-2:g} {y-5:g}h{ww+4.8:g}", s=RED, sw=1.6))
        x += ww + 4.8
y += 44
for s, n, c in (("Draft", 55, STEEL), ("Edited", 28, GOLD)): d.text(20, y, s, 14.5, 1, NAVY, 70); d.add(R(84, y - 16, n * 4, 22, c, 0, NAVY, 1)); d.text(92 + n * 4, y + 1, f"{n} words", 14.5, 1, NAVY, 100); y += 32
d.save(y - 26)
