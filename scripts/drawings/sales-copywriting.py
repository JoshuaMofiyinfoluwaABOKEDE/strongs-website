"""Lesson pictures for Sales Copywriting. Run: python3 scripts/drawings/sales-copywriting.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("sales-copywriting")
GREY, RULE, STEEL, PALE = "#8a95a3", "#d3dae2", "#b9c8d8", "#f3ead0"


def axes(d, y, b, up="", x0=48, x1=376):
    d.add(P(f"M{x0} {y:g}V{b:g}H{x1}", s=NAVY, sw=1.4))
    if up: d.text(x0, y - 6, up, 12.5, 0, MUTED, 300)


def key(d, y, rows, w=320):
    for n, s in rows: d.dot(34, y, n); y = d.text(56, y + 5, s, 14, 0, INK, w) + 11
    return y - 16


# 1.1 annotated advert
d = D("six-steps-in-one-advert", "One advert, six steps"); y = d.y
parts = ((1, "Dry, ashy skin by noon?", "Qualify", "Calls the right person"), (2, "Harmattan does that.", "Connect", "\u201cShe knows my morning\u201d"), (3, "Whipped shea with coconut oil", "Present", "Here is the answer"), (4, "Unrefined shea from Kwara; 250ml lasts about six weeks", "Prove", "Facts that can be checked"), (5, "It sinks in fast instead of leaving you greasy", "Answer the doubt", "\u201cWill it be oily?\u201d"), (6, "Send SHEA on WhatsApp to order", "Close", "One small step"))
top = y; y += 24
for n, a, h, s in parts:
    z = d.text(32, y, a, 13.5, 0, INK, 160); hline(d, 32, z - 12, 192, GOLD, 2); d.dot(220, y - 4, n); q = d.text(240, y, h, 14, 1, NAVY, 140); q = d.text(240, q - 1, s, 13, 0, MUTED, 140); y = max(z, q) + 9
d.e.insert(1, R(20, top, 184, y - top - 8, "#fbfaf6", 0, NAVY, 1.3)); d.save(y - 6)

# 1.2 forces
d = D("four-forces", "What moves a buyer, and what holds her"); y = d.y; m = 200
def force(yy, w, right, h, s, c):
    x = m - w if right else m
    if right: d.add(P(f"M{m-w:g} {yy:g}H{m-14}V{yy-7:g}L{m-1} {yy+17:g}L{m-14} {yy+41:g}V{yy+34:g}H{m-w:g}z", c))
    else: d.add(P(f"M{m+w:g} {yy:g}H{m+14}V{yy-7:g}L{m+1} {yy+17:g}L{m+14} {yy+41:g}V{yy+34:g}H{m+w:g}z", c))
    d.text(m - 20 if right else m + 20, yy + 22, h, 14, 1, WHITE, w, "end" if right else "start"); d.text(20 if right else 380, yy + 58, s, 13, 0, INK, 170, "start" if right else "end")
d.text(20, y + 8, "Towards the kit", 14, 1, ROYAL, 170); d.text(380, y + 8, "Back to the old way", 14, 1, RED, 170, "end"); y += 30
force(y, 176, 1, "Push", "\u201cFuel eats my profit.\u201d", ROYAL); force(y, 158, 0, "Anxiety", "\u201cWill he disappear?\u201d", RED); y += 86
force(y, 150, 1, "Pull", "\u201cLights on all day.\u201d", ROYAL); force(y, 112, 0, "Habit", "\u201cI know my generator.\u201d", RED); y += 78
d.e.insert(1, P(f"M200 {d.y+18:g}V{y-14:g}", s=NAVY, sw=1.6).replace("/>", ' stroke-dasharray="4 4"/>'))
y = d.text(20, y + 14, "Most adverts only lengthen \u201cPull\u201d. Often it is quicker to shorten \u201cAnxiety\u201d.", 14, 0, INK, 360); d.save(y - 8)

# 1.3 length map
d = D("how-much-to-say", "How much must the page say?"); y = d.y + 6; b = y + 230; axes(d, y, b, "Higher price")
d.add(R(49, y + 115, 163, 115, MIST) + R(212, y, 164, 115, PALE)); axes(d, y, b)
for x, yy, h, s, r in ((92, b - 34, "Sachet water", "3 words", 4), (150, y + 66, "A phone you know", "A paragraph", 8), (268, b - 42, "A new notebook app", "Half a page", 9), (290, y + 58, "Solar, first time", "Several pages", 20)):
    d.add(C(x, yy, r, NAVY)); d.text(x, yy - r - 8, h, 13, 1, NAVY, 150, "middle"); d.text(x, yy + r + 16, s, 13, 0, INK, 120, "middle")
d.text(376, b + 20, "Less familiar to the buyer \u2192", 12.5, 0, MUTED, 220, "end")
y = d.text(20, b + 48, "Bigger dots need more copy. Caxton\u2019s buyers knew the book, so six lines were enough.", 14, 0, INK, 360); d.save(y - 8)

# 2.1 promise and belief
d = D("promise-and-belief", "Will they believe it?"); y = d.y + 8; b = y + 190; axes(d, y, b, "Belief")
d.add(P(f"M56 {y+26:g}C130 {y+40:g} 180 {y+130:g} 366 {b-10:g}", s=GREY, sw=3.2) + P(f"M56 {y+14:g}C190 {y+20:g} 260 {y+60:g} 366 {b-52:g}", s=ROYAL, sw=3.5))
d.add(P(f"M196 {y+104:g}V{y+48:g}", s=GOLD, sw=2.4).replace("/>", ' marker-end="url(#a)"/>')); d.text(366, y + 44, "With a \u201chow it works\u201d", 13.5, 1, ROYAL, 170, "end"); d.text(64, b - 34, "Promise alone", 13.5, 1, MUTED, 110)
for x, s in ((60, "\u201cWrite clear emails\u201d"), (366, "\u201cGet rich by Friday\u201d")): d.text(x, b + 19, s, 12.5, 0, INK, 160, "start" if x < 99 else "end")
y = d.text(20, b + 48, "No explanation will save the promise on the far right. It should not be made.", 14, 0, INK, 360); d.save(y - 8)

# 2.2 proof ladder
d = D("proof-ladder", "How much weight does it carry?"); y = d.y
for i, (h, s) in enumerate((("Your own claim", "\u201cOurs is the best\u201d"), ("Explanation", "Why it works"), ("Details", "250ml, six weeks"), ("Testimonial", "One buyer\u2019s words"), ("Case study", "Before, during, after"), ("Demonstration", "See it happen"), ("Third party", "NAFDAC, SON, an award"), ("Guarantee", "Your money at stake"))):
    w = 26 + i * 21; d.add(R(20, y, w, 26, ("#dfe5ec", STEEL, "#9db1c6", "#7f97b3", "#54728c", "#2f5f94", ROYAL, NAVY)[i])); d.text(w + 30, y + 12, h, 13.5, 1, NAVY, 150); d.text(w + 30, y + 27, s, 12.5, 0, INK, 170); y += 37
y = d.text(20, y + 16, "Use three or more kinds. Each answers a different doubt.", 14, 0, INK, 360); d.save(y - 8)

# 2.3 doubts on the page
d = D("where-doubts-arise", "Where does each doubt arise?"); y = d.y; top = y
d.rect(20, y, 150, 318, WHITE, NAVY, 0, 1.4)
secs = (("The promise", 52, NAVY, 0), ("The proof", 82, WHITE, 1), ("The price", 60, PALE, 0), ("The button", 44, ROYAL, 0))
yy = y + 12; ys = []
for h, H, f, _ in secs:
    d.add(R(30, yy, 130, H, f, 0, NAVY, 1)); d.text(40, yy + 21, h, 13.5, 1, WHITE if f in (NAVY, ROYAL) else NAVY, 114)
    if H > 50 and f != NAVY: d.add("".join(R(40, yy + 34 + i * 9, 108 if i % 3 != 2 else 60, 2.6, "#c3ccd6") for i in range(int((H - 38) / 9))))
    ys.append(yy + H - 6); yy += H + 18
for n, (t, q, a) in enumerate(zip(ys, ("\u201cWill it work for me?\u201d", "\u201cAre these people real?\u201d", "\u201cIs it worth that?\u201d", "\u201cWhat if I change my mind?\u201d"), ("Show someone like her", "Names, faces, an address", "Compare, then give terms", "The guarantee, in one line"))):
    d.add(P(f"M160 {t:g}H190", s=RED, sw=1.6)); d.dot(204, t, n + 1); z = d.text(224, t - 6, q, 13.5, 1, RED, 156); d.text(224, z, a, 13, 0, INK, 156)
d.save(top + 346)

# 3.1 value fraction
d = D("value-as-a-fraction", "What makes a price feel small?"); y = d.y
for x, yy, h, s, up in ((20, y, "The result", "Clear and wanted", 1), (212, y, "How sure it feels", "Proof, guarantee", 1), (20, y + 108, "The wait", "A result on Day 1", 0), (212, y + 108, "The effort", "Set up for you", 0)):
    d.rect(x, yy, 168, 74, WHITE if up else MIST, NAVY, 0, 1.3); d.text(x + 38, yy + 28, h, 14, 1, NAVY, 126); d.text(x + 38, yy + 52, s, 13, 0, INK, 128)
    a, c = (yy + 54, yy + 22) if up else (yy + 20, yy + 52); d.add(P(f"M{x+20} {a:g}V{c:g}", s=ROYAL, sw=2.6).replace("/>", ' marker-end="url(#a)"/>'))
for yy in (y + 42, y + 150): d.add(P(f"M196 {yy-9:g}l8 8M204 {yy-9:g}l-8 8", s=NAVY, sw=2))
hline(d, 20, y + 91, 380, NAVY, 3)
y = d.text(20, y + 212, "Top: make it bigger. Bottom: make it smaller. After Alex Hormozi\u2019s value equation.", 14, 0, INK, 360); d.save(y - 8)

# 3.2 payback
d = D("when-it-pays-for-itself", "Fuel for ever, or a kit once?"); y = d.y + 8; b = y + 200; axes(d, y, b, "Total spent (\u20a6 million)", 48, 376); X = lambda m: 48 + m * 10.6; Y = lambda v: b - v * 100
for v in (.6, 1.2, 1.8): d.text(42, Y(v) + 5, f"{v:g}", 12.5, 0, MUTED, 34, "end"); hline(d, 48, Y(v), 376, RULE, 1)
d.add(P(f"M{X(20):g} {Y(1.2):g}L{X(30):g} {Y(1.8):g}V{Y(1.2):g}z", PALE) + P(f"M{X(0):g} {b:g}L{X(30):g} {Y(1.8):g}", s=RED, sw=3.2) + P(f"M{X(0):g} {Y(1.2):g}H{X(30):g}", s=ROYAL, sw=3.2) + P(f"M{X(20):g} {Y(1.2):g}V{b:g}", s=NAVY, sw=1.2).replace("/>", ' stroke-dasharray="4 4"/>') + C(X(20), Y(1.2), 6, WHITE, NAVY))
d.text(X(1), Y(1.2) - 9, "Solar kit", 13.5, 1, ROYAL, 100); d.text(X(9.5), Y(.42), "Generator fuel", 13.5, 1, RED, 130)
for m in (0, 10, 20, 30): d.text(X(m), b + 19, str(m), 12.5, 1 if m == 20 else 0, NAVY if m == 20 else INK, 30, "middle")
d.text(X(15), b + 36, "Months", 12.5, 0, MUTED, 60, "middle"); d.text(374, Y(1.32), "Saved", 13, 1, "#7a5a10", 60, "end")
y = d.text(20, b + 64, "\u20a660,000 a month against \u20a61.2 million once. They meet at month 20.", 14, 0, INK, 360); d.save(y - 8)

# 3.3 risk
d = D("who-carries-the-risk", "Who loses if it goes wrong?"); y = d.y
d.add(R(20, y - 4, 13, 13, STEEL) + R(120, y - 4, 13, 13, NAVY)); d.text(39, y + 7, "The buyer", 13.5, 0, INK, 80); d.text(139, y + 7, "The seller", 13.5, 0, INK, 80); y += 34
for h, p in (("No returns", 0), ("Exchange only", 35), ("Refund if conditions are met", 60), ("Refund within 14 days", 80), ("Refund, and keep the templates", 90), ("Pay after it works", 100)):
    d.text(20, y, h, 13.5, 1, NAVY, 300); d.add(R(20, y + 7, 360, 17, STEEL) + (R(380 - 3.6 * p, y + 7, 3.6 * p, 17, NAVY) if p else "")); y += 44
y = d.text(20, y + 2, "Move the line only as far as you can honour it.", 14, 0, INK, 360); d.save(y - 8)

# 4.1 shares
d = D("how-the-page-is-shared", "How the model page spends its words"); y = d.y; W = [83, 97, 46, 65, 58, 101]; L_ = ("Her problem", "Why it happens, and the habit", "What she will be able to do", "A buyer, and who it is not for", "What she gets, and the price", "Promise, deadline, button, P.S."); F = (NAVY, ROYAL, "#54728c", STEEL, GOLD, MIST); t = sum(W); yy = y
for w, l, f in zip(W, L_, F):
    h = w * .72; d.add(R(20, yy, 84, h, f, 0, NAVY, 1)); q = d.lines(l, 14, 1, 190); ty = yy + h / 2 + 5 - (len(q) - 1) * 9; d.text(120, ty, l, 14, 1, NAVY, 190); d.text(378, yy + h / 2 + 5, f"{round(100*w/t)}%", 14, 0, INK, 60, "end"); yy += h
py = y + sum(W[:4]) * .72; d.add(P(f"M108 {py:g}H380", s=RED, sw=1.6).replace("/>", ' stroke-dasharray="5 4"/>'))
y = d.text(20, yy + 28, "The price arrives below the red line, about two-thirds of the way down.", 14, 0, INK, 360); d.save(y - 8)

# 4.2 blender
d = D("questions-on-a-blender", "What would she ask in the shop?"); y = d.y
d.add(P(f"M158 {y+30:g}H242L232 {y+150:g}H168z", "#eef3f7", NAVY, 1.6) + R(154, y + 16, 92, 14, NAVY) + R(186, y + 6, 28, 10, NAVY) + P(f"M242 {y+52:g}h22v66h-26", s=NAVY, sw=3) + P(f"M164 {y+94:g}H237L232 {y+150:g}H168z", "#c98f6b") + "".join(P(f"M172 {y+62+i*22:g}h12", s=NAVY, sw=1.2) for i in range(4)) + P(f"M200 {y+148:g}V{y+138:g}M184 {y+134:g}L200 {y+139:g}L216 {y+134:g}M188 {y+145:g}L200 {y+139:g}L212 {y+145:g}", s=NAVY, sw=2) + P(f"M160 {y+154:g}H240L254 {y+212:g}H146z", STEEL, NAVY, 1.6) + C(200, y + 186, 11, WHITE, NAVY) + P(f"M200 {y+186:g}V{y+177:g}", s=NAVY, sw=2))
for n, x, yy in ((1, 200, y + 116), (2, 176, y + 50), (3, 236, y + 22), (4, 166, y + 200)): d.dot(x, yy, n)
y += 240
for n, a, c in ((1, "Will it leave lumps?", "Blades that crush pepper in 40 seconds"), (2, "Is it big enough?", "1.5 litres, one family pot of stew"), (3, "Will pepper splash me?", "The lid locks"), (4, "What is in the box?", "Base, jar, dry mill cup, guide")): d.dot(34, y + 4, n); z = d.text(56, y, a, 14, 1, NAVY, 320); y = d.text(56, z - 1, c, 14, 0, INK, 320) + 8
d.save(y - 18)

# 4.3 chats
d = D("two-replies", "\u201cHow much?\u201d Two sellers reply"); y = d.y
for x, h, c in ((20, "The price only", MUTED), (206, "Price, facts, question", ROYAL)): d.text(x, y + 6, h, 14, 1, c, 176); d.rect(x, y + 16, 174, 246, "#f3f5f7", NAVY, 0, 1.4)
def say(x, yy, s, me, w=128):
    ls = d.lines(s, 13, 0, w - 16); h = len(ls) * 17.2 + 13; X = x + 168 - w if me else x + 6; d.add(R(X, yy, w, h, "#dbe6f1" if me else WHITE, 0, RULE, 1)); d.text(X + 8, yy + 19, s, 13, 0, INK, w - 16); return yy + h + 9
a = say(20, y + 26, "How much?", 0, 98); a = say(20, a, "\u20a618,500", 1, 74); say(20, a, "OK", 0, 38); d.text(107, y + 190, "The chat ends here.", 13, 0, MUTED, 150, "middle")
a = say(206, y + 26, "How much?", 0, 98); a = say(206, a, "Hi Bisi! \u20a618,500, sizes 8 to 18. It is lined, and it does not need ironing. What size do you wear?", 1, 146); a = say(206, a, "12. Can it come before Saturday?", 0, 134)
y = d.text(20, y + 290, "The question at the end is what keeps the chat alive.", 14, 0, INK, 360); d.save(y - 8)

# 5.1 doubt after paying
d = D("after-she-pays", "What does she feel after paying?"); y = d.y + 8; b = y + 186; axes(d, y, b, "Doubt")
d.add(P(f"M56 {b-60:g}C100 {b-84:g} 180 {b-150:g} 262 {b-166:g}S330 {b-120:g} 366 {b-34:g}", s=RED, sw=3.2) + P(f"M56 {b-60:g}C66 {b-74:g} 74 {b-70:g} 84 {b-34:g}C120 {b-34:g} 140 {b-60:g} 158 {b-58:g}C166 {b-40:g} 172 {b-24:g} 184 {b-24:g}C240 {b-26:g} 300 {b-42:g} 326 {b-38:g}S350 {b-12:g} 366 {b-10:g}", s=ROYAL, sw=3.2))
for n, x, yy in ((1, 84, b - 34), (2, 184, b - 24), (3, 330, b - 34)): d.dot(x, yy, n)
d.text(66, y + 26, "Silence", 14, 1, RED, 90); d.text(270, b - 62, "Three messages", 14, 1, ROYAL, 130, "middle")
for x, s in ((56, "Paid"), (170, "Day 1"), (262, "Day 3"), (354, "Arrives")): d.text(x, b + 19, s, 12.5, 0, INK, 60, "middle")
y = key(d, b + 48, ((1, "Ten minutes: \u201cWe have your money. Thank you.\u201d"), (2, "Next day: \u201cIt left this morning.\u201d"), (3, "At the door: \u201cPlease test it now.\u201d"))); d.save(y)

# 5.2 chance (seeded draw: random.seed(7), 4% chance, 100 visitors, ten rounds each)
d = D("same-page-ten-tests", "Two identical pages, ten small tests"); y = d.y
A, B = [3, 7, 3, 5, 5, 5, 7, 6, 2, 4], [6, 6, 6, 3, 4, 6, 6, 4, 5, 6]
d.add(R(20, y - 4, 13, 13, ROYAL) + R(108, y - 4, 13, 13, GOLD)); d.text(39, y + 7, "Page A", 13.5, 0, INK, 70); d.text(127, y + 7, "Page B", 13.5, 0, INK, 70); y += 24; b = y + 150
for v in (2, 4, 6): hline(d, 40, b - v * 19, 380, RULE, 1); d.text(34, b - v * 19 + 5, str(v), 12.5, 0, MUTED, 20, "end")
for i, (p, q) in enumerate(zip(A, B)):
    x = 46 + i * 33.6; d.add(R(x, b - p * 19, 12, p * 19, ROYAL) + R(x + 13, b - q * 19, 12, q * 19, GOLD)); d.text(x + 12.5, b + 17, "A" if p > q else "B", 13, 1, ROYAL if p > q else "#8a6a17", 20, "middle")
hline(d, 40, b, 380); d.text(40, b + 36, "Sales from 100 visitors, and which page \u201cwon\u201d", 12.5, 0, MUTED, 340)
y = d.text(20, b + 64, "Five wins each. After the first test you would have chosen B and been wrong.", 14, 0, INK, 360); d.save(y - 8)

# 5.3 typical or best
d = D("typical-or-best", "What did twenty students earn?"); y = d.y; b = y + 128; X = lambda v: 30 + v * .66
import random; random.seed(3)
low = [2, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 17, 18]; mid = [24, 35, 48, 66, 88]; stacks = {}
d.add(R(22, y + 6, 34, 122, PALE))
for v in low + mid + [500]:
    k = round(X(v) / 11); stacks[k] = stacks.get(k, 0) + 1; d.add(C(k * 11, b + 4 - stacks[k] * 11, 4.8, RED if v == 500 else NAVY))
hline(d, 20, b + 4, 380)
for v in (0, 100, 200, 300, 400, 500): d.text(X(v), b + 22, str(v), 12.5, 0, INK, 40, "middle")
d.text(200, b + 40, "\u20a6 thousand in the first month", 12.5, 0, MUTED, 240, "middle"); d.text(66, y + 24, "14 of 20 are here, under \u20a620,000", 13.5, 1, NAVY, 230); d.text(376, b - 26, "The advert", 13.5, 1, RED, 100, "end")
y = d.text(20, b + 70, "\u201cStudents earn up to \u20a6500,000\u201d is true of one. Tell buyers about the other nineteen.", 14, 0, INK, 360); d.save(y - 8)
