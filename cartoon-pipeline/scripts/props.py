#!/usr/bin/env python3
"""props.py - paper-cutout scenery and objects for the kids episodes."""
import math
import random

from paperart import Layer, hx, mix, shade

CLAY = (186, 112, 72)
CLAY_D = (152, 86, 54)
WOOD = (150, 104, 66)
WOOD_D = (118, 78, 48)
SAND = (226, 190, 142)
NIGHT = (38, 54, 84)


def _ground_shadow(cv, x, y, w, h, colour=(30, 21, 15), strength=1.0):
    """Soft contact shadow on the sand (parent, 2026-12-13): rings fade outward."""
    import os as _os
    if _os.environ.get("NOSHADOW"):
        return
    shl = cv.layer((x - w - 12, y - h - 12, x + w + 12, y + h + 24))
    for k, al in enumerate((14, 20, 26, 32, 38, 44, 52, 62)):
        f = 1.0 - k * 0.075
        shl.ell((x - w * f, y - h * f, x + w * f, y + h * f),
                colour + (min(92, int(al * strength)),))
    cv.paste(shl)


def _shadow(cv, lay, dx=5, dy=10, blur=10, alpha=58):
    cv.paste(lay, shadow=dict(dx=dx, dy=dy, blur=blur, alpha=alpha))


def jar(cv, x, y_base, h, w, colour=CLAY, broken=False, dry=False):
    lay = cv.layer((x - w, y_base - h - 20, x + w, y_base + 10))
    body_h = h * 0.80
    lay.ell((x - w / 2, y_base - body_h, x + w / 2, y_base), colour)
    # neck + lip
    lay.poly([(x - w * 0.17, y_base - body_h * 0.95), (x + w * 0.17, y_base - body_h * 0.95),
              (x + w * 0.13, y_base - h), (x - w * 0.13, y_base - h)], colour)
    lay.rr((x - w * 0.20, y_base - h - h * 0.04, x + w * 0.20, y_base - h + h * 0.05), h * 0.03,
           shade(colour, 0.9))
    # decorative band + highlight
    lay.rr((x - w * 0.44, y_base - body_h * 0.52, x + w * 0.44, y_base - body_h * 0.42), h * 0.02,
           shade(colour, 0.88))
    lay.ell((x - w * 0.34, y_base - body_h * 0.86, x - w * 0.10, y_base - body_h * 0.40),
            shade(colour, 1.22))
    if broken:
        lay.poly([(x - w * 0.5, y_base - body_h * 0.75), (x + w * 0.05, y_base - body_h * 0.6),
                  (x - w * 0.15, y_base - body_h * 0.2)], (0, 0, 0, 0))
    lay.wobble(amp=1.0, seed=int(x) % 811)
    if not dry:
        _ground_shadow(cv, x, y_base, w * 0.72, max(9.0, h * 0.09))
        _shadow(cv, lay)
    return lay


def ball(cv, x, y, r, colour=(198, 76, 58)):
    lay = cv.layer((x - r - 6, y - r - 6, x + r + 6, y + r + 6))
    lay.ell((x - r, y - r, x + r, y + r), colour)
    lay.chord((x - r * 0.95, y - r * 0.95, x + r * 0.95, y + r * 0.95), 300, 60,
              (246, 232, 208))
    lay.ell((x - r * 0.55, y - r * 0.6, x - r * 0.1, y - r * 0.15), (255, 246, 232))
    lay.wobble(amp=0.8, seed=int(x) % 733)
    _ground_shadow(cv, x, y + r * 0.82, r * 1.02, max(7.0, r * 0.26))
    _shadow(cv, lay, dy=6, blur=8)
    return lay


def sun(cv, x, y, r, colour=(246, 197, 106), glow=0.5):
    lay = cv.layer((x - r * 2.4, y - r * 2.4, x + r * 2.4, y + r * 2.4))
    if glow:
        lay.ell((x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2), colour + (int(255 * glow * 0.16),))
        lay.ell((x - r * 1.5, y - r * 1.5, x + r * 1.5, y + r * 1.5), colour + (int(255 * glow * 0.25),))
    lay.ell((x - r, y - r, x + r, y + r), colour)
    lay.ell((x - r * 0.72, y - r * 0.78, x + r * 0.3, y - r * 0.2), mix(colour, (255, 255, 255), 0.35))
    cv.paste(lay)
    return lay


