"""Lesson pictures for Writing Devotionals and Articles. Run: python3 scripts/drawings/writing-devotionals-and-articles.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *
import lesson_charts as L

course("writing-devotionals-and-articles")
L.STYLE["g"] = (OCHRE, 1)

d = D("what-are-all-things", "What are \u201call things\u201d?"); y = d.y + 6
for a, b in (("to be abased", "to abound"), ("to be full", "to be hungry"), ("to abound", "to suffer need")):
    w = {"to be abased", "to be hungry", "to suffer need"}
    for x, s in ((20, a), (205, b)): low = s in w; d.add(R(x, y, 175, 46, STEEL if low else CREAM, 0, NAVY, 1.2)); d.text(x + 87.5, y + 29, s, 16, 1, NAVY, 170, "middle")
    y += 58
d.arrow(f"M200 {y-6}V{y+20}"); y = d.text(200, y + 44, "\u201cI can do all things through Christ which strengtheneth me.\u201d", 16.5, 1, NAVY, 340, "middle")
end(d, y + 6, "Philippians 4:12, and then verse 13.")

d = D("how-the-words-are-shared", "How the words are shared"); y = d.y
end(d, bars(d, y, (("Opening: Funmi, after midnight", 29), ("Reflection: what Paul says", 108, GOLD), ("Application: tonight", 29), ("Prayer", 33)), 120, h=26), "Number of words in \u201cWhen You Are Too Tired to Pray\u201d.")

d = D("five-days-in-one-psalm", "Five days in one psalm"); y = d.y + 14; y0 = y
d.text(20, y + 4, "Psalm 46", 16, 1, NAVY)
for i, (v, s) in enumerate((("1\u20133", "a refuge when the earth shakes"), ("4", "a river that makes the city glad"), ("5", "God in the midst of her"), ("9", "he makes wars to cease"), ("10", "be still, and know"))):
    q = y + 40 + i * 46; on = i == 0; d.add(P(f"M40 {y0+14}V{q}H64", s=NAVY if on else GREY, sw=2.2 if on else 1.3)); d.add(R(66, q - 17, 314, 34, CREAM if on else WHITE, 0, NAVY if on else "#b8c0ca", 1.2))
    d.text(100, q + 5, v, 14.5, 1, OCHRE, 60, "middle"); d.text(134, q + 5, s, 14.5, 1 if on else 0, NAVY if on else INK, 244)
end(d, y + 40 + 4 * 46 + 42, "For readers who are afraid of the news: verses 1 to 3.")

d = D("sixty-six-books-by-kind", "Sixty-six books, by kind"); y = d.y + 8
for n, k, c in (("Law and history", 17, STEEL), ("Poetry and wisdom", 5, GOLD), ("Prophets", 17, STEEL), ("Gospels and Acts", 5, GOLD), ("Letters", 21, STEEL), ("Vision (Revelation)", 1, GOLD)):
    d.text(20, y + 5, n, 14.5, 1, NAVY, 250); d.text(380, y + 5, str(k), 14.5, 1, NAVY, 40, "end")
    d.add("".join(R(20 + i * 17.1, y + 12, 14, 20, c, 0, NAVY, 1) for i in range(k))); y += 54
end(d, y - 8, "One box is one book.")

d = D("a-week-of-applications", "Two weeks of applications"); y = d.y + 12
rows = ("Believe", "Worship", "Repent", "Act", "Rest")
for t, m in (("A tiring week", (3,) * 7), ("A week with room to breathe", (0, 3, 1, 2, 4, 3, 0))):
    d.text(20, y + 4, t, 15, 1, NAVY); y += 16
    for r, n in enumerate(rows):
        d.text(20, y + 20 + r * 28, n, 14, 0, INK, 80)
        for i in range(7): d.add(R(104 + i * 39, y + 2 + r * 28, 37, 26, GOLD if m[i] == r else WHITE, 0, "#b8c0ca" if m[i] != r else NAVY, 1))
    for i, s in enumerate("MTWTFSS"): d.text(122.5 + i * 39, y + 158, s, 13, 0, MUTED, 20, "middle")
    y += 194
end(d, y - 24)

d = D("seventy-two-words", "The Lord\u2019s Prayer, in words"); y = d.y
end(d, bars(d, y, (("Our Father, and his name", 10), ("His kingdom, and his will", 14), ("Bread", 7, GOLD), ("Forgiveness", 10), ("Temptation and evil", 10), ("Praise", 15)), 18, h=20), "Matthew 6:9\u201313, King James Version.")

d = D("from-fear-to-love", "From fear to love, in seven days"); y = d.y + 20
q, X, Y = line(d, y, ((1, 34), (2, 24), (3, 28), (4, 54), (5, 14), (6, 74), (7, 97)), [(i, str(i)) for i in range(1, 8)], 180, (.7, 7.3), (0, 102), ((96, "love"), (8, "fear")), x0=56)
d.text(214, q - 6, "day", 13, 0, MUTED, 80, "middle")
end(d, notes(d, q + 24, "He holds your hand (Isaiah 41)", "Fear and faith together (Psalm 56)", "Tomorrow\u2019s trouble (Matthew 6)", "Courage (Joshua 1)", "Asleep in the boat (Mark 4)", "Not a spirit of fear (2 Timothy 1)", "Perfect love (1 John 4)", size=14.5) - 6)

d = D("she-we-you-i", "She, we, you, I"); y = d.y
y = sheet(d, y, "Funmi finally got the baby to sleep. {r:She} knelt by the bed to pray and found {r:she} had no words at all. / / When {i:we} do not know what to pray, the Spirit prays in {i:us} and for {i:us.} / / Tonight, if {g:you} are too tired for long prayers, try this \u2026 / / Father, thank You that {b:my} weakness does not stop You. When {b:I} have no words, let Your Spirit pray in {b:me.}", 15, 1.5)
end(d, key(d, y + 8, (RED, "She: somebody else, over there"), (ROYAL, "We: all of us"), (OCHRE, "You: tonight"), (NAVY, "I: now I am praying")) - 6)

d = D("how-long-in-each-place", "How long, in each place?"); y = d.y + 10; k = 352 / 1500
for v in (0, 500, 1000, 1500): d.add(P(f"M{20+v*k:g} {y}V{y+262}", s="#d5dbe2", sw=1)); d.text(min(20 + v * k, 372) if v else 26, y + 280, f"{v:,}", 13, 0, MUTED, 60, "middle")
for n, a, b in (("WhatsApp message", 100, 250), ("Reading-plan notes", 150, 400), ("Family devotional", 200, 400), ("Booklet or app", 250, 450), ("Long devotional essay", 800, 1500)):
    d.add(R(20 + a * k, y + 16, (b - a) * k, 24, GOLD if a < 800 else STEEL, 0, NAVY, 1.1)); d.text(20, y + 10, n, 14, 1, NAVY, 220) ; d.text(28 + b * k if b < 1400 else 20 + a * k - 8, y + 33, f"{a:,}\u2013{b:,}", 14, 0, INK, 110, "start" if b < 1400 else "end"); y += 52
end(d, y + 44, "Words.")

d = D("what-do-you-have", "What do you have?"); y = d.y + 4
end(d, table(d, y, ("Kind", "On your desk", "The reader gets"), (("{b:Teaching}", "Three passages about bribes", "Understanding"), ("{b:Feature}", "A person, her consent, and the facts checked", "Someone to remember"), ("{b:How-to}", "Five steps that you have tried", "Something to do on Monday")), (20, 108, 256), 14.5) - 6)

d = D("a-thousand-words-shared-out", "A thousand words, shared out"); y = d.y; k = .33
for n, v, s, c in (("Opening", 100, "a misunderstanding", STEEL), ("Thesis", 40, "one sentence", GOLD), ("Section 1", 250, "the main passage", MIST), ("Section 2", 250, "the wider Bible", MIST), ("Section 3", 250, "two mistakes answered", MIST), ("Conclusion", 110, "so what?", STEEL)):
    h = max(v * k, 20); d.add(R(20, y, 80, h, c, 0, NAVY, 1.2)); d.text(60, y + h / 2 + 5.5, str(v), 14.5, 1, NAVY, 60, "middle"); d.text(114, y + h / 2 + 5, n, 14.5, 1, NAVY, 100); d.text(218, y + h / 2 + 5, s, 14, 0, INK, 170); y += h
end(d, y + 8)

d = D("three-kinds-of-sentence", "Three kinds of sentence"); y = d.y
y = sheet(d, y, "The collapse of the Owode market bridge, {i:which killed six traders last week,} was the result of {g:repairs that were budgeted for and never done,} according to the state\u2019s own audit report. {r:Christians should join the call for a public inquiry,} not out of anger, but because \u2018the LORD loveth judgment\u2019 \u2026", 15.5)
end(d, key(d, y + 8, (ROYAL, "Fact: it can be checked"), (OCHRE, "Interpretation: it needs a source"), (RED, "Opinion: it needs reasons")) - 6)

d = D("what-fits-on-the-phone", "What fits on the phone"); y = d.y
d.add(R(20, y, 360, 4 * 72 + 34, WHITE, 0, NAVY, 1.6) + R(32, y + 10, 336, 24, MIST, 0, "#b8c0ca", 1)); d.text(42, y + 27, "how to forgive someone", 14, 0, INK, 300)
for i, (h, s) in enumerate((("An In-Depth Biblical and Theological Expo\u2026", "Expo-what?"), ("Some Important Lessons That Every Belie\u2026", "About what?"), ("A Message to the Youth of This Generatio\u2026", "What message?"), ("How to Forgive Someone Who Hurt You", "This one."))):
    q = y + 42 + i * 70; on = i == 3
    if on: d.add(R(20, q, 360, 72, CREAM, 0, NAVY, 1.2))
    else: hline(d, 20, q + 70, 380, "#b8c0ca", 1)
    d.text(34, q + 28, h, 14.5, 1, NAVY if on else ROYAL, 344); d.text(34, q + 52, s, 14, 0, INK if on else MUTED, 300)
end(d, y + 4 * 72 + 48)

d = D("cutting-from-the-top", "Cutting from the top"); y = d.y; k = 300 / 1800
for n, v, cut in (("The draft", 1800, 0), ("Out: a whole side issue", 1450, 350), ("Out: the third example", 1240, 210), ("Out: things said twice", 1110, 130), ("Sentences trimmed", 1000, 110)):
    y = d.text(20, y + 6, n, 14.5, 1, NAVY, 300) - 9; d.add(R(20, y, v * k, 24, GOLD if v == 1000 else STEEL, 0, NAVY, 1.1))
    if cut: d.add(R(20 + v * k, y, cut * k, 24, WHITE, 0, RED, 1.2)); d.text(28 + (v + cut) * k, y + 17, f"\u2212{cut}", 14, 0, RED, 60)
    d.text(12 + v * k, y + 17, f"{v:,}", 14, 1, NAVY, 60, "end"); y += 44
end(d, y - 6)
