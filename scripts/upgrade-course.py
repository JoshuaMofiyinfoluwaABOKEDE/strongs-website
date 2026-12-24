"""Applies a Standard 2 upgrade file to a course source.
Run: python3 scripts/upgrade-course.py <slug> <upgrade-file>
The upgrade file holds blocks. Each starts with a line "=== kind | where":
  === try | Lesson title          replaces that lesson's "### Try it" section
  === before | Lesson | ### Head  puts the text before that heading in the lesson
  === after | Lesson | ### Head   puts the text straight after that heading
  === end | Lesson | ### Head     puts the text at the end of that heading's section
  === replace | Lesson            first line(s) up to "--->" are the old text, the rest the new
  === header | @key               replaces one header line
  === append | @key               adds words to the end of one header line
  === quiz | 1                    replaces the quiz of module 1
  === lesson | 1                  adds a whole new lesson at the end of module 1
  === assignment / === final / === reading   replace the whole part
Every place must be found exactly once, or nothing is written."""
import re, sys

slug, up = sys.argv[1:3]
path = f"content-src/short/{slug}.md"
src = open(path, encoding="utf8").read()


def once(text, old, new, what):
    assert text.count(old) == 1, f"{what}: found {text.count(old)} times: {old[:70]!r}"
    return text.replace(old, new)


def lesson(title):
    m = [x for x in re.finditer(r"^## (.+)$", src, re.M) if x[1].split(" | ")[0].strip() == title]
    assert len(m) == 1, f"lesson {title!r}: {len(m)} found"
    n = re.search(r"^(## |# |### Quiz\n|@assignment)", src[m[0].end():], re.M)
    return m[0].start(), m[0].end() + n.start()


def section(body, head):
    a = [x for x in re.finditer(r"^" + re.escape(head) + r"$", body, re.M)] or [x for x in re.finditer(r"^" + re.escape(head) + r".*$", body, re.M)]
    assert len(a) == 1, f"heading {head!r}: {len(a)} found"
    n = re.search(r"^### ", body[a[0].end():], re.M)
    return a[0].start(), a[0].end(), a[0].end() + n.start() if n else len(body)


for block in re.split(r"^=== ", open(up, encoding="utf8").read(), flags=re.M)[1:]:
    first, _, text = block.partition("\n")
    kind, *where = [w.strip() for w in first.split(" | ")]
    text = text.strip("\n")
    if kind in ("try", "before", "after", "end", "replace"):
        a, b = lesson(where[0]); body = src[a:b]
        if kind == "replace":
            old, new = text.split("\n--->\n") if "\n--->\n" in text else (text.removesuffix("\n--->"), "")
            body = once(body, old, new, where[0])
        else:
            s, h, e = section(body, "### Try it" if kind == "try" else where[1])
            if kind == "try": body = body[:h] + "\n" + text + "\n\n" + body[e:]
            if kind == "before": body = body[:s] + text + "\n\n" + body[s:]
            if kind == "after": body = body[:h] + "\n" + text + "\n\n" + body[h:].lstrip("\n")
            if kind == "end": body = body[:e].rstrip("\n") + "\n\n" + text + "\n\n" + body[e:]
        src = src[:a] + body + src[b:]
    elif kind == "append":
        assert len(re.findall(rf"^{where[0]} .*$", src, re.M)) == 1, where[0]
        src = re.sub(rf"^({where[0]} .*)$", lambda m: m[1] + " " + text, src, flags=re.M)
    elif kind == "header":
        assert len(re.findall(rf"^{where[0]} .*$", src, re.M)) == 1, where[0]
        src = re.sub(rf"^{where[0]} .*$", lambda _: text, src, flags=re.M)
    elif kind == "lesson":
        q = [m for m in re.finditer(r"^### Quiz\n", src, re.M)][int(where[0]) - 1]
        src = src[:q.start()] + text + "\n\n" + src[q.start():]
    elif kind == "quiz":
        q = [m for m in re.finditer(r"^### Quiz\n", src, re.M)][int(where[0]) - 1]
        n = re.search(r"^(# |@assignment)", src[q.end():], re.M)
        src = src[:q.end()] + text + "\n\n" + src[q.end() + n.start():]
    else:
        m = re.search(rf"^@{kind}.*$", src, re.M)
        n = re.search(r"^@(final|reading)", src[m.end():], re.M)
        src = src[:m.start()] + text + "\n\n" + (src[m.end() + n.start():] if n else "")
open(path, "w", encoding="utf8").write(src.rstrip("\n") + "\n")
print("applied", slug)
