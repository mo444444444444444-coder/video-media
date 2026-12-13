#!/usr/bin/env python3
"""rig.py - per-frame character animation + camera composite.

New standard: figures actually move (arms, head, blink, mouth) instead of a
single still plate.  A scene supplies a background plate (R=2) plus a list of
actors; this module renders each frame: camera crop -> actor layers drawn at
the frame's animation phase -> RGB frame.
"""
import math

import numpy as np
import wave
from array import array

from PIL import Image, ImageFilter

import figures


class Frame:
    """Canvas-compatible wrapper over an RGB frame at a given design scale."""

    def __init__(self, img, R=1.0):
        self.img = img
        self.R = float(R)
        self.w, self.h = img.size

    def layer(self, box, pad=0):
        from paperart import Layer
        return Layer(box, self.R, pad=pad)

    def paste(self, lay, shadow=None):
        if shadow:
            from PIL import ImageFilter
            a = lay.img.split()[3]
            sh = Image.new("RGBA", lay.img.size, (0, 0, 0, 0))
            col = shadow.get("colour", (42, 30, 23))
            sh.paste(Image.new("RGBA", lay.img.size, col + (shadow.get("alpha", 70),)), (0, 0))
            sh.putalpha(a.point(lambda v: int(v * shadow.get("alpha", 70) / 255)))
            sh = sh.filter(ImageFilter.GaussianBlur(shadow.get("blur", 14) * self.R))
            x = int(lay.ox * self.R + shadow.get("dx", 0) * self.R)
            y = int(lay.oy * self.R + shadow.get("dy", 10) * self.R)
            self._comp(sh, (x, y))
        self._comp(lay.img, (int(lay.ox * self.R), int(lay.oy * self.R)))

    def _comp(self, im, xy):
        x, y = xy
        x0, y0 = max(0, x), max(0, y)
        x1 = min(self.w, x + im.width)
        y1 = min(self.h, y + im.height)
        if x1 <= x0 or y1 <= y0:
            return
        crop = im.crop((x0 - x, y0 - y, x1 - x, y1 - y))
        self.img.paste(crop, (x0, y0), crop)


