"""Lesson pictures for Writing for Children. Run: python3 scripts/drawings/writing-for-children.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("writing-for-children")

d = D("ada-and-the-goat", "Ada, Ugo and the wrapper"); y = d.y
y = sheet(d, y, "Ada\u2019s goat, Ugo, had eaten Mama\u2019s best wrapper. {h1:Only the corner was left, chewed and green.} / {h2:\u201cWho did this?\u201d} said Mama. / {h3:Ugo looked at the ceiling. / Ada looked at Ugo. / Ugo looked at Ada.} / {h4:Ada took a deep breath} \u2026".replace(" / Ada looked at Ugo. / Ugo looked at Ada.}", "} / {h:Ada looked at Ugo.} / {h:Ugo looked at Ada.}"), 15.5)
end(d, notes(d, y + 6, "Something we can see", "The question", "The joke, in three short steps", "The choice. Turn the page.", size=14.5) - 6)

d = D("which-book-at-which-age", "Which book, at which age?"); y = d.y + 14; X = lambda a: 126 + a * 13.9
H = 6 * 42
for a in range(0, 19, 2): d.add(P(f"M{X(a):g} {y:g}V{y+H:g}", s="#d5dbe2", sw=1)); d.text(X(a), y + H + 18, str(a), 13, 0, INK, 30, "middle")
for i, (n, a, b) in enumerate((("Board books", 0, 3), ("Picture books", 3, 7), ("Early readers", 5, 8), ("Chapter books", 7, 10), ("Middle grade", 8, 12), ("Young adult", 12, 18))):
    q = y + i * 42 + 8; d.text(20, q + 18, n, 13.5, 1, NAVY, 106); d.add(R(X(a), q, (b - a) * 13.9, 26, GOLD if a <= 6 <= b else STEEL, 0, NAVY, 1.1))
d.add(P(f"M{X(6):g} {y-6:g}V{y+H:g}", s=RED, sw=1.6)); d.text(X(9), y + H + 38, "age in years", 13, 0, MUTED, 120, "middle")
end(d, y + H + 62, "The red line is a child of six.")

d = D("how-much-danger-is-peter-in", "How much danger is Peter in?"); y = d.y + 18
v = (6, 24, 74, 98, 60, 88, 36, 66, 82, 5)
q, X, Y = line(d, y, tuple((i + 1, n) for i, n in enumerate(v)), [(i, str(i)) for i in range(1, 11)], 180, (.6, 10.4), (0, 104), ((97, "danger"), (6, "safety")), x0=70)
y = q + 4
for a in (("1", "at home"), ("6", "\u201cKertyschoo!\u201d")), (("2", "under the gate"), ("7", "\u201clippity\u2013lippity\u201d")), (("3", "\u201cStop thief!\u201d"), ("8", "\u201cscr-r-ritch\u201d")), (("4", "in the net"), ("9", "running for the gate")), (("5", "in the can"), ("10", "in bed, with tea")):
    for x, (n, s) in zip((20, 206), a): d.text(x, y, n, 14.5, 1, OCHRE, 30); d.text(x + 26, y, s, 14.5, 0, INK, 160)
    y += 25
end(d, y - 2)

d = D("the-wrong-way", "The wrong way"); y = d.y; H = 196
d.add(R(20, y, 360, H, MIST, 0, NAVY, 1.4) + P(f"M262 {y}C250 {y+40} 270 {y+70} 262 {y+110}S246 {y+170} 236 {y+H}H380V{y}z", "#efe9d8", NAVY, 1.2) + P(f"M20 {y+20}H64C78 {y+46} 66 {y+76} 74 {y+106}S60 {y+168} 58 {y+H}H20z", "#efe9d8", NAVY, 1.2))
d.add(C(256, y + 132, 6, NAVY)); d.text(270, y + 150, "Joppa", 14.5, 1, NAVY, 80); d.add(C(350, y + 38, 6, GOLD, NAVY)); d.text(344, y + 24, "Nineveh", 14.5, 1, NAVY, 90, "middle"); d.add(C(62, y + 110, 6, RED, NAVY)); d.text(54, y + 134, "Tarshish", 13.5, 1, NAVY, 80, "middle")
d.arrow(f"M264 {y+124}L340 {y+48}", 1); d.arrow(f"M246 {y+128}C190 {y+84} 130 {y+84} 74 {y+106}"); d.text(158, y + 76, "Jonah paid to go here", 13.5, 0, INK, 160, "middle"); d.text(374, y + 92, "God said: go here", 13.5, 0, INK, 62, "end"); d.text(160, y + 170, "the Great Sea", 13.5, 0, MUTED, 140, "middle")
end(d, y + H + 22, "Not to scale. Tarshish was probably in Spain; nobody is certain.")

d = D("ninety-and-nine", "Ninety and nine"); y = d.y + 16
for i in range(100):
    a = i == 66; d.add(C(38 + i % 10 * 36, y + i // 10 * 30, 9 if not a else 10, WHITE if a else STEEL, RED if a else NAVY))
end(d, y + 300, "\u201cWhat man of you, having an hundred sheep, if he lose one of them \u2026\u201d (Luke 15:4)")

d = D("forty-five-minutes", "Forty-five minutes"); y = d.y; k = 7
for n, m, c in (("Welcome and hook", 5, STEEL), ("The Bible story", 10, GOLD), ("Questions", 5, STEEL), ("Activity", 15, CREAM), ("Memory verse", 5, STEEL), ("Prayer and response", 5, STEEL)):
    d.add(R(20, y, 110, m * k, c, 0, NAVY, 1.2)); d.text(75, y + m * k / 2 + 6, str(m), 16, 1, NAVY, 60, "middle"); d.text(146, y + m * k / 2 + 6, n, 15.5, 1 if c == GOLD else 0, NAVY if c == GOLD else INK, 230); y += m * k
end(d, y + 22, "The numbers are minutes.")

d = D("three-cards", "Three cards"); y = d.y + 150
for i, (h, t, a, b, c) in enumerate(((60, "First card", "Dayo", "The goat eats it.", WHITE), (100, "Second card", "Dayo and Amina", "The wind takes it.", WHITE), (150, "Third card", "All of Primary One, and Musa at the door", "It arrives.", GOLD))):
    x = 20 + i * 121; d.add(R(x, y - h, 118, h, c, 0, NAVY, 1.4)); d.text(x + 59, y - h / 2 + 8, str(i + 1), 26, 1, NAVY, 50, "middle")
    d.text(x + 59, y + 24, t, 14.5, 1, NAVY, 116, "middle"); d.text(x + 59, y + 46, a, 13.5, 0, INK, 108, "middle"); d.text(x + 59, y + 112, b, 14, 1, OCHRE if c == GOLD else RED, 114, "middle")
end(d, y + 134)

d = D("crunch-crunch-crunch", "Crunch, crunch, crunch"); y = d.y + 40
xs = 26
for ws in ((("The", 0), ("goat", 1), ("ate", 0), ("Ma-", 1), ("ma\u2019s", 0), ("yam", 1), ("for", 0), ("lunch.", 1)), (("Crunch,", 1), ("crunch,", 1), ("crunch!", 1))):
    st = 45 if len(ws) > 3 else 110; x0 = 40 if len(ws) > 3 else 70
    for i, (w, b) in enumerate(ws):
        x = x0 + i * st; d.add(C(x, y, 9 if b else 3.5, GOLD if b else WHITE, NAVY)); d.text(x, y + 34, w, 16 if b else 14.5, b, NAVY if b else INK, 90, "middle")
    d.text(20, y + 62, f"{sum(b for _, b in ws)} beats", 13.5, 0, MUTED, 100); y += 122
end(d, y - 40)

d = D("count-the-mouthfuls", "Count the mouthfuls"); y = d.y
def syl(y, t, ws):
    d.text(20, y + 6, t, 15, 1, NAVY); y += 18; x = 20
    for w, n in ws:
        b = n * 21
        if x + b > 380: x = 20; y += 50
        for i in range(n): d.add(R(x + i * 21, y, 19, 14, GOLD if n > 2 else STEEL, 0, NAVY, 1))
        d.text(x, y + 30, w, 13, 0, INK, 130); x += max(b, width(w, 13)) + 9
    return y + 58
y = syl(y, "Before: 11 words, 33 syllables", (("Subsequently,", 4), ("the", 1), ("diminutive", 4), ("goat", 1), ("experienced", 4), ("considerable", 5), ("apprehension", 4), ("regarding", 3), ("the", 1), ("impending", 3), ("thunderstorm.", 3)))
y = syl(y + 8, "After: 8 words, 11 syllables", (("The", 1), ("little", 2), ("goat", 1), ("was", 1), ("scared.", 1), ("Thunder", 2), ("was", 1), ("coming.", 2)))
end(d, key(d, y, (GOLD, "A word of three syllables or more")) - 8)

d = D("what-the-picture-knows", "What only the picture knows"); y = d.y + 4
end(d, table(d, y, ("Page", "The words say", "Only the picture says"), (("{b:3}", "\u201cOne morning, Grandma Ronke was not there.\u201d", "An empty stool at the gate."), ("{b:6}", "\u201c\u2026 a goat ate it.\u201d", "There is a corner of blue paper still in its mouth."), ("{b:14}", "\u201cOne for energy,\u201d he said.", "Who the second one is for.")), (20, 70, 232), 14.5) - 6)

d = D("who-was-still-listening", "Who was still looking?"); y = d.y + 14; H = 160; b = y + H; v = (8, 8, 7, 8, 8, 8, 7, 7, 6, 3, 6, 8, 8, 8)
d.add(P(f"M34 {y:g}V{b:g}H384", s=NAVY, sw=1.4)); d.text(28, y + 6, "8", 13, 0, MUTED, 20, "end"); d.text(28, b, "0", 13, 0, MUTED, 20, "end")
for i, n in enumerate(v):
    x = 40 + i * 24.5; h = n / 8 * (H - 4); d.add(R(x, b - h, 19, h, RED if n == 3 else STEEL, 0, NAVY, 1)); d.text(x + 9.5, b + 18, str(i + 1), 12.5, 0, INK, 26, "middle")
d.text(210, b + 38, "spread", 13, 0, MUTED, 80, "middle")
end(d, b + 64, "Eight children, aged four to six. Spread 10 had three long sentences.")

d = D("words-on-each-spread", "Words on each spread"); y = d.y + 22; H = 190; b = y + H; v = [10, 11, 7, 9, 22, 4, 23, 23, 20, 2, 8, 4, 33, 24]
d.add(P(f"M22 {b:g}H384", s=NAVY, sw=1.4))
for i, n in enumerate(v):
    x = 26 + i * 25.5; h = n / max(v) * (H - 10); d.add(R(x, b - h, 20, h, GOLD if i in (5, 9) else STEEL, 0, NAVY, 1)); d.text(x + 10, b - h - 6, str(n), 13, 1, NAVY, 30, "middle"); d.text(x + 10, b + 18, str(i + 1), 13, 0, INK, 26, "middle")
for i in (5, 11): d.add(P(f"M{23.3+i*25.5:g} {b+26:g}V{b+44:g}", s=RED, sw=2)); d.text(23.3 + i * 25.5, b + 60, "turn", 13.5, 1, RED, 40, "middle")
end(d, b + 84, "At the red marks, a question waits for the page to turn.")
