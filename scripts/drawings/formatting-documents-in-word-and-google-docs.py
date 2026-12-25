"""Lesson pictures for Formatting Documents. Run: python3 scripts/drawings/formatting-documents-in-word-and-google-docs.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("formatting-documents-in-word-and-google-docs")

d = D("one-change-or-twenty-three", "One change, or twenty-three?"); y = d.y + 6
for h, miss, s in (("By hand: 23 changes", (6, 13, 20), "Three were missed. Can you see them at once?"), ("By style: one change", (), "The box at the left is Heading 1.")):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 18
    if not miss: d.add(R(20, y + 6, 46, 40, GOLD, 0, NAVY, 1.4)); d.text(43, y + 31, "H1", 16, 1, NAVY, 40, "middle"); d.arrow(f"M66 {y+26:g}H88")
    x0, w = (20, 14) if miss else (92, 11)
    for i in range(23): d.add(R(x0 + i * (w + 1.6), y + 6, w, 40, WHITE if i in miss else GOLD, 0, RED if i in miss else NAVY, 1.6 if i in miss else .9))
    d.text(20, y + 70, s, 14, 0, INK); y += 104
end(d, y - 8, "Gold: a heading in the new colour. White: a heading that he forgot.")

d = D("hidden-marks", "What the hidden marks show"); y = d.y + 4
def ln(x, yy, w, dots=0, dash=0, num="", end_=1):
    if dots: [d.add(C(x + 4 + i * 6, yy, 1.4, RED)) for i in range(dots)]; x += dots * 6 + 4
    if dash: d.text(x, yy + 5, "\u2013", 14, 1, RED); x += 12
    if num: d.text(x, yy + 5, num, 13, 1, OCHRE); x += 16
    d.add(R(x, yy - 2, w, 4, "#c3ccd6")); x += w
    end_ and d.text(x + 4, yy + 5, "\u00b6", 14, 1, ROYAL)
page(d, 20, y, 172, 250); page(d, 208, y, 172, 250)
q = y + 24
for a in ((90, 0, 0), 0, 0, (90, 5, 1), 0, (70, 5, 1), (84, 4, 1), 0, 0, 0, (110, 0, 0)):
    if a: ln(32, q, a[0], a[1], a[2])
    else: d.text(36, q + 5, "\u00b6", 14, 1, RED)
    q += 20
q = y + 24
for w, n, g in ((90, "", 30), (100, "1", 24), (84, "2", 24), (96, "3", 34), (120, "", 0)): ln(220, q, w, num=n); q += g
d.text(20, y + 274, "Held up by Enter", 14.5, 1, RED, 172); d.text(208, y + 274, "Held up by styles", 14.5, 1, NAVY, 172)
end(d, y + 304, "Red: empty paragraphs, spaces used as an indent, and dashes typed by hand. Change one line, and they all slide.")

d = D("why-figures-stand-on-the-right", "Which column can you add?"); y = d.y + 8
for i, (h, a) in enumerate((("On the left", "start"), ("On the right", "end"))):
    x = 20 + i * 190; d.add(R(x, y, 170, 176, WHITE, 0, NAVY, 1.3) + R(x, y, 170, 32, MIST, 0, NAVY, 1.3)); d.text(x + 12, y + 21, "Total (\u20a6)", 14, 1, NAVY)
    if i: d.add(R(x + 86, y + 33, 30, 142, CREAM))
    for j, s in enumerate(("90,000", "150,000", "8,500")): d.text(x + (12 if not i else 158), y + 62 + j * 34, s, 20, 0, INK, 150, a)
    hline(d, x + 8, y + 142, x + 162, NAVY, 1.4); d.text(x + (12 if not i else 158), y + 166, "248,500" if i else "?", 20, 1, NAVY, 150, a); d.text(x + 85, y + 200, h, 14.5, 1, NAVY, 170, "middle")
end(d, y + 232, "On the right, thousands stand under thousands. A mistake shows itself.")

d = D("typed-or-generated", "Two pages were added"); y = d.y + 6
for h, v, t in (("Typed by hand", ((" Welcome", 2, 2), ("The choir", 6, 6), ("Accounts", 10, 10), ("The building", 13, 15), ("Thanks", 16, 18)), 1), ("Made from styles, and updated", (("Welcome", 2, 2), ("The choir", 6, 6), ("Accounts", 10, 10), ("The building", 15, 15), ("Thanks", 18, 18)), 0)):
    y0 = y; at = len(d.e); y += 26; d.text(34, y, h, 14.5, 1, RED if t else NAVY); y += 28
    for s, a, b in v:
        s = s.strip(); d.text(34, y, s, 14.5, 0, INK); x = 42 + width(s, 14.5); d.add(f'<path d="M{x:g} {y-1:g}H330" stroke="{GREY}" stroke-width="1.6" stroke-dasharray="1.6 5"/>'); d.text(362, y, str(a), 14.5, 1, RED if a != b else NAVY, 30, "end", 1 if a != b else 0); y += 24
    d.e.insert(at, R(20, y0, 360, y - y0 - 2, PALE, 0, NAVY, 1.4)); y += 18
end(d, y, "A reader who turns to page 13 for the building will find the treasurer.")

d = D("eleven-changes", "A page with tracked changes"); y = d.y
y = sheet(d, y, "We are {x:very} pleased to {x:be able to} offer you an award of {x:N150,000} {h:N250,000} for the {x:accademic} {h:academic} year {h1:2027.} You {x:must} {h:will need to} accept in writing by {h2:30 May.}", 16, head="Draft letter")
end(d, notes(d, y + 4, "Director: \u201cHas the start date been confirmed?\u201d Ngozi: \u201cYes, on 3 April.\u201d Resolved.", "Director: \u201cIs this a Sunday?\u201d Ngozi: \u201cYes. Changed to the 31st.\u201d Resolved."), "Red: taken out. Gold: put in. The most important change on this page is one digit.")

d = D("the-file-lost-weight", "How the file lost weight"); y = d.y + 6; k = 17
for s, ps, t in (("The Word file", ((18, STEEL), (1, NAVY)), "19 MB"), ("Pictures compressed", ((3, STEEL), (1, NAVY)), "4 MB"), ("The PDF", ((3, GOLD),), "3 MB")):
    d.text(20, y + 6, s, 14.5, 1, NAVY); x = 20
    for n, c in ps: d.add(R(x, y + 16, n * k, 30, c, 0, NAVY, 1)); x += n * k
    d.text(x + 6 if x < 300 else 380, y + 37 if x < 300 else y + 6, t, 14.5, 1, NAVY, 60, "start" if x < 300 else "end"); y += 66
d.add(f'<path d="M{20+5*k:g} {d.y+8:g}V{y:g}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 4"/>'); d.text(20 + 5 * k + 6, y + 6, "the limit: 5 MB", 14, 1, RED)
y = key(d, y + 36, (STEEL, "photographs"), (NAVY, "all the words"))
end(d, y, "It is nearly always the pictures. (Invented figures.)")
