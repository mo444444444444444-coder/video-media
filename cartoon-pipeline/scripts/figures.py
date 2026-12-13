#!/usr/bin/env python3
"""figures.py - parametric paper-cutout characters: Salim (boy) and Grandmother."""
import math

from paperart import Layer, mix, shade

SKIN = (198, 141, 98)
SKIN_D = (170, 114, 74)
HAIR = (44, 33, 27)
CREAM = (244, 234, 216)
VEST = (122, 82, 54)
NAVY = (52, 74, 96)
SCARF = (241, 231, 214)


POSES = {
    "down":  (8.0, 10.0),    # hanging at the side
    "rest":  (20.0, 26.0),   # relaxed, hand near hip
    "open":  (46.0, 16.0),   # arm out, palm open
    "point": (72.0, -30.0),  # upper arm out, forearm forward (pointing)
    "hold":  (34.0, -52.0),  # forearm across the body (holding something)
    "lift":  (64.0, 52.0),   # elbow bent, hand up (waving / lifting)
}
# when a scene asks both arms up, give a natural asymmetric pair instead of a T-pose
_AUTO = [("down", "point"), ("rest", "lift"), ("down", "open"),
         ("hold", "point"), ("rest", "open"), ("down", "lift")]


def _pose(ang, other, side, seed=0):
    """Resolve one arm to (upper-arm angle, elbow bend)."""
    a = float(ang)
    if a >= 78:
        if float(other) >= 78:
            pair = _AUTO[int(abs(seed * 3 + 1)) % len(_AUTO)]
            return POSES[pair[0] if side < 0 else pair[1]]
        return POSES["lift"] if side > 0 else POSES["down"]
    if a >= 42:
        return (a * 0.72, 20.0)
    return (a, 12.0)


def _arm(lay, sx, sy, ang, side, L, w, skin, sleeve=None, sleeve_frac=0.6,
         bend=None):
    up, bd = (float(ang), float(bend)) if bend is not None else (float(ang), 12.0)
    rad = math.radians(up)
    ex = sx + side * L * 0.58 * math.sin(rad)
    ey = sy + L * 0.58 * math.cos(rad)
    rad2 = math.radians(up + bd)
    hx_ = ex + side * L * 0.46 * math.sin(rad2)
    hy_ = ey + L * 0.46 * math.cos(rad2)
    lay.capsule((sx, sy), (ex, ey), w, skin)
    lay.capsule((ex, ey), (hx_, hy_), w * 0.88, skin)
    lay.ell((ex - w / 2, ey - w / 2, ex + w / 2, ey + w / 2), skin)
    if sleeve:
        mx = sx + (ex - sx) * sleeve_frac
        my = sy + (ey - sy) * sleeve_frac
        lay.capsule((sx, sy), (mx, my), w + 7, sleeve)
    r = w / 2 + 1.5
    lay.ell((hx_ - r, hy_ - r, hx_ + r, hy_ + r), skin)
    return hx_, hy_


def _eyes(lay, cx, cy, dx, w, h, expr, pupil=9.0):
    for s in (-1, 1):
        x = cx + s * dx
        if expr == "happy":
            lay.arc((x - w / 2, cy - h * 0.7, x + w / 2, cy + h * 0.7), 200, 340, 5.5, (58, 40, 30))
            continue
        lay.ell((x - w / 2, cy - h / 2, x + w / 2, cy + h / 2), (252, 249, 243))
        pr = pupil
        off = (0, 0)
        if expr in ("sad", "sorry"):
            off = (0, 2)
        lay.ell((x - pr + off[0], cy - pr + off[1], x + pr + off[0], cy + pr + off[1]), (48, 34, 26))
        lay.ell((x - pr * 0.7 + off[0], cy - pr * 0.75 + off[1],
                 x - pr * 0.2 + off[0], cy - pr * 0.25 + off[1]), (255, 255, 255))


def _brows(lay, cx, cy, dx, expr, colour=HAIR, w=5.5):
    for s in (-1, 1):
        x = cx + s * dx
        if expr in ("sad", "sorry"):
            lay.capsule((x - 11, cy - 2), (x + 11, cy + 6), w, colour)
        elif expr in ("shock", "scared"):
            lay.arc((x - 13, cy - 14, x + 13, cy + 8), 200, 340, w, colour)
        elif expr == "worried":
            lay.capsule((x - 11, cy + 5), (x + 11, cy - 5), w, colour)
        else:
            lay.capsule((x - 11, cy), (x + 11, cy - 2), w, colour)


