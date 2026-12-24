"""Lesson pictures for Editing and Proofreading. Run: python3 scripts/drawings/editing-and-proofreading.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("editing-and-proofreading")

d = D("how-close-you-look", "How close you look"); y = d.y + 2
for i, (s, w_) in enumerate((("Developmental", "the whole book"), ("Structural", "sections"), ("Line", "a paragraph"), ("Copy", "words"), ("Proof", "a full stop"))):
    x, q = 20, y + i * 104; d.add(R(x, q, 74, 92, WHITE, 0, NAVY, 1.4)); L = [R(x + 9, q + 10 + k * 8.4, 56 * (.55 if k in (3, 8) else 1), 3.4, "#b4bec9") for k in range(10)]
    if i == 0: d.add(R(x + 1, q + 1, 72, 90, GOLD))
    if i == 1: d.add(R(x + 5, q + 6, 64, 34, GOLD) + R(x + 5, q + 48, 64, 41, GOLD))
    if i == 2: d.add(R(x + 5, q + 48, 64, 33, GOLD))
    d.add("".join(L))
    if i == 3: d.add(R(x + 22, q + 25, 14, 6, OCHRE) + R(x + 40, q + 58.5, 17, 6, OCHRE) + R(x + 9, q + 67, 12, 6, OCHRE))
    if i == 4: d.add(C(x + 43, q + 78.8, 3, RED, RED))
    d.text(112, q + 40, s, 16.5, 1, NAVY, 260); d.text(112, q + 61, w_, 14.5, 0, INK, 260)
d.save(y + 510)

d = D("where-the-reader-woke", "Where the reader woke up"); y = d.y + 16
z, X, Y = line(d, y, [(1, 58), (4, 30), (8, 40), (12, 22), (18, 16), (22, 96), (30, 62), (45, 54), (60, 60)], [(1, "1"), (12, "12"), (22, "22"), (40, "40"), (60, "60")], h=220, yr=(0, 104), x0=30, x1=372)
d.text(18, y - 6, "interest", 12.5, 0, MUTED, 70); d.text(X(22) + 10, Y(96) + 3, "p. 22: the best story", 14, 1, NAVY, 180); d.text(X(22) + 10, Y(96) + 20, "in the book", 14, 1, NAVY, 180); d.text(X(4) - 2, Y(30) + 46, "p. 4: who is", 13, 0, INK, 120); d.text(X(4) - 2, Y(30) + 62, "Mr Okafor?", 13, 0, INK, 120); d.text(X(20), Y(16) + 6, "pp. 12\u201318: a list of donations", 13, 0, INK, 220)
end(d, z + 2, "Pages of a 60-page manuscript.")

d = D("better-or-different", "Better, or only different?"); y = d.y
y = sheet(d, y, "That year we did not {x1:recieve} {b:receive} one drop until June. Elder Bako went to the next village, and {x2:he} {b:Elder Bako} came back with nothing. {x3:We waited for some time.} {b:We waited, we waited, we waited.} Then came {x4:large} {b:big big} yams. {x5:Hard work is rewarded.} {b:The hoe does not lie.} So I tell {x6:the community:} {b:my people:} dig.", 15)
end(d, notes(d, y + 4, "Better: a spelling error", "Better: the reader could not tell who came back", "Only different. Stet: the waiting is the point", "Only different. Stet", "Only different. Stet: this is his proverb", "Only different. Stet") - 4, "Struck out: what does not stay. Bold: what is printed.")

d = D("what-moved", "What moved"); y = d.y; d.text(20, y + 6, "Old order", 15, 1, NAVY, 150); d.text(232, y + 6, "New order", 15, 1, NAVY, 150); y += 20
A = ("Reflections", "Staff changes", "Sports", "Exam results", "Fees"); B = ("Summary (new)", "Exam results", "Fees", "Staff changes", "Sports", "Reflections")
for i, s in enumerate(A): d.rect(20, y + 24 + i * 46, 124, 34, GOLD if i in (3, 4) else MIST); d.text(82, y + 46 + i * 46, s, 14, 0, NAVY, 118, "middle")
for i, s in enumerate(B): d.rect(232, y + i * 46, 148, 34, GOLD if i in (1, 2) else WHITE if i == 0 else MIST); d.text(306, y + 22 + i * 46, s, 14, 0, NAVY, 140, "middle")
for i, s in enumerate(A): d.add(P(f"M144 {y+41+i*46:g}L232 {y+17+B.index(s)*46:g}", s=OCHRE if i in (3, 4) else GREY, sw=2.4 if i in (3, 4) else 1.5))
end(d, y + 290, "Numbered from the top of the report to the end.")

d = D("the-hatters-sign", "The hatter\u2019s sign"); y = d.y + 14
for ls, n in ((("John Thompson, Hatter,", "makes and sells hats", "for ready money"), 10), (("John Thompson makes", "and sells hats", "for ready money"), 9), (("John Thompson sells hats", "for ready money"), 7), (("John Thompson sells hats",), 4), (("John Thompson",), 2)):
    h = 26 + len(ls) * 19; d.add(P(f"M60 {y-10:g}v10M280 {y-10:g}v10", s=NAVY, sw=1.6) + R(20, y, 300, h, "#f3ead2", 0, NAVY, 1.8))
    m = y + h / 2; d.add(P(f"M32 {m+9:g}h42v3.4h-42z", NAVY) + P(f"M41 {m+9:g}L43 {m-13:g}H63L65 {m+9:g}z", NAVY) + R(42, m + 2.4, 22, 3.4, GOLD))
    for i, s in enumerate(ls): d.text(198, y + 24 + i * 19 + (2 if len(ls) == 1 else 0), s, 15, 1, NAVY, 236, "middle")
    d.text(352, m + 7, str(n), 21, 1, OCHRE, 50, "middle"); y += h + 22
end(d, y - 6, "The number of words on each board.")

d = D("four-faults-of-tone", "Four faults of tone"); y = d.y
y = sheet(d, y, "{r1:ATTENTION!!!} {h2:Some people} have been parking {r3:ANYHOW} in front of the gate. This is {r3:UNACCEPTABLE.} Anybody whose car blocks the gate this Sunday {h4:will be dealt with.}", 15.5)
end(d, notes(d, y + 6, "Shouting, before anything has been said", "It accuses everybody, and names nobody", "Anger, but no reason", "A threat, and nothing about where to park") - 6)

d = D("nine-in-three-sentences", "Three sentences, nine marks"); y = d.y
y = sheet(d, y, "The Youth Fellowship held {x1:it\u2019s} annual retreat {x2:at} Ibadan from {x3:14th-16th} {x4:August,} {h9:52} {x5:youths} attended. Pastor Femi Adeyemi spoke on Romans 12 {x6:vs} 1-2. On the last day {x7:Pst.} Adeyemi {x8:baptized} nine new converts.", 15.5)
for i, s in enumerate(("its", "in", "14 to 16", "August, and", "young people", "12:1\u20132", "Pastor", "baptised", "ask: leaders too?")): x, q = 28 + (i // 5) * 176, y + 4 + (i % 5) * 26; d.add(C(x, q - 5, 8.5, GOLD if i == 8 else WHITE, NAVY)); d.text(x, q - .8, str(i + 1), 11.5, 1, NAVY, 20, "middle"); d.text(x + 18, q, s, 14.5, 0, INK, 156)
end(d, y + 134, "Eight corrections. Number 9 is a question for the author.")

d = D("count-before-you-ask", "Count before you ask"); y = d.y
y = bars(d, y, (("Holy Spirit", 84, GOLD), ("Holy Ghost", 31), ("Spirit of God", 22)))
end(d, y - 4, "Times each name appears in a book of 120 pages. The author chose Holy Spirit, and kept Holy Ghost inside quotations from the KJV.")

d = D("five-claims-checked", "Five claims, checked"); y = d.y
y = table(d, y, ("What the page says", "What was found"), (("1. \u201cFor God so loved the world\u201d (John 3:17)", "{r:Wrong verse.} It is John 3:16."), ("2. Over 70% of young Nigerians read the Bible daily", "{r:No source.} Ask, or leave out the figure."), ("3. As the Bible says, \u201cGod helps those who help themselves\u201d", "{r:Not in the Bible.}"), ("4. Britain passed its law against the slave trade in 1807", "{b:Right.}"), ("5. Eight lines of a modern song", "{r:Needs permission.}")), (20, 214), 14)
d.save(y - 24)

d = D("four-on-one-page", "Four errors on one page"); y = d.y; h = 352
d.rect(40, y, 320, h, PALE, NAVY, sw=1.6); d.text(200, y + 30, "SUNDAY WORSHIP", 16.5, 1, NAVY, 300, "middle"); d.text(200, y + 52, "Sunday 15 March 2025", 14.5, 0, INK, 300, "middle"); hline(d, 60, y + 66, 340, NAVY, 1)
for i, s in enumerate(("Opening hymn", "First reading: Isaiah 55", "Second reading: Psalm 23", "Sermon")): d.text(62, y + 92 + i * 24, s, 14.5, 0, INK, 280)
d.text(62, y + 196, "Offerring and thanksgiving", 15.5, 1, NAVY, 280); d.rect(62, y + 214, 276, 62, WHITE, NAVY); d.text(76, y + 236, "Reading: Psalm 32", 14.5, 1, NAVY, 250); d.text(76, y + 258, "\u201cBlessed is he\u2026\u201d", 14, 0, INK, 250); d.text(62, y + 304, "Counselling desk:", 14.5, 0, INK, 250); d.text(62, y + 326, "0803 456 789", 14.5, 1, NAVY, 250)
for x, q, w, hh, n in ((58, 181, 90, 23, 1), (178, 125, 64, 22, 2), (144, 221, 66, 22, 2), (57, 311, 112, 22, 3), (118, 37, 164, 22, 4)): d.add(f'<rect x="{x}" y="{y+q:g}" width="{w}" height="{hh}" rx="11" fill="none" stroke="{RED}" stroke-width="2"/>'); d.add(C(x + w + 11, y + q + 11, 9, WHITE, RED)); d.text(x + w + 11, y + q + 15, str(n), 12, 1, RED, 20, "middle")
end(d, notes(d, y + h + 30, "Offering has one r", "Psalm 23, or Psalm 32?", "Ten digits: one is missing", "15 March 2025 was a Saturday") - 4)

d = D("two-places-for-each-mark", "Two places for each mark"); y = d.y + 6
d.rect(20, y, 360, 210, WHITE, NAVY, sw=1.4); d.add(P(f"M268 {y:g}v210", s="#b8c0ca", sw=1.2)); d.text(280, y + 24, "margin", 13, 0, MUTED, 90); d.text(34, y + 24, "text", 13, 0, MUTED, 90)
q = y + 66; d.text(34, q, "The history of church", 17, 0, INK, 230); x = 34 + width("The history of", 17) + 2; d.add(P(f"M{x-6:g} {q+13:g}L{x:g} {q+3:g}L{x+6:g} {q+13:g}", s=RED, sw=2)); d.text(282, q, "the /", 18, 1, RED, 90)
q = y + 122; d.text(34, q, "in three seperate rooms", 17, 0, INK, 230); x = 34 + width("in three sep", 17); d.add(P(f"M{x+1:g} {q+4:g}L{x+9:g} {q-14:g}", s=RED, sw=2.2)); d.text(282, q, "a /", 18, 1, RED, 90)
q = y + 178; d.text(34, q, "This is is the first page", 17, 0, INK, 230); x = 34 + width("This is ", 17); d.add(P(f"M{x-1:g} {q-6:g}h{width('is',17)+2:g}", s=RED, sw=2.2)); d.add(P(f"M296 {q-14:g}C288 {q-18:g} 284 {q-6:g} 290 {q-1:g}C296 {q+3:g} 301 {q-4:g} 299 {q-10:g}C297 {q-17:g} 291 {q-20:g} 304 {q-19:g}C314 {q-18:g} 308 {q-6:g} 304 {q+4:g}", s=RED, sw=2)); d.text(320, q, "/", 18, 1, RED, 20)
end(d, y + 228, "Insert, change a letter, delete. The stroke shows where each margin note ends.")

d = D("sunday-the-seventeenth", "Sunday the 17th?"); y = d.y; d.text(200, y + 8, "October 2026", 16, 1, NAVY, 200, "middle"); y += 22
for i, s in enumerate(("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")): d.text(45 + i * 52, y + 12, s, 13.5, 1, NAVY, 50, "middle")
for n in range(1, 32): c = (n + 2) % 7; r = (n + 2) // 7; x, q = 20 + c * 52, y + 22 + r * 40; d.add(R(x, q, 50, 37, GOLD if n == 18 else WHITE, 0, "#b8c0ca", 1)); d.text(x + 25, q + 24, str(n), 15.5, 1 if n in (17, 18) else 0, NAVY, 40, "middle")
x, q = 20 + 5 * 52, y + 22 + 2 * 40; d.add(f'<ellipse cx="{x+25}" cy="{q+18.5:g}" rx="22" ry="17" fill="none" stroke="{RED}" stroke-width="2.4"/>')
y += 240; d.text(20, y, "\u201cJoin us this Sunday 17th\u201d", 16, 1, RED, 350); end(d, y + 18, "The 17th is a Saturday. The Sunday is the 18th.")

d = D("replace-all", "Replace all: Rev \u2192 Revd"); y = d.y + 18
for a, m, b, r, ok in (("", "Rev", ". Okon", "Revd Okon", 1), ("", "Rev", "elation", "Revdelation", 0), ("", "rev", "erence", "revderence", 0), ("p", "rev", "ent", "prevdent", 0)):
    x = 20
    for s, h_ in ((a, 0), (m, 1), (b, 0)):
        if s:
            ww = width(s, 19, h_)
            if h_: d.add(R(x - 1, y - 17, ww + 2, 24, CREAM))
            d.text(x, y, s, 19, h_, NAVY if h_ else INK, 200); x += ww + 1
    d.arrow(f"M166 {y-6:g}h36"); d.text(216, y, r, 19, 1, NAVY if ok else RED, 160); y += 42
end(d, y - 16, "Only the first was wanted.")

d = D("from-pulpit-to-page", "From pulpit to page"); y = d.y
y = stack(d, y, (("Spoken, 40 minutes", "4,800 words", ((2300, GOLD), (900, STEEL), (1100, WHITE), (500, GREY))), ("Printed", "2,600 words", ((1900, GOLD), (700, STEEL)))), h=44)
end(d, key(d, y + 4, (GOLD, "Teaching"), (STEEL, "Stories"), (WHITE, "Phrases said again"), (GREY, "Calls to the congregation")) - 4)

d = D("before-and-after", "Before and after"); y = d.y
y = bars(d, y, (("Before", 97, STEEL, "97 words"), ("After", 73, GOLD, "73 words")), w=250) + 6
for n, s in (("10", "corrections"), ("4", "questions for the author"), ("0", "facts lost, and none invented")): d.text(52, y + 8, n, 23, 1, NAVY, 60, "end"); d.text(66, y + 6, s, 15.5, 0, INK, 300); y += 36
d.save(y - 16)
