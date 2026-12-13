#!/usr/bin/env python3
"""cinema.py - layered cinematic atmosphere for «حكايات القرية» plates.

Adds the depth stack the channel asked for:
  sky gradient (already in the decor sets) -> distant silhouette -> fog band
  -> cast -> props -> foreground element -> god rays / motes -> grain+vignette

Every function draws in 1080x1920 plate coordinates and takes a Canvas from
paperart. Use them through a plate dict:

    dict(bg=("field", {...}), cast=[...], props=[...],
         depth=[Q2("hills", y=1180, colour="#6C7F93", alpha=120)],
         fog=[Q2("band", y0=900, y1=1250, colour="#F6E7CC", alpha=70)],
         fg=[Q2("grass", h=260, colour="#2C3A2E")],
         atmos=[Q2("rays", x=820, y=430), Q2("motes", n=26)])
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from paperart import hx, mix, shade

W, H = 1080, 1920


def _blurred(cv, draw_fn, box, blur):
    """Draw on a scratch RGBA layer, blur it, composite at once (cheap softness)."""
    R = cv.R
    x0, y0, x1, y1 = [int(v * R) for v in box]
    w, h = max(2, x1 - x0), max(2, y1 - y0)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    draw_fn(d, w, h)
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur * R))
    base = cv.img.convert("RGBA")
    base.alpha_composite(im, (x0, y0))
    cv.img = base.convert(cv.img.mode)


# ------------------------------------------------------------ paper-cut depth
def ridge(cv, y=1180, colour="#8FA2B4", alpha=80, amp=34, seed=5, blur=1.2):
    """a second, paler ridge behind the decor's own hills - pure depth cue."""
    c = hx(colour) if isinstance(colour, str) else colour
    rnd = random.Random(seed)
    pts = [(0, H)]
    x = 0
    while x <= W:
        pts.append((x, y + rnd.uniform(-amp, amp)))
        x += 120
    pts.append((W, H))
    off = int((y - 160) * cv.R)

    def draw(d, w, h):
        d.polygon([(int(px * cv.R), int(py * cv.R) - off) for px, py in pts], fill=c + (alpha,))

    _blurred(cv, draw, (0, y - 160, W, H), blur)


def band(cv, y0=1040, y1=1340, colour="#F8E9CE", alpha=42, blur=48, seed=11):
    """horizon haze - sits behind the cast, never over their faces."""
    c = hx(colour) if isinstance(colour, str) else colour

    def draw(d, w, h):
        hh = max(1, h)
        for i in range(hh):
            tt = i / hh
            a = int(alpha * math.sin(math.pi * tt))
            d.line([(0, i), (w, i)], fill=c + (a,), width=1)

    _blurred(cv, draw, (0, y0, W, y1), blur)


def haze(cv, y=1200, colour="#FFF1DA", alpha=30, blur=70):
    """soft glow at the horizon line."""
    c = hx(colour) if isinstance(colour, str) else colour

    def draw(d, w, h):
        d.ellipse([-w * 0.3, h * 0.15, w * 1.3, h * 0.85], fill=c + (alpha,))

    _blurred(cv, draw, (0, y - 300, W, y + 300), blur)


def bank(cv, colour="#20291F", height=300, alpha=250, curve=0.5, seed=31):
    """dark foreground bank along the bottom edge - the strongest depth cue."""
    c = hx(colour) if isinstance(colour, str) else colour
    rnd = random.Random(seed)

    def draw(d, w, h):
        pts = [(0, int(H * cv.R))]
        x = 0
        while x <= W:
            yy = H - height + math.sin(x / W * math.pi * 2 * curve) * height * 0.22 \
                + rnd.uniform(-14, 14)
            pts.append((int(x * cv.R), int(yy * cv.R)))
            x += 80
        pts.append((int(W * cv.R), int(H * cv.R)))
        d.polygon(pts, fill=c + (alpha,))

    _blurred(cv, draw, (0, H - height - 80, W, H), 2.0)


