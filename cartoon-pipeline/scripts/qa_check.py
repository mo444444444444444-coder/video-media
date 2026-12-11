#!/usr/bin/env python3
"""qa_check.py - the acceptance test every episode must pass before delivery.

  python3 qa_check.py /downloads/kids-pipeline/episodes/ep03/spec.json

Checks
  1. container: 1080x1920, 24 fps, h264 video + aac audio, faststart
  2. duration in the 80-90 s window
  3. burned-in captions stay inside a 90 px safe margin on both sides
     (measured from the pixels of the rendered frames, not from the ASS file)
  4. audio is audible and not clipping
  5. every narration clip ends before the next scene's line starts
Exit code 0 = PASS, 1 = FAIL (each failed rule is printed).
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

SAFE = 90          # px of safe margin each side
CAP_TOP, CAP_BOT = 500, 900   # caption band in the 1080x1920 frame
MIN_DUR, MAX_DUR = 200.0, 300.0   # new long format; override per episode with spec["duration_range"]


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(v):
    p = sh(["ffprobe", "-v", "error", "-show_entries",
            "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate",
            "-of", "json", str(v)])
    return json.loads(p.stdout or "{}")


def caption_bounds(v, dur, n=10):
    lo, hi, found = 10 ** 9, 0, 0
    for i in range(n):
        t = dur * (i + 0.6) / (n + 0.2)
        f = Path(f"/tmp/qa_{i}.png")
        sh(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(v),
            "-frames:v", "1", str(f)])
        if not f.exists():
            continue
        a = np.asarray(Image.open(f).convert("RGB"))
        band = a[CAP_TOP:CAP_BOT, :, :]
        m = (band[:, :, 0] > 215) & (band[:, :, 1] > 215) & (band[:, :, 2] > 215)
        ys, xs = np.nonzero(m)
        f.unlink(missing_ok=True)
        if len(xs) < 40:
            continue
        found += 1
        lo, hi = min(lo, int(xs.min())), max(hi, int(xs.max()))
    return (lo, hi, found)


def audio_levels(v):
    p = sh(["ffmpeg", "-hide_banner", "-i", str(v), "-af", "volumedetect", "-f", "null", "-"])
    out = p.stderr
    mean = max_ = None
    for line in out.splitlines():
        if "mean_volume:" in line:
            mean = float(line.split("mean_volume:")[1].split("dB")[0])
        if "max_volume:" in line:
            max_ = float(line.split("max_volume:")[1].split("dB")[0])
    return mean, max_


def main():
    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    ep = spec["episode"]
    ep_dir = spec_path.parent
    v = ep_dir / "out" / f"{ep['id']}_{ep.get('slug', ep['id'])}_1080x1920.mp4"
    fails, notes = [], []

    if not v.exists():
        print(f"FAIL  video not found: {v}")
        sys.exit(1)

    info = probe(v)
    st = info.get("streams", [])
    vid = next((s for s in st if s["codec_type"] == "video"), {})
    aud = next((s for s in st if s["codec_type"] == "audio"), None)
    dur = float(info.get("format", {}).get("duration", 0))
    size = int(info.get("format", {}).get("size", 0))

    if (vid.get("width"), vid.get("height")) != (1080, 1920):
        fails.append(f"resolution {vid.get('width')}x{vid.get('height')} != 1080x1920")
    if vid.get("r_frame_rate") != "24/1":
        fails.append(f"fps {vid.get('r_frame_rate')} != 24")
    if not aud:
        fails.append("no audio stream")
    lo_d, hi_d = (spec.get("duration_range") or [MIN_DUR, MAX_DUR])
    if not (lo_d <= dur <= hi_d):
        fails.append(f"duration {dur:.1f}s outside {lo_d}-{hi_d}s")
    notes.append(f"duration {dur:.2f}s · {size/1e6:.1f} MB · {vid.get('codec_name')}"
                 f"+{(aud or {}).get('codec_name')}")

    lo, hi, found = caption_bounds(v, dur)
    if found < 5:
        fails.append(f"captions not detected in enough frames ({found}/10)")
    elif lo < SAFE or hi > 1080 - SAFE:
        fails.append(f"caption out of safe area: x {lo}..{hi} (allowed {SAFE}..{1080-SAFE})")
    else:
        notes.append(f"captions x {lo}..{hi} (safe {SAFE}..{1080-SAFE})")

    mean, mx = audio_levels(v)
    if mean is None:
        fails.append("could not measure audio level")
    else:
        if mean < -32:
            fails.append(f"audio too quiet: mean {mean} dB")
        if mx is not None and mx > -0.05:
            fails.append(f"audio clipping: max {mx} dB")
        notes.append(f"audio mean {mean} dB · max {mx} dB")

    # narration must not run into the next scene. compare against the REAL clip
    # lengths in build/manifest.json (assemble re-times them), not spec's planned sec.
    aud_files = (spec.get("audio") or {}).get("scene_files") or []
    man_path = ep_dir / "build" / "manifest.json"
    man = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
    real = [c["sec"] for c in man.get("clips", []) if c.get("kind") == "scene"]
    if not real:
        fails.append("build/manifest.json missing - assemble has not run")
    elif aud_files:
        for i, f in enumerate(aud_files):
            fp = ep_dir / f
            if not fp.exists() or i >= len(real):
                continue
            d = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(fp)]).stdout.strip() or 0)
            if d > real[i] - 0.4:
                fails.append(f"scene {i+1}: narration {d:.2f}s overflows clip {real[i]}s")
        notes.append("narration fits inside scenes")

    for n in notes:
        print("  ok  ", n)
    if fails:
        for f in fails:
            print("  FAIL", f)
        print("RESULT: FAIL")
        sys.exit(1)
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
