"""Lesson pictures for Creative Nonfiction and Memoir. Run: python3 scripts/drawings/creative-nonfiction-and-memoir.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("creative-nonfiction-and-memoir")

d = D("basin-and-bible", "Forty years in three sentences"); y = d.y
y = sheet(d, y, "{h1:Every morning for forty years,} my grandmother walked to Itoku market with {h2:a basin of kola nuts on her head} and a Bible wrapped in a scarf at the bottom of the basin. She said {h3:the nuts paid for school fees and the Bible paid for everything else.} When she died in 2019, we found the Bible, its cover held together with {h4:a strip of the same scarf.}", 15)
end(d, notes(d, y + 6, "A habit, not a date", "A picture", "Her own voice", "The scarf comes back, and we feel the years") - 6)

d = D("how-far-can-you-go", "How far can you go?"); y = d.y + 4; y0 = y
for t, c, rows in (("Allowed", STEEL, ("Choosing what to leave out", "Saying what you now think it meant")), ("Allowed, if you tell the reader", CREAM, ("A changed name", "Dialogue rebuilt from memory", "Three years told in one page")), ("Never", WHITE, ("An event that did not happen", "Words that nobody said", "Two people passed off as one"))):
    h = 34 + len(rows) * 25; d.add(R(20, y, 26, h, c, 0, NAVY, 1.2)); red = t == "Never"
    if red: d.add(P(f"M12 {y:g}H388", s=RED, sw=3.4)); d.add("".join(P(f"M20 {y+k:g}l26 -14", s=RED, sw=1) for k in range(20, int(h), 14)))
    d.text(60, y + 22, t, 15.5, 1, RED if red else NAVY, 320); q = y + 46
    for s in rows: d.text(60, q, s, 14.5, 0, INK, 320); q += 25
    y += h + (0 if t == "Allowed" else 10 if not red else 0)
end(d, y + 14)

d = D("plan-of-a-childhood-home", "The house at the end of the road"); y = d.y + 6
W = lambda s, w=3: d.add(P(s, s=NAVY, sw=w)); q = y
d.add(R(20, q, 360, 250, "#f4f6f8", 0, NAVY, 1.2))
d.add(R(40, q + 20, 150, 96, WHITE) + R(190, q + 20, 90, 96, WHITE) + R(40, q + 116, 150, 60, WHITE))
W(f"M40 {q+20}H280V{q+116}H252M220 {q+116}H190V{q+176}H130M96 {q+176}H40z M190 {q+20}V{q+60}M190 {q+92}V{q+116}M40 {q+116}H84M118 {q+116}H190")
d.add(C(326, q + 196, 13, STEEL, NAVY)); d.add(R(190, q + 124, 60, 9, STEEL, 0, NAVY, 1) + R(190, q + 133, 60, 9, STEEL, 0, NAVY, 1))
d.add("".join(P(f"M{x} {q+250}v-14", s=GREY, sw=1.4) for x in range(40, 380, 14) if not 180 < x < 232)); d.text(206, q + 240, "gate", 13, 0, MUTED, 60, "middle")
for n, x, r in ((1, 326, 226), (2, 236, 66), (3, 112, 66), (4, 268, 138), (5, 112, 148)): d.dot(x, q + r, n)
end(d, notes(d, q + 280, "The tap. The quarrels were here.", "The kitchen, and the radio", "The parlour: visitors only", "The back step. Grandmother\u2019s stories.", "The locked room. Nobody ever explained.", size=14.5) - 6)

d = D("three-years-of-fifty", "Three years out of fifty"); y = d.y + 14; X = lambda v: 24 + (v - 1975) / 50 * 352
d.text(20, y, "Draft plan: my whole life", 15, 1, NAVY); y += 14
d.add(R(X(1975), y, 352, 28, STEEL, 0, NAVY, 1.2)); d.text(200, y + 19, "50 years", 14, 1, NAVY, 100, "middle"); y += 62
d.text(20, y, "Focused plan: the village school", 15, 1, NAVY); y += 14
d.add(R(X(1975), y, 352, 28, WHITE, 0, "#b8c0ca", 1) + R(X(1998), y, X(2001) - X(1998), 28, GOLD, 0, NAVY, 1.2)); d.text(X(2001) + 8, y + 19, "3 years", 14, 1, NAVY, 100); y += 28
for v in (1975, 1985, 1995, 2005, 2015, 2025): d.add(P(f"M{X(v):g} {y:g}v6", s=NAVY, sw=1.2)); d.text(min(max(X(v), 36), 366), y + 21, str(v), 12.5, 0, MUTED, 50, "middle")
y = bars(d, y + 58, (("Pages for each year, in a book of 200 pages: whole life", 4, STEEL), ("The village school", 66, GOLD)), 80, h=24)
end(d, y - 4)

d = D("keller-two-selves", "Whose paragraph is it?"); y = d.y; both = CREAM
rows = (("1  The day, and why it matters", 56, NAVY), ("2  On the porch", 122, STEEL), ("3  Lost at sea in a fog", 99, NAVY), ("4  Footsteps", 50, STEEL), ("5  A doll, and finger play", 181, both), ("6  The broken doll", 218, STEEL), ("7  The pump", 137, STEEL), ("8  Sorry for the doll", 105, both), ("9  The first words, and bed", 90, both))
y = bars(d, y, rows, h=18)
end(d, key(d, y + 4, (STEEL, "The child who lived it"), (NAVY, "The writer, looking back"), (both, "Both, in one paragraph")) - 6, "The bars show the number of words.")

d = D("three-orders", "Three ways to order one story"); y = d.y + 8
for t, pts in (("Chronological", (1, 2, 3, 4, 5, 6, 7)), ("Frame", (7, 1, 2, 3, 4, 5, 7)), ("Braided", (5, 1, 5.6, 2.4, 6.2, 4, 6.8))):
    d.text(20, y + 4, t, 15, 1, NAVY); y += 18; H = 96
    X = lambda i: 76 + i * 48; Y = lambda v: y + H - 6 - (v - 1) / 6 * (H - 14)
    d.add(P(f"M58 {y:g}V{y+H:g}H380", s=NAVY, sw=1.3)); d.text(52, y + 12, "now", 12.5, 0, MUTED, 40, "end"); d.text(52, y + H - 2, "then", 12.5, 0, MUTED, 40, "end")
    d.add(P("M" + "L".join(f"{X(i)} {Y(v):.1f}" for i, v in enumerate(pts)), s=ROYAL, sw=2.2))
    for i, v in enumerate(pts): d.add(C(X(i), Y(v), 5, GOLD if v >= 5 and t != "Chronological" else STEEL, NAVY))
    y += H + 32
end(d, y - 12, "Each dot is a scene. Pages run from left to right.")

d = D("who-vouches-for-what", "Who vouches for what?"); y = d.y + 4
end(d, table(d, y, ("In the scene", "How she knows"), (("The colour of the car", "A photograph"), ("What Mother packed", "Mother"), ("The news on the radio", "A newspaper archive"), ("The doll left behind", "{b:Her own memory}"), ("Which day they left", "Brother says one day, Mother another. {b:She gives both.}")), (20, 200), 14.5) - 6)

d = D("two-voices-measured", "Two voices, measured"); y = d.y + 4
for t, ns, chk in (("Borrowed voice", (31,), "Things you could check: none"), ("Honest voice", (17, 5, 26), "Things you could check: a job, a car, four months, the back row, the benediction")):
    d.text(20, y + 4, t, 15.5, 1, NAVY); y += 18
    for n in ns: d.add(R(20, y, n * 9.6, 22, STEEL if t[0] == "B" else GOLD, 0, NAVY, 1.1)); d.text(28 + n * 9.6, y + 16, f"{n} words", 14, 1, NAVY, 90); y += 29
    y = d.text(20, y + 14, chk, 14.5, 0, INK, 350) + 20
end(d, y - 14, "Each bar is one sentence.")

d = D("the-register-and-the-memory", "What he remembered, what was written"); y = d.y + 14; X = lambda v: 60 + (v - 1947) * 46
for t, ev in (("The grandson\u2019s memory", ((1952, "Grandfather founds the church"),)), ("The church register", ((1948, "Six families found the church; his is one of them"), (1952, "He becomes its first elder")))):
    d.text(20, y, t, 15, 1, NAVY); y += 30; d.add(P(f"M30 {y:g}H376", s=NAVY, sw=1.8))
    for v in range(1947, 1954): d.add(P(f"M{X(v)} {y-4:g}v8", s=NAVY, sw=1.2))
    q = y
    for v, s in ev: d.add(C(X(v), y, 8, GOLD, NAVY)); d.text(X(v), y - 14, str(v), 14.5, 1, NAVY, 60, "middle"); q = max(q, d.text(X(v), y + 28, s, 14, 0, INK, 150, "middle"))
    y = q + 26
end(d, y - 24)

d = D("the-path-of-an-essay", "The path of one essay"); y = d.y + 26; H = 210; b = y + H; pts = ((60, 20), (130, 80), (206, 55), (280, 185), (352, 30))
d.text(20, y - 10, "a thought about everyone", 13.5, 0, MUTED, 300); d.text(20, b + 20, "one pot", 13.5, 0, MUTED, 200)
d.add(P(f"M28 {y:g}V{b:g}H384", s=NAVY, sw=1.4) + P(f"M60 {b-20}C90 {b-30} 100 {b-78} 130 {b-80}S180 {b-50} 206 {b-55}S250 {b-190} 280 {b-185}S330 {b-50} 352 {b-30}", s=ROYAL, sw=2.6))
for i, (x, h) in enumerate(pts, 1): d.dot(x, b - h, i)
end(d, notes(d, b + 50, "Opening: a pot with its handle wrapped in cloth", "Exploration: was it stubbornness, or poverty?", "Complication: she uses the new pot once, politely", "Insight: some things are kept for whom they remember", "Return: back to the pot") - 6)

d = D("faith-and-failure", "Faith and failure"); y = d.y + 4
end(d, table(d, y, ("", "Hebrews 11", "An earlier book"), (("{b:Noah}", "prepared an ark (verse 7)", "lay drunk in his tent (Genesis 9:21)"), ("{b:Abraham}", "obeyed, and went out (verse 8)", "said that his wife was his sister (Genesis 12:13)"), ("{b:Sarah}", "judged God faithful (verse 11)", "laughed at the promise (Genesis 18:12)"), ("{b:Moses}", "did not fear the king (verse 27)", "struck the rock twice, in anger (Numbers 20:11)")), (20, 104, 238), 14) - 6)

d = D("an-hour-on-one-bench", "One hour on one bench"); y = d.y + 10; y0 = y; k = 6.6
ev = ((1, "5.31", "Only a broom."), (10, "5.40", "The tea seller lights her stove."), (22, "5.52", "The first conductor: \u201cOre, Ore!\u201d"), (34, "6.04", "Sun on the roofs of the buses."), (43, "6.13", "A woman counts four children on to a bus. She counts them again."), (57, "6.27", "Nobody can hear the broom now. The sweeper is still working."))
d.add(P(f"M96 {y0:g}V{y0+60*k:g}", s=NAVY, sw=2))
for m in range(0, 61, 5): d.add(P(f"M{90 if m%15 else 86} {y0+m*k:g}H96", s=NAVY, sw=1.2))
for m, t, s in ev: d.add(C(96, y0 + m * k, 6, GOLD, NAVY)); d.text(78, y0 + m * k + 5, t, 14.5, 1, NAVY, 60, "end"); d.text(114, y0 + m * k + 5, s, 14.5, 0, INK, 262)
end(d, y0 + 60 * k + 26)

d = D("one-uncle-two-columns", "One uncle"); y = d.y
y = sheet(d, y, "My uncle drank, {r:and when he drank he was cruel, and my mother bore most of it.} He was also the man who {i:carried me on his shoulders to the stream} every Saturday, who {i:taught me to fish,} and who {i:wept at my baptism.} {u:I have never been able to fit these men together,} and I no longer try.", 15.5)
end(d, key(d, y + 8, (RED, "What he did wrong, said plainly"), (ROYAL, "What was also true"), (GOLD, "The writer does not force an answer")) - 6)

d = D("psalm-13-verse-by-verse", "Psalm 13, verse by verse"); y = d.y + 24
q, X, Y = line(d, y, ((1, 25), (2, 12), (3, 34), (4, 22), (5, 78), (6, 95)), [(i, str(i)) for i in range(1, 7)], 170, (.8, 6.2), (0, 100), ((95, "praise"), (10, "sorrow")), x0=66)
d.text(219, q - 6, "verse", 13, 0, MUTED, 80, "middle"); y = q + 22
for n, s in ((1, "\u201cHow long wilt thou forget me, O LORD?\u201d"), (3, "\u201cLighten mine eyes\u201d"), (5, "\u201cBut I have trusted in thy mercy\u201d"), (6, "\u201cI will sing unto the LORD\u201d")): d.text(20, y, str(n), 14.5, 1, OCHRE, 20); d.text(42, y, s, 14.5, 0, INK, 336); y += 25
end(d, y)
