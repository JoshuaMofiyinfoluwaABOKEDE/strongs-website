"""Draws the memory chart for every writing course and puts it in the last lesson.
Edit scripts/memory/charts.txt, then run: python3 scripts/memory/draw.py [slug ...]
Afterwards: node scripts/short-build.mjs <slug ...>"""
import math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
import lesson_drawing as L
from lesson_drawing import *

SOFT, RULE, STEEL = "#f3ead0", "#d3dae2", "#b9c8d8"
q = lambda s: re.sub(r'(^|[\s(])"', "\\1\u201c", s).replace('"', "\u201d").replace("'", "\u2019")


def fit(d, s, sizes, b, w):
    """The largest size at which every word fits the width."""
    for z in sizes:
        if all(width(x, z, b) <= w for x in s.split()): return z
    raise SystemExit(f"{d.name}: {s!r} does not fit {w}")


def split(r):
    a, _, c = re.sub(r"\? (?=[A-Z])", "?: ", r, count=1).partition(": ") if ": " not in r else r.partition(": "); return a.strip(), c.strip()


def cap(s): return s[:1].upper() + s[1:]


def acro(d, rows, o):
    y = d.y
    for r in rows:
        k, rest = r.split(" ", 1); a, c = split(rest)
        ls = d.lines(cap(c), 14, 0, 288); h = 30 + len(ls) * 18.5
        d.add(R(20, y, 54, h, NAVY) + T(47, y + h / 2 + 11, k, 32, 1, WHITE, "middle")); hline(d, 74, y + h, 380, RULE, 1)
        d.text(88, y + 19, a, 15, 1, NAVY, 290); d.text(88, y + 38, cap(c), 14, 0, INK, 288); y += h + 3
    return y + 6


def steps(d, rows, o):
    y = d.y; ys = []
    for i, r in enumerate(rows):
        a, c = split(r); ls = d.lines(cap(c), 14, 0, 318); ys.append(y + 13); at = y
        d.text(60, y + 18, a, 15, 1, NAVY, 318); y = d.text(60, y + 37, cap(c), 14, 0, INK, 318) + 6
        if i < len(rows) - 1: hline(d, 60, y - 11, 380, RULE, 1)
    d.e.insert(1, P(f"M34 {ys[0]:g}V{ys[-1]:g}", s=NAVY, sw=1.6))
    for i, t in enumerate(ys): d.dot(34, t, i + 1)
    return y


def tree(d, rows, o):
    y = d.y; mids = []; n = len(rows)
    for r in rows:
        a, c = split(r); leaves = [cap(x.strip()) for x in c.split(";")]; top = y; lh = []
        for x in leaves: z = d.text(196, y + 17, x, 14, 0, INK, 184); lh.append(y + 12); y = z - 6
        h = y - top; m = top + h / 2 - 1; al = d.lines(a, 14, 1, 112); bh = 16 + len(al) * 18.5; mids.append(m)
        d.add(R(36, m - bh / 2, 128, bh, NAVY)); d.text(100, m - bh / 2 + 21, a, 14, 1, WHITE, 112, "middle")
        d.add("".join(P(f"M164 {m:g}H178V{t:g}H190", s=ROYAL, sw=1.3) for t in lh)); y += 14
    d.add(P(f"M20 {mids[0]:g}V{mids[-1]:g}" + "".join(f"M20 {m:g}H36" for m in mids), s=NAVY, sw=1.8)); return y - 6


