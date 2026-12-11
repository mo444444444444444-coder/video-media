#!/usr/bin/env python3
"""scenes_ep03.py - «الشَّجَرَةُ العَطشانَة» (حكايات القرية ٣) — plates.

New set for this episode: a walled courtyard beside granny's house, with a tree
that grows across the episode (stage 0 dry sapling -> 3 full tree with fruit).
"""
import math

from PIL import Image, ImageDraw, ImageFilter

import figures as F
import props as P
import scene_kit as K
from paperart import Canvas, hx, mix, shade

TRUNK = hx("#8A6242")
TRUNK_D = hx("#6D4B32")
LEAF = hx("#6E9A5C")
LEAF_L = hx("#8CB46C")
LEAF_D = hx("#547B49")
FRUIT = hx("#D2663C")
SAND = hx("#E3C08C")
SAND_D = hx("#CFA772")
SKY = [(0.0, hx("#8CBFB6")), (0.38, hx("#F0CB93")), (0.60, hx("#FBE3B4")), (1.0, hx("#F5D49C"))]
SKY_N = [(0.0, hx("#1B2A4A")), (0.5, hx("#2C4470")), (1.0, hx("#3B5378"))]


def _dim(cv, alpha=55, colour=(30, 20, 14)):
    lay = cv.layer((-10, -10, 1090, 1930))
    lay.poly([(-10, -10), (1090, -10), (1090, 1930), (-10, 1930)], colour + (alpha,))
    cv.paste(lay)


def tree(cv, x, y_base, stage=0, h=430, flip=False, seed=3):
    """Paper-cutout tree. stage 0 = dry sapling, 1 = few leaves, 2 = leafy, 3 = big + fruit."""
    f = -1 if flip else 1
    top_y = y_base - h
    lay = cv.layer((x - 420, top_y - 420, x + 420, y_base + 30))
    w0 = (16 if stage < 2 else 24) * (1.0 if stage < 3 else 1.5)
    w1 = w0 * 0.62
    trunk_top = top_y + (h * 0.30 if stage < 2 else h * 0.26)
    lay.poly([(x - w0, y_base), (x + w0, y_base), (x + w1, trunk_top), (x - w1, trunk_top)], TRUNK)
    lay.poly([(x + w0 * 0.15, y_base), (x + w0, y_base), (x + w1, trunk_top), (x + w1 * 0.1, trunk_top)],
             TRUNK_D)
    # roots
    for sd in (-1, 1):
        lay.capsule((x + sd * w0 * 0.5, y_base - 6), (x + sd * (w0 + 26), y_base + 2), 9, TRUNK)

    # branches
    n_br = 3 if stage < 2 else 4
    for i in range(n_br):
        t = (i + 1) / (n_br + 0.6)
        sy = trunk_top + t * h * 0.16
        ang = (-1) ** i * (26 + i * 9)
        L = h * (0.16 + 0.05 * i) * (1.0 if stage < 2 else 1.35)
        ex = x + f * math.sin(math.radians(ang)) * L
        ey = sy - math.cos(math.radians(ang)) * L
        lay.capsule((x, sy), (ex, ey), (7 if stage < 2 else 10), TRUNK)
        if stage == 0:      # bare twigs
            for k in (-1, 1):
                lay.capsule((ex, ey), (ex + k * 34, ey - 46), 4, TRUNK_D)

    # crown
    if stage >= 1:
        cx, cy = x + f * 6, top_y + h * (0.30 if stage > 1 else 0.34)
        if stage == 1:
            blobs = [(0, 0, 26), (-46, 22, 20), (40, 26, 18)]
        elif stage == 2:
            blobs = [(0, 0, 74), (-78, 30, 58), (76, 26, 60), (-30, -52, 56), (44, -46, 52)]
        else:
            blobs = [(0, -10, 128), (-140, 34, 96), (138, 30, 100), (-70, -86, 92),
                     (74, -92, 88), (-176, -30, 70), (176, -26, 72), (0, 78, 96)]
        for (dx, dy, r) in blobs:
            lay.ell((cx + dx * f - r, cy + dy - r * 0.86, cx + dx * f + r, cy + dy + r * 0.86), LEAF_D)
        for (dx, dy, r) in blobs:
            lay.ell((cx + dx * f - r * 0.94, cy + dy - r * 0.96, cx + dx * f + r * 0.9,
                     cy + dy + r * 0.62), LEAF)
        for (dx, dy, r) in blobs[:4]:
            lay.ell((cx + dx * f - r * 0.55, cy + dy - r * 0.8, cx + dx * f + r * 0.3,
                     cy + dy - r * 0.1), LEAF_L)
        if stage >= 3:
            for (dx, dy) in [(-96, 40), (-20, 62), (66, 34), (120, -18), (-140, -16), (24, -30)]:
                r = 15
                lay.ell((cx + dx * f - r, cy + dy - r, cx + dx * f + r, cy + dy + r), FRUIT)
                lay.ell((cx + dx * f - r * 0.4, cy + dy - r * 0.7, cx + dx * f, cy + dy - r * 0.1),
                        shade(FRUIT, 1.22))
    lay.wobble(amp=1.1, seed=seed)
    cv.paste(lay, shadow=dict(dx=9, dy=12, blur=18, alpha=80))
    if stage >= 3:      # shade pool
        sh = cv.layer((x - 330, y_base - 70, x + 330, y_base + 60))
        sh.ell((x - 300, y_base - 40, x + 300, y_base + 44), (120, 96, 62, 70))
        cv.paste(sh)