def _mouth(lay, cx, cy, expr):
    if expr == "happy":
        lay.arc((cx - 17, cy - 14, cx + 17, cy + 12), 15, 165, 6, (122, 58, 48))
    elif expr == "grin":
        lay.chord((cx - 19, cy - 16, cx + 19, cy + 16), 0, 180, (128, 58, 52))
        lay.chord((cx - 12, cy + 1, cx + 12, cy + 13), 0, 180, (216, 124, 114))
    elif expr in ("shock", "scared"):
        lay.ell((cx - 9, cy - 10, cx + 9, cy + 12), (122, 58, 52))
    elif expr in ("sad", "sorry"):
        lay.arc((cx - 15, cy + 2, cx + 15, cy + 22), 190, 350, 6, (120, 58, 48))
    elif expr == "worried":
        lay.line([(cx - 12, cy + 5), (cx, cy + 9), (cx + 12, cy + 5)], 5, (120, 58, 48))
    else:
        lay.capsule((cx - 10, cy), (cx + 10, cy), 5, (120, 58, 48))


def boy(cv, x, y, s=1.0, arm_l=12, arm_r=12, expr="happy", flip=False, sit=None,
        shadow=True, head_tilt=0.0, crouch=0.0, dress=CREAM, vest=VEST,
        hair=None, skin=None):
    """Salim. (x,y) = feet on the ground, s = scale (1.0 -> ~330 tall)."""
    f = -1 if flip else 1
    HAIR_ = hair or HAIR
    SKIN_ = skin or SKIN
    SKIN_D_ = shade(SKIN_, 0.84)
    by = y + crouch * 52 * s          # hips/body drop when crouching
    lay = Layer((x - 140 * s, y - 360 * s, x + 140 * s, y + 20 * s), cv.R, pad=30)
    cx = x + head_tilt * 0.6 * s * f

    # legs + feet
    for sd in (-1, 1):
        hx = x + sd * 24 * s
        lay.capsule((hx, by - 78 * s), (hx + sd * 3 * s, y - 16 * s), 26 * s, SKIN_D_)
        lay.ell((hx - 20 * s, y - 18 * s, hx + 22 * s, y + 4 * s), (120, 84, 58))

    # galabeya
    lay.poly([(x - 46 * s, by - 200 * s), (x + 46 * s, by - 200 * s),
              (x + 66 * s, by - 66 * s), (x - 66 * s, by - 66 * s)], dress)
    lay.rr((x - 66 * s, by - 90 * s, x + 66 * s, by - 62 * s), 13 * s, dress)
    lay.rr((x - 66 * s, by - 78 * s, x + 66 * s, by - 62 * s), 8 * s, shade(dress, 0.91))
    # collar + vest panels
    lay.ell((cx - 20 * s, by - 206 * s, cx + 20 * s, by - 186 * s), shade(dress, 0.88))
    for sd in (-1, 1):
        lay.poly([(x + sd * 21 * s, by - 198 * s), (x + sd * 49 * s, by - 196 * s),
                  (x + sd * 53 * s, by - 118 * s), (x + sd * 18 * s, by - 122 * s)], vest)
    lay.rr((cx - 13 * s, by - 216 * s, cx + 13 * s, by - 190 * s), 8 * s, SKIN_D_)

    # arms
    seed = x * 0.37 + y * 0.61 + s * 11.0
    pl = _pose(arm_l, arm_r, -1, seed)
    pr = _pose(arm_r, arm_l, +1, seed)
    _arm(lay, x - 44 * f * s, by - 190 * s, pl[0], -f, 84 * s, 24 * s, SKIN_, dress, bend=pl[1])
    _arm(lay, x + 44 * f * s, by - 190 * s, pr[0], f, 84 * s, 24 * s, SKIN_, dress, bend=pr[1])

    # hair back + head
    hy = by - 250 * s + head_tilt * 0.4 * s
    for i in range(8):
        a = math.radians(-192 + i * 27)
        hxp = cx + math.cos(a) * 45 * s
        hyp = hy + math.sin(a) * 45 * s - 4 * s
        r = (30 - abs(i - 3.5) * 2.2) * s
        lay.ell((hxp - r, hyp - r, hxp + r, hyp + r), HAIR_)
    lay.ell((cx - 60 * s, hy - 60 * s, cx + 60 * s, hy + 60 * s), SKIN_)
    for sd in (-1, 1):
        lay.ell((cx + sd * 56 * s - 11 * s, hy - 6 * s, cx + sd * 56 * s + 11 * s, hy + 16 * s), SKIN_D_)
    for (fx, fy, r) in [(-30, -44, 20), (-6, -53, 22), (20, -49, 20), (39, -34, 16)]:
        lay.ell((cx + fx * s - r * s, hy + fy * s - r * s,
                 cx + fx * s + r * s, hy + fy * s + r * s), HAIR_)

    # face
    ew, eh = (26 * s, 30 * s) if expr in ("shock", "scared") else (22 * s, 25 * s)
    _eyes(lay, cx, hy + 8 * s, 23 * s, ew, eh, expr,
          pupil=(6.0 if expr in ("shock", "scared") else 9.0) * s)
    _brows(lay, cx, hy - 23 * s, 23 * s, expr, colour=HAIR_)
    _mouth(lay, cx, hy + 34 * s, expr)
    for sd in (-1, 1):
        lay.ell((cx + sd * 41 * s - 13 * s, hy + 25 * s, cx + sd * 41 * s + 13 * s, hy + 37 * s),
                (214, 148, 118))
    if expr in ("sorry", "sad"):
        lay.ell((cx - 15 * s, hy + 20 * s, cx - 4 * s, hy + 34 * s), (156, 208, 232))

    lay.wobble(amp=1.3, seed=int(abs(x)) % 999)
    cv.paste(lay, shadow=dict(dx=8, dy=14, blur=16, alpha=95) if shadow else None)
    return lay


