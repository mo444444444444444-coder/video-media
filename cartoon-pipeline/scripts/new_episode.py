#!/usr/bin/env python3
"""new_episode.py - scaffold a new episode from a plain story file.

  python3 new_episode.py stories/ep03.json

Story file (Arabic, one line per scene, nothing else needed):
{
  "id": "ep03",
  "slug": "alshajara_alatshana",          # ascii slug, goes in the file name
  "title": "الشَّجَرَةُ العَطشانَة",
  "subtitle": "حكاية عن الصَّبر",
  "moral": "الصَّبرُ يُثمِرُ خَيرًا",
  "look": "warm_grain",                    # or soft_paper / night_blue
  "scenes": [
    "في يَومٍ حارّ، رَأى سَليمٌ شَجَرَةً صَغيرَةً عَطشانَةً قُربَ بَيتِ جَدَّتِه.",
    ...
  ]
}
Optional per-scene override: instead of a string use
  {"narration": "...", "caption": "line1\\Nline2", "sec": 9.5, "motion": "in", "transition": "fade"}

Creates episodes/<id>/{spec.json,narration.md,images,audio,build,out} and prints the
remaining steps (draw plates -> speak -> render -> qa_check).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLE_SEC = 4.6
MORAL_SEC = 6.4
FADE = 0.6
DEFAULT_SEC = 9.5
MOTIONS = ["in", "right", "left", "out"]
TRANS = ["fade", "dissolve"]


def split_caption(text: str) -> str:
    """Two balanced lines, broken at the comma nearest the middle."""
    if "\\N" in text:
        return text
    marks = [i for i, ch in enumerate(text) if ch in "،,.؛؟!"]
    if not marks:
        words = text.split()
        if len(words) < 5:
            return text
        mid = len(words) // 2
        return " ".join(words[:mid]) + "\\N" + " ".join(words[mid:])
    best = min(marks, key=lambda i: abs(i - len(text) / 2))
    head, tail = text[:best + 1].strip(), text[best + 1:].strip()
    if not head or not tail:
        return text
    return head + "\\N" + tail


def main():
    story = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    eid = story["id"]
    ep_dir = ROOT / "episodes" / eid
    if (ep_dir / "spec.json").exists():
        print(f"refusing to overwrite {ep_dir/'spec.json'}")
        sys.exit(1)
    for sub in ("images", "audio", "build", "out"):
        (ep_dir / sub).mkdir(parents=True, exist_ok=True)

    scenes = []
    for i, raw in enumerate(story["scenes"], 1):
        sc = raw if isinstance(raw, dict) else {"narration": raw}
        scenes.append({
            "n": i,
            "image": f"images/s{i:02d}.png",
            "sec": float(sc.get("sec", DEFAULT_SEC)),
            "motion": sc.get("motion", MOTIONS[(i - 1) % len(MOTIONS)]),
            "transition": sc.get("transition", TRANS[(i - 1) % len(TRANS)]),
            "narration": sc["narration"],
            "caption": sc.get("caption") or split_caption(sc["narration"]),
        })

    spec = {
        "episode": {
            "id": eid,
            "slug": story["slug"],
            "title": story["title"],
            "series": "حكايات القرية",
            "subtitle": story.get("subtitle", ""),
            "moral": story["moral"],
            "moral_note": "حكايات القرية",
            "channel_mark": "الكرتون زمان",
        },
        "look": story.get("look", "warm_grain"),
        "title_card": {"image": "images/title.png", "sec": TITLE_SEC, "motion": "in"},
        "scenes": scenes,
        "moral_card": {"image": "images/moral.png", "sec": MORAL_SEC, "motion": "out"},
        "audio": {"scene_files": [f"audio/{eid}_s{i:02d}.mp3" for i in range(1, len(scenes) + 1)]},
    }
    (ep_dir / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")

    # planned timing table (assemble re-times from the real audio later)
    rows, t = [], TITLE_SEC - FADE
    for sc in scenes:
        rows.append((sc["n"], t, sc["sec"], sc["narration"]))
        t += sc["sec"] - FADE
    md = [f"# {story['title']} ({eid})", "", f"العبرة: {story['moral']}", "",
          "| # | يشتغل من | مدة | نص التعليق |", "|---|---|---|---|"]
    for n, st, sec, txt in rows:
        md.append(f"| {n} | {st:.1f}s | {sec:.1f}s | {txt} |")
    md += ["", f"المجموع المخطط: {t + MORAL_SEC:.1f}s (+ كارت العبرة {MORAL_SEC}s)", ""]
    (ep_dir / "narration.md").write_text("\n".join(md), encoding="utf-8")

    print(f"created {ep_dir}")
    for n, st, sec, _ in rows:
        print(f"  s{n:02d} starts {st:5.1f}s  len {sec}s")
    print("next: 1) draw images/s01..png, title.png, moral.png  2) speak audio/  3) render  4) qa_check")


if __name__ == "__main__":
    main()
