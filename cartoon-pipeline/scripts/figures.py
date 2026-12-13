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
        if sleeve_frac >= 0.99:          # long sleeve to the wrist
            lay.capsule((sx, sy), (ex, ey), w + 8, sleeve)
            fx = ex + (hx_ - ex) * 0.80
            fy = ey + (hy_ - ey) * 0.80
            lay.capsule((ex, ey), (fx, fy), w * 0.88 + 7, sleeve)
            lay.capsule((fx, fy), (fx + (hx_ - fx) * 0.5, fy + (hy_ - fy) * 0.5),
                        w * 0.88 + 10, sleeve)   # cuff
        else:
            mx = sx + (ex - sx) * sleeve_frac
            my = sy + (ey - sy) * sleeve_frac
            lay.capsule((sx, sy), (mx, my), w + 7, sleeve)
    # hand: a palm plus four fingers and a thumb, so it reads as a hand, not a blob
    r = w * 0.72 + 2.0
    lay.ell((hx_ - r * 1.05, hy_ - r * 0.92, hx_ + r * 1.05, hy_ + r * 0.92), skin)
    fan = rad2
    for k in range(3):
        a = fan + math.radians(-13 + k * 13)
        fx = hx_ + math.sin(a) * (r * 1.30) * side
        fy = hy_ + math.cos(a) * (r * 1.30)
        lay.capsule((hx_ + math.sin(a) * r * 0.5 * side, hy_ + math.cos(a) * r * 0.5),
                    (fx, fy), max(2.5, w * 0.26), skin)
    ta = fan + math.radians(62)
    lay.capsule((hx_ - math.sin(ta) * r * 0.25 * side, hy_ + math.cos(ta) * r * 0.25),
                (hx_ - math.sin(ta) * r * 0.95 * side, hy_ + math.cos(ta) * r * 0.95),
                max(2.5, w * 0.24), skin)
    return hx_, hy_


def _eyes(lay, cx, cy, dx, w, h, expr, pupil=9.0, blink=False, look=0.0, skin=None):
    SK = skin or SKIN
    for s in (-1, 1):
        x = cx + s * dx
        if blink:
            lay.arc((x - w * 0.52, cy - h * 0.30, x + w * 0.52, cy + h * 0.34), 200, 340, 5.0, (58, 40, 30))
            continue
        if expr == "happy":
            lay.arc((x - w / 2, cy - h * 0.7, x + w / 2, cy + h * 0.7), 200, 340, 5.5, (58, 40, 30))
            continue
        lay.ell((x - w / 2, cy - h / 2, x + w / 2, cy + h / 2), (252, 249, 243))
        if expr in ("sad", "sorry"):
            # a heavy upper lid closes over the top of the eye (parent, 2026-12-13)
            lay.chord((x - w / 2 - 1, cy - h / 2 - 1, x + w / 2 + 1, cy + h / 2 + 1), 180, 360, SK)
        pr = pupil * (0.74 if expr in ("scared", "shock") else 1.0)
        off = (look * 4.2, 0)
        if expr in ("sad", "sorry"):
            off = (look * 4.2, 2)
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


def _mouth(lay, cx, cy, expr, talk=0.0):
    if talk > 0.06:
        o = min(1.0, talk)
        lay.ell((cx - 13, cy - 6 - 6 * o, cx + 13, cy + 8 + 12 * o), (122, 58, 52))
        lay.ell((cx - 8, cy + 2 + 4 * o, cx + 8, cy + 6 + 10 * o), (216, 124, 114))
        return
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


ANIMATED = False   # set by rig.draw_actor: in the animated path rig.draw_shadow owns the
                   # single soft ground shadow, so the static-plate rings must not also draw


