"""Lesson pictures for Copywriting for Ministry and Business. Run: python3 scripts/drawings/copywriting-for-ministry-and-business.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("copywriting-for-ministry-and-business")
GREY, RULE, STEEL, PALE, OCHRE = "#8a95a3", "#d3dae2", "#b9c8d8", "#f3ead0", "#7a5a10"


def axes(d, y, b, up="", x0=44, x1=380):
    d.add(P(f"M{x0} {y:g}V{b:g}H{x1}", s=NAVY, sw=1.4))
    if up: d.text(x0, y - 8, up, 12.5, 0, MUTED, 320)


def end(d, y, s):
    d.save(d.text(20, y, s, 14, 0, INK, 360) - 8)


def dash(p, c=GREY, sw=1.6, a="6 5"):
    return P(p, s=c, sw=sw).replace("/>", f' stroke-dasharray="{a}"/>')


# 1.1
d = D("one-request-or-five", "One request, or five?"); y = d.y
for h, rows, c in (("The flyer that asked for one thing", (("Come", 58),), GOLD), ("The flyer that asked for five", (("Come", 17), ("Follow our page", 7), ("Give", 4), ("Join the choir", 2), ("Bring friends", 1)), STEEL)):
    d.text(20, y + 6, h, 14.5, 1, NAVY, 340); y += 20
    for s, n in rows: d.text(20, y + 17, s, 14, 0, INK, 120); d.add(R(140, y + 2, n * 3.6, 22, c, 0, NAVY, 1)); d.text(147 + n * 3.6, y + 19, str(n), 14.5, 1, NAVY, 40); y += 30
    y += 24
end(d, y + 2, "Replies from 500 flyers of each kind.")

# 1.2
d = D("can-you-check-it", "Can a customer check it?"); y = d.y; n = 0
def words_in(d, x, y, parts, w=328, size=14):
    global n
    x0 = x
    for s, m in parts:
        b = 1 if m else 0; ww = width(s, size, b)
        if x + ww + (18 if m else 0) > x0 + w: x = x0; y += 25
        d.text(x, y, s, size, b, NAVY if m else INK, 350)
        if m: n += 1; d.add(P(f"M{x} {y+5:g}h{ww:g}", s=GOLD, sw=2.4) + C(x + ww + 15, y - 5, 7.5, WHITE, NAVY)); d.text(x + ww + 15, y - 1, str(n), 11, 1, NAVY, 14, "middle"); ww += 20
        x += ww + 5
    return y
for h, c, lines, note in (("Before", RED, ((("Kingsley\u2019s Unisex Salon.", 0),), (("We offer haircuts, shaving, dyeing, braiding", 0),), (("and all kinds of hair services.", 0),), (("Quality is our watchword.", 0),)), "0 facts to check"),
                    ("After", ROYAL, ((("Look sharp for work, church", 0),), (("or that special day.", 0),), (("Ojodu Berger, opposite the filling station", 1),), (("Clean tools for every customer", 1),), (("Generator always on", 1),), (("Haircut from \u20a62,000", 1),), (("Open 8 a.m. \u2013 9 p.m. daily", 1),), (("WhatsApp: 0803 000 0000", 1),)), "6 facts to check")):
    d.text(20, y + 6, h, 14.5, 1, c, 100); d.text(380, y + 6, note, 14, 1, c, 200, "end"); at = len(d.e); z = y + 42
    for l in lines: z = words_in(d, 34, z, l) + 26
    d.e.insert(at, R(20, y + 16, 360, z - y - 24, WHITE, 0, NAVY, 1.4)); y = z + 20
d.save(y - 30)

# 1.3
d = D("an-hour-later", "What they remembered an hour later"); y = d.y
for s, k in (("Day", 17), ("Place", 15), ("Time", 9), ("Phone number", 1)):
    d.text(20, y + 6, s, 14.5, 1, NAVY, 200); d.text(380, y + 6, f"{k} of 20", 14.5, 1, RED if k == 1 else NAVY, 100, "end")
    for i in range(20): d.add(C(27 + i * 18.2, y + 27, 6.6, (RED if k == 1 else GOLD) if i < k else WHITE, NAVY if i < k else GREY))
    y += 62
end(d, y + 2, "Each circle is one listener. The announcement was read once.")

# 2.1
d = D("six-answers", "Six answers on one flyer"); y = d.y; d.rect(48, y, 304, 312, WHITE, NAVY, sw=1.6); d.add(R(48, y, 304, 66, NAVY))
d.text(64, y + 41, "Youth Revival Night", 21, 1, WHITE, 280)
for q, s, b in ((92, "An evening of worship, prayer and", 0), (110, "a message on purpose, for young people", 0), (150, "Friday 14 August, 6 to 9 p.m.", 1), (184, "Grace Chapel, 12 Wetheral Road, Owerri", 1), (202, "(opposite the Post Office)", 0), (236, "Pastor (Mrs) Ngozi Eze", 1), (254, "and the Grace Chapel Choir", 0), (290, "Free. No need to register.", 1)): d.text(64, y + q, s, 13.2 if b else 13, b, NAVY if b else INK, 284)
for i, q in enumerate((34, 96, 145, 180, 232, 285), 1): hline(d, 32, y + q, 48, NAVY, 1.2); d.dot(27, y + q, i, r=12)
y += 342
for i, s in enumerate(("What", "Why", "When", "Where", "Who", "How"), 1): x = 32 + ((i - 1) % 3) * 120; yy = y + (i - 1) // 3 * 30; d.dot(x, yy - 5, i, r=12); d.text(x + 20, yy, s, 14.5, 1, NAVY, 80)
d.save(y + 32)

# 2.2
d = D("twenty-two-desks", "Twenty-two desks to go"); y = d.y
for i in range(41):
    x = 20 + (i % 7) * 52; yy = y + (i // 7) * 40; d.add(R(x, yy, 44, 32, STEEL if i < 19 else WHITE, 0, NAVY if i < 19 else OCHRE, 1.2 if i < 19 else 1.6))
    if i >= 19: d.text(x + 22, yy + 21, "\u20a635k", 12.5, 1, OCHRE, 44, "middle")
y += 264
d.add(R(20, y - 13, 18, 14, STEEL, 0, NAVY, 1.2)); d.text(46, y, "19 pupils have a desk", 14, 0, INK, 300); d.add(R(20, y + 13, 18, 14, WHITE, 0, OCHRE, 1.6)); d.text(46, y + 26, "22 share or write on their knees", 14, 0, INK, 320); d.save(d.text(20, y + 56, "One square, \u20a635,000. All of them, \u20a6770,000.", 14.5, 1, NAVY, 360) - 12)

# 2.3
d = D("the-visitors-path", "A visitor\u2019s first five minutes"); y = d.y; h = 270
d.add(R(20, y, 360, h, "#eef1ee", 0, NAVY, 1.6) + R(168, y + h - 3, 64, 7, WHITE)); d.text(200, y + h + 20, "Road", 13, 0, MUTED, 60, "middle")
d.add(R(150, y + 22, 210, 130, WHITE, 0, NAVY, 2)); d.text(255, y + 48, "Main hall", 14.5, 1, NAVY, 150, "middle")
for r_ in range(3):
    for s_ in (0, 1): d.add(R(172 + s_ * 92, y + 64 + r_ * 18, 74, 6, STEEL))
d.add(R(232, y + 148, 46, 8, "#eef1ee")); d.add(R(36, y + 118, 84, 74, STEEL, 0, NAVY, 1.6)); d.text(78, y + 150, "Children", 13, 1, NAVY, 80, "middle"); d.text(78, y + 168, "(blue)", 12.5, 0, INK, 80, "middle"); d.add(R(36, y + 22, 60, 50, WHITE, 0, NAVY, 1.6)); d.text(66, y + 52, "Toilets", 12.5, 1, NAVY, 58, "middle")
d.add(dash(f"M200 {y+h:g}V{y+212:g}H122", ROYAL, 2) + dash(f"M134 {y+212:g}V{y+47:g}H98", ROYAL, 2) + dash(f"M200 {y+212:g}H255V{y+128:g}", ROYAL, 2))
for i, (x, q) in enumerate(((200, 244), (122, 205), (116, 47), (255, 178), (255, 126)), 1): d.dot(x, y + q, i, r=12)
y += h + 50
for i, s in enumerate(("Am I in the right place? Is there parking?", "May my children come in here?", "Where are the toilets?", "Will anybody make me stand up?", "How long will it last?"), 1): d.dot(32, y - 5, i, r=11.5); d.text(52, y, s, 14, 0, INK, 330); y += 28
d.save(y - 18)

# 3.1
d = D("questions-in-a-week", "Questions in one week"); y = d.y
for s, a, b in (("\u201cHow much?\u201d", 34, 6), ("\u201cHow long will it take?\u201d", 15, 2), ("\u201cWhere are you?\u201d", 12, 1), ("\u201cCan you copy this style?\u201d", 9, 11)):
    d.text(20, y + 6, s, 14.5, 1, NAVY, 340)
    for k, (v, c) in enumerate(((a, STEEL), (b, GOLD))): d.add(R(20, y + 15 + k * 21, v * 9, 18, c, 0, NAVY, 1)); d.text(27 + v * 9, y + 29 + k * 21, str(v), 14, 1, NAVY, 40)
    y += 78
d.add(R(20, y - 9, 14, 14, STEEL, 0, NAVY, 1) + R(20, y + 15, 14, 14, GOLD, 0, NAVY, 1)); d.text(42, y + 3, "Before she put up the price list", 14, 0, INK, 330); d.text(42, y + 27, "After", 14, 0, INK, 330); d.save(y + 27)

# 3.2
d = D("when-they-write", "When do they write?"); y = d.y + 22; b = y + 190; axes(d, y, b, "Messages in a week", 30); v = (5, 8, 11, 9, 7, 9, 13, 20, 8); w = 38; X = lambda i: 34 + i * w
d.add(R(X(1), y + 6, 5 * w, b - y - 6, "#eef1ee"))
for i, q in enumerate(v): d.add(R(X(i) + 3, b - q * 8, w - 6, q * 8, STEEL if 1 <= i <= 5 else GOLD, 0, NAVY, 1)); d.text(X(i) + w / 2, b - q * 8 - 6, str(q), 14, 1, NAVY, 30, "middle")
hline(d, 30, b, 380)
for i, s in ((0, "6am"), (1, "8"), (3, "noon"), (5, "4"), (6, "6pm"), (8, "10pm")): d.text(X(i), b + 18, s, 12.5, 0, INK, 50, "start" if i == 0 else "middle")
d.text(X(3.5), y + 24, "Shop open: 44", 14, 1, NAVY, 180, "middle"); d.text(380, y - 8, "Closed: 46", 14, 1, OCHRE, 120, "end")
end(d, b + 46, "The busiest two hours of the day came after she had gone home.")

# 3.3
d = D("how-long-has-he-got", "How long has the driver got?"); y = d.y
d.text(20, y + 6, "Letters", 13, 0, MUTED, 70); d.text(100, y + 6, "Can be read from", 13, 0, MUTED, 150); d.text(380, y + 6, "At 40 km/h", 13, 0, MUTED, 90, "end"); y += 22
for cm in (5, 10, 20, 30):
    m = cm * 3; t = m / (40 / 3.6); H = 12 + cm * 1.5; d.text(20, y + 14 + H * .5, f"{cm} cm", 14.5, 1, NAVY, 70); yy = y + 9 + H * .5
    d.add(P(f"M100 {yy:g}h{m*2:g}", s=ROYAL, sw=2.4) + P(f"M100 {yy-6:g}v12M{100+m*2:g} {yy-6:g}v12", s=ROYAL, sw=2)); d.text(108 + m * 2, yy + 5, f"{m} m", 14, 1, NAVY, 50); d.text(380, yy + 5, f"{t:.1f} s", 15, 1, RED if t < 3 else NAVY, 60, "end"); y += 46
end(d, y + 24, "He reads two or three words a second, and he is also driving.")

# 4.1
d = D("what-was-counted", "What was counted"); y = d.y; d.text(20, y + 10, "\u201cThousands were saved!\u201d", 18, 1, RED, 340, strike=1); y += 44
for s, k in (("Came to the outreach (about)", 400), ("Asked for prayer", 120), ("Came to church the next Sunday", 45), ("Joined the class", 18)): d.text(20, y + 4, s, 14, 0, INK, 340); d.add(R(20, y + 13, k * .78, 24, GOLD if k < 100 else STEEL, 0, NAVY, 1)); d.text(28 + k * .78, y + 31, str(k), 15, 1, NAVY, 50); y += 62
d.save(y - 16)

# 4.2
A = (3, 6, 8, 10, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31); B = (2, 5, 11, 17, 23, 28, 34, 40, 46, 52, 58, 64, 69, 74)
d = D("two-weeks-of-flyers", "Two weeks of flyers"); y = d.y + 22; b = y + 200; axes(d, y, b, "Flyers brought in so far"); X = lambda n: 44 + n * 21; Y = lambda q: b - q * 2.5
d.add(R(44, y, 42, b - y, "#eef1ee"))
for v, c in ((A, STEEL), (B, ROYAL)): d.add(P("M44 %gL" % b + "L".join(f"{X(i+1)} {Y(q):g}" for i, q in enumerate(v)), s=c, sw=3))
hline(d, 44, b, 380); d.text(X(14) - 4, Y(74) - 9, "74", 15, 1, NAVY, 30, "end"); d.text(X(14) - 2, Y(31) - 9, "31", 15, 1, NAVY, 30, "end"); d.text(X(8) - 10, Y(46) - 12, "B: Hot Bread at 6 a.m.", 13.5, 1, ROYAL, 200, "end"); d.text(X(13), Y(20) + 18, "A: Fresh Bread Daily", 13.5, 1, NAVY, 200, "end")
for n in (2, 7, 14): d.text(X(n), b + 18, str(n), 13, 0, INK, 30, "middle")
d.text(380, b + 36, "day", 12.5, 0, MUTED, 40, "end")
end(d, b + 62, "After two days it was 6 for A and 5 for B.")

# 4.3
d = D("count-backwards", "Count backwards from the day"); y = d.y + 12; day = lambda k: y + (30 - k) * 10.4
d.add(P(f"M96 {day(30):g}V{day(0):g}", s=NAVY, sw=2))
for k in range(31): d.add(P(f"M{92 if k % 7 else 88} {day(k):g}h{8 if k % 7 else 16}", s=NAVY, sw=1))
for k, dt, s in ((30, "Wed 15 July", "Agree the brief"), (25, "Mon 20 July", "Show the draft"), (21, "Fri 24 July", "Get approval in writing"), (18, "Mon 27 July", "Check the printer\u2019s proof"), (16, "Wed 29 July", "Collect the flyers"), (14, "Fri 31 July", "Hand them out"), (0, "Fri 14 August", "The event")):
    yy = {16: 1, 14: 6}.get(k, 0); d.add(C(96, day(k), 5.5, GOLD if k in (0, 21) else WHITE, NAVY)); d.text(82, day(k) + 5 + yy, dt.split(" ", 1)[1].replace("August", "Aug"), 13, 1 if k in (0, 21) else 0, NAVY, 74, "end"); d.text(116, day(k) + 5 + yy, s, 14.5, 1, NAVY, 250)
d.text(116, day(7) + 5, "Two weeks for people to plan", 14, 0, MUTED, 260); d.save(day(0) + 4)
