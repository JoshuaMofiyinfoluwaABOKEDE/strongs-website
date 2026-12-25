"""Lesson pictures for Sentence Style. Run: python3 scripts/drawings/sentence-style-variety-rhythm-emphasis-and-elegance.py"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("sentence-style-variety-rhythm-emphasis-and-elegance")
split = lambda t: [len(s.split()) for s in re.split(r"(?<=[.!?])\s+", t.strip())]


def across(d, y, ns, gold=(), k=7.2, h=15):
    """One horizontal bar for each sentence."""
    for i, n in enumerate(ns): g = i in gold; d.add(R(20, y, n * k, h, GOLD if g else STEEL, 0, NAVY, 1)); d.text(26 + n * k, y + h - 2.5, str(n), 13, 1, NAVY, 40); y += h + 6
    return y


def upright(d, y, ns, gold=(), k=3.4, H=130):
    """One upright bar for each sentence, standing on a line."""
    w = min(40, 340 / len(ns) - 8)
    for i, n in enumerate(ns): x = 24 + i * (w + 8); d.add(R(x, y + H - n * k, w, n * k, GOLD if i in gold else STEEL, 0, NAVY, 1)); d.text(x + w / 2, y + H - n * k - 6, str(n), 13.5, 1, NAVY, 40, "middle")
    hline(d, 20, y + H, 380, NAVY, 1.4); return y + H


d = D("two-announcements", "The same news, twice"); y = d.y + 6
A = split("The outreach went well. Many people attended. Some people gave their lives to Christ. We thank God. We thank the volunteers. We will hold another outreach next month."); B = split("The outreach went well. Over three hundred people came to the village square in Ilora, and forty-two gave their lives to Christ. We thank God for the harvest, and we thank every volunteer who carried chairs, sang, prayed and counselled until dark. Next month, we go again.")
d.text(20, y + 6, "Flat", 15, 1, NAVY); y = across(d, y + 16, A, (), 13) + 18; d.text(20, y + 6, "Styled", 15, 1, NAVY); y = across(d, y + 16, B, (len(B) - 1,), 13)
end(d, y + 14, "Words in each sentence. The short one at the end is loud because of the two before it.")

d = D("the-sound-of-seven-sentences", "What does the page sound like?"); y = d.y + 6
A = split("We arrived in the village at noon. The people welcomed us warmly. The chief gave us a place to stay. We held a meeting in the evening. Many people came to the meeting. We preached the gospel to them. Some of them believed."); B = split("We arrived at noon, dusty from the three-hour drive, and the people of the village met us with songs, kola nut and a mat in the shade of the chief\u2019s compound. That evening, more than two hundred gathered under the mango trees to hear the gospel. Some laughed. Some walked away. But fourteen stayed behind to pray, and three of them are now in our discipleship class.")
d.text(20, y + 6, "Before: a drip from a tap", 15, 1, NAVY); y = upright(d, y + 26, A, (), 3.4, 50) + 40
d.text(20, y + 6, "After: a road with hills", 15, 1, NAVY); y = upright(d, y + 26, B, (2, 3), 3.4, 122)
end(d, y + 28, "Words in each sentence. \u201cSome laughed. Some walked away.\u201d Four hills would not have shown them to us so well.")

d = D("seven-front-doors", "Which door do you use?"); y = d.y
y = sheet(d, y, "{r:The} principal \u2026 / {r:The} athletes \u2026 / {r:The} judges \u2026 / {r:The} races \u2026 / {r:The} Blue House \u2026 / {r:The} Red House \u2026 / {r:The} Green House \u2026", 15.5, 1.45, head="Before: seven sentences")
y = sheet(d, y, "{b:The principal opened} \u2026 / {h:By ten,} the judges \u2026 / {h:Although Blue House took} \u2026", 15.5, 1.45, head="After: three")
end(d, y, "All seven doors were the same door. Now we come in by a person, by a clock and by a quarrel.")

d = D("where-the-voice-falls", "Where does the voice fall?"); y = d.y + 26
for ps, g in ((("The ", 0, "grass", 1, " ", 0, "with", 1, "ereth,", 0), 0), (("the ", 0, "flow", 1, "er ", 0, "fad", 1, "eth:", 0), 0), (("but the ", 0, "word", 1, " of our ", 0, "God", 1), 0), (("shall ", 0, "stand", 1, " for ", 0, "ev", 1, "er.", 0), 1)):
    x = 24
    for s, b in zip(ps[::2], ps[1::2]):
        z = 21; w = width(s, z, b)
        if b: d.add(R(x - 1, y + 7, w + 2, 5, GOLD if g else DEEP))
        if s.strip(): d.text(x + (len(s) - len(s.lstrip())) * z * .27, y, s, z, b, NAVY if b else INK, 380)
        x += w
    y += 48
end(d, y - 8, "Isaiah 40:8. Two beats, two beats, two beats, two beats. Then a full stop on \u201cever\u201d, and nothing after it.")

d = D("when-does-the-point-arrive", "When does the point arrive?"); y = d.y + 6
A = "I gave my life to Christ at a crusade in Ogbomoso in 2015, at the end of years of searching, on the third time my friend invited me, on a night I had almost decided to stay at home.".split(); B = "After years of searching, after many disappointments, after my friend had invited me three times and I had refused twice, I gave my life to Christ at a crusade in Ogbomoso in 2015.".split()
for h, ws, s in (("Cumulative", A, "At once. Then the memories come."), ("Periodic", B, "Last. We have been made to wait, as he did.")):
    k = next(i for i in range(len(ws)) if ws[i:i+3] == ["I", "gave", "my"]); d.text(20, y + 6, h, 15, 1, NAVY); y += 18
    for i in range(len(ws)): d.add(R(20 + i % 17 * 21.3, y + i // 17 * 21.3, 18, 18, GOLD if k <= i < k + 6 else MIST, 0, NAVY, .9))
    y += (len(ws) - 1) // 17 * 21.3 + 40; d.text(20, y, s, 14, 0, INK); y += 34
end(d, y - 4, "Gold: \u201cI gave my life to Christ\u201d.")

d = D("twenty-eight-times", "Twenty-eight times"); y = d.y + 14
d.text(190, y, "a time to \u2026", 14, 0, MUTED, 150, "end"); d.text(210, y, "and a time to \u2026", 14, 0, MUTED, 160); y += 10; y0 = y
for a, b in (("be born", "die"), ("plant", "pluck up"), ("kill", "heal"), ("break down", "build up"), ("weep", "laugh"), ("mourn", "dance"), ("cast away stones", "gather stones"), ("embrace", "refrain"), ("get", "lose"), ("keep", "cast away"), ("rend", "sew"), ("keep silence", "speak"), ("love", "hate"), ("war", "peace")):
    g = b == "peace"
    if g: d.add(R(203, y + 4, 90, 22, GOLD))
    d.text(190, y + 20, a, 15.5, 0, INK, 170, "end"); d.text(210, y + 20, b, 15.5, g, NAVY if g else INK, 170); y += 25
d.add(P(f"M200 {y0:g}V{y+6:g}", s=NAVY, sw=1.6))
end(d, y + 26, "Fourteen pairs, and the last word of all is \u201cpeace\u201d. (In the last pair, \u201ca time of\u201d.)")

d = D("the-loud-and-the-quiet-places", "The loud and the quiet places"); y = d.y + 10
pts = [(0, 58), (10, 62), (22, 38), (34, 20), (46, 18), (58, 34), (72, 60), (86, 88), (96, 96)]
X = lambda v: 24 + v * 3.6; Y = lambda v: y + 130 - v * 1.25
d.add(f'<path d="M{"L".join(f"{X(a):.0f} {Y(b):.0f}" for a, b in pts)}" fill="none" stroke="{ROYAL}" stroke-width="2.8" stroke-linejoin="round"/>'); d.add(C(X(96), Y(96), 7, GOLD, NAVY)); y += 146; hline(d, 20, y, 380, NAVY, 1.2)
for x, s, b, a, w in ((20, "The project,", 1, "start", 90), (190, "which began in 2023,", 0, "middle", 110), (380, "has trained four hundred teachers.", 1, "end", 130)): d.text(x, y + 22, s, 14.5, b, NAVY if b else MUTED, w, a)
end(d, y + 86, "If the date is what they must remember, turn it round: \u201cWe have trained four hundred teachers since 2023.\u201d")

d = D("the-same-first-four-words", "The same first step"); y = d.y + 6
for s in ("kneel before God.", "work with their hands.", "stand up for truth in a nation that has almost forgotten it."):
    d.add(R(20, y, 132, 46, GOLD, 0, NAVY, 1.1)); d.text(30, y + 20, "We need young people who will", 13.5, 1, NAVY, 118); n = len(d.lines(s, 15, 0, 204)); w = min(width(s, 15) + 24, 224); H = 46 if n == 1 else 20 * n + 18; d.add(R(152, y, w, H, STEEL, 0, NAVY, 1.1)); d.text(162, y + (28 if n == 1 else 24), s, 15, 0, NAVY, 206); y += H + 10
end(d, y + 14, "The gold is a stair. They know where to put their feet, so they can look up.")

d = D("how-long-is-the-silence", "How long is the silence?"); y = d.y + 8
for m, s, w, c in ((",", "a breath", 30, STEEL), (";", "a breath, and a look at the other side", 80, STEEL), (":", "a breath, with one hand held out", 100, STEEL), ("\u2013", "a stop, as if somebody had come in", 130, STEEL), (".", "a rest", 170, STEEL), (". X.", "a rest, two words, and another rest", 290, GOLD)):
    d.text(46, y + 20, m, 22, 1, NAVY, 60, "middle"); d.add(R(88, y, w, 18, c, 0, NAVY, 1)); d.text(88, y + 36, s, 14, 0, INK, 292); y += 56
end(d, y + 4, "The last one is \u201cJesus wept.\u201d")

d = D("five-names-one-man", "How many are in the vestry?"); y = d.y + 10; ys = []
for s in ("Pastor Bello", "the man of God", "the cleric", "the Ogbomoso-born preacher", "the father of four"):
    g = s.startswith("Pastor"); n = len(d.lines(s, 14.5, g, 150)); d.add(R(20, y, 170, 38 if n == 1 else 50, GOLD if g else MIST, 0, NAVY, 1.1)); d.text(32, y + 24 if n == 1 else y + 21, s, 14.5, g, NAVY, 150); ys.append(y + (19 if n == 1 else 25)); y += 50 if n == 1 else 62
m = sum(ys) / 5
for v in ys: d.add(P(f"M190 {v:g}L292 {m:g}", s=GOLD if v == ys[0] else GREY, sw=2.6 if v == ys[0] else 1.4))
person(d, 330, m + 62, ROYAL, 2.0)
end(d, y + 16, "One. Say \u201cPastor Bello\u201d, and then say \u201che\u201d.")

d = D("the-shun-jingle", "Can you hear the bell?"); y = d.y
y = sheet(d, y, "The {h:nation\u2019s} {h:situation} needs {h:consideration,} {h:dedication} and {h:determination.}", 18, head="It rings, and nobody listens")
y = sheet(d, y, "Our country is in trouble. We shall have to think hard, and then work harder.", 18, head="It says something")
end(d, y, "The first has eight words, and five of them make the same noise.")

d = D("one-picture-at-a-time", "How many pictures?"); y = d.y
y = sheet(d, y, "Giving is a {h1:key} that unlocks the {h2:door} to the {h3:harvest} of blessings which flows like a {h4:river} into the {h5:garden} of your life.", 16, head="Five")
y = sheet(d, y, "Giving is like {h:planting.} The farmer who keeps his seed in the barn will eat today, but he will have nothing to {h:reap.} The farmer who {h:sows} will wait, and then he will {h:harvest.}", 16, head="One")
end(d, y, "By the time that she has found the river, she has lost the key.")

d = D("the-mould-and-the-loaf", "One mould, three loaves"); y = d.y
y = table(d, y + 4, ("One thing", "does this:", "but another", "does that."), (("A soft answer", "turneth away wrath:", "but {b:grievous words}", "stir up anger."), ("A kind word", "opens a closed door:", "but {b:a sharp word}", "bolts it shut."), ("A patient teacher", "finds the clever child:", "but {b:a hasty one}", "finds the noisy one.")), (20, 108, 202, 296), 14)
end(d, y + 4, "Row 1 is Proverbs 15:1. Read each row aloud, straight across. The tune is the same.")

d = D("one-fact-three-voices", "One fact, three voices"); y = d.y + 6
T3 = (("Report", "The clinic treated 1,240 patients in 2025, an increase of 30% on 2024. Most were children under five with malaria.", ()), ("Newsletter", "Last year, our clinic's doors opened 1,240 times for someone in need \u2014 a third more than the year before. Most were children under five, carried in by mothers who had walked for hours, burning with malaria.", ()), ("Sermon", "One thousand, two hundred and forty. That is how many times last year a mother came through our clinic door with a sick child and found help. Every number was a name. Every name was a life God loved.", (2, 3)))
for h, t, g in T3: d.text(20, y + 6, h, 15, 1, NAVY); y = across(d, y + 16, split(t), g, 13) + 16
end(d, y, "Words in each sentence. The report walks, the newsletter runs, and the sermon stops, twice, so that you can hear.")

d = D("how-many-tricks", "How many tricks?"); y = d.y + 6
for h, n, s in (("Flat", 0, "Clear, true and forgotten by Monday."), ("Over-styled", 11, "\u201cHumble, hallowed, hopeful \u2026! Doctors! Engineers! Who but God?\u201d"), ("Balanced", 3, "Then and now; a list of three places; an ending on the people.")):
    d.text(20, y + 6, h, 15, 1, NAVY)
    for i in range(12): d.add(R(20 + i * 30.2, y + 16, 26, 26, GOLD if i < n else WHITE, 0, NAVY, 1))
    y = d.text(20, y + 64, s, 14, 0, RED if n > 9 else INK) + 18
end(d, y - 4, "Gold: a device that a reader would notice. Three was enough. She remembered the school.")
