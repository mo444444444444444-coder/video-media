#!/usr/bin/env python3
"""tts_episode.py - generate the narration audio for one episode with edge-tts.

Default voice is ar-EG-SalmaNeural (same as the helper agents use). Each scene
can pick a character voice with a "speaker" field, so one episode can have a
narrator, a boy, a grandmother and an old man without waiting on anyone.

    python3 tts_episode.py ../episodes/ep07/spec.json
    python3 tts_episode.py ../episodes/ep07/spec.json --force --voice ar-EG-SalmaNeural

Writes episodes/epNN/audio/epNN_s01.mp3 ... and prints the speech total, which
render_episode.py then uses to retime the scenes.
"""
import argparse
import asyncio
import json
import subprocess
import sys
from pathlib import Path

try:
    import edge_tts
except ImportError:
    sys.exit("edge-tts is missing: pip install edge-tts")

DEFAULT_VOICE = "ar-EG-SalmaNeural"

# character -> (voice, rate, pitch). ar-EG has one female and one male voice, so
# characters are told apart by pitch and pace as well.
CAST = {
    "narrator": (DEFAULT_VOICE, "+0%", "+0Hz"),
    "granny":   (DEFAULT_VOICE, "-8%", "-22Hz"),
    "boy":      ("ar-EG-ShakirNeural", "+4%", "+14Hz"),
    "salim":    ("ar-EG-ShakirNeural", "+4%", "+14Hz"),
    "man":      ("ar-EG-ShakirNeural", "-4%", "-6Hz"),
    "sailor":   ("ar-EG-ShakirNeural", "-8%", "-24Hz"),
    "old":      ("ar-EG-ShakirNeural", "-8%", "-24Hz"),
}
ALIASES = {"narr": "narrator", "grandma": "granny", "grandmother": "granny",
           "girl": "granny", "child": "boy", "kid": "boy", "woman": "granny"}


def voice_for(scene, default):
    spk = (scene.get("speaker") or "narrator").strip().lower()
    spk = ALIASES.get(spk, spk)
    voice, rate, pitch = CAST.get(spk, (default, "+0%", "+0Hz"))
    if default != DEFAULT_VOICE and spk == "narrator":
        voice = default
    return voice, rate, pitch


async def synth(text, voice, rate, pitch, dst):
    com = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    raw = dst.with_suffix(".raw.mp3")
    await com.save(str(raw))
    # even loudness across lines and voices, so the mix never jumps between scenes
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw),
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-c:a", "libmp3lame", "-b:a", "128k", str(dst)], check=True)
    raw.unlink(missing_ok=True)


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except ValueError:
        return 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--voice", default=DEFAULT_VOICE)
    ap.add_argument("--out", default="")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    spec_path = Path(a.spec).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    ep_dir = spec_path.parent
    ep_id = spec.get("episode", {}).get("id") or ep_dir.name
    out_dir = Path(a.out) if a.out else ep_dir / "audio"
    out_dir.mkdir(parents=True, exist_ok=True)

    scenes = spec["scenes"]
    files, total = [], 0.0
    for i, sc in enumerate(scenes, 1):
        text = (sc.get("narration") or sc.get("caption") or "").strip()
        name = f"{ep_id}_s{i:02d}.mp3"
        dst = out_dir / name
        voice, rate, pitch = voice_for(sc, a.voice)
        if not text:
            print(f"WARN scene {i}: no narration text", flush=True)
            files.append("")
            continue
        if dst.exists() and not a.force:
            d = duration(dst)
        else:
            asyncio.run(synth(text, voice, rate, pitch, dst))
            d = duration(dst)
        if d <= 0.2:
            sys.exit(f"ERROR scene {i}: silent or unreadable audio {dst}")
        total += d
        files.append(f"audio/{name}")
        print(f"scene {i:02d} {d:5.2f}s {voice} {rate} {pitch}", flush=True)

    audio = spec.get("audio") or {}
    audio["scene_files"] = files
    audio["tts"] = {"engine": "edge-tts", "default_voice": a.voice}
    spec["audio"] = audio
    spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"speech total {total:.2f}s over {len(scenes)} scenes; spec updated: {spec_path}")


if __name__ == "__main__":
    main()
