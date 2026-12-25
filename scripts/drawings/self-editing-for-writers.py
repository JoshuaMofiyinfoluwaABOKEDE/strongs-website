"""Lesson pictures for Self-Editing for Writers. Run: python3 scripts/drawings/self-editing-for-writers.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesson_charts import *

course("self-editing-for-writers")

d = D("four-levels-one-sentence", "One sentence, four levels"); y = d.y + 6
A = "As at the time of writing this report, it is pertinent to note that the attendance at the vocational training programme which was organised for youths in Osogbo was very very encouraging, with up to about 85 participants in attendance."
B = "Attendance at the vocational training programme for young people in Osogbo was encouraging: 85 people took part."
for h, s, n, c in (("The draft", "every word that came to mind", len(A.split()), RED), ("Line editing", "the clutter goes, and the news stays", len(B.split()), STEEL), ("Copyediting", "the register says 84, and not 85", len(B.split()), GOLD), ("Proofreading", "a stray hyphen in \u201cOsogbo\u201d has gone", len(B.split()), STEEL)):
    d.text(20, y + 6, h, 15, 1, NAVY); d.text(20, y + 26, s, 14, 0, INK); w = n * 6.8; d.add(R(20, y + 34, w, 22, c, 0, NAVY, 1)); d.text(28 + w, y + 50, f"{n} words", 14.5, 1, NAVY, 90); y += 80
end(d, y - 4, "Most of the words go at the first stage. The mistake that mattered was found at the second.")

d = D("when-the-errors-came-to-light", "Five times with the eye, once with the ear"); y = d.y + 6
for i in range(6):
    g = i == 5; d.text(96, y + 17, "listening" if g else f"reading {i+1}", 14, g, NAVY if g else INK, 90, "end")
    if g:
        for k in range(5): d.add(R(106 + k * 34, y, 30, 24, GOLD, 0, NAVY, 1.1))
        d.text(284, y + 17, "5 faults", 14.5, 1, NAVY, 90)
    else: d.add(P(f"M106 {y:g}v24", s=NAVY, sw=1.6)); d.text(114, y + 17, "nothing", 14, 0, MUTED, 90)
    y += 34
end(d, y + 16, "\u201cThe the.\u201d \u201cAlso to also.\u201d \u201cSo that so.\u201d \u201cWe will like.\u201d And who is \u201chim\u201d? The phone cannot mend what you wrote. So it reads it out.")

d = D("eight-small-decisions", "Eight decisions not yet made"); y = d.y
y = sheet(d, y, "The Youth Organisation held its annual {h1:Retreat} on {h2:3rd March} 2026. Over {h3:50} {h4:Youths} attended, and {h3:fifteen} volunteers {h5:organized} the programme. Each participant paid {h6:N2000,} and {h7:10 percent} of the funds went to the {h8:Children\u2019s Mission.}", 15)
end(d, notes(d, y + 2, "retreat: not a name", "3 March", "10 and above in figures: 50, 15", "young people", "-ise, as in \u201cOrganisation\u201d", "\u20a62,000", "per cent, two words", "Is this its name? Ask, and write it down.", size=13.5))

d = D("the-clutter-pass", "Under the pencil"); y = d.y
y = sheet(d, y, "{x:I wish to use this opportunity to state that it is very important for each and} every member of the choir {x:to actually make it a point of duty} to be {x:present} at rehearsals {x:on a regular basis. Due to the fact that} the anniversary is {x:coming up very soon,} {x:there are} many new songs {x:that} we {x:really} need to learn, {x:and in order to do that,} we {x:basically} need everyone {x:to be in attendance} at all rehearsals.", 15.5)
y = sheet(d, y - 4, "Every choir member needs to attend rehearsals regularly. The anniversary is close, and we have many new songs to learn. {h:Thank you for your commitment.}", 15.5, head="What was left, joined up")
end(d, y, "Most of it went. The one line that was added is a courtesy.")

d = D("how-long-must-she-hold-it", "How long must she wait?"); y = d.y + 6
A = "The youth fellowship, which was founded in 2010 by a group of university students who had returned from service year and wanted to reach young people in the community, now meets every Saturday.".split()
B = "The youth fellowship now meets every Saturday.".split()
for h, ws in (("Before", A), ("After", B)):
    m = next(i for i, w in enumerate(ws) if w == "meets"); d.text(20, y + 6, h, 15, 1, NAVY); y += 18
    for i in range(len(ws)): d.add(R(20 + i % 17 * 21.3, y + i // 17 * 21.3, 18, 18, GOLD if i < 3 else ROYAL if i == m else MIST, 0, NAVY, .9))
    y += (len(ws) - 1) // 17 * 21.3 + 40; d.text(20, y, f"{m-3} word{'s' if m-3 != 1 else ''} between them", 14.5, 1, RED if m > 9 else OCHRE); y += 32
end(d, key(d, y - 2, (GOLD, "who: \u201cThe youth fellowship\u201d"), (ROYAL, "what they do: \u201cmeets\u201d")) + 4, "The history can come in the next sentence. She will be able to listen to it then.")

d = D("whose-proposal-was-it", "Whose proposal was it?"); y = d.y + 46
def row(y, parts, arcs, c):
    x, X = 20, {}
    for s, k in parts:
        w = width(s, 15, 1 if k else 0); 
        if k: d.add(R(x - 2, y - 15, w + 4, 21, GOLD if k == 2 else MIST))
        d.text(x, y, s, 15, 1 if k else 0, NAVY if k else INK, 200); X[s] = x + w / 2; x += w + 5
    for a, b in arcs: h = 14 + abs(X[a] - X[b]) * .13; d.arrow(f"M{X[a]:g} {y-18:g}C{X[a]:g} {y-18-h:g} {X[b]:g} {y-18-h:g} {X[b]:g} {y-18:g}", 0, c)
row(y, (("Mrs Okon", 1), ("told", 0), ("Mrs Eze", 1), ("that", 0), ("her", 2), ("proposal", 0)), (("her", "Mrs Okon"), ("her", "Mrs Eze")), RED); d.text(20, y + 24, "had been accepted.", 15, 0, INK); d.text(20, y + 52, "Two arrows. The reader must guess.", 14.5, 1, RED); y += 134
mark(d, y, "{b:Mrs Eze\u2019s} proposal had been accepted, and Mrs Okon told her so.", 20, 360, 15); d.text(20, y + 52, "Only one woman is waiting to be told.", 14.5, 1, OCHRE)
end(d, y + 82, "Draw the arrow from every \u201cit\u201d, \u201cthis\u201d, \u201cthey\u201d and \u201cwhich\u201d.")

d = D("what-can-you-see", "What could you photograph?"); y = d.y
y = sheet(d, y, "At the end of the day, the seminar was a very nice event that had a positive impact on stakeholders and addressed many issues in this our time.", 16, head="Before") - 6
y = d.text(20, y, "Nothing.", 14.5, 1, RED) + 20
y = sheet(d, y, "The seminar gave {h:60 head teachers} practical ways to reduce dropout rates, including {h:home visits} and a {h:mid-morning meal.}", 16, head="After") - 6
end(d, d.text(20, y, "A room of teachers, a front door, a plate.", 14.5, 1, OCHRE) + 6, "")

d = D("who-is-speaking-to-whom", "Who is speaking, and to whom?"); y = d.y
y = table(d, y + 4, ("The memo says", "It sounds like"), (("{b:\u201cWe} are pleased to inform {b:you} \u2026\u201d", "a host at the door"), ("\u201cleave forms {b:are to be submitted} \u2026!\u201d", "a notice on a wall"), ("{r:\u201cStaff who fail to comply} will be dealt with.\u201d", "a policeman"), ("\u201cWe hope you enjoy your leave, {b:guys!!!}\u201d", "a friend at a party")), (20, 244), 15)
end(d, y + 4, "Any one of them could have written a good memo. All four together cannot.")

d = D("more-than-a-hundred", "Do the parts make the whole?"); y = d.y + 26; X = 300 / 100
for h, ps, c in (("The draft", (40, 50, 20), RED), ("The records", (40, 45, 15), OCHRE)):
    d.text(20, y + 4, h, 15, 1, NAVY); x = 20
    for n, f in zip(ps, (STEEL, MIST, CREAM)): d.add(R(x, y + 14, n * X, 40, f, 0, NAVY, 1.1)); d.text(x + (12 if n == 20 else n * X / 2), y + 40, str(n) if n != 20 else "20", 15, 1, NAVY, 50, "middle") if n != 20 else d.text(x + 5, y + 40, "20", 14, 1, NAVY, 50); x += n * X
    if sum(ps) > 100: d.add(R(320, y + 14, x - 320, 40, RED, 0, NAVY, 1.1))
    d.text(20, y + 78, f"= {sum(ps)} per cent", 15, 1, c); y += 108
d.add(f'<path d="M320 {d.y+18:g}V{y-26:g}" stroke="{NAVY}" stroke-width="1.6" stroke-dasharray="5 4"/>'); d.text(320, d.y + 12, "100", 13.5, 1, NAVY, 60, "middle")
end(d, key(d, y + 2, (STEEL, "parents"), (MIST, "the church"), (CREAM, "old students")) + 4, "No spelling checker in the world will show you the red part.")

d = D("the-committee-under-the-pencil", "The committee, corrected"); y = d.y
y = sheet(d, y, "The Committee have reviewed the proposals and {h1:it\u2019s} recommendations are as follows, / - {h2:to approve} the {h3:Budget.} / - {h2:Hiring} two new staff / - the Retreat {h4:should hold} in {h3:august.} / {h5:Each} of the members {h5:have} agreed to {h6:this, the} chairman will inform the {h7:NGO\u2019s.}", 15)
end(d, notes(d, y + 2, "its: belonging to the committee", "One form for every item: approve, hire, hold.", "budget, August", "should take place, or: hold the retreat", "Each \u2026 has", "Two sentences, joined by a comma.", "NGOs: more than one, and nothing owned"))

d = D("where-the-errors-hide", "Where nobody looks"); y = d.y
y = sheet(d, y, "{b:STRONG FAMILIES} {h1:CONFRENCE} {b:2026} / Theme: Building on the Rock / {h2:Saturday, 14 March 2026} / {h3:Christ Chapel Hall, Uyo} / Guest speaker: Rev Dr Mrs Grace Etim / Enquiries: {h4:0803 123 456}", 16)
end(d, notes(d, y + 4, "The largest word on the page, and everyone has read it as it should be.", "Right. But somebody had to open a calendar.", "Is it still booked? Ring the hall.", "Ten digits. Nobody will get through."))

d = D("five-days-with-one-report", "Five days with one report"); y = d.y + 16
y1, X, Y = line(d, y, [(1, 3400), (2, 3050), (3, 3020), (4, 3010), (5, 3000)], [(i, f"day {i}") for i in range(1, 6)], 170, (.8, 5.2), (2900, 3450), ((3000, "3,000"), (3200, "3,200"), (3400, "3,400")), ROYAL, 58, 372)
y = table(d, y1 + 12, ("Day", "What she does"), (("1", "finish the revision, and sleep"), ("2", "{h:clutter and sentences}"), ("3", "words, tone, {h:every figure}"), ("4", "copyedit; another pair of eyes"), ("5", "mend; proofread the PDF; send")), (20, 70), 14.5)
end(d, y + 2, "Above: the number of words. A long, flat line is not idleness. It is where the mistakes are found.")
