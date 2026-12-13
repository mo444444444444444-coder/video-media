#!/usr/bin/env python3
"""tts_ep.py - narration for one episode with one fixed voice.

    python3 tts_ep.py ../episodes/ep20/spec.json

Voice: ar-EG-SalmaNeural (edge-tts), rate +10%. Same voice for every episode.
Writes episodes/<id>/audio/<id>_sNN.mp3 and prints the real durations.
"""
import asyncio
import json
import os
import subprocess
import sys

import edge_tts

VOICE = "ar-EG-SalmaNeural"
RATE = "+10%"
PITCH = "+0Hz"


async def speak(text, path):
    c = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH)
    await c.save(path)


def dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip()
    try:
        return float(out)
    except ValueError:
        return 0.0


async def main(spec_path):
    spec = json.loads(open(spec_path, encoding="utf-8").read())
    d = os.path.dirname(os.path.abspath(spec_path))
    files = spec["audio"]["scene_files"]
    total = 0.0
    for sc, f in zip(spec["scenes"], files):
        p = os.path.join(d, f)
        if not (os.path.exists(p) and os.path.getsize(p) > 2000):
            await speak(sc["narration"], p)
        x = dur(p)
        total += x
        print(f"s{sc['n']:02d} {x:5.2f}s  {sc['narration'][:48]}", flush=True)
    print(f"TOTAL narration {total:.1f}s for {len(files)} scenes")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
