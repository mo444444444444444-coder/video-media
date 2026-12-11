#!/usr/bin/env python3
"""shorts15.py - 15-second vertical shorts for «الكرتون زمان».

Reads shorts/shorts15.json:
[{"id":"sh01","title":"...","moral":"...","plates":["../episodes/ep73/images/s17.png", ...],
  "lines":["...", "...", "...", "..."]}]

Five plates x 3.24 s with 0.3 s crossfades = exactly 15.0 s.
Plate 1 is the strongest shot (first 3 seconds). Last plate is the moral card.
Narration: edge-tts ar-EG-SalmaNeural, placed on the four story plates.
"""
import argparse
import asyncio
import json
import os
import subprocess
import sys
from pathlib import Path

import edge_tts

import lang_gate
import render_episode as R
from render_episode import (ASS_HEAD, CAP_LINES, CAP_PER_LINE, FPS, H, SUP, W,
                            _vis, circle, dlg, draw, motion, rrect, run, short_cap)

VOICE = "ar-EG-SalmaNeural"
RATE = "+22%"
PITCH = "+0Hz"
SEG = 3.24
FADE = 0.3
ROOT = Path(__file__).resolve().parent.parent
SHORT_W, SHORT_H = 1080, 1920


HARAKAT = dict.fromkeys(range(0x064B, 0x0653))
HARAKAT[0x0670] = None
HARAKAT[0x0640] = None


def plain(text):
    """Captions carry no harakat: cleaner on a phone and safe for OCR."""
    return text.translate(HARAKAT)


def speak(text, dst):
    async def go():
        com = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH)
        raw = dst.with_suffix(".raw.mp3")
        with open(raw, "wb") as f:
            async for ch in com.stream():
                if ch["type"] == "audio":
                    f.write(ch["data"])
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw),
                        "-ar", "48000", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "128k",
                        str(dst)], check=True)
        raw.unlink(missing_ok=True)
    asyncio.run(go())


def dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip()
    try:
        return float(out)
    except ValueError:
        return 0.0