def branch(cv, corner="tl", colour="#1F2A22", alpha=235, size=560, seed=37, leaves_n=8):
    """paper-cut branch with leaves hanging into a corner (foreground framing)."""
    c = hx(colour) if isinstance(colour, str) else colour
    rnd = random.Random(seed)
    flip_x = corner in ("tr", "br")
    flip_y = corner in ("bl", "br")

    def draw(d, w, h):
        ax = 0 if not flip_x else int(size * cv.R)
        ay = 0 if not flip_y else int(size * cv.R)
        bx = int(size * cv.R) if not flip_x else 0
        by = int(size * 0.34 * cv.R) if not flip_y else int(size * 0.66 * cv.R)
        d.line([(ax, ay), ((ax + bx) // 2, (ay + by) // 2 - int(size * 0.1 * cv.R)), (bx, by)],
               fill=c + (alpha,), width=int(13 * cv.R), joint="curve")
        for i in range(leaves_n):
            tt = (i + 0.6) / (leaves_n + 0.4)
            lx = ax + (bx - ax) * tt
            ly = ay + (by - ay) * tt + math.sin(tt * math.pi) * -size * 0.18 * cv.R
            rx = size * rnd.uniform(0.10, 0.17) * cv.R
            ry = rx * rnd.uniform(1.5, 2.1)
            d.ellipse([lx - rx, ly - ry, lx + rx, ly + ry], fill=c + (alpha,))

    _blurred(cv, draw, (0, 0, size, size) if corner in ("tl", "tr") else (0, H - size, size, H), 2.4)


def tufts(cv, colour="#22301F", alpha=240, n=7, seed=41, blur=2.6):
    """a few out-of-focus grass tufts along the bottom edge."""
    c = hx(colour) if isinstance(colour, str) else colour
    rnd = random.Random(seed)

    def draw(d, w, h):
        for i in range(n):
            cx = W * (i + 0.5) / n + rnd.uniform(-60, 60)
            hgt = rnd.uniform(150, 320)
            for k in range(7):
                lean = rnd.uniform(-46, 46)
                d.line([(int(cx * cv.R), int(H * cv.R)),
                        (int((cx + lean) * cv.R), int((H - hgt * rnd.uniform(0.6, 1.0)) * cv.R))],
                       fill=c + (alpha,), width=int(rnd.uniform(9, 18) * cv.R))

    _blurred(cv, draw, (0, H - 380, W, H), blur)


# ---------------------------------------------------------------- atmosphere
def rays(cv, x=820, y=430, n=6, spread=420, length=1500, colour="#FFE9BC",
         alpha=16, seed=21, angle=112):
    """god rays fanning from the light source."""
    c = hx(colour) if isinstance(colour, str) else colour
    rnd = random.Random(seed)

    def draw(d, w, hh):
        for i in range(n):
            a = math.radians(angle + rnd.uniform(-spread / 12, spread / 12))
            wdt = rnd.uniform(26, 74)
            x1 = x + math.cos(a) * length
            y1 = y + math.sin(a) * length
            d.polygon([(int((x - wdt / 2) * cv.R), int(y * cv.R)),
                       (int((x + wdt / 2) * cv.R), int(y * cv.R)),
                       (int((x1 + wdt * 2.2) * cv.R), int(y1 * cv.R)),
                       (int((x1 - wdt * 2.2) * cv.R), int(y1 * cv.R))], fill=c + (alpha,))

    _blurred(cv, draw, (0, 0, W, H), 26)


def motes(cv, n=20, colour="#FFF6DF", alpha=70, seed=23, y0=300, y1=1700):
    """floating dust - sells the depth between layers."""
    c = hx(colour) if isinstance(colour, str) else colour
    rnd = random.Random(seed)

    def draw(d, w, hh):
        for i in range(n):
            x = rnd.uniform(0, W)
            y = rnd.uniform(y0, y1)
            r = rnd.uniform(2.5, 7.0)
            d.ellipse([int((x - r) * cv.R), int((y - r) * cv.R),
                       int((x + r) * cv.R), int((y + r) * cv.R)], fill=c + (alpha,))

    _blurred(cv, draw, (0, y0 - 40, W, y1 + 40), 3.5)


def rain(cv, n=140, colour="#DCE8F2", alpha=90, seed=29, slant=0.22):
    c = hx(colour) if isinstance(colour, str) else colour
    rnd = random.Random(seed)

    def draw(d, w, hh):
        for i in range(n):
            x = rnd.uniform(0, W)
            y = rnd.uniform(0, H)
            ln = rnd.uniform(60, 150)
            d.line([(int(x * cv.R), int(y * cv.R)),
                    (int((x + ln * slant) * cv.R), int((y + ln) * cv.R))],
                   fill=c + (alpha,), width=int(rnd.uniform(2, 4) * cv.R))

    _blurred(cv, draw, (0, 0, W, H), 1.4)


def finish(cv, grain=0.55, vig=0.26):
    """bake film grain + vignette into the plate (clips add their own pass too)."""
    arr = np.asarray(cv.img.convert("RGB")).astype(np.float32)
    h, w, _ = arr.shape
    yy, xx = np.mgrid[0:h, 0:w]
    nx = (xx - w / 2) / (w / 2)
    ny = (yy - h / 2) / (h / 2)
    r = np.sqrt(nx * nx + ny * ny) / math.sqrt(2)
    mask = np.clip(1.0 - vig * (r ** 2.1), 0, 1)[..., None]
    arr = arr * mask
    if grain:
        rnd = np.random.default_rng(4)
        arr = arr + rnd.normal(0, 2.2 * grain, arr.shape)
    cv.img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")





def fg_palm(cv, side="left", x=None, h=900, trunk=(38, 30, 24), leaf=(28, 44, 32),
            alpha=250, seed=5):
    """a dark palm silhouette hugging a frame edge - matches the decor's own palms."""
    import props as P
    xx = x if x is not None else (110 if side == "left" else W - 110)
    P.palm(cv, xx, H + 60, h, trunk=trunk, leaf=leaf, seed=seed)


def fg_grass(cv, colour=None, n=5, seed=9):
    """paper-cut grass tufts along the bottom edge (decor's own tuft shape)."""
    import scenes_ep03 as E3
    c = hx(colour) if isinstance(colour, str) else colour
    for i in range(n):
        x = W * (i + 0.5) / n
        E3.grass(cv, x, H + 30, s=1.6, colour=c, seed=seed + i)


def sun_haze(cv, x=820, y=430, r=520, colour=(255, 238, 200), alpha=46):
    """soft halo around the light source, composited from a scratch layer so it
    never blurs the art already on the plate."""
    import decor_lib as D
    D.glow_local(cv, x, y, r, colour, alpha)


LAYERS = {
    "ridge": ridge, "band": band, "haze": haze,
    "bank": bank, "branch": branch, "tufts": tufts,
    "rays": rays, "motes": motes, "rain": rain,
    "fg_palm": fg_palm, "fg_grass": fg_grass, "sun_haze": sun_haze,
}


def apply(cv, entries):
    for name, kw in entries or []:
        LAYERS[name](cv, **(kw or {}))
