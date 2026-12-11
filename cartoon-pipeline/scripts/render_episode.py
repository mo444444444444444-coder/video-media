#!/usr/bin/env python3
"""Kids cartoon episode renderer (الكرتون زمان production line).

Input : spec.json (episode + scenes + narration)
Output: out/<ep_id>_1080x1920.mp4  +  build/timing.json (narration timings)

Pipeline per episode:
  1. each scene still -> animated clip (ken-burns zoom/pan + grain + vignette)
  2. clips chained with crossfades (xfade)
  3. Arabic text burned in via a generated ASS file (libass = correct shaping)
  4. optional narration audio (per-scene files or one track) + music bed
"""
import argparse
import re
import json
import os
import subprocess
import sys
from pathlib import Path

FPS = 24
W, H = 1080, 1920
FADE = 0.6           # crossfade seconds between clips
SUP = 2              # supersample factor for the source before zoompan

FONT_TITLE = "Noto Kufi Arabic"
FONT_CAP = "Noto Naskh Arabic"

LOOKS = {
    "warm_grain": dict(eq="eq=contrast=1.09:saturation=1.13", grain=0, vig="vignette=PI/4.6"),
    "soft_paper": dict(eq="eq=contrast=1.02:saturation=0.98:brightness=0.01", grain=0, vig="vignette=PI/5.0"),
    "night_blue": dict(eq="eq=contrast=1.06:saturation=1.02,colorbalance=bs=0.05:rs=-0.03", grain=0, vig="vignette=PI/4.2"),
}


# ---------------------------------------------------------------- helpers
def run(cmd, quiet=True):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        sys.stderr.write("CMD: " + " ".join(cmd) + "\n")
        sys.stderr.write((p.stderr or "")[-5000:] + "\n")
        raise SystemExit(1)
    return p


def ts(sec):
    sec = max(sec, 0)
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def motion(name, n):
    """Return (z, x, y) expressions for zoompan over n frames."""
    N = max(n - 1, 1)
    cx = "(iw-iw/zoom)/2"
    cy = "(ih-ih/zoom)/2"
    Z = 1.12
    d = Z - 1.0
    if name == "in":
        return (f"1+{d:.4f}*on/{N}", cx, cy)
    if name == "out":
        return (f"{Z}-{d:.4f}*on/{N}", cx, cy)
    if name == "up":
        return (f"{Z}", cx, f"(ih-ih/zoom)*(1-on/{N})")
    if name == "down":
        return (f"{Z}", cx, f"(ih-ih/zoom)*on/{N}")
    if name == "left":
        return (f"{Z}", f"(iw-iw/zoom)*(1-on/{N})", cy)
    if name == "right":
        return (f"{Z}", f"(iw-iw/zoom)*on/{N}", cy)
    return (f"1+{d:.4f}*on/{N}", cx, cy)


def rrect(x, y, w, h, r):
    return (
        f"m {x+r:.1f} {y:.1f} l {x+w-r:.1f} {y:.1f} "
        f"b {x+w:.1f} {y:.1f} {x+w:.1f} {y:.1f} {x+w:.1f} {y+r:.1f} "
        f"l {x+w:.1f} {y+h-r:.1f} "
        f"b {x+w:.1f} {y+h:.1f} {x+w:.1f} {y+h:.1f} {x+w-r:.1f} {y+h:.1f} "
        f"l {x+r:.1f} {y+h:.1f} "
        f"b {x:.1f} {y+h:.1f} {x:.1f} {y+h:.1f} {x:.1f} {y+h-r:.1f} "
        f"l {x:.1f} {y+r:.1f} "
        f"b {x:.1f} {y:.1f} {x:.1f} {y:.1f} {x+r:.1f} {y:.1f}"
    )


def circle(cx, cy, r):
    k = 0.5523
    return (
        f"m {cx-r:.1f} {cy:.1f} "
        f"b {cx-r:.1f} {cy-r*k:.1f} {cx-r*k:.1f} {cy-r:.1f} {cx:.1f} {cy-r:.1f} "
        f"b {cx+r*k:.1f} {cy-r:.1f} {cx+r:.1f} {cy-r*k:.1f} {cx+r:.1f} {cy:.1f} "
        f"b {cx+r:.1f} {cy+r*k:.1f} {cx+r*k:.1f} {cy+r:.1f} {cx:.1f} {cy+r:.1f} "
        f"b {cx-r*k:.1f} {cy+r:.1f} {cx-r:.1f} {cy+r*k:.1f} {cx-r:.1f} {cy:.1f}"
    )


