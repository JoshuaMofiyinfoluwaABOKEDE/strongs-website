"""Lesson pictures for Academic and Research Writing. Run: python3 scripts/drawings/academic-and-research-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("academic-and-research-writing")

d = D("four-academic-moves", "Four moves in one sentence"); y = d.y
y = sheet(d, y, "{h1:This essay argues that} {h2:heavy daily social media use} {h3:is associated with} lower self-reported study time {h2:among undergraduates,} {h4:but that the relationship depends on how students use the platforms.}", 15.5)
end(d, notes(d, y + 6, "A claim, not only a topic", "Exactly what, and exactly who", "No stronger than the evidence", "It admits that the matter is not simple") - 6)

d = D("four-boxes", "From a topic to a claim"); y = d.y + 2
for i, (s, f, c) in enumerate((("Youth unemployment in Nigeria", WHITE, INK), ("Graduates in the south-west", "#eef2f6", INK), ("Why do they not find work?", STEEL, NAVY))): d.add(R(20 + i * 18, y + i * 42, 360 - i * 36, 270 - i * 54, f, 0, NAVY, 1.4)); d.text(200, y + 27 + i * 42, s, 15, 1, c, 330 - i * 36, "middle")
d.add(R(80, y + 130, 240, 78, NAVY)); d.text(200, y + 163, "Courses teach what", 15, 1, WHITE, 230, "middle"); d.text(200, y + 184, "employers do not need", 15, 1, WHITE, 230, "middle"); d.text(328, y + 235, "", 12)
end(d, y + 288, "Topic, narrower topic, question, thesis.")

d = D("one-essay-twice", "One essay, twice"); y = d.y
y = stack(d, y, (("First version", "2,500 words", ((500, STEEL),) + ((360, WHITE),) * 5 + ((200, GREY),)), ("Second version", "2,500 words", ((200, STEEL), (650, GOLD), (700, GOLD), (650, GOLD), (300, GREY)))), h=46)
end(d, key(d, y + 4, (STEEL, "Introduction"), (WHITE, "A section about one source"), (GOLD, "A section about one argument"), (GREY, "Conclusion")) - 4)

d = D("claim-and-evidence", "How strong may the claim be?"); y = d.y + 8; h = 290
d.add(P(f"M40 {y+h:g}L370 {y+10:g}", s=GOLD, sw=9) + P(f"M40 {y:g}V{y+h:g}H376", s=NAVY, sw=1.6)); d.text(48, y + 6, "strength of the claim", 13, 0, MUTED, 160); d.text(376, y + h + 18, "strength of the evidence", 13, 0, MUTED, 180, "end")
for x, q, ls, a, c in ((100, 52, ("\u201cBed nets eliminate", "malaria\u201d"), "start", RED), (120, 222, ("\u201cIn this survey,", "associated with fewer\u201d"), "start", NAVY), (322, 51, ("\u201cTrials have", "consistently shown", "fewer cases\u201d"), "end", NAVY), (300, 232, ("\u201cIt might perhaps be", "that nets could help\u201d"), "middle", RED)):
    d.add(C(x, y + q, 7, c, NAVY)); dx = {"start": 14, "end": -2, "middle": 0}[a]; dy = 0 if a == "start" else 26 if a == "middle" else 62
    for i, s in enumerate(ls): d.text(x + dx + (0 if a != "end" else 58), y + q + dy + i * 17, s, 13.5, 1, c, 180, a)
end(d, y + h + 38, "Above the line, too much is claimed. Below it, too little.")

d = D("one-hundred-per-cent", "Up by how much?"); y = d.y + 20; h = 230; b = y + h
hline(d, 20, b, 380, NAVY, 1.4)
for x, v, l in ((40, 2, "before"), (108, 4, "after"), (222, 200, "before"), (290, 220, "after")): q = v / 220 * h; d.add(R(x, b - q, 56, q, GOLD if l == "after" else STEEL, 0, NAVY, 1)); d.text(x + 28, b - q - 7, str(v), 15.5, 1, NAVY, 50, "middle"); d.text(x + 28, b + 18, l, 13.5, 0, INK, 60, "middle")
d.text(102, b + 46, "+100%", 20, 1, NAVY, 120, "middle"); d.text(284, b + 46, "+10%", 20, 1, NAVY, 120, "middle"); end(d, b + 66, "Number of cases, on one scale. Invented figures.")

d = D("subject-meets-verb", "When the subject meets the verb"); y = d.y + 6
for s, n in (("{h:The study}, which was conducted over two years in three states with funding from the state ministry of health, {h:found} that\u2026", 17), ("{h:The study found} that\u2026 It was conducted over two years in three states.", 0)):
    y = mark(d, y + 8, s, 20, 360, 16, 1.55); d.add(R(20, y, 60, 26, NAVY)); d.text(50, y + 18, "study", 13.5, 1, WHITE, 60, "middle"); g = n * 14.2; d.add(P(f"M80 {y+13:g}h{g:g}", s=GOLD, sw=3) if n else ""); d.add(R(80 + g, y, 58, 26, ROYAL)); d.text(109 + g, y + 18, "found", 13.5, 1, WHITE, 58, "middle")
    if n: d.text(80 + g / 2, y + 32, f"{n} words", 13.5, 1, OCHRE, 100, "middle")
    y += 68
d.save(y - 26)

d = D("where-three-meet", "Where three circles meet"); y = d.y + 96
for x, q, f in ((146, 0, STEEL), (254, 0, CREAM), (200, 94, MIST)): d.add(f'<circle cx="{x}" cy="{y+q:g}" r="88" fill="{f}" fill-opacity=".62" stroke="{NAVY}" stroke-width="1.6"/>')
for x, q, ls in ((112, -22, ("health worker", "OR CHW", "41,000")), (288, -22, ("vaccination", "OR vaccine", "260,000")), (200, 132, ("Nigeria", "380,000"))):
    for i, s in enumerate(ls): d.text(x, y + q + i * 18, s, 13.5, 1 if s[0].isdigit() else 0, NAVY, 130, "middle")
d.add(C(200, y + 34, 25, NAVY, NAVY)); d.text(200, y + 40, "212", 16, 1, WHITE, 50, "middle"); end(d, y + 206, "Number of results. The last search joins all three with AND. Invented figures.")

d = D("read-down", "Read down to write"); y = d.y + 4; T4 = ("Awareness", "Cost", "Distance", "Trust")
for j, s in enumerate(T4): d.text(150 + j * 68, y + 8, s, 12.5, 1, RED if j == 3 else NAVY, 80, "middle")
y += 18
for i, (s, on) in enumerate((("Ade 2018", "0"), ("Bello 2020", "01"), ("Chukwu 2021", "12"), ("Dauda 2021", "01"), ("Esther 2022", "012"), ("Femi 2023", "013"))):
    d.text(20, y + 24, s, 13.5, 0, INK, 100)
    for j in range(4): d.add(R(118 + j * 68, y + 4, 64, 30, (GOLD if j < 3 else NAVY) if str(j) in on else WHITE, 0, NAVY, 1))
    y += 38
d.arrow(f"M354 {y+4:g}v26", c=RED); d.text(340, y + 28, "a gap?", 14, 1, RED, 80, "end"); end(d, y + 46, "Invented sources.")

d = D("by-source-by-theme", "By source, or by theme"); y = d.y + 10; H = 296; CS = (NAVY, GOLD, DEEP, STEEL, OCHRE, GREY, "#8a1c1c", "#6d7f5f")
for x, h_, th in ((20, "By source", 0), (208, "By theme", 1)):
    d.text(x, y, h_, 15, 1, NAVY, 160); d.rect(x, y + 12, 172, H, WHITE, NAVY, sw=1.5); q = y + 30
    for p in range(4 if th else 8):
        if th: d.add(R(x + 14, q, 80, 6, INK)); q += 14
        for l in range(5 if th else 3):
            ws = (52, 44, 48) if th else (144,); xx = x + 14
            for k, w in enumerate(ws): d.add(R(xx, q, w * (.7 if l == (4 if th else 2) and k == len(ws) - 1 else 1), 4.5, CS[(p * 3 + l * 2 + k * 3) % 8 if th else p])); xx += w
            q += 9.6
        q += 9 if th else 5
end(d, y + H + 38, "Each colour is one source.")

d = D("question-to-answer", "Question, data, answer"); y = d.y
y = table(d, y, ("Question", "Data", "The answer"), (("{b:How many} essays are not collected?", "A count in four courses", "a percentage"), ("Does it {b:differ} by mark?", "The same count, sorted by mark", "a comparison"), ("{b:Why} not?", "12 interviews", "themes, in the students\u2019 own words")), (20, 142, 268), 14)
end(d, y - 6, "Look along each row. No question is without data, and no data is without a question.")

d = D("foote-1856", "Foote\u2019s third table, 1856"); y = d.y + 8
z, X, Y = line(d, y, [(1, 90), (2, 94), (3, 99), (4, 100)], [(1, "1st"), (2, "2nd"), (3, "3rd"), (4, "4th")], yr=(80, 124), ylab=((80, "80\u00b0"), (90, "90\u00b0"), (100, "100\u00b0"), (110, "110\u00b0"), (120, "120\u00b0")), h=230)
line(d, y, [(1, 90), (2, 100), (3, 110), (4, 120)], [], yr=(80, 124), axes=0, h=230, c=RED)
d.text(X(2.45), Y(114), "carbonic acid gas", 14.5, 1, RED, 150, "end"); d.text(X(3), Y(99) + 26, "common air", 14.5, 1, ROYAL, 120, "middle"); d.text(210, z - 5, "reading, in the sun", 13, 0, MUTED, 160, "middle"); end(d, z + 14, "Degrees Fahrenheit, read every two or three minutes.")

d = D("an-abstract-measured", "An abstract, measured"); y = d.y
end(d, bars(d, y, (("Why it matters", 15), ("Aim", 21), ("Methods", 22), ("Results", 35, GOLD), ("What it means", 17))), "Words in each part of the crop insurance abstract.")

d = D("a-reference-taken-apart", "A reference, taken apart"); y = d.y
y = sheet(d, y, "{h1:Okafor, C. A., & Bello, H.} {h2:(2021).} {h3:Barriers to crop insurance among smallholder farmers.} {h4:Journal of Agricultural Studies, 14}{h5:(2),} {h6:45\u201360.} {h7:https://doi.org/\u2026}".replace("14}{h5", "14} {h5"), 15.5)
end(d, notes(d, y + 6, "Who wrote it", "When", "What the article is called", "Where it appeared, and the volume (in italics)", "The issue", "The pages", "Where to find it now") - 6)

d = D("too-close", "Too close, and far enough"); y = d.y
for h_, s in (("The original", "{h:Rural clinics often lack the trained staff needed to provide reliable maternal care, which leads many women to deliver at home.}"), ("Patchwork: 12 of 22 words kept", "Countryside {h:clinics} frequently {h:lack the} skilled workers required {h:to} give dependable {h:maternal care, which} causes {h:many women to} give birth {h:at home.}"), ("Paraphrase: 9 of 21, in a new order", "Because {h:many rural clinics} are short of {h:trained staff, women often} choose {h:home} births rather than rely on inconsistent {h:maternal} services (Author, Year).")):
    d.text(20, y + 6, h_, 14.5, 1, RED if h_[0] == "P" and h_[1] == "a" and "Patch" in h_ else NAVY, 360); y = mark(d, y + 32, s, 20, 360, 15, 1.55) + 14
d.save(y - 24)

d = D("thesis-to-article", "From thesis to article"); y = d.y
for s, a, b in (("Introduction", 2500, 700), ("Literature review", 5500, 1100), ("Methods", 3000, 900), ("Results", 4000, 1700), ("Discussion", 3000, 1600)):
    d.text(20, y + 6, s, 14.5, 1, NAVY, 300); d.add(R(20, y + 14, a * .054, 16, STEEL, 0, NAVY, 1) + R(20, y + 33, b * .054, 16, GOLD, 0, NAVY, 1)); d.text(28 + a * .054, y + 27, f"{a:,}", 13.5, 0, INK, 60); d.text(28 + b * .054, y + 46, f"{b:,}", 13.5, 1, NAVY, 60); y += 68
end(d, key(d, y + 2, (STEEL, "Dissertation: 18,000 words"), (GOLD, "Article: 6,000 words")) - 4, "Invented figures.")
