#!/usr/bin/env python3
"""clipstep.py <epNN> [--n 3] [--budget 100] - render the next few broken/missing clips.

Validates every clip against the spec (audio-retimed) duration, re-renders up to
--n of them one at a time inside the time budget, and prints what is left.

    python3 clipstep.py ep34 --n 3
"""
import argparse, json, os, subprocess, sys, time
from pathlib import Path

FADE = 0.5


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return -1.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep")
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--budget", type=float, default=100)
    a = ap.parse_args()
    epd = Path(f"../episodes/{a.ep}")
    spec = json.loads((epd / "spec.json").read_text(encoding="utf-8"))
    nf = (spec.get("audio") or {}).get("scene_files") or []
    want = [float(t.get("sec", 4.5)) if t.get("image") else None for t in [spec.get("title_card") or {}]]
    secs = []
    if (spec.get("title_card") or {}).get("image"):
        secs.append(float(spec["title_card"].get("sec", 4.5)))
    for i, sc in enumerate(spec["scenes"]):
        d = dur(epd / nf[i]) if i < len(nf) else 0
        secs.append(round(max(float(sc["sec"]), d + 1.0), 2) if d > 0 else float(sc["sec"]))
    if (spec.get("moral_card") or {}).get("image"):
        secs.append(float(spec["moral_card"].get("sec", 6.0)))

    bad = []
    for i, s in enumerate(secs):
        f = epd / "build" / f"clip{i:02d}.mp4"
        if not f.exists() or abs(dur(f) - s) > 0.4:
            bad.append(i)
    if not bad:
        print("all clips ok", len(secs))
        return
    print("bad clips:", bad)
    t0 = time.time()
    done = 0
    for i in bad[: a.n]:
        if time.time() - t0 > a.budget:
            break
        f = epd / "build" / f"clip{i:02d}.mp4"
        if f.exists():
            f.unlink()
        subprocess.run(["python3", "render_episode.py", str(epd / "spec.json"),
                        "--clips-only", "--clip-range", f"{i}-{i}"],
                       capture_output=True, text=True)
        print(f"clip{i:02d} ->", round(dur(f), 2), "want", secs[i], flush=True)
        done += 1
    left = [i for i, s in enumerate(secs)
            if not (epd / "build" / f"clip{i:02d}.mp4").exists()
            or abs(dur(epd / "build" / f"clip{i:02d}.mp4") - s) > 0.4]
    print("rendered", done, "remaining", left)


if __name__ == "__main__":
    main()
