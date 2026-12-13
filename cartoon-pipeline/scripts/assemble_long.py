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


def wrap_cap(cap, width=980):
    """Wrap a caption to what libass actually fits, measured with the real font,
    so the band height follows the number of RENDERED lines (parent, 2026-12-13).
    A line never ends on a connector or a colon (parent, 2026-12-13).
    Returns (text_with_\\N, n_lines, fs)."""
    from PIL import ImageFont
    FONT = "/usr/share/fonts/truetype/noto/NotoNaskhArabic-Regular.ttf"
    text = " ".join(l.strip() for l in cap.split("\\N") if l.strip())

    def wrap_one(txt, fs):
        f = ImageFont.truetype(FONT, fs)
        out, cur = [], ""
        for w in txt.split():
            trial = (cur + " " + w).strip()
            if not cur or f.getbbox(trial)[2] <= width:
                cur = trial
            else:
                out.append(cur)
                cur = w
        if cur:
            out.append(cur)
        return out

    def fits(lines, fs):
        f = ImageFont.truetype(FONT, fs)
        return all(f.getbbox(l)[2] <= width for l in lines)

    for fs in (124, 108, 92):
        lines = balance(pull_tails(wrap_one(text, fs)))
        if len(lines) <= (2 if fs == 124 else 3) and fits(lines, fs):
            return "\\N".join(lines[:4]), len(lines[:4]), fs
    lines = balance(pull_tails(wrap_one(text, 92)))
    return "\\N".join(lines[:4]), len(lines[:4]), 92


# a caption line must never END on a connector or a colon (parent rule, 2026-12-13):
# "وقال:" or "ثم" or "و" alone at the end of a line reads as a broken sentence.
# The dangling word is pulled down to start the next line instead.
_CONNECTORS = {
    "و", "ف", "ثم", "وقال", "فقال", "قال", "وقالت", "فقالت", "قالت",
    "لكن", "لكنه", "لكنها", "لكنهم", "أن", "إن", "قد", "لقد", "حتى",
    "بل", "أو", "أما", "فلم", "ولم", "وقد", "فقد", "وكان", "فكان",
    "لا", "لم", "لن", "ما", "هل", "كي", "لكي", "أم",
}


def _bare(w):
    """Strip Arabic diacritics and trailing punctuation for the connector test."""
    import unicodedata
    w = "".join(ch for ch in unicodedata.normalize("NFD", w)
                if not unicodedata.combining(ch))
    return w.strip(":\u060c\u061b.,!?\u061f\u0640 ")


def _dangles(word):
    if word.strip().endswith((":", "\u060c")):
        return True
    return _bare(word) in _CONNECTORS


def balance(lines):
    """No one-word line, and never a single word alone on the last line
    (parent, 2026-12-13): a subject and its predicate must not be split."""
    out = [l for l in lines if l.strip()]
    for i in range(len(out) - 1, 0, -1):
        if len(out[i].split()) < 2:
            prev = out[i - 1].split()
            if len(prev) > 1:
                out[i] = (prev[-1] + " " + out[i]).strip()
                out[i - 1] = " ".join(prev[:-1])
    return [l for l in out if l.strip()]


def pull_tails(lines):
    out = [l for l in lines]
    for i in range(len(out) - 1):
        ws = out[i].split()
        if len(ws) == 1 and _dangles(ws[-1]) and out[i + 1].strip():
            out[i + 1] = (ws[-1] + " " + out[i + 1]).strip()
            out[i] = ""
        elif len(ws) > 1 and _dangles(ws[-1]):
            moved = ws[-1]
            out[i] = " ".join(ws[:-1])
            out[i + 1] = (moved + " " + out[i + 1]).strip()
    return [l for l in out if l.strip()]


