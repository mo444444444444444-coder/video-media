#!/usr/bin/env python3
"""paperart.py - paper-cutout cartoon art engine (flat layered shapes, soft shadows, paper grain).

All coordinates are in a 1080x1920 design space; the canvas renders at R x that.
Every element is drawn on its own RGBA layer with a hand-cut wobbly edge and a
soft drop shadow, then composited - which is what gives the layered-paper look.
"""
import math
import random

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

DESIGN_W, DESIGN_H = 1080, 1920


# ------------------------------------------------------------------ colour
def hx(s):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def mix(c1, c2, t):
    return tuple(int(round(a + (b - a) * t)) for a, b in zip(c1, c2))


def shade(c, f):
    """f<1 darker, f>1 lighter"""
    if f <= 1:
        return mix(c, (0, 0, 0), 1 - f)
    return mix(c, (255, 255, 255), f - 1)


# ------------------------------------------------------------------ noise
def _smooth_noise(size, cell, seed=0):
    rng = np.random.default_rng(seed)
    w, h = size
    sw, sh = max(2, int(w / cell)), max(2, int(h / cell))
    small = rng.random((sh, sw)).astype(np.float32)
    img = Image.fromarray((small * 255).astype(np.uint8), "L")
    img = img.resize((w, h), Image.BICUBIC)
    a = np.asarray(img).astype(np.float32) / 255.0
    return a * 2 - 1  # -1..1


def wobble_alpha(img, amp=2.0, seed=0):
    """Give a flat shape a hand-cut paper edge."""
    r, g, b, a = img.split()
    n = _smooth_noise(img.size, cell=max(6, int(img.size[0] / 40)), seed=seed)
    arr = np.asarray(a).astype(np.float32) + n * amp * 42
    arr = np.clip(arr, 0, 255)
    a2 = Image.fromarray(arr.astype(np.uint8), "L").point(lambda v: 255 if v > 128 else 0)
    a2 = a2.filter(ImageFilter.GaussianBlur(0.6)).point(lambda v: 255 if v > 100 else 0)
    out = Image.merge("RGBA", (r, g, b, a2))
    return out