def _ground_shadow(cv, x, y, w, h, colour=(30, 21, 15), strength=1.0):
    import os as _os
    if ANIMATED or _os.environ.get("NOSHADOW"):
        return
    """Soft oval contact shadow centred on the ground line (parent, 2026-12-13):
    rings fade the edge, 25-35% darker than open sand 40px below the contact."""
    shl = cv.layer((x - w - 12, y - h - 12, x + w + 12, y + h + 24))
    # outer rings first: each ellipse REPLACES the pixel, so alpha must grow inward
    for k, al in enumerate((14, 20, 26, 32, 38, 44, 52, 62)):
        f = 1.0 - k * 0.075
        shl.ell((x - w * f, y - h * f, x + w * f, y + h * f),
                colour + (min(92, int(al * strength)),))
    cv.paste(shl)


def boy(cv, x, y, s=1.0, arm_l=12, arm_r=12, expr="happy", flip=False,
        shadow=True, head_tilt=0.0, crouch=0.0, dress=CREAM, vest=VEST,
        hair=None, skin=None, blink=False, look=0.0, talk=0.0, bob=0.0,
        arm_l_bend=None, arm_r_bend=None, sit=0.0):
    """Salim. (x,y) = feet on the ground, s = scale (1.0 -> ~330 tall)."""
    f = -1 if flip else 1
    HAIR_ = hair or HAIR
    SKIN_ = skin or SKIN
    SKIN_D_ = shade(SKIN_, 0.84)
    # sit: hips drop to the ground, knees fold, the galabeya spreads on the floor
    # (parent, 2026-12-13). (x,y) stays the ground line; arms keep their pose.
    by = y + crouch * 52 * s - bob * s + sit * 88 * s
    lay = Layer((x - 168 * s, y - 372 * s, x + 168 * s, y + 32 * s), cv.R, pad=36)
    cx = x + head_tilt * 0.6 * s * f

    # legs + feet
    if sit <= 0.05:
        _ground_shadow(cv, x, y + 12 * s, 68 * s, 30 * s, strength=1.35)
        for sd in (-1, 1):
            hx = x + sd * 24 * s
            lay.capsule((hx, by - 78 * s), (hx + sd * 3 * s, y - 16 * s), 26 * s, SKIN_D_)
            lay.rr((hx - 18 * s, y - 16 * s, hx + 18 * s, y + 4 * s), 7 * s, (120, 84, 58))
            lay.rr((hx - 18 * s, y - 2 * s, hx + 18 * s, y + 4 * s), 6 * s, (98, 68, 48))

    if sit > 0.05:
        # seated (parent, 2026-12-13): the skirt spreads on the sand, the knees come
        # forward toward the camera as two mounds, the shins are short, and the two
        # shoes are separate with a gap - one merged oval read as a single foot.
        hem_w = 78 * s
        _ground_shadow(cv, x, y + 14 * s, 142 * s, 34 * s)
        # the skirt spreads behind the knees and reaches the sand
        lay.poly([(x - 46 * s, by - 200 * s), (x + 46 * s, by - 200 * s),
                  (x + hem_w, y - 10 * s), (x - hem_w, y - 10 * s)], dress)
        lay.rr((x - hem_w, y - 26 * s, x + hem_w, y + 1 * s), 10 * s, shade(dress, 0.90))
        # knees in front of the cloth: two mounds, each with its own shadow
        for sd in (-1, 1):
            kx = x + sd * 30 * s
            lay.ell((kx - 32 * s, y - 60 * s, kx + 32 * s, y - 6 * s), shade(dress, 0.93))
            # a knee is round and leans a little outward, not a flat-topped plate
            lay.ell((kx - 30 * s, y - 76 * s, kx + 30 * s, y - 14 * s), shade(dress, 1.07))
            lay.ell((kx + sd * 5 * s - 23 * s, y - 92 * s,
                     kx + sd * 5 * s + 23 * s, y - 44 * s), shade(dress, 1.07))
        # shins, then two separate shoes with a gap between them
        for sd in (-1, 1):
            kx = x + sd * 30 * s
            lay.capsule((kx, y - 32 * s), (kx + sd * 3 * s, y - 4 * s), 13 * s, SKIN_D_)
            lay.rr((kx - 18 * s, y - 12 * s, kx + 18 * s, y + 12 * s), 8 * s, (120, 84, 58))
            lay.rr((kx - 18 * s, y + 1 * s, kx + 18 * s, y + 12 * s), 6 * s, (98, 68, 48))
    else:
        lay.poly([(x - 46 * s, by - 200 * s), (x + 46 * s, by - 200 * s),
                  (x + 66 * s, by - 66 * s), (x - 66 * s, by - 66 * s)], dress)
        lay.ell((x - 68 * s, by - 96 * s, x + 68 * s, by - 56 * s), dress)
        lay.ell((x - 64 * s, by - 84 * s, x + 64 * s, by - 58 * s), shade(dress, 0.86))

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
    _al = 84 * s * (1.0 - 0.22 * sit)
    _arm(lay, x - 44 * f * s, by - 190 * s, pl[0] if arm_l_bend is None else pl[0],
         -f, _al, 24 * s, SKIN_, dress, bend=pl[1] if arm_l_bend is None else arm_l_bend)
    _arm(lay, x + 44 * f * s, by - 190 * s, pr[0], f, _al, 24 * s, SKIN_, dress,
         bend=pr[1] if arm_r_bend is None else arm_r_bend)

    # hair back + head
    hy = by - 250 * s + head_tilt * 0.4 * s
    # solid cap first so no background shows through between the tufts
    lay.ell((cx - 57 * s, hy - 63 * s, cx + 57 * s, hy + 22 * s), HAIR_)
    for i in range(8):
        a = math.radians(-192 + i * 27)
        hxp = cx + math.cos(a) * 45 * s
        hyp = hy + math.sin(a) * 45 * s - 4 * s
        r = (30 - abs(i - 3.5) * 2.2) * s
        lay.ell((hxp - r, hyp - r, hxp + r, hyp + r), HAIR_)
    lay.ell((cx - 60 * s, hy - 60 * s, cx + 60 * s, hy + 60 * s), SKIN_)
    # no ears: the one under the hair is hidden and the other reads as a blotch
    # (parent, 2026-12-13) - symmetric faces, no stray marks
    for (fx, fy, r) in [(-30, -44, 20), (-6, -53, 22), (20, -49, 20), (39, -34, 16)]:
        lay.ell((cx + fx * s - r * s, hy + fy * s - r * s,
                 cx + fx * s + r * s, hy + fy * s + r * s), HAIR_)

    # face
    ew, eh = (26 * s, 30 * s) if expr in ("shock", "scared") else (22 * s, 25 * s)
    _eyes(lay, cx, hy + 8 * s, 23 * s, ew, eh, expr,
          pupil=(6.0 if expr in ("shock", "scared") else 9.0) * s, blink=blink, look=look, skin=SKIN_)
    _brows(lay, cx, hy - 23 * s, 23 * s, expr, colour=HAIR_)
    _mouth(lay, cx, hy + 34 * s, expr, talk=talk)
    for sd in (-1, 1):
        lay.ell((cx + sd * 41 * s - 13 * s, hy + 25 * s, cx + sd * 41 * s + 13 * s, hy + 37 * s),
                (214, 148, 118))
    if expr in ("sorry", "sad"):
        # the tear starts right under the lower lid of the left eye
        lay.ell((cx - 28 * s, hy + 17 * s, cx - 18 * s, hy + 31 * s), (156, 208, 232))
        lay.poly([(cx - 26 * s, hy + 27 * s), (cx - 20 * s, hy + 27 * s),
                  (cx - 23 * s, hy + 38 * s)], (156, 208, 232))

    lay.wobble(amp=1.3, seed=int(abs(x)) % 999)
    cv.paste(lay, shadow=dict(dx=8, dy=14, blur=16, alpha=95) if shadow else None)
    return lay


