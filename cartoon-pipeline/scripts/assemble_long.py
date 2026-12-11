#!/usr/bin/env python3
"""assemble_long.py - assemble a long episode in segments (4+ minutes).

render_episode.py's one-shot assemble re-encodes the whole timeline in a single
ffmpeg call; past ~2 minutes of video that no longer fits in one bash call.
This script does the same job in N segments, then joins them and muxes the
narration mix. Same overlays, same look, same output name.

    python3 assemble_long.py ../episodes/ep05/spec.json --segments 3 --keep
"""
import json
import subprocess
import sys
from pathlib import Path

import render_episode as R


def parse_ts(t):
    h, m, s = t.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def overlay_lines(ep, clips, starts, total):
    lines = [R.ASS_HEAD]
    first, last = 0.9, total - 0.6
    mark = ep.get("channel_mark", "الكرتون زمان")
    pw, ph, py = 436, 88, 200
    px = (R.W - pw) / 2
    lines.append(R.draw(first, last, R.rrect(px, py, pw, ph, ph / 2), "FFFFFF", "08"))
    lines.append(R.draw(first, last, R.circle(px + 54, py + ph / 2, 10), "288CE6", "00"))
    lines.append(R.dlg(2, first, last, "Mark",
                       "{\\an5\\pos(%.1f,%.1f)}%s" % (R.W / 2 + 12, py + ph / 2, mark)))
    if clips[0]["kind"] == "title":
        s, e = starts[0] + 0.35, starts[0] + clips[0]["sec"] - 0.15
        pw2, ph2 = 900, 396
        pxs, pys = (R.W - pw2) / 2, 520
        lines.append(R.draw(s, e, R.rrect(pxs, pys, pw2, ph2, 44), "DEEEF7", "10"))
        lines.append(R.dlg(3, s, e, "Title", "{\\an5\\pos(540,%.1f)}%s" % (pys + 150, ep["title"])))
        if ep.get("series"):
            lines.append(R.dlg(3, s, e, "Series", "{\\an5\\pos(540,%.1f)}%s" % (pys + 262, ep["series"])))
        if ep.get("subtitle"):
            lines.append(R.dlg(3, s, e, "Subtitle", "{\\an5\\pos(540,%.1f)}%s" % (pys + 340, ep["subtitle"])))
    for i, c in enumerate(clips):
        if c["kind"] != "scene":
            continue
        sc = c.get("sc") or {}
        cap = sc.get("cap_short") or R.short_cap(sc.get("caption") or sc.get("narration"))
        if not cap:
            continue
        for _ln in cap.split("\\N"):
            if R._vis(_ln) > R.CAP_PER_LINE:
                raise SystemExit(
                    f"ERROR caption line over {R.CAP_PER_LINE} visible chars ({R._vis(_ln)}): {_ln}")
        lines.append(R.dlg(4, starts[i] + 0.45, starts[i] + c["sec"] - 0.30, "Cap", cap))
    if clips[-1]["kind"] == "moral":
        i = len(clips) - 1
        s, e = starts[i] + 0.4, starts[i] + clips[i]["sec"] - 0.2
        mw, mh = 930, 430
        mx, my = (R.W - mw) / 2, 700
        lines.append(R.draw(s, e, R.rrect(mx, my, mw, mh, 40), "121A26", "26"))
        lines.append(R.dlg(3, s, e, "Moral", "{\\an5\\pos(540,%.1f)}%s" % (my + 160, ep["moral"])))
        if ep.get("moral_note"):
            lines.append(R.dlg(3, s, e, "Small", "{\\an5\\pos(540,%.1f)}%s" % (my + 330, ep["moral_note"])))
    return lines