def build(short, work):
    sid = short["id"]
    plates = [(ROOT / p).resolve() if not Path(p).is_absolute() else Path(p)
              for p in short["plates"]]
    if len(plates) != 5:
        raise SystemExit(f"{sid}: need exactly 5 plates, got {len(plates)}")
    for p in plates:
        if not p.exists():
            raise SystemExit(f"{sid}: missing plate {p}")
    wdir = work / sid
    wdir.mkdir(parents=True, exist_ok=True)

    # ---- narration
    narr = []
    for i, line in enumerate(short["lines"], 1):
        mp3 = wdir / f"n{i}.mp3"
        if not mp3.exists():
            speak(line, mp3)
        d = dur(mp3)
        print(f"  {sid} line {i}: {d:.2f}s", flush=True)
        narr.append(mp3)

    # ---- segment lengths follow the voice, total stays exactly 15.000 s
    durs = [dur(m) for m in narr]
    w = [max(2.5, d + 0.5) for d in durs] + [3.0]
    need = 15.0 + 4 * FADE
    k = need / sum(w)
    segs = [round(x * k, 3) for x in w]
    segs[-1] = round(segs[-1] + (need - sum(segs)), 3)
    starts, t = [], 0.0
    for i in range(5):
        starts.append(round(t, 3))
        t += segs[i] - (FADE if i < 4 else 0.0)
    total = round(starts[-1] + segs[-1], 3)

    clips = []
    for i, p in enumerate(plates):
        n = int(round(segs[i] * FPS))
        mv = ["in", "right", "left", "out", "in"][i]
        z, x, y = motion(mv, n)
        look = R.LOOKS["warm_grain"]
        eq = look["eq"] if i < 4 else "eq=contrast=1.03:saturation=1.02:brightness=-0.06"
        vf = (f"[0:v]scale={W*SUP}:{H*SUP}:force_original_aspect_ratio=increase,"
              f"crop={W*SUP}:{H*SUP},"
              f"zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={SHORT_W}x{SHORT_H}:fps={FPS},"
              f"{eq},{look['vig']},format=yuv420p[v]")
        dst = wdir / f"c{i}.mp4"
        if not dst.exists() or os.environ.get("REFRESH_CLIPS"):
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(p), "-filter_complex", vf,
                 "-map", "[v]", "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast",
                 "-crf", "17", "-pix_fmt", "yuv420p", str(dst)])
        clips.append(dst)

    # ---- overlay
    ass = [ASS_HEAD]
    mark = "الكرتون زمان"
    pw, ph, py = 436, 88, 200
    px = (W - pw) / 2
    ass.append(draw(0.3, total - 0.2, rrect(px, py, pw, ph, ph / 2), "FFFFFF", "08"))
    ass.append(draw(0.3, total - 0.2, circle(px + 54, py + ph / 2, 10), "288CE6", "00"))
    ass.append(dlg(2, 0.3, total - 0.2, "Mark",
                   "{\\an5\\pos(%.1f,%.1f)}%s" % (W / 2 + 12, py + ph / 2, mark)))
    for i in range(4):
        cap = plain(short_cap(short["lines"][i]))
        bad = lang_gate.unknown(cap.replace("\\N", " "))
        if bad:
            raise SystemExit(f"{sid}: caption words not in the Arabic dictionary: {bad}")
        for _ln in cap.split("\\N"):
            if _vis(_ln) > CAP_PER_LINE:
                raise SystemExit(f"{sid}: caption line over {CAP_PER_LINE}: {_ln}")
        if len(cap.split("\\N")) > CAP_LINES:
            raise SystemExit(f"{sid}: caption over {CAP_LINES} lines")
        ass.append(dlg(4, starts[i] + 0.25, starts[i] + segs[i] - 0.15, "Cap", cap))
    i = 4
    s, e = starts[i] + 0.25, starts[i] + segs[i] - 0.1
    mw, mh = 930, 430
    mx, my = (W - mw) / 2, 700
    ass.append(draw(s, e, rrect(mx, my, mw, mh, 40), "121A26", "26"))
    ass.append(dlg(3, s, e, "Moral", "{\\an5\\pos(540,%.1f)}%s" % (my + 160, short["moral"])))
    ass_path = wdir / "overlay.ass"
    ass_path.write_text("".join(ass), encoding="utf-8")

    # ---- encode
    fc, prev = [], "[0:v]"
    for i in range(1, 5):
        fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={FADE}:offset={starts[i]:.3f}[vx{i}]")
        prev = f"[vx{i}]"
    fc.append(f"{prev}ass={ass_path}[vout]")

    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for c in clips:
        cmd += ["-i", str(c)]
    for mp3 in narr:
        cmd += ["-i", str(mp3)]
    afc = []
    for j in range(4):
        ms = int(round(starts[j] * 1000))
        afc.append(f"[{5+j}:a]aresample=48000,adelay={ms}|{ms}[n{j}]")
    amix = "".join(f"[n{j}]" for j in range(4))
    afc.append(f"{amix}amix=inputs=4:duration=longest:normalize=0,"
               f"volume=-3dB,alimiter=limit=0.72:level=disabled,"
               f"apad,atrim=0:{total:.3f}[aout]")
    fc += afc
    out = ROOT / "shorts" / "out" / f"{sid}_15s.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
            "-t", f"{total:.3f}", "-r", str(FPS),
            "-c:v", "libx264", "-preset", "veryfast", "-b:v", "2000k", "-maxrate", "2400k",
            "-bufsize", "4000k", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)]
    run(cmd)
    size = out.stat().st_size / 1e6
    d = dur(out)
    print(f"OK {out}  {d:.2f}s  {size:.2f} MB", flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--data", default=str(ROOT / "shorts" / "shorts15.json"))
    a = ap.parse_args()
    data = json.loads(Path(a.data).read_text(encoding="utf-8"))
    only = set(a.only.split(",")) if a.only else None
    work = ROOT / "shorts" / "build"
    work.mkdir(parents=True, exist_ok=True)
    made = []
    for sh in data:
        if only and sh["id"] not in only:
            continue
        print(f"--- {sh['id']} {sh['title']}", flush=True)
        made.append(build(sh, work))
    print("done", len(made))


if __name__ == "__main__":
    main()
