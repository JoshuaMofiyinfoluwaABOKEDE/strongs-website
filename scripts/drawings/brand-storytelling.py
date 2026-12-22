"""Lesson pictures for Brand Storytelling. Run: python3 scripts/drawings/brand-storytelling.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("brand-storytelling")
GREY, RULE, STEEL, PALE, MID, OCHRE = "#8a95a3", "#d3dae2", "#b9c8d8", "#f3ead0", "#54728c", "#7a5a10"


def axes(d, y, b, up="", x0=40, x1=380):
    d.add(P(f"M{x0} {y:g}V{b:g}H{x1}", s=NAVY, sw=1.4))
    if up: d.text(x0, y - 8, up, 12.5, 0, MUTED, 300)


def end(d, y, s):
    d.save(d.text(20, y, s, 14, 0, INK, 360) - 8)


def dash(p, c=GREY, sw=1.6, a="6 5"):
    return P(p, s=c, sw=sw).replace("/>", f' stroke-dasharray="{a}"/>')


# 1.1
d = D("past-the-guard", "How the story got past the guard"); y = d.y + 22; b = y + 180; axes(d, y, b, "David\u2019s guard")
pts = [(64, y + 24), (122, y + 34), (180, y + 78), (238, y + 126), (296, y + 172)]
d.add(P(f"M{pts[0][0]} {pts[0][1]:g}C92 {y+24:g} 100 {y+28:g} 122 {y+34:g}S160 {y+58:g} 180 {y+78:g}S214 {y+108:g} 238 {y+126:g}S274 {y+168:g} 296 {y+172:g}", s=ROYAL, sw=3)); d.add(dash(f"M352 {y+10:g}V{b:g}", RED, 1.6)); d.text(352, y + 4, "verse 7", 13, 1, RED, 60, "middle")
d.add(P(f"M296 {y+172:g}H372", s=ROYAL, sw=3))
for i, (a, c) in enumerate(pts, 1): d.dot(a, c, i, r=11.5)
d.dot(352, y + 172, 6, r=11.5); y = b + 34
for i, s in enumerate(("The prophet comes to see the king", "\u201cThere were two men in one city\u201d", "One little lamb, \u201cas a daughter\u201d", "The rich man takes it", "David is angry, and judges him", "\u201cThou art the man\u201d"), 1): d.dot(32, y - 5, i, r=11.5); d.text(52, y, s, 14, 1 if i == 6 else 0, RED if i == 6 else INK, 330); y += 28
d.save(y - 18)

# 1.2
d = D("dates-or-a-story", "Dates, or a story?"); y = d.y
d.text(20, y + 6, "The dates", 14.5, 1, RED, 200); y += 46; hline(d, 28, y, 376, NAVY, 1.6)
for x, a in ((40, "2018"), (112, "2019"), (232, "2022"), (352, "now")): d.add(C(x, y, 4.5, WHITE, NAVY)); d.text(x, y + 22, a, 13, 0, INK, 60, "middle")
y += 62; d.text(20, y, "The story", 14.5, 1, ROYAL, 200); t = y + 14
d.add(dash(f"M28 {t+74:g}H376", RULE, 1.2, "4 4") + P(f"M40 {t+56:g}C62 {t+20:g} 84 {t+18:g} 100 {t+44:g}S132 {t+118:g} 152 {t+134:g}S186 {t+146:g} 202 {t+134:g}S246 {t+66:g} 282 {t+48:g}S336 {t+20:g} 366 {t+12:g}", s=ROYAL, sw=3))
for i, (a, c) in enumerate(((40, t + 56), (76, t + 25), (152, t + 134), (202, t + 134), (366, t + 12)), 1): d.dot(a, c, i, r=11.5)
y = t + 184
for i, s in enumerate(("A night nurse who bakes to rest", "She wants soft bread, less sugar", "Fifty attempts fail in the heat", "An old baker shows her a clay pot", "1,200 loaves a day, still slow"), 1): d.dot(32, y - 5, i, r=11.5); d.text(52, y, s, 14, 0, INK, 330); y += 28
d.save(y - 18)

# 1.3
d = D("the-best-line-comes-late", "When does the best line come?"); y = d.y + 96; X = lambda m: 28 + m * 7.6
d.add(R(X(0), y, X(40) - X(0), 22, "#e6ebf1", 0, NAVY, 1.2) + R(X(40), y, X(45) - X(40), 22, PALE, 0, NAVY, 1.2))
for m in (0, 10, 20, 30, 40): d.text(X(m), y + 40, str(m), 12.5, 0, INK, 30, "start" if m == 0 else "middle")
d.text(380, y + 57, "minutes", 12.5, 0, MUTED, 60, "end")
for m, h in ((3, 16), (6, 14), (9, 18), (13, 20), (19, 48), (24, 26), (29, 44), (33, 24), (42.5, 80)): d.add(R(X(m) - 5, y - h, 10, h, GOLD if m > 40 else (ROYAL if h > 40 else STEEL)))
d.text(X(42.5), y - 88, "Best line", 13.5, 1, OCHRE, 80, "end"); d.text(X(19), y - 56, "First scene", 13, 1, ROYAL, 90, "middle")
y += 82; d.add(R(20, y - 11, 14, 14, "#e6ebf1", 0, NAVY, 1)); d.text(44, y + 1, "The interview", 14, 0, INK, 300); d.add(R(20, y + 13, 14, 14, PALE, 0, NAVY, 1)); d.text(44, y + 25, "After \u201cThank you, that is all\u201d", 14, 0, INK, 330)
end(d, y + 56, "\u201cI just did not want anyone else\u2019s mother to go through what mine did.\u201d")

# 2.1
d = D("who-is-it-about", "Who is the page about?"); y = d.y
RED2, BLU2 = "#f0d9d9", "#d3e0ee"
def marked(d, y, s, size=14.5, w=332):
    """Wraps the text and shades words that carry a mark: *we* red, _you_ blue."""
    x, n = 34, [0, 0]
    for word in s.split():
        k = 1 if word[0] == "*" else 2 if word[0] == "_" else 0; t = word.strip("*_"); ww = width(t, size, 1 if k else 0)
        if x + ww > 34 + w: x = 34; y += 24
        if k: n[k - 1] += 1; core = t.rstrip(".,"); d.add(R(x - 2, y - 14, width(core, size, 1) + 4, 19, RED2 if k == 1 else BLU2))
        d.text(x, y, t, size, 1 if k else 0, (INK, RED, ROYAL)[k], 340); x += ww + width(" ", size) + 1
    return y, n
for h, s, c in (("Before", "*We are the leading solar company in Oyo State. *Our award-winning team brings *our clients the best. *We are proud of *our history, *our people and *our values. *We never stop. Talk to *us today.", RED), ("After", "_You should not have to close at seven because the light has gone. Tell *us what _you run, and *we will size a system for _your shop. Then _your freezer stays cold, _your music plays, and _you decide when _you go home.", ROYAL)):
    d.text(20, y + 6, h, 14.5, 1, c, 200); a = len(d.e); y0 = y + 16; z, n = marked(d, y0 + 26, s); d.e.insert(a, R(20, y0, 360, z - y0 + 14, WHITE, 0, NAVY, 1.4)); print("   we/you", n)
    y = z + 40; d.text(20, y, f"we, our, us: {n[0]}", 14, 1, RED, 160); d.text(200, y, f"you, your: {n[1]}", 14, 1, ROYAL, 170); y += 34
d.save(y - 26)

# 2.2
d = D("four-shapes", "Four shapes of fortune"); y = d.y; W, H = 166, 104
paths = (("Before, after, bridge", "M10 84H62C74 84 76 22 88 22H156"), ("Struggle to success", "M10 50C24 50 26 80 40 80S54 58 66 62S80 92 94 86S120 40 156 16"), ("Rebirth", "M10 24H46C58 24 60 90 78 90S108 60 122 40S146 20 156 18"), ("Quest", "M10 60L30 48L40 66L62 50L72 68L94 52L104 68L126 54L136 62L156 16"))
for i, (h, p) in enumerate(paths):
    x, yy = 20 + (i % 2) * 194, y + (i // 2) * 158; d.text(x, yy + 6, h, 13.5, 1, NAVY, 176); d.rect(x, yy + 16, W, H, WHITE, NAVY, 0, 1.2)
    d.add(f'<g transform="translate({x} {yy+16:g})">' + dash("M8 60H158", RULE, 1, "4 4") + P(p, s=ROYAL, sw=3) + "</g>")
y += 316 - 8; d.text(20, y, "Up is good fortune, down is bad. Time runs from left to right.", 14, 0, INK, 360); d.save(y + 20)

# 2.3
d = D("four-kilns", "Three kilns and a watch"); y = d.y + 20; b = y + 200; axes(d, y, b, "Hope")
d.add(P(f"M52 {y+60:g}L92 {y+36:g}L104 {y+96:g}L140 {y+78:g}L152 {y+130:g}L196 {y+98:g}L208 {y+178:g}H250L296 {y+116:g}C320 {y+70:g} 344 {y+30:g} 372 {y+12:g}", s=ROYAL, sw=3))
for x, yy, n in ((98, y + 66, 1), (146, y + 104, 2), (202, y + 138, 3), (296, y + 116, 4)): d.dot(x, yy, n, r=12)
d.add(C(230, y + 178, 9, WHITE, OCHRE) + P(f"M230 {y+172:g}v6l4 3", s=OCHRE, sw=1.6) + R(227.5, y + 165, 5, 4, OCHRE)); d.text(230, y + 160, "$15", 14.5, 1, OCHRE, 60, "middle"); d.text(372, y + 40, "1,200,000", 13.5, 1, NAVY, 90, "end") if 0 else d.text(330, y + 14, "1,200,000 bricks", 13, 1, NAVY, 130, "end")
y = b + 30
for i, s in enumerate(("Badly built and badly burned", "Fails, \u201cfor some reason\u201d", "Falls at night, a few hours from ready", "\u201cThis time, I am glad to say\u2026\u201d"), 1): d.dot(32, y - 5, i, r=11.5); d.text(52, y, s, 14, 0, INK, 330); y += 28
end(d, y + 4, "The height of the line is our reading of the story. The four attempts and the figures are his.")

# 3.1
d = D("an-empty-place", "Where is the empty place?"); y = d.y + 22; b = y + 230; x0 = 44; axes(d, y, b, "Quick to help", x0)
d.add(dash(f"M{(x0+380)/2:g} {y:g}V{b:g}M{x0} {(y+b)/2:g}H380", RULE, 1.2, "4 4"))
for x, yy, s, an in ((84, 188, "A", 0), (112, 206, "B", 0), (134, 176, "C", 0), (162, 200, "D", 0), (338, 48, "E", 0)): d.add(C(x, y + yy, 11, STEEL, NAVY)); d.text(x, y + yy + 5, s, 13, 1, NAVY, 20, "middle")
d.add(C(196, y + 66, 15, GOLD, NAVY)); d.text(196, y + 40, "BrightSun", 14.5, 1, NAVY, 100, "middle"); d.text(120, y + 150, "Crowded", 13, 0, MUTED, 90, "middle"); d.text(338, y + 28, "Dear", 13, 0, MUTED, 60, "middle")
d.text(x0, b + 19, "Low price", 12.5, 0, INK, 80); d.text(380, b + 19, "High price", 12.5, 0, INK, 80, "end")
end(d, b + 48, "Four installers sell the same promise. BrightSun charges a little more and comes the same day.")

# 3.2
d = D("one-voice", "One voice, five moments"); y = d.y + 20; b = y + 176; axes(d, y, b, "Light")
d.text(40, b + 17, "Grave", 12.5, 0, MUTED, 60); X = lambda i: 74 + i * 72; ys = (22, 48, 92, 116, 158)
d.add(P(f"M44 {y+76:g}H378", s=GOLD, sw=4)); d.add(P("M" + "L".join(f"{X(i)} {y+v:g}" for i, v in enumerate(ys)), s=ROYAL, sw=3))
for i, v in enumerate(ys): d.dot(X(i), y + v, i + 1, r=12)
d.text(376, y + 66, "Voice", 14, 1, OCHRE, 60, "end"); d.text(122, y + 26, "Tone", 14, 1, ROYAL, 60); y = b + 48
for i, (h, s) in enumerate((("Birthday", "\u201cCake first. Then shopping.\u201d"), ("Sale", "\u201cToo many mangoes. Help us.\u201d"), ("Price rise", "\u201cRice costs us more. See why.\u201d"), ("Late delivery", "\u201cWe said noon. We were wrong.\u201d"), ("Accident", "\u201cAda is hurt. We are with her.\u201d")), 1): d.dot(32, y - 5, i, r=11.5); d.text(52, y, h, 14, 1, NAVY, 100); d.text(148, y, s, 13.5, 0, INK, 240); y += 28
d.save(y - 18)

# 3.3
d = D("the-page-measured", "The About page, measured"); y = d.y
for h, n, c, s in (("The story", 129, ROYAL, "The tooth, the sellers, the second sieve"), ("What we do", 52, MID, "Flour, customers, the promise on stones"), ("Who will answer you", 43, STEEL, "Bose, Taiwo and Mama Risi"), ("Come and see", 28, GOLD, "Hours, place and one button")):
    k = n * 1.45; d.add(R(20, y, 74, k, c, 0, WHITE, 1.5)); d.text(57, y + k / 2 + 6, str(n), 17, 1, WHITE if c in (ROYAL, MID) else NAVY, 70, "middle"); d.text(110, y + k / 2 - 2, h, 14.5, 1, NAVY, 270); d.text(110, y + k / 2 + 16, s, 13, 0, INK, 275); y += k
end(d, y + 26, "The number is the count of words. The page has 252, and the word \u201cexcellence\u201d is not one of them.")

# 4.1
d = D("one-interview", "One interview, five pieces"); y = d.y
for h, n, s in (("The recording", 5200, "40 minutes"), ("Case study", 800, "website, proposals"), ("One-page summary", 180, "for sales visits"), ("Five slides", 60, "for social media"), ("Quotation card", 14, "one line, one face")):
    d.text(20, y + 6, h, 14, 1, NAVY, 150); d.text(172, y + 6, s, 13, 0, MUTED, 130); d.text(380, y + 6, f"{n:,} words", 14, 1, NAVY, 100, "end"); d.add(R(20, y + 14, max(n / 5200 * 360, 1.4), 22, ROYAL if n < 5000 else STEEL, 0, NAVY, .8)); y += 56
end(d, y + 14, "Listen for the last bar first. The quotation tells you what the case study is about.")

# 4.2
d = D("the-story-that-grew", "The story that grew"); y = d.y + 22; b = y + 184; axes(d, y, b, "Loaves carried over the bridge", 48)
v = ((40, "Head teacher"), (50, "Manager"), (75, "Newsletter"), (98, "Speech"), (200, "Radio")); X = lambda i: 84 + i * 68; Y = lambda n: b - n * .85
d.add(P("M" + "L".join(f"{X(i)} {Y(n):g}" for i, (n, s) in enumerate(v)), s=RED, sw=3) + dash(f"M48 {Y(40):g}H378", ROYAL, 2.4))
for i, (n, s) in enumerate(v): d.add(C(X(i), Y(n), 4, WHITE, RED)); d.text(X(i) - (34 if i == 3 else 12 if i == 2 else 0), Y(n) - 12 if i < 4 else Y(n) + 1, ("40", "50", "\u201cover 70\u201d", "\u201cnearly 100\u201d", "\u201chundreds\u201d")[i], 13.5, 1, NAVY, 100, "middle" if i < 4 else "end") if i < 4 else d.text(X(i) - 12, Y(n) + 5, "\u201chundreds\u201d", 13.5, 1, NAVY, 100, "end"); d.text(X(i), b + 18, s, 11.5, 0, INK, 66, "middle")
d.text(376, Y(40) + 18, "Story sheet: 40, checked", 13, 1, ROYAL, 180, "end")
end(d, b + 60, "Forty loaves on a flooded footbridge was enough. The larger number only made it doubtful.")

# 4.3
d = D("may-we-tell-it", "May we tell this story?"); y = d.y
for i, (q, no) in enumerate((("Is it true, and has it been checked?", "Stop. Find out."), ("Has she said yes, knowing where it will appear?", "Ask her, and show her."), ("Could it bring her harm or shame?", "Change it, or leave it."), ("Would she be glad to read it?", "Write it again.")), 1):
    h = 62; d.rect(20, y, 208, h, WHITE, NAVY, 0, 1.4); d.dot(38, y + h / 2, i, r=11.5); ls = d.lines(q, 14, 1, 162); d.text(58, y + h / 2 + 5 - (len(ls) - 1) * 9.2, q, 14, 1, NAVY, 162)
    d.arrow(f"M228 {y+h/2:g}H276"); d.text(250, y + h / 2 - 7, "yes" if i == 3 else "no", 12.5, 0, RED, 30, "middle"); ls = d.lines(no, 13.5, 0, 98); d.text(282, y + h / 2 + 5 - (len(ls) - 1) * 8.9, no, 13.5, 0, RED, 98)
    d.arrow(f"M124 {y+h:g}V{y+h+26:g}"); d.text(132, y + h + 18, "no" if i == 3 else "yes", 12.5, 0, ROYAL, 30); y += h + 28
d.rect(20, y, 208, 38, NAVY, NAVY); d.text(124, y + 25, "Tell it, and thank her", 14.5, 1, WHITE, 200, "middle")
end(d, y + 66, "She may say no at any point, also after it is published.")
