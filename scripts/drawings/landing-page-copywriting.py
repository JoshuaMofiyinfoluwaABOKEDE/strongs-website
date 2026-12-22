"""Lesson pictures for Landing Page Copywriting. Run: python3 scripts/drawings/landing-page-copywriting.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_drawing import *

course("landing-page-copywriting")
GREY, RULE, STEEL, PALE, MID, OCHRE = "#8a95a3", "#d3dae2", "#b9c8d8", "#f3ead0", "#54728c", "#7a5a10"
PAPER = "#eef1f5"


def axes(d, y, b, up="", x0=48, x1=380):
    d.add(P(f"M{x0} {y:g}V{b:g}H{x1}", s=NAVY, sw=1.4))
    if up: d.text(x0, y - 8, up, 12.5, 0, MUTED, 300)


def end(d, y, s):
    d.save(d.text(20, y, s, 14, 0, INK, 360) - 8)


def grey(d, x, y, w, n, last=.6):
    d.add("".join(R(x, y + i * 9, w * (last if i == n - 1 else 1), 3.4, "#c3ccd6") for i in range(n)))


# 1.1
d = D("count-the-ways-out", "Count the ways out"); y = d.y
d.text(20, y + 6, "Home page", 14.5, 1, RED, 170); d.text(214, y + 6, "Landing page", 14.5, 1, ROYAL, 170); y += 18; H = 300
for x in (20, 214): d.rect(x, y, 166, H, WHITE, NAVY, 0, 1.4)
dots = []
for i in range(6): d.add(R(28 + i * 26, y + 10, 18, 5, STEEL)); dots.append((37 + i * 26, y + 24))
d.add(R(28, y + 36, 150, 66, PAPER, 0, RULE, 1)); dots += [(38, y + 69), (168, y + 69), (103, y + 92)]
for r in range(2):
    for c in range(3): d.add(R(28 + c * 51, y + 112 + r * 58, 46, 32, PAPER, 0, RULE, 1)); dots.append((51 + c * 51, y + 156 + r * 58))
for i in range(5): dots.append((40 + i * 31, y + 240))
for i in range(4): dots.append((46 + i * 38, y + 276))
d.add(R(20, y + 254, 166, 46, "#dfe5ec", 0, NAVY, 1)); assert len(dots) == 24
for i, (a, b) in enumerate(dots): d.add(C(a, b, 5.5, GOLD if i == 8 else RED, WHITE))
d.text(226, y + 34, "Ignite: three days in August", 15, 1, NAVY, 146); grey(d, 226, y + 68, 142, 3); d.add(R(226, y + 104, 142, 74, PAPER, 0, RULE, 1)); grey(d, 226, y + 192, 142, 4); d.rect(226, y + 240, 142, 34, NAVY, NAVY); d.text(290, y + 262, "Register free", 13.5, 1, WHITE, 130, "middle"); d.add(C(354, y + 257, 5.5, GOLD, WHITE))
y += H + 26; d.add(C(28, y - 5, 5.5, GOLD, WHITE) + C(28, y + 19, 5.5, RED, WHITE)); d.text(42, y, "Leads to registration: one on each page", 14, 0, INK, 330); d.text(42, y + 24, "Leads somewhere else: 23 and none", 14, 0, INK, 330); d.save(y + 24)

# 1.2
d = D("how-long-a-page", "How long should the page be?"); y = d.y + 20; b = y + 268; x0 = 48
axes(d, y, b, "How much you ask", x0)
for w, xx, yy, s in ((80, 330, .1, "Free guide, subscribers"), (200, 292, .36, "\u20a66,500 book, readers"), (300, 118, .22, "Free class, strangers"), (700, 206, .64, "\u20a640,000 class, members"), (1500, 128, .86, "\u20a6150,000 course, strangers")):
    yy = b - yy * 268; h = 8 + w ** .5 * 1.25; wd = h * .72; d.add(R(xx - wd / 2, yy - h / 2, wd, h, WHITE, 0, NAVY, 1.4) + "".join(R(xx - wd / 2 + 3, yy - h / 2 + 4 + i * 5, wd - 6, 2, STEEL) for i in range(int((h - 6) / 5))))
    d.text(xx + wd / 2 + 6 if xx < 250 else xx - wd / 2 - 6, yy - 1, f"{w:,} words", 13.5, 1, NAVY, 110, "start" if xx < 250 else "end"); d.text(xx + wd / 2 + 6 if xx < 250 else xx - wd / 2 - 6, yy + 15, s, 12, 0, INK, 170, "start" if xx < 250 else "end")
d.text(x0, b + 18, "Strangers", 12.5, 0, INK, 90); d.text(380, b + 18, "People who know you", 12.5, 0, INK, 150, "end")
end(d, b + 48, "Move up or left, and the page must grow: more to explain, more to prove.")

# 1.3
d = D("how-far-they-go", "How far do 100 visitors go?"); y = d.y
secs = (("Hero", 100, 74), ("Benefits", 62, 58), ("How it works", 45, 50), ("Proof", 33, 58), ("Questions", 24, 58), ("Last call", 20, 44)); yy = y; pts = []
for i, (s, n, h) in enumerate(secs):
    d.add(R(20, yy, 118, h, NAVY if i in (0, 5) else (PAPER if i % 2 else WHITE), 0, NAVY, 1.2)); d.text(79, yy + h / 2 + 5, s, 13.5, 1, WHITE if i in (0, 5) else NAVY, 112, "middle")
    w = n * 1.9; d.add(R(150, yy + h / 2 - 13, w, 26, ROYAL if i == 0 else (GOLD if s == "Proof" else STEEL))); d.text(150 + w + 7, yy + h / 2 + 5, str(n), 14.5, 1, NAVY, 40); yy += h
d.add(P(f"M20 {y+74:g}H386", s=RED, sw=1.4).replace("/>", ' stroke-dasharray="6 4"/>')); d.text(386, y + 90, "end of first screen", 12, 0, RED, 120, "end")
end(d, yy + 28, "Two in three never meet your proof. Put one line of it in the hero.")

# 2.1
d = D("six-parts-of-a-hero", "One small screen, six answers"); y = d.y
phone(d, 20, y, 206, 356); x = 34; d.add(R(26, y + 14, 194, 118, "#dfe5ec")); bust(d, 100, y + 132, ROYAL, 17); d.add(R(138, y + 64, 52, 66, WHITE, 0, NAVY, 1.3) + "".join(R(144, y + 74 + i * 9, 40 if i != 4 else 22, 3, "#c3ccd6") for i in range(5)) + P(f"M168 {y+116:g}l5 6l10 -13", s=RED, sw=2.4))
z = d.text(x, y + 156, "Free WAEC placement test this Saturday", 15.5, 1, NAVY, 180); zh = y + 164; z2 = d.text(x, z + 1, "See where your child stands, and get a plan by Monday.", 13, 0, INK, 180)
d.text(x, z2 + 4, "14 March \u00b7 Surulere", 13, 1, OCHRE, 180); d.rect(x, z2 + 18, 178, 36, NAVY, NAVY); d.text(x + 89, z2 + 41, "Book my child\u2019s free test", 13, 1, WHITE, 172, "middle"); d.text(x + 89, z2 + 72, "1,200 students tested", 12.5, 0, MUTED, 176, "middle")
for n, yy, h, s in ((1, zh, "Headline", "What is it?"), (2, z + 6, "Sub-headline", "What do I get?"), (3, z2, "Key detail", "When and where?"), (4, y + 70, "Picture", "What is it like?"), (5, z2 + 36, "Button", "What do I do?"), (6, z2 + 68, "Trust line", "Who says so?")):
    yy += {1: -14, 2: -10, 3: 4, 5: 10, 6: 18}.get(n, 0)
    d.add(P(f"M226 {yy:g}H242", s=NAVY, sw=1)); d.dot(254, yy, n, r=11.5); d.text(272, yy - 1, h, 13.5, 1, NAVY, 116); d.text(272, yy + 14, s, 12.5, 0, INK, 116)
end(d, max(y + 356, z2 + 90) + 28, "Cover the picture with your hand. The words should still make sense.")

# 2.2
d = D("what-it-will-take", "What will it take?"); y = d.y; x = 44
steps = ((1, "Wednesday", "Book a time", "2 minutes", ROYAL), (2, "Saturday", "Take the test", "90 minutes", ROYAL), (3, "Monday", "The plan arrives", "nothing to do", GREY), (4, "Any day", "Decide", "no pressure, no date", GREY))
d.add(P(f"M{x} {y+14:g}V{y+14+3*70:g}", s=STEEL, sw=3))
for n, day, h, t, c in steps:
    d.dot(x, y + 14, n); d.text(72, y + 11, day, 13, 0, MUTED, 100); d.text(72, y + 30, h, 15, 1, NAVY, 140)
    w = {1: 2, 2: 90}.get(n, 0)
    if w: d.add(R(220, y + 1, w, 22, ROYAL))
    d.text(220, y + 40 if w else y + 22, t, 13.5, 1 if w else 0, NAVY if w else MUTED, 160); y += 70
end(d, y + 12, "Total: 92 minutes. The bars are to scale. Say the number, because the visitor will imagine a larger one.")

# 2.3
d = D("two-offers-one-book", "Two offers for one book"); y = d.y; k = 4.6
for yr, bars, notes, c in (("Boston, 1772", ((48, "bound", "4 shillings"), (36, "stitched", "3 shillings")), ("\u201cThe best Judges\u201d, unnamed", "300 buyers needed first"), STEEL), ("London, 1773", ((30, "bound", "2 shillings 6 pence"), (24, "sewn", "2 shillings")), ("18 names, open to inspection", "Her portrait at the front"), NAVY)):
    d.text(20, y + 6, yr, 15, 1, NAVY, 300); y += 18
    for n, s, p in bars: d.add(R(84, y, n * k, 26, c, 0, NAVY, 1)); d.text(20, y + 18, s, 13.5, 0, INK, 62); d.text(84 + n * k + 6, y + 18, f"{n}d", 14, 1, NAVY, 40); d.text(94, y + 18, p, 13, 0, WHITE if c == NAVY else NAVY, 180) if n * k > 105 else None; y += 32
    for s in notes: d.add(C(90, y + 10, 3, OCHRE)); d.text(102, y + 15, s, 14, 0, INK, 280); y += 22
    y += 26
end(d, y + 4, "d means pence. 12 pence made a shilling.")

# 3.1
d = D("from-page-to-seat", "100 registered. Who came?"); y = d.y
for h, n, s, c in (("No message afterwards", 46, "46 came", GOLD), ("Confirmation, directions, reminder", 71, "71 came", ROYAL)):
    d.text(20, y + 6, h, 14.5, 1, NAVY, 300); d.text(380, y + 6, s, 14.5, 1, NAVY, 90, "end"); y += 22
    for i in range(100): cx, cy = 28 + (i % 20) * 18, y + 8 + (i // 20) * 19; d.add(R(cx - 6, cy - 6, 13, 13, c if i < n else WHITE, 0, NAVY if i < n else GREY, 1))
    y += 122
for t, s in (("At once", "Your time, and what to bring"), ("3 days before", "How to find the gate"), ("The day before", "\u201cSee you tomorrow at 9.20\u201d")): d.text(20, y, t, 14, 1, ROYAL, 120); d.text(134, y, s, 14, 0, INK, 250); y += 24
end(d, y + 10, "The three messages cost almost nothing. Write them with the page.")

# 3.2
d = D("where-the-price-stands", "Where does the price stand?"); y = d.y
d.text(20, y + 6, "\u20a62,500 book", 14.5, 1, NAVY, 160); d.text(212, y + 6, "\u20a6280,000 course", 14.5, 1, NAVY, 170); y += 18
short = (("Hero and price", 40, 1), ("Benefits", 34, 0), ("Two reviews", 30, 0), ("Delivery", 24, 0), ("Order", 26, 2)); long = (("Hero", 40, 0), ("The problem", 40, 0), ("How it works", 48, 0), ("What you will do", 48, 0), ("Proof", 58, 0), ("The teacher", 34, 0), ("Price", 42, 1), ("Questions", 50, 0), ("Enrol", 28, 2))
for x, ss in ((20, short), (212, long)):
    yy = y
    for s, h, k in ss: d.add(R(x, yy, 168, h, (WHITE, GOLD, NAVY)[k], 0, NAVY, 1.2)); d.text(x + 84, yy + h / 2 + 5, s, 13.5, 1 if k else 0, WHITE if k == 2 else NAVY, 160, "middle"); yy += h
end(d, yy + 28, "Everything above the gold block explains what the money buys. A cheap, familiar thing needs little explaining.")

# 3.3
d = D("every-square-is-ten-books", "Every square is ten books"); y = d.y
for i in range(200): d.add(R(20 + (i % 20) * 18, y + (i // 20) * 18, 15, 15, NAVY if i < 124 else WHITE, 0, NAVY if i < 124 else GREY, 1))
y += 206; d.text(20, y, "1,240 books given", 14.5, 1, NAVY, 180); d.text(380, y, "760 to go", 14.5, 1, OCHRE, 150, "end"); y += 20; hline(d, 20, y, 380, RULE, 1); y += 26
for a, s in (("\u20a65,000", "about 3 books"), ("\u20a615,000", "10 books: one square"), ("\u20a650,000", "a reading corner")): d.text(20, y, a, 15, 1, NAVY, 100); d.text(120, y, s, 14.5, 0, INK, 250); y += 27
end(d, y + 4, "\u20a61,860,000 of \u20a63,000,000 on 30 June. Date your figure, and change it every week.")

# 4.1
d = D("every-field-costs", "Every field costs somebody"); y = d.y + 22; b = y + 170; axes(d, y, b, "Finish the form, of 100 who start")
X = lambda n: 78 + (n - 3) * 35; Y = lambda v: b - v * 1.75; pts = ((3, 84), (5, 71), (7, 58), (9, 44), (11, 33))
d.add(P("M" + "L".join(f"{X(n)} {Y(v):g}" for n, v in pts), s=ROYAL, sw=3))
for n, v in pts: d.add(C(X(n), Y(v), 4, WHITE, ROYAL)); d.text(X(n) + 4, Y(v) - 10, str(v), 14, 1, NAVY, 40, "middle"); d.text(X(n), b + 18, str(n), 13, 0, INK, 30, "middle")
d.text(380, b + 36, "fields on the form", 12.5, 0, MUTED, 200, "end"); y = b + 66
d.text(20, y, "Needed this week", 14, 1, ROYAL, 170); d.text(206, y, "Not needed", 14, 1, RED, 170); y += 24
for a, c in (("Parent\u2019s name", "Home address"), ("WhatsApp number", "Date of birth"), ("Child\u2019s class", "Occupation"), ("Saturday slot", "How did you hear?")): d.text(20, y, a, 14, 0, INK, 170); d.text(206, y, c, 14, 0, MUTED, 175, strike=1); y += 24
d.save(y - 16)

# 4.2
def lum(h):
    v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; v = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in v]; return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
def ratio(a, b): a, b = sorted((lum(a), lum(b)), reverse=True); return (a + .05) / (b + .05)
d = D("can-you-read-it", "Can you read it at noon?"); y = d.y
for f, g, s in ((NAVY, WHITE, "Navy on white"), (WHITE, ROYAL, "White on blue"), ("#5f6873", WHITE, "Dark grey on white"), (WHITE, GOLD, "White on ochre"), ("#b4bac2", WHITE, "Pale grey on white"), ("#ffd400", WHITE, "Yellow on white")):
    r = ratio(f, g); ok = r >= 4.5; print("   ", s, round(r, 2)); d.rect(20, y, 226, 44, g, NAVY, 0, 1.2); d.text(133, y + 27, s, 15, 1, f, 210, "middle"); d.text(262, y + 20, f"{r:.1f} to 1", 14.5, 1, NAVY, 120); d.text(262, y + 37, "Passes" if ok else "Fails", 13.5, 1, ROYAL if ok else RED, 120); y += 54
end(d, y + 18, "The rule is 4.5 to 1 for ordinary text. Free tools on the web will measure your own colours.")

# 4.3
d = D("three-changes", "Three changes, ten weeks"); y = d.y + 22; b = y + 190; axes(d, y, b, "Bookings each week")
X = lambda w: 62 + (w - 1) * 34; Y = lambda v: b - v * 6.4; v = (9, 9, 14, 15, 19, 20, 25, 26, 17, 27)
d.add(R(X(9) - 25, y, 50, 190, "#ece9e0")); d.add("".join(P(f"M{X(w)} {y+14:g}V{b:g}", s=GOLD, sw=1.6).replace("/>", ' stroke-dasharray="5 4"/>') for w in (3, 5, 7)))
d.add(P("M" + "L".join(f"{X(i+1)} {Y(n):g}" for i, n in enumerate(v)), s=ROYAL, sw=3) + "".join(C(X(i + 1), Y(n), 3.6, WHITE, ROYAL) for i, n in enumerate(v)))
for i, w in enumerate((3, 5, 7), 1): d.dot(X(w), y + 10, i, r=11.5)
d.text(X(9), b - 8, "Holiday", 11.5, 0, OCHRE, 60, "middle")
for n in (10, 20): d.text(40, Y(n) + 4, str(n), 12.5, 0, INK, 30, "end")
for w in (1, 3, 5, 7, 9): d.text(X(w), b + 18, str(w), 12.5, 0, INK, 30, "middle")
d.text(380, b + 36, "week", 12.5, 0, MUTED, 60, "end"); y = b + 62
for i, s in enumerate(("Headline now matches the advert", "Two fields removed from the form", "WhatsApp button added"), 1): d.dot(34, y - 5, i, r=11.5); d.text(54, y, s, 14, 0, INK, 320); y += 28
d.save(y - 18)
