#!/usr/bin/env python3
"""scenes_ep71.py - «الدَّور» (حكايات القَرية ٧١) — 27 plates.

Act 1 (1-7)   البير: الدَّور                                             well, morning
Act 2 (8-18)  الشَّارِع: الجَركَن وَقَع                                   lane, then the well
Act 3 (19-27) البير تاني: يوسُف يِستَنّى                                  well, warm light
"""
import figures as F
import props as P
import scene_kit as K
from paperart import hx, shade
from scenes_ep49 import grandpa
from scenes_ep58 import girl
from scenes_ep59 import umm, village
from scenes_ep51 import well

STONE = hx("#B9B3A6")
CLAY = hx("#BE7A50")
SACK = hx("#C2A063")
JUG = hx("#8FA9B8")


# ------------------------------------------------------------------ people
def youssef(cv, x, y, s=1.24, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#D8E0C4"), vest=hx("#5E7A8C"), crouch=crouch)


def saad(cv, x, y, s=1.44, expr="happy", flip=False, arm_l=16, arm_r=20):
    grandpa(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r)


def om_saeed(cv, x, y, s=1.30, expr="happy", flip=False, arm_l=16, arm_r=20):
    umm(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r)


def kid(cv, x, y, s=1.10, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#E0D2B4"), vest=hx("#8C6E58"))


# ------------------------------------------------------------------- props
def sack(cv, x, y_base, w=210, h=190):
    lay = cv.layer((x - w, y_base - h - 40, x + w, y_base + 16))
    lay.rr((x - w * 0.44, y_base - h, x + w * 0.44, y_base), 22, SACK)
    lay.rr((x - w * 0.30, y_base - h - 34, x + w * 0.30, y_base - h + 18), 16, shade(SACK, 0.86))
    for i in range(3):
        lay.rr((x - w * 0.40, y_base - h * 0.70 + i * h * 0.20, x + w * 0.40,
                y_base - h * 0.64 + i * h * 0.20), 5, shade(SACK, 0.88))
    lay.wobble(amp=1.2, seed=int(abs(x)) % 383)
    cv.paste(lay, shadow=dict(dx=6, dy=11, blur=13, alpha=60))


def jug(cv, x, y_base, w=170, h=210, full=True, colour=JUG):
    lay = cv.layer((x - w, y_base - h - 40, x + w, y_base + 16))
    lay.rr((x - w * 0.36, y_base - h * 0.82, x + w * 0.36, y_base), 26, colour)
    lay.rr((x - w * 0.22, y_base - h, x + w * 0.22, y_base - h * 0.78), 14, shade(colour, 0.9))
    lay.rr((x - w * 0.30, y_base - h * 0.52, x + w * 0.30, y_base - h * 0.30), 8, shade(colour, 1.12))
    if full:
        lay.ell((x - w * 0.26, y_base - h * 0.99, x + w * 0.26, y_base - h * 0.88),
                hx("#7FB0C4"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 251)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=13, alpha=55))


def spill(cv, x, y, w=420):
    lay = cv.layer((x - w, y - w * 0.5, x + w, y + w * 0.4))
    lay.ell((x - w * 0.46, y - w * 0.16, x + w * 0.46, y + w * 0.16), hx("#8FBECB"))
    lay.ell((x - w * 0.30, y - w * 0.09, x + w * 0.20, y + w * 0.08), hx("#B7D8CE"))
    lay.wobble(amp=1.4, seed=int(abs(x)) % 179)
    cv.paste(lay)


# ------------------------------------------------------------------- sets
def bir(cv, sun_x=850, sun_y=430, crowd=True, water=True):
    village(cv, sun_x=sun_x, sun_y=sun_y)
    well(cv, 250, 1600, 320, 250, water=water)
    if crowd:
        jug(cv, 640, 1600, 160, 200, full=False)
        jug(cv, 780, 1600, 150, 190, full=True)


def lane(cv, sun_x=320, sun_y=440):
    village(cv, sun_x=sun_x, sun_y=sun_y)
    # a house wall on the right, so the lane reads differently from the well plate
    lay = cv.layer((700, 760, 1120, 1620))
    lay.rr((720, 800, 1110, 1620), 14, hx("#D9B287"))
    lay.rr((700, 750, 1130, 830), 12, hx("#B9885A"))
    lay.rr((790, 990, 1020, 1190), 10, hx("#A97B4C"))
    lay.rr((804, 1004, 1006, 1176), 6, hx("#8FBECB"))
    lay.rr((900, 1000, 910, 1180), 4, hx("#A97B4C"))
    lay.rr((870, 1180, 960, 1620), 8, hx("#8A5C38"))
    lay.rr((884, 1200, 946, 1600), 6, hx("#A06B42"))
    lay.ell((930, 1400, 952, 1424), hx("#E8C87A"))
    lay.wobble(amp=1.2, seed=91)
    cv.paste(lay, shadow=dict(dx=9, dy=15, blur=16, alpha=70))


# ------------------------------------------------------------------- act 1
def s01(cv):
    bir(cv)
    om_saeed(cv, 830, 1600, 1.26, expr="happy", flip=True, arm_l=20, arm_r=16)
    kid(cv, 620, 1600, 1.08, expr="happy", flip=True, arm_l=20, arm_r=16)


def s02(cv):
    bir(cv, sun_x=320, sun_y=450)
    youssef(cv, 560, 1600, 1.20, expr="happy", arm_l=20, arm_r=26)
    saad(cv, 820, 1600, 1.38, expr="happy", flip=True, arm_l=20, arm_r=16)


def s03(cv):
    bir(cv)
    saad(cv, 780, 1600, 1.38, expr="happy", flip=True, arm_l=20, arm_r=16)
    sack(cv, 880, 1620, 190, 170)
    youssef(cv, 520, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def s04(cv):
    bir(cv, sun_x=320, sun_y=450)
    youssef(cv, 560, 1600, 1.20, expr="happy", arm_l=16, arm_r=90, crouch=0.10)
    saad(cv, 820, 1600, 1.36, expr="worried", flip=True, arm_l=20, arm_r=16)


def s05(cv):
    bir(cv)
    saad(cv, 720, 1600, 1.38, expr="sad", flip=True, arm_l=20, arm_r=16)
    youssef(cv, 460, 1600, 1.18, expr="happy", flip=True, arm_l=20, arm_r=26)


def s06(cv):
    bir(cv, sun_x=320, sun_y=450)
    om_saeed(cv, 760, 1600, 1.28, expr="happy", flip=True, arm_l=20, arm_r=16)
    youssef(cv, 480, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def s07(cv):
    bir(cv)
    youssef(cv, 520, 1600, 1.22, expr="happy", arm_l=100, arm_r=40)
    jug(cv, 740, 1600, 170, 210, full=True)


# ------------------------------------------------------------------- act 2
def s08(cv):
    lane(cv)
    youssef(cv, 460, 1600, 1.20, expr="shock", arm_l=20, arm_r=100)
    jug(cv, 600, 1560, 170, 210, full=False)


def s09(cv):
    lane(cv, sun_x=860, sun_y=440)
    spill(cv, 520, 1640, 460)
    jug(cv, 720, 1600, 160, 190, full=False)


def s10(cv):
    lane(cv)
    youssef(cv, 480, 1660, 1.18, expr="sad", arm_l=20, arm_r=26, crouch=0.55)
    spill(cv, 660, 1660, 380)


def s11(cv):
    lane(cv, sun_x=860, sun_y=440)
    om_saeed(cv, 700, 1600, 1.28, expr="happy", flip=True, arm_l=20, arm_r=16)
    jug(cv, 860, 1600, 160, 200, full=True)


def s12(cv):
    lane(cv)
    om_saeed(cv, 680, 1600, 1.28, expr="worried", flip=True, arm_l=20, arm_r=16)
    youssef(cv, 420, 1660, 1.16, expr="sad", arm_l=20, arm_r=26, crouch=0.50)


def s13(cv):
    lane(cv, sun_x=320, sun_y=440)
    om_saeed(cv, 620, 1600, 1.28, expr="worried", flip=True, arm_l=20, arm_r=60)
    youssef(cv, 380, 1660, 1.16, expr="sad", arm_l=20, arm_r=26, crouch=0.50)


def s14(cv):
    lane(cv)
    youssef(cv, 460, 1660, 1.18, expr="sorry", arm_l=16, arm_r=60, crouch=0.45)


def s15(cv):
    lane(cv, sun_x=860, sun_y=440)
    om_saeed(cv, 640, 1600, 1.28, expr="happy", flip=True, arm_l=104, arm_r=98)
    jug(cv, 840, 1600, 160, 200, full=True)
    youssef(cv, 380, 1660, 1.16, expr="shock", arm_l=20, arm_r=26, crouch=0.45)


def s16(cv):
    lane(cv, sun_x=320, sun_y=440)
    om_saeed(cv, 660, 1600, 1.28, expr="happy", flip=True, arm_l=20, arm_r=16)
    youssef(cv, 400, 1660, 1.18, expr="worried", arm_l=16, arm_r=60, crouch=0.35)


def s17(cv):
    lane(cv)
    om_saeed(cv, 660, 1600, 1.28, expr="happy", flip=True, arm_l=40, arm_r=100)
    youssef(cv, 400, 1660, 1.18, expr="sorry", arm_l=16, arm_r=20, crouch=0.30)


def s18(cv):
    lane(cv, sun_x=860, sun_y=440)
    youssef(cv, 480, 1660, 1.20, expr="sorry", arm_l=16, arm_r=20, crouch=0.20)


# ------------------------------------------------------------------- act 3
def s19(cv):
    bir(cv, sun_x=320, sun_y=460)
    saad(cv, 760, 1600, 1.38, expr="worried", flip=True, arm_l=40, arm_r=30)
    sack(cv, 880, 1620, 190, 170)
    youssef(cv, 460, 1600, 1.18, expr="sorry", arm_l=20, arm_r=26)


def s20(cv):
    bir(cv)
    youssef(cv, 480, 1600, 1.20, expr="happy", arm_l=104, arm_r=90)
    saad(cv, 780, 1600, 1.38, expr="happy", flip=True, arm_l=20, arm_r=16)


def s21(cv):
    bir(cv, sun_x=320, sun_y=460)
    saad(cv, 740, 1600, 1.38, expr="happy", flip=True, arm_l=20, arm_r=60)
    youssef(cv, 460, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def s22(cv):
    bir(cv)
    youssef(cv, 440, 1600, 1.20, expr="happy", arm_l=104, arm_r=96)
    saad(cv, 700, 1600, 1.36, expr="happy", flip=True, arm_l=20, arm_r=16)
    sack(cv, 880, 1620, 180, 160)


def s23(cv):
    lane(cv, sun_x=860, sun_y=460)
    youssef(cv, 480, 1600, 1.20, expr="happy", arm_l=104, arm_r=96)
    saad(cv, 720, 1600, 1.36, expr="happy", flip=True, arm_l=20, arm_r=16)


def s24(cv):
    lane(cv)
    saad(cv, 680, 1600, 1.40, expr="grin", flip=True, arm_l=104, arm_r=98)
    youssef(cv, 420, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def s25(cv):
    bir(cv, sun_x=320, sun_y=450)
    youssef(cv, 560, 1600, 1.20, expr="happy", arm_l=20, arm_r=26)
    om_saeed(cv, 830, 1600, 1.26, expr="happy", flip=True, arm_l=20, arm_r=16)


def s26(cv):
    bir(cv)
    kid(cv, 520, 1600, 1.10, expr="grin", arm_l=104, arm_r=98)
    youssef(cv, 720, 1600, 1.20, expr="happy", flip=True, arm_l=20, arm_r=26)


def s27(cv):
    bir(cv, sun_x=320, sun_y=450)
    youssef(cv, 500, 1600, 1.22, expr="happy", arm_l=20, arm_r=26)
    saad(cv, 780, 1600, 1.36, expr="happy", flip=True, arm_l=20, arm_r=16)


def title_bg(cv):
    bir(cv)
    youssef(cv, 520, 1600, 1.18, expr="happy", arm_l=104, arm_r=90)
    jug(cv, 760, 1600, 170, 210, full=True)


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
    youssef(cv, 420, 1830, 1.32, expr="grin", arm_l=104, arm_r=96)
    jug(cv, 740, 1840, 160, 200, full=True)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep71/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 71)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
