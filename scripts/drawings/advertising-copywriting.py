"""Lesson pictures for Advertising Copywriting. Run: python3 scripts/drawings/advertising-copywriting.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("advertising-copywriting")
GREY, RULE, STEEL, PALE = "#8a95a3", "#d3dae2", "#b9c8d8", "#f3ead0"


def axes(d, y, b, up="", x0=48, x1=376):
    d.add(P(f"M{x0} {y:g}V{b:g}H{x1}", s=NAVY, sw=1.4))
    if up: d.text(x0, y - 6, up, 12.5, 0, MUTED, 300)


# 1.1
d = D("spikes-and-slope", "What happens to sales over time?"); y = d.y + 8; b = y + 190; axes(d, y, b, "Sales")
g = lambda x: b - 34 - (x - 48) ** 1.75 * .0038
d.add(P("M" + "L".join(f"{x} {g(x):.1f}" for x in range(48, 372, 12)), s=ROYAL, sw=3.4))
p = f"M48 {b-34}"
for x in (88, 160, 232, 304): p += f"H{x}L{x+12} {b-104}L{x+30} {b-34}"
d.add(P(p + "H370", s=GOLD, sw=3)); d.text(100, b - 114, "Weekend offers", 13.5, 1, "#7a5a10", 130, "middle"); d.text(368, y + 44, "Brand advertising", 13.5, 1, ROYAL, 140, "end")
for x, s in ((48, "Start"), (206, "Year 1"), (370, "Year 2")): d.text(x, b + 19, s, 12.5, 0, INK, 70, {48: "start", 206: "middle", 370: "end"}[x])
y = d.text(20, b + 48, "Most brands need both: offers for this week, and memory for next year.", 14, 0, INK, 360); d.save(y - 8)

# 1.2
d = D("keep-going", "Thirty ideas, in the order they came"); y = d.y
fresh = {12, 17, 19, 22, 23, 26, 29}
for i in range(30):
    x, yy = 38 + (i % 10) * 36, y + 20 + (i // 10) * 44; f = i + 1 in fresh; d.add(C(x, yy, 14, GOLD if f else "#e1e6ec", NAVY if f else "#aab4bf")); d.text(x, yy + 5, str(i + 1), 12.5, 1 if f else 0, NAVY if f else MUTED, 30, "middle")
y += 146; d.add(C(28, y, 7, "#e1e6ec", "#aab4bf") + C(28, y + 24, 7, GOLD, NAVY)); d.text(44, y + 5, "A rival could run it tomorrow", 14, 0, INK, 320); d.text(44, y + 29, "Only this brand could run it", 14, 0, INK, 320)
y = d.text(20, y + 60, "Nothing in the first row was worth keeping. Most people stop at ten.", 14, 0, INK, 360); d.save(y - 8)

# 1.3
d = D("half-the-work-each", "Does the headline add anything?"); y = d.y
for x, h, s, full in ((20, "Delicious jollof rice", "Says what we see", 1), (206, "The review.", "Finishes the thought", 0)):
    d.rect(x, y, 174, 206, WHITE, NAVY, 0, 1.4); d.add(R(x + 1, y + 1, 172, 136, "#e9e4d8")); cx, cy = x + 82, y + 70
    d.add(C(cx, cy, 46, WHITE, NAVY) + C(cx, cy, 33, WHITE, STEEL))
    if full: d.add(P(f"M{cx-30} {cy+8}C{cx-34} {cy-26} {cx+30} {cy-34} {cx+31} {cy+6}C{cx+22} {cy+28} {cx-22} {cy+28} {cx-30} {cy+8}z", "#b5542a") + "".join(P(f"M{cx-20+(i*13)%42} {cy-14+(i*7)%30}l5 2", s="#e9b27a", sw=2) for i in range(12)))
    else: d.add("".join(P(f"M{cx-8+i*7} {cy+10-(i%2)*5}l4 2", s="#b5542a", sw=2) for i in range(4)))
    d.add(P(f"M{x+146} {y+30}v84M{x+141} {y+30}v18q0 6 5 6q5 0 5 -6v-18", s=NAVY, sw=2)); d.text(x + 87, y + 168, h, 14.5, 1, NAVY, 164, "middle"); d.add(R(x + 72, y + 184, 30, 8, NAVY)); d.text(x + 87, y + 228, s, 14, 0, RED if full else ROYAL, 170, "middle")
y = d.text(20, y + 258, "One tells us twice. The other lets us work it out.", 14, 0, INK, 360); d.save(y - 8)

# 2.1
d = D("path-of-the-eye", "In what order do we read it?"); y = d.y
d.rect(20, y, 216, 300, WHITE, NAVY, 0, 1.4); d.add(R(21, y + 1, 214, 134, "#dfe5ec")); bust(d, 104, y + 135, ROYAL, 20)
d.add(P(f"M168 {y+128:g}h40M188 {y+128:g}v-10M172 {y+118:g}q26 2 30 -30M182 {y+86:g}l14 -20l12 8l-14 20z", s=NAVY, sw=4)); d.text(32, y + 160, "She asked why. We showed her.", 15, 1, NAVY, 196)
d.add("".join(R(32, y + 194 + i * 10, 192 if i % 4 != 3 else 120, 3, "#c3ccd6") for i in range(6))); d.text(32, y + 280, "Brightfield College", 13.5, 1, ROYAL, 190)
d.add(P(f"M150 {y+44:g}C212 {y+70:g} 214 {y+120:g} 212 {y+150:g}C216 {y+190:g} 226 {y+230:g} 200 {y+262:g}", s=GOLD, sw=2.6).replace("/>", ' stroke-dasharray="6 5"/>') + P(f"M196 {y+262:g}C160 {y+262:g} 146 {y+244:g} 140 {y+232:g}", s=GREY, sw=2).replace("/>", ' stroke-dasharray="3 5"/>'))
for n, x, yy in ((1, 150, y + 40), (2, 214, y + 158), (3, 204, y + 266), (4, 138, y + 222)): d.dot(x, yy, n)
yy = y + 34
for n, h, s in ((1, "Picture", "Everyone"), (2, "Headline", "Most"), (3, "Sign-off", "Many"), (4, "Body copy", "A few")): d.dot(264, yy, n); d.text(284, yy - 3, h, 14, 1, NAVY, 96); d.text(284, yy + 15, s, 13, 0, INK, 96); yy += 62
y = d.text(20, y + 328, "The order follows Ogilvy\u2019s advice. Write for the few, but design for the many.", 14, 0, INK, 360); d.save(y - 8)

# 2.2
d = D("three-seconds", "How much can a driver read?"); y = d.y
for w, words, ok in ((4, "Home is 10 minutes away.", 1), (19, "Visit our website or call 0803 000 0000 today for flexible payment plans on affordable luxury homes in Lagos.", 0)):
    d.rect(20, y, 360, 58, NAVY if ok else WHITE, NAVY, 0, 1.4); ls = d.lines(words, 17 if ok else 12.5, 1, 340); d.text(200, y + (36 if ok else 25), words, 17 if ok else 12.5, 1, WHITE if ok else NAVY, 340, "middle"); yy = y + 88
    end = 20 + (110 if ok else 420); d.add(R(20, yy - 9, 360, 18, "#c9d0d8")); hline(d, 24, yy, 380, WHITE, 1.6, "9 8")
    d.add(R(20, yy - 9, min(end, 380) - 20, 18, ROYAL if ok else RED)); d.text(28, yy + 28, "Read in about 1 second" if ok else "Needs about 5 seconds. The car has passed.", 13.5, 1, ROYAL if ok else RED, 340); y = yy + 50
x = 20
for i in range(4): d.add(P(f"M{20+i*110} {y+4:g}v8", s=NAVY, sw=1.4) if 20 + i * 110 < 381 else ""); 
hline(d, 20, y + 8, 350); 
for i, s in enumerate(("0", "1 second", "2 seconds", "3 seconds")): d.text(20 + i * 110, y + 28, s, 12.5, 0, INK, 80, "start" if i == 0 else "middle")
y = d.text(20, y + 58, "At 80 km/h a car covers 22 metres a second. Reading speed here is about four words a second.", 14, 0, INK, 360); d.save(y - 8)

# 2.3
d = D("testing-taglines", "Five lines, four questions"); y = d.y; X = (212, 262, 312, 362)
for x, s in zip(X, ("Only ours?", "True?", "Sticks?", "Short?")): d.text(x, y + 4, s, 12.5, 1, NAVY, 48, "middle")
y += 34; hline(d, 20, y - 6, 384)
for s, v in (("Your weekend, back.", (1, 1, 1, 1)), ("Clean clothes. Free Saturdays.", (1, 1, 1, 1)), ("We wash. You rest.", (1, 1, 1, 1)), ("Quality cleaning services", (0, 1, 0, 1)), ("Wash and go", (0, 1, 1, 1))):
    z = d.text(20, y + 18, s, 14, 1 if s.startswith("We") else 0, NAVY if s.startswith("We") else INK, 164); m = (y + 18 + z) / 2 - 14
    for x, k in zip(X, v): d.add(C(x, m, 9, NAVY if k else WHITE, NAVY))
    y = z + 2; hline(d, 20, y - 6, 384, RULE, 1)
y = d.text(20, y + 22, "Three lines pass. \u201cWe wash. You rest.\u201d wins because it can carry more adverts: rest where?", 14, 0, INK, 360); d.save(y - 8)

# 3.1
d = D("thirty-seconds-of-radio", "\u201cStuck\u201d, second by second"); y = d.y + 4; k = 12; X = lambda t: 20 + t * k
segs = ((0, 3, STEEL, "Traffic, horns"), (3, 7, ROYAL, "Man: \u201cTwo hours on this bridge.\u201d"), (7, 8, STEEL, "Ping"), (8, 12, GOLD, "Woman: \u201cFood is getting cold.\u201d"), (12, 14, ROYAL, "Man: \u201cStill on Third Mainland.\u201d"), (14, 30, NAVY, "Announcer: the answer and the offer"))
for i, (a, c, f, s) in enumerate(segs): d.add(R(X(a), y, (c - a) * k, 40, f, 0, WHITE, 1)); 
for t in (17, 25, 28): d.add(P(f"M{X(t)} {y+4:g}V{y+36:g}", s=YEL, sw=3))
for t in (0, 5, 10, 15, 20, 25, 30): d.add(P(f"M{X(t)} {y+40:g}v5", s=NAVY, sw=1.2)); d.text(X(t), y + 60, str(t), 12.5, 0, INK, 30, "middle" if t else "start")
d.text(380, y + 78, "seconds", 12.5, 0, MUTED, 60, "end"); y += 98
for (a, c, f, s) in segs: d.add(R(20, y - 11, 14, 14, f)); d.text(44, y + 1, f"{a}\u2013{c}", 13, 1, NAVY, 50); d.text(92, y + 1, s, 14, 0, INK, 290); y += 27
d.add(P(f"M27 {y-12:g}v16", s=GOLD, sw=3)); d.text(44, y + 1, "The brand is named", 14, 1, "#7a5a10", 300)
d.save(y + 6)

# 3.2
d = D("two-clocks", "Two films, two clocks"); y = d.y
def film(h, tot, segs, y):
    d.text(20, y + 6, h, 14.5, 1, NAVY, 360); y += 18
    for a, c, f, s, t in segs: d.add(R(20 + a * 12, y, (c - a) * 12, 36, f, 0, WHITE, 1)); 
    for t in range(0, tot + 1, 5): d.text(20 + t * 12, y + 53, str(t), 12.5, 0, INK, 30, "start" if t == 0 else "middle")
    y += 78
    for a, c, f, s, t in segs: d.add(R(20, y - 11, 14, 14, f)); d.text(44, y + 1, s, 14, 0, INK, 330); y += 25
    return y + 14
y = film("Television, 30 seconds", 30, ((0, 9, STEEL, "The morning race: we meet the family", 1), (9, 20, "#54728c", "The trouble grows", 1), (20, 26, ROYAL, "The product settles it", 1), (26, 30, NAVY, "Name, line, silence", 1)), y)
y = film("Social, 20 seconds", 20, ((0, 2, GOLD, "\u201cDropped it this morning?\u201d", 1), (2, 6, ROYAL, "The technician and his answer", 1), (6, 14, "#54728c", "The repair, in 45 minutes", 1), (14, 20, NAVY, "Shop, place, tap to chat", 1)), y)
d.save(y - 24)

# 3.3
d = D("who-does-what", "Which channel does which job?"); y = d.y; X = (182, 238, 294, 350)
for x, s in zip(X, ("Be noticed", "Be liked", "Be found", "Be chosen")): d.text(x, y + 4, s, 12.5, 1, NAVY, 54, "middle")
y += 32; hline(d, 20, y - 6, 380)
for s, v in (("TV and video", (2, 2, 0, 0)), ("Outdoor", (2, 1, 0, 0)), ("Radio", (2, 1, 0, 1)), ("Print", (1, 1, 0, 2)), ("Social", (1, 2, 0, 1)), ("Search", (0, 0, 2, 1)), ("Email, WhatsApp", (0, 1, 0, 2)), ("In the shop", (0, 0, 1, 2))):
    d.text(20, y + 16, s, 14, 0, INK, 132)
    for x, k in zip(X, v): d.add(R(x - 21, y + 1, 42, 21, (WHITE, STEEL, NAVY)[k], 0, RULE, 1))
    y += 28
y += 8; d.add(R(20, y, 14, 14, NAVY) + R(130, y, 14, 14, STEEL)); d.text(41, y + 12, "Main job", 13.5, 0, INK, 80); d.text(151, y + 12, "Second job", 13.5, 0, INK, 100)
y = d.text(20, y + 42, "A plan with only the first two columns is admired and not bought.", 14, 0, INK, 360); d.save(y - 8)

# 4.1
d = D("above-the-cut", "What shows before a tap?"); y = d.y
d.rect(20, y, 206, 330, WHITE, NAVY, 0, 1.4); d.add(C(40, y + 22, 11, STEEL, NAVY) + R(58, y + 13, 84, 6, NAVY) + R(58, y + 24, 50, 5, "#c3ccd6"))
z = d.text(32, y + 58, "The ugu was in the ground at 5 this morning.", 14, 1, NAVY, 184); d.text(32, z, "It could be in your pot by\u2026", 13.5, 0, INK, 184); d.text(216, z + 19, "See more", 13, 1, ROYAL, 80, "end")
cut = z + 28; hline(d, 20, cut, 240, RED, 1.8, "6 4"); d.add("".join(R(32, cut + 12 + i * 9, 180 if i < 2 else 90, 3.4, "#dadfe5") for i in range(3)))
t = cut + 44; d.add(R(21, t, 204, 116, "#dbe3d8") + "".join(P(f"M{60+i*28} {t+104:g}C{40+i*28} {t+70:g} {62+i*28} {t+36:g} {66+i*28} {t+24:g}C{78+i*28} {t+42:g} {84+i*28} {t+76:g} {60+i*28} {t+104:g}z", "#4c6b52", NAVY, 1) for i in range(4)))
d.text(32, t + 138, "Picked today, in Ibadan by 4", 12.5, 1, NAVY, 112); d.rect(150, t + 124, 66, 26, ROYAL, ROYAL); d.text(183, t + 142, "Order", 13, 1, WHITE, 60, "middle")
for yy, h, s in ((y + 60, "First line", "Must win the tap"), (cut, "The cut", "Hidden below here"), (t + 50, "Picture", "Stops the thumb"), (t + 140, "Headline, button", "What to do")): d.add(P(f"M{226 if yy != cut else 240} {yy-4:g}H254", s=NAVY, sw=1.2)); d.text(260, yy, h, 13.5, 1, RED if yy == cut else NAVY, 124); d.text(260, yy + 18, s, 13, 0, INK, 122)
d.save(max(y + 330, t + 162) + 2)

# 4.2
d = D("shuffled-headlines", "The same lines, shuffled three times"); y = d.y
A, B = "Free placement test this Saturday.", "Experienced teachers and a weekly report."
for hs, ds, bad in ((("WAEC Tutorials in Surulere", "Weekly Mock Exams, Marked"), A, 0), (("Small Classes of 15 Students", "Evening and Weekend Classes"), B, 0), (("And That Is Not All", "WAEC Tutorials in Surulere"), A, 1)):
    d.rect(20, y, 360, 98, "#fbf3f3" if bad else WHITE, RED if bad else NAVY, 0, 1.3); d.text(32, y + 20, "Ad \u00b7 brightstart.example", 12.5, 0, MUTED, 330)
    z = d.text(32, y + 41, hs[0] + " | " + hs[1], 14, 1, RED if bad else ROYAL, 336); d.text(32, z + 1, ds, 13.5, 0, INK, 336); y += 108
y = d.text(20, y + 16, "Each headline holds 30 characters at most, and each must be able to come first.", 14, 0, INK, 360); d.save(y - 8)

# 4.3
d = D("the-real-problem", "\u201cAdd everything!\u201d What did he fear?"); y = d.y
d.text(20, y + 6, "What he asked for", 14, 1, RED, 300); d.rect(20, y + 16, 360, 116, WHITE, NAVY, 0, 1.4)
d.add("".join(R(30 + i * 44, y + 26, 38, 32, ("#dfe5ec", STEEL, "#9db1c6")[i % 3], 0, NAVY, .8) for i in range(5))); d.text(258, y + 38, "Curious minds welcome", 12, 1, NAVY, 114)
d.text(30, y + 78, "Plot 14, off Third Avenue, Gwarinpa, Abuja", 11.5, 0, INK, 330); d.text(30, y + 96, "0803 000 0000 \u00b7 0805 000 0000", 11.5, 0, INK, 330); d.text(30, y + 114, "www.brightfieldcollegeabuja.example", 11.5, 0, INK, 330); d.text(368, y + 116, "Brightfield", 11.5, 1, ROYAL, 90, "end")
y += 160; d.text(20, y + 6, "What he needed", 14, 1, ROYAL, 300); d.rect(20, y + 16, 360, 116, NAVY, NAVY, 0, 1.4); d.text(200, y + 68, "Ask a Brightfield child why.", 21, 1, WHITE, 340, "middle"); d.text(200, y + 100, "Brightfield College, next left", 14.5, 1, YEL, 340, "middle")
y = d.text(20, y + 162, "He feared that nobody would know whose board it was. Now the name is the headline.", 14, 0, INK, 360); d.save(y - 8)
