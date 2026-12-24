"""Lesson pictures for Newsletter Writing. Run: python3 scripts/drawings/newsletter-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *
import lesson_charts as L

course("newsletter-writing")

d = D("a-year-of-letters", "A year of letters"); y = d.y + 4
def env(x, q): d.add(R(x, q, 22, 15, GOLD, 0, NAVY, 1.2)); d.add(P(f"M{x:g} {q:g}l11 8.5l11 -8.5", s=NAVY, sw=1.2))
for t, sent in (("When somebody remembers", {0: 2, 1: 1, 10: 1}), ("On the first of every month", {i: 1 for i in range(12)})):
    d.text(20, y + 6, t, 15, 1, NAVY); y += 18
    for i, m in enumerate("JFMAMJJASOND"):
        d.add(R(20 + i * 30, y, 30, 54, WHITE, 0, "#b8c0ca", 1)); d.text(35 + i * 30, y + 71, m, 13, 0, MUTED, 30, "middle")
        for k in range(sent.get(i, 0)): env(24 + i * 30, y + (20 if sent[i] == 1 else 8 + k * 23))
    y += 102
end(d, y - 6, "Four letters, and twelve.")

d = D("a4-on-a-phone", "A4 on a phone"); y = d.y; k = 1.08; W, H = 210 * k, 297 * k; w, h = 68 * k, 96.2 * k
def pg(x, q, s):
    d.add(R(x, q, 210 * s, 297 * s, WHITE, 0, NAVY, 1.4)); d.add(R(x + 14 * s, q + 14 * s, 182 * s, 22 * s, NAVY))
    for c in range(3):
        for i in range(30):
            if c == 1 and 6 <= i < 15: continue
            d.add(R(x + (14 + c * 62) * s, q + (46 + i * 8) * s, (54 if i % 7 != 6 else 34) * s, 3 * s, GREY))
        if c == 1: d.add(R(x + 76 * s, q + 93 * s, 54 * s, 68 * s, STEEL))
pg(20, y, k); X = 290
d.add(R(X - 5, y + 40, w + 10, 158 * k, WHITE, 9, NAVY, 2.4)); d.add(R(X, y + 54, w, 138 * k, MIST)); pg(X, y + 76, 68 / 210 * k)
d.text(20, y + H + 22, "210 mm wide", 14, 1, NAVY, 200); d.text(X + w / 2, y + 40 + 158 * k + 24, "68 mm wide", 14, 1, NAVY, 120, "middle")
end(d, y + H + 44, "11-point type on paper looks like 3.6-point type on the phone.")

d = D("seven-days-before", "Seven days before"); y = d.y + 4; X = lambda n: 40 + (7 - n) * 45
d.add(R(20, y, 325, 26, STEEL, 0, NAVY, 1.2)); d.text(182, y + 18, "Collecting, all month", 14, 1, NAVY, 300, "middle"); y += 70
d.add(P(f"M40 {y:g}H362", s=NAVY, sw=2))
for n in range(8):
    on = n in (7, 3, 2, 0); d.add(C(X(n), y, 8 if on else 4, GOLD if on else WHITE, NAVY)); d.text(X(n), y - 16, str(n), 15 if on else 12.5, 1 if on else 0, NAVY if on else MUTED, 30, "middle")
y += 38
for n, a, b in ((7, "The draft is written", "By one person, from the file"), (3, "Somebody else checks it", "Names, dates, sums, permission"), (2, "Layout, and a test", "On an old phone and a new one"), (0, "It is sent", "Same day, same hour, every month")):
    d.text(40, y + 4, str(n), 18, 1, OCHRE, 40, "middle"); d.text(66, y, a, 15, 1, NAVY, 310); d.text(66, y + 19, b, 14, 0, INK, 310); y += 46
end(d, y - 2, "The numbers are days before sending.")

d = D("musa-in-five-parts", "Musa, in five parts"); y = d.y
y = sheet(d, y, "{h1:Musa sat at the edge of the crowd in Kuje on 15 March, arms folded.} \u2026 As Pastor Danjuma spoke about the prodigal son, {h3:Musa\u2019s arms dropped.} Afterwards he asked, {h2:\u201cCan a man who has done what I have done come home?\u201d} He prayed with our team that evening. {h4:He has since joined a Bible study} near his home. \u2026 {h5:He asked for your prayers} as he rebuilds his relationship with his father.", 15)
end(d, notes(d, y + 6, "Person and place", "What he needed", "The turning point", "The outcome, so far", "The reader\u2019s part") - 6)

d = D("two-honest-looking-charts", "Two honest-looking charts"); y = d.y + 6; H = 200
for x, t, lo, c in ((20, "Scale begins at 195", 195, RED), (212, "Scale begins at 0", 0, ROYAL)):
    d.text(x, y + 4, t, 14, 1, c, 180); b = y + 30 + H; d.add(P(f"M{x+4:g} {y+22:g}V{b:g}H{x+166:g}", s=NAVY, sw=1.4))
    for i, (m, v) in enumerate((("Jan", 200), ("Feb", 206), ("Mar", 212))):
        h = (v - lo) / (215 - lo) * H; q = x + 14 + i * 51; d.add(R(q, b - h, 42, h, c if 0 else STEEL, 0, NAVY, 1.1)); d.text(q + 21, b - h - 7, str(v), 14, 1, NAVY, 50, "middle"); d.text(q + 21, b + 18, m, 13, 0, INK, 50, "middle")
end(d, y + 30 + H + 40, "Patients in three months. The figures are the same.")

d = D("the-letter-in-words", "The letter, in words"); y = d.y
end(d, bars(d, y, (("Greeting", 29), ("Lead story: eleven uniforms", 276, GOLD), ("Three pieces of news", 87), ("Please pray", 47), ("Thank you, and the money", 35), ("One thing you can do", 23))), "Number of words in each part.")

d = D("third-john-in-parts", "3 John, in parts"); y = d.y
end(d, bars(d, y, (("Greeting, and joy at good news (1\u20134)", 69, GOLD), ("Thanks, and one request (5\u20138)", 67, GOLD), ("The trouble (9\u201310)", 59), ("A good example to follow (11\u201312)", 54), ("\u201cFace to face\u201d, and goodbye (13\u201314)", 45))), "Number of words, with the verses.")

d = D("forty-words-no-date", "Where is the date?"); y = d.y; L.STYLE["m"] = ("#aeb6c0", 0)
y = sheet(d, y, "{m:There will be a very important} {b:meeting} {m:of all members of the} {b:Men\u2019s Fellowship} {m:which will be holding soon in the} {b:church premises.} {m:All men are hereby enjoined to attend without fail as important issues will be discussed.}", 15.5)
d.text(20, y + 6, "What a man still needs to know", 14.5, 1, NAVY); y += 32
for s in ("Which day?", "What time?", "Which room?", "What is it about?"): d.add(R(20, y - 13, 15, 15, WHITE, 0, RED, 1.6)); d.text(46, y, s, 15, 0, INK, 250); y += 27
end(d, y - 6)

d = D("four-steps-for-hard-news", "Hard news, in four steps"); y = d.y
y = sheet(d, y, "From next term, {h1:school fees will rise from \u20a685,000 to \u20a695,000 per term.} This covers {h2:higher costs for diesel, books and staff salaries,} which have risen sharply this year. Families facing difficulty can speak to the bursar about {h3:paying in two instalments.} If you have questions, please contact the school office or {h4:attend the parents\u2019 forum on 3 May.}", 15)
end(d, notes(d, y + 6, "The news, first", "The reason", "What it means for you, and what help there is", "Where to ask") - 6)

d = D("an-inbox", "Five in the inbox"); y = d.y; W = 358
d.add(R(20, y, 360, 5 * 76, WHITE, 0, NAVY, 1.6))
for i, (f, s, p) in enumerate((("info@gcowerri", "Newsletter, March", "Having trouble viewing this email? Cl\u2026"), ("The Ola Family", "Amina read Mark\u2019s Gospel aloud", "Plus three prayer points, and news of\u2026"), ("ADMIN", "URGENT!!! PLEASE READ", "Dear valued member, kindly be info\u2026"), ("Tabitha Sewing Room", "Eleven uniforms by the end of\u2026", "Plus a sewing machine we should nev\u2026"), ("no-reply", "Update No. 14 of the Second Qua\u2026", "This is an automated message. Do n\u2026"))):
    q = y + i * 76
    if i: hline(d, 20, q, 380, "#b8c0ca", 1)
    d.text(36, q + 24, f, 15.5, 1, NAVY, 330); d.text(36, q + 44, s, 14.5, 0, INK, 340); d.text(36, q + 63, p, 13, 0, MUTED, 340)
end(d, y + 5 * 76 + 22, "Sender, subject, preview. That is all you have to go on.")

d = D("a-sign-up-sheet", "A sign-up sheet"); y = d.y
y = sheet(d, y, "{h1:Monthly prayer letter from the Ola family:} {h2:one email a month with stories and prayer points.} {h3:We\u2019ll never share your details.} {h4:Unsubscribe any time.}", 15.5)
for x, s in ((20, "Name"), (150, "Email"), (338, "Yes")): d.text(x, y, s, 13.5, 1, NAVY, 120)
y += 8
for i in range(4): hline(d, 20, y, 380, NAVY if not i else "#aab4c0", 1.2 if not i else 1); d.add(R(344, y + 9, 15, 15, WHITE, 0, NAVY, 1.2)) if i < 3 else None; y += 33
end(d, notes(d, y - 4, "Who is writing", "What you will get, and how often", "What happens to your address", "The way out") - 6)

d = D("replies-to-eight-issues", "Replies to eight issues"); y = d.y + 8; H = 190; b = y + H
d.add(P(f"M34 {y:g}V{b:g}H380", s=NAVY, sw=1.4))
for i, (v, c) in enumerate(((1, STEEL), (7, GOLD), (0, STEEL), (9, GOLD), (6, GOLD), (1, STEEL), (0, STEEL), (11, GOLD))):
    h = v / 12 * H; x = 44 + i * 42; d.add(R(x, b - h, 32, h, c, 0, NAVY, 1.1)) if v else None; d.text(x + 16, b - h - 7, str(v), 14.5, 1, NAVY, 40, "middle"); d.text(x + 16, b + 18, str(i + 1), 13, 0, INK, 30, "middle")
d.text(207, b + 38, "issue", 13, 0, MUTED, 80, "middle")
end(d, key(d, b + 66, (GOLD, "Opened with a student\u2019s story"), (STEEL, "Opened with a list of events")) - 14)
