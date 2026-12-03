#!/usr/bin/env python3
"""Convert **bold** pairs that CommonMark can't parse next to CJK punctuation into <strong> tags."""
import re, sys, unicodedata


def is_punct(c):
    return c and unicodedata.category(c)[0] in "PS"


def is_space(c):
    return (not c) or c.isspace()


def fix_line(line):
    out, i = [], 0
    for m in re.finditer(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", line):
        inner = m.group(1)
        before = line[m.start() - 1] if m.start() > 0 else ""
        after = line[m.end()] if m.end() < len(line) else ""
        first, last = inner[0], inner[-1]
        open_ok = not (is_punct(first) and not (is_space(before) or is_punct(before)))
        close_ok = not (is_punct(last) and not (is_space(after) or is_punct(after)))
        out.append(line[i:m.start()])
        out.append(m.group(0) if open_ok and close_ok else f"<strong>{inner}</strong>")
        i = m.end()
    out.append(line[i:])
    return "".join(out)


n = 0
for path in sys.argv[1:]:
    src = open(path, encoding="utf-8").read()
    new = "\n".join(fix_line(l) for l in src.split("\n"))
    n += new.count("<strong>") - src.count("<strong>")
    open(path, "w", encoding="utf-8").write(new)
print("converted", n)
