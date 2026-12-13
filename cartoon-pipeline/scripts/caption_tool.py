#!/usr/bin/env python3
"""caption_tool.py - short two-line captions that fit the 90 px safe margin.

    python3 caption_tool.py ../episodes/ep20/spec.json

Cap style is 62 px Naskh, so a line must stay around 20-22 characters or it
runs outside the 90 px safe area and qa_check fails on caption bounds.
The caption is a short excerpt of the narration (first clause), split at a word
boundary into two balanced lines.
"""
import json
import sys

MAXL = 20          # characters per line
SEP = "\\N"


def words(s):
    return s.split()


def two_lines(text, maxl=MAXL):
    w = words(text)
    if not w:
        return text
    # keep adding words while the first line fits, then the second
    l1 = []
    for x in w:
        if len(" ".join(l1 + [x])) <= maxl or not l1:
            l1.append(x)
        else:
            break
    rest = w[len(l1):]
    l2 = []
    for x in rest:
        if len(" ".join(l2 + [x])) <= maxl or not l2:
            l2.append(x)
        else:
            break
    if not l2:
        return " ".join(l1)
    return " ".join(l1) + SEP + " ".join(l2)


STOP = set()  # keep prepositions: a hard trim breaks the phrase


def short(narration):
    t = narration.strip()
    # a sentence that opens with "said X:" carries the meaning in the quote,
    # so caption the quoted words instead of "he said".
    _head = t[1:] if t[:1] in ("فَ", "وَ") else t
    if t.count(":") and (_head.startswith("قال") or _head.startswith("صاح")):
        _pre, _post = t.split(":", 1)
        if _post.strip() and len(_pre) <= 26:
            t = _post.strip()
    for ch in "،؛:":
        i = t.find(ch)
        if 0 < i <= 44:
            t = t[:i]
            break
    else:
        i = t.find(".")
        if 0 < i <= 44:
            t = t[:i]
    t = t.replace("«", "").replace("»", "").strip(" ،.")
    return two_lines(t)


def main(path):
    spec = json.loads(open(path, encoding="utf-8").read())
    for sc in spec["scenes"]:
        sc["cap_short"] = short(sc["narration"])
    open(path, "w", encoding="utf-8").write(json.dumps(spec, ensure_ascii=False, indent=1))
    for sc in spec["scenes"]:
        print(f"s{sc['n']:02d} {sc['cap_short']!r}")


if __name__ == "__main__":
    main(sys.argv[1])