def moon(cv, x, y, r):
    lay = cv.layer((x - r * 2, y - r * 2, x + r * 2, y + r * 2))
    lay.ell((x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9), (232, 236, 224, 26))
    lay.ell((x - r, y - r, x + r, y + r), (246, 242, 222))
    lay.ell((x - r * 0.5, y - r * 0.6, x - r * 0.1, y - r * 0.2), (226, 222, 200))
    lay.ell((x + r * 0.1, y + r * 0.15, x + r * 0.45, y + r * 0.5), (226, 222, 200))
    cv.paste(lay)
    return lay


def hills(cv, box, colour, amp=40, seed=3):
    x0, y0, x1, y1 = box
    rng = random.Random(seed)
    pts = [(x0, y1)]
    n = 7
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = y0 + math.sin(i * 1.7 + seed) * amp + rng.uniform(-6, 6)
        pts.append((x, y))
    pts.append((x1, y1))
    lay = cv.layer((x0 - 10, y0 - amp - 30, x1 + 10, y1 + 10))
    lay.poly(pts, colour)
    lay.wobble(amp=1.2, seed=seed)
    cv.paste(lay)
    return lay


def water(cv, box, colour=(86, 148, 158), light=(178, 214, 208), seed=5):
    x0, y0, x1, y1 = box
    lay = cv.layer((x0 - 10, y0 - 10, x1 + 10, y1 + 10))
    lay.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], colour)
    rng = random.Random(seed)
    y = y0 + (y1 - y0) * 0.22
    while y < y1 - 10:
        n = rng.randint(2, 4)
        for _ in range(n):
            w = rng.uniform(50, 140)
            x = rng.uniform(x0 + 20, x1 - 160)
            lay.capsule((x, y), (x + w, y), rng.uniform(4, 7), light)
        y += rng.uniform(26, 46)
    lay.wobble(amp=1.0, seed=seed)
    cv.paste(lay)
    return lay


def ground(cv, y, colour=SAND, amp=18, seed=9, box=None):
    x0, _, x1, _ = box or (-20, 0, 1100, 0)
    pts = [(x0, 1930)]
    n = 6
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append((x, y + math.sin(i * 2.1 + seed) * amp))
    pts.append((x1, 1930))
    lay = cv.layer((x0 - 10, y - amp - 20, x1 + 10, 1935))
    lay.poly(pts, colour)
    lay.wobble(amp=1.4, seed=seed)
    cv.paste(lay)
    return lay


def palm(cv, x, y_base, h, trunk=(112, 84, 58), leaf=(76, 122, 88), seed=1):
    lay = cv.layer((x - h * 0.95, y_base - h - 40, x + h * 0.95, y_base + 10))
    topx, topy = x + h * 0.08, y_base - h
    pts = [(x + h * 0.09 * (i / 8) ** 2, y_base - h * i / 8) for i in range(9)]
    for i in range(len(pts) - 1):
        lay.capsule(pts[i], pts[i + 1], h * 0.075 * (1 - 0.5 * i / 8), trunk)
    for i in range(1, 8):
        t_ = i / 8
        rx, ry = x + h * 0.09 * t_ ** 2, y_base - h * t_
        lay.capsule((rx - h * 0.036, ry), (rx + h * 0.036, ry), 4, shade(trunk, 0.85))
    for i in range(7):
        a = math.radians(-174 + i * 29)
        L = h * (0.52 if i in (2, 3, 4) else 0.42)
        p0 = (topx, topy)
        p1 = (topx + math.cos(a) * L * 0.55, topy + math.sin(a) * L * 0.55 - L * 0.12)
        p2 = (topx + math.cos(a) * L, topy + math.sin(a) * L * 0.55 + L * 0.26)
        left, right = [], []
        for k in range(7):
            t_ = k / 6
            bx = (1 - t_) ** 2 * p0[0] + 2 * (1 - t_) * t_ * p1[0] + t_ ** 2 * p2[0]
            by = (1 - t_) ** 2 * p0[1] + 2 * (1 - t_) * t_ * p1[1] + t_ ** 2 * p2[1]
            dx = 2 * (1 - t_) * (p1[0] - p0[0]) + 2 * t_ * (p2[0] - p1[0])
            dy = 2 * (1 - t_) * (p1[1] - p0[1]) + 2 * t_ * (p2[1] - p1[1])
            n = math.hypot(dx, dy) or 1
            nx, ny = -dy / n, dx / n
            w = h * 0.058 * (1 - t_) ** 0.7
            left.append((bx + nx * w, by + ny * w))
            right.append((bx - nx * w, by - ny * w))
        lay.poly(left + right[::-1], leaf if i % 2 == 0 else shade(leaf, 0.92))
    lay.ell((topx - h * 0.06, topy - h * 0.05, topx + h * 0.07, topy + h * 0.06), shade(leaf, 0.8))
    for k in range(3):
        cx_ = topx + (k - 1) * h * 0.05
        lay.ell((cx_ - h * 0.022, topy + h * 0.05, cx_ + h * 0.022, topy + h * 0.095), (168, 118, 62))
    lay.wobble(amp=1.0, seed=seed)
    _shadow(cv, lay, dx=8, dy=8, blur=12, alpha=40)
    return lay