def leaf_glow(cv, x, y, r=60):
    """soft warm halo around a point, blurred locally (never the whole canvas)."""
    R = cv.R
    d = int(r * 5 * R)
    im = Image.new("RGBA", (d, d), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for k in range(9, 0, -1):
        rr = d / 2 * k / 9
        dr.ellipse([d / 2 - rr, d / 2 - rr, d / 2 + rr, d / 2 + rr], fill=(255, 246, 198, 30))
    im = im.filter(ImageFilter.GaussianBlur(d * 0.05))
    base = cv.img.convert("RGBA")
    base.alpha_composite(im, (int(x * R - d / 2), int(y * R - d / 2)))
    cv.img = base.convert(cv.img.mode)


def grass(cv, x, y_base, s=1.0, colour=None, seed=5):
    c = colour or hx("#7C9A5E")
    lay = cv.layer((x - 60 * s, y_base - 90 * s, x + 60 * s, y_base + 10))
    for i, (dx, hgt, ang) in enumerate([(-26, 52, -18), (-10, 74, -6), (6, 62, 8), (22, 46, 20)]):
        lay.capsule((x + dx * s, y_base), (x + (dx + math.sin(math.radians(ang)) * hgt * 0.5) * s,
                                          y_base - hgt * s), 7 * s, shade(c, 0.92 + 0.05 * i))
    lay.wobble(amp=0.8, seed=seed)
    cv.paste(lay)


def laundry(cv, x0, x1, y, night=False):
    rope = hx("#B08B62") if not night else hx("#5A4A56")
    lay = cv.layer((x0 - 20, y - 30, x1 + 20, y + 190))
    lay.line([(x0, y), (x0 + (x1 - x0) * 0.5, y + 16), (x1, y + 4)], 6, rope)
    for i, (cx, w, h, col) in enumerate([(0.24, 92, 120, "#C0654F"), (0.52, 78, 104, "#7C93AE"),
                                        (0.78, 84, 116, "#D8C8A2")]):
        px = x0 + (x1 - x0) * cx
        py = y + 10 + abs(cx - 0.5) * -8
        lay.poly([(px - w / 2, py), (px + w / 2, py), (px + w / 2 - 6, py + h),
                  (px - w / 2 + 6, py + h)], hx(col) if not night else shade(hx(col), 0.5))
        lay.rr((px - w / 2, py - 5, px + w / 2, py + 5), 3, shade(hx(col), 0.86))
    lay.wobble(amp=1.0, seed=97)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=42))


def jug(cv, x, y, s=1.0, tilt=0.0, pour=False, dir=1):
    """Water jar in Salim's hands; pour=True adds the falling stream + splash."""
    lay = cv.layer((x - 90 * s, y - 110 * s, x + 90 * s, y + 40 * s))
    lay.ell((x - 44 * s, y - 76 * s, x + 44 * s, y + 18 * s), hx("#BE7A50"))
    lay.ell((x - 30 * s, y - 96 * s, x + 30 * s, y - 58 * s), hx("#A96843"))
    lay.rr((x - 34 * s, y - 104 * s, x + 34 * s, y - 88 * s), 7 * s, hx("#8E5535"))
    lay.ell((x - 22 * s, y - 74 * s, x - 4 * s, y - 34 * s), hx("#D08F62"))
    lay.wobble(amp=1.0, seed=int(x) % 199)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=50))
    if pour:
        d = dir
        lay = cv.layer((x - 200, y - 60, x + 200, y + 320))
        lay.poly([(x + d * -4 * s, y - 96 * s), (x + d * 34 * s, y - 92 * s),
                  (x + d * 92 * s, y + 118 * s), (x + d * 40 * s, y + 126 * s)], (120, 184, 192, 240))
        lay.poly([(x + d * 4 * s, y - 94 * s), (x + d * 20 * s, y - 92 * s),
                  (x + d * 74 * s, y + 120 * s), (x + d * 52 * s, y + 122 * s)], (214, 238, 234, 225))
        _xa, _xb = sorted((x + d * 8 * s, x + d * 118 * s))
        lay.ell((_xa, y + 112 * s, _xb, y + 152 * s), (150, 198, 200, 150))
        cv.paste(lay)
        for (dx, dy, r) in [(96, 108, 12), (118, 126, 8), (76, 92, 7), (128, 100, 6)]:
            dx *= d
            lay = cv.layer((x + dx - r, y + dy - r, x + dx + r, y + dy + r))
            lay.ell((x + dx - r, y + dy - r, x + dx + r, y + dy + r), (226, 242, 238, 215))
            cv.paste(lay)


