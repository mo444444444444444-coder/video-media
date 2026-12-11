#!/usr/bin/env python3
"""scenes_ep06.py - «الوَقتُ لا يَعود» (حكايات القرية ٦) — 27 plates.

Act 1 (1-9)   الفناء صبح العيد      E3.courtyard
Act 2 (10-18) الشاطئ + الغد         K.village (bank)
Act 3 (19-27) النيل والمركب          K.village + sail boat
"""
import math

import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
import scenes_ep05 as E5
from paperart import Canvas, hx, mix, shade

KITE_A = hx("#C0654F")
KITE_B = hx("#EFE0BE")
SAIL = hx("#F2EADA")


def kite(cv, x, y, s=1.0, tilt=-18):
    """paper kite on a string; (x,y) is the kite centre."""
    lay = cv.layer((x - 140 * s, y - 140 * s, x + 140 * s, y + 200 * s))
    lay.poly([(x, y - 70 * s), (x + 52 * s, y), (x, y + 74 * s), (x - 52 * s, y)], KITE_A)
    lay.poly([(x, y - 70 * s), (x + 26 * s, y), (x, y + 74 * s), (x - 26 * s, y)], KITE_B)
    lay.line([(x, y - 70 * s), (x, y + 74 * s)], 3 * s, shade(KITE_A, 0.8))
    lay.line([(x - 52 * s, y), (x + 52 * s, y)], 3 * s, shade(KITE_A, 0.8))
    for i in range(3):     # tail
        tx = x + math.sin(i * 0.9) * 18 * s
        lay.ell((tx - 8 * s, y + 80 * s + i * 26 * s, tx + 8 * s, y + 96 * s + i * 26 * s),
                KITE_A if i % 2 == 0 else KITE_B)
    lay.wobble(amp=0.9, seed=int(abs(x)) % 167)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=45))


def string_line(cv, x0, y0, x1, y1):
    lay = cv.layer((min(x0, x1) - 10, min(y0, y1) - 10, max(x0, x1) + 10, max(y0, y1) + 10))
    lay.line([(x0, y0), ((x0 + x1) / 2 + 20, (y0 + y1) / 2), (x1, y1)], 3, (238, 232, 214))
    cv.paste(lay)


def sail_boat(cv, x, y, s=1.0, sail_up=True):
    lay = cv.layer((x - 200 * s, y - 320 * s, x + 200 * s, y + 80 * s))
    lay.poly([(x - 120 * s, y - 20 * s), (x + 120 * s, y - 20 * s),
              (x + 84 * s, y + 34 * s), (x - 84 * s, y + 34 * s)], hx("#8A5C38"))
    lay.rr((x - 116 * s, y - 30 * s, x + 116 * s, y - 12 * s), 6 * s, hx("#A9773F"))
    lay.rr((x - 5 * s, y - 300 * s, x + 5 * s, y - 20 * s), 4 * s, hx("#7A5233"))
    if sail_up:
        lay.poly([(x + 6 * s, y - 292 * s), (x + 96 * s, y - 40 * s), (x + 6 * s, y - 40 * s)], SAIL)
        lay.poly([(x - 8 * s, y - 268 * s), (x - 74 * s, y - 40 * s), (x - 8 * s, y - 40 * s)],
                 shade(SAIL, 0.93))
    lay.wobble(amp=1.0, seed=int(abs(x)) % 137)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=60))


def sailor(cv, x, y, s=1.0, arm_l=12, arm_r=12, expr="happy", flip=False):
    """the old boatman: tall, white galabeya, grey hair, cap."""
    F.boy(cv, x, y, s=s, arm_l=arm_l, arm_r=arm_r, expr=expr, flip=flip,
          dress=hx("#EDE8DA"), vest=hx("#6E7C88"), hair=(176, 174, 168), skin=(168, 116, 78))
    f = -1 if flip else 1
    cx = x
    hy = y - 250 * s
    lay = cv.layer((cx - 90 * s, hy - 120 * s, cx + 90 * s, hy + 90 * s))
    lay.ell((cx - 48 * s, hy - 82 * s, cx + 48 * s, hy - 32 * s), hx("#DDE3E6"))
    lay.rr((cx - 52 * s, hy - 56 * s, cx + 52 * s, hy - 40 * s), 8 * s, hx("#BFC8CE"))
    # beard
    lay.ell((cx - 34 * s, hy + 6 * s, cx + 34 * s, hy + 62 * s), (198, 196, 190))
    lay.ell((cx - 26 * s, hy + 2 * s, cx + 26 * s, hy + 30 * s), (168, 116, 78))
    lay.wobble(amp=0.9, seed=int(abs(x)) % 181)
    cv.paste(lay)