def segment_ass(lines, t0, t1, path):
    out = [R.ASS_HEAD]
    for ln in lines:
        if not ln.startswith("Dialogue:"):
            continue
        parts = ln.split(":", 1)[1].split(",", 9)
        st, en = parse_ts(parts[1]), parse_ts(parts[2])
        if en <= t0 or st >= t1:
            continue
        parts[1] = R.ts(max(st, t0) - t0)
        parts[2] = R.ts(min(en, t1) - t0)
        out.append("Dialogue:" + ",".join(parts))
    Path(path).write_text("".join(out), encoding="utf-8")


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print(p.stderr[-2000:])
        sys.exit(f"ffmpeg failed: {' '.join(cmd[:6])}...")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--segments", type=int, default=3)
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--stage", default="all", help="all | audio | seg0..segN | join")
    a = ap.parse_args()

    spec_path = Path(a.spec).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    ep_dir = spec_path.parent
    build = ep_dir / "build"
    man = json.loads((build / "manifest.json").read_text(encoding="utf-8"))
    clips, starts, total = man["clips"], man["starts"], man["total"]
    ep = spec["episode"]
    print(f"segments={a.segments} clips={len(clips)} total={total:.2f}s", flush=True)

    lines = overlay_lines(ep, clips, starts, total)

    # ---- audio mix (fast, one pass, no video)
    audio = spec.get("audio") or {}
    narration = audio.get("scene_files") or []
    inputs, afc, amix = [], [], []
    idx = 0
    # narration[j] belongs to the j-th *scene* clip; the title card and the moral
    # card carry no narration, so line the files up with the scene clips only.
    scene_starts = [s for c, s in zip(clips, starts) if c.get("kind") == "scene"]
    if len(scene_starts) != len(narration):
        print(f"WARN scene clips {len(scene_starts)} vs narration {len(narration)}", flush=True)
    for j, f in enumerate(narration):
        if not f:
            continue
        p = (ep_dir / f).resolve()
        if not p.exists():
            print("WARN missing", p)
            continue
        inputs += ["-i", str(p)]
        ms = int(round(scene_starts[j] * 1000)) if j < len(scene_starts) else 0
        afc.append(f"[{idx}:a]aresample=48000,adelay={ms}|{ms}[n{j}]")
        amix.append(f"[n{j}]")
        idx += 1
    mix_path = build / "mix.wav"
    if amix and a.stage in ("all", "audio"):
        afc.append("".join(amix) + f"amix=inputs={len(amix)}:normalize=0:dropout_transition=0,"
                                   f"volume=-3dB,alimiter=limit=0.72:level=disabled:attack=5:release=60[aout]")
        run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(afc),
             "-map", "[aout]", "-c:a", "pcm_s16le", "-t", f"{total:.3f}", str(mix_path)])
        print("audio mix ok", flush=True)
    if a.stage == "audio":
        return

    # ---- video segments
    n = max(1, a.segments)
    per = (len(clips) + n - 1) // n
    segs = []
    for k in range(n):
        group = clips[k * per:(k + 1) * per]
        if not group:
            break
        if a.stage == "join" or (a.stage.startswith("seg") and a.stage != f"seg{k}"):
            segs.append(build / f"seg{k}.mp4")
            continue
        g0 = starts[k * per]
        gend = starts[k * per + len(group) - 1] + group[-1]["sec"]
        ass_p = build / f"seg{k}.ass"
        segment_ass(lines, g0, gend, ass_p)
        fc, prev = [], "[0:v]"
        for i in range(1, len(group)):
            tr = group[i].get("transition") or "fade"
            off = starts[k * per + i] - g0
            fc.append(f"{prev}[{i}:v]xfade=transition={tr}:duration={R.FADE}:offset={off:.3f}[vx{i}]")
            prev = f"[vx{i}]"
        fc.append(f"{prev}ass={ass_p}[vout]")
        dst = build / f"seg{k}.mp4"
        cmd = ["ffmpeg", "-y", "-loglevel", "error"]
        for c in group:
            cmd += ["-i", str(c["file"])]
        cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                "-r", str(R.FPS), "-t", f"{gend - g0:.3f}", str(dst)]
        run(cmd)
        segs.append(dst)
        print(f"segment {k+1}/{n} ok ({gend-g0:.1f}s)", flush=True)

    if a.stage.startswith("seg"):
        return
    # ---- concat + mux
    list_p = build / "segs.txt"
    list_p.write_text("".join(f"file '{p}'\n" for p in segs), encoding="utf-8")
    slug = ep.get("slug") or ep["id"]
    out = ep_dir / "out" / f"{ep['id']}_{slug}_{R.W}x{R.H}.mp4"
    out.parent.mkdir(exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(list_p)]
    if amix:
        cmd += ["-i", str(mix_path), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-c:v", "copy", "-movflags", "+faststart", "-t", f"{total:.3f}", str(out)]
    run(cmd)
    if not a.keep:
        for p in segs:
            p.unlink(missing_ok=True)
    print("OK", out)

    # ---- timing table
    timing = []
    for i, c in enumerate(clips):
        timing.append(dict(scene=(c.get("sc") or {}).get("n"), start=round(starts[i], 2),
                           end=round(starts[i] + c["sec"], 2), sec=round(c["sec"], 2),
                           kind=c["kind"]))
    (build / "timing.json").write_text(
        json.dumps(dict(episode=ep["id"], total_sec=round(total, 2), scenes=timing),
                   ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