def house(cv, x, y_base, w, h, wall=(212, 160, 112), roof=(168, 104, 66), seed=2):
    lay = cv.layer((x - w, y_base - h - 40, x + w, y_base + 10))
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base), 6, wall)
    lay.rr((x - w * 0.56, y_base - h - h * 0.10, x + w * 0.56, y_base - h + h * 0.04), 6, roof)
    # door
    dw, dh = w * 0.22, h * 0.34
    lay.rr((x - dw / 2, y_base - dh, x + dw / 2, y_base), dw / 2, shade(roof, 0.72))
    # window with warm light
    for sx in (-1, 1):
        wx = x + sx * w * 0.30
        lay.rr((wx - w * 0.09, y_base - h * 0.70, wx + w * 0.09, y_base - h * 0.48), 4,
               (248, 214, 138))
        lay.rr((wx - w * 0.11, y_base - h * 0.72, wx + w * 0.11, y_base - h * 0.66), 3, shade(roof, 0.8))
    lay.wobble(amp=1.1, seed=seed)
    _shadow(cv, lay, dx=7, dy=9, blur=12, alpha=45)
    return lay


def window(cv, box, night=False, frame=WOOD_D):
    x0, y0, x1, y1 = box
    lay = cv.layer((x0 - 20, y0 - 20, x1 + 20, y1 + 20))
    lay.rr((x0 - 14, y0 - 14, x1 + 14, y1 + 14), 10, frame)
    glass = (58, 74, 108) if night else (250, 226, 168)
    lay.rr((x0, y0, x1, y1), 4, glass)
    if not night:
        lay.ell(((x0 + x1) / 2 - 60, y1 - 120, (x0 + x1) / 2 + 60, y1), mix(glass, (255, 255, 255), 0.3))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    lay.rr((cx - 5, y0, cx + 5, y1), 3, frame)
    lay.rr((x0, cy - 5, x1, cy + 5), 3, frame)
    lay.rr((x0 - 26, y1 + 8, x1 + 26, y1 + 26), 6, shade(frame, 1.15))
    lay.wobble(amp=0.9, seed=int(x0) % 617)
    _shadow(cv, lay, dx=4, dy=8, blur=10, alpha=50)
    return lay


def shelf(cv, x0, x1, y, colour=WOOD):
    lay = cv.layer((x0 - 30, y - 40, x1 + 30, y + 60))
    lay.rr((x0, y, x1, y + 22), 5, colour)
    for x in (x0 + 40, x1 - 40):
        lay.poly([(x - 12, y + 22), (x + 12, y + 22), (x, y + 52)], shade(colour, 0.85))
    lay.wobble(amp=0.8, seed=int(y) % 577)
    _shadow(cv, lay, dx=4, dy=8, blur=10, alpha=48)
    return lay


def table(cv, x, y_top, w, h, colour=WOOD):
    lay = cv.layer((x - w, y_top - 30, x + w, y_top + h + 20))
    lay.rr((x - w / 2, y_top, x + w / 2, y_top + h * 0.10), 6, shade(colour, 1.1))
    lay.rr((x - w / 2 + 20, y_top + h * 0.10, x + w / 2 - 20, y_top + h * 0.18), 4, shade(colour, 0.85))
    for sx in (-1, 1):
        lx = x + sx * (w / 2 - 40)
        lay.capsule((lx, y_top + h * 0.16), (lx, y_top + h), 20, colour)
    lay.wobble(amp=0.9, seed=int(y_top) % 541)
    _shadow(cv, lay, dx=6, dy=10, blur=14, alpha=55)
    return lay