def sun_path(cv, x=540, y=300, n=5):
    """dotted arc showing the sun moving = time passing."""
    lay = cv.layer((60, 180, 1020, 520))
    for i in range(n):
        t = i / (n - 1.0)
        px = 120 + t * 840
        py = 460 - math.sin(t * math.pi) * 210
        r = 13
        lay.ell((px - r, py - r, px + r, py + r), (255, 226, 160, 190))
    cv.paste(lay)


# ------------------------------------------------------------------- act 1
def s01(cv):
    K.village(cv, sun_x=300, sun_y=940, sun_r=112)
    F.boy(cv, 430, 1530, s=1.56, expr="grin", arm_l=104, arm_r=98)
    kite(cv, 690, 900, 1.0)
    string_line(cv, 500, 1290, 690, 960)


def s02(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=830, sun_y=430)
    F.granny(cv, 800, 1520, s=1.72, expr="happy", arm_l=62, arm_r=70, flip=True)
    F.boy(cv, 420, 1530, s=1.54, expr="happy", arm_l=26, arm_r=30)


def s03(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=840, sun_y=430)
    F.boy(cv, 480, 1540, s=1.80, expr="happy", arm_l=110, arm_r=104)
    kite(cv, 760, 1000, 0.9)


def s04(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=850, sun_y=420)
    F.boy(cv, 460, 1540, s=1.66, expr="grin", arm_l=100, arm_r=94)
    kite(cv, 780, 860, 1.05)
    string_line(cv, 520, 1280, 780, 930)


def s05(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=880, sun_y=400)
    sun_path(cv)
    F.boy(cv, 460, 1540, s=1.60, expr="happy", arm_l=98, arm_r=92)


def s06(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=900, sun_y=380, sun_r=86)
    F.granny(cv, 800, 1520, s=1.72, expr="worried", arm_l=104, arm_r=110, flip=True)
    F.boy(cv, 440, 1540, s=1.56, expr="happy", arm_l=30, arm_r=26)


def s07(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=860, sun_y=410)
    F.boy(cv, 400, 1540, s=1.54, expr="grin", arm_l=100, arm_r=94)
    E5.yusuf(cv, 760, 1530, 1.50, arm_l=106, arm_r=100, expr="grin", flip=True)
    P.ball(cv, 600, 1560, 34)


def s08(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=880, sun_y=390)
    P.speedlines(cv, 560, 1500, 6, 150, (250, 244, 226), 130, seed=23)
    F.boy(cv, 400, 1540, s=1.52, expr="grin", arm_l=110, arm_r=104)
    E5.yusuf(cv, 740, 1530, 1.48, arm_l=112, arm_r=106, expr="grin", flip=True)


def s09(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=880, sun_y=390)
    F.boy(cv, 400, 1540, s=1.52, expr="shock", arm_l=98, arm_r=92)
    E5.yusuf(cv, 740, 1530, 1.48, arm_l=100, arm_r=94, expr="shock", flip=True)
    P.dust(cv, 560, 1400, 60, seed=31)


# ------------------------------------------------------------------- act 2
def s10(cv):
    K.village(cv, sun_x=800, sun_y=960, sun_r=110)
    P.speedlines(cv, 560, 1500, 5, 130, (250, 244, 226), 120, seed=27)
    F.boy(cv, 520, 1540, s=1.54, expr="worried", arm_l=110, arm_r=104)


def s11(cv):
    K.village(cv, sun_x=800, sun_y=980, sun_r=110)
    sail_boat(cv, 900, 1180, 0.55)
    F.boy(cv, 380, 1540, s=1.52, expr="sad", arm_l=96, arm_r=90)


def s12(cv):
    K.village(cv, sun_x=820, sun_y=990, sun_r=108)
    F.boy(cv, 520, 1560, s=1.50, crouch=1.20, expr="sad", arm_l=20, arm_r=24)


def s13(cv):
    K.village(cv, sun_x=840, sun_y=1000, sun_r=106)
    F.boy(cv, 400, 1560, s=1.44, crouch=1.20, expr="sad", arm_l=22, arm_r=26)
    F.granny(cv, 760, 1540, s=1.60, expr="happy", arm_l=70, arm_r=76, flip=True)


def s14(cv):
    K.village(cv, sun_x=850, sun_y=1000, sun_r=106)
    F.boy(cv, 520, 1560, s=1.58, expr="sad", arm_l=92, arm_r=86)


