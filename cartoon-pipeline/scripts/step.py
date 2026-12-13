#!/usr/bin/env python3
"""step.py <epNN> [--budget SEC] - run the next unfinished build units for one episode.

Each unit is small enough for one short bash call (plates chunk, tts, clip range,
audio mix, one video segment, join, qa, review encode). Call it repeatedly until
it prints DONE or FAIL.

    python3 step.py ep20
"""
import glob
import json
import os
import subprocess
import sys
import time

ROOT = "/downloads/kids-pipeline"
LOGD = "/downloads/logs"
VOICE = "ar-EG-SalmaNeural"


def log(ep, msg):
    with open(f"{LOGD}/{ep}.log", "a", encoding="utf-8") as f:
        f.write(f"[{time.strftime('%H:%M:%S')}] {msg}\n")


def run(ep, cmd, cwd=f"{ROOT}/scripts"):
    log(ep, "RUN " + " ".join(cmd))
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if p.returncode != 0:
        log(ep, "ERR " + (p.stderr or p.stdout)[-1500:])
        return False
    return True


def spec(ep):
    return json.loads(open(f"{ROOT}/episodes/{ep}/spec.json", encoding="utf-8").read())


def plates_done(ep, names):
    return all(os.path.exists(f"{ROOT}/episodes/{ep}/images/{n}.png")
               and os.path.getsize(f"{ROOT}/episodes/{ep}/images/{n}.png") > 300000
               for n in names)


def main():
    ep = sys.argv[1]
    budget = 60.0
    if "--budget" in sys.argv:
        budget = float(sys.argv[sys.argv.index("--budget") + 1])
    t0 = time.time()
    os.makedirs(LOGD, exist_ok=True)
    s = spec(ep)
    n_sc = len(s["scenes"])
    n_clips = n_sc + 2
    all_names = ["title"] + [f"s{i:02d}" for i in range(1, n_sc + 1)] + ["moral"]
    build = f"{ROOT}/episodes/{ep}/build"
    out = glob.glob(f"{ROOT}/episodes/{ep}/out/*_1080x1920.mp4")

    def left():
        return budget - (time.time() - t0)

    # ---- 1. plates, 8 per unit
    while not plates_done(ep, all_names):
        todo = [n for n in all_names
                if not (os.path.exists(f"{ROOT}/episodes/{ep}/images/{n}.png")
                        and os.path.getsize(f"{ROOT}/episodes/{ep}/images/{n}.png") > 300000)]
        if left() < 25:
            print("plates pending", len(todo))
            return
        chunk = todo[:8]
        ok = run(ep, ["python3", "scene_engine.py", f"plan_{ep}",
                      "--out", f"../episodes/{ep}/images", "--R", "2.0",
                      "--only", ",".join(chunk)])
        if not ok:
            print("FAIL plates"); return

    # ---- 2. narration
    audio = [f"{ROOT}/episodes/{ep}/{f}" for f in s["audio"]["scene_files"]]
    if not all(os.path.exists(a) and os.path.getsize(a) > 2000 for a in audio):
        if left() < 30:
            print("tts pending"); return
        if not run(ep, ["python3", "tts_episode.py", f"../episodes/{ep}/spec.json"]):
            print("FAIL tts"); return

    # ---- 3. clips in ranges of 10
    for lo in range(0, n_clips, 5):
        hi = min(lo + 4, n_clips - 1)
        need = [i for i in range(lo, hi + 1)
                if not (os.path.exists(f"{build}/clip{i:02d}.mp4")
                        and os.path.getsize(f"{build}/clip{i:02d}.mp4") > 500000)]
        if not need:
            continue
        if left() < 40:
            print("clips pending", lo, hi)
            return
        if not run(ep, ["python3", "render_episode.py", f"../episodes/{ep}/spec.json",
                        "--clips-only", "--clip-range", f"{lo}-{hi}"]):
            print("FAIL clips"); return

    # ---- 4. audio mix
    if not (os.path.exists(f"{build}/mix.m4a") and os.path.getsize(f"{build}/mix.m4a") > 100000):
        if left() < 25:
            print("mix pending"); return
        if not run(ep, ["python3", "assemble_long.py", f"../episodes/{ep}/spec.json",
                        "--segments", "3", "--stage", "audio"]):
            print("FAIL mix"); return

    # ---- 5. video segments
    man = json.loads(open(f"{build}/manifest.json", encoding="utf-8").read())
    cl, st = man["clips"], man["starts"]
    per = (len(cl) + 3 - 1) // 3
    def seg_ok(k):
        f = f"{build}/seg{k}.mp4"
        if not (os.path.exists(f) and os.path.getsize(f) > 1000000):
            return False
        grp = cl[k * per:(k + 1) * per]
        if not grp:
            return True
        want = st[k * per + len(grp) - 1] + grp[-1]["sec"] - st[k * per]
        got = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v",
                                    "-show_entries", "stream=duration", "-of", "csv=p=0", f],
                                   capture_output=True, text=True).stdout.strip() or 0)
        return got >= want - 1.0
    for k in range(3):
        if seg_ok(k):
            continue
        if left() < 50:
            print("seg pending", k); return
        if not run(ep, ["python3", "assemble_long.py", f"../episodes/{ep}/spec.json",
                        "--segments", "3", "--stage", f"seg{k}"]):
            print("FAIL seg", k); return

    # ---- 6. join
    if not out:
        if left() < 40:
            print("join pending"); return
        if not run(ep, ["python3", "assemble_long.py", f"../episodes/{ep}/spec.json",
                        "--segments", "3", "--stage", "join", "--keep"]):
            print("FAIL join"); return
        out = glob.glob(f"{ROOT}/episodes/{ep}/out/*_1080x1920.mp4")

    # ---- 7. qa
    qa = f"{LOGD}/{ep}.qa"
    if not (os.path.exists(qa) and ("RESULT: PASS" in open(qa, encoding="utf-8").read()
                                    or "RESULT: FAIL" in open(qa, encoding="utf-8").read())):
        if left() < 45:
            print("qa pending"); return
        p = subprocess.run(["python3", "qa_check.py", f"../episodes/{ep}/spec.json"],
                           cwd=f"{ROOT}/scripts", capture_output=True, text=True)
        open(qa, "w", encoding="utf-8").write(p.stdout + p.stderr)
        if "RESULT: PASS" not in p.stdout:
            log(ep, "QA FAIL\n" + p.stdout)
            print("QA FAIL")
            return
        log(ep, "QA PASS")

    # ---- 8. review encode
    rev = f"{LOGD}/{ep}-review.mp4"
    if not (os.path.exists(rev) and os.path.getsize(rev) > 100000):
        if left() < 45:
            print("review pending"); return
        master = out[0]
        ok = run(ep, ["ffmpeg", "-y", "-loglevel", "error", "-i", master,
                      "-vf", "scale=720:1280", "-c:v", "libx264", "-preset", "veryfast",
                      "-b:v", "470k", "-maxrate", "530k", "-bufsize", "1060k",
                      "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-movflags", "+faststart", rev])
        if not ok:
            print("FAIL review"); return

    log(ep, "DONE")
    print("DONE", ep, os.path.getsize(rev) if os.path.exists(rev) else 0)


if __name__ == "__main__":
    main()
