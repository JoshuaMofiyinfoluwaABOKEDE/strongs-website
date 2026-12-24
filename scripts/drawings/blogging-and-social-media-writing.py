"""Lesson pictures for Blogging and Social Media Writing. Run: python3 scripts/drawings/blogging-and-social-media-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("blogging-and-social-media-writing")
DAYS = "MTWTFSS"

d = D("before-and-after-the-mission", "Before the mission, and after"); y = d.y
for t, cells in (("Before", {(2, 3): OCHRE, (2, 4): OCHRE, (2, 6): OCHRE}), ("After", {(w, k): c for w in range(4) for k, c in ((0, NAVY), (2, GOLD), (5, STEEL))})):
    d.text(20, y + 6, t, 16, 1, NAVY)
    for k in range(7): d.text(96 + k * 41, y + 6, DAYS[k], 13, 0, MUTED, 30, "middle")
    y += 16
    for w in range(4):
        d.text(20, y + 21, f"week {w+1}", 13, 0, INK, 60)
        for k in range(7): d.add(R(78 + k * 41, y, 36, 30, cells.get((w, k), WHITE), 0, NAVY if (w, k) in cells else "#b8c0ca", 1.1))
        y += 35
    y += 24
end(d, key(d, y, (OCHRE, "Harvest notice"), (NAVY, "Bible encouragement"), (GOLD, "Family tip"), (STEEL, "Church news")) - 14)

d = D("adas-tuesday", "Ada\u2019s Tuesday"); y = d.y + 6; H = 396; q = lambda h: y + (h - 6) / 18 * H
d.add(R(92, y, 52, H, MIST, 0, NAVY, 1.4))
for h, s in ((6, "6am"), (9, "9am"), (12, "noon"), (15, "3pm"), (18, "6pm"), (21, "9pm"), (24, "midnight")): d.text(84, q(h) + 5, s, 13, 0, MUTED, 70, "end"); d.add(P(f"M88 {q(h):g}h4", s=NAVY, sw=1.2))
for h, m, s, k in ((7.5, 10, "10 minutes, on the bus", "standing, one hand"), (13, 15, "15 minutes, at lunch", "with friends, no sound"), (17, 10, "10 minutes, walking back", "one eye on the road"), (22, 40, "40 minutes, in bed", "alone, and tired")):
    b = max(m / 60 / 18 * H, 4); d.add(R(92, q(h), 52, b, GOLD, 0, NAVY, 1)); d.add(P(f"M144 {q(h)+b/2:g}H164", s=NAVY, sw=1.2)); d.text(170, q(h) + b / 2 + 1, s, 14.5, 1, NAVY, 216); d.text(170, q(h) + b / 2 + 19, k, 13.5, 0, INK, 216)
end(d, y + H + 26, "Seventy-five minutes in all. Gold: the phone is in her hand.")

d = D("four-weeks-of-posts", "Four weeks of posts"); y = d.y
for i in range(4): d.text(146 + i * 66 + 14, y + 6, f"Week {i+1}", 13.5, 1, NAVY, 64, "middle")
y += 18
for s, c, on in (("Faith at Home", NAVY, (0, 1, 2, 3)), ("Family Tips", GOLD, (2,)), ("Church Life", STEEL, (0, 1, 3))):
    d.text(20, y + 28, s, 14, 1, INK, 104)
    for i in range(4): d.add(R(130 + i * 63.5, y, 59, 46, c if i in on else WHITE, 0, NAVY if i in on else "#b8c0ca", 1.1))
    if s == "Church Life": d.add(R(130 + 2 * 63.5, y, 59, 46, WHITE, 0, OCHRE, 2)); d.text(130 + 2 * 63.5 + 29.5, y + 28, "extra", 13, 0, OCHRE, 58, "middle")
    y += 51
end(d, y + 18, "Extra: the surprise outreach. Which pillar was forgotten?")

d = D("an-about-page", "An About page that works"); y = d.y
y = sheet(d, y, "Hi, I\u2019m Tolu. I write for {h1:young Nigerian Christians} who want to grow in faith while building their careers. {h2:Every Tuesday} I share a short Bible reflection and a practical tip on work, money or study. If you\u2019ve ever felt that {h3:faith and ambition pull in different directions,} you\u2019re in the right place. {h4:Start with my most-read post.}", 15)
end(d, notes(d, y + 6, "Who it is for", "What you will get, and when", "The reader thinks: that\u2019s me", "One door to walk through") - 6)

d = D("one-word-left", "Take out the padding"); y = d.y; g = "#b9c0c9"
at = y; import lesson_charts as L; L.STYLE["m"] = (g, 0)
y = sheet(d, y, "{m:Hello everyone, I hope you are all doing well. It has been a while since I posted. Today I want to share some of my thoughts on} {b:prayer,} {m:which is a very important topic.}", 18)
end(d, y + 2, "Grey words tell the reader nothing. What is left?")

d = D("same-words-two-shapes", "Same words, two shapes"); y = d.y; W = 172
import random; random.seed(4)
for x in (18, 210): d.add(R(x, y, W, 330, WHITE, 0, NAVY, 2)); d.add(R(x, y, W, 16, NAVY))
ln = lambda x, q, w, c=GREY, h=5: d.add(R(x, q, w, h, c))
for i in range(22): ln(30, y + 28 + i * 13.4, 148 if i < 21 else 70)
q = y + 28; x = 222
def para(n, last):
    global q
    for i in range(n): ln(x, q, 148 if i < n - 1 else last); q += 12
    q += 8
ln(x, q, 140, NAVY, 9); q += 14; ln(x, q, 96, NAVY, 9); q += 22; para(3, 90); para(2, 120); ln(x, q, 104, NAVY, 8); q += 17; para(3, 60); para(2, 100)
for w in (110, 124): d.add(C(x + 4, q + 2.5, 3, NAVY)); ln(x + 14, q, w - 4); q += 13
q += 9; ln(x, q, 84, NAVY, 8); q += 17; para(3, 110)
end(d, y + 352, "Left: no way in. Right: a headline, two subheadings and a list.")

d = D("before-the-tap", "Before the tap"); y = d.y
for name, l1, l2 in (("Page A", "Good morning everyone, happy", "new month! We thank God for\u2026"), ("Page B", "One habit changed my mornings", "this year. It takes ten minutes\u2026")):
    d.add(R(20, y, 360, 168, WHITE, 0, NAVY, 1.4)); d.text(36, y + 27, name, 14.5, 1, NAVY); d.text(36, y + 55, l1, 16.5, 0, INK, 330); d.text(36, y + 79, l2, 16.5, 0, INK, 270); d.text(366, y + 79, "more", 15, 1, ROYAL, 60, "end")
    d.add(P(f"M20 {y+94:g}H380", s=RED, sw=1.4) if 0 else R(21, y + 94, 358, 73, MIST))
    for i, w in enumerate((320, 300, 180)): d.add(R(36, y + 107 + i * 19, w, 6, "#c9d2dc"))
    y += 184
end(d, y + 4, "The grey part is what nobody has seen yet.")

d = D("forty-five-seconds", "Forty-five seconds"); y = d.y + 4; x = 20
for n, c, t in ((9, STEEL, WHITE), (20, NAVY, WHITE), (16, GOLD, NAVY)):
    b = n * 8; d.add(R(x, y, b, 54, c, 0, NAVY, 1.2)); d.text(x + b / 2, y + 33, str(n), 17, 1, NAVY if c != NAVY else WHITE, 60, "middle"); x += b
for s in (0, 9, 29, 45): d.text(20 + s * 8, y + 73, f"{s}s", 13, 0, MUTED, 40, "middle" if 0 < s < 45 else ("start" if s == 0 else "end"))
y += 104
for c, a, b in ((STEEL, "The scene: 16 words", "Football, singing, and an exam in four days."), (NAVY, "The thing to do: 37 words", "Pencil up. Read. Close the book. Write. Open it."), (GOLD, "Why, and what now: 33 words", "Point to the gap on the page. Ask for one try.")):
    d.add(R(20, y - 12, 14, 14, c, 0, NAVY, 1)); d.text(44, y, a, 15, 1, NAVY, 330); d.text(44, y + 20, b, 14, 0, INK, 336); y += 50
end(d, y - 4)

d = D("two-flyers", "Two flyers, one event"); y = d.y; W = 174
d.add(R(18, y, W, 262, CREAM, 0, NAVY, 1.6)); q = y + 15; X = 18 + W / 2
for s, z, b, c in (("MOTTO: ONWARD EVER", 8.5, 0, INK), ("GRAND MEGA YOUTH", 13, 1, RED), ("REVIVAL NIGHT 2026", 13, 1, RED), ("Theme: \u201cArise, Shine and Possess\u201d", 9, 1, ROYAL), ("(Isaiah 60:1; Obadiah 1:17)", 8, 0, INK), ("Chief Host \u00b7 Host \u00b7 Father of the Day", 8.5, 0, INK), ("Mother of the Day \u00b7 Special Guests", 8.5, 0, INK), ("Date: Fri 14 Aug. Time: 6pm prompt", 7.5, 0, INK), ("Venue: Grace Chapel, Wetheral Rd", 7.5, 0, INK), ("Dress code: white and a touch of blue", 8, 0, INK), ("Music \u00b7 Drama \u00b7 Quiz \u00b7 Refreshments", 9, 1, OCHRE), ("Come early! Come one! Come all!", 10, 1, RED), ("Sponsors: five names, very small,", 7.5, 0, INK), ("and three telephone numbers", 7.5, 0, INK), ("Planning Committee \u00b7 Publicity Unit", 8, 0, INK)): d.text(X, q + 4, s, z, b, c, 400, "middle"); q += 17
d.add(R(208, y, W, 262, WHITE, 0, NAVY, 1.6)); d.add(R(208, y, W, 88, NAVY)); X = 208 + W / 2
for q, s, z, b, c in ((36, "Youth Revival", 19, 1, WHITE), (62, "Night", 19, 1, WHITE), (122, "Friday 14 August", 17, 1, NAVY), (147, "6pm", 17, 1, NAVY), (182, "Grace Chapel", 15, 0, INK), (202, "12 Wetheral Road, Owerri", 12.6, 0, INK), (236, "Free. Ring 0803 000 0000", 12.6, 0, INK)): d.text(X, y + q, s, z, b, c, 300, "middle")
end(d, y + 284, "Both have the date. Only one of them tells you.")

d = D("when-a-comment-arrives", "When a comment arrives"); y = d.y + 2
for s, a, c in (("Could somebody be in danger?", "Tell the right person now, in private", RED), ("Is it abuse, or a scam?", "Hide it. Do not argue", NAVY), ("Is it private?", "Thank them, and move to a private message", NAVY)):
    d.add(R(20, y, 190, 52, MIST, 0, NAVY, 1.4)); d.text(115, y + (22 if width(s, 14.5, 1) > 172 else 32), s, 14.5, 1, NAVY, 174, "middle")
    d.arrow(f"M210 {y+26:g}H246"); d.text(228, y + 18, "yes", 13, 1, ROYAL, 40, "middle"); d.text(254, y + 13, a, 14, 1 if c == RED else 0, c if c == RED else INK, 130)
    d.arrow(f"M115 {y+52:g}V{y+84:g}"); d.text(124, y + 74, "no", 13, 1, ROYAL, 40); y += 88
d.add(R(20, y, 360, 48, GOLD, 0, NAVY, 1.4)); d.text(200, y + 30, "Answer it, kindly and to the point", 16, 1, NAVY, 340, "middle"); d.save(y + 48)

d = D("the-crop-that-lies", "The crop that lies"); y = d.y + 8
for i in range(120):
    c, r = i % 12, i // 12; on = r < 4 and 3 <= c < 9; x, q = 24 + c * 29.6, y + 8 + r * 25; d.add(R(x, q, 22, 17, NAVY if on else WHITE, 0, NAVY if on else "#aab4c0", 1.1))
d.add(R(24 + 3 * 29.6 - 6, y + 1, 6 * 29.6 + 5, 4 * 25 + 5, "none", 0, RED, 3)); y += 8 + 250
end(d, key(d, y + 18, (NAVY, "Somebody is sitting here: 24"), (WHITE, "Empty: 96")) - 2, "The red frame is the photograph. The caption said: \u201cThe hall was packed!\u201d")

d = D("liked-or-kept", "Liked, or kept?"); y = d.y
for s, a, b in (("The choir, photographed", 212, 3), ("Three questions for your children", 64, 71), ("\u201cCome on Sunday\u201d", 40, 1), ("A budget for one salary", 58, 96)):
    y = d.text(20, y + 6, s, 14.5, 1, NAVY, 360) - 8
    for v, c in ((a, STEEL), (b, GOLD)): w = max(v / 212 * 300, 2); d.add(R(20, y, w, 18, c, 0, NAVY, 1)); d.text(28 + w, y + 14, str(v), 14, 1, NAVY, 60); y += 20
    y += 20
end(d, key(d, y + 4, (STEEL, "Likes"), (GOLD, "Saves")) - 14)
