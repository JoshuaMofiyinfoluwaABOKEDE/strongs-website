"""Lesson pictures for Formal and Informal Letters. Run: python3 scripts/drawings/formal-and-informal-letters.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("formal-and-informal-letters")

d = D("how-far-away-is-the-reader", "How far away is the reader?"); y = d.y + 6
for w, n, a, b, c in (("your sister", 60, "Dear Sade,", "Love, Tola", GOLD), ("your friend\u2019s father", 140, "Dear Mr Ojo,", "Yours sincerely, Tola Ade", CREAM), ("the principal", 230, "Dear Sir,", "Yours faithfully, Tola Ade (Miss)", STEEL), ("a bank in Lagos", 330, "Dear Sir or Madam,", "Yours faithfully, Tola Ade (Miss)", STEEL)):
    d.add(C(26, y + 10, 6, NAVY)); hline(d, 32, y + 10, 32 + n, NAVY, 2); d.add(C(38 + n, y + 10, 8, c, NAVY)); d.text(20, y + 38, w, 14.5, 1, NAVY); d.text(20, y + 58, a + "  \u2026  " + b, 14, 0, INK, 366); y += 86
end(d, y + 2, "Left: you. Right: the reader. If you are not sure of the distance, stand a little farther off.")

d = D("the-parts-of-a-letter", "The parts of a formal letter"); y = d.y + 4; at = len(d.e); y0 = y; y += 30
for n, ls, g in ((1, ("14 Oke-Agbe Street,", "Akure."), 0), (2, ("9 June 2027",), 0), (3, ("The Manager,", "Bright Hope Bank, Ibadan."), 0), (4, ("Dear Sir,",), 0), (5, ("REQUEST FOR A MEETING",), 1), (6, None, 0), (7, ("Yours faithfully,",), 0), (8, ("R. Adeyemi",), 2), (9, ("Ruth Adeyemi (Mrs)", "Church Secretary"), 0)):
    d.dot(42, y - 5, n, r=11)
    if ls is None:
        for i in range(6): d.add(R(66, y - 8, 290 if i not in (2, 5) else 170, 4, "#c3ccd6")); y += 12 if i != 2 else 20
        y += 8
    else:
        for s in ls: d.text(66, y, s, 14.5, 1 if g == 1 else 0, ROYAL if g == 2 else NAVY if g else INK, 300); y += 19
        y += 11
d.e.insert(at, R(20, y0, 360, y - y0 - 4, PALE, 0, NAVY, 1.4))
end(d, notes(d, y + 22, "Your address. No name here.", "Date, with the month in words", "The reader\u2019s post and address", "Greeting", "Subject, in a few words", "Body: request first", "Close: faithfully goes with Sir", "Signature", "Name and position"))

d = D("the-same-complaint-twice", "What the bank can work with"); y = d.y + 6
for h, v in (("The angry letter", (("insults", 3, RED), ("threats", 2, RED), ("facts", 1, GOLD))), ("The firm letter", (("insults", 0, RED), ("threats", 0, RED), ("facts", 6, GOLD)))):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 18
    for s, n, c in v:
        d.text(20, y + 17, s, 14, 0, INK, 70)
        for i in range(n): d.add(R(92 + i * 46, y, 42, 24, c, 0, NAVY, 1))
        n or d.text(92, y + 17, "none", 14, 0, MUTED); y += 32
    y += 22
end(d, y - 6, "The six facts: amount, date, account, branch, complaint number, and a day by which to act.")

d = D("the-adverts-three-questions", "Three things were asked"); y = d.y + 4
end(d, table(d, y, ("They asked", "Letter A", "Letter B"), (("{b:OND}", "\u201cI am very hardworking.\u201d", "{h:OND, Offa, 2025}"), ("{b:Spreadsheets}", "\u201cI need this job.\u201d", "{h:Kept a shop\u2019s stock on one, for a year}"), ("{b:Communication}", "\u201cI am the best.\u201d", "{h:Taught 30 adults on Tuesdays}")), (20, 134, 252), 14), "Letter A may be from the better worker. The reader has no way to know.")

d = D("a-complaint-in-five-steps", "A complaint with dates"); y = d.y + 14
for i, (a, b) in enumerate((("10 February", "Bought. Receipt 00782."), ("25 February", "It stopped cooling."), ("2 March", "The technician came. No repair."), ("10 March", "This letter."), ("24 March", "\u201cPlease replace it by this date.\u201d"))):
    g = i == 4; d.add(C(32, y, 8, GOLD if g else WHITE, NAVY)); i < 4 and d.add(P(f"M32 {y+8:g}V{y+40:g}", s=NAVY, sw=1.6)); d.text(54, y + 5, a, 14.5, 1, NAVY, 100); d.text(158, y + 5, b, 14, 1 if g else 0, NAVY if g else INK, 226); y += 48
end(d, y + 8, "No adjectives are needed. The dates are angry enough.")

d = D("through-the-proper-channel", "Through the proper channel"); y = d.y + 6
bx = lambda x, y, w, s, c=WHITE, b=0: (d.add(R(x, y, w, 40, c, 0, NAVY, 1.2)), d.text(x + w / 2, y + 25, s, 14, b, NAVY, w - 6, "middle"))
d.text(20, y + 6, "A student writes to the principal", 14.5, 1, NAVY); y += 18
bx(20, y, 80, "Bisi"); bx(140, y, 112, "Form Master", CREAM, 1); bx(292, y, 88, "Principal", GOLD, 1); d.arrow(f"M100 {y+20:g}H138"); d.arrow(f"M252 {y+20:g}H290")
d.text(20, y + 62, "To: The Principal.   Through: The Form Master.", 14, 0, INK); y += 104
d.text(20, y + 6, "300 homes write to the council", 14.5, 1, NAVY); y += 18
bx(20, y, 150, "Chairman, Secretary", CREAM, 1); bx(250, y, 130, "The council", GOLD, 1); d.arrow(f"M170 {y+20:g}H248")
d.add(R(20, y + 72, 210, 46, WHITE, 0, RED, 1.6)); d.text(125, y + 92, "RECEIVED", 15, 1, RED, 190, "middle"); d.text(125, y + 110, "4 November 2027", 13.5, 0, RED, 190, "middle"); d.arrow(f"M315 {y+40:g}V{y+95:g}H232", c=RED)
end(d, y + 144, "Ask for the stamp on your own copy. It is your only witness.")

d = D("where-the-news-begins", "Where does the news begin?"); y = d.y + 6; k = 5
for h, g, s in (("\u201cHow are you? How is your mum? How\u2026\u201d", 33, "33 words, and no news yet"), ("\u201cI hope you and your family are well.\u201d", 12, "then: \u201cI passed my driving test.\u201d")):
    y = d.text(20, y + 8, h, 14.5, 0, INK, 360) - 6
    for i in range(33): d.add(R(20 + i * 10.9, y, 9.4, 30, MIST if i < g else GOLD, 0, NAVY, .8))
    d.text(20, y + 52, s, 14.5, 1, OCHRE); y += 84
end(d, y - 4, "One box for each word. Pale: greetings. Gold: news.")

d = D("lincolns-letter-measured", "Where Lincoln spends his words"); y = d.y + 6
y = bars(d, y, (("He has heard, and he is sorry", 33), ("Sorrow comes to all", 33), ("It will not always hurt like this", 60, GOLD), ("I know what I say", 22), ("What the memory will become", 33), ("Her mother", 9)), w=250)
end(d, y + 2, "Words in each part, counted in the text in this lesson. The longest part is about her tomorrow.")

d = D("what-an-elder-needs", "Five questions, answered"); y = d.y
y = sheet(d, y, "Dear Mr Akin, I am {h1:Tolu Bello, from your 2024 class.} I am applying {h2:for the state scholarship,} which asks for a letter from {h3:somebody who has taught me.} It is due {h4:on 15 June.} Would you be willing? {h5:I attach the form} and a list of my results.", 15.5)
end(d, notes(d, y + 4, "Who is this?", "What is it for?", "Why me?", "By when?", "What must I do?"), "He can say yes without ringing her.")

d = D("the-first-two-lines", "Before she opens anything"); y = d.y + 4; H = 262
phone(d, 20, y, 240, H); q = y + 24
for a, b, r, g in (("T. Alao", "Hello", "tomorrow", 0), ("Emeka 2good", "URGENT!!!", "no", 0), ("(no name)", "(no subject)", "no", 0), ("Deborah Ojo", "Request to use the school field, 17 May", "now", 1)):
    h = 66 if g else 48; d.add(R(27, q - 6, 226, h, CREAM if g else WHITE)); d.text(36, q + 12, a, 13.5, 1, NAVY, 210); d.text(36, q + 30, b, 13.5, 0, INK, 210); hline(d, 27, q + h - 6, 253, "#c3ccd6", 1); d.text(276, q + 20, r, 15, 1, OCHRE if g else MUTED, 110); q += h
d.text(276, y + 14, "Opened?", 14, 0, INK, 110)
end(d, y + H + 26, "The subject line is the envelope. Many letters are thrown away unopened.")

d = D("padding-and-facts", "What the office can use"); y = d.y
y = sheet(d, y, "I wish to most humbly and respectfully write to you in connection with the above captioned subject matter. Kindly be informed that I am a student of your noble institution and in view of the fact that I have not been able to {h:obtain my transcript} at this point in time, I am writing this letter to request for your assistance.", 14, head="61 words")
y = sheet(d, y, "I am a graduate of the {h:Department of Economics (matriculation number ECO/19/0452),} and I write to request {h:a copy of my transcript,} which I need for a postgraduate application {h:due on 30 June.}", 14.5, head="33 words")
end(d, y, "Shorter, and yet it holds far more.")

d = D("five-steps-of-a-no", "Five steps to a kind no"); y = d.y + 6
for h, s, g in (("Thank you", "\u201cWe were honoured to be asked.\u201d", 0), ("The reason", "\u201c\u2026 our own anniversary that day\u201d", 0), ("The decision", "\u201cWe are unable to attend.\u201d", 1), ("Another way", "\u201cWe would be glad to visit in November.\u201d", 0), ("Goodwill", "\u201cI will be in touch.\u201d", 0)):
    H = 58 if g else 46; d.add(R(20, y, 360, H, GOLD if g else WHITE, 0, NAVY, 1.4 if g else 1)); d.text(32, y + H / 2 + 5, h, 14.5, 1, NAVY, 100); d.text(140, y + (H / 2 + 5 if len(d.lines(s, 14, g, 232)) < 2 else H / 2 - 4), s, 14, g, NAVY if g else INK, 232); y += H + 5
end(d, y + 18, "Cover the gold line. Would the reader still know?")
