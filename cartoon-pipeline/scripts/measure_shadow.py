#!/usr/bin/env python3
"""Measure the contact-shadow delta the way rig.draw_shadow reports it."""
import importlib.util
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, "/downloads/kids-pipeline/scripts")
import rig  # noqa: E402
import render_anim as RA  # noqa: E402

spec_path = Path(sys.argv[1]).resolve()
scenes_path = Path(sys.argv[2]).resolve()
nums = [int(v) for v in sys.argv[3].split(",")]

spec = __import__("json").loads(spec_path.read_text(encoding="utf-8"))
mod = RA.load_module(str(scenes_path))
scenes = getattr(mod, "SCENES", {})
cache = {}
narr = (spec.get("audio") or {}).get("scene_files") or []

for num in nums:
    entry = scenes[num]
    plate = RA.plate_for(mod, entry["decor"], cache)
    n = int(round(8.2 * RA.FPS))
    wav = spec_path.parent / narr[num - 1] if num - 1 < len(narr) else None
    env = RA.read_wav_env(wav, n) if wav else [0.0] * n
    cam = entry.get("cam", dict(z=(1.0, 1.14), pan=(0.05, -0.03)))
    actors = entry.get("actors", [])
    rig.SHADOW_LOG.clear()
    a = np.asarray(rig.compose(plate, cam, n / RA.FPS / 2, 8.2, actors, env, RA.FPS, (RA.W, RA.H)).convert("L"), dtype=float)
    off = [dict(x, shadow=False) for x in actors]
    b = np.asarray(rig.compose(plate, cam, n / RA.FPS / 2, 8.2, off, env, RA.FPS, (RA.W, RA.H)).convert("L"), dtype=float)
    print(f"scene {num}: drawn-shadow log {[round(v*100,1) for v in rig.SHADOW_LOG]}  frame delta {(1-a.mean()/b.mean())*100:.1f}%")
