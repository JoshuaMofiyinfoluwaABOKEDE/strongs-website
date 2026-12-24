"""Lesson pictures for English Grammar: Parts of Speech and Sentence Structure. Run: python3 scripts/drawings/english-grammar-i-parts-of-speech.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("english-grammar-i-parts-of-speech")


def blocks(d, x, y, items, h=34, size=14.5):
    """A row of joined blocks, each as wide as its words. items: (words, fill, colour)."""
    for s, f, c in items:
        w = width(s, size, 1 if f == NAVY else 0) + 20; d.add(R(x, y, w, h, f, 0, NAVY, 1.2)); d.text(x + w / 2, y + h / 2 + 5, s, size, 1 if f == NAVY else 0, c, 360, "middle"); x += w
    return x


d = D("one-word-three-jobs", "One word, three jobs"); y = d.y + 18
for s, j, w in (("We bought {h:fish} at Oyingbo market.", "Noun", "what we bought"), ("The boys {h:fish} in the river on Saturdays.", "Verb", "what the boys do"), ("She ordered {h:fish} pepper soup.", "Noun, describing \u201csoup\u201d", "which kind of soup")):
    y = mark(d, y, s, 20, 360, 16); d.text(34, y - 2, j, 14.5, 1, ROYAL, 330); d.text(34, y + 17, w, 14, 0, INK, 330); y += 56
d.save(y - 40)

d = D("where-the-apostrophe-goes", "Where the apostrophe goes"); y = d.y
d.text(20, y + 6, "1. The owner", 14, 1, NAVY, 130); d.text(170, y + 6, "2. The mark", 14, 1, NAVY, 120); y += 18
for a, m, r, n in (("student", "\u2019s", "result", "one student"), ("students", "\u2019", "results", "many students"), ("children", "\u2019s", "classroom", "does not end in -s"), ("boss", "\u2019s", "office", "one boss")):
    hline(d, 20, y, 380, "#b8c0ca", 1); q = y + 34; d.text(20, q, a, 22, 0, INK, 150); d.add(R(168, q - 22, 34, 30, CREAM)); d.text(173, q, m, 24, 1, NAVY, 40); d.text(216, q, r, 22, 0, INK, 160); d.text(20, q + 22, n, 13.5, 0, MUTED, 220); y += 72
hline(d, 20, y, 380, "#b8c0ca", 1); end(d, y + 18, "If the owner already ends in a plural -s, add only the apostrophe.")

d = D("two-slots", "Two slots for a pronoun"); y = d.y + 6
def slots(y, a, m, b):
    for x, w, s, f in ((20, 116, a, CREAM), (142, 116, m, NAVY), (264, 116, b, STEEL)):
        if s: d.add(R(x, y, w, 132, f, 0, NAVY, 1.3))
    for i, s in enumerate(a or ()): d.text(78, y + 24 + i * 23, s, 16, 0, INK, 110, "middle")
    d.text(200, y + 72, m, 17, 1, WHITE, 112, "middle")
    for i, s in enumerate(b): d.text(322, y + 24 + i * 23, s, 16, 0, INK, 110, "middle")
O = ("me", "him, her", "us", "them", "whom")
slots(y, ("I", "he, she", "we", "they", "who"), "thanked", O); y += 146; slots(y, None, "for, with", O)
d.add(P(f"M20 {y:g}h116v132h-116z", s="#b8c0ca", sw=1)); end(d, y + 154, "After a verb or a preposition: the right-hand set.")

d = D("arrow-or-equals", "An arrow, or an equals sign"); y = d.y + 14
for a, v, b, k in (("She", "tasted", "the soup", 0), ("The soup", "tastes", "delicious", 1), ("She", "felt", "the cloth", 0), ("The cloth", "feels", "soft", 1)):
    d.text(20, y + 10, a, 16.5, 1, NAVY, 100); d.text(270, y + 10, b, 16.5, 1, NAVY, 110); d.text(184, y - 6, v, 15, 0, ROYAL if not k else OCHRE, 100, "middle")
    if k: d.add(P(f"M152 {y+6:g}H216M152 {y+15:g}H216", s=OCHRE, sw=3.4))
    else: d.arrow(f"M124 {y+10:g}H252")
    y += 60
end(d, y - 12, "Put \u201cis\u201d in place of the verb. If it still makes sense, the verb is linking.")

d = D("verb-families", "Three families of verbs"); y = d.y
for h, rows in (("i, a, u", ("sing sang sung", "ring rang rung", "drink drank drunk", "swim swam swum", "begin began begun")), ("the last two the same", ("bring brought brought", "buy bought bought", "teach taught taught", "think thought thought")), ("ending in -n", ("write wrote written", "eat ate eaten", "break broke broken", "give gave given", "take took taken"))):
    d.text(20, y + 8, h, 15, 1, NAVY, 300); n = len(rows); d.add(R(256, y + 16, 124, n * 24 + 6, CREAM))
    for i, r in enumerate(rows):
        for x, s, c in zip((26, 146, 266), r.split(), (INK, INK, NAVY)): d.text(x, y + 35 + i * 24, s, 15.5, 0, c, 118)
    y += n * 24 + 44
end(d, y - 14, "Shaded: the form that follows have, has, had, is and was.")

d = D("how-sure-are-you", "Who is at the door?"); y = d.y + 4; h = 270
d.add(P(f"M60 {y+h:g}V{y:g}", s=NAVY, sw=2) + P(f"M54 {y+10:g}L60 {y-2:g}L66 {y+10:g}", s=NAVY, sw=2))
for v, s, m in ((258, "It might be Musa.", "might"), (206, "It could be Musa.", "could"), (144, "It should be Musa. He said five o\u2019clock.", "should"), (66, "It must be Musa. That is his cough.", "must"), (10, "It is Musa.", "is")): d.add(C(60, y + v, 6.5, NAVY if m == "is" else GOLD, NAVY)); d.text(80, y + v + 5, s, 15, 1 if m in ("is", "must") else 0, NAVY, 300)
d.text(20, y + h + 24, "possible", 13.5, 0, MUTED, 80); d.text(20, y - 8, "certain", 13.5, 0, MUTED, 80); d.save(y + h + 26)

d = D("the-queue-of-adjectives", "The queue of adjectives"); y = d.y; N = ("opinion", "size", "age", "shape", "colour", "origin", "material", "purpose")
d.text(20, y + 6, "Place", 14, 1, NAVY, 100); d.text(158, y + 6, "a dress", 14, 1, NAVY, 100); d.text(276, y + 6, "a door", 14, 1, NAVY, 100); y += 16
for i, n in enumerate(N):
    hline(d, 20, y, 380, "#b8c0ca", .9); a = {0: "beautiful", 4: "red", 6: "Ankara"}.get(i); b = {1: "large", 2: "old", 6: "wooden"}.get(i)
    d.text(20, y + 21, f"{i+1}. {n}", 14.5, 0, INK, 130)
    for x, s in ((150, a), (268, b)):
        if s: d.add(R(x, y + 3, 108, 26, CREAM)); d.text(x + 8, y + 22, s, 15.5, 1, NAVY, 104)
    y += 32
hline(d, 20, y, 380, NAVY, 1.4); d.text(20, y + 22, "the noun", 14.5, 1, NAVY, 120); d.text(158, y + 22, "dress", 15.5, 1, NAVY, 100); d.text(276, y + 22, "door", 15.5, 1, NAVY, 100); d.save(y + 30)

d = D("only-moves", "What \u201conly\u201d takes hold of"); y = d.y + 34
for ws, k, t, m in (("Only Musa paid his dues.", 0, 1, "Nobody else did."), ("Musa only paid his dues.", 1, 2, "He did nothing more."), ("Musa paid only his dues.", 2, 4, "He paid for nothing else.")):
    x = 20; xs = []
    for i, w_ in enumerate(ws.split()):
        b = i == k; ww = width(w_, 18, b)
        if b: d.add(R(x - 3, y - 17, ww + 6, 24, CREAM))
        d.text(x, y, w_, 18, b, NAVY if b else INK, 200); xs.append((x, ww)); x += ww + 6.5
    a, c = xs[k][0] + xs[k][1] / 2, xs[t][0] + xs[t][1] / 2; d.arrow(f"M{a:g} {y-19:g}C{a+4:g} {y-36:g} {c-4:g} {y-36:g} {c:g} {y-18:g}"); d.text(20, y + 25, m, 14.5, 0, ROYAL, 340); y += 88
d.save(y - 62)

d = D("a-an-the-or-nothing", "A, an, the, or nothing"); y = d.y + 4
def q(y, s, yes, ans, ex):
    d.rect(20, y, 176, 58, MIST); d.text(32, y + 24, s, 14.5, 1, NAVY, 156); d.arrow(f"M196 {y+29:g}H250"); d.text(221, y + 22, yes, 13, 0, MUTED, 60, "middle"); d.text(258, y + 27, ans, 19, 1, NAVY, 120); d.text(258, y + 46, ex, 13, 0, INK, 126); return y + 58
y = q(y, "Does the reader know which one?", "yes", "the", "the gate, the sun"); d.arrow(f"M108 {y:g}v34"); d.text(118, y + 22, "no", 13, 0, MUTED, 40); y += 34
y = q(y, "Is it one thing you can count?", "no", "nothing", "water, teachers"); d.arrow(f"M108 {y:g}v34"); d.text(118, y + 22, "yes", 13, 0, MUTED, 40); y += 34
y = q(y, "What sound comes next?", "vowel", "an", "an hour, an NGO"); d.arrow(f"M108 {y:g}v38"); d.text(118, y + 24, "consonant", 13, 0, MUTED, 90); y += 38
d.text(108, y + 20, "a", 21, 1, NAVY, 40, "middle"); d.text(130, y + 18, "a book, a university", 13.5, 0, INK, 200); d.save(y + 26)

d = D("where-is-it", "Where is it?"); y = d.y + 6
d.add(R(20, y, 360, 236, "#f4f6f8", 0, NAVY, 1.2) + R(40, y + 70, 104, 90, WHITE, 0, NAVY, 1.6) + P(f"M32 {y+70:g}L92 {y+38:g}L152 {y+70:g}z", STEEL, NAVY, 1.4) + R(262, y + 70, 100, 90, WHITE, 0, NAVY, 1.6)); d.text(312, y + 119, "BANK", 14, 1, NAVY, 80, "middle"); d.text(74, y + 90, "SHOP", 12.5, 1, NAVY, 60, "middle")
d.add(R(122, y + 118, 22, 42, "#cdbb95", 0, NAVY, 1) + P(f"M40 {y+200:g}h64M46 {y+200:g}v22M98 {y+200:g}v22", s=NAVY, sw=2.4))
for x, dy in ((284, 196), (318, 186), (350, 200), (300, 222), (340, 224)): d.add(C(x, y + dy, 9, "#9fb09d", NAVY))
for x, dy, s, a, tx, ty in ((66, 128, "in", "start", 76, 133), (92, 34, "on", "start", 102, 32), (150, 148, "at the door", "start", 156, 138), (72, 214, "under", "start", 114, 219), (30, 176, "beside", "start", 40, 181), (204, 100, "between", "middle", 204, 92), (321, 206, "among", "end", 268, 211)): d.add(C(x, y + dy, 5.5, RED, NAVY)); d.text(tx, y + ty, s, 14, 1, RED, 100, a)
end(d, y + 254, "Each red dot is the same visitor.")

d = D("one-link-is-enough", "One link is enough"); y = d.y
for h, a, b, bad in (("Although it rained, we went.", 1, 0, 0), ("It rained, but we went.", 0, 1, 0), ("Although it rained, but we went.", 1, 1, 1)):
    d.text(20, y + 8, h, 16, 1, RED if bad else NAVY, 360); q = y + 24; d.add(R(80, q, 108, 34, MIST, 0, NAVY, 1.3) + R(248, q, 108, 34, MIST, 0, NAVY, 1.3)); d.text(134, q + 22, "it rained", 14.5, 0, INK, 100, "middle"); d.text(302, q + 22, "we went", 14.5, 0, INK, 100, "middle")
    c = RED if bad else NAVY
    if a: d.add(P(f"M80 {q+17:g}H50V{q+48:g}H302V{q+34:g}", s=c, sw=2)); d.text(24, q + 10, "although" if 0 else "", 12, 0, c, 60) if 0 else None
    if b: d.add(P(f"M188 {q+17:g}H248", s=c, sw=2) + R(200, q + 4, 36, 26, WHITE, 0, c, 1.2)); d.text(218, q + 22, "but", 14, 1, c, 36, "middle")
    if a: d.add(R(150, q + 38, 72, 22, WHITE, 0, c, 1.2)); d.text(186, q + 54, "although", 13.5, 1, c, 72, "middle")
    if bad: d.add(P(f"M194 {q-2:g}l48 36M242 {q-2:g}l-48 36", s=RED, sw=2.6))
    y += 108
end(d, y - 6, "The two ideas are already joined. A second link has nothing to do.")

d = D("nine-errors-named", "Nine errors, named"); y = d.y
y = sheet(d, y, "All the {x1:member\u2019s} are {x2:inform} that {x3:their} will be a meeting {x4:in} Sunday. Each of the leaders {x5:have} to come with his reports, and {x6:myself} will {x7:provides} {x8:an} useful form. Late coming is {x9:more worse} than absent.", 15.5)
P9 = ("noun", "verb", "determiner", "preposition", "verb", "pronoun", "verb", "determiner", "adjective")
for i, s in enumerate(P9): x, q = 28 + (i // 5) * 180, y + 4 + (i % 5) * 26; d.add(C(x, q - 5, 8.5, WHITE, NAVY)); d.text(x, q - .8, str(i + 1), 11.5, 1, NAVY, 20, "middle"); d.text(x + 18, q, s, 14.5, 0, INK, 150)
d.save(y + 118)

d = D("find-the-road", "Find the road"); y = d.y + 20
for s, h, n in (("After the long rains,", "tells us when: not the subject", MUTED), ("the {b:road} to the farm settlement near Abakaliki", "the complete subject", ROYAL), ("{b:became} impassable.", "the predicate", OCHRE)):
    y2 = mark(d, y, s, 34, 340, 19, 1.4); d.add(P(f"M22 {y-18:g}V{y2-18:g}", s=n, sw=3.4)); d.text(34, y2 - 2, h, 14, 0, n, 330); y = y2 + 40
d.add(R(20, y - 14, 360, 44, NAVY)); d.text(200, y + 14, "road became", 19, 1, WHITE, 340, "middle"); d.save(y + 34)

d = D("seven-patterns", "Seven patterns"); y = d.y - 4
for p, it in (("S V", "The baby|*slept"), ("S V O", "Amina|*bought|a phone"), ("S V C", "The soup|*is|hot"), ("S V A", "They|*live|near the stadium"), ("S V IO O", "The bank|*gave|her|a loan"), ("S V O C", "They|*named|the baby|Oluwaseun"), ("S V O A", "She|*put|the files|on the desk")):
    d.text(20, y + 10, p, 13.5, 1, ROYAL, 100); blocks(d, 20, y + 17, [(s.strip("*"), NAVY if s[0] == "*" else CREAM if i > 1 else WHITE, WHITE if s[0] == "*" else INK) for i, s in enumerate(it.split("|"))], 31, 15); y += 62
d.save(y - 8)

d = D("a-sentence-grows", "A sentence grows"); y = d.y + 16
for n, s in ((3, "The {u:choir sang}."), (8, "The forty-member youth {u:choir sang} a new hymn."), (12, "The forty-member youth {u:choir sang} a new hymn at the thanksgiving service."), (15, "Dressed in white, the forty-member youth {u:choir sang} a new hymn at the thanksgiving service.")):
    d.text(20, y, str(n), 21, 1, NAVY, 40); y = max(mark(d, y - 2, s, 58, 322, 16, 1.45), y + 24) + 14
end(d, y - 14, "The number of words. The core is underlined.")

d = D("what-hangs-from-what", "What hangs from what"); y = d.y + 4
d.add(R(20, y, 360, 46, NAVY)); d.text(200, y + 30, "everyone found a seat", 18, 1, WHITE, 340, "middle"); y += 46
for x, s, j, w in ((20, "Although the hall was small", "contrast", 112), (144, "who came", "which people", 112), (268, "because the ushers worked hard", "reason", 112)):
    d.add(P(f"M{x+w/2:g} {y:g}v34", s=NAVY, sw=1.5)); d.rect(x, y + 34, w, 84, CREAM); q = d.text(x + w / 2, y + 58, s, 14.5, 0, INK, w - 12, "middle"); d.text(x + w / 2, y + 138, j, 14, 1, ROYAL, w, "middle")
end(d, y + 160, "Cut the lines, and only the top one is still a sentence.")

d = D("five-joins", "Five ways to join"); y = d.y + 14
for j, ok in ((",", 0), (". W", 1), (", so", 1), (";", 1), ("; therefore,", 1)):
    c = NAVY if ok else RED; b = "e went out." if j == ". W" else "we went out."
    d.text(20, y, "The rain stopped", 15.5, 0, INK, 140); x = 21 + width("The rain stopped", 15.5); w = width(j, 16.5, 1); d.add(R(x, y - 17, w + 5, 25, CREAM if ok else "#f3dcdc")); d.text(x + 2, y, j, 16.5, 1, c, 120); d.text(x + w + (8 if j != ". W" else 4), y, b, 15.5, 0, INK, 140)
    d.add(P(f"M356 {y-7:g}l6 7l12 -15", s="#2f5d46", sw=2.6) if ok else P(f"M358 {y-13:g}l14 14M372 {y-13:g}l-14 14", s=RED, sw=2.6)); y += 42
end(d, y - 16, "The comma needs help: a joining word, or a stronger mark.")

d = D("a-fable-measured", "A fable, measured"); y = d.y
for n, k, s, parts in ((1, "simple", "A crow\u2026 saw\u2026 flew", ((18, NAVY),)), (2, "complex", "When he reached it, he discovered\u2026", ((4, STEEL), (5, NAVY), (14, STEEL))), (3, "compound-complex", "He tried everything\u2026 but all\u2026", ((3, NAVY), (4, STEEL), (4, NAVY), (7, NAVY))), (4, "complex", "At last he collected\u2026 until\u2026", ((7, NAVY), (4, STEEL), (12, NAVY), (13, STEEL))), (5, "simple", "Necessity is the mother of invention.", ((6, NAVY),))):
    d.text(20, y + 6, f"{n}. {s}", 14.5, 1, NAVY, 340); x = 20
    for m, c in parts: d.add(R(x, y + 14, m * 8.8, 24, c, 0, NAVY, .8)); x += m * 8.8
    d.text(x + 8, y + 32, str(sum(m for m, _ in parts)), 15, 1, NAVY, 40); d.text(20, y + 55, k, 13.5, 0, MUTED, 200); y += 76
end(d, key(d, y, (NAVY, "main clause"), (STEEL, "dependent clause")) - 4, "The numbers count the words.")