def grid(d, rows, o):
    cols = [x.strip() for x in o["cols"].split("|")]; n = len(cols); y = d.y; cells = [[q(x.strip()) for x in r.split(" | ")] for r in rows]
    for r in cells: assert len(r) == n + 1, (d.name, r)
    need = [max(max(width(w, 13, k == 0) for w in r[k].split()) for r in cells + [[""] + cols] if r[k]) for k in range(n + 1)]
    tot = [max(width(r[k], 13, k == 0) for r in cells + [[""] + cols]) for k in range(n + 1)]
    room = 360 - 12 * (n + 1); need = [x + 1 for x in need]; assert sum(need) <= room, (d.name, "too wide", sum(need), room)
    lo, hi = 0, 400  # share the space: each column gets min(total, level), never less than its longest word
    for _ in range(40):
        mid = (lo + hi) / 2
        if sum(max(a, min(b + 1, mid)) for a, b in zip(need, tot)) <= room: lo = mid
        else: hi = mid
    w = [max(a, min(b + 1, lo)) for a, b in zip(need, tot)]; ex = (room - sum(w)) / (n + 1); w = [a + ex + 12 for a in w]
    X = [20]
    for a in w: X.append(X[-1] + a)
    hh = max(len(d.lines(c, 13, 1, w[k + 1] - 11)) for k, c in enumerate(cols)) * 17.2 + 13
    d.add(R(20, y, 360, hh, NAVY))
    for k, c in enumerate(cols): d.text(X[k + 1] + 6, y + 20, c, 13, 1, WHITE, w[k + 1] - 11)
    y += hh
    for i, r in enumerate(cells):
        h = max(len(d.lines(c, 13, k == 0, w[k] - 11)) for k, c in enumerate(r)) * 17.2 + 13
        if i % 2: d.add(R(20, y, 360, h, "#f3f5f7"))
        for k, c in enumerate(r): d.text(X[k] + 6, y + 20, c, 13, k == 0, NAVY if k == 0 else INK, w[k] - 11)
        y += h
    d.add(P("".join(f"M{x:g} {d.y+hh:g}V{y:g}" for x in X[1:-1]), s=RULE, sw=1) + R(20, d.y, 360, y - d.y, "none", 0, NAVY, 1.3)); return y + 6


def pairs(d, rows, o):
    a, b = [x.strip() for x in o["cols"].split("|")]; y = d.y; two = [[q(x.strip()) for x in r.split(" | ")] for r in rows]
    y0 = y; d.add(R(20, y, 174, 30, STEEL) + R(206, y, 174, 30, NAVY)); d.text(30, y + 20, a, 13.5, 1, NAVY, 160); d.text(216, y + 20, b, 13.5, 1, WHITE, 160); y += 30
    for l, r in two:
        h = max(len(d.lines(l, 14, 0, 158)), len(d.lines(r, 14, 1, 156))) * 18.5 + 12
        d.text(30, y + 20, l, 14, 0, INK, 158); d.text(216, y + 20, r, 14, 1, NAVY, 156)
        d.add(P(f"M196 {y+h/2-4:g}l6 4l-6 4", s=ROYAL, sw=1.6)); y += h; hline(d, 20, y, 194, RULE, 1); hline(d, 206, y, 380, RULE, 1)
    return y + 6


def levels(d, rows, o):
    y = d.y; n = len(rows); inks = ("#0b1f3a", "#164e8a", "#54728c", "#b9c8d8", "#e6ebf1")
    for i, r in enumerate(rows):
        a, c = split(r); x = 20 + i * 14; w = 360 - 2 * (x - 20) if o.get("shape") else 360 - (x - 20); ls = d.lines(cap(c), 14, 0, w - 24); h = 34 + len(ls) * 18.5
        ink = WHITE if i < 3 else NAVY; d.add(R(x, y, w, h, inks[i])); d.text(x + 12, y + 21, a, 15, 1, ink, w - 24); d.text(x + 12, y + 41, cap(c), 14, 0, ink if i < 3 else INK, w - 24); y += h + 3
    return y + 4


def ring(d, rows, o):
    n = len(rows); cx, cy, r = 200, d.y + 132, 100; pts = []
    d.add(C(cx, cy, r, "none", NAVY))
    for i in range(n):
        t = -math.pi / 2 + 2 * math.pi * i / n; m = t + math.pi / n; pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
        ax, ay, u = cx + r * math.cos(m), cy + r * math.sin(m), m + math.pi / 2; k = 7
        d.add(P(f"M{ax-k*math.cos(u-.5):.1f} {ay-k*math.sin(u-.5):.1f}L{ax:.1f} {ay:.1f}L{ax-k*math.cos(u+.5):.1f} {ay-k*math.sin(u+.5):.1f}", s=NAVY, sw=1.8))
    z = d.lines(o["centre"], 16, 1, 110); d.text(cx, cy + 6 - (len(z) - 1) * 10, o["centre"], 16, 1, ROYAL, 110, "middle")
    for i, ((x, y), row) in enumerate(zip(pts, rows)):
        d.dot(round(x, 1), y, i + 1); a = split(row)[0]; c = math.cos(-math.pi / 2 + 2 * math.pi * i / n)
        if abs(c) < .2: d.text(x, y - 19 if y < cy else y + 27, a, 13.5, 1, NAVY, 130, "middle")
        else: d.text(x + (18 if c > 0 else -18), y + 5, a, 13.5, 1, NAVY, 380 - x - 16 if c > 0 else x - 34, "start" if c > 0 else "end")
    y = cy + r + 50
    for i, row in enumerate(rows): d.dot(34, y, i + 1); y = d.text(56, y + 5, cap(split(row)[1]), 14, 0, INK, 322) + 11
    return y - 14