def paper_texture(img, strength=0.055, seed=7):
    """Multiply a fine paper grain + soft blotches over the whole frame."""
    w, h = img.size
    fine = _smooth_noise((w, h), cell=2.2, seed=seed)
    blot = _smooth_noise((w, h), cell=max(40, w // 14), seed=seed + 3)
    arr = np.asarray(img).astype(np.float32)
    f = 1.0 + fine * strength + blot * strength * 0.85
    arr = arr * f[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def bottom_scrim(img, start=0.58, amount=0.42):
    """Smooth dark ramp over the lower part of the frame so burned-in captions read."""
    w, h = img.size
    yy = np.linspace(0, 1, h).astype(np.float32)
    k = np.clip((yy - start) / (1 - start), 0, 1) ** 1.6
    m = (1.0 - amount * k)[:, None, None]
    arr = np.asarray(img).astype(np.float32) * m
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def vignette(img, amount=0.35, power=2.2):
    w, h = img.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w / 2, h / 2
    r = np.sqrt(((xx - cx) / cx) ** 2 + ((yy - cy) / cy) ** 2) / math.sqrt(2)
    m = 1.0 - amount * np.clip(r, 0, 1) ** power
    arr = np.asarray(img).astype(np.float32) * m[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def vgrad(size, stops):
    """Vertical gradient. stops = [(t, colour), ...] t in 0..1"""
    w, h = size
    arr = np.zeros((h, w, 3), dtype=np.float32)
    stops = sorted(stops, key=lambda s: s[0])
    ys = np.linspace(0, 1, h)
    for i in range(len(stops) - 1):
        t0, c0 = stops[i]
        t1, c1 = stops[i + 1]
        m = (ys >= t0) & (ys <= t1)
        if not m.any():
            continue
        local = (ys[m] - t0) / max(t1 - t0, 1e-6)
        for ch in range(3):
            arr[m, :, ch] = c0[ch] + (c1[ch] - c0[ch]) * local[:, None]
    arr[ys < stops[0][0]] = stops[0][1]
    arr[ys > stops[-1][0]] = stops[-1][1]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


# ------------------------------------------------------------------ layer
class Layer:
    """An RGBA element drawn in local coords (0,0) = box top-left."""

    def __init__(self, box, R=2.0, pad=0):
        self.box = box
        self.R = R
        x0, y0, x1, y1 = box
        self.ox, self.oy = x0 - pad, y0 - pad
        self.w = int(round((x1 - x0 + 2 * pad) * R))
        self.h = int(round((y1 - y0 + 2 * pad) * R))
        self.img = Image.new("RGBA", (max(self.w, 2), max(self.h, 2)), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)

    def _p(self, x, y):
        return ((x - self.ox) * self.R, (y - self.oy) * self.R)

    def _b(self, box):
        x0, y0, x1, y1 = box
        a = self._p(x0, y0)
        b = self._p(x1, y1)
        return (a[0], a[1], b[0], b[1])

    def rr(self, box, r, fill):
        self.d.rounded_rectangle(self._b(box), radius=r * self.R, fill=fill)

    def ell(self, box, fill):
        self.d.ellipse(self._b(box), fill=fill)

    def poly(self, pts, fill):
        self.d.polygon([self._p(x, y) for x, y in pts], fill=fill)

    def line(self, pts, width, fill, joint="curve"):
        self.d.line([self._p(x, y) for x, y in pts], fill=fill,
                    width=max(1, int(round(width * self.R))), joint=joint)

    def capsule(self, p1, p2, w, fill):
        self.line([p1, p2], w, fill)
        r = w / 2
        for (x, y) in (p1, p2):
            self.ell((x - r, y - r, x + r, y + r), fill)

    def arc(self, box, start, end, width, fill):
        b = self._b(box)
        self.d.arc(b, start, end, fill=fill, width=max(1, int(round(width * self.R))))

    def chord(self, box, start, end, fill):
        self.d.chord(self._b(box), start, end, fill=fill)

    def paste_img(self, im, xy):
        x, y = self._p(*xy)
        self.img.alpha_composite(im, (int(x), int(y)))

    def wobble(self, amp=1.6, seed=0):
        self.img = wobble_alpha(self.img, amp=amp, seed=seed)
        self.d = ImageDraw.Draw(self.img)
        return self


class Canvas:
    def __init__(self, R=2.0, bg=(246, 239, 226), seed=0):
        self.R = R
        self.w = int(DESIGN_W * R)
        self.h = int(DESIGN_H * R)
        self.img = Image.new("RGB", (self.w, self.h), bg)
        self.seed = seed
        self._n = 0

    # -- background helpers ------------------------------------------------
    def fill_grad(self, stops, box=None):
        g = vgrad((self.w, self.h), stops)
        if box is None:
            self.img = g
            return
        x0, y0, x1, y1 = [int(v * self.R) for v in box]
        self.img.paste(g.crop((x0, y0, x1, y1)), (x0, y0))

    def layer(self, box, pad=0):
        return Layer(box, self.R, pad=pad)

    def paste(self, lay, shadow=None):
        """shadow = dict(dx, dy, blur, alpha, colour)"""
        if shadow:
            s = shadow
            a = lay.img.split()[3]
            sh = Image.new("RGBA", lay.img.size, (0, 0, 0, 0))
            col = s.get("colour", (42, 30, 23))
            sh.paste(Image.new("RGBA", lay.img.size, col + (s.get("alpha", 70),)), (0, 0))
            sh.putalpha(a.point(lambda v: int(v * s.get("alpha", 70) / 255)))
            sh = sh.filter(ImageFilter.GaussianBlur(s.get("blur", 14) * self.R))
            x = int(lay.ox * self.R + s.get("dx", 0) * self.R)
            y = int(lay.oy * self.R + s.get("dy", 10) * self.R)
            self._comp(sh, (x, y))
        self._comp(lay.img, (int(lay.ox * self.R), int(lay.oy * self.R)))

    def paste_rotated(self, lay, angle, pivot, shadow=None):
        """Composite a layer rotated by `angle` degrees around a design-space pivot."""
        c = ((pivot[0] - lay.ox) * self.R, (pivot[1] - lay.oy) * self.R)
        img = lay.img.rotate(angle, resample=Image.BICUBIC, center=c)
        if shadow:
            s = shadow
            a = img.split()[3]
            sh = Image.new("RGBA", img.size, s.get("colour", (42, 30, 23)) + (255,))
            sh.putalpha(a.point(lambda v: int(v * s.get("alpha", 70) / 255)))
            sh = sh.filter(ImageFilter.GaussianBlur(s.get("blur", 12) * self.R))
            self._comp(sh, (int(lay.ox * self.R + s.get("dx", 0) * self.R),
                            int(lay.oy * self.R + s.get("dy", 8) * self.R)))
        self._comp(img, (int(lay.ox * self.R), int(lay.oy * self.R)))

    def _comp(self, im, xy):
        base = self.img.convert("RGBA")
        base.alpha_composite(im, xy)
        self.img = base.convert("RGB")

    def finish(self, grain=1.0, vig=0.32, scrim=0.40):
        img = paper_texture(self.img, strength=0.05 * grain, seed=self.seed + 11)
        img = bottom_scrim(img, amount=scrim)
        img = vignette(img, amount=vig)
        self.img = img
        return img

    def save(self, path, grain=1.0, vig=0.32, scrim=0.40):
        img = self.finish(grain=grain, vig=vig, scrim=scrim)
        img.save(path, quality=95)
        return path