def fence(cv, x0, x1, y_base, h=210, colour=None):
    c = colour or hx("#C9A472")
    lay = cv.layer((x0 - 30, y_base - h - 40, x1 + 30, y_base + 20))
    n = max(4, int((x1 - x0) / 46))
    for i in range(n + 1):
        x = x0 + i * (x1 - x0) / n
        lay.rr((x - 7, y_base - h - (10 if i % 2 else 0), x + 7, y_base), 6, c)
    for yy in (y_base - h * 0.72, y_base - h * 0.30):
        lay.rr((x0 - 6, yy - 7, x1 + 6, yy + 7), 6, shade(c, 0.9))
    lay.wobble(amp=1.0, seed=int(x0) % 173)
    cv.paste(lay, shadow=dict(dx=6, dy=9, blur=12, alpha=60))


def pots(cv, x, y_base, n=2, s=1.0):
    for i in range(n):
        P.jar(cv, x + i * 92 * s, y_base, 108 * s, 78 * s,
              hx("#BE7A50") if i % 2 == 0 else hx("#A96843"))


def courtyard(cv, night=False, sun_x=800, sun_y=470, sun_r=92, stage=0,
              tree_x=300, tree_h=430, house=True, fence_on=True, hot=False, seed=5):
    cv.fill_grad(SKY_N if night else SKY)
    if night:
        P.moon(cv, sun_x, sun_y, sun_r * 0.8)
        for (x, y, r) in [(120, 380, 2.6), (330, 300, 2.2), (560, 430, 2.4), (900, 340, 2.6)]:
            lay = cv.layer((x - 6, y - 6, x + 6, y + 6))
            lay.ell((x - r, y - r, x + r, y + r), (255, 250, 226))
            cv.paste(lay)
    else:
        K._glow(cv, sun_x, sun_y, sun_r * 1.8, (255, 214, 150), 95, 95)
        P.sun(cv, sun_x, sun_y, sun_r, (248, 198, 112), glow=0.95)
        for (x, y, w) in [(190, 330, 200), (620, 250, 240)]:
            lay = cv.layer((x - w, y - 60, x + w, y + 60))
            for k in range(3):
                lay.ell((x - w + k * w * 0.5, y - 26 + (k % 2) * 12,
                         x - w * 0.2 + k * w * 0.5, y + 26 + (k % 2) * 12), (255, 249, 236, 118))
            cv.paste(lay)
        P.birds(cv, [(520, 300), (600, 258), (676, 312)], 0.85)

    # far hills + palms behind the wall
    P.hills(cv, (-30, 1050, 1110, 1200), hx("#BCC394") if not night else hx("#2B3F55"), amp=18, seed=4)
    P.hills(cv, (-30, 1110, 1110, 1215), hx("#A6B181") if not night else hx("#24344A"), amp=12, seed=7)
    P.palm(cv, 60, 1240, 300, hx("#6E5136"), hx("#4E7C58"), seed=4)
    P.palm(cv, 1010, 1250, 260, hx("#6E5136"), hx("#56875F"), seed=6)

    # ground: courtyard sand
    P.ground(cv, 1180, SAND, amp=12, seed=11)
    P.ground(cv, 1420, SAND_D, amp=10, seed=13)
    lay = cv.layer((-20, 1170, 1100, 1210))
    lay.rr((-20, 1174, 1100, 1198), 8, shade(SAND, 0.94))
    cv.paste(lay)

    if house:
        P.house(cv, 830, 1250, 380, 300, hx("#DDB183"), hx("#B57C50"), seed=2)
        P.window(cv, (742, 1050, 858, 1160), night=night)
    if fence_on:
        fence(cv, 380, 700, 1210, 200, hx("#C9A472"))
    pots(cv, 700, 1230, 2, 0.8)
    if house:
        laundry(cv, 668, 1002, 1108, night)
    for (gx, gs) in [(430, 1.0), (520, 0.75), (940, 0.85), (180, 0.8), (1010, 0.7)]:
        grass(cv, gx, 1215, gs, seed=int(gx) % 97)

    tree(cv, tree_x, 1230, stage=stage, h=tree_h, seed=seed)
    if hot:
        for (x, y, r) in [(560, 900, 46), (660, 1000, 30), (480, 1060, 26)]:
            P.dust(cv, x, y, r, (240, 216, 178), 90, seed=int(x) % 91)
    return dict(ground=1420)


