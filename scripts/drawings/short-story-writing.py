"""Lesson pictures for Short Story Writing. Run: python3 scripts/drawings/short-story-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("short-story-writing")
NIGHT, DUSK, WOOD, GREY, SAND, RUST = "#16294a", "#24406b", "#6d4c2f", "#8a95a3", "#d9c9a0", "#a8501f"
DASH = ' stroke-dasharray="5 4"/>'


def head(d, x, y, r=8, hair=NAVY, skin=SKIN):
    d.add(C(x, y, r, skin) + P(f"M{x-r:g} {y-1:g}a{r:g} {r:g} 0 0 1 {2*r:g} 0z", hair))


def bust(d, x, base, c, r=13, hair=NAVY):
    """Head and shoulders, cut off at the line y = base."""
    w = r * 1.5; d.add(P(f"M{x-w:g} {base:g}q0 {-r*2.3:g} {w:g} {-r*2.45:g}q{w:g} {r*.15:g} {w:g} {r*2.45:g}z", c)); head(d, x, base - r * 3.3, r, hair)


def label(d, x, y, w=74, h=34, s=9.5):
    """The half-scratched choir label."""
    d.add(R(x, y, w, h, WHITE, 0, NAVY, 1.2) + T(x + 5, y + h * .4, "GRACE ASS", s, 1, NAVY) + T(x + 5, y + h * .78, "SURUL", s, 1, NAVY) + "".join(P(f"M{x+w*.52+i*7:g} {y+h-4:g}l{w*.2:g} {-h+9:g}", s=GREY, sw=1.6) for i in range(4)))


def balloon(d, x, y, w, h, tail, dash=0):
    s = P(f"M{x} {y}H{x+w}V{y+h}H{x}z", WHITE, NAVY, 1.4)
    d.add(s.replace("/>", DASH) if dash else s)
    if dash:
        for k in (0, 1): d.add(C(x + tail + k * 3, y + h + 8 + k * 10, 4 - k * 1.3, WHITE, NAVY))
    else: d.add(P(f"M{x+tail} {y+h-1:g}l5 13l9 -13", WHITE, NAVY, 1.4) + R(x + tail + 1, y + h - 2.4, 12, 3, WHITE))


# 1.1
d = D("past-the-shield", "Two ways to reach a king"); y = d.y
d.add(R(20, y, 360, 220, SKY) + R(20, y + 188, 360, 32, SAND))
person(d, 66, y + 200, GOLD, 1.35, "down"); d.add(P(f"M54 {y+122:g}q12 26 24 0z", "#d9dde2") + P(f"M88 {y+138:g}V{y+202:g}", s=WOOD, sw=4))
d.add(R(312, y + 92, 52, 100, ROYAL, 0, NAVY, 1.4) + R(306, y + 148, 64, 44, ROYAL, 0, NAVY, 1.4)); bust(d, 336, y + 156, RUST, 14); d.add(P(f"M322 {y+101:g}v-16l7 7l7 -10l7 10l7 -7v16z", YEL, NAVY, 1))
d.add(P(f"M278 {y+104:g}h34v34q-2 22 -17 30q-15 -8 -17 -30z", WHITE, NAVY, 2) + P(f"M295 {y+108:g}v54M281 {y+130:g}h28", s=NAVY, sw=1.5))
d.arrow(f"M96 {y+134:g}H274", c=RED); d.text(104, y + 156, "\u201cYou have sinned.\u201d", 14, 1, RED, 170)
d.add(P(f"M92 {y+104:g}C140 {y+10:g} 270 {y+14:g} 322 {y+78:g}", s=ROYAL, sw=2).replace("/>", ' stroke-dasharray="6 4" marker-end="url(#a)"/>'))
d.text(200, y + 24, "\u201cA poor man had one lamb\u2026\u201d", 14, 1, ROYAL, 260, "middle")
y = d.text(20, y + 246, "David was angry with the man in the story. Then Nathan said, \u201cThou art the man\u201d (2 Samuel 12:7).", 14, 0, INK, 360); d.save(y - 8)

# 1.2
d = D("one-week-of-forty-years", "Choose the days that matter"); y = d.y
hline(d, 24, y + 40, 376, NAVY, 3)
for x, s in ((36, "Born"), (96, "First stall"), (164, "Marries"), (306, "Opens store"), (364, "Old age")): d.add(C(x, y + 40, 5, WHITE, NAVY)); d.text(x, y + (22 if x not in (96, 306) else 64), s, 12.5, 0, INK, 74, "middle")
d.add(C(232, y + 40, 8, GOLD, NAVY) + P(f"M226 {y+47:g}L108 {y+130:g}M238 {y+47:g}L292 {y+126:g}", s=GREY, sw=1.2) + C(200, y + 196, 100, CREAM, NAVY) + P(f"M270 {y+268:g}L312 {y+310:g}", s=NAVY, sw=9))
c = y + 196; d.add(P(f"M128 {c-38:g}L140 {c-62:g}H260L272 {c-38:g}z", ROYAL, NAVY, 1.4) + P(f"M136 {c-38:g}V{c+48:g}M264 {c-38:g}V{c+48:g}", s=NAVY, sw=3) + R(150, c + 6, 100, 7, WOOD) + P(f"M156 {c+13:g}v36M244 {c+13:g}v36", s=WOOD, sw=5))
bust(d, 200, c + 6, RUST, 12); d.add(P(f"M187 {c-34:g}q-2 -16 13 -18q15 2 13 18q-13 -6 -26 0z", GOLD) + P(f"M182 {c+48:g}q-4 -24 18 -26q22 2 18 26z", NAVY) + P(f"M192 {c+22:g}q8 -10 16 0", s=NAVY, sw=2.5)); d.text(200, c + 68, "Wednesday to Friday", 13, 1, NAVY, 160, "middle"); d.text(200, c + 41, "\u20a6", 15, 1, GOLD, 30, "middle")
y = d.text(20, y + 336, "Three days, one shop, one bag of money. The other forty years stand behind her and are not told.", 14, 0, INK, 360); d.save(y - 8)

# 1.3
d = D("premise-in-a-picture", "A premise you could photograph"); y = d.y
d.add(R(20, y, 360, 220, "#e9edf1") + R(20, y + 176, 360, 44, "#c4ccd5") + R(40, y + 18, 150, 64, WHITE, 0, GREY) + "".join(R(50 + (i % 5) * 28, y + 26 + (i // 5) * 28, 15, 22, (NAVY, ROYAL, GREY)[i % 3], 2) for i in range(10)))
bust(d, 118, y + 142, ROYAL, 15); d.add(P(f"M136 {y+120:g}L164 {y+136:g}", s=SKIN, sw=7) + R(40, y + 140, 210, 10, WOOD) + R(48, y + 150, 7, 54, WOOD) + R(236, y + 150, 7, 54, WOOD))
d.add(R(160, y + 112, 46, 28, NAVY, 3) + R(166, y + 118, 26, 13, WHITE) + P(f"M182 {y+129:g}l7 -9M186 {y+129:g}l5 -7", s=GREY, sw=1.5) + R(60, y + 116, 18, 24, "#c98b4a", 2, NAVY, 1) + R(62, y + 110, 14, 6, WHITE, 0, NAVY, 1) + R(60, y + 122, 18, 9, WHITE))
d.add(R(292, y + 150, 58, 7, WOOD) + R(298, y + 157, 5, 46, WOOD) + R(340, y + 157, 5, 46, WOOD)); person(d, 318, y + 204, RUST, 1.5, "down"); d.add(R(334, y + 128, 9, 17, NAVY, 1))
d.dot(118, y + 60, 1); d.dot(52, y + 100, 2); d.dot(212, y + 104, 3); d.dot(352, y + 108, 4); y += 244
for n, a, b in ((1, "Who?", "Emeka, aged 14"), (2, "What does he need?", "His mother's medicine"), (3, "What disturbs him?", "A stolen phone"), (4, "What is in the way?", "The thief, his boss's nephew")): d.dot(34, y, n); d.text(56, y + 5, a, 14, 1, NAVY, 150); d.text(202, y + 5, b, 13.5, 0, INK, 196); y += 31
d.save(y - 24)

# 2.1
d = D("want-and-need", "What he wanted, and what he needed"); y = d.y
d.add(R(20, y, 360, 236, "#eef0e6") + P(f"M20 {y+176:g}q60 -26 120 -4t120 -8t120 6V{y+236:g}H20z", GRASS))
d.add(R(40, y + 116, 62, 46, WHITE, 0, NAVY, 1.4) + P(f"M32 {y+116:g}L71 {y+84:g}L110 {y+116:g}z", RUST, NAVY, 1.4) + R(64, y + 134, 15, 28, WOOD)); d.text(71, y + 72, "Father's house", 13.5, 1, NAVY, 100, "middle"); person(d, 118, y + 172, GOLD, .8, "up")
for x, h, c in ((288, 58, "#b98d5a"), (312, 84, "#a5763f"), (338, 50, "#b98d5a")): d.add(R(x, y + 164 - h, 22, h, c) + "".join(R(x + 4 + (i % 2) * 8, y + 170 - h + (i // 2) * 14, 5, 7, NAVY) for i in range(6)) + P(f"M{x} {y+164-h:g}a11 10 0 0 1 22 0z", c, NAVY, 1))
d.text(326, y + 56, "Far country", 13.5, 1, NAVY, 100, "middle")
d.add(P(f"M134 {y+122:g}C176 {y+76:g} 236 {y+76:g} 284 {y+116:g}", s=RED, sw=2.6).replace("/>", ' marker-end="url(#a)"/>') + P(f"M300 {y+178:g}C246 {y+224:g} 178 {y+222:g} 134 {y+180:g}", s=ROYAL, sw=2.6).replace("/>", ' stroke-dasharray="7 5" marker-end="url(#a)"/>'))
d.text(208, y + 78, "Wants freedom", 14, 1, RED, 140, "middle"); d.text(216, y + 230, "Needs his father", 14, 1, ROYAL, 150, "middle"); person(d, 214, y + 192, ROYAL, .85)
y = d.text(20, y + 262, "\u201cAnd when he came to himself\u201d (Luke 15:17) is where the first road ends and the second begins.", 14, 0, INK, 360); d.save(y - 8)

# 2.2
d = D("bola-at-the-gate", "Which one do you believe?"); y = d.y
d.add(R(20, y, 124, 196, "#f4f4f2", 0, GREY)); d.text(82, y + 94, "\u201cBola was generous.\u201d", 15, 1, MUTED, 104, "middle"); d.text(82, y + 218, "Told", 15, 1, MUTED, 100, "middle")
d.add(R(156, y, 224, 196, SKY) + R(156, y + 160, 224, 36, SAND) + R(156, y + 54, 70, 108, WHITE, 0, NAVY, 1.4) + P(f"M150 {y+54:g}L191 {y+26:g}L234 {y+54:g}z", ROYAL) + R(236, y + 84, 5, 78, NAVY) + R(366, y + 84, 5, 78, NAVY) + "".join(P(f"M{x} {y+90:g}V{y+162:g}", s=GREY, sw=2) for x in (346, 354, 362)))
person(d, 266, y + 176, RUST, 1.35); d.add(C(258, y + 91, 5, NAVY) + C(275, y + 91, 5, NAVY) + P(f"M280 {y+124:g}L300 {y+134:g}", s=SKIN, sw=6) + P(f"M296 {y+130:g}q2 -12 14 -11q12 0 12 11z", "#c98b4a", NAVY, 1)); person(d, 332, y + 176, GOLD, .9, "up")
d.add(P(f"M204 {y+150:g}h30l-5 8h-20z", WHITE, NAVY, 1.3) + R(200, y + 158, 38, 4, WOOD)); d.text(268, y + 218, "Shown", 15, 1, ROYAL, 160, "middle")
y = d.text(20, y + 246, "Look at her plate. \u201cI have already eaten,\u201d she tells her mother.", 14, 0, INK, 360); d.save(y - 8)

# 2.3
d = D("three-places-to-stand", "Where is the reader standing?"); y = d.y
d.add(R(20, y, 360, 216, SKY) + R(20, y + 120, 360, 96, SAND) + P(f"M236 {y+120:g}C262 {y+150:g} 216 {y+180:g} 262 {y+216:g}H340C300 {y+180:g} 336 {y+150:g} 306 {y+120:g}z", WATER, DEEP, 1.4))
person(d, 168, y + 196, ROYAL, 1.5); d.add(C(159, y + 101, 5, NAVY) + C(178, y + 101, 5, NAVY) + P(f"M196 {y+196:g}q-4 -28 12 -32q16 4 12 32z", "#e2cf9f", WOOD) )
def eye(x, yy): d.add(P(f"M{x-17} {yy:g}q17 -17 34 0q-17 17 -34 0z", WHITE, NAVY, 2) + C(x, yy, 6, ROYAL) + C(x, yy, 2.5, NAVY))
eye(168, y + 74); eye(74, y + 128); eye(282, y + 36); d.dot(168, y + 48, 1); d.dot(48, y + 128, 2); d.dot(254, y + 36, 3)
d.add(P(f"M92 {y+130:g}L142 {y+134:g}M282 {y+50:g}L232 {y+116:g}M282 {y+50:g}L330 {y+116:g}", s=NAVY, sw=1.3).replace("/>", DASH)); y += 240
for n, a, b in ((1, "First person", "\u201cMy hands would not stop shaking.\u201d"), (2, "Close third", "\u201cHalima hoped nobody could see her hands.\u201d"), (3, "Distant third", "\u201cA girl stood at the edge of the water.\u201d")):
    d.dot(34, y + 3, n); z = d.text(58, y, a, 14, 1, NAVY, 316); y = d.text(58, z - 1, b, 14, 0, INK, 316) + 8
d.save(y - 18)

# 3.1
d = D("the-bottle-empties", "Pressure you can see"); y = d.y
for k, (day, lev, s) in enumerate((("Tue", .85, "The phone arrives"), ("Wed", .6, "\u201cKeep quiet\u201d"), ("Thu", .2, "Paid early, still short"), ("Fri", .04, "The owner walks in"))):
    x = 24 + k * 90; d.text(x + 40, y + 8, day, 15, 1, NAVY, 80, "middle")
    h = 100 * lev; d.add(R(x + 14, y + 44, 52, 112, WHITE, 5, NAVY, 2) + R(x + 18, y + 150 - h, 44, h, "#c98b4a") + R(x + 22, y + 24, 36, 20, NAVY, 2) + R(x + 14, y + 82, 52, 26, CREAM, 0, NAVY, 1.2)); d.text(x + 40, y + 100, "Mama", 12.5, 1, NAVY, 50, "middle"); d.text(x + 40, y + 180, s, 13.5, 0, INK, 82, "middle")
y = d.text(20, y + 246, "On Friday the right answer costs the most. That is why Friday is when the question is asked.", 14, 0, INK, 360); d.save(y - 8)

# 3.2
d = D("shape-of-the-label", "The shape of \u201cThe Label\u201d"); y = d.y; b = y + 220
for x, w, f in ((24, 62, MIST), (86, 196, WHITE), (282, 40, CREAM), (322, 56, MIST)): d.add(R(x, y, w, 220, f, 0, "#c3ccd6", 1))
d.add(P(f"M24 {b-24:g}H60C80 {b-30:g} 92 {b-50:g} 120 {b-62:g}S170 {b-92:g} 196 {b-110:g}S270 {b-176:g} 300 {b-192:g}C320 {b-180:g} 322 {b-80:g} 378 {b-50:g}", s=ROYAL, sw=4))
for n, x, o in ((1, 62, 24), (2, 118, 62), (3, 196, 110), (4, 250, 154), (5, 300, 192), (6, 368, 54)): d.dot(x, b - o, n)
for x, s in ((55, "Start"), (184, "Middle"), (302, "Turn"), (352, "End")): d.text(x, b + 18, s, 13.5, 1, NAVY, 90, "middle")
y = b + 46
for n, s in ((1, "A phone with a church's label"), (2, "\u201cFix it and keep quiet\u201d"), (3, "One tablet left"), (4, "He types the number, then stops"), (5, "He opens the drawer"), (6, "Another label, on a microphone")): d.dot(34, y, n); d.text(56, y + 5, s, 14, 0, INK, 320); y += 30
d.save(y - 24)

# 3.3
d = D("where-to-begin", "Start as late as you can"); y = d.y
xs = [20 + (i % 4) * 91 for i in range(7)]; ys = [y + (i // 4) * 118 for i in range(7)]
for i in range(7):
    x, t = xs[i], ys[i]; on = i == 5; d.add(R(x, t, 86, 84, CREAM if on else (WHITE if i == 6 else "#eef0f2"), 0, NAVY if i > 4 else GREY, 2.4 if on else 1.2)); c = NAVY if i > 4 else GREY; m = x + 43
    if i == 0: d.add(C(m, t + 44, 22, WHITE, c) + P(f"M{m} {t+44:g}v-13M{m} {t+44:g}l9 6M{m-18} {t+24:g}l-6 -7M{m+18} {t+24:g}l6 -7", s=c, sw=2.5))
    if i == 1: d.add(R(m - 28, t + 44, 56, 7, c, 3) + "".join(R(m + 4 + k * 6, t + 32, 4, 12, WHITE, 0, c, 1) for k in range(4)))
    if i == 2: d.add(P(f"M{m-24} {t+38:g}h40q-2 26 -20 26t-20 -26z", WHITE, c, 2) + P(f"M{m-12} {t+30:g}q-4 -6 0 -12M{m} {t+30:g}q-4 -6 0 -12", s=c, sw=2) + P(f"M{m+16} {t+42:g}q12 0 6 12h-8", s=c, sw=2))
    if i == 3: d.add(R(m - 34, t + 26, 68, 32, WHITE, 3, c, 2) + "".join(R(m - 29 + k * 16, t + 31, 11, 11, c) for k in range(4)) + C(m - 18, t + 60, 6, c) + C(m + 18, t + 60, 6, c))
    if i == 4: d.add(R(m - 26, t + 18, 52, 50, WHITE, 0, c, 2) + "".join(P(f"M{m-26} {t+26+k*8:g}h52", s=c, sw=1.4) for k in range(6)))
    if i == 5: d.add(R(m - 17, t + 10, 34, 64, NAVY, 4) + R(m - 12, t + 30, 24, 17, WHITE) + P(f"M{m-9} {t+35:g}h11M{m-9} {t+41:g}h7", s=NAVY, sw=2) + P(f"M{m+3} {t+45:g}l7 -13", s=GREY, sw=1.5))
    if i == 6: bust(d, m, t + 83, RUST, 13)
for i, s in enumerate(("Alarm", "Teeth", "Tea", "Bus", "Shutters", "The phone", "The nephew")): d.text(xs[i] + 43, ys[i] + 101, s, 13, 1 if i > 4 else 0, NAVY if i > 4 else MUTED, 88, "middle")
d.arrow(f"M340 {y+202:g}L{xs[5]+90} {y+202:g}") if 0 else None
y = ys[6] + 128; d.arrow(f"M{xs[5]+43} {y+8:g}V{y-16:g}"); d.text(xs[5] + 43, y + 26, "Begin here", 15, 1, ROYAL, 120, "middle")
y = d.text(20, y + 56, "If a reader needs to know about the bus, tell them later, in half a sentence.", 14, 0, INK, 360); d.save(y - 8)

# 3.4
d = D("the-crossed-gifts", "Each gift is for something already sold"); y = d.y
d.text(78, y + 8, "Jim", 17, 1, ROYAL, 90, "middle"); d.text(322, y + 8, "Della", 17, 1, RUST, 90, "middle")
bust(d, 78, y + 92, ROYAL, 17); d.add(P(f"M302 {y+44:g}q0 -22 20 -22q20 0 20 22q8 26 4 50h-48q-4 -24 4 -50z", "#5a3a20")); bust(d, 322, y + 92, RUST, 17, "#5a3a20")
def watch(x, yy): d.add(C(x, yy, 20, YEL, NAVY) + C(x, yy, 14, WHITE, NAVY) + P(f"M{x} {yy:g}v-9M{x} {yy:g}l6 4", s=NAVY, sw=2) + R(x - 4, yy - 28, 8, 7, YEL, 0, NAVY, 1))
def hairs(x, yy): d.add("".join(P(f"M{x-15+i*6} {yy-20:g}q9 12 0 22t2 20", s="#5a3a20", sw=4) for i in range(6)) + R(x - 20, yy - 24, 40, 7, GOLD, 0, NAVY, 1))
def chain(x, yy): d.add("".join(f'<ellipse cx="{x-30+i*12}" cy="{yy + (3 if i%2 else -3):g}" rx="8" ry="5" fill="none" stroke="{GREY}" stroke-width="2.6"/>' for i in range(6)))
def comb(x, yy): d.add(P(f"M{x-24} {yy-4:g}q24 -22 48 0v6h-48z", RUST, NAVY, 1.2) + "".join(R(x - 23 + i * 6, yy + 2, 3, 16, RUST) for i in range(8)) + "".join(C(x - 12 + i * 12, yy - 6, 2.2, WHITE) for i in range(3)))
d.text(78, y + 118, "sells his watch", 14, 0, INK, 130, "middle"); d.text(322, y + 118, "sells her hair", 14, 0, INK, 130, "middle"); watch(78, y + 160); hairs(322, y + 156)
d.arrow(f"M104 {y+186:g}C160 {y+214:g} 226 {y+214:g} 284 {y+246:g}"); d.add(P(f"M296 {y+186:g}C240 {y+214:g} 174 {y+214:g} 116 {y+246:g}", s=RUST, sw=1.8).replace("/>", ' marker-end="url(#a)"/>'))
chain(78, y + 268); comb(322, y + 262); d.text(78, y + 302, "receives a chain, but the watch is gone", 14, 0, INK, 116, "middle"); d.text(322, y + 302, "receives combs, but the hair is gone", 14, 0, INK, 116, "middle")
d.save(y + 342)

# 4.1
d = D("time-and-space", "Clock time and page space"); y = d.y
for head_, a, b, la, lb in (("Three weeks of saying nothing", 330, 12, "3 weeks", "1 line"), ("Two minutes at the lorry door", 10, 330, "2 minutes", "30 lines")):
    d.text(20, y + 10, head_, 15, 1, NAVY, 360); y += 24
    for s, w, l, c in (("Clock", a, la, "#a9b8c8"), ("Page", b, lb, ROYAL)):
        w = w * .62; d.text(20, y + 17, s, 14, 0, INK, 50); d.add(R(72, y, w, 24, c)); d.text(80 + w, y + 17, l, 14, 1, NAVY, 100); y += 32
    y += 14
y = d.text(20, y + 6, "Summary crosses the weeks. Scene stops the clock.", 14, 0, INK, 360); d.save(y - 8)

# 4.2
d = D("road-as-obstacle", "The road is part of the plot"); y = d.y
d.add(R(20, y, 360, 226, "#c3ced8") + R(20, y + 108, 360, 118, "#a7b59f") + P(f"M20 {y+152:g}H380V{y+206:g}H20z", "#8b8f94") + P(f"M20 {y+179:g}H380", s=WHITE, sw=3).replace("/>", ' stroke-dasharray="16 12"/>') + P(f"M208 {y+108:g}C232 {y+140:g} 186 {y+176:g} 224 {y+226:g}H316C284 {y+180:g} 326 {y+146:g} 288 {y+108:g}z", "#a08258", "#7d6440", 1.6) + "".join(P(f"M{230+i*3} {y+134+i*22:g}q12 -6 24 0t24 0", s="#c9ae84", sw=2) for i in range(4)))
d.add(P(f"M324 {y+108:g}v-26h46v26z", WHITE, NAVY, 1.4) + P(f"M318 {y+82:g}L347 {y+62:g}L376 {y+82:g}z", RUST)); d.text(347, y + 52, "Market", 14, 1, NAVY, 70, "middle")
d.add(R(26, y + 106, 78, 58, ROYAL, 0, NAVY, 1.4) + R(104, y + 126, 34, 38, YEL, 0, NAVY, 1.4) + R(112, y + 131, 20, 14, "#dcebf7", 0, NAVY, 1) + C(48, y + 168, 11, NAVY) + C(48, y + 168, 4, WHITE) + C(118, y + 168, 11, NAVY) + C(118, y + 168, 4, WHITE))
person(d, 184, y + 206, GOLD, 1.15); d.add(C(177, y + 134, 4, NAVY) + C(192, y + 134, 4, NAVY)); 
for x in (148, 160, 154): d.add(P(f"M{x-9} {y+(208 if x != 154 else 190):g}q-2 -20 9 -22q11 2 9 22z", "#e2cf9f", WOOD, 1.2))
d.add("".join(P(f"M{30+i*23+(j%2)*10} {y+8+j*26:g}l-4 12", s="#eef3f7", sw=1.4) for i in range(15) for j in range(4) if not (j > 1 and i > 11)))
y = d.text(20, y + 252, "What she wants is on the other side. How she crosses will tell us who she is.", 14, 0, INK, 360); d.save(y - 8)

# 4.3
d = D("said-and-meant", "What they say, and what they mean"); y = d.y
d.add(R(20, y, 360, 300, "#f1ede3") + R(20, y + 262, 360, 38, "#d8cdb6"))
balloon(d, 32, y + 8, 158, 50, 40, 1); d.text(42, y + 38, "I miss him.", 14, 0, MUTED, 140); balloon(d, 214, y + 8, 154, 50, 90, 1); d.text(224, y + 29, "Do not let us forget him.", 14, 0, MUTED, 136)
balloon(d, 32, y + 84, 158, 70, 60); d.text(42, y + 106, "\u201cYour father would have liked the new church.\u201d", 13.5, 1, NAVY, 142); balloon(d, 214, y + 84, 154, 70, 74); d.text(224, y + 114, "\u201cHe liked the old one.\u201d", 13.5, 1, NAVY, 140)
bust(d, 100, y + 262, ROYAL, 19); d.add(P(f"M79 {y+197:g}q-3 -26 21 -28q24 2 21 28q-21 -9 -42 0z", GOLD) + P(f"M118 {y+176:g}l16 -8l-3 17z", GOLD)); bust(d, 296, y + 262, RUST, 19); d.add(C(296, y + 178, 8, NAVY))
d.add(R(168, y + 238, 62, 9, "#1f6b45") + R(168, y + 247, 62, 9, GOLD) + R(168, y + 256, 62, 9, "#1f6b45") + P(f"M124 {y+244:g}L168 {y+250:g}", s=SKIN, sw=7))
y = d.text(20, y + 326, "She folds the wrapper again, though it is already folded. Her hands say what she will not.", 14, 0, INK, 360); d.save(y - 8)

# 5.1
d = D("one-object-three-meetings", "One small label, met three times"); y = d.y
for k, (h, s) in enumerate((("Tuesday", "A clue: whose phone is this?"), ("Thursday", "A burden: he cannot stop looking"), ("Sunday", "A welcome: somebody needs him"))):
    x = 20 + k * 123; d.add(R(x, y, 114, 164, (SKY, NIGHT, CREAM)[k], 0, NAVY, 1.2))
    if k == 0: d.add(R(x + 14, y + 14, 86, 136, NAVY, 8) + C(x + 30, y + 32, 7, DUSK, GREY)); label(d, x + 20, y + 74)
    if k == 1: d.add(R(x + 10, y + 36, 94, 82, "#0c1930", 6, GREY, 1.4) + P(f"M{x+36} {y+150:g}q-4 -20 6 -34h30q10 14 6 34z", SKIN)); label(d, x + 20, y + 58)
    if k == 2: d.add(f'<g transform="rotate(-24 {x+57} {y+84:g})">' + P(f"M{x+36} {y+58:g}h42l-6 88h-30z", NAVY) + C(x + 57, y + 40, 24, GREY, NAVY) + "".join(P(f"M{x+36+i*7} {y+22+abs(3-i)*4:g}V{y+58-abs(3-i)*4:g}", s=NAVY, sw=1) for i in range(7)) + "</g>"); label(d, x + 28, y + 92, 60, 30, 8)
    d.text(x + 57, y + 186, h, 14.5, 1, NAVY, 114, "middle"); d.text(x + 57, y + 206, s, 13.5, 0, INK, 112, "middle")
y = d.text(20, y + 276, "The label never changes. What it means to him does.", 14, 0, INK, 360); d.save(y - 8)

# 5.2
d = D("where-the-words-went", "From 3,900 words to 3,000"); y = d.y; x0, k = 20, 330 / 3900
rows = (("First draft", 0, 3900, "3,900", "#a9b8c8"), ("Slow opening", 3500, 400, "\u2212400", RED), ("Idle market scene", 3250, 250, "\u2212250", RED), ("Repeated facts", 3100, 150, "\u2212150", RED), ("Explaining", 3000, 100, "\u2212100", RED), ("Final story", 0, 3000, "3,000", ROYAL))
for n, a, w, l, c in rows:
    big = a == 0
    if big: d.add(R(x0, y, w * k, 30, c)); d.text(x0 + 10, y + 20, n, 14, 1, WHITE if c == ROYAL else NAVY, 160); d.text(x0 + w * k - 8, y + 20, l, 14, 1, WHITE if c == ROYAL else NAVY, 60, "end")
    else: d.add(R(x0 + a * k, y, w * k, 26, c)); d.text(x0 + a * k - 54, y + 18, n, 14, 0, INK, 200, "end"); d.text(x0 + a * k - 8, y + 18, l, 14, 1, RED, 60, "end")
    y += 38
y = d.text(20, y + 14, "The reader will never miss them. That is how you know they could go.", 14, 0, INK, 360); d.save(y - 8)

# 5.3
d = D("one-story-three-magazines", "One story, three tries"); y = d.y
ms = "JFMAMJJAS"; x0, w = 118, 29
for i, m in enumerate(ms): d.text(x0 + w * (i + .5), y + 8, m, 14, 1, NAVY, 24, "middle"); d.add(P(f"M{x0+i*w} {y+16:g}V{y+156:g}", s="#d3dae2", sw=1))
d.add(P(f"M{x0+9*w} {y+16:g}V{y+156:g}", s="#d3dae2", sw=1))
for k, (n, a, b, res, c) in enumerate((("Magazine A", .4, 2.5, "No", RED), ("Magazine B", 2.8, 5.5, "No", RED), ("Magazine C", 5.8, 7.6, "Yes", "#1f6b45"))):
    yy = y + 28 + k * 44; d.text(20, yy + 16, n, 14, 0, INK, 96); d.add(R(x0 + a * w, yy, (b - a) * w, 22, "#a9b8c8" if k < 2 else ROYAL)); d.text(x0 + b * w + 6, yy + 16, res, 14.5, 1, c, 40)
y = d.text(20, y + 186, "Look at the gaps. After each \u201cno\u201d the story was out again within days. Send to one magazine at a time unless its rules allow more.", 14, 0, INK, 360); d.save(y - 8)
