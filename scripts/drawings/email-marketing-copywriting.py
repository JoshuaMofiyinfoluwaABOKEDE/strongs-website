"""Lesson pictures for Email Marketing Copywriting. Run: python3 scripts/drawings/email-marketing-copywriting.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("email-marketing-copywriting")
GREY, RULE, STEEL, PALE, MID, OCHRE = "#8a95a3", "#d3dae2", "#b9c8d8", "#f3ead0", "#54728c", "#7a5a10"


def axes(d, y, b, up="", x0=48, x1=380):
    d.add(P(f"M{x0} {y:g}V{b:g}H{x1}", s=NAVY, sw=1.4))
    if up: d.text(x0, y - 8, up, 12.5, 0, MUTED, 300)


def end(d, y, s):
    d.save(d.text(20, y, s, 14, 0, INK, 360) - 8)


# 1.1
d = D("the-locked-account", "When the account is locked"); y = d.y + 22; b = y + 170; axes(d, y, b, "Bookings each week")
X = lambda w: 62 + (w - 1) * 34.5; Y = lambda v: b - v * 23
d.add(R(X(4) + 14, y, 2 * 34.5 + 8, 170, "#f1e3e3")); d.text(X(5) + 17, y + 14, "Locked", 12.5, 1, RED, 80, "middle")
one, two = [6, 5, 6, 6, 1, 0, 1, 3, 4, 4], [6, 5, 6, 6, 4, 4, 5, 6, 6, 7]
for v in (2, 4, 6): d.text(40, Y(v) + 4, str(v), 12.5, 0, INK, 30, "end")
for vals, c, dash in ((one, GOLD, ""), (two, ROYAL, "")): d.add(P("M" + "L".join(f"{X(i+1):g} {Y(v):g}" for i, v in enumerate(vals)), s=c, sw=3) + "".join(C(X(i + 1), Y(v), 3.6, WHITE, c) for i, v in enumerate(vals)))
for w in (1, 5, 10): d.text(X(w) if w < 10 else 382, b + 18, f"Week {w}", 12.5, 0, INK, 70, "middle" if w < 10 else "end")
d.add(P(f"M20 {b+42:g}h24", s=ROYAL, sw=3) + P(f"M20 {b+66:g}h24", s=GOLD, sw=3)); d.text(52, b + 47, "Instagram and an email list", 14, 0, INK, 320); d.text(52, b + 71, "Instagram alone", 14, 0, INK, 320)
end(d, b + 100, "The list did not replace Instagram. It kept the door open while Instagram was shut.")

# 1.2
d = D("where-a-thousand-go", "Where do 1,000 emails go?"); y = d.y + 6
for h, parts in (("A list built by permission", ((960, NAVY), (25, GOLD), (15, RED))), ("A bought list", ((380, NAVY), (400, GOLD), (220, RED)))):
    d.text(20, y + 8, h, 14.5, 1, NAVY, 340); x = 20
    for n, c in parts:
        w = n * .36; d.add(R(x, y + 20, w, 44, c, 0, WHITE, .8))
        if w > 50: d.text(x + w / 2, y + 47, str(n), 15, 1, WHITE if c != GOLD else NAVY, w, "middle")
        x += w
    if parts[0][0] == 960: d.text(380, y + 82, "25 spam, 15 bounced", 12.5, 0, INK, 200, "end")
    y += 104
for i, (c, s) in enumerate(((NAVY, "Inbox"), (GOLD, "Spam folder"), (RED, "Bounced: no such address"))): x = (20, 88, 194)[i]; d.add(R(x, y - 6, 13, 13, c)); d.text(x + 19, y + 5, s, 13, 0, INK, 180)
end(d, y + 38, "The bought list also makes your next email to everyone harder to deliver.")

# 1.3
d = D("nine-parts", "Nine parts, nine jobs"); y = d.y
d.rect(20, y, 250, 76, "#f4f6f9", NAVY, 0, 1.4); d.text(30, y + 20, "Ada from Simple Books", 13.5, 1, NAVY, 200); d.text(30, y + 41, "Where did last month\u2019s profit go?", 13, 1, INK, 236); d.text(30, y + 61, "It probably isn\u2019t stolen. It leaks.", 13, 0, MUTED, 236)
y2 = y + 92; d.rect(20, y2, 250, 306, WHITE, NAVY, 0, 1.4); d.text(30, y2 + 24, "Chioma expected to find waste.", 13.5, 0, INK, 230); d.text(30, y2 + 42, "She found \u20a638,000 a month.", 13.5, 0, INK, 230)
d.add("".join(R(30, y2 + 64 + i * 11, 222 if i % 4 != 3 else 130, 3.4, "#c3ccd6") for i in range(7)))
d.rect(30, y2 + 152, 186, 34, ROYAL, ROYAL); d.text(123, y2 + 174, "Watch the 5-minute lesson", 13, 1, WHITE, 180, "middle")
d.text(30, y2 + 212, "Ada, founder", 13.5, 0, INK, 200); d.text(30, y2 + 238, "P.S. Write down every credit sale.", 13, 0, INK, 236)
hline(d, 30, y2 + 256, 258, RULE, 1); d.text(30, y2 + 274, "Simple Books, 4 Market Road, Enugu", 11.5, 0, MUTED, 236); d.text(30, y2 + 291, "You joined our weekly lesson. Unsubscribe", 11.5, 0, MUTED, 236)
for n, yy, s in ((1, y + 15, "Sender"), (2, y + 37, "Subject"), (3, y + 59, "Preview"), (4, y2 + 30, "Opening"), (5, y2 + 94, "Body"), (6, y2 + 169, "Button"), (7, y2 + 207, "Sign-off"), (8, y2 + 234, "P.S."), (9, y2 + 280, "Footer")):
    d.add(P(f"M270 {yy:g}H290", s=NAVY, sw=1)); d.dot(302, yy, n, r=11.5); d.text(320, yy + 5, s, 13.5, 1, NAVY, 76)
end(d, y2 + 332, "The top box is what the inbox shows. The rest waits behind it.")

# 2.1
d = D("cut-off-in-the-inbox", "Where does the phone cut?"); y = d.y
rows = (("Hope Clinic", "A very special announcement from the management: we have moved", 0), ("Hope Clinic", "We have moved to 9 Ring Road", 1), ("Green Hill School", "This is to kindly remind all our parents that fees are due", 0), ("Green Hill School", "Fees are due on Friday", 1), ("Grace Chapel", "Please note the following change to the time of the service", 0), ("Grace Chapel", "Sunday service now starts at 8am", 1))
d.rect(20, y, 300, 62 * 6, WHITE, NAVY, 0, 1.4)
for i, (f, s, ok) in enumerate(rows):
    yy = y + i * 62
    if i: hline(d, 20, yy, 320, RULE, 1)
    d.add(C(42, yy + 31, 12, STEEL if ok else "#e1e6ec", NAVY)); d.text(64, yy + 24, f, 13, 0, MUTED, 220); cut = s if len(s) <= 34 else s[:34].rstrip() + "\u2026"
    d.text(64, yy + 45, cut, 13.5, 1, NAVY if ok else RED, 254); d.text(328, yy + 36, "Kept" if ok else "Lost", 13.5, 1, ROYAL if ok else RED, 60)
end(d, y + 62 * 6 + 26, "This phone shows 34 letters. Other phones show a few more or less.")

# 2.2
d = D("weight-of-each-part", "The party email, measured"); y = d.y
parts = (("Problem", 37, STEEL, "80 guests, and you must guess"), ("Pressure", 10, MID, "December: caterers are full"), ("Answer", 31, ROYAL, "A menu priced per head"), ("Button", 6, GOLD, "See the menu and prices"), ("True limit", 17, MID, "12 events, six taken"), ("P.S.", 15, STEEL, "Book a tasting"))
for s, n, c, t in parts:
    h = max(n * 3.7, 36); d.add(R(20, y, 96, h, c, 0, WHITE, 1.4)); d.text(68, y + h / 2 + 5, f"{n}", 17, 1, WHITE if c in (MID, ROYAL) else NAVY, 90, "middle")
    d.text(130, y + h / 2 - 2, s, 14, 1, NAVY, 240); d.text(130, y + h / 2 + 15, t, 13, 0, INK, 250); y += h
end(d, y + 26, "The number is the count of words. Forty words in every hundred go to her worry before the answer comes.")

# 2.3
d = D("pictures-off", "What if pictures are blocked?"); y = d.y
def cake(d, x, y, w):
    c = x + w / 2; d.add(R(x, y, w, 74, "#e9e4d8") + R(c - 34, y + 36, 68, 24, "#5b3a29", 0, NAVY, 1) + R(c - 23, y + 16, 46, 20, "#6d4836", 0, NAVY, 1) + R(c - 42, y + 60, 84, 4, STEEL, 0, NAVY, 1))
for i, (h, img) in enumerate((("One big picture", 1), ("Real words", 0))):
    d.text(20, y + 6, h, 14.5, 1, RED if img else ROYAL, 300); d.text(20, y + 26, "Pictures on", 12.5, 0, MUTED, 160); d.text(206, y + 26, "Pictures off", 12.5, 0, MUTED, 160)
    t = y + 34
    for x in (20, 206): d.rect(x, t, 174, 168, WHITE, NAVY, 0, 1.4)
    def words(x):
        d.text(x + 87, t + 104, "Chocolate cake, \u20a618,000", 13.5, 1, NAVY, 168, "middle"); d.text(x + 87, t + 122, "Order by Thursday", 13, 0, INK, 160, "middle"); d.rect(x + 40, t + 132, 94, 26, ROYAL, ROYAL); d.text(x + 87, t + 150, "Order a cake", 12.5, 1, WHITE, 92, "middle")
    cake(d, 21, t + 1, 172); words(20)
    if img:
        d.add(P(f"M218 {t+12:g}H368V{t+156:g}H218z", s=GREY, sw=1.2).replace("/>", ' stroke-dasharray="4 4"/>') + P(f"M283 {t+72:g}l20 20m0 -20l-20 20", s=GREY, sw=2)); d.text(293, t + 116, "Nothing to read", 13, 0, MUTED, 150, "middle")
    else:
        d.add(P(f"M218 {t+10:g}H368V{t+72:g}H218z", s=GREY, sw=1.2).replace("/>", ' stroke-dasharray="4 4"/>')); d.text(293, t + 46, "Two-layer cake", 12.5, 0, MUTED, 148, "middle"); words(206)
    y = t + 200
end(d, y + 2, "The grey words in the last box are the alt text.")

# 3.1
d = D("while-they-remember-you", "While they still remember you"); y = d.y + 22; b = y + 190; axes(d, y, b, "Interest")
X = lambda t: 60 + t * 41; pts = [(0, 1), (.5, .84), (1, .8), (2, .7), (3, .66), (4, .58), (5, .56), (6, .5), (7, .48)]
Yv = lambda v: b - v * 172; f = lambda t: next(v for q, v in pts if q == t)
d.add(P(f"M{X(0)} {Yv(1):g}C{X(.4):g} {Yv(.8):g} {X(.8):g} {Yv(.8):g} {X(1)} {Yv(.8):g}S{X(2.4):g} {Yv(.67):g} {X(3)} {Yv(.66):g}S{X(4.4):g} {Yv(.57):g} {X(5)} {Yv(.56):g}S{X(6.5):g} {Yv(.48):g} {X(7)} {Yv(.48):g}", s=ROYAL, sw=3))
d.add(P(f"M{X(0)} {Yv(1):g}C{X(.6):g} {Yv(.5):g} {X(1.6):g} {Yv(.25):g} {X(3)} {Yv(.15):g}S{X(6):g} {Yv(.05):g} {X(7)} {Yv(.04):g}", s=GREY, sw=2).replace("/>", ' stroke-dasharray="6 5"/>')); d.text(X(3) + 4, Yv(.15) - 14, "No emails", 13, 0, MUTED, 130)
d.text(X(3) + 20, Yv(.66) - 34, "With five emails", 13.5, 1, ROYAL, 120)
for n, t in enumerate((0, 1, 3, 5, 7), 1): d.add(P(f"M{X(t)} {Yv(f(t)):g}V{b:g}", s=STEEL, sw=1.2)); d.dot(X(t), Yv(f(t)), n)
for t in range(8): d.text(X(t), b + 18, str(t), 12.5, 0, INK, 30, "middle")
d.text(380, b + 36, "days after joining", 12.5, 0, MUTED, 200, "end"); y = b + 64
for n, (h, s) in enumerate((("Deliver", "the gift, at once"), ("Quick win", "one thing to do today"), ("Story", "who is writing to you"), ("Proof", "someone it helped"), ("Offer", "clear, with an easy no")), 1): d.dot(34, y - 5, n); d.text(56, y, h, 14, 1, NAVY, 90); d.text(140, y, s, 14, 0, INK, 240); y += 30
d.save(y - 20)

# 3.2
d = D("five-days-open", "Five days, 80 enrolments"); y = d.y + 14; b = y + 180; d.add(P(f"M40 {b:g}H380", s=NAVY, sw=1.4))
for i, (day, n, s) in enumerate((("Mon", 24, "Doors open"), ("Tue", 9, "A student\u2019s story"), ("Wed", 6, "Your questions"), ("Thu", 8, "Is it for a small shop?"), ("Fri", 33, "Closes tonight"))):
    x = 48 + i * 67; h = n * 5; d.add(R(x, b - h, 50, h, NAVY if n > 20 else STEEL)); d.text(x + 25, b - h - 8, str(n), 15, 1, NAVY, 50, "middle"); d.text(x + 25, b + 19, day, 14, 1, NAVY, 60, "middle"); d.add(P(f"M{x+13} {b+32:g}h24v16h-24zM{x+13} {b+32:g}l12 9l12 -9", WHITE, ROYAL, 1.3)); d.text(x + 25, b + 66, s, 12, 0, INK, 64, "middle")
end(d, b + 122, "71 in every 100 joined on the first or the last day. The deadline worked because it was real.")

# 3.3
d = D("stop-when-she-buys", "Three emails, and a way out"); y = d.y
d.rect(20, y, 196, 38, NAVY, NAVY); d.text(118, y + 25, "She leaves a full cart", 14, 1, WHITE, 190, "middle"); y += 38
for w, h, s in (("3 hours", "A kind reminder", "\u201cYour gown is saved.\u201d"), ("1 day", "Doubts answered", "Size, delivery, returns"), ("3 days", "One last note", "Then silence")):
    d.arrow(f"M118 {y:g}V{y+34:g}"); d.text(128, y + 22, w, 13, 0, MUTED, 80); y += 36; d.rect(20, y, 196, 54, WHITE, NAVY, 0, 1.4); d.text(118, y + 22, h, 14, 1, NAVY, 190, "middle"); d.text(118, y + 41, s, 13, 0, INK, 190, "middle")
    d.arrow(f"M216 {y+27:g}H290"); d.text(222, y + 20, "bought?", 12.5, 0, MUTED, 66); d.add(P(f"M292 {y+27:g}V{y+27:g}", s=ROYAL)); y += 54
top = d.y + 38 + 36 - 6; d.rect(292, top, 88, y - top, PALE, GOLD, 0, 1.6); m = (top + y) / 2; d.text(336, m - 24, "STOP", 18, 1, NAVY, 80, "middle"); d.text(336, m - 2, "Send thanks,", 13, 0, INK, 84, "middle"); d.text(336, m + 16, "and help her", 13, 0, INK, 84, "middle"); d.text(336, m + 34, "to use it.", 13, 0, INK, 84, "middle")
end(d, y + 28, "The way out is a rule in the software. Ask whoever sets it up to show you that it works.")

# 4.1
d = D("thirteen-weeks", "Thirteen weeks at a bookshop"); y = d.y; n = 0
plan = (("September", "GOGG"), ("October", "GGGOG"), ("November", "GGGO"))
notes = ("Back to school, week 2", "Mid-term sale, week 4", "Christmas orders, week 4")
for (m, w), s in zip(plan, notes):
    d.text(20, y + 24, m, 14, 1, NAVY, 100)
    for i, k in enumerate(w): x = 116 + i * 52; d.add(R(x, y, 46, 38, GOLD if k == "O" else "#dfe5ec", 0, NAVY, 1.1)); d.text(x + 23, y + 25, str(i + 1), 14, 1 if k == "O" else 0, NAVY, 40, "middle")
    d.text(116, y + 57, s, 13, 0, OCHRE, 260); y += 78
d.add(R(20, y, 14, 14, "#dfe5ec", 0, NAVY, 1) + R(20, y + 24, 14, 14, GOLD, 0, NAVY, 1)); d.text(42, y + 12, "Gives: a review, a list, a reading tip (10)", 14, 0, INK, 330); d.text(42, y + 36, "Asks: an offer with an end date (3)", 14, 0, INK, 330)
end(d, y + 68, "The first offer lands when school lists come home, so it is useful as well.")

# 4.2
d = D("from-sent-to-sold", "From sent to sold"); y = d.y
for s, n, w, r, c in (("Sent", "5,000", 360, "", STEEL), ("Delivered", "4,900", 353, "98% of those sent", MID), ("Opened", "about 1,960", 141, "40% of delivered, an estimate", WHITE), ("Clicked", "147", 10.6, "3% of delivered", ROYAL), ("Ordered", "21", 2.4, "14% of those who clicked", NAVY)):
    d.text(20, y + 8, s, 14, 1, NAVY, 90); d.text(108, y + 8, n, 14, 0, INK, 100); d.text(380, y + 8, r, 13, 0, MUTED, 210, "end")
    bar = R(20, y + 16, w, 24, c, 0, NAVY, 1.2); d.add(bar.replace("/>", ' stroke-dasharray="5 4"/>') if s == "Opened" else bar); y += 60
end(d, y + 14, "Bars are to scale. One email in 233 became an order, and for this shop that was a good day.")

# 4.3
d = D("who-wants-what", "Who receives what?"); y = d.y
cols = ("Bible", "Children", "Training", "Events", "Giving"); rows = ("Parents", "Workers", "Students", "Partners", "Visitors")
want = {(0, 1), (0, 3), (1, 0), (1, 2), (2, 0), (2, 3), (3, 4), (3, 3), (4, 0)}; assert len(want) == 9
for h, after in (("Before: everyone gets everything (25)", 0), ("After: readers chose (9)", 1)):
    d.text(20, y + 6, h, 14.5, 1, NAVY, 360); y += 30
    for j, c in enumerate(cols): d.text(124 + j * 58, y, c, 12, 0, INK, 57, "middle")
    y += 9
    for i, r in enumerate(rows):
        d.text(20, y + 19, r, 13.5, 0, INK, 80)
        for j in range(5):
            k = (i, j) in want; x = 97 + j * 58; d.add(R(x, y, 54, 26, NAVY if k else (WHITE if after else "#ead7d7"), 0, NAVY if k else (RULE if after else RED), 1))
        y += 30
    y += 24
d.add(R(20, y - 10, 14, 14, NAVY) + R(20, y + 14, 14, 14, "#ead7d7", 0, RED, 1)); d.text(42, y + 2, "Wanted", 14, 0, INK, 200); d.text(42, y + 26, "Sent, but not wanted", 14, 0, INK, 300)
d.save(y + 24)
