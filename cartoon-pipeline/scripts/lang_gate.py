#!/usr/bin/env python3
"""lang_gate.py - Arabic caption gate: every word must be known.

Known = in the Arabic Hunspell dictionary (/tmp/ar.dic, LibreOffice, LGPL/MPL)
        or in our own approved corpus (every episode narration, title, moral).
Unknown words stop the short before it renders.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIC = Path("/tmp/ar.dic")
HARAKAT = dict.fromkeys(range(0x064B, 0x0653))
HARAKAT[0x0670] = None
HARAKAT[0x0640] = None          # tatweel
_STRIP = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه", "ؤ": "و", "ئ": "ي"})
PUNCT = "،,.؛:؟!?«»\"'()[]{}ـ"

_cache = {}


def norm(w):
    w = w.translate(HARAKAT).translate(_STRIP)
    return w.strip(PUNCT + " ")


def _words():
    if "dict" in _cache:
        return _cache["dict"], _cache["corpus"]
    d = set()
    if DIC.exists():
        for line in DIC.read_text(encoding="utf-8", errors="ignore").splitlines():
            w = line.split("/")[0].strip()
            if not w or w.startswith("#") or w.isdigit():
                continue
            d.add(norm(w))
    corpus = set()
    for p in sorted(ROOT.glob("episodes/ep*/spec.json")):
        try:
            spec = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        ep = spec.get("episode") or {}
        texts = [ep.get("title", ""), ep.get("moral", ""), ep.get("subtitle", "")]
        texts += [s.get("narration", "") for s in spec.get("scenes", [])]
        for t in texts:
            for w in re.split(r"\s+", t or ""):
                if w:
                    corpus.add(norm(w))
    _cache["dict"], _cache["corpus"] = d, corpus
    return d, corpus


PREFIX = ("وال", "بال", "كال", "فال", "لل", "ال", "و", "ف", "ب", "ك", "ل")
SUFFIX = ("هم", "ها", "نا", "كم", "ه", "ي", "ك", "ات", "ين", "ون")


def known(w, d, corpus):
    if w in corpus or w in d:
        return True
    for p in PREFIX:
        if w.startswith(p) and len(w) > len(p) + 1:
            rest = w[len(p):]
            if rest in corpus or rest in d:
                return True
            for s in SUFFIX:
                if rest.endswith(s) and len(rest) > len(s) + 1:
                    if rest[:-len(s)] in corpus or rest[:-len(s)] in d:
                        return True
    for s in SUFFIX:
        if w.endswith(s) and len(w) > len(s) + 1 and w[:-len(s)] in d:
            return True
    return False


def unknown(text):
    d, corpus = _words()
    bad = []
    for raw in re.split(r"\s+", text or ""):
        w = norm(raw)
        if not w:
            continue
        if not known(w, d, corpus):
            bad.append(raw.strip(PUNCT))
    return bad


def check(texts):
    """texts: list of (id, caption) -> list of (id, word)."""
    out = []
    for sid, t in texts:
        for w in unknown(t):
            out.append((sid, w))
    return out


if __name__ == "__main__":
    import sys
    d, corpus = _words()
    print("dict", len(d), "corpus", len(corpus))
    for t in sys.argv[1:]:
        print(repr(t), "->", unknown(t))
