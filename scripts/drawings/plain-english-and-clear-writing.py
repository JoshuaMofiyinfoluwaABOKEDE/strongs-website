"""Lesson pictures for Plain English and Concise Writing. Run: python3 scripts/drawings/plain-english-and-clear-writing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("plain-english-and-clear-writing")

d = D("two-clocks", "What does a notice cost?"); y = d.y + 6
for h, m, t, q, c in (("The official version", 300, "200 people \u00d7 90 seconds = 5 hours", 38, STEEL), ("The plain version", 67, "200 people \u00d7 20 seconds = 1 hour 7 minutes", 4, GOLD)):
    d.text(20, y + 6, h, 15, 1, NAVY); d.add(R(20, y + 16, m * 1.2, 26, c, 0, NAVY, 1.1)); d.text(20, y + 62, t, 14, 0, INK)
    for i in range(q): d.add(R(20 + i % 19 * 18.6, y + 74 + i // 19 * 18.6, 15, 15, c, 0, NAVY, .9))
    y += 74 + ((q - 1) // 19 + 1) * 18.6 + 14; d.text(20, y, f"{q} still ask at the desk", 14, 0, INK); y += 34
end(d, y - 6, "The plain one took the writer ten minutes longer.")

d = D("two-orders-of-telling", "Whose order is it in?"); y = d.y + 8
A = ("History of the fund", "Three meetings", "The reasons", "The change", "What to do"); B = ("The change", "Does it affect me?", "What to do", "The reasons")
d.text(20, y, "The writer\u2019s order", 14, 1, NAVY); d.text(230, y, "The reader\u2019s", 14, 1, NAVY); y += 14; pa, pb = {}, {}
for i, s in enumerate(A): g = s == "The change"; d.add(R(20, y + i * 46, 150, 36, GOLD if g else MIST, 0, NAVY, 1.1)); d.text(95, y + i * 46 + 23, s, 13.5, g, NAVY, 144, "middle"); pa[s] = y + i * 46 + 18
for i, s in enumerate(B): g = s == "The change"; d.add(R(230, y + i * 46, 150, 36, GOLD if g else MIST, 0, NAVY, 1.1)); d.text(305, y + i * 46 + 23, s, 13.5, g, NAVY, 144, "middle"); pb[s] = y + i * 46 + 18
for s in A:
    if s in pb: g = s == "The change"; d.add(P(f"M170 {pa[s]:g}L230 {pb[s]:g}", s=GOLD if g else GREY, sw=3 if g else 1.5))
end(d, y + 5 * 46 + 16, "Two of the writer\u2019s five join up with nothing. The reader never asked about them. One of the reader\u2019s has no answer at all.")

d = D("where-it-fails", "A circular\u2019s report card"); y = d.y + 6
for h, s, v in (("Relevant", "The new date matters. The board meeting does not.", 5), ("Findable", "The date is buried in the middle.", 1), ("Understandable", "\u201cThereat\u201d. \u201cCommence\u201d. One endless sentence.", 3), ("Usable", "No old date to compare. Nobody to ask.", 0)):
    d.text(20, y + 6, h, 15, 1, NAVY)
    for i in range(10): d.add(R(170 + i * 21, y - 8, 18, 18, GOLD if i < v else WHITE, 0, NAVY, 1))
    y = d.text(20, y + 30, s, 14, 0, INK) + 18
end(d, y - 4, "Nine marks out of forty. The parents will arrive on the wrong Monday.")

d = D("same-payment-four-names", "One payment, four names"); y = d.y
y = sheet(d, y, "The development {h1:levy} for the term is \u20a65,000. The {h2:fee} should reach the bursar by Friday. Pupils whose {h3:dues} are outstanding will not sit the test, and the {h4:charge} is not refundable.", 15.5, head="What the school wrote")
d.text(20, y + 2, "What a worried parent adds up", 14.5, 1, RED); y += 14
for i in range(4): d.add(R(20 + i * 90, y, 86, 34, WHITE, 0, RED, 1.3)); d.text(63 + i * 90, y + 22, "\u20a65,000", 14.5, 0, RED, 80, "middle")
y += 62
y = sheet(d, y, "The development {h:fee} is \u20a65,000 this term. Please pay the {h:fee} to the bursar by Friday. Pupils must pay it before the test. We cannot refund the {h:fee.}", 15.5, head="One name")
end(d, y, "At school we were told not to repeat a word. In a notice, repeat it.")

d = D("the-long-sentence-unpacked", "One lorry, or five baskets?"); y = d.y + 8
CC = (GOLD, STEEL, MIST, CREAM, DEEP)
d.text(20, y + 4, "One sentence", 14.5, 1, NAVY); y += 14
for i, c in enumerate(CC): d.add(R(20 + i * 72, y, 72, 40, c, 0, NAVY, 1.1))
y = d.text(20, y + 62, "The reader must carry all five to the full stop.", 14, 0, RED) + 20
d.text(20, y, "Five sentences", 14.5, 1, NAVY); y += 14
for s, c in (("Do it by Friday.", GOLD), ("A guarantor must sign.", STEEL), ("He must be on grade level 12 or above.", MIST), ("We cannot accept forms after Friday.", CREAM), ("If you are late, apply next year.", DEEP)): d.add(R(20, y, 72, 30, c, 0, NAVY, 1.1)); d.text(106, y + 20, s, 14.5, 0, INK, 276); y += 38
end(d, y + 14, "She can put each one down before she picks up the next.")

d = D("one-date-two-days", "One date, two days"); y = d.y + 10
d.add(R(95, y, 210, 50, PALE, 0, NAVY, 1.5)); d.text(200, y + 34, "03/04/2026", 25, 1, NAVY, 200, "middle"); y += 50
for x, w, m, n, k in ((20, "read in Lagos", "April", "3", "Friday"), (220, "read in New York", "March", "4", "Wednesday")):
    d.arrow(f"M{170 if x < 100 else 230} {y+4:g}L{x+80:g} {y+32:g}"); d.text(x + 80, y + 52, w, 14, 0, INK, 160, "middle"); d.add(R(x, y + 62, 160, 34, NAVY)); d.text(x + 80, y + 85, m, 16, 1, WHITE, 150, "middle"); d.add(R(x, y + 96, 160, 88, WHITE, 0, NAVY, 1.5)); d.text(x + 80, y + 146, n, 42, 1, NAVY, 100, "middle"); d.text(x + 80, y + 172, k, 14, 0, INK, 150, "middle")
y += 210; d.add(R(60, y, 280, 42, GOLD, 0, NAVY, 1.5)); d.text(200, y + 28, "Friday 3 April 2026", 19, 1, NAVY, 270, "middle")
end(d, y + 68, "Write the month as a word, and the day as a check.")

d = D("how-far-to-the-news", "How far to the news?"); y = d.y + 6
A = "Dear Brethren, Greetings in Jesus' name. As you are aware, the church has been planning its annual convention for some months now, and the planning committee has met several times. At the last meeting, after careful prayer and consideration of the venue situation, which has been challenging due to renovations at the main auditorium, it was agreed that the convention, which was earlier fixed for 14\u201316 August, will now take place on 21\u201323 August at the Youth Centre.".split()
B = "Dear members, The annual convention has moved to 21\u201323 August at the Youth Centre, because the main auditorium is being renovated. Please update your plans. All other arrangements, including times and registration, are unchanged. Thank you, and God bless you.".split()
for h, ws, a, b in (("First email", A, A.index("will"), len(A)), ("Second email", B, B.index("The"), B.index("Centre,") + 1)):
    d.text(20, y + 6, h, 15, 1, NAVY); y += 18
    for i in range(len(ws)): d.add(R(20 + i % 20 * 18.1, y + i // 20 * 18.1, 15, 15, GOLD if a <= i < b else MIST, 0, NAVY, .9))
    y += (len(ws) - 1) // 20 * 18.1 + 38; d.text(20, y, f"The news begins at word {a+1}.", 14.5, 1, RED if a > 30 else OCHRE); y += 34
end(d, y - 6, "Each square is one word. Both emails begin with a greeting, and both are courteous.")

d = D("a-notice-opened-out", "Open on Saturday at two?"); y = d.y
y = sheet(d, y, "The clinic is open Monday to Friday from 8am to 4pm and on Saturdays from {h:9am to 1pm} and is closed on Sundays and public holidays and antenatal clinics take place on Tuesdays and Thursdays while immunisation is on Wednesdays \u2026", 14) - 8
d.text(20, y, "Found in 19 seconds.", 14.5, 1, RED); y += 18
y = table(d, y + 8, ("Day", "Hours"), (("Monday to Friday", "8am to 4pm"), ("{b:Saturday}", "{h:9am to 1pm}"), ("Sunday, public holidays", "Closed")), (20, 230), 15)
d.text(20, y, "Found in 3 seconds. The answer is no.", 14.5, 1, OCHRE)
end(d, y + 26, "(Invented times. Try it with a friend and a watch.)")

d = D("what-the-preview-shows", "Before she opens it"); y = d.y + 6
for t, s, n, c in (("Residents\u2019 group \u00b7 now", "Good evening esteemed members!!! Trust\u2026", "She will read it later. She will not.", RED), ("Residents\u2019 group \u00b7 now", "REMINDER: Meeting this Saturday, 4pm, at\u2026", "She knows already.", OCHRE)):
    d.add(R(20, y, 360, 84, NAVY)); d.add(R(30, y + 10, 340, 64, WHITE)); d.text(42, y + 31, t, 13, 0, MUTED, 310); d.text(42, y + 56, s, 14.5, 1, NAVY, 322); y = d.text(20, y + 108, n, 14.5, 1, c) + 14
end(d, y, "A small screen shows about forty letters. Spend them on the news.")

d = D("marked-up-letter", "What this letter does"); y = d.y
y = sheet(d, y, "{h1:Dear Sir/Madam,} It has been observed from our records that the sum of \u20a645,000 being balance of school fees remains outstanding {h2:as at date.} You are hereby requested to {h3:liquidate the said sum} on or before 30/10 failing which {h4:your ward shall be debarred} from writing the examinations. {h5:Please treat as urgent.} Bursar.", 15)
end(d, notes(d, y + 2, "She has taught their daughter for two years, and does not use their name.", "Which date?", "She means \u201cpay it\u201d.", "The first mention of the child is a threat.", "How? Where? And if they have paid already?"))

d = D("one-box-at-a-time", "The same answers, asked twice"); y = d.y + 4
d.text(20, y + 4, "Before", 15, 1, NAVY); y += 14
for s in ("PARTICULARS OF APPLICANT", "D.O.B.", "N.O.K. (DETAILS)"): d.add(R(20, y, 360, 32, WHITE, 0, NAVY, 1)); d.text(28, y + 21, s, 12.5, 0, INK, 200); y += 32
y += 34; d.text(20, y, "After", 15, 1, NAVY); y += 26
for q, bs in (("What is your full name?", ((360, ""),)), ("What is your date of birth? (for example, 14 March 1990)", ((70, "day"), (170, "month"), (100, "year"))), ("Whom should we call in an emergency?", ((210, "name"), (140, "phone number")))):
    y = d.text(20, y, q, 14.5, 1, NAVY) - 10; x = 20
    for w, s in bs: d.add(R(x, y, w, 34, PALE, 0, NAVY, 1.2)); s and d.text(x + 4, y + 50, s, 12.5, 0, MUTED, w); x += w + 10
    y += 80 if bs[0][1] else 62
end(d, y - 14, "Nobody needs to ask what goes in the box.")

d = D("what-three-readers-find", "What three readers find"); y = d.y + 14
y1, X, Y = line(d, y, [(0, 2), (1, 6), (2, 9), (3, 10), (4, 11), (5, 11)], [(0, "you"), (1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5")], 200, (-.3, 5.2), (0, 12), ((6, "6"), (12, "12")))
d.add(C(X(3), Y(10), 7.5, GOLD, NAVY)); d.text(X(0) + 14, Y(2) + 5, "the writer, alone", 14, 1, RED, 160); d.text(212, y1 - 2, "readers who try it", 13, 0, MUTED, 160, "middle")
end(d, y1 + 24, "Problems found, out of 12. (Invented figures, to show a pattern.) The first reader is worth more than all your rereading.")