def granny(cv, x, y, s=1.0, arm_l=16, arm_r=16, expr="happy", flip=False, sit=None,
           shadow=True, dress=NAVY, head_tilt=0.0, arm_top=True):
    """Grandmother. (x,y) = feet on the ground, s = 1.0 -> ~330 tall."""
    f = -1 if flip else 1
    lay = Layer((x - 150 * s, y - 370 * s, x + 150 * s, y + 20 * s), cv.R, pad=30)

    # dress
    lay.poly([(x - 44 * s, y - 205 * s), (x + 44 * s, y - 205 * s),
              (x + 88 * s, y - 40 * s), (x - 88 * s, y - 40 * s)], dress)
    lay.rr((x - 88 * s, y - 60 * s, x + 88 * s, y - 38 * s), 11 * s, shade(dress, 0.88))
    lay.poly([(x - 22 * s, y - 198 * s), (x + 22 * s, y - 198 * s),
              (x + 36 * s, y - 58 * s), (x - 36 * s, y - 58 * s)], shade(dress, 1.14))
    lay.rr((x - 58 * s, y - 216 * s, x + 58 * s, y - 174 * s), 20 * s, shade(dress, 1.05))

    hy = y - 258 * s + head_tilt * 0.4 * s
    # headscarf: back mass + shoulders drape
    lay.ell((x - 76 * s, hy - 76 * s, x + 76 * s, hy + 64 * s), SCARF)
    lay.poly([(x - 76 * s, hy + 4 * s), (x + 76 * s, hy + 4 * s),
              (x + 60 * s, y - 184 * s), (x - 60 * s, y - 184 * s)], SCARF)
    lay.ell((x - 60 * s, y - 200 * s, x + 60 * s, y - 170 * s), shade(SCARF, 0.95))
    # face
    lay.ell((x - 50 * s, hy - 54 * s, x + 50 * s, hy + 56 * s), SKIN)
    # scarf band across the forehead
    lay.ell((x - 70 * s, hy - 88 * s, x + 70 * s, hy - 18 * s), SCARF)
    lay.rr((x - 70 * s, hy - 30 * s, x + 70 * s, hy - 16 * s), 7 * s, shade(SCARF, 0.94))
    for i in range(-3, 4):
        lay.ell((x + i * 19 * s - 3 * s, hy - 25 * s, x + i * 19 * s + 3 * s, hy - 19 * s),
                (198, 132, 86))

    _eyes(lay, x, hy + 8 * s, 20 * s, 20 * s, 19 * s, expr, pupil=8.0 * s)
    _brows(lay, x, hy - 6 * s, 20 * s, "calm", colour=(104, 84, 70), w=4.5)
    _mouth(lay, x, hy + 34 * s, "happy" if expr in ("happy", "grin") else expr)
    for sd in (-1, 1):
        lay.arc((x + sd * 33 * s - 15 * s, hy + 18 * s, x + sd * 33 * s + 15 * s, hy + 42 * s),
                200, 340, 3, (150, 100, 72))
    lay.ell((x - 9 * s, hy + 21 * s, x + 9 * s, hy + 25 * s), (206, 150, 120))

    if arm_top:
        seed = x * 0.37 + y * 0.61 + s * 11.0
        pl = _pose(arm_l, arm_r, -1, seed)
        pr = _pose(arm_r, arm_l, +1, seed)
        _arm(lay, x - 50 * f * s, y - 196 * s, pl[0], -f, 80 * s, 22 * s, SKIN, shade(dress, 1.05), bend=pl[1])
        _arm(lay, x + 50 * f * s, y - 196 * s, pr[0], f, 80 * s, 22 * s, SKIN, shade(dress, 1.05), bend=pr[1])

    lay.wobble(amp=1.3, seed=int(abs(x)) % 977 + 5)
    cv.paste(lay, shadow=dict(dx=8, dy=14, blur=16, alpha=95) if shadow else None)
    return lay
