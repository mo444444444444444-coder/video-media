#!/usr/bin/env python3
"""deliver.py - make the channel delivery copy (720x1280) of a finished episode.

The 1080x1920 master stays in the factory as the archive; the channel gets the
720 copy at ~500 kbit/s, which is the quality the channel already publishes.

    python3 deliver.py ../episodes/ep07/spec.json
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

VBITRATE = "450k"   # the channel publishes at ~500 kbit/s; keep every episode there
ABR = "128k"
W, H = 720, 1280


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    spec_path = Path(a.spec).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    ep_dir = spec_path.parent
    ep_id = spec.get("episode", {}).get("id") or ep_dir.name
    masters = sorted(ep_dir.glob("out/*1080x1920.mp4"))
    if not masters:
        sys.exit(f"ERROR no 1080 master in {ep_dir/'out'}")
    src = masters[0]
    dst = Path(a.out) if a.out else ep_dir / "out" / f"{ep_id}_deliver_720x1280.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src),
                    "-vf", f"scale={W}:{H}", "-c:v", "libx264", "-preset", "veryfast",
                    "-b:v", VBITRATE, "-maxrate", "500k", "-bufsize", "1000k", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", ABR, "-movflags", "+faststart", str(dst)], check=True)
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(dst)], capture_output=True, text=True).stdout.strip()
    mb = dst.stat().st_size / 1e6
    print(f"OK {dst}  {float(dur):.2f}s  {mb:.1f} MB  "
          f"~{dst.stat().st_size*8/float(dur)/1000:.0f} kbit/s")


if __name__ == "__main__":
    main()
