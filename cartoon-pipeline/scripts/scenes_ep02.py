#!/usr/bin/env python3
"""scenes_ep02.py - «الجارُ الجائِع» (حكايات القرية ٢) — plates."""
import math

import figures as F
import props as P
import scene_kit as K
from paperart import Canvas, hx, mix, shade

KARIM_DRESS = (206, 214, 226)
KARIM_HAIR = (58, 42, 34)
KARIM_SKIN = (176, 120, 80)


def _dim(cv, alpha=60, colour=(28, 20, 16)):
    lay = cv.layer((-10, -10, 1090, 1930))
    lay.poly([(-10, -10), (1090, -10), (1090, 1930), (-10, 1930)], colour + (alpha,))
    cv.paste(lay)


def wall(cv, x0, x1, y_base, h, night=False):
    w = hx("#D9B183") if not night else hx("#3A4A5E")
    lay = cv.layer((x0 - 40, y_base - h - 60, x1 + 40, y_base + 30))
    lay.rr((x0, y_base - h, x1, y_base), 10, w)
    lay.rr((x0 - 18, y_base - h - 34, x1 + 18, y_base - h + 12), 12,
           hx("#C09468") if not night else hx("#2E3E52"))
    lay.rr((x0, y_base - 46, x1, y_base), 8, shade(w, 0.9))
    for (bx, by, br) in [(x0 + 90, y_base - h + 120, 46), (x1 - 120, y_base - h + 210, 60),
                         (x0 + 60, y_base - 140, 52)]:
        lay.ell((bx - br, by - br * 0.7, bx + br, by + br * 0.7), shade(w, 1.05))
    lay.wobble(amp=1.2, seed=int(x0) % 271)
    cv.paste(lay, shadow=dict(dx=10, dy=12, blur=18, alpha=75))


def bread(cv, x, y, s=1.0, colour=(224, 176, 108)):
    lay = cv.layer((x - 60 * s, y - 40 * s, x + 60 * s, y + 40 * s))
    for (dx, dy, r) in [(0, 0, 30), (-26, 6, 24), (26, 4, 24)]:
        lay.ell((x + dx * s - r * s, y + dy * s - r * 0.7 * s,
                 x + dx * s + r * s, y + dy * s + r * 0.7 * s), colour)
    lay.ell((x - 14 * s, y - 16 * s, x + 6 * s, y - 4 * s), shade(colour, 1.14))
    lay.wobble(amp=1.0, seed=int(x) % 233)
    cv.paste(lay, shadow=dict(dx=3, dy=6, blur=8, alpha=50))


def s01(cv):
    K.village(cv, sun_x=780, sun_y=760, sun_r=100)
    P.dust(cv, 300, 1560, 40, seed=31)
    F.boy(cv, 430, 1540, s=1.66, expr="happy", arm_l=58, arm_r=30)
    P.basket(cv, 610, 1440, 120, 90, hx("#B8844E"), hx("#E2B46C"))


def s02(cv):
    K.village(cv, sun_x=780, sun_y=760, sun_r=100)
    wall(cv, 600, 1060, 1660, 520)
    lay = cv.layer((600, 1400, 1030, 1600))
    lay.ell((660, 1470, 960, 1560), (30, 22, 16, 60))
    cv.paste(lay)
    F.boy(cv, 800, 1520, s=1.30, crouch=1.45, expr="sad", arm_l=18, arm_r=18,
          dress=KARIM_DRESS, hair=KARIM_HAIR, skin=KARIM_SKIN, flip=True)


def s03(cv):
    K.village(cv, sun_x=780, sun_y=760, sun_r=100)
    wall(cv, 690, 1080, 1660, 500)
    F.boy(cv, 800, 1520, s=1.22, crouch=1.45, expr="sad", arm_l=16, arm_r=16,
          dress=KARIM_DRESS, hair=KARIM_HAIR, skin=KARIM_SKIN, flip=True)
    F.boy(cv, 330, 1540, s=1.70, expr="worried", arm_l=74, arm_r=40, flip=False)
    bread(cv, 520, 1330, 1.05)


def s04(cv):
    K.kitchen(cv, jars=3)
    F.granny(cv, 800, 1500, s=1.78, expr="happy", arm_l=20, arm_r=30, flip=True)
    F.boy(cv, 370, 1510, s=1.66, expr="worried", arm_l=104, arm_r=112)


def s05(cv):
    K.kitchen(cv, jars=3)
    F.granny(cv, 800, 1500, s=1.78, expr="happy", arm_l=66, arm_r=76, flip=True)
    F.boy(cv, 380, 1510, s=1.66, expr="happy", arm_l=96, arm_r=100)
    bread(cv, 560, 1290, 0.95)
    P.jar(cv, 610, 1430, 96, 74, hx("#C08A3E"))


def s06(cv):
    K.village(cv, sun_x=700, sun_y=800, sun_r=96)
    F.boy(cv, 320, 1540, s=1.70, expr="happy", arm_l=86, arm_r=52)
    F.boy(cv, 720, 1530, s=1.30, crouch=1.45, expr="grin", arm_l=96, arm_r=70,
          dress=KARIM_DRESS, hair=KARIM_HAIR, skin=KARIM_SKIN, flip=True)
    bread(cv, 520, 1330, 1.0)


def s07(cv):
    K.village(cv, sun_x=760, sun_y=840, sun_r=92)
    P.birds(cv, [(300, 520), (390, 470), (470, 530)], 0.9)
    F.boy(cv, 350, 1560, s=1.42, crouch=1.30, expr="grin", arm_l=44, arm_r=30)
    F.boy(cv, 700, 1560, s=1.42, crouch=1.30, expr="grin", arm_l=30, arm_r=44,
          dress=KARIM_DRESS, hair=KARIM_HAIR, skin=KARIM_SKIN, flip=True)
    bread(cv, 520, 1450, 0.85)


def s08(cv):
    K.village(cv, sun_x=250, sun_y=980, sun_r=110)
    F.granny(cv, 250, 1520, s=1.66, expr="happy", arm_l=22, arm_r=24)
    F.boy(cv, 560, 1540, s=1.42, expr="happy", arm_l=110, arm_r=110)
    F.boy(cv, 800, 1540, s=1.34, expr="happy", arm_l=110, arm_r=110,
          dress=KARIM_DRESS, hair=KARIM_HAIR, skin=KARIM_SKIN, flip=True)


def title_bg(cv):
    K.village(cv, sun_x=300, sun_y=960, sun_r=112)
    bread(cv, 880, 1500, 0.9)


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
    lay = cv.layer((100, 1450, 980, 1900))
    lay.line([(120, 1840), (400, 1720), (700, 1790), (960, 1690)], 13, hx("#6E8B5A"))
    for i in range(11):
        t = i / 10.0
        x = 140 + t * 790
        y = 1830 - math.sin(t * 3.1) * 100
        lay.ell((x - 30, y - 13, x + 30, y + 13), hx("#7FA067"))
        lay.ell((x - 24, y + 8, x + 24, y + 32), hx("#688A54"))
    lay.wobble(amp=1.1, seed=61)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=40))


PLATES = {"title": title_bg, "s01": s01, "s02": s02, "s03": s03, "s04": s04,
          "s05": s05, "s06": s06, "s07": s07, "s08": s08, "moral": moral_bg}
ORDER = ["title", "s01", "s02", "s03", "s04", "s05", "s06", "s07", "s08", "moral"]


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep02/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 21)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.16 if n in ("s06", "s07") else 0.3)
        print("wrote", p)


if __name__ == "__main__":
    main()