def overlay_lines(ep, clips, starts, total):
    lines = [R.ASS_HEAD]
    first, last = 0.9, total - 0.6
    mark = ep.get("channel_mark", "الكرتون زمان")
    # the channel badge sits in the empty top-left corner, never over a face
    # (parent, 2026-12-13: it landed on the boy's hair in the close-up)
    pw, ph, py = 330, 66, 34
    px = 30
    lines.append(R.draw(first, last, R.rrect(px, py, pw, ph, ph / 2), "FFFFFF", "08"))
    lines.append(R.draw(first, last, R.circle(px + 40, py + ph / 2, 8), "288CE6", "00"))
    lines.append(R.dlg(2, first, last, "Mark",
                       "{\\an5\\pos(%.1f,%.1f)}%s" % (px + (pw + 34) / 2, py + ph / 2, mark)))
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
    # captions: a separate captions.txt (blank-line separated blocks, two lines
    # each, full tashkeel) beats the auto shortener when the file exists.
    cap_blocks = []
    cap_file = Path(ep.get("_dir", ".")) / "captions.txt"
    if cap_file.exists():
        raw = [b for b in cap_file.read_text(encoding="utf-8").split("\n\n") if b.strip()]
        cap_blocks = [b.strip().splitlines() for b in raw]
    # caption band glued to the bottom edge of the frame (parent, 2026-12-13):
    # no strip of floor left under it, and it still clears every figure (feet <= 1450).
    BAND_Y, BAND_H = 1600, 320
    scene_i = 0
    for i, c in enumerate(clips):
        if c["kind"] != "scene":
            continue
        sc = c.get("sc") or {}
        if scene_i < len(cap_blocks) and cap_blocks[scene_i]:
            cap = "\\N".join(l.strip() for l in cap_blocks[scene_i][:3])
        else:
            cap = sc.get("cap_short") or R.short_cap(sc.get("caption") or sc.get("narration"))
        scene_i += 1
        if not cap:
            continue
        s0, s1 = starts[i] + 0.35, starts[i] + c["sec"] - 0.25
        cap, n_lines, fs = wrap_cap(cap)
        # band height follows the number of lines (parent rule, 2026-12-13):
        # 2 lines -> top 1600, 3 -> 1470, 4 -> 1360; bottom stays glued to 1920.
        band_top = {1: 1600, 2: 1600, 3: 1470, 4: 1360}.get(n_lines, 1360)
        band_h = 1920 - band_top
        lines.append(R.draw(s0, s1, R.rrect(0, band_top, R.W, band_h, 0), "0E1116", "18"))
        lines.append(R.dlg(4, s0, s1, "Cap",
                           "{\\an5\\pos(540,%.1f)\\fs%d\\bord8\\shad0"
                           "\\1c&HFFFFFF&\\3c&H101820&}%s" % (band_top + band_h / 2 + 4, fs, cap)))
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

    ep = dict(ep)
    ep["_dir"] = str(ep_dir)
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
    # MANDATORY GATE (parent, 2026-12-13): render_anim leaves a ~0.04s clip behind when
    # it is killed mid-render, and that passes silently into a short segment. Every clip
    # must be as long as the timeline says before any segment is built.
    import subprocess as _sp

    def _cdur(p):
        o = _sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-of", "csv=p=0", str(p)], capture_output=True, text=True)
        try:
            return float(o.stdout.strip())
        except ValueError:
            return 0.0

    bad = []
    for c in clips:
        d = _cdur(c["file"])
        if abs(d - c["sec"]) > 0.25:
            bad.append((Path(c["file"]).name, round(d, 2), round(c["sec"], 2)))
    if bad:
        sys.exit(f"CLIP GATE: {len(bad)} clip(s) do not match the timeline "
                 f"(name, got, expected): {bad[:6]} - re-render them")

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
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-profile:v", "high", "-level", "4.0", "-pix_fmt", "yuv420p",
                "-r", str(R.FPS), "-t", f"{gend - g0:.3f}", str(dst)]
        run(cmd)
        segs.append(dst)
        print(f"segment {k+1}/{n} ok ({gend-g0:.1f}s)", flush=True)

    if a.stage.startswith("seg"):
        return
    # ---- concat + mux
    # MANDATORY GATE (parent, 2026-12-12): segments are deleted after every join, so a
    # join run against a partly-rebuilt set silently produces a short master (ep28 once
    # came out 206s instead of 215.7s). Refuse to join unless all segments exist and
    # their total length matches the clip timeline.
    import subprocess as _sp

    def _dur(p):
        o = _sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-of", "csv=p=0", str(p)], capture_output=True, text=True)
        try:
            return float(o.stdout.strip())
        except ValueError:
            return 0.0

    missing = [p.name for p in segs if not p.exists()]
    if missing:
        sys.exit(f"JOIN REFUSED: missing segments {missing} - rebuild them (seg0..seg{n-1}) first")
    got = sum(_dur(p) for p in segs)
    # segments each carry a frame or two of rounding; only a SHORT total means lost content
    if got < total - 1.0 or got > total + 6.0:
        sys.exit(f"JOIN REFUSED: segments total {got:.2f}s but the episode is {total:.2f}s")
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