def granny(cv, x, y, s=1.0, arm_l=16, arm_r=16, expr="happy", flip=False,
           shadow=True, dress=NAVY, head_tilt=0.0, arm_top=True,
           blink=False, look=0.0, talk=0.0, bob=0.0, hair=None, skin=None,
           age="elder", sit=0.0):
    """Woman. (x,y) = feet on the ground, s = 1.0 -> ~330 tall.
    age: "elder" (default, grandmother), "mother", "girl". Only the grandmother
    carries the age lines - a mother drawn with granny's face reads as a
    grandmother (parent rule, 2026-12-13)."""
    f = -1 if flip else 1
    y0 = y
    y = y - bob * s + sit * 88 * s
    lay = Layer((x - 150 * s, y0 - 370 * s, x + 150 * s, y0 + 24 * s), cv.R, pad=30)

    if sit <= 0.05:
        _ground_shadow(cv, x, y0 + 12 * s, 96 * s, 30 * s, strength=1.2)
    # dress
    if sit > 0.05:
        # seated: the dress spreads on the ground, two separate feet in front
        # the shadow reaches past the dress on both sides so it reads on the sand
        _ground_shadow(cv, x, y0 + 14 * s, 148 * s, 34 * s)
        lay.poly([(x - 44 * s, y - 205 * s), (x + 44 * s, y - 205 * s),
                  (x + 86 * s, y0 - 34 * s), (x - 86 * s, y0 - 34 * s)], dress)
        # the hem pools on the ground in a curve, like the boy's robe
        lay.ell((x - 96 * s, y0 - 54 * s, x + 96 * s, y0 - 8 * s), dress)
        lay.ell((x - 88 * s, y0 - 40 * s, x + 88 * s, y0 - 4 * s), shade(dress, 0.88))
        lay.poly([(x - 22 * s, y - 198 * s), (x + 22 * s, y - 198 * s),
                  (x + 40 * s, y0 - 60 * s), (x - 40 * s, y0 - 60 * s)], shade(dress, 1.14))
        # brown legs join the dress to the shoes - no sand gap under the hem
        for sd in (-1, 1):
            kx = x + sd * 26 * s
            lay.capsule((kx, y0 - 44 * s), (kx, y0 - 12 * s), 13 * s, (170, 114, 74))
            lay.rr((kx - 18 * s, y0 - 18 * s, kx + 18 * s, y0 + 6 * s), 8 * s, (110, 84, 62))
            lay.rr((kx - 18 * s, y0 - 2 * s, kx + 18 * s, y0 + 6 * s), 6 * s, (92, 68, 50))
    else:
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
    # face (a girl's chin is narrower than a grandmother's)
    fw = 44 if age == "girl" else 50
    lay.ell((x - fw * s, hy - 54 * s, x + fw * s, hy + (50 if age == "girl" else 56) * s), SKIN)
    # scarf band across the forehead, kept high so the face stays open at any zoom
    lay.ell((x - 70 * s, hy - 96 * s, x + 70 * s, hy - 34 * s), SCARF)
    lay.rr((x - 70 * s, hy - 46 * s, x + 70 * s, hy - 32 * s), 7 * s, shade(SCARF, 0.94))
    for i in range(-3, 4):
        lay.ell((x + i * 19 * s - 3 * s, hy - 41 * s, x + i * 19 * s + 3 * s, hy - 35 * s),
                (198, 132, 86))

    EYEW = {"elder": 20.0, "mother": 23.0, "girl": 26.0}.get(age, 20.0)
    _eyes(lay, x, hy + 8 * s, EYEW * s, EYEW * s, 19 * s, expr,
          pupil=(7.0 if age == "elder" else 9.0) * s, blink=blink, look=look)
    _brows(lay, x, hy - 6 * s, 20 * s, "calm", colour=(104, 84, 70),
           w=4.5 if age == "elder" else 3.4)
    _mouth(lay, x, hy + 34 * s, "happy" if expr in ("happy", "grin") else expr, talk=talk)
    if age == "elder":
        for sd in (-1, 1):
            lay.arc((x + sd * 33 * s - 15 * s, hy + 18 * s, x + sd * 33 * s + 15 * s, hy + 42 * s),
                    200, 340, 3, (150, 100, 72))
        lay.ell((x - 9 * s, hy + 21 * s, x + 9 * s, hy + 25 * s), (206, 150, 120))
    else:
        # soft cheek blush instead of age lines
        for sd in (-1, 1):
            lay.ell((x + sd * 26 * s - 12 * s, hy + 20 * s, x + sd * 26 * s + 12 * s, hy + 34 * s),
                    (222, 148, 132))

    if arm_top:
        seed = x * 0.37 + y * 0.61 + s * 11.0
        pl = _pose(arm_l, arm_r, -1, seed)
        pr = _pose(arm_r, arm_l, +1, seed)
        _gl = 80 * s * (1.0 - 0.22 * sit)
        _arm(lay, x - 50 * f * s, y - 196 * s, pl[0], -f, _gl, 22 * s, SKIN, shade(dress, 1.05), bend=pl[1])
        _arm(lay, x + 50 * f * s, y - 196 * s, pr[0], f, _gl, 22 * s, SKIN, shade(dress, 1.05), bend=pr[1])

    lay.wobble(amp=1.3, seed=int(abs(x)) % 977 + 5)
    cv.paste(lay, shadow=dict(dx=8, dy=14, blur=16, alpha=95) if shadow else None)
    return lay


