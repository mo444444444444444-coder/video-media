#!/usr/bin/env python3
"""sync_captions.py - keep ONE caption source.

The reviewed captions live in episodes/epNN/captions.txt (blank-line separated
blocks, two lines each). The build burns those and nothing else, so spec.json's
per-scene caption fields are GENERATED from that file here instead of being
maintained by hand (parent, 2026-12-13: ep29 shipped with «عادا» in captions.txt
and «عادَ» in spec.json, and the burned caption was the wrong one).

  python3 scripts/sync_captions.py episodes/ep29/spec.json
"""
import json
import sys
from pathlib import Path


def main():
    spec_path = Path(sys.argv[1]).resolve()
    ep_dir = spec_path.parent
    cap_file = ep_dir / "captions.txt"
    if not cap_file.exists():
        sys.exit(f"no captions.txt next to {spec_path}")
    blocks = [b.strip() for b in cap_file.read_text(encoding="utf-8").split("\n\n") if b.strip()]
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    scenes = spec["scenes"]
    if len(blocks) != len(scenes):
        print(f"WARN captions.txt has {len(blocks)} blocks, spec has {len(scenes)} scenes")
    changed = 0
    for sc, block in zip(scenes, blocks):
        cap = block.replace("\n", "\\N")
        if sc.get("caption") != cap:
            print(f"scene {sc['n']}: {sc.get('caption')!r} -> {cap!r}")
            sc["caption"] = cap
            changed += 1
    spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"captions synced from captions.txt: {changed} scene(s) changed of {len(scenes)}")


if __name__ == "__main__":
    main()
