"""Checks quoted Scripture in a course against a KJV text.
Run: python3 scripts/quote-check.py <kjv.json> <course.md>
kjv.json: a list of 66 books in order, each {"chapters": [[verse, ...], ...]} (public-domain KJV).
Prints every quotation followed by a reference whose words are not found in that place."""
import json, re, sys

BOOKS = "Genesis Exodus Leviticus Numbers Deuteronomy Joshua Judges Ruth 1_Samuel 2_Samuel 1_Kings 2_Kings 1_Chronicles 2_Chronicles Ezra Nehemiah Esther Job Psalm Proverbs Ecclesiastes Song_of_Solomon Isaiah Jeremiah Lamentations Ezekiel Daniel Hosea Joel Amos Obadiah Jonah Micah Nahum Habakkuk Zephaniah Haggai Zechariah Malachi Matthew Mark Luke John Acts Romans 1_Corinthians 2_Corinthians Galatians Ephesians Philippians Colossians 1_Thessalonians 2_Thessalonians 1_Timothy 2_Timothy Titus Philemon Hebrews James 1_Peter 2_Peter 1_John 2_John 3_John Jude Revelation".replace("_", "~").split()
BOOKS = [b.replace("~", " ") for b in BOOKS]
kjv = json.loads(open(sys.argv[1], encoding="utf-8-sig").read())
norm = lambda s: re.sub(r"[^a-z ]", "", re.sub(r"\{([^}]*:[^}]*)\}", "", s).lower().replace("-", " ")).split()
src = open(sys.argv[2], encoding="utf8").read()
pat = re.compile(r"[\"'“‘]([^\"“”\n]{6,400}?)[\"'”’][.,;]?[^\"\n(]{0,40}\((" + "|".join(sorted(BOOKS, key=len, reverse=True)) + r") (\d+):(\d+)(?:[-–](\d+))?")
n = bad = 0
for q, b, c, v, e in pat.findall(src):
    ch = kjv[BOOKS.index(b)]["chapters"][int(c) - 1]
    text = " " + " ".join(norm(" ".join(ch[int(v) - 1:int(e or v)]))) + " "
    n += 1
    for part in re.split(r"…|\.\.\.", q):
        w = " ".join(norm(part))
        if w and f" {w} " not in text:
            bad += 1; print(f"CHECK {b} {c}:{v}{'-' + e if e else ''}: {part.strip()!r}\n      text: {' '.join(ch[int(v) - 1:int(e or v)])[:300]}")
print(n, "quotations with references;", bad, "to check")