def bench(cv, x, y_top, w, h, colour=WOOD):
    lay = cv.layer((x - w, y_top - 90, x + w, y_top + h + 20))
    lay.rr((x - w / 2, y_top, x + w / 2, y_top + 22), 6, shade(colour, 1.12))
    lay.rr((x - w / 2, y_top - 78, x + w / 2, y_top - 56), 6, colour)
    for sx in (-1, 1):
        lx = x + sx * (w / 2 - 24)
        lay.capsule((lx, y_top + 18), (lx, y_top + h), 18, colour)
    lay.wobble(amp=0.9, seed=int(x) % 499)
    _shadow(cv, lay, dx=6, dy=10, blur=14, alpha=55)
    return lay


def bed(cv, x, y_base, w, h, frame=WOOD, quilt=(122, 158, 138)):
    lay = cv.layer((x - w, y_base - h - 120, x + w, y_base + 20))
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base), 8, frame)
    lay.rr((x - w / 2 - 8, y_base - h - 70, x - w / 2 + 16, y_base), 6, frame)
    lay.rr((x - w / 2 - 6, y_base - h * 0.62, x + w / 2 + 6, y_base - h * 0.5), 8, (240, 234, 220))
    lay.rr((x - w / 2 + 20, y_base - h * 0.66, x + w / 2 - 30, y_base - h * 0.30), 14, quilt)
    for i in range(4):
        qx = x - w / 2 + 60 + i * (w / 2 - 60) / 2
        lay.ell((qx - 10, y_base - h * 0.52, qx + 10, y_base - h * 0.44), shade(quilt, 1.25))
    lay.rr((x - w / 2 + 30, y_base - h * 0.76, x - w / 2 + 130, y_base - h * 0.62), 16, (250, 246, 236))
    lay.wobble(amp=1.0, seed=int(y_base) % 433)
    _shadow(cv, lay, dx=7, dy=10, blur=14, alpha=55)
    return lay


def lantern(cv, x, y, h, glow=0.55):
    lay = cv.layer((x - h * 1.4, y - 40, x + h * 1.4, y + h * 1.6))
    lay.line([(x, y - 40), (x, y + h * 0.05)], 5, (92, 74, 58))
    lay.poly([(x - h * 0.30, y + h * 0.10), (x + h * 0.30, y + h * 0.10),
              (x + h * 0.42, y + h * 0.95), (x - h * 0.42, y + h * 0.95)], (250, 206, 130))
    lay.rr((x - h * 0.36, y + h * 0.02, x + h * 0.36, y + h * 0.16), 4, (146, 104, 66))
    lay.rr((x - h * 0.44, y + h * 0.88, x + h * 0.44, y + h * 1.02), 4, (146, 104, 66))
    lay.ell((x - h * 0.12, y + h * 0.42, x + h * 0.12, y + h * 0.66), (255, 246, 210))
    cv.paste(lay)
    return lay


def oil(cv, x, y, w, h, colour=(214, 152, 58), seed=11):
    lay = cv.layer((x - w, y - h * 2, x + w, y + h))
    rng = random.Random(seed)
    n = 16
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        r = 1.0 + rng.uniform(-0.18, 0.16)
        pts.append((x + math.cos(a) * w * 0.5 * r, y + math.sin(a) * h * 0.5 * r))
    lay.poly(pts, colour)
    lay.ell((x - w * 0.18, y - h * 0.22, x + w * 0.05, y - h * 0.02),
            mix(colour, (255, 255, 255), 0.35))
    lay.wobble(amp=1.2, seed=seed)
    cv.paste(lay)
    return lay


def shards(cv, x, y, n=4, size=34, colour=CLAY_D, seed=13):
    lay = cv.layer((x - size * 4, y - size * 2, x + size * 4, y + size * 2))
    rng = random.Random(seed)
    for i in range(n):
        sx = x + rng.uniform(-size * 2.6, size * 2.6)
        sy = y + rng.uniform(-size * 0.8, size * 1.0)
        r = size * rng.uniform(0.5, 1.0)
        a0 = rng.uniform(0, 3.14)
        pts = [(sx + math.cos(a0 + k * 2.1) * r * rng.uniform(0.7, 1.3),
                sy + math.sin(a0 + k * 2.1) * r * rng.uniform(0.5, 1.0)) for k in range(3)]
        lay.poly(pts, colour if i % 2 else shade(colour, 1.12))
    lay.wobble(amp=0.8, seed=seed)
    _shadow(cv, lay, dx=3, dy=6, blur=7, alpha=55)
    return lay


