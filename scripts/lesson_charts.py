"""Ready-made charts and marked-up text for lesson pictures, built on lesson_drawing.py.
Use: from lesson_charts import *; course("<slug>"); d = D("name", "Title"); y = bars(d, d.y, rows); end(d, y, "note")"""
import re
from lesson_drawing import *

GREY, STEEL, OCHRE, PALE = "#8a95a3", "#b9c8d8", "#7a5a10", "#fbf8ef"


def end(d, y, s=""):
    """Closes a picture, with an optional note under it."""
    d.save(d.text(20, y + 8, s, 13.5, 0, INK, 360) - 10 if s else y - 12)


def key(d, y, *items):
    """Colour key: (colour, words) pairs, one on each line."""
    for c, s in items:
        d.add(R(20, y - 12, 14, 14, c, 0, NAVY, 1)); y = d.text(42, y, s, 14, 0, INK, 338) + 5
    return y


def bars(d, y, rows, top=None, unit="", h=22, w=290, c=STEEL):
    """Horizontal bars. rows: (label, value[, colour[, words shown instead of the value]])."""
    top = top or max(r[1] for r in rows)
    for r in rows:
        col = r[2] if len(r) > 2 and r[2] else c; s = r[3] if len(r) > 3 else f"{r[1]:g}{unit}"
        y = d.text(20, y + 6, r[0], 14, 1 if col == GOLD else 0, NAVY if col == GOLD else INK, 360) - 9
        b = max(r[1] / top * w, 1.5); d.add(R(20, y, b, h, col, 0, NAVY, 1)); d.text(28 + b, y + h / 2 + 5.5, s, 14.5, 1, NAVY, 380 - 28 - b + 20); y += h + 20
    return y


def stack(d, y, rows, w=360, h=36, total=None):
    """Bars split into parts. rows: (label, right-hand words, ((n, colour), ...)). Numbers are printed inside wide parts."""
    top = total or max(sum(n for n, _ in r[2]) for r in rows)
    for lab, right, parts in rows:
        d.text(20, y + 6, lab, 14.5, 1, NAVY, 250); d.text(380, y + 6, right, 14, 0, INK, 170, "end"); x = 20
        for n, c in parts:
            b = n * w / top; d.add(R(x, y + 15, b, h, c, 0, NAVY, 1.1))
            if b > 24: d.text(x + b / 2, y + 15 + h / 2 + 5, f"{n:g}", 14, 1, WHITE if c in (NAVY, ROYAL, RED, DEEP) else NAVY, 60, "middle")
            x += b
        y += h + 40
    return y


STYLE = {"": (INK, 0), "b": (NAVY, 1), "u": (INK, 0), "x": (RED, 0), "h": (NAVY, 0), "m": (MUTED, 0), "r": (RED, 1), "i": (ROYAL, 1)}


def mark(d, y, text, x=20, w=360, size=15.5, lead=1.62):
    """Marked-up text. Plain words, with {k:words}: b bold, u underlined in ochre, x struck out, h highlighted, m muted, r red bold, i blue bold.
    A small number after the words, {u3:words}, puts a numbered circle above them. '/' alone starts a new line. Returns the next free line."""
    if re.search(r"\{[a-z]\d", text): lead = max(lead, 2)
    x0, lh, gap = x, size * lead, size * .29
    for m in re.finditer(r"\{([a-z])(\d*):([^}]*)\}(\S*)|(\S+)", text):
        k, n, body, tail, plain = m[1] or "", m[2], m[3], m[4] or "", m[5]
        if plain == "/": x = x0; y += lh; continue
        ws = body.split() if body else [plain]
        for i, s in enumerate(ws):
            t = tail if i == len(ws) - 1 else ""; c, b = STYLE[k]; ww = width(s, size, b); tw = width(t, size)
            if x + ww + tw > x0 + w and x > x0: x = x0; y += lh
            nx = x + ww + (gap if i < len(ws) - 1 else 0)
            if k == "h": d.add(R(x - 1.5, y - size * .92, nx - x + 3, size * 1.25, CREAM))
            d.text(x, y, s, size, b, c, 400)
            if k == "u": d.add(P(f"M{x:g} {y+4.5:g}H{nx:g}", s=GOLD, sw=2.6))
            if k == "x": d.add(P(f"M{x-1:g} {y-size*.32:g}H{nx+1:g}", s=RED, sw=1.6))
            if n and i == 0: d.add(C(x + 4, y - size - 4.6, 6.8, WHITE, NAVY)); d.text(x + 4, y - size - 1, n, 10.5, 1, NAVY, 20, "middle")
            if t: d.text(x + ww, y, t, size, 0, INK, 400)
            x += ww + tw + gap
    return y + lh


