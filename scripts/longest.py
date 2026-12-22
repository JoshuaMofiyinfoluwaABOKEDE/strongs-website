"""Lists questions whose right answer is the longest option. Run: python3 scripts/longest.py <slug>"""
import re, sys
s = open(f"content-src/short/{sys.argv[1]}.md", encoding="utf8").read()
for m in re.finditer(r"^\? (.*)\n((?:[-*] .*\n)+)", s, re.M):
    o = m[2].strip().split("\n"); a = next(x for x in o if x[0] == "*"); w = max((x for x in o if x[0] == "-"), key=len)
    if len(a) > len(w): print(len(a) - len(w), m[1][:60], "\n    ", a, "\n    ", w)