# ---------------------------------------------------------------- scenes
def s01(cv):
    courtyard(cv, stage=0, tree_x=290, tree_h=330, hot=True)
    P.dust(cv, 760, 1470, 44, seed=37)
    F.boy(cv, 700, 1500, s=1.62, expr="worried", arm_l=56, arm_r=34)


def s02(cv):
    courtyard(cv, stage=0, tree_x=290, tree_h=330, hot=True, sun_y=430)
    F.boy(cv, 470, 1490, s=1.50, crouch=0.95, expr="happy", arm_l=94, arm_r=86, flip=True)
    jug(cv, 410, 1368, 0.95, pour=True, dir=-1)


def s03(cv):
    courtyard(cv, stage=0, tree_x=290, tree_h=330, hot=True)
    F.boy(cv, 640, 1500, s=1.52, crouch=0.55, expr="sad", arm_l=16, arm_r=18, head_tilt=-6)
    P.dust(cv, 560, 1500, 40, seed=41)


def s04(cv):
    courtyard(cv, stage=0, tree_x=280, tree_h=330)
    F.boy(cv, 560, 1500, s=1.50, expr="worried", arm_l=96, arm_r=104)
    F.granny(cv, 860, 1490, s=1.66, expr="happy", arm_l=64, arm_r=74, flip=True)


def s05(cv):
    courtyard(cv, stage=1, tree_x=290, tree_h=360, sun_x=170, sun_y=380, sun_r=74)
    P.moon(cv, 930, 360, 52)
    F.boy(cv, 510, 1495, s=1.46, crouch=0.85, expr="happy", arm_l=96, arm_r=88, flip=True)
    jug(cv, 450, 1380, 0.92, pour=True, dir=-1)


def s06(cv):
    courtyard(cv, stage=1, tree_x=290, tree_h=380)
    leaf_glow(cv, 336, 1000, 34)
    F.boy(cv, 630, 1495, s=1.50, expr="grin", arm_l=104, arm_r=112)


def s07(cv):
    courtyard(cv, stage=3, tree_x=300, tree_h=650, sun_x=900, sun_y=420)
    P.birds(cv, [(240, 620), (330, 570), (420, 630)], 0.8)
    F.boy(cv, 760, 1500, s=1.46, expr="grin", arm_l=108, arm_r=114)
    F.granny(cv, 950, 1495, s=1.52, expr="happy", arm_l=26, arm_r=30, flip=True)


def s08(cv):
    courtyard(cv, stage=3, tree_x=280, tree_h=660, sun_x=170, sun_y=390, sun_r=78)
    F.granny(cv, 700, 1500, s=1.56, expr="happy", arm_l=22, arm_r=26)
    F.boy(cv, 910, 1505, s=1.40, expr="happy", arm_l=110, arm_r=110)


def title_bg(cv):
    courtyard(cv, stage=2, tree_x=330, tree_h=470, sun_x=820, sun_y=440)
    jug(cv, 880, 1470, 1.0)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#FBF3E2")), (0.6, hx("#F7EAD2")), (1.0, hx("#EFDBBB"))])
    K._blobs(cv, [(180, 300, 240, "#F6E3C4"), (900, 420, 260, "#F3DDBC"),
                  (520, 1600, 340, "#EED4AE"), (1000, 1400, 200, "#F2DFC0")], blur=70)
    K._glow(cv, 540, 950, 520, (255, 238, 205), 90, 110)
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#C99A5E") + (150,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#C99A5E"))
    cv.paste(lay)
    P.lantern(cv, 132, 150, 175, glow=0.5)
    P.lantern(cv, 948, 150, 175, glow=0.5)
    tree(cv, 290, 1840, stage=3, h=520, seed=8)
    for (gx, gs) in [(120, 1.1), (420, 0.9), (860, 1.0), (980, 0.8)]:
        grass(cv, gx, 1856, gs, seed=int(gx) % 89)
    lay = cv.layer((60, 1800, 1040, 1900))
    lay.line([(80, 1866), (300, 1846), (620, 1860), (1010, 1842)], 12, hx("#6E8B5A"))
    lay.wobble(amp=1.0, seed=65)
    cv.paste(lay)


PLATES = {"title": title_bg, "s01": s01, "s02": s02, "s03": s03, "s04": s04,
          "s05": s05, "s06": s06, "s07": s07, "s08": s08, "moral": moral_bg}
ORDER = ["title", "s01", "s02", "s03", "s04", "s05", "s06", "s07", "s08", "moral"]


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep03/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 21)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.16 if n in ("s07", "s08") else 0.3)
        print("wrote", p)


if __name__ == "__main__":
    main()
