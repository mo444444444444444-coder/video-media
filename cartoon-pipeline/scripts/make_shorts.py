#!/usr/bin/env python3
"""make_shorts.py - build shorts15.json entries straight from episode specs.

Each short takes four scene plates and the first clause of that same scene's
narration, so the picture and the line always belong to the same moment.
Lines are trimmed to at most MAX_WORDS words so the voice fits a 3.24 s segment.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_WORDS = 7
SETS = [(6, 12, 18, 24), (4, 10, 16, 22)]
EPS = ["ep73", "ep72", "ep71", "ep70", "ep69", "ep68", "ep67", "ep66", "ep65",
       "ep64", "ep63", "ep62", "ep61", "ep60", "ep59"]
STOP = "،.؟!:؛"


def clauses(text):
    """Split narration into whole clauses, keeping the punctuation."""
    out, cur = [], ""
    for ch in text.strip():
        cur += ch
        if ch in STOP:
            out.append(cur.strip())
            cur = ""
    if cur.strip():
        out.append(cur.strip())
    return [c for c in out if c]


def clean(c):
    c = c.replace("«", "").replace("»", "").strip()
    c = c.rstrip("،:؛").strip()
    if c and c[-1] not in ".؟!":
        c += "."
    return c


TAIL = ("و", "في", "من", "على", "اللي", "إن", "إنه", "مع", "بس", "لما", "وهو", "وهي")


def trim(words):
    words = list(words)
    while words and words[-1].strip("،:.؟!") in TAIL:
        words.pop()
    return words


SPEECH = ("قال", "قالت", "وقال", "وقالت", "سأل", "سألته", "ناداه", "ردّ", "رد")


def clause(text):
    """The longest run of whole clauses that fits the word budget."""
    take = ""
    cl = clauses(text)
    while cl and cl[0].split()[-1].strip("،:.؟!") in SPEECH:
        cl = cl[1:]
    for c in cl:
        cand = (take + " " + c).strip()
        if len(cand.split()) <= MAX_WORDS:
            take = cand
        elif not take:
            take = " ".join(trim(c.split()[:MAX_WORDS]))
            break
        else:
            break
    words = take.split()
    while words and words[-1].strip("،:.؟!") in SPEECH:
        words.pop()
    return clean(" ".join(words))


def main():
    out = []
    for ep in EPS:
        spec = json.loads((ROOT / "episodes" / ep / "spec.json").read_text(encoding="utf-8"))
        narr = {s["n"]: s["narration"] for s in spec["scenes"]}
        title = spec["episode"]["title"]
        moral = spec["episode"]["moral"]
        for k, idxs in enumerate(SETS):
            if any(n not in narr for n in idxs):
                continue
            sid = f"s{ep[2:]}{'ab'[k]}"
            out.append({
                "id": sid,
                "title": title,
                "moral": moral,
                "plates": [f"episodes/{ep}/images/s{n:02d}.png" for n in idxs]
                          + [f"episodes/{ep}/images/moral.png"],
                "lines": [clause(narr[n]) for n in idxs],
            })
    p = ROOT / "shorts" / "shorts15.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {len(out)} shorts -> {p}")
    for s in out[:4]:
        print(s["id"], "|", " || ".join(s["lines"]))


if __name__ == "__main__":
    main()