def scale(d, rows, o):
    a, b = [x.strip() for x in o["ends"].split("|")]; y = d.y; n = len(rows); top = y + 8
    d.text(20, y + 12, a, 13.5, 1, MUTED, 340); y += 30; y0 = y
    for i, r in enumerate(rows):
        h, c = split(r); w = 40 + i * (70 / (n - 1)); d.add(R(20, y, w, 38, ("#e6ebf1", "#b9c8d8", "#54728c", "#164e8a", "#0b1f3a")[i if n == 5 else (0, 1, 3, 4)[i]]))
        d.text(144, y + 16, h, 14.5, 1, NAVY, 236); d.text(144, y + 34, cap(c), 13.5, 0, INK, 236); y += 46
    d.text(20, y + 12, b, 13.5, 1, NAVY, 340); return y + 26


def bars(d, rows, o):
    y = d.y; v = [int(split(r)[1]) for r in rows]; k = 250 / max(v)
    for i, (r, n) in enumerate(zip(rows, v)):
        d.text(20, y + 14, split(r)[0], 14.5, 1, NAVY, 300); d.add(R(20, y + 22, n * k, 24, (STEEL, ROYAL, NAVY, GOLD)[i])); d.text(28 + n * k, y + 39, f"{n} {o['unit']}", 14, 0, INK, 100); y += 62
    return y


def alt(form, title, rows, o):
    head = {"acro": "Memory chart. The first letters spell a word", "ring": "Memory chart drawn as a circle", "grid": "Memory chart in rows and columns", "pairs": "Memory chart in pairs", "tree": "Memory chart with branches", "levels": "Memory chart in levels"}.get(form, "Memory chart")
    c = f" Columns: {o['cols'].replace(' | ', ', ')}." if "cols" in o else ""
    body = "; ".join(r.replace(" | ", ", ") for r in rows)
    return re.sub(r"[\[\]]", "", f"{head}: {title}.{c} {body}.").replace('"', "'").replace("\\", "")


only = set(sys.argv[1:]); n = 0
for m in re.finditer(r"^=== (\S+) \| (\w+) \| (.+)\n([\s\S]*?)(?=^=== |\Z)", open(f"{HERE}/charts.txt", encoding="utf8").read(), re.M):
    slug, form, title, body = m[1], m[2], m[3].strip(), m[4].strip().split("\n")
    if only and slug not in only: continue
    o = {k: v for k, v in (re.match(r"(cols|foot|centre|ends|unit|shape): (.*)", l).groups() for l in body if re.match(r"(cols|foot|centre|ends|unit|shape): ", l))}
    rows = [l for l in body if not re.match(r"(cols|foot|centre|ends|unit|shape): ", l)]
    course(slug); d = D("memory-chart", q(title)); raw = rows
    y = globals()[form](d, [q(r) for r in rows] if form not in ("grid", "pairs") else rows, o)
    y = d.text(20, y + 18, q(o["foot"]), 13.5, 0, MUTED, 360)
    sys.stdout = open(os.devnull, "w"); d.save(y - 10); sys.stdout = sys.__stdout__
    p = f"{HERE}/../../content-src/short/{slug}.md"; s = open(p, encoding="utf8").read()
    pic = f'![{alt(form, title, raw, o)}](/courses/{slug}/memory-chart.svg "Copy this chart by hand, then cover it and draw it again tomorrow.")'
    if "/memory-chart.svg" in s: s = re.sub(r"^!\[[^\n]*/memory-chart\.svg[^\n]*$", lambda _: pic, s, flags=re.M)
    else:
        end = s.index("\n@assignment"); i = s.rfind("\n### Key takeaways", 0, end)
        if i < s.rfind("\n## ", 0, end): i = s.rfind("\n### Quiz", 0, end)
        s = s[:i].rstrip("\n") + "\n\n### Remember it\n" + pic + "\n\n" + s[i + 1:]
    open(p, "w", encoding="utf8").write(s); n += 1
print(n, "memory charts")
