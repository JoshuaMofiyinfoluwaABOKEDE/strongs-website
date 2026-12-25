"""Lesson pictures for Building a Writer's Portfolio. Run: python3 scripts/drawings/building-a-writers-portfolio.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("building-a-writers-portfolio")

d = D("claim-and-proof", "Said, and shown"); y = d.y + 4
end(d, table(d, y, ("The CV says", "The portfolio shows"), (("Excellent writer", "A feature on fish farming, printed in March (page 2)"), ("Good with donors", "A four-page newsletter, sent to 300 people (page 4)"), ("Works fast", "Twelve posts in twelve weeks (page 6)"), ("Bilingual", "One leaflet, in English and in Hausa (page 7)")), (20, 158), 15), "Every line on the right has a page number. That is the whole difference.")

d = D("where-three-things-meet", "Where three things meet"); y = d.y + 100
for a, b, f in ((145, y, GOLD), (255, y, STEEL), (200, y + 96, MIST)): d.add(f'<circle cx="{a}" cy="{b}" r="92" fill="{f}" fill-opacity="0.5" stroke="{NAVY}" stroke-width="1.5"/>')
d.text(106, y - 34, "What you write well", 14.5, 1, NAVY, 84, "middle"); d.text(294, y - 34, "What you\u2019d gladly go on doing", 14.5, 1, NAVY, 84, "middle"); d.text(200, y + 138, "What somebody needs", 14.5, 1, NAVY, 110, "middle")
d.add(R(164, y + 14, 72, 44, WHITE, 0, NAVY, 1.4)); d.text(200, y + 32, "AIM", 15, 1, NAVY, 66, "middle"); d.text(200, y + 50, "HERE", 15, 1, NAVY, 66, "middle")
for n, a, b in ((1, 200, y - 34), (2, 134, y + 66), (3, 266, y + 66)): d.add(C(a, b, 11, WHITE, NAVY)); d.text(a, b + 5, str(n), 13.5, 1, NAVY, 18, "middle")
end(d, notes(d, y + 214, "Nobody needs it yet: a hobby, and a good one", "You do not enjoy it: a job you will leave", "You cannot do it well yet: learn first"))

d = D("quality-and-relevance", "Fifteen pieces, one goal"); y = d.y + 6; X = lambda v: 62 + (v - 1) * 76; Y = lambda v: y + 246 - (v - 1) * 58
d.add(R(X(3.5), y, 380 - X(3.5), Y(3.5) - y, CREAM)); d.add(P(f"M50 {y}V{y+262}H380", s=NAVY, sw=1.5))
for v in range(1, 6): d.text(X(v), y + 282, str(v), 13.5, 0, INK, 20, "middle"); d.text(42, Y(v) + 5, str(v), 13.5, 0, INK, 20, "end")
for a, b in ((4, 4), (4.6, 4.7), (5, 4.1), (4.2, 5), (1.3, 4.8), (2, 4.2), (1.6, 4.0), (4, 2), (4.7, 1.6), (5, 2.5), (4.3, 2.8), (2, 2.2), (1.4, 1.5), (3, 2), (2.6, 3)): d.add(C(X(a), Y(b), 8, GOLD if a > 3.5 and b > 3.5 else STEEL if a > 3.5 else WHITE, NAVY))
d.text(X(1.3) + 14, Y(4.8) - 2, "the favourite poem", 13.5, 0, MUTED, 130); d.text(210, y + 304, "relevant to this reader", 14, 1, NAVY, 240, "middle"); d.text(56, y - 6, "good", 14, 1, NAVY, 60)
key(d, y + 322, (GOLD, "send these"), (STEEL, "relevant but weak: mend them"), (WHITE, "leave at home")); end(d, y + 406)

d = D("eighteen-to-six", "Eighteen strong pieces, six sent"); y = d.y + 6
for i, s in enumerate(("1  Blog post: drip irrigation", "2  Feature: women\u2019s co-ops", "3  Seed company descriptions", "4  Extract: post-harvest losses", "5  Posts, English and Hausa", "6  Guide to a weather app")): d.add(R(20, y + i * 40, 226, 36, GOLD, 0, NAVY, 1.2)); d.text(30, y + 23 + i * 40, s, 14, 1, NAVY, 214)
W = ("poems", "poem, a prize", "union speech", "union speech", "opinion piece", "sermon notes", "film review", "short story", "tribute", "essay", "travel piece", "interview")
for i, s in enumerate(W): d.add(R(258, y + i * 20, 122, 17, MIST, 0, "#9fb0c3", .8)); d.text(266, y + 13 + i * 20, s, 12.5, 0, MUTED, 112)
end(d, y + 266, "All eighteen were good. The reader sells farming technology, and only six could help her decide.")

d = D("five-weeks-of-samples", "Five weeks, six new pieces"); y = d.y + 14; X = lambda w: 142 + (w - 1) * 47.6
[d.text(X(w) + 23.8, y, f"{w}", 14, 1, NAVY, 40, "middle") for w in range(1, 6)]; d.text(20, y, "Week", 14, 1, NAVY, 60); y += 12
[d.add(P(f"M{X(w)} {y}V{y+232}", s="#d5dbe2", sw=1)) for w in range(1, 7)]
for s, a, b, t, f in (("Three blog posts", 1, 3, "her own page", GOLD), ("Sunday school handbook", 2, 5, "with permission", GOLD), ("Parent newsletter", 3, 4, "labelled", STEEL), ("Competition essay", 4, 5, "labelled", STEEL)): d.text(20, y + 26, s, 14.5, 1, NAVY, 118); d.add(R(X(a), y + 10, X(b + 1) - X(a), 36, f, 0, NAVY, 1.3)); d.text(X(a) + 8, y + 33, t, 13.5, 0, INK, X(b + 1) - X(a) - 8); y += 56
end(d, y + 34, "Gold: work for real readers. Blue: samples and entries, each labelled as what it is.")

d = D("may-i-show-it", "May I show it?"); y = d.y + 6
for q, a, r in (("Did I promise to keep it private? Does it hold anyone\u2019s secrets?", "Leave it out.", RED), ("Does somebody else own it, or put their name to it?", "Ask, in writing. No answer means no.", STEEL), ("Did anybody else help to write it?", "Show it, and state your exact part.", GOLD)):
    d.add(R(20, y, 196, 80, WHITE, 0, NAVY, 1.4)); d.text(32, y + 24, q, 14.5, 1, NAVY, 176); d.arrow(f"M218 {y+40}H258"); d.text(238, y + 32, "yes", 13.5, 0, MUTED, 40, "middle"); d.add(R(262, y, 118, 80, r, 0, NAVY, 1.3)); d.text(321, y + 27, a, 14.5, 1, WHITE if r == RED else NAVY, 106, "middle"); d.arrow(f"M60 {y+82}V{y+106}"); d.text(72, y + 100, "no", 13.5, 0, MUTED, 40); y += 110
d.add(R(20, y, 196, 38, GOLD, 0, NAVY, 1.4)); d.text(118, y + 25, "Show it.", 15, 1, NAVY, 180, "middle"); end(d, y + 68, "Removing the names does not cancel a promise. The person would still know herself.")

d = D("six-answers-in-a-note", "Six answers in one short note"); y = d.y
y = sheet(d, y, "{h1:Feature article, 1,100 words,} {h2:for a Christian youth magazine in Enugu.} Brief: {h3:encourage young people to consider careers in agriculture without preaching at them.} {h4:I interviewed three young farmers} and built the article around their stories. {h5:Published in the March issue; the editor invited me to write a follow-up series.} {h6:Headline by the editor.}", 15)
end(d, notes(d, y + 4, "What is it?", "Who was it for?", "What was wanted?", "What did I do?", "What happened?", "What was not mine?"))

d = D("eight-pages", "A portfolio of eight pages"); y = d.y + 6
for i, (s, g) in enumerate((("Cover and contents", 1), ("Best sample, with note", 1), ("Sample 2", 0), ("Sample 3: extract", 0), ("extract, page 2", 0), ("Sample 4", 0), ("Sample 5, strong", 0), ("Bio and contact", 1))):
    a, b = 20 + (i % 4) * 92, y + i // 4 * 164; d.add(R(a, b, 82, 108, GOLD if g else WHITE, 0, NAVY, 1.4)); d.text(a + 41, b + 40, str(i + 1), 24, 1, NAVY, 60, "middle"); [d.add(R(a + 12, b + 58 + k * 10, 58 - (k == 3) * 22, 3, NAVY if g else "#c3ccd6")) for k in range(4)]; d.text(a + 41, b + 126, s, 13.5, g, INK, 88, "middle")
end(d, y + 332, "Gold: the three pages most likely to be opened. Put your best page and your address on them.")

d = D("empty-words", "Seven empty claims"); y = d.y
y = sheet(d, y, "I am a {x:passionate,} {x:highly creative} and {x:result-driven} writer with {x:excellent} communication skills and a {x:proven track record} of success in {x:all areas} of writing. I can write {x:anything.}", 16, head="Strike out what nobody can check")
d.text(20, y + 6, "What is left: \u201cI am a writer. I can write.\u201d", 15, 1, NAVY, 360); y += 30
end(d, table(d, y, ("What replaced it", ""), (("On what?", "farming and food"), ("How long?", "three years"), ("Where?", "Kano, Kaduna and Abuja"), ("In which languages?", "English and Hausa")), (20, 180), 15))

d = D("matching-lines", "What they asked; what she has"); y = d.y + 14
d.text(20, y, "They asked for", 15, 1, NAVY); d.text(236, y, "She has", 15, 1, NAVY); y += 14
L = ("blog posts", "money, simply", "short messages", "weekly deadlines", "radio scripts"); T = ("a note: 12 posts on time", "post on NYSC budgets", "a set of app messages", "explainer on interest", "")
for i, s in enumerate(L): d.add(R(20, y + i * 54, 144, 42, MIST, 0, NAVY, 1.2)); d.text(92, y + 26 + i * 54, s, 14, 1, NAVY, 136, "middle")
for i, s in enumerate(T): d.add(R(236, y + i * 54, 144, 42, GOLD, 0, NAVY, 1.2) if s else f'<rect x="236" y="{y+i*54}" width="144" height="42" fill="{WHITE}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5 4"/>'); s and d.text(308, y + (26 if len(s) < 19 else 18) + i * 54, s, 14, 0, INK, 134, "middle")
for a, b in ((0, 1), (1, 3), (2, 2), (3, 0)): d.add(P(f"M164 {y+21+a*54}L236 {y+21+b*54}", s=NAVY, sw=1.8))
d.add(f'<path d="M164 {y+21+4*54}H236" stroke="{RED}" stroke-width="1.8" stroke-dasharray="5 4"/>')
end(d, y + 296, "For the empty box: say so in one line, and offer the nearest true thing you have.")

d = D("leonardo-by-the-word", "What Leonardo wrote about"); y = d.y + 6
for s, v, c in (("War: nine numbered points", 361, STEEL), ("Opening and closing", 138, MIST), ("Buildings and water", 37, MIST), ("The bronze horse", 35, MIST), ("Sculpture and painting", 30, GOLD)): d.text(20, y + 8, s, 15, c == GOLD, NAVY); d.add(R(20, y + 16, v * .84, 26, c, 0, NAVY, 1.2)); d.text(28 + v * .84, y + 35, str(v), 15, 1, NAVY, 50); y += 60
end(d, y + 6, "Words in the letter as printed below, 601 in all. He wrote for the reader he had.")

d = D("one-follow-up", "Thirty days of good manners"); y = d.y + 96; X = lambda t: 34 + t * 11.4
d.add(R(X(1), y - 14, X(13) - X(1), 28, MIST)); d.add(P(f"M{X(0)} {y}H{X(30)}", s=NAVY, sw=2)); d.text(X(8.2), y - 22, "leave them alone", 13.5, 0, MUTED, 130, "middle")
for t, s, k in ((0, "Pitch, with two samples", GOLD), (14, "One follow-up", GOLD), (28, "Write \u201cno reply\u201d; move on", STEEL)): d.add(C(X(t), y, 10, k, NAVY)); d.text(max(X(t), 58) if t < 28 else X(t) - 10, y + 32, f"Day {t}", 14.5, 1, NAVY, 70, "middle"); d.text(max(X(t), 62) if t < 28 else X(t) - 18, y + 53, s, 14, 0, INK, 104, "middle")
d.add(P(f"M{X(2)-7} {y-7}l14 14m0 -14l-14 14", s=RED, sw=3)); d.add(P(f"M{X(2)} {y-14}V{y-52}", s=RED, sw=1.2)); d.text(X(2) - 14, y - 60, "\u201cJust checking???\u201d", 14, 1, RED, 160)
end(d, y + 126, "If an advertisement gives its own dates, use those instead.")

d = D("a-year-of-upkeep", "A year of upkeep"); y = d.y + 14; X = lambda m: 142 + m * 19.9
[d.text(X(m) + 9, y, s, 13, 1, NAVY, 20, "middle") for m, s in enumerate("JFMAMJJASOND")]; y += 12
for s, t, f in (("After each project", (0, 2, 3, 5, 7, 8, 10), GOLD), ("Every month: links", range(12), STEEL), ("Every quarter: weigh", (2, 5, 8, 11), STEEL), ("Once a year: goal, bio", (11,), NAVY)): d.text(20, y + 16, s, 14.5, f == GOLD, NAVY, 118); [d.add(R(X(m), y, 18, 36, f if m in t else WHITE, 0, "#9fb0c3" if m not in t else NAVY, 1)) for m in range(12)]; y += 48
end(d, y + 20, "Gold means: save the final version, write the note, and ask permission, all in the same week.")
