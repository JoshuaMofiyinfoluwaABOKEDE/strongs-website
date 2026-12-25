"""Lesson pictures for Copyright Basics. Run: python3 scripts/drawings/copyright-basics-for-every-writer.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("copyright-basics-for-every-writer")

d = D("what-is-inside", "From fact to words"); y = d.y + 6
for i, (h, s, f, n) in enumerate((("Facts", "the school was built in 1962", WHITE, "free"), ("The idea", "a teacher finds a lost pupil", MIST, "free"), ("The detailed plan", "scene by scene", STEEL, "take care"), ("The words", "\u201cShe had written his name in the register for eleven days\u2026\u201d", GOLD, "protected"))):
    X = 20 + i * 20; W = 360 - i * 40; Y = y + i * 62; H = 290 - i * 72 if i < 3 else 92; d.add(R(X, Y, W, H, f, 0, NAVY, 1.4)); d.text(X + 12, Y + 24, h, 15, 1, NAVY, 180); d.text(X + W - 12, Y + 24, n, 14, 1, OCHRE if i < 3 else NAVY, 90, "end"); d.text(X + 12, Y + 45, s, 14, 0, INK, W - 24)
end(d, y + 318, "The outside belongs to everybody. The inside belongs to the person who wrote it.")

d = D("life-plus-seventy", "Life plus seventy years"); y = d.y + 12; X = lambda t: 24 + (t - 1700) * .92
for n, a, b, k in (("Isaac Watts, hymn writer", 1748, 1818, STEEL), ("Thomas Chisholm, hymn writer", 1960, 2030, GOLD), ("A composer who died in 1990", 1990, 2060, GOLD)):
    d.text(20, y + 4, n, 15, 1, NAVY, 300); d.add(R(X(a), y + 14, X(b) - X(a), 26, k, 0, NAVY, 1.2)); L = b > 1900; d.text(X(a) - 8 if L else X(b) + 8, y + 32, f"died {a}; to end of {b}", 13.5, 0, INK, 220, "end" if L else "start"); y += 62
d.add(f'<path d="M{X(2027)} {d.y+4}V{y}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="5 4"/>'); hline(d, 24, y, 384, NAVY, 1.5)
for t in (1700, 1800, 1900, 2000): d.add(P(f"M{X(t)} {y-4}v8", s=NAVY, sw=1.4)); d.text(X(t), y + 22, str(t), 13.5, 0, INK, 50, "middle")
d.text(X(2027) + 2, y + 40, "2027", 14, 1, RED, 60, "middle"); end(d, y + 72, "Bars show the 70 years after death. (The law was different in Watts\u2019s day.) Gold: still protected in 2027.")

d = D("sold-or-lent", "Sold, or lent?"); y = d.y + 14
for i, (h, s) in enumerate((("Assignment", "\u201call rights\u201d"), ("Licence", "\u201cone issue\u201d"))): d.text(216 + i * 114, y, h, 15, 1, NAVY, 110, "middle"); d.text(216 + i * 114, y + 20, s, 14, 0, MUTED, 110, "middle")
y += 34
for s, l in (("This magazine, the June issue", "m"), ("Her own book of articles", "w"), ("A translation into Hausa", "w"), ("A reading on the radio", "w")): d.text(20, y + 22, s, 14.5, 0, INK, 132); [(d.add(R(162 + i * 114, y, 108, 46, STEEL if k == "m" else GOLD, 0, NAVY, 1.2)), d.text(216 + i * 114, y + 28, "magazine" if k == "m" else "writer", 14.5, 1, NAVY, 100, "middle")) for i, k in enumerate(("m", l))]; y += 52
end(d, y + 22, "Who may say yes to each use? It is the same article, and perhaps the same fee.")

d = D("two-uses-weighed", "Two uses on four scales"); y = d.y + 18
d.text(20, y, "likely fair", 14, 1, NAVY, 100); d.text(380, y, "unlikely", 14, 1, RED, 100, "end"); y += 30
for h, a, b, s, t in (("What is it for?", 40, 290, "to discuss the style", "to give a free taste"), ("What kind of work?", 262, 290, "", "a novel: creative"), ("How much?", 62, 322, "a few sentences", "a whole chapter"), ("Will it hurt sales?", 36, 262, "no", "perhaps")):
    d.text(20, y, h, 15, 1, NAVY, 300); hline(d, 20, y + 24, 380, GREY, 2); d.add(C(20 + a, y + 24, 10, GOLD, NAVY)); d.add(C(20 + b, y + 24, 10, RED, NAVY)); s and d.text(20, y + 52, s, 13.5, 0, INK, 170); d.text(380, y + 52, t, 13.5, 0, INK, 170, "end"); y += 82
key(d, y - 14, (GOLD, "the review, with three short quotations"), (RED, "the first chapter, posted online")); end(d, y + 46, "No single scale decides. You weigh all four, and then you ask what the author would say.")

d = D("six-things-in-a-request", "A request that can be answered"); y = d.y
y = sheet(d, y, "{h1:I am the editor of the annual magazine of a Baptist church in Ogbomoso.} We would like to reproduce {h2:a 250-word extract (pages 45\u201346) from Faith in the Furnace,} in our 2027 anniversary magazine: {h3:800 copies, and a PDF on our website for one year.} {h4:It is free to members.} {h5:We will credit it: \u201cUsed by permission.\u201d} {h6:Could you confirm in writing, and on what terms?}", 15)
end(d, notes(d, y + 4, "Who is asking?", "What, exactly?", "Where, how many, how long?", "Is it for sale?", "How will I be named?", "What must I do now?"))

d = D("four-items-on-a-programme", "Harvest thanksgiving, on one sheet"); y = d.y + 4
end(d, table(d, y, ("On the sheet", "Whose?", "So"), (("Psalm 65, KJV", "free in Nigeria", "Print it."), ("\u201cGreat Is Thy Faithfulness\u201d", "writer died in 1960", "Is it in our licence?"), ("A worship song of 2015", "writer is living", "Is it in our licence?"), ("Cover picture, from a search", "somebody\u2019s", "Take our own.")), (20, 160, 276), 14.5), "It took the secretary twenty minutes. She has kept the answers for next year.")

d = D("what-stays-with-you", "What stays with her"); y = d.y + 14
for h, L, f, q in (("Economic rights: sold to the publisher", ("to copy it", "to sell it", "to translate it", "to broadcast it"), STEEL, 2), ("Moral rights: still hers", ("to be named as the author", "to object to changes that harm her name", "not to be named for what she did not write"), GOLD, 1)):
    d.text(20, y, h, 15, 1, NAVY, 360); y += 14
    for i, s in enumerate(L): w = 360 if q == 1 else 177; d.add(R(20 + (i % q) * 183, y, w, 40, f, 0, NAVY, 1.3)); d.text(20 + (i % q) * 183 + w / 2, y + 25, s, 14.5, q == 1, NAVY, w - 10, "middle"); y += 46 if (i % q) == q - 1 else 0
    y += 28
end(d, y, "In some countries moral rights can be waived in a contract. Look for the word before you sign abroad.")

d = D("a-clause-marked", "What one clause gives away"); y = d.y
y = sheet(d, y, "The Writer {h1:assigns} to the Client {h2:all rights, title and interest,} including all copyright, {h3:in all materials,} {h4:worldwide,} {h5:in perpetuity,} and {h6:waives all moral rights.}", 16)
end(d, notes(d, y + 4, "Sold, not lent", "Print, sound, film, translation: everything", "The drafts and notes as well", "In every country", "For ever", "Even your name"), "It may be a fair bargain. Read it aloud before you decide.")

d = D("five-steps-up", "Five steps, from the bottom"); y = d.y + 10
for i, (s, t) in enumerate((("A private message", "kind, and with a date"), ("A formal letter", "with a deadline"), ("A takedown notice", "to the platform or host"), ("Copyright Commission", "a report"), ("A lawyer", "the courts"))):
    Y = y + (4 - i) * 60; X = 20 + i * 34; d.add(R(X, Y, 224, 54, GOLD if i == 0 else MIST, 0, NAVY, 1.3)); d.text(X + 12, Y + 23, f"{i+1}  {s}", 15, 1, NAVY, 210); d.text(X + 30, Y + 43, t, 14, 0, INK, 192)
end(d, y + 330, "Before step 1: save a screenshot with the date and the address, and find proof that the work is yours.")

d = D("link-or-copy", "Who gets the readers?"); y = d.y + 14
for h, ok in (("You send a link", 1), ("You paste the whole article", 0)):
    d.text(20, y, h, 15, 1, NAVY, 300); y += 14; d.add(R(20, y, 128, 74, MIST, 0, NAVY, 1.3)); d.text(84, y + 32, "Your group", 14.5, 1, NAVY, 120, "middle"); d.text(84, y + 53, "200 readers", 14, 0, INK, 120, "middle")
    d.arrow(f"M152 {y+37}H248") if ok else d.add(f'<path d="M152 {y+37}H206" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 5" fill="none"/>')
    not ok and d.add(P(f"M206 {y+28}l16 18m0 -18l-16 18", s=RED, sw=3))
    d.add(R(252, y, 128, 74, GOLD if ok else WHITE, 0, NAVY, 1.3)); d.text(316, y + 32, "Her page", 14.5, 1, NAVY, 120, "middle"); d.text(316, y + 53, "they meet her" if ok else "nobody comes", 14, 0, INK, 120, "middle"); y += 108
end(d, y, "In both, you have been generous. In the first, it was with your own readers. In the second, it was with hers.")

d = D("who-did-what", "Who did what?"); y = d.y + 4
end(d, table(d, y, ("The job", "The tool", "Halima"), (("Outline", "suggested one", "chose and changed it"), ("Research", "\u2013", "two interviews"), ("The text", "\u2013", "every sentence"), ("Headlines", "gave ten ideas", "wrote the final one"), ("The facts", "\u2013", "two sources for each"), ("The client", "\u2013", "told, in writing")), (20, 124, 236), 15), "Six lines in a notebook. If anyone asks in three years\u2019 time, she will not have to remember.")

d = D("twenty-items-audited", "Twenty items on one website"); y = d.y + 8
for s, n, t, f in (("Pictures from a search engine", 12, "replaced by members\u2019 own photographs", GOLD), ("Articles copied whole", 3, "summary and link; one later allowed", GOLD), ("Song lyrics", 4, "removed; titles and links kept", STEEL), ("A published book, as a PDF", 1, "removed", STEEL)): d.text(20, y + 6, s, 15, 1, NAVY, 300); [d.add(R(20 + i * 30, y + 15, 26, 26, f, 0, NAVY, 1.2)) for i in range(n)]; d.text(20, y + 62, t, 14, 0, MUTED, 360); y += 86
key(d, y - 4, (GOLD, "replaced with something better"), (STEEL, "taken away")); end(d, y + 58, "Fifteen of the twenty are now their own work, or a friend\u2019s. The site is better for it.")