def dust(cv, x, y, r, colour=(226, 200, 162), alpha=140, seed=17):
    lay = cv.layer((x - r * 3, y - r * 2, x + r * 3, y + r * 2))
    rng = random.Random(seed)
    for i in range(5):
        rr = r * rng.uniform(0.4, 1.0)
        cx = x + rng.uniform(-r * 1.8, r * 1.8)
        cy = y + rng.uniform(-r * 0.7, r * 0.5)
        lay.ell((cx - rr, cy - rr, cx + rr, cy + rr), colour + (alpha,))
    cv.paste(lay)
    return lay


def speedlines(cv, x, y, n=5, length=120, colour=(250, 244, 230), alpha=170, seed=19):
    lay = cv.layer((x - length * 2, y - length * 2, x + length * 2, y + length * 2))
    rng = random.Random(seed)
    for i in range(n):
        a = rng.uniform(0, 2 * math.pi)
        r0 = rng.uniform(40, 90)
        r1 = r0 + rng.uniform(length * 0.4, length)
        lay.capsule((x + math.cos(a) * r0, y + math.sin(a) * r0),
                    (x + math.cos(a) * r1, y + math.sin(a) * r1),
                    rng.uniform(5, 11), colour + (alpha,))
    cv.paste(lay)
    return lay


def beam(cv, pts, colour=(255, 226, 160), alpha=40):
    lay = cv.layer((min(p[0] for p in pts) - 10, min(p[1] for p in pts) - 10,
                    max(p[0] for p in pts) + 10, max(p[1] for p in pts) + 10))
    lay.poly(pts, colour + (alpha,))
    cv.paste(lay)
    return lay


def curtain(cv, x, y_top, w, h, colour=(176, 96, 82)):
    lay = cv.layer((x - w, y_top - 20, x + w, y_top + h + 20))
    for i in range(4):
        x0 = x - w / 2 + i * w / 4
        lay.poly([(x0, y_top), (x0 + w / 4, y_top),
                  (x0 + w / 4 + 10, y_top + h), (x0 - 10, y_top + h)],
                 colour if i % 2 == 0 else shade(colour, 0.9))
    lay.wobble(amp=1.2, seed=int(x) % 389)
    _shadow(cv, lay, dx=5, dy=8, blur=12, alpha=45)
    return lay


def rug(cv, x, y, w, h, colour=(176, 84, 74), alt=(226, 190, 142)):
    lay = cv.layer((x - w, y - h * 2, x + w, y + h * 2))
    lay.poly([(x - w * 0.5, y - h * 0.5), (x + w * 0.5, y - h * 0.5),
              (x + w * 0.42, y + h * 0.5), (x - w * 0.42, y + h * 0.5)], colour)
    for i in range(3):
        lay.poly([(x - w * 0.44 + i * w * 0.02, y - h * 0.32 + i * h * 0.3),
                  (x + w * 0.44 - i * w * 0.02, y - h * 0.32 + i * h * 0.3),
                  (x + w * 0.42 - i * w * 0.02, y - h * 0.24 + i * h * 0.3),
                  (x - w * 0.42 + i * w * 0.02, y - h * 0.24 + i * h * 0.3)], alt)
    for i in range(-4, 5):
        lay.capsule((x + i * w * 0.1, y + h * 0.48), (x + i * w * 0.1, y + h * 0.62), 5, alt)
    lay.wobble(amp=1.2, seed=int(x) % 271)
    _shadow(cv, lay, dx=4, dy=8, blur=12, alpha=45)
    return lay


def basket(cv, x, y_base, w, h, colour=(184, 132, 78), bread=(226, 178, 108)):
    lay = cv.layer((x - w, y_base - h - 60, x + w, y_base + 10))
    lay.poly([(x - w * 0.42, y_base - h), (x + w * 0.42, y_base - h),
              (x + w * 0.30, y_base), (x - w * 0.30, y_base)], colour)
    for i in range(3):
        lay.rr((x - w * 0.40, y_base - h * 0.78 + i * h * 0.24, x + w * 0.34,
                y_base - h * 0.72 + i * h * 0.24), 3, shade(colour, 0.86))
    lay.rr((x - w * 0.46, y_base - h - 14, x + w * 0.46, y_base - h + 12), 10, shade(colour, 1.1))
    for i in range(3):
        lay.ell((x - w * 0.28 + i * w * 0.18, y_base - h - 40, x - w * 0.02 + i * w * 0.18,
                 y_base - h - 4), bread)
    lay.wobble(amp=1.0, seed=int(x) % 263)
    _shadow(cv, lay, dx=5, dy=9, blur=12, alpha=50)
    return lay