def sheet(d, y, text, size=14.5, lead=1.62, fill=PALE, head=""):
    """Marked-up text on a sheet of paper."""
    at = len(d.e); q = y + 32
    if head: d.text(34, q - 3, head, 14.5, 1, NAVY, 330); hline(d, 34, q + 6, 366, NAVY, 1); q += 30
    q = mark(d, q, text, 34, 332, size, lead); h = q - y - size * (max(lead, 2) if re.search(r"\{[a-z]\d", text) else lead) + 16
    d.e.insert(at, R(20, y, 360, h, fill, 0, NAVY, 1.4)); return y + h + 26


def notes(d, y, *items, size=14):
    """Numbered notes that match the circles in marked-up text."""
    for i, s in enumerate(items, 1):
        d.add(C(28, y - 5, 8.5, WHITE, NAVY)); d.text(28, y - .8, str(i), 11.5, 1, NAVY, 20, "middle"); y = d.text(46, y, s, size, 0, INK, 334) + 5
    return y


def table(d, y, head, rows, cols, size=13.5):
    """Ruled table with marked-up cells. cols: left edge of each column."""
    ws = [b - a - 10 for a, b in zip(cols, list(cols[1:]) + [386])]
    for x, s, w in zip(cols, head, ws): d.text(x, y + 6, s, 13.5, 1, NAVY, w)
    y += 14; hline(d, 20, y, 380, NAVY, 1.4)
    for r in rows:
        z = max(mark(d, y + 21, s, x, w, size, 1.4) for x, s, w in zip(cols, r, ws)); y = z - 9; hline(d, 20, y, 380, "#b8c0ca", .9)
    return y + 22


def line(d, y, pts, xs, h=190, xr=None, yr=None, ylab=(), c=ROYAL, x0=48, x1=372, axes=1, dash=0):
    """Line graph. pts: (x, y) values; xs: (value, words) under the axis; ylab: (value, words) at the side. Returns (next y, X, Y)."""
    xr = xr or (min(p[0] for p in pts), max(p[0] for p in pts)); yr = yr or (0, max(p[1] for p in pts)); b = y + h
    X = lambda v: x0 + (v - xr[0]) / (xr[1] - xr[0]) * (x1 - x0); Y = lambda v: b - (v - yr[0]) / (yr[1] - yr[0]) * h
    if axes:
        for v, s in ylab: d.add(P(f"M{x0:g} {Y(v):g}H{x1:g}", s="#d5dbe2", sw=1)); d.text(x0 - 7, Y(v) + 4.5, s, 12.5, 0, MUTED, 60, "end")
        d.add(P(f"M{x0:g} {y:g}V{b:g}H{x1:g}", s=NAVY, sw=1.4))
        for v, s in xs: d.text(X(v), b + 18, s, 12.5, 0, INK, 90, "middle")
    d.add(f'<path d="M{"L".join(f"{X(a):g} {Y(q):g}" for a, q in pts)}" fill="none" stroke="{c}" stroke-width="2.8"' + (' stroke-dasharray="6 5"' if dash else "") + "/>")
    for a, q in pts: d.add(C(X(a), Y(q), 4, GOLD, NAVY))
    return b + 42, X, Y


def tree(d, y, node, x=20, depth=0):
    """Indented tree: (words, [children]). Returns the next free line."""
    s, kids = node; y0 = y
    y = d.text(x + 8, y, s, 14, 1 if not depth else 0, NAVY if not depth else INK, 372 - x - 8) + 8
    for k in kids:
        d.add(P(f"M{x+14:g} {y0+7:g}V{y-5:g}H{x+28:g}", s=GREY, sw=1.3)); y = tree(d, y, k, x + 24, depth + 1)
    return y