ASS_HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Mark,{ft},33,&H00141414,&H000000FF,&H00FFFFFF,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: Cap,{fc},64,&H00FFFFFF,&H000000FF,&H000C1218,&HB4000000,-1,0,0,0,100,100,0,0,1,9,5,2,70,70,1180,1
Style: Title,{ft},96,&H00281A10,&H000000FF,&H00FFFFFF,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: Series,{fc},46,&H001E78C8,&H000000FF,&H00FFFFFF,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: Moral,{ft},80,&H00FFFFFF,&H000000FF,&H00121A26,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: Subtitle,{fc},52,&H00301A0C,&H000000FF,&H00FFFFFF,&H00000000,-1,0,0,0,100,100,0,0,1,3,2,5,0,0,0,1
Style: Small,{ft},34,&H00DEEEF7,&H000000FF,&H00121A26,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""".format(ft=FONT_TITLE, fc=FONT_CAP)


def dlg(layer, start, end, style, text, margin=0):
    return f"Dialogue: {layer},{ts(start)},{ts(end)},{style},,{margin},{margin},0,,{text}\n"


def draw(start, end, path, colour, alpha="00", layer=1):
    return dlg(layer, start, end, "Mark",
               "{\\an7\\pos(0,0)\\p1\\1c&H%s&\\1a&H%s&\\bord0\\shad0}%s{\\p0}" % (colour, alpha, path))


# ---------------------------------------------------------------- build

CAP_PER_LINE = 20          # visible letters (diacritics take no width) that fit one line at 58 px
CAP_LINES = 2              # a caption is always at most two lines
_DIAC = dict.fromkeys(range(0x064B, 0x0653))


def _vis(x):
    """Width-bearing characters: Arabic diacritics add no width."""
    return len(x.translate(_DIAC).replace(" ", ""))


def _wrap_words(text, per_line):
    """Wrap into at most CAP_LINES lines, each at most per_line visible chars."""
    lines, cur = [], ""
    for w in text.split():
        cand = (cur + " " + w).strip()
        if _vis(cand) <= per_line:
            cur = cand
            continue
        if cur:
            lines.append(cur)
            cur = ""
        while _vis(w) > per_line:            # one word longer than a whole line
            k = len(w)
            while k > 1 and _vis(w[:k]) > per_line:
                k -= 1
            lines.append(w[:k])
            w = w[k:]
        cur = w
        if len(lines) >= CAP_LINES:
            return lines[:CAP_LINES]
    if cur and len(lines) < CAP_LINES:
        lines.append(cur)
    return lines[:CAP_LINES]


def short_cap(text, per_line=CAP_PER_LINE):
    """Two short caption lines that carry the meaning of a narration line.
    The full narration text is far too long to burn in, so take the first clause
    and only extend while the result still fits in two lines."""
    t = (text or "").replace("\\N", " ").strip()
    if not t:
        return ""
    parts = [p.strip() for p in re.split(r"[،؛,.!?؟:]+", t) if p.strip()] or [t]
    # whole clauses while they still fit in two lines (never cut a clause in half)
    take = ""
    for p in parts:
        cand = (take + "، " + p) if take else p
        if len(_wrap_words(cand, per_line)) <= CAP_LINES:
            take = cand
        else:
            break
    if not take:                       # a single clause is longer than two lines
        take = parts[0]
    lines = _wrap_words(take, per_line)
    if len(lines) < CAP_LINES and take != t:
        # fill the second line with the beginning of the next clause
        rest = t[len(take):].lstrip(" ،؛,.!?؟:")
        if rest:
            filler = _wrap_words(take + " " + rest, per_line)
            if len(filler) == CAP_LINES:
                lines = filler
    return "\\N".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--test", action="store_true", help="half-res 3-clip validation")
    ap.add_argument("--clips-only", action="store_true", help="phase 1: render animated clips")
    ap.add_argument("--assemble", action="store_true", help="phase 2: text + xfade + audio -> final")
    ap.add_argument("--no-audio", action="store_true")
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--clip-range", default="", help="e.g. 0-4 to render only those clips")
    args = ap.parse_args()

    spec_path = Path(args.spec).resolve()
    ep_dir = spec_path.parent
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    ep = spec["episode"]
    look = LOOKS.get(spec.get("look", "warm_grain"), LOOKS["warm_grain"])
    build = ep_dir / "build"
    out_dir = ep_dir / "out"
    build.mkdir(exist_ok=True)
    out_dir.mkdir(exist_ok=True)
    scale = 0.5 if args.test else 1.0
    ow, oh = int(W * scale), int(H * scale)
    manifest_path = build / ("manifest_test.json" if args.test else "manifest.json")

    # ---------- clip plan
    if args.assemble:
        man = json.loads(manifest_path.read_text(encoding="utf-8"))
        clips = man["clips"]
        for c in clips:
            c["file"] = Path(c["file"])
        _aud = spec.get("audio") or {}
        _nf = _aud.get("scene_files") or []
        if _nf and not args.no_audio:
            si = 0
            for c in clips:
                if c["kind"] != "scene":
                    continue
                f = _nf[si] if si < len(_nf) else None
                si += 1
                if not f:
                    continue
                fp = (ep_dir / f).resolve()
                if not fp.exists():
                    print("WARN missing narration", fp)
                    continue
                out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                      "format=duration", "-of", "csv=p=0", str(fp)],
                                     capture_output=True, text=True).stdout.strip()
                try:
                    d = float(out)
                except ValueError:
                    continue
                c["sec"] = round(max(c["sec"], d + 1.0), 2)
                print(f"retime scene {c.get('sc', {}).get('n')}: audio {d:.2f}s -> {c['sec']}s")
        _starts, _t = [], 0.0
        for i, c in enumerate(clips):
            _starts.append(round(_t, 3))
            _t += c["sec"] - (FADE if i < len(clips) - 1 else 0.0)
        man["starts"], man["total"] = _starts, round(_starts[-1] + clips[-1]["sec"], 3)
        manifest_path.write_text(json.dumps(man, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
        print("retimed total", man["total"])
    else:
        clips = []
        title = spec.get("title_card", {})
        if title.get("image"):
            clips.append(dict(kind="title", image=title["image"], sec=title.get("sec", 4.5),
                              motion=title.get("motion", "in")))
        for sc in spec["scenes"]:
            clips.append(dict(kind="scene", image=sc["image"], sec=float(sc["sec"]),
                              motion=sc.get("motion", "in"), sc=sc,
                              transition=sc.get("transition")))
        moral = spec.get("moral_card", {})
        if moral.get("image"):
            clips.append(dict(kind="moral", image=moral["image"], sec=moral.get("sec", 6.0),
                              motion=moral.get("motion", "out")))
        if args.test:
            clips = clips[:3]
            for c in clips:
                c["sec"] = 2.0

        aud = spec.get("audio") or {}
        narr_files = aud.get("scene_files") or []
        if narr_files and not args.no_audio:
            si = 0
            for c in clips:
                if c["kind"] != "scene":
                    continue
                f = narr_files[si] if si < len(narr_files) else None
                si += 1
                if not f:
                    continue
                fp = (ep_dir / f).resolve()
                if not fp.exists():
                    print("WARN missing narration", fp)
                    continue
                out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                      "format=duration", "-of", "csv=p=0", str(fp)],
                                     capture_output=True, text=True).stdout.strip()
                try:
                    d = float(out)
                except ValueError:
                    continue
                c["sec"] = round(max(c["sec"], d + 1.0), 2)
                print(f"retime scene {c['sc'].get('n')}: audio {d:.2f}s -> {c['sec']}s")

        if args.clip_range:
            lo, hi = [int(v) for v in args.clip_range.split("-")]
        else:
            lo, hi = 0, len(clips) - 1
        for i, c in enumerate(clips):
            if not (lo <= i <= hi):
                c["file"] = str(build / f"clip{i:02d}{'_test' if args.test else ''}.mp4")
                c["n"] = int(round(c["sec"] * FPS))
                continue
            img = (ep_dir / c["image"]).resolve()
            if not img.exists():
                raise SystemExit(f"missing image: {img}")
            n = int(round(c["sec"] * FPS))
            z, x, y = motion(c["motion"], n)
            eq = look["eq"]
            if c["kind"] in ("title", "moral"):
                eq = "eq=contrast=1.03:saturation=1.02:brightness=-0.06"
            vf = (
                f"[0:v]scale={W*SUP}:{H*SUP}:force_original_aspect_ratio=increase,"
                f"crop={W*SUP}:{H*SUP},"
                f"zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={ow}x{oh}:fps={FPS},"
                f"{eq},{('noise=alls=%d:allf=u,' % look['grain']) if look['grain'] else ''}{look['vig']},format=yuv420p[v]"
            )
            dst = build / f"clip{i:02d}{'_test' if args.test else ''}.mp4"
            print(f"clip {i+1}/{len(clips)} {c['kind']} {c['sec']}s", flush=True)
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(img),
                 "-filter_complex", vf, "-map", "[v]", "-frames:v", str(n),
                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                 "-pix_fmt", "yuv420p", str(dst)])
            c["file"] = str(dst)
            c["n"] = n

        starts, t = [], 0.0
        for i, c in enumerate(clips):
            starts.append(round(t, 3))
            t += c["sec"] - (FADE if i < len(clips) - 1 else 0.0)
        total = round(starts[-1] + clips[-1]["sec"], 3)
        manifest_path.write_text(json.dumps(dict(clips=clips, starts=starts, total=total),
                                            ensure_ascii=False, indent=1), encoding="utf-8")
        if args.clips_only:
            print(f"clips done, total {total}s")
            return

    man = json.loads(manifest_path.read_text(encoding="utf-8"))
    starts, total = man["starts"], man["total"]

    # ---------- ASS overlay
    ass = [ASS_HEAD]
    first, last = 0.9, total - 0.6
    mark = ep.get("channel_mark", "الكرتون زمان")
    pw, ph, py = 436, 88, 200
    px = (W - pw) / 2
    ass.append(draw(first, last, rrect(px, py, pw, ph, ph / 2), "FFFFFF", "08"))
    ass.append(draw(first, last, circle(px + 54, py + ph / 2, 10), "288CE6", "00"))
    ass.append(dlg(2, first, last, "Mark",
                   "{\\an5\\pos(%.1f,%.1f)}%s" % (W / 2 + 12, py + ph / 2, mark)))

    if clips[0]["kind"] == "title":
        s, e = starts[0] + 0.35, starts[0] + clips[0]["sec"] - 0.15
        panel_w, panel_h = 900, 396
        pxs, pys = (W - panel_w) / 2, 520
        ass.append(draw(s, e, rrect(pxs, pys, panel_w, panel_h, 44), "DEEEF7", "10"))
        ass.append(dlg(3, s, e, "Title",
                       "{\\an5\\pos(540,%.1f)}%s" % (pys + 150, ep["title"])))
        if ep.get("series"):
            ass.append(dlg(3, s, e, "Series",
                           "{\\an5\\pos(540,%.1f)}%s" % (pys + 262, ep["series"])))
        if ep.get("subtitle"):
            ass.append(dlg(3, s, e, "Subtitle",
                           "{\\an5\\pos(540,%.1f)}%s" % (pys + 340, ep["subtitle"])))

    for i, c in enumerate(clips):
        if c["kind"] != "scene":
            continue
        sc = c.get("sc") or {}
        cap = sc.get("cap_short") or short_cap(sc.get("caption") or sc.get("narration"))
        if not cap:
            continue
        for _ln in cap.split("\\N"):
            if _vis(_ln) > CAP_PER_LINE:
                raise SystemExit(
                    f"ERROR caption line over {CAP_PER_LINE} visible chars ({_vis(_ln)}): {_ln}")
        if len(cap.split("\\N")) > CAP_LINES:
            raise SystemExit(f"ERROR caption has more than {CAP_LINES} lines: {cap}")
        ass.append(dlg(4, starts[i] + 0.45, starts[i] + c["sec"] - 0.30, "Cap", cap))

    if clips[-1]["kind"] == "moral":
        i = len(clips) - 1
        s, e = starts[i] + 0.4, starts[i] + clips[i]["sec"] - 0.2
        mw, mh = 930, 430
        mx, my = (W - mw) / 2, 700
        ass.append(draw(s, e, rrect(mx, my, mw, mh, 40), "121A26", "26"))
        ass.append(dlg(3, s, e, "Moral",
                       "{\\an5\\pos(540,%.1f)}%s" % (my + 160, ep["moral"])))
        if ep.get("moral_note"):
            ass.append(dlg(3, s, e, "Small",
                           "{\\an5\\pos(540,%.1f)}%s" % (my + 330, ep["moral_note"])))

    ass_path = build / "overlay.ass"
    ass_path.write_text("".join(ass), encoding="utf-8")

    # ---------- video graph
    fc = []
    prev = "[0:v]"
    for i in range(1, len(clips)):
        tr = clips[i].get("transition") or "fade"
        fc.append(f"{prev}[{i}:v]xfade=transition={tr}:duration={FADE}:offset={starts[i]:.3f}[vx{i}]")
        prev = f"[vx{i}]"
    fc.append(f"{prev}ass={ass_path}[vout]")

    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for c in clips:
        cmd += ["-i", str(c["file"])]

    # ---------- audio
    audio = spec.get("audio") or {}
    narration = audio.get("scene_files") or []
    music = audio.get("music")
    amix = []
    afc = []
    idx = len(clips)
    if music and not args.no_audio:
        cmd += ["-stream_loop", "-1", "-i", str((ep_dir / music).resolve())]
        afc.append(f"[{idx}:a]volume={audio.get('music_gain', 0.12)},atrim=0:{total:.3f},"
                   f"asetpts=N/SR/TB,afade=t=in:st=0:d=1.5,"
                   f"afade=t=out:st={max(total-2,0):.3f}:d=2[mus]")
        amix.append("[mus]")
        idx += 1
    if narration and not args.no_audio:
        for j, f in enumerate(narration):
            if not f:
                continue
            p = (ep_dir / f).resolve()
            if not p.exists():
                print(f"WARN missing narration {p}")
                continue
            cmd += ["-i", str(p)]
            ms = int(round(starts[j] * 1000))
            afc.append(f"[{idx}:a]aresample=48000,adelay={ms}|{ms}[n{j}]")
            amix.append(f"[n{j}]")
            idx += 1
    if amix:
        afc.append("".join(amix) + f"amix=inputs={len(amix)}:normalize=0:dropout_transition=0,"
                                   "volume=-3dB,alimiter=limit=0.72:level=disabled:attack=5:release=60[aout]")

    graph = ";".join(fc + afc)
    cmd += ["-filter_complex", graph, "-map", "[vout]"]
    if amix:
        cmd += ["-map", "[aout]", "-c:a", "aac", "-b:a", "192k"]
    else:
        ins = ["-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
        k = cmd.index("-filter_complex")
        cmd = cmd[:k] + ins + cmd[k:]
        cmd += ["-map", f"{len(clips)}:a", "-c:a", "aac", "-b:a", "96k"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
            "-r", str(FPS), "-movflags", "+faststart", "-t", f"{total:.3f}"]

    slug = ep.get("slug") or ep["id"]
    dst = out_dir / f"{ep['id']}_{slug}_{ow}x{oh}.mp4"
    cmd += [str(dst)]
    print(f"assembling {dst.name} total={total:.2f}s clips={len(clips)}", flush=True)
    run(cmd)
    print("OK", dst)

    timing = []
    for i, c in enumerate(clips):
        if c["kind"] != "scene":
            continue
        sc = c.get("sc") or {}
        timing.append(dict(scene=sc.get("n"), start=round(starts[i], 2),
                           end=round(starts[i] + c["sec"], 2), sec=round(c["sec"], 2),
                           narration=sc.get("narration", "")))
    (build / "timing.json").write_text(
        json.dumps(dict(episode=ep["id"], total_sec=round(total, 2), scenes=timing),
                   ensure_ascii=False, indent=2), encoding="utf-8")

    if not args.keep:
        for c in clips:
            try:
                Path(c["file"]).unlink()
            except OSError:
                pass


if __name__ == "__main__":
    main()
