#!/usr/bin/env python3
"""redo.py - re-render one short with plain captions and replace its release asset.

  python3 redo.py s73a [s73b ...]

Renders through shorts15.build (which runs the language gate), then swaps the
asset on the kids-shorts release of video-media. Needs the GitHub token file
from `tools vault write-file` (deleted by the caller when the batch is done).
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shorts15  # noqa: E402

REPO = "mo444444444444444-coder/video-media"
TAG = "kids-shorts"
TOKEN_FILE = "/home/sandbox/.vault/github-token-hoksh-preview-071834/password"
ROOT = Path(__file__).resolve().parent.parent


def tok():
    return Path(TOKEN_FILE).read_text().strip()


def curl(args):
    p = subprocess.run(["curl", "-s", "-S"] + args, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit("curl: " + p.stderr[-300:])
    return p.stdout


def api(path):
    return json.loads(curl(["-H", f"Authorization: Bearer {tok()}",
                            "-H", "Accept: application/vnd.github+json",
                            "https://api.github.com" + path]))


def upload(sid):
    rid = next(r["id"] for r in api(f"/repos/{REPO}/releases?per_page=100") if r["tag_name"] == TAG)
    assets = api(f"/repos/{REPO}/releases/{rid}/assets?per_page=100")
    for a in assets:
        if a["name"] == f"{sid}.mp4":
            curl(["-X", "DELETE", "-H", f"Authorization: Bearer {tok()}",
                  f"https://api.github.com/repos/{REPO}/releases/assets/{a['id']}"])
    f = ROOT / "shorts" / "out" / f"{sid}_15s.mp4"
    out = curl(["-X", "POST", "-H", f"Authorization: Bearer {tok()}",
                "-H", "Content-Type: video/mp4", "--data-binary", f"@{f}",
                f"https://uploads.github.com/repos/{REPO}/releases/{rid}/assets?name={sid}.mp4"])
    d = json.loads(out)
    print("  upload", sid, d.get("state"), d.get("size"), flush=True)
    return d.get("state") == "uploaded"


def main():
    data = {s["id"]: s for s in json.loads((ROOT / "shorts" / "shorts15.json").read_text(encoding="utf-8"))}
    for sid in sys.argv[1:]:
        print("---", sid, flush=True)
        shorts15.build(data[sid], ROOT / "shorts" / "build")
        upload(sid)


if __name__ == "__main__":
    main()