def boat(cv, x, y, w, sail=(246, 240, 220), hull=(120, 78, 52)):
    lay = cv.layer((x - w, y - w, x + w, y + w * 0.6))
    lay.poly([(x - w * 0.5, y), (x + w * 0.5, y), (x + w * 0.34, y + w * 0.20),
              (x - w * 0.34, y + w * 0.20)], hull)
    lay.capsule((x, y), (x, y - w * 0.78), 7, hull)
    lay.poly([(x + 6, y - w * 0.72), (x + w * 0.40, y - w * 0.10), (x + 6, y - w * 0.10)], sail)
    lay.poly([(x - 6, y - w * 0.60), (x - w * 0.26, y - w * 0.10), (x - 6, y - w * 0.10)],
             shade(sail, 0.94))
    lay.wobble(amp=1.0, seed=int(x) % 257)
    _shadow(cv, lay, dx=3, dy=6, blur=8, alpha=40)
    return lay


def birds(cv, pts, s=1.0, colour=(150, 146, 138)):
    """Distant birds: light, soft and varied in size. Dark sharp chevrons read as stray
    marks rather than birds (parent, 2026-12-13)."""
    lay = cv.layer((min(p[0] for p in pts) - 70 * s, min(p[1] for p in pts) - 50 * s,
                    max(p[0] for p in pts) + 70 * s, max(p[1] for p in pts) + 50 * s))
    for i, (x, y) in enumerate(pts):
        k = s * (0.78 + 0.22 * (i % 3))          # varied sizes
        w = 3.0 * k
        lay.arc((x - 22 * k, y - 10 * k, x, y + 12 * k), 200, 340, w, colour)
        lay.arc((x, y - 10 * k, x + 22 * k, y + 12 * k), 200, 340, w, colour)
    a = lay.img.split()[3].point(lambda v: int(v * 0.45))   # ~40% opacity
    lay.img.putalpha(a)
    cv.paste(lay)
    return lay


def reeds(cv, x, y_base, h, colour=(110, 138, 88), seed=23):
    lay = cv.layer((x - h * 0.6, y_base - h - 20, x + h * 0.6, y_base + 10))
    rng = random.Random(seed)
    for i in range(6):
        bx = x + rng.uniform(-h * 0.32, h * 0.32)
        top = y_base - h * rng.uniform(0.55, 1.0)
        lay.line([(bx, y_base), (bx + rng.uniform(-20, 20), (y_base + top) / 2),
                  (bx + rng.uniform(-30, 30), top)], 7, colour)
        _x0, _x1 = sorted((bx - 12 + rng.uniform(-20, 20), bx + 12 + rng.uniform(-20, 20)))
        lay.ell((_x0, top - 26, _x1, top + 4), shade(colour, 0.9))
    lay.wobble(amp=0.9, seed=seed)
    cv.paste(lay)
    return lay


def garlic(cv, x, y_top, h, bulb=(238, 232, 216)):
    lay = cv.layer((x - 90, y_top - 20, x + 90, y_top + h + 30))
    lay.line([(x, y_top), (x, y_top + h)], 5, (128, 106, 78))
    n = 4
    for i in range(n):
        by = y_top + 24 + i * (h - 30) / n
        r = 22 - i * 1.5
        lay.ell((x - r, by - r * 0.9, x + r, by + r * 1.1), bulb)
        lay.capsule((x, by - r * 0.9), (x, by - r * 1.5), 4, (150, 128, 96))
    lay.wobble(amp=0.8, seed=int(x) % 239)
    _shadow(cv, lay, dx=4, dy=7, blur=9, alpha=45)
    return lay


def stool(cv, x, y_base, w, h, colour=(150, 104, 66)):
    lay = cv.layer((x - w, y_base - h - 30, x + w, y_base + 10))
    lay.rr((x - w * 0.5, y_base - h, x + w * 0.5, y_base - h + 20), 7, shade(colour, 1.1))
    for sd in (-1, 1):
        lay.capsule((x + sd * w * 0.34, y_base - h + 14), (x + sd * w * 0.42, y_base), 14, colour)
    lay.wobble(amp=0.9, seed=int(x) % 229)
    _shadow(cv, lay, dx=5, dy=9, blur=12, alpha=50)
    return lay