# ---------------------------------------------------------------- envelopes
def speech_envelope(wav_path, fps, n_frames):
    """Per-frame mouth openness 0..1 from a scene's narration wav."""
    try:
        w = wave.open(str(wav_path), "rb")
    except Exception:
        return [0.0] * n_frames
    sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
    raw = w.readframes(w.getnframes())
    w.close()
    if sw != 2:
        return [0.0] * n_frames
    a = array("h")
    a.frombytes(raw[: len(raw) // 2 * 2])
    if ch > 1:
        a = a[::ch]
    if not len(a) or not sr:
        return [0.0] * n_frames
    per = max(1, sr // fps)
    vals = []
    for i in range(n_frames):
        seg = a[i * per:(i + 1) * per]
        if not seg:
            vals.append(0.0)
            continue
        rms = math.sqrt(sum(v * v for v in seg) / len(seg)) / 32768.0
        vals.append(rms)
    peak = max(vals) or 1.0
    out = [min(1.0, (v / peak) ** 0.6) for v in vals]
    # keep a whisper of motion so the mouth is never dead-frozen mid-sentence
    return out


# ---------------------------------------------------------------- near layer
GRASS_COLS = [(104, 84, 56), (120, 96, 62), (88, 92, 58), (132, 108, 70), (96, 100, 64)]


def grass_clusters(cv, box, n=16, h=(26, 84), seed=5, colours=None):
    """Near-camera grass as clusters of 3-4 curved blades, not straight spikes."""
    import random
    rnd = random.Random(seed)
    cols = colours or GRASS_COLS
    x0, y0, x1, y1 = box
    lay = cv.layer(box)
    base_y = y1
    for i in range(n):
        cxp = x0 + (i + 0.5) * (x1 - x0) / n + rnd.uniform(-22, 22)
        blades = rnd.randint(5, 7)
        for b in range(blades):
            col = cols[rnd.randrange(len(cols))]
            bh = rnd.uniform(*h)
            lean = rnd.uniform(-34, 34)
            bx = cxp + rnd.uniform(-20, 20)
            midx, midy = bx + lean * 0.45, base_y - bh * 0.62
            tipx, tipy = bx + lean, base_y - bh
            lay.capsule((bx, base_y), (midx, midy), rnd.uniform(2.6, 4.2), col)
            lay.capsule((midx, midy), (tipx, tipy), rnd.uniform(2.0, 3.2), col)
    cv.paste(lay)


# ---------------------------------------------------------------- animation
def phase_kwargs(actor, t, env, fps):
    """Animation values for one actor at time t (seconds)."""
    seed = actor.get("seed", 0.0)
    amp = actor.get("arm_amp", 9.0)
    f_arm = actor.get("arm_hz", 0.42)
    al = actor.get("arm_l", 12.0) + amp * math.sin(2 * math.pi * f_arm * t + seed)
    ar = actor.get("arm_r", 12.0) + amp * math.sin(2 * math.pi * f_arm * t + seed + 2.1)
    # head turn: slow, occasional, one direction then back
    look = 0.55 * math.sin(2 * math.pi * 0.11 * t + seed * 0.7)
    # blink: every ~3.1s for ~4 frames
    period = 3.1 + 0.4 * (seed % 1.0)
    blink = (t % period) < (4.0 / fps)
    bob = 1.6 * math.sin(2 * math.pi * 0.5 * t + seed)
    i = min(len(env) - 1, max(0, int(t * fps))) if env else 0
    talk = env[i] if env else 0.0
    if actor.get("mute"):
        talk = 0.0
    return dict(arm_l=al, arm_r=ar, look=look, blink=blink, bob=bob, talk=talk)


SHADOW_RGB = (44, 30, 20)
SHADOW_MIN_DELTA = 0.12    # calibrated 2026-12-13: the invisible shadow on ep29 s21 measured 6.6%, a good one 20%


def _mean_lum(im, box):
    c = im.crop(box).convert("L")
    a = np.asarray(c, dtype=float) if np is not None else None
    if a is None:
        return None
    return float(a.mean()) if a.size else None


def draw_shadow(fr, actor, alpha=0.55):
    """Soft contact shadow under the figure so it stands on the ground.

    Returns how much the shadow actually darkened the ground (0..1). A shadow drawn
    in the same tone as the floor reads as NO shadow - the parent caught exactly that
    on ep29 scene 21 - so the renderer measures it and the episode fails QA if any
    figure's shadow is invisible against its ground.
    """
    x, y, s = actor["x"], actor["y"], actor.get("s", 1.0)
    # footprint on the ground: about the shoulder width, so the shadow stops at the
    # body edge and never smears across the props next to the figure (parent, 2026-12-13)
    w, h = 56 * s, 15 * s
    cy = y - 5 * s
    box = (int(x - w - 8 * s), int(cy - h - 8 * s), int(x + w + 8 * s), int(cy + h + 8 * s))
    before = _mean_lum(fr.img, box)
    # ONE soft shadow (parent, 2026-12-13): a blurred ellipse keeps the 20% depth
    # but loses the hard edge, so it reads as a single shadow under the figure.
    pad = 24 * s
    lay = fr.layer((x - w - pad, cy - h - pad, x + w + pad, cy + h + pad))
    lay.ell((x - w, cy - h, x + w, cy + h), SHADOW_RGB + (255,))
    a = lay.img.split()[3].point(lambda v: int(v * alpha))
    a = a.filter(ImageFilter.GaussianBlur(max(2, int(7 * getattr(fr, "R", 2)))))
    lay.img.putalpha(a)
    fr.paste(lay)
    after = _mean_lum(fr.img, box)
    if before and after is not None:
        return max(0.0, 1.0 - after / before)
    return None


SHADOW_LOG = []


def draw_actor(fr, actor, t, env, fps):
    kw = phase_kwargs(actor, t, env, fps)
    if actor.get("shadow", True):
        d = draw_shadow(fr, actor, actor.get("shadow_alpha", 0.55))
        if d is not None:
            SHADOW_LOG.append(d)
    kind = actor.get("kind", "boy")
    fn = getattr(figures, kind)
    extra = dict(actor.get("fig", {}))
    extra.update(kw)
    # the animated path draws exactly one ground shadow (draw_shadow above); the
    # figure's own blurred sprite drop shadow is off unless a scene asks for it
    extra.setdefault("shadow", False)
    prev = getattr(figures, "ANIMATED", False)
    figures.ANIMATED = True
    try:
        fn(fr, actor["x"], actor["y"], s=actor.get("s", 1.0),
           flip=actor.get("flip", False), expr=actor.get("expr", "happy"), **extra)
    finally:
        figures.ANIMATED = prev


# ---------------------------------------------------------------- camera
def camera_box(cam, t, dur, W, H):
    """Return the crop box (in plate pixels) for time t."""
    z0, z1 = cam.get("z", (1.0, 1.06))
    p = min(1.0, max(0.0, t / dur)) if dur > 0 else 0.0
    ease = p * p * (3 - 2 * p)
    z = z0 + (z1 - z0) * ease
    px, py = cam.get("pan", (0.0, 0.0))
    cw, ch = W / z, H / z
    cx = W / 2 + px * W * (ease - 0.5)
    cy = H / 2 + py * H * (ease - 0.5) + cam.get("y", 0.0) * H
    x0 = min(max(0, cx - cw / 2), W - cw)
    y0 = min(max(0, cy - ch / 2), H - ch)
    return (x0, y0, x0 + cw, y0 + ch)


def camera_map(box, out_size=(1080, 1920), R=1.0):
    """Design-space -> frame-space mapping for a camera crop box (box in plate px)."""
    bx0, by0, bx1, by1 = box
    k = out_size[0] / float(bx1 - bx0)
    return (lambda x, y: ((x * R - bx0) * k, (y * R - by0) * k)), k * R


def compose(plate, cam, t, dur, actors, env, fps, out_size=(1080, 1920)):
    """One finished frame: camera crop, then every actor in design coords."""
    W, H = plate.size
    box = camera_box(cam, t, dur, W, H)
    img = plate.crop(tuple(int(round(v)) for v in box)).resize(out_size, Image.LANCZOS)
    fr = Frame(img, R=1.0)
    R = W / 1080.0
    to_frame, k = camera_map(box, out_size, R)
    for a in actors:
        fx, fy = to_frame(a["x"], a["y"])
        actor = dict(a)
        actor["x"], actor["y"] = fx, fy
        actor["s"] = a.get("s", 1.0) * k
        draw_actor(fr, actor, t, env, fps)
    return fr.img


def frame_from_plate(plate, cam, t, dur, out_size=(1080, 1920)):
    W, H = plate.size
    box = camera_box(cam, t, dur, W, H)
    return plate.crop(tuple(int(round(v)) for v in box)).resize(out_size, Image.LANCZOS)