def s15(cv):
    K.village(cv, sun_x=860, sun_y=1000, sun_r=104)
    F.granny(cv, 640, 1540, s=1.66, expr="happy", arm_l=96, arm_r=102, flip=True)
    F.boy(cv, 360, 1550, s=1.50, expr="worried", arm_l=30, arm_r=26)


def s16(cv):
    K.village(cv, sun_x=870, sun_y=1000, sun_r=104)
    F.boy(cv, 480, 1550, s=1.60, expr="happy", arm_l=104, arm_r=98)


def s17(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=200, sun_y=430, sun_r=80)
    F.boy(cv, 480, 1540, s=1.62, expr="grin", arm_l=110, arm_r=104)


def s18(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=220, sun_y=440, sun_r=82)
    F.boy(cv, 430, 1540, s=1.54, expr="happy", arm_l=100, arm_r=94)
    F.granny(cv, 780, 1520, s=1.66, expr="happy", arm_l=60, arm_r=68, flip=True)


# ------------------------------------------------------------------- act 3
def s19(cv):
    K.village(cv, sun_x=280, sun_y=930, sun_r=114)
    F.granny(cv, 380, 1540, s=1.52, expr="happy", arm_l=24, arm_r=28)
    F.boy(cv, 620, 1550, s=1.46, expr="grin", arm_l=104, arm_r=98)


def s20(cv):
    K.village(cv, sun_x=280, sun_y=940, sun_r=112)
    sail_boat(cv, 760, 1210, 0.95)
    F.boy(cv, 400, 1550, s=1.50, expr="happy", arm_l=100, arm_r=94)


def s21(cv):
    K.village(cv, sun_x=300, sun_y=950, sun_r=110)
    sail_boat(cv, 700, 1220, 1.05)
    sailor(cv, 900, 1540, 1.56, arm_l=96, arm_r=104, expr="happy", flip=True)
    F.boy(cv, 460, 1550, s=1.44, expr="grin", arm_l=104, arm_r=98)


def s22(cv):
    K.village(cv, sun_x=320, sun_y=950, sun_r=108)
    F.boy(cv, 520, 1550, s=1.66, expr="happy", arm_l=100, arm_r=94)


def s23(cv):
    K.village(cv, sun_x=340, sun_y=960, sun_r=106)
    sailor(cv, 760, 1540, 1.62, arm_l=104, arm_r=98, expr="grin", flip=True)
    F.boy(cv, 400, 1550, s=1.50, expr="happy", arm_l=100, arm_r=94)


def s24(cv):
    K.village(cv, sun_x=360, sun_y=960, sun_r=104)
    sail_boat(cv, 760, 1200, 1.10)
    F.boy(cv, 420, 1550, s=1.52, expr="grin", arm_l=110, arm_r=104)
    sailor(cv, 700, 1540, 1.56, arm_l=100, arm_r=94, expr="happy", flip=True)


def s25(cv):
    K.village(cv, sun_x=820, sun_y=980, sun_r=106)
    F.granny(cv, 700, 1540, s=1.62, expr="happy", arm_l=24, arm_r=30, flip=True)
    F.boy(cv, 400, 1550, s=1.48, expr="happy", arm_l=104, arm_r=98)


def s26(cv):
    K.village(cv, sun_x=180, sun_y=960, sun_r=104)
    E3._dim(cv, 20, (60, 24, 10))
    F.granny(cv, 420, 1540, s=1.58, expr="happy", arm_l=24, arm_r=28)
    F.boy(cv, 700, 1550, s=1.48, expr="happy", arm_l=104, arm_r=98)
    sail_boat(cv, 900, 1190, 0.7)


def s27(cv):
    K.village(cv, sun_x=200, sun_y=960, sun_r=102)
    F.granny(cv, 400, 1540, s=1.56, expr="happy", arm_l=24, arm_r=28)
    F.boy(cv, 680, 1550, s=1.46, expr="grin", arm_l=108, arm_r=102)


def title_bg(cv):
    E3.courtyard(cv, stage=2, tree_x=280, tree_h=470, sun_x=830, sun_y=430)
    kite(cv, 780, 900, 1.0)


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
    sail_boat(cv, 300, 1840, 0.62)
    kite(cv, 800, 1520, 0.95)
    lay = cv.layer((60, 1820, 1040, 1900))
    lay.line([(80, 1874), (300, 1860), (620, 1872), (1010, 1856)], 12, hx("#6E8B5A"))
    lay.wobble(amp=1.0, seed=69)
    cv.paste(lay)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep06/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 21)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