MAN_ROBE = (58, 74, 100)
MAN_VEST = (36, 46, 64)
MAN_CAP = (96, 70, 48)
MAN_BEARD = (188, 184, 174)


def man(cv, x, y, s=1.0, arm_l=14, arm_r=14, expr="happy", flip=False,
        shadow=True, robe=MAN_ROBE, vest=MAN_VEST, cap=MAN_CAP, beard=MAN_BEARD,
        head_tilt=0.0, blink=False, look=0.0, talk=0.0, bob=0.0, skin=None,
        age="elder", head=None, beard_len="long", scarf=None):
    """head: None|"cap"|"turban"|"sailor"|"hair". A character must be told apart by
    SILHOUETTE, not colour (parent rule, 2026-12-13): the headgear and the beard
    length carry the identity, the palette only supports it."""
    """A man: straight galabeya, shoulders wider than the waist, long sleeves to the
    wrist, a dark cap or a banded turban, and (for the elder) one continuous beard."""
    f = -1 if flip else 1
    y = y - bob * s
    SKIN_ = skin or SKIN
    SKIN_D_ = shade(SKIN_, 0.84)
    lay = Layer((x - 160 * s, y - 400 * s, x + 160 * s, y + 24 * s), cv.R, pad=34)

    # legs / sandals
    for sd in (-1, 1):
        hx = x + sd * 24 * s
        lay.capsule((hx, y - 92 * s), (hx + sd * 3 * s, y - 14 * s), 25 * s, SKIN_D_)
        # the same rounded-rect shoe the boy wears (parent, 2026-12-13)
        lay.rr((hx - 19 * s, y - 16 * s, hx + 19 * s, y + 5 * s), 7 * s, (78, 50, 33))
        lay.rr((hx - 19 * s, y - 2 * s, hx + 19 * s, y + 5 * s), 6 * s, (62, 40, 26))

    # galabeya: a rectangle from the shoulder down, shoulders wider than the waist
    hem = y - (34 if age != "young" else 100) * s
    SH, WA, HM = 54, 43, 48          # shoulder / waist / hem half-widths
    lay.poly([(x - SH * s, y - 224 * s), (x + SH * s, y - 224 * s),
              (x + HM * s, hem), (x - HM * s, hem)], robe)
    lay.poly([(x - WA * s, y - 150 * s), (x + WA * s, y - 150 * s),
              (x + HM * s, hem), (x - HM * s, hem)], shade(robe, 1.03))
    lay.rr((x - HM * s, hem - 16 * s, x + HM * s, hem + 2 * s), 7 * s, shade(robe, 0.86))
    # small dark V collar, never a big pale one
    lay.poly([(x - 17 * s, y - 226 * s), (x + 17 * s, y - 226 * s),
              (x, y - 188 * s)], shade(robe, 0.52))
    lay.poly([(x - 17 * s, y - 226 * s), (x + 17 * s, y - 226 * s),
              (x + 15 * s, y - 218 * s), (x - 15 * s, y - 218 * s)], shade(robe, 0.62))
    _plk = min(y - 60 * s, hem - 4 * s)
    lay.rr((x - 2 * s, y - 190 * s, x + 2 * s, _plk), 2 * s, shade(robe, 0.72))
    if age != "young":
        for sd in (-1, 1):
            lay.poly([(x + sd * 26 * s, y - 224 * s), (x + sd * SH * s, y - 220 * s),
                      (x + sd * (SH - 4) * s, y - 92 * s), (x + sd * 24 * s, y - 96 * s)], vest)
    else:
        for sd in (-1, 1):
            lay.poly([(x + sd * 4 * s, y - 224 * s), (x + sd * 22 * s, y - 214 * s),
                      (x + sd * 12 * s, y - 186 * s), (x + sd * 2 * s, y - 196 * s)],
                     shade(robe, 0.82))

    # arms: long sleeves to the wrist, then the hand
    seed = x * 0.37 + y * 0.61 + s * 13.0
    pl = _pose(arm_l, arm_r, -1, seed)
    pr = _pose(arm_r, arm_l, +1, seed)
    slv = shade(robe, 0.94)
    _arm(lay, x - SH * f * s + 2 * s, y - 210 * s, pl[0], -f, 88 * s, 24 * s, SKIN_, slv,
         sleeve_frac=0.99, bend=pl[1])
    _arm(lay, x + SH * f * s - 2 * s, y - 210 * s, pr[0], f, 88 * s, 24 * s, SKIN_, slv,
         sleeve_frac=0.99, bend=pr[1])

    hy = y - 268 * s + head_tilt * 0.4 * s
    # neck (a little wider than the woman's) + head
    lay.rr((x - 19 * s, hy + 30 * s, x + 19 * s, y - 200 * s), 9 * s, SKIN_D_)
    lay.ell((x - 52 * s, hy - 54 * s, x + 52 * s, hy + 56 * s), SKIN_)

    head = head or ("cap" if age == "mid" else "hair")
    if head == "turban":
        # a wrapped turban must READ as wrapped (parent, 2026-12-13): crossing
        # bands, a folded front edge and a tail down the back, not a striped cap.
        lay.ell((x - 64 * s, hy - 100 * s, x + 64 * s, hy - 2 * s), (246, 243, 234))
        lay.poly([(x - 66 * s, hy - 40 * s), (x - 58 * s, hy - 66 * s),
                  (x + 60 * s, hy - 88 * s), (x + 64 * s, hy - 68 * s)],
                 (228, 222, 208))
        lay.poly([(x - 58 * s, hy - 84 * s), (x - 52 * s, hy - 92 * s),
                  (x + 62 * s, hy - 52 * s), (x + 60 * s, hy - 44 * s)],
                 (214, 208, 193))
        lay.poly([(x - 44 * s, hy - 98 * s), (x - 40 * s, hy - 106 * s),
                  (x + 18 * s, hy - 92 * s), (x + 16 * s, hy - 86 * s)],
                 (222, 216, 202))
        lay.rr((x - 58 * s, hy - 38 * s, x + 56 * s, hy - 18 * s), 9 * s, (233, 228, 215))
        lay.poly([(x - 40 * s, hy - 34 * s), (x - 8 * s, hy - 34 * s),
                  (x - 20 * s, hy - 12 * s), (x - 46 * s, hy - 16 * s)],
                 (206, 199, 184))
        lay.poly([(x + 46 * s, hy - 44 * s), (x + 66 * s, hy - 28 * s),
                  (x + 58 * s, hy + 16 * s), (x + 42 * s, hy + 10 * s)],
                 (238, 233, 221))
    elif head == "sailor":
        # sailor's flat cap: white crown with a dark band and a short peak
        lay.ell((x - 56 * s, hy - 84 * s, x + 56 * s, hy - 18 * s), (240, 238, 230))
        lay.rr((x - 58 * s, hy - 34 * s, x + 58 * s, hy - 18 * s), 8 * s, (44, 56, 78))
        lay.ell((x - 62 * s, hy - 22 * s, x + 62 * s, hy - 10 * s), (32, 42, 60))
    elif head == "cap":
        # grey hair plus a dark cap over it (the shopkeeper)
        lay.ell((x - 55 * s, hy - 58 * s, x + 55 * s, hy + 34 * s), shade(beard, 0.93))
        lay.ell((x - 50 * s, hy - 38 * s, x + 50 * s, hy + 56 * s), SKIN_)
        lay.ell((x - 44 * s, hy - 92 * s, x + 44 * s, hy - 30 * s), cap)
        lay.rr((x - 48 * s, hy - 44 * s, x + 48 * s, hy - 28 * s), 8 * s, shade(cap, 0.84))
    elif age == "elder":
        # short grey hair hugging the skull, no hat at all
        lay.ell((x - 55 * s, hy - 58 * s, x + 55 * s, hy + 34 * s), shade(beard, 0.93))
        lay.ell((x - 50 * s, hy - 38 * s, x + 50 * s, hy + 56 * s), SKIN_)
        lay.ell((x - 13 * s, hy - 46 * s, x + 13 * s, hy - 30 * s), shade(beard, 0.93))  # peak
    elif age == "mid":
        # small dark cap with a flat brim
        lay.ell((x - 40 * s, hy - 78 * s, x + 40 * s, hy - 20 * s), cap)
        lay.rr((x - 44 * s, hy - 34 * s, x + 44 * s, hy - 18 * s), 8 * s, shade(cap, 0.86))
    else:
        for i in range(7):
            a = math.radians(-196 + i * 26)
            hxp = x + math.cos(a) * 42 * s
            hyp = hy + math.sin(a) * 42 * s - 8 * s
            r = (24 - abs(i - 3) * 1.6) * s
            lay.ell((hxp - r, hyp - r, hxp + r, hyp + r), (44, 33, 27))

    if scarf:
        lay.rr((x - 30 * s, y - 214 * s, x + 30 * s, y - 186 * s), 12 * s, scarf)
        lay.poly([(x - 22 * s, y - 196 * s), (x - 6 * s, y - 196 * s),
                  (x - 4 * s, y - 150 * s), (x - 18 * s, y - 152 * s)], shade(scarf, 0.86))

    # beard: one continuous mass from ear to ear along the jaw (elder only)
    if age == "elder" and beard_len == "short":
        lay.poly([(x - 34 * s, hy + 16 * s), (x, hy + 24 * s), (x + 34 * s, hy + 16 * s),
                  (x + 36 * s, hy + 34 * s), (x + 18 * s, hy + 44 * s), (x, hy + 47 * s),
                  (x - 18 * s, hy + 44 * s), (x - 36 * s, hy + 34 * s)], beard)
    elif age == "elder":
        # one continuous grey beard hugging the jaw, ear to ear, mouth on the beard
        lay.poly([(x - 36 * s, hy + 18 * s), (x - 20 * s, hy + 25 * s), (x, hy + 27 * s),
                  (x + 20 * s, hy + 25 * s), (x + 36 * s, hy + 18 * s), (x + 40 * s, hy + 42 * s),
                  (x + 24 * s, hy + 56 * s), (x, hy + 62 * s), (x - 24 * s, hy + 56 * s),
                  (x - 40 * s, hy + 42 * s)], beard)

    # face
    _eyes(lay, x, hy + 4 * s, 21 * s, 20 * s, 21 * s, expr, pupil=8.0 * s, blink=blink, look=look, skin=SKIN_)
    _brows(lay, x, hy - 14 * s, 21 * s, "calm",
           colour=(96, 92, 86) if age == "elder" else (60, 48, 38), w=7)
    if age == "elder":
        for sd in (-1, 1):   # moustache: two lobes just above the lip
            lay.ell((x + sd * 8 * s - 9 * s, hy + 23 * s, x + sd * 8 * s + 9 * s, hy + 33 * s),
                    shade(beard, 0.84))
    _mouth(lay, x, hy + 40 * s, expr, talk=talk)

    lay.wobble(amp=1.2, seed=int(abs(x)) % 971 + 11)
    _ground_shadow(cv, x, y + 12 * s, 68 * s, 30 * s, strength=1.35)
    cv.paste(lay, shadow=dict(dx=8, dy=14, blur=16, alpha=95) if shadow else None)
    return lay
