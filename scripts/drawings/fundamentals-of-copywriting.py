"""Lesson pictures for Fundamentals of Copywriting. Run: python3 scripts/drawings/fundamentals-of-copywriting.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("fundamentals-of-copywriting")
GREY = "#8a95a3"

# 1.1 where copy lives
d = D("where-copy-lives", "One bakery, four places, four lengths"); y = d.y
for t, h, w, big, small, note in (("Billboard", 74, 200, "Still soft on day four", "", "Read in about two seconds"), ("Shop sign", 58, 150, "Fresh at 6am", "Open till 10pm", "Read while walking past"), ("Bus panel", 46, 250, "Order bread by phone", "", "Read while it moves away"), ("Phone screen", 150, 126, "Bread that lasts", "Baked daily. No preservatives. Delivered by 7am. Pay when it comes.", "Read for a minute or more")):
    d.rect(20, y, w, h, NAVY if t == "Billboard" else WHITE, NAVY, 0, 1.4); c = WHITE if t == "Billboard" else NAVY
    z = d.text(32, y + (h / 2 + 5 if not small else 24), big, 14 if w > 130 else 13, 1, c, w - 22)
    if small: d.text(32, z + 1, small, 12.5, 0, INK, w - 20)
    tx = 20 + w + 14 if w < 230 else 20; ty = y + 20 if w < 230 else y + h + 18
    if w < 230: q = d.text(tx, ty, t, 14, 1, ROYAL, 372 - tx); d.text(tx, q + 1, note, 13.5, 0, INK, 376 - tx)
    else: d.text(tx, ty, t + ": " + note.lower(), 13.5, 0, INK, 360); h += 20
    y += h + 20
y = d.text(20, y + 8, "The less time a reader has, the fewer words you get.", 14, 0, INK, 360); d.save(y - 8)

# 1.1 two flyers
d = D("two-flyers", "Same class, same price. Which one would you answer?"); y = d.y
d.text(105, y + 6, "Flyer A", 15, 1, MUTED, 160, "middle"); d.text(295, y + 6, "Flyer B", 15, 1, ROYAL, 160, "middle"); y += 18
d.add(R(20, y, 170, 286, "#f4f4f2", 6, "#b9bfc7") + R(210, y, 170, 286, NAVY, 6))
z = d.text(105, y + 60, "XYZ Tech Hub presents", 14, 0, INK, 140, "middle"); z = d.text(105, z + 12, "CODING BOOTCAMP 2026", 17, 1, INK, 144, "middle"); z = d.text(105, z + 22, "Venue: Ring Road", 14, 0, INK, 150, "middle"); d.text(105, z + 4, "Fee: \u20a645,000", 14, 0, INK, 150, "middle")
d.add(R(251, y + 18, 88, 56, WHITE, 5) + R(257, y + 24, 76, 44, "#cfe3f2", 2) + R(263, y + 30, 40, 6, ROYAL, 3) + R(263, y + 41, 62, 4, "#7f97b3", 2) + R(263, y + 49, 50, 4, "#7f97b3", 2) + R(263, y + 57, 24, 7, GOLD, 3) + P(f"M243 {y+76:g}H347L355 {y+84:g}H235z", "#c9d5e4"))
z = d.text(295, y + 108, "Build your first website in one weekend", 16, 1, WHITE, 150, "middle"); z = d.text(295, z + 2, "No experience needed. Laptop provided.", 13, 0, "#d8b55f", 150, "middle"); z = d.text(295, z + 2, "Sat\u2013Sun, Ring Road. \u20a645,000. 20 seats.", 13, 0, WHITE, 150, "middle")
d.add(R(224, y + 242, 142, 30, "#1f6b45", 8)); d.text(295, y + 262, "Reserve my seat", 13, 1, WHITE, 136, "middle")
y = d.text(20, y + 312, "A announces the event. B shows the reader what changes for them and what to do next.", 14, 0, INK, 360); d.save(y - 8)

# 1.3 iceberg
d = D("copy-iceberg", "What readers see is the tip of the work"); y = d.y
d.add(R(20, y, 360, 92, SKY, 0) + R(20, y + 84, 360, 262, WATER, 0) + R(20, y + 200, 360, 146, DEEP, 0) + P(f"M200 {y+14:g}L238 {y+58:g}L258 {y+84:g}H138L160 {y+48:g}z", WHITE, "#b7cde0", 1.5) + P(f"M138 {y+84:g}H258L330 {y+150:g}L306 {y+240:g}L226 {y+328:g}L170 {y+322:g}L92 {y+246:g}L70 {y+150:g}z", "#eef6fc", "#b7cde0", 1.5) + P(f"M20 {y+84:g}q15 -7 30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0", s=WHITE, sw=3))
d.text(199, y + 72, "The copy", 15, 1, NAVY, 100, "middle")
for k, (s, sz) in enumerate((("A clear brief", 15), ("Talking to real customers", 15), ("Product facts and proof", 15), ("20 rejected headlines", 15), ("Careful editing", 15))): d.text(200, y + 130 + k * 38, s, sz, 1, NAVY if k % 2 == 0 else ROYAL, 220, "middle")
y = d.text(20, y + 372, "If the copy will not come, the missing part is usually below the water.", 14, 0, INK, 360); d.save(y - 8)

# 2.1 a day
d = D("readers-day", "When could your message reach Chiamaka?"); y = d.y
d.add(P(f"M56 {y+18:g}V{y+330:g}", s=LINE, sw=5)); ev = (("6:30am", "Leaves home in a hurry", 0), ("12:30pm", "Quick lunch at her desk", 0), ("6:15pm", "In traffic, scrolling her phone", 1), ("7:10pm", "Home, tired. What is for dinner?", 0))
for k, (h, s, on) in enumerate(ev):
    c = y + 42 + k * 82; d.add(C(56, c, 30, CREAM if on else MIST, GOLD if on else LINE))
    if k == 0: d.add(P(f"M40 {c+2:g}L56 {c-14:g}L72 {c+2:g}", s=NAVY, sw=3) + R(45, c + 1, 22, 15, ROYAL, 1) + R(53, c + 6, 7, 10, WHITE))
    if k == 1: d.add(C(56, c, 15, WHITE, NAVY) + C(56, c, 9, GOLD) + P(f"M35 {c-10:g}V{c+12:g}M77 {c-10:g}V{c+12:g}", s=NAVY, sw=2.5))
    if k == 2: d.add(R(45, c - 19, 22, 38, NAVY, 4) + R(48, c - 14, 16, 26, "#cfe3f2", 1) + R(50, c - 10, 12, 8, GOLD, 1) + P(f"M50 {c+3:g}h12M50 {c+8:g}h8", s=ROYAL, sw=2))
    if k == 3: d.add(P(f"M42 {c-4:g}h28v9a9 9 0 0 1 -9 9h-10a9 9 0 0 1 -9 -9z", NAVY) + P(f"M36 {c-2:g}h6M70 {c-2:g}h6M50 {c-11:g}q-4 -5 0 -10M60 {c-11:g}q-4 -5 0 -10", s=NAVY, sw=2.5))
    d.text(104, c - 5, h, 15, 1, NAVY, 270); d.text(104, c + 15, s, 14, 0, INK, 270)
    if on: d.text(104, c + 34, "Best moment: she has time and a need", 13.5, 1, "#8a6a1c", 276)
y = d.text(20, y + 354, "A profile tells you who she is, and also when, where and how she reads.", 14, 0, INK, 360); d.save(y - 8)

# 2.2 feature and benefit
d = D("feature-to-benefit", "Sell what the feature makes possible"); y = d.y
d.text(20, y + 6, "Feature", 15, 1, MUTED, 120); d.text(174, y + 6, "Benefit", 15, 1, ROYAL, 200); y += 16
d.add(R(20, y, 110, 190, MIST, 0) + R(48, y + 52, 54, 84, WHITE, 8, NAVY, 3) + R(66, y + 44, 18, 9, NAVY, 2) + "".join(R(54, y + 116 - i * 19, 42, 14, "#1f6b45", 3) for i in range(4))); d.text(75, y + 164, "5,000mAh", 15, 1, NAVY, 100, "middle")
d.arrow(f"M134 {y+95:g}H166")
d.add(R(172, y, 208, 190, "#16294a", 0) + C(344, y + 34, 15, "#f5e6b8") + C(338, y + 30, 13, "#16294a") + "".join(C(a, y + b, 1.6, WHITE) for a, b in ((196, 24), (226, 46), (262, 20), (300, 52), (210, 70), (322, 84))) + R(172, y + 156, 208, 34, "#0c1930", 0) + R(196, y + 92, 46, 66, "#24406b") + R(204, y + 102, 10, 12, "#0c1930") + R(224, y + 102, 10, 12, "#0c1930") + R(330, y + 80, 36, 78, "#24406b"))
person(d, 284, y + 168, GOLD, 1.2); d.add(R(300, y + 118, 13, 22, "#cfe3f2", 2, WHITE) + P(f"M318 {y+116:g}q6 10 0 20M326 {y+111:g}q9 15 0 30", s="#d8b55f", sw=2.5))
y = d.text(20, y + 218, "\u201cStill on at 11pm, when you need to call for a ride home.\u201d", 15, 1, NAVY, 360); y = d.text(20, y + 2, "Few people want a number. They want what the number does at the moment they need it.", 14, 0, INK, 360); d.save(y - 8)

# 2.3 stairs
d = D("awareness-stairs", "Start at the reader's step, not at yours"); y = d.y
st = ("Unaware", "Knows the problem", "Knows the answer", "Knows you", "Ready")
for k, s in enumerate(st):
    x = 20 + k * 72; h = 52 + k * 40; d.add(R(x, y + 292 - h, 72, h, [MIST, "#d3e0ec", "#a9c1d9", ROYAL, NAVY][k])); 
    d.text(x + 36, y + 292 - h + 22, s, 13, 1, NAVY if k < 3 else WHITE, 66, "middle"); person(d, x + 36, y + 292 - h, GOLD if k == 4 else ROYAL if k < 3 else "#5b86b0", .9, "up" if k == 4 else "down")
y = d.text(20, y + 318, "Your opening should help a reader climb one step. A price shouted at the bottom stair is only noise.", 14, 0, INK, 360); d.save(y - 8)

# 3.1 billboards
d = D("clear-beats-clever", "You have two seconds as the car goes past"); y = d.y
for (a, b, ok) in (("Bake Your Way", "to the Top", 0), ("Birthday cakes, on time", "in Abuja", 1)):
    d.add(R(20, y, 360, 142, SKY, 0) + R(20, y + 112, 360, 30, "#9aa5b1") + R(76, y + 70, 7, 44, "#6b7785") + R(212, y + 70, 7, 44, "#6b7785") + R(34, y + 12, 226, 62, NAVY, 4) + R(39, y + 17, 216, 52, WHITE, 2))
    d.text(147, y + 40, a, 16, 1, NAVY, 212, "middle"); d.text(147, y + 60, b, 16, 1, NAVY, 212, "middle")
    d.add(P(f"M282 {y+124:g}v-14l12 -4l10 -14h34l12 14l14 4v14z", ROYAL if ok else "#6b7785") + P(f"M308 {y+104:g}l7 -9h20l8 9z", "#dcebf7") + C(300, y + 126, 8, NAVY) + C(348, y + 126, 8, NAVY) + R(284, y + 34, 84, 40, WHITE, 12, LINE) + P(f"M318 {y+74:g}l5 10l8 -10z", WHITE)); d.text(326, y + 59, "I'll call them" if ok else "A school?", 12.5, 1, "#1f7a44" if ok else RED, 82, "middle"); y += 154
y = d.text(20, y + 14, "Clever makes readers work. Clear lets them decide.", 14, 0, INK, 360); d.save(y - 8)

# 3.2 test chart
d = D("headline-test-chart", "A small test can fool you"); y = d.y
y = d.text(20, y + 4, "Clicks on two headlines (made-up figures for practice)", 13.5, 0, MUTED, 360) + 6
for k, (n, a, b, note) in enumerate((("100 people each", 7, 10, "3 clicks apart. This could easily be chance."), ("2,000 people each", 140, 200, "Same rates, far more people. Now trust it."))):
    d.text(20, y + 12, n, 15, 1, NAVY, 360); y += 22
    for lab, v, c in (("A", a, "#9fb3cc"), ("B", b, ROYAL)):
        w = v / 200 * 290; d.text(20, y + 17, lab, 15, 1, NAVY, 20); d.add(R(42, y, w, 24, c, 3)); d.text(48 + w, y + 17, str(v), 14, 1, NAVY, 40); y += 30
    y = d.text(20, y + 14, note, 14, 0, INK, 360) + 12
d.save(y - 16)

# 3.3 slide
d = D("slippery-slide", "How many readers are still with you?"); y = d.y; b = y + 190; X = (56, 126, 196, 266, 336)
d.add(P(f"M48 {y:g}V{b:g}H372", s=NAVY, sw=1.4)); 
for v in (100, 50): d.text(42, b - v * 1.8 + 5, str(v), 12.5, 0, MUTED, 40, "end"); hline(d, 48, b - v * 1.8, 372, "#d3dae2", 1)
for vals, c in (((100, 92, 87, 83, 80), ROYAL), ((100, 58, 34, 21, 14), RED)):
    d.add(P("M" + "L".join(f"{x} {b-v*1.8:g}" for x, v in zip(X, vals)), s=c, sw=3) + "".join(C(x, b - v * 1.8, 4, WHITE, c) for x, v in zip(X, vals)))
for x, s in zip(X, ("Headline", "Line 1", "Line 2", "Line 3", "Button")): d.text(x, b + 19, s, 12.5, 0, INK, 70, "middle")
d.text(364, b - 80 * 1.8 + 24, "\u201cYou sold all day. So where is the money?\u201d", 13, 1, ROYAL, 180, "end"); d.text(58, b - 28, "\u201cWe are delighted to welcome you to our site.\u201d", 13, 1, RED, 170)
y = d.text(20, b + 48, "Each line has one job: to earn the next. (A sketch with invented figures.)", 14, 0, INK, 360); d.save(y - 8)

# 4.1 curve
d = D("pas-feeling-curve", "What PAS does to the reader's feeling"); y = d.y
b = y + 196; d.add(R(40, y, 104, 196, MIST) + R(144, y, 104, 196, CREAM) + R(248, y, 132, 196, "#e4f1e8") + P(f"M40 {y:g}V{b:g}H380", s=NAVY, sw=1.6) + P(f"M44 {y+146:g}C100 {y+140:g} 120 {y+120:g} 150 {y+92:g}S225 {y+30:g} 248 {y+30:g}S300 {y+120:g} 376 {y+168:g}", s=ROYAL, sw=4))
for x, s in ((92, "Problem"), (196, "Agitate"), (314, "Solution")): d.text(x, b + 20, s, 14.5, 1, NAVY, 120, "middle")
d.add(f'<g transform="rotate(-90 30 {y+100:g})">' + outline("Worry", 30, y + 100, 13, 0, MUTED, "middle")[0] + "</g>"); d.text(50, y + 172, "\u201cThat's me\u201d", 13, 0, INK, 90); d.text(150, y + 22, "\u201cIt costs me\u201d", 13, 0, INK, 96); d.text(292, y + 40, "\u201cThere is a way\u201d", 13, 0, INK, 84)
y = d.text(20, b + 48, "This is a sketch, not measured data. Raise only the worry that is already real, then answer it fully.", 14, 0, INK, 360); d.save(y - 8)

# 4.2 scales
d = D("doubt-scales", "Proof must outweigh doubt"); y = d.y
d.add(P(f"M200 {y+40:g}V{y+216:g}M150 {y+220:g}H250", s=NAVY, sw=7) + P(f"M80 {y+34:g}L320 {y+74:g}", s=NAVY, sw=6) + C(200, y + 54, 9, GOLD) + P(f"M80 {y+34:g}L40 {y+118:g}H120zM320 {y+74:g}L262 {y+176:g}H378z", s="#6b7785", sw=1.8) + P(f"M32 {y+118:g}H128q-8 22 -48 22t-48 -22zM254 {y+176:g}H386q-10 24 -66 24t-66 -24z", ROYAL))
d.add(R(48, y + 92, 64, 25, "#f3dcdc", 4)); d.text(80, y + 109, "\u201cScam?\u201d", 13.5, 1, RED, 62, "middle")
for k, s in enumerate(("True review", "Demo video", "Refund terms")): yy = y + 150 - k * 27; d.add(R(268, yy, 104, 24, CREAM, 4, GOLD)); d.text(320, yy + 17, s, 13.5, 1, NAVY, 100, "middle")
y = d.text(20, y + 250, "One adjective weighs almost nothing. Real, checkable evidence tips the scale.", 14, 0, INK, 360); d.save(y - 8)

# 4.3 buttons
d = D("two-endings", "The last step decides the sale"); y = d.y
for x, head, c in ((20, "Leaves them guessing", RED), (210, "Makes it easy", "#1f7a44")): d.text(x + 85, y + 6, head, 14.5, 1, c, 170, "middle"); phone(d, x, y + 16, 170, 264)
z = d.text(38, y + 58, "Photography course", 15, 1, NAVY, 136); z = d.text(38, z + 8, "Contact us for the price and more information.", 14, 0, INK, 136)
for k, s in enumerate(("Submit", "Follow us", "Learn more")): d.add(R(38, y + 164 + k * 32, 134, 26, "#d5dae1", 6)); d.text(105, y + 182 + k * 32, s, 13.5, 0, INK, 130, "middle")
z = d.text(228, y + 58, "Phone photography", 15, 1, NAVY, 140); z = d.text(228, z + 4, "8 lessons, 4 live reviews", 14, 0, INK, 136); z = d.text(228, z + 6, "\u20a630,000", 20, 1, ROYAL, 136); d.text(228, z - 2, "7-day refund", 14, 0, INK, 136)
d.add(R(228, y + 212, 134, 36, "#1f6b45", 8)); d.text(295, y + 235, "Reserve my seat", 14.5, 1, WHITE, 130, "middle")
y = d.text(20, y + 306, "One price, one promise, one button.", 14, 0, INK, 360); d.save(y - 8)

# 5.1 rhythm: word counts of the two passages printed in the lesson
d = D("sentence-rhythm", "Good copy has a beat: count the words"); y = d.y
A = [14, 13, 14, 13]; B = [3, 5, 22, 2, 9]
for head, v, c in (("Every sentence the same length", A, "#9fb3cc"), ("Short, short, long, short", B, ROYAL)):
    d.text(20, y + 8, head, 15, 1, NAVY, 360); y += 38
    for k, n in enumerate(v): h = n * 4.4; x = 34 + k * 66; d.add(R(x, y + 100 - h, 46, h, c, 3)); d.text(x + 23, y + 96 - h, str(n), 13.5, 1, NAVY, 40, "middle")
    d.add(P(f"M20 {y+100:g}H380", s=NAVY, sw=1.4)); d.text(20, y + 118, "Words in each sentence", 13, 0, MUTED, 300); y += 142
y = d.text(20, y + 4, "Both passages are in this lesson. Read them aloud and you will hear the difference.", 14, 0, INK, 360); d.save(y - 8)

# 5.2 cutting
d = D("cut-the-words", "Same message, 35 fewer words"); y = d.y
for head, n, c in (("Before: 48 words", 48, "#c98f8f"), ("After: 13 words", 13, ROYAL)):
    d.text(20, y + 8, head, 15, 1, NAVY, 360); y += 20
    for i in range(n): d.add(R(20 + i % 12 * 30, y + i // 12 * 19, 24, 13, c, 3))
    y += (n + 11) // 12 * 19 + 18
y = d.text(20, y + 4, "Each block is one word of the delivery notice in this lesson.", 14, 0, INK, 360); d.save(y - 8)

# 5.2 model page
d = D("sales-page-map", "How the finished page is built"); y = d.y
sec = (("Headline", 46, NAVY, WHITE, "Stops the right parent"), ("Problem", 50, MIST, NAVY, "Shows you understand"), ("What happens", 62, WHITE, NAVY, "Turns features into benefits"), ("Proof", 54, CREAM, NAVY, "Answers \u201cDoes it work?\u201d"), ("Offer and price", 58, WHITE, NAVY, "Hides nothing"), ("Questions", 52, MIST, NAVY, "Removes the last doubts"), ("Book a free visit", 40, "#1f6b45", WHITE, "Asks for one action"))
H = sum(s[1] for s in sec) + 6 * 6; phone(d, 20, y, 176, H + 36); yy = y + 18
for n, h, f, c, w in sec:
    d.add(R(32, yy, 152, h, f, 0, "#b9c3cf")); d.text(42, yy + 20, n, 14, 1, c, 136)
    if h > 48 and f != "#1f6b45": d.add(R(42, yy + 29, 118, 4, "#b9c8d8", 2) + (R(42, yy + 38, 88, 4, "#b9c8d8", 2) if h > 50 else ""))
    d.arrow(f"M226 {yy + h/2:g}H199"); ls = d.lines(w, 14, 0, 146); d.text(234, yy + h / 2 + 5 - (len(ls) - 1) * 9, w, 14, 0, INK, 146); yy += h + 6
d.save(y + H + 36)
