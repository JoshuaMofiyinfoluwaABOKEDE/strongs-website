"""Lesson pictures for Reading Critically as a Writer. Run: python3 scripts/drawings/reading-critically-as-a-writer.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("reading-critically-as-a-writer")

d = D("three-floors", "Which question came first?"); y = d.y + 6
y = bars(d, y, (("3  Is it sound? Is it fair?", 41), ("2  What does it mean?", 12), ("1  What does it say?", 7, GOLD)), 41, h=30, w=300)
end(d, y, "Out of sixty comments under one article. Most people began on the top floor, and several had walked in at the wrong house. (Invented figures.)")

d = D("a-page-with-its-questions", "Four marks, four jobs"); y = d.y
y = sheet(d, y, "{u1:Every serious nation} invests in its libraries. Yet in our state, {u2:not one public library} has received new books in five years. Our children are growing up without access to {u3:the knowledge that built other nations.} {h4:The government must act} before it is too late.", 15.5)
end(d, notes(d, y + 4, "Which nations? What makes one \u201cserious\u201d?", "The key evidence. Who counted?", "Strong feeling. What does it add?", "The claim. Act how? At what cost?"))

d = D("three-tellers-one-gate", "What does each one mention?"); y = d.y + 8; X = (196, 260, 324)
for x, s in zip(X, ("ministry", "union", "paper")): d.text(x + 28, y + 4, s, 13, 1, NAVY, 70, "middle")
y += 16
for s, v in (("Repairs to the road", "101"), ("The cost to drivers", "011"), ("The cost to passengers", "001"), ("Where the money goes", "010"), ("What the traders say", "000")):
    r = v == "000"; d.text(20, y + 25, s, 14, r, RED if r else INK, 172)
    for x, k in zip(X, v): d.add(R(x, y, 56, 40, GOLD if k == "1" else WHITE, 0, RED if r else NAVY, 1.2))
    y += 46
end(d, y + 16, "Each column is true. Only the last row tells you what all three have forgotten.")

d = D("the-map-with-holes", "What is holding up the claim?"); y = d.y + 4
d.add(R(20, y, 360, 44, NAVY)); d.text(200, y + 28, "Ban okada from the city centre.", 16, 1, WHITE, 340, "middle"); y += 44
for i, (r, e) in enumerate((("Accidents fill our hospitals.", "How many? Since when?"), ("Riders break the rules.", "No evidence at all."), ("Other cities are safer.", "Which cities?"))):
    x = 20 + i * 123; d.add(P(f"M{x+57:g} {y:g}v16", s=NAVY, sw=1.6)); d.add(R(x, y + 16, 114, 72, STEEL, 0, NAVY, 1.2)); d.text(x + 57, y + 40, r, 14, 1, NAVY, 104, "middle"); d.add(P(f"M{x+57:g} {y+88:g}v16", s=RED, sw=1.6))
    d.add(f'<rect x="{x}" y="{y+104:g}" width="114" height="60" fill="{WHITE}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5 4"/>'); d.text(x + 57, y + 128, e, 14, 0, RED, 104, "middle")
y += 184; d.add(R(20, y, 360, 60, CREAM, 0, NAVY, 1.2)); d.text(34, y + 24, "Taken for granted, and never said:", 14, 1, NAVY, 330); d.text(34, y + 45, "that the riders can find other work.", 14.5, 0, INK, 330)
end(d, y + 86, "The claim may still be right. This editorial has not shown it.")

d = D("how-many-witnesses", "How many stand behind it?"); y = d.y + 6
d.text(20, y + 4, "\u201cEvening classes help pupils to pass.\u201d", 15, 1, NAVY); y += 22
for s, n, c in (("\u201cMy cousin went, and he passed.\u201d", 1, STEEL), ("A teacher, on the pupils she remembers", 30, STEEL), ("One school\u2019s records", 212, STEEL), ("A study of nine schools", 1900, GOLD)):
    d.text(20, y + 8, s, 14, 0, INK); w = max(n * 300 / 1900, 2); d.add(R(20, y + 16, w, 22, c, 0, NAVY, 1)); d.text(28 + w, y + 32, f"{n:,}", 14.5, 1, NAVY, 60); y += 58
end(d, y, "Pupils. (Invented figures.) Even the longest bar cannot answer one question: were the pupils who came already the keenest?")

d = D("what-is-left-when-the-feeling-goes", "Take away the heat"); y = d.y
y = sheet(d, y, "{x:BREAKING!!!} Government plans to {x:seize all} church lands{x:!} Pastor X {x:has warned us. Share to every Christian before they delete this!}".replace("lands{x:!}", "lands."), 16.5, head="The post")
y = sheet(d, y, "Somebody plans something about some land. A pastor has spoken.", 16.5, head="What is left")
end(d, y, "No bill. No date. No place. Now ask who wanted you to be angry.")

d = D("the-shape-of-the-story", "The shape of the story"); y = d.y + 20
pts = [(11, 60), (12, 72), (13, 48), (14, 24), (15, 12), (16, 4), (17, 14), (18, 24), (20, 62), (22, 88), (24, 96)]
y1, X, Y = line(d, y, pts, [(12, "12"), (16, "16"), (20, "20"), (24, "24"), (28, "28"), (32, "32")], 210, (11, 32), (0, 104), (), ROYAL, 26, 376)
line(d, y, [(25, 58), (26, 50), (28, 30), (30, 14), (32, 22)], [], 210, (11, 32), (0, 104), (), OCHRE, 26, 376, 0, 1)
d.text(X(11.2), Y(5), "the pigs", 13.5, 0, INK, 70); d.add(C(X(17), Y(14), 7.5, GOLD, NAVY)); d.text(X(17) + 14, Y(12) + 6, "\u201che came to himself\u201d", 14, 1, OCHRE, 170); d.text(X(20) - 10, Y(68), "the father runs", 13.5, 0, INK, 100, "end"); d.text(X(24) + 10, Y(98) + 4, "the feast", 14, 1, ROYAL, 90); d.text(X(26.4), Y(56), "the elder son", 14, 1, OCHRE, 110); d.text(200, y1 - 2, "verse of Luke 15", 13, 0, MUTED, 150, "middle")
end(d, y1 + 24, "One line goes up, and as it does so the other begins to fall. The story stops before we learn how the second one ends.")

d = D("long-long-long-short", "Hear the pattern break"); y = d.y + 6
for s, g in (("You cannot buy it.", 0), ("You cannot earn it.", 0), ("You cannot inherit it from your father.", 0), ("Salvation is a gift.", 1)):
    n = len(s.split()); d.text(20, y + 8, s, 16, g, NAVY if g else INK)
    for i in range(n): d.add(R(20 + i * 40, y + 18, 35, 20, GOLD if g else (DEEP if i < 2 else STEEL), 0, NAVY, 1))
    y += 58
end(d, key(d, y, (DEEP, "\u201cYou cannot\u201d, three times"), (GOLD, "the sentence that does not begin that way")))

d = D("borrow-the-bones", "Borrow the bones"); y = d.y
y = table(d, y + 4, ("The frame", "The model", "The new one"), (("{m:a place wakes or sleeps}", "The market wakes before the town:", "The school empties faster than it fills:"), ("{m:first}", "lanterns first,", "the small children first,"), ("{m:then}", "then voices,", "then the prefects,"), ("{m:then the longest}", "then the long complaint of the first lorry.", "then the tired, slow footsteps of the gateman.")), (20, 128, 256), 14.5)
end(d, y + 4, "Read down the second column, and then the third. They walk alike, and they have nothing else in common.")

d = D("the-reading-that-leans", "She thought she had been fair"); y = d.y + 6
for h, rows in (("Articles that she agreed with", (("read", 6, "6"), ("minutes", 41, "41"), ("doubts in the margin", 1, "1"))), ("Articles that she did not", (("read", 2, "2"), ("minutes", 5, "5"), ("doubts in the margin", 9, "9")))):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 20
    for s, n, t in rows: g = s.startswith("doubts"); d.text(158, y + 15, s, 13.5, 0, INK, 140, "end"); d.add(R(166, y, n * 4.4, 21, GOLD if g else STEEL, 0, NAVY, 1)); d.text(174 + n * 4.4, y + 15.5, t, 14, 1, NAVY, 40); y += 28
    y += 20
end(d, y, "She gave one side her time, and the other her questions. Try giving each of them both.")

d = D("leave-the-page", "Ten minutes, two readers"); y = d.y + 6
for h, ps, v, c in (("Reader A stays on the page", ((10, STEEL, "the site itself"),), "\u201cIt looks very professional.\u201d", RED), ("Reader B leaves it", ((1, STEEL, ""), (3, CREAM, "who runs it?"), (3, GOLD, "who else says so?"), (3, MIST, "the official source")), "\u201cIt sells the tablets that it recommends.\u201d", OCHRE)):
    d.text(20, y + 6, h, 15, 1, NAVY); x = 20
    for n, cc, s in ps: d.add(R(x, y + 18, n * 36, 52, cc, 0, NAVY, 1.1)); s and d.text(x + n * 18, y + (48 if width(s, 13.5) < n * 36 - 10 else 40), s, 13.5, 0, NAVY, n * 36 - 8, "middle"); x += n * 36
    y = d.text(20, y + 94, v, 14.5, 1, c) + 18
end(d, y - 4, "One strip is ten minutes. Reader B knew less about the page, and more about the truth.")

d = D("where-the-words-went", "Where did the words go?"); y = d.y + 8
y = stack(d, y, (("The finished response", "245 words", ((41, MIST), (47, STEEL), (115, GOLD), (42, CREAM))),), h=44)
end(d, key(d, y, (MIST, "introduction: the text, its claim, a verdict"), (STEEL, "summary, which its author could sign"), (GOLD, "response: strengths, gaps, what is missing"), (CREAM, "conclusion: what follows")))
