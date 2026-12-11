#!/usr/bin/env python3
"""scenes_ep57.py - «القِطّةُ اللي اتخَبَّت» (حكايات القرية ٥٧) — 27 plates.

Act 1 (1-9)   الزَّرِيبة نَهارًا: العَصاية وَالجَري                barn(day)
Act 2 (10-18) الزَّرِيبة لَيلًا: القِطَط الصَغيرين والحَليب        barn(night)
Act 3 (19-27) الصُّبح، وَتَعليم وَلَد تاني                        barn(day) + village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade

CAT = hx("#C9A26A")
CAT_D = hx("#A8834E")
CAT_L = hx("#DDBB86")
KITTEN = hx("#D8C39C")
HAY = hx("#D8B45E")
HAY_D = hx("#BE9642")
WOOD = hx("#A97B4C")
WOOD_D = hx("#8A5F38")
STICK = hx("#8B6A3E")
MILK = hx("#F2EEE2")
DRESS_S = hx("#DCD2BE")


# ------------------------------------------------------------------ helpers
def girl(cv, x, y, s=1.0, arm_l=16, arm_r=20, expr="happy", flip=False,
         dress=None, crouch=0.0, head_tilt=0.0):
    d = dress or hx("#E7D7C0")
    F.boy(cv, x, y, s=s, arm_l=arm_l, arm_r=arm_r, expr=expr, flip=flip,
          dress=d, crouch=crouch, head_tilt=head_tilt)
    f = -1 if flip else 1
    by = y + crouch * 52 * s
    lay = cv.layer((x - 170 * s, y - 390 * s, x + 170 * s, y + 30 * s))
    lay.poly([(x - 50 * s, by - 146 * s), (x + 50 * s, by - 146 * s),
              (x + 86 * s, by - 56 * s), (x - 86 * s, by - 56 * s)], d)
    lay.rr((x - 86 * s, by - 74 * s, x + 86 * s, by - 56 * s), 9 * s, shade(d, 0.92))
    for i in range(5):
        cy = y - 232 * s + i * 25 * s
        r = (17 - i * 1.7) * s
        bx = x + (56 * f) * s
        lay.ell((bx - r, cy - r, bx + r, cy + r), hx("#3B2A22"))
    bx = x + (56 * f) * s
    lay.ell((bx - 12 * s, y - 244 * s, bx + 12 * s, y - 220 * s), hx("#C8564B"))
    lay.wobble(amp=1.2, seed=int(abs(x)) % 997)
    cv.paste(lay, shadow=dict(dx=7, dy=12, blur=14, alpha=80))


def sayed(cv, x, y, s=1.4, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=DRESS_S, vest=hx("#8A6A50"), crouch=crouch)


def father(cv, x, y, s=1.5, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#C9C0AC"), vest=hx("#6E6250"), hair=hx("#4A3A2C"))


def villager(cv, x, y, s=1.32, expr="happy", flip=False, arm_l=16, arm_r=20, dress=None, vest=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=dress or hx("#DCD0B4"), vest=vest or hx("#7C6A52"))


def cat(cv, x, y, s=1.0, flip=False, expr="sad", sit=False, arch=False):
    """A small cat. (x,y) = paws on the ground."""
    f = -1 if flip else 1
    lay = cv.layer((x - 200 * s, y - 240 * s, x + 200 * s, y + 20 * s))
    for sd in (-1, 1):
        for dx in (-30, 22):
            lx = x + dx * s
            lay.capsule((lx, y - 60 * s), (lx + sd * 2 * s, y - 6 * s), 10 * s, CAT_D)
    if arch:
        lay.ell((x - 56 * s, y - 96 * s, x + 56 * s, y - 20 * s), CAT)
        lay.ell((x - 44 * s, y - 104 * s, x + 20 * s, y - 40 * s), CAT_L)
    elif sit:
        lay.ell((x - 44 * s, y - 110 * s, x + 40 * s, y - 10 * s), CAT)
        lay.ell((x - 34 * s, y - 96 * s, x + 24 * s, y - 24 * s), CAT_L)
    else:
        lay.ell((x - 62 * s, y - 92 * s, x + 52 * s, y - 22 * s), CAT)
        lay.ell((x - 50 * s, y - 84 * s, x + 34 * s, y - 34 * s), CAT_L)
    hcx = x - 60 * s * f
    hcy = y - 108 * s if not sit else y - 132 * s
    lay.ell((hcx - 30 * s, hcy - 26 * s, hcx + 26 * s, hcy + 22 * s), CAT)
    lay.poly([(hcx - 20 * s, hcy - 20 * s), (hcx - 26 * s, hcy - 48 * s),
              (hcx - 2 * s, hcy - 26 * s)], CAT_D)
    lay.poly([(hcx + 2 * s, hcy - 26 * s), (hcx + 22 * s, hcy - 48 * s),
              (hcx + 20 * s, hcy - 18 * s)], CAT_D)
    lay.ell((hcx - 14 * s, hcy - 6 * s, hcx - 4 * s, hcy + 6 * s), (54, 44, 38))
    lay.ell((hcx + 4 * s, hcy - 6 * s, hcx + 14 * s, hcy + 6 * s), (54, 44, 38))
    lay.ell((hcx - 5 * s, hcy + 8 * s, hcx + 5 * s, hcy + 15 * s), hx("#B4705E"))
    # tail
    lay.capsule((x + 50 * s, y - 60 * s), (x + 92 * s, y - 116 * s), 8 * s, CAT_D)
    lay.wobble(amp=1.1, seed=int(abs(x)) % 953)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=11, alpha=70))


def kitten(cv, x, y, s=1.0, flip=False):
    lay = cv.layer((x - 120 * s, y - 120 * s, x + 120 * s, y + 20 * s))
    lay.ell((x - 34 * s, y - 46 * s, x + 30 * s, y - 8 * s), KITTEN)
    lay.ell((x - 20 * s, y - 66 * s, x + 20 * s, y - 28 * s), KITTEN)
    lay.poly([(x - 18 * s, y - 60 * s), (x - 22 * s, y - 80 * s), (x - 4 * s, y - 62 * s)], CAT_L)
    lay.poly([(x + 2 * s, y - 62 * s), (x + 18 * s, y - 80 * s), (x + 18 * s, y - 58 * s)], CAT_L)
    lay.ell((x - 10 * s, y - 52 * s, x - 4 * s, y - 46 * s), (54, 44, 38))
    lay.ell((x + 4 * s, y - 52 * s, x + 10 * s, y - 46 * s), (54, 44, 38))
    lay.wobble(amp=1.0, seed=int(abs(x)) % 941)
    cv.paste(lay, shadow=dict(dx=3, dy=7, blur=8, alpha=60))


def stick(cv, x, y, ang=-30, ln=190, s=1.0):
    import math
    rad = math.radians(ang)
    lay = cv.layer((x - ln * 1.4, y - ln * 1.4, x + ln * 1.4, y + ln * 1.4))
    lay.capsule((x, y), (x + math.cos(rad) * ln * s, y + math.sin(rad) * ln * s), 6 * s, STICK)
    lay.wobble(amp=1.0, seed=29)
    cv.paste(lay)


def hay_bale(cv, x, y_base, w=220, h=120, seedn=31):
    lay = cv.layer((x - w, y_base - h * 2, x + w, y_base + 20))
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base), 16, HAY)
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base - h * 0.72), 10, shade(HAY, 1.06))
    for i in range(6):
        lay.capsule((x - w / 2 + 8, y_base - h + 14 + i * (h - 26) / 6),
                    (x + w / 2 - 8, y_base - h + 6 + i * (h - 26) / 6), 2.6, HAY_D)
    lay.wobble(amp=1.2, seed=seedn)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=13, alpha=70))


def fence(cv, y=1300, n=7):
    for i in range(n):
        px = -20 + i * 175
        lay = cv.layer((px - 40, y - 200, px + 40, y + 60))
        lay.rr((px - 12, y - 150, px + 12, y + 40), 8, WOOD_D)
        lay.wobble(amp=1.0, seed=33 + i)
        cv.paste(lay, shadow=dict(dx=4, dy=8, blur=9, alpha=55))
    lay2 = cv.layer((-30, y - 150, 1110, y + 40))
    lay2.rr((-30, y - 120, 1110, y - 90), 8, WOOD)
    lay2.rr((-30, y - 50, 1110, y - 22), 8, WOOD)
    lay2.wobble(amp=1.2, seed=41)
    cv.paste(lay2, shadow=dict(dx=4, dy=10, blur=11, alpha=60))


def milk_bowl(cv, x, y, s=1.0):
    lay = cv.layer((x - 110 * s, y - 80 * s, x + 110 * s, y + 30 * s))
    lay.ell((x - 62 * s, y - 34 * s, x + 62 * s, y + 6 * s), hx("#9A9082"))
    lay.ell((x - 52 * s, y - 30 * s, x + 52 * s, y + 2 * s), MILK)
    lay.wobble(amp=1.0, seed=43)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=9, alpha=55))


def lamp(cv, x, y, s=1.0):
    D.glow_local(cv, x, y - 20 * s, 300 * s, (255, 232, 176), 55)
    lay = cv.layer((x - 90 * s, y - 150 * s, x + 90 * s, y + 40 * s))
    lay.rr((x - 30 * s, y - 60 * s, x + 30 * s, y - 4 * s), 12 * s, hx("#C8A05E"))
    lay.ell((x - 20 * s, y - 54 * s, x + 20 * s, y - 10 * s), hx("#F4D98A"))
    lay.rr((x - 36 * s, y - 74 * s, x + 36 * s, y - 58 * s), 8 * s, hx("#9E7C42"))
    lay.wobble(amp=1.0, seed=45)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=55))


def barn(cv, night=False, sun_x=850, sun_y=430):
    D.field(cv, night=night, sun_x=sun_x, sun_y=sun_y)
    fence(cv, 1300, 7)
    hay_bale(cv, 880, 1480, 240, 130, 31)
    hay_bale(cv, 900, 1600, 200, 110, 37)


# ------------------------------------------------------------------- act 1
def s01(cv):
    barn(cv)
    cat(cv, 640, 1520, 0.9, expr="scared")
    sayed(cv, 380, 1560, 1.38, expr="grin", arm_l=44, arm_r=30)


def s02(cv):
    barn(cv, sun_x=860, sun_y=440)
    cat(cv, 700, 1520, 0.86, expr="scared")
    sayed(cv, 380, 1560, 1.38, expr="laugh", arm_l=44, arm_r=30)
    stick(cv, 470, 1400, -40, 200, 1.0)


def s03(cv):
    barn(cv, sun_x=870, sun_y=450)
    cat(cv, 720, 1290, 0.78, expr="scared", sit=True)
    sayed(cv, 400, 1560, 1.36, expr="laugh", arm_l=110, arm_r=104)
    stick(cv, 500, 1400, -50, 190, 1.0)


def s04(cv):
    barn(cv, sun_x=870, sun_y=460)
    sayed(cv, 420, 1560, 1.38, expr="laugh", arm_l=110, arm_r=104)
    stick(cv, 520, 1400, -46, 190, 1.0)


def s05(cv):
    barn(cv, sun_x=870, sun_y=460)
    father(cv, 400, 1560, 1.50, expr="worried", arm_l=110, arm_r=104)
    sayed(cv, 700, 1560, 1.34, expr="shock", flip=True, arm_l=26, arm_r=30)


def s06(cv):
    barn(cv, sun_x=880, sun_y=470)
    father(cv, 400, 1560, 1.50, expr="sad", arm_l=26, arm_r=30)
    sayed(cv, 700, 1560, 1.34, expr="worried", flip=True, arm_l=44, arm_r=30)


def s07(cv):
    barn(cv, sun_x=880, sun_y=470)
    father(cv, 400, 1560, 1.50, expr="sad", arm_l=110, arm_r=104)
    sayed(cv, 700, 1560, 1.34, expr="sad", flip=True, arm_l=26, arm_r=30)


def s08(cv):
    barn(cv, sun_x=880, sun_y=480)
    sayed(cv, 460, 1560, 1.38, expr="sad", arm_l=26, arm_r=30)
    stick(cv, 620, 1560, 10, 180, 1.0)


def s09(cv):
    barn(cv, night=True, sun_x=860, sun_y=380)
    lamp(cv, 460, 1440, 0.9)
    sayed(cv, 380, 1560, 1.38, expr="worried", arm_l=104, arm_r=98)


# ------------------------------------------------------------------- act 2
def s10(cv):
    barn(cv, night=True, sun_x=870, sun_y=390)
    lamp(cv, 460, 1440, 0.9)
    sayed(cv, 380, 1560, 1.38, expr="worried", arm_l=110, arm_r=104)


def s11(cv):
    barn(cv, night=True, sun_x=870, sun_y=390)
    lamp(cv, 520, 1440, 1.0)
    cat(cv, 760, 1540, 0.86, expr="sad", sit=True)
    kitten(cv, 640, 1560, 0.9)
    kitten(cv, 740, 1580, 0.85)
    kitten(cv, 850, 1580, 0.85)
    sayed(cv, 340, 1560, 1.34, expr="shock", arm_l=26, arm_r=30)


def s12(cv):
    barn(cv, night=True, sun_x=880, sun_y=400)
    lamp(cv, 520, 1440, 1.0)
    cat(cv, 780, 1540, 0.86, expr="sad", sit=True)
    kitten(cv, 660, 1560, 0.88)
    kitten(cv, 760, 1580, 0.84)
    sayed(cv, 340, 1560, 1.34, expr="sad", arm_l=104, arm_r=98)


def s13(cv):
    barn(cv, night=True, sun_x=880, sun_y=400)
    lamp(cv, 540, 1440, 0.9)
    sayed(cv, 400, 1580, 1.36, expr="sad", arm_l=104, arm_r=98, crouch=0.40)


def s14(cv):
    barn(cv, night=True, sun_x=880, sun_y=410)
    lamp(cv, 520, 1440, 0.9)
    milk_bowl(cv, 620, 1540, 1.0)
    sayed(cv, 380, 1560, 1.36, expr="worried", arm_l=110, arm_r=104)


def s15(cv):
    barn(cv, night=True, sun_x=880, sun_y=410)
    lamp(cv, 520, 1440, 0.9)
    milk_bowl(cv, 700, 1560, 1.0)
    sayed(cv, 380, 1560, 1.36, expr="worried", arm_l=104, arm_r=98)


def s16(cv):
    barn(cv, night=True, sun_x=890, sun_y=420)
    lamp(cv, 520, 1440, 0.9)
    milk_bowl(cv, 700, 1560, 1.0)
    cat(cv, 860, 1540, 0.80, expr="sad", sit=True, flip=True)
    sayed(cv, 360, 1560, 1.34, expr="sad", arm_l=26, arm_r=30)


def s17(cv):
    barn(cv, night=True, sun_x=890, sun_y=420)
    lamp(cv, 540, 1440, 0.9)
    milk_bowl(cv, 720, 1560, 1.0)
    cat(cv, 880, 1540, 0.80, expr="sad", sit=True, flip=True)
    sayed(cv, 380, 1560, 1.36, expr="happy", arm_l=26, arm_r=30)


def s18(cv):
    barn(cv, night=True, sun_x=890, sun_y=430)
    lamp(cv, 520, 1440, 0.9)
    milk_bowl(cv, 720, 1560, 1.0)
    cat(cv, 880, 1540, 0.80, expr="sad", sit=True, flip=True)
    sayed(cv, 300, 1600, 1.30, expr="happy", arm_l=104, arm_r=98, crouch=0.44)


# ------------------------------------------------------------------- act 3
def s19(cv):
    barn(cv, night=True, sun_x=890, sun_y=430)
    lamp(cv, 540, 1440, 1.0)
    milk_bowl(cv, 720, 1560, 1.0)
    cat(cv, 800, 1560, 0.86, expr="happy", graze=True) if False else cat(cv, 800, 1560, 0.86, expr="happy")
    kitten(cv, 700, 1580, 0.86)
    sayed(cv, 340, 1560, 1.34, expr="grin", arm_l=26, arm_r=30)


def s20(cv):
    barn(cv, night=True, sun_x=890, sun_y=430)
    lamp(cv, 560, 1440, 0.9)
    cat(cv, 820, 1560, 0.84, expr="happy", flip=True)
    kitten(cv, 720, 1580, 0.84)
    kitten(cv, 900, 1590, 0.80)
    sayed(cv, 340, 1560, 1.34, expr="laugh", arm_l=110, arm_r=104)


def s21(cv):
    barn(cv, night=True, sun_x=890, sun_y=440)
    lamp(cv, 560, 1440, 0.9)
    cat(cv, 820, 1560, 0.84, expr="happy")
    kitten(cv, 720, 1580, 0.84)
    sayed(cv, 360, 1560, 1.36, expr="laugh", arm_l=110, arm_r=104)


def s22(cv):
    barn(cv, sun_x=300, sun_y=440)
    cat(cv, 700, 1520, 0.9, expr="happy", sit=True)
    kitten(cv, 820, 1560, 0.8)
    sayed(cv, 380, 1560, 1.36, expr="grin", arm_l=110, arm_r=104)


def s23(cv):
    barn(cv, sun_x=310, sun_y=450)
    cat(cv, 760, 1520, 0.9, expr="happy", sit=True)
    father(cv, 380, 1560, 1.48, expr="happy", arm_l=110, arm_r=104)


def s24(cv):
    barn(cv, sun_x=850, sun_y=440)
    milk_bowl(cv, 660, 1560, 1.0)
    cat(cv, 800, 1540, 0.86, expr="happy", sit=True, flip=True)
    sayed(cv, 360, 1560, 1.36, expr="grin", arm_l=104, arm_r=98, crouch=0.18)


def s25(cv):
    K.village(cv, sun_x=850, sun_y=440)
    villager(cv, 700, 1560, 1.16, expr="laugh", flip=True, arm_l=110, arm_r=104,
             dress=hx("#E2C9A6"), vest=hx("#8A6A50"))
    stick(cv, 880, 1420, -40, 170, 1.0)
    sayed(cv, 340, 1560, 1.32, expr="worried", arm_l=110, arm_r=104)


def s26(cv):
    K.village(cv, sun_x=860, sun_y=450)
    villager(cv, 660, 1560, 1.18, expr="worried", flip=True, arm_l=26, arm_r=30,
             dress=hx("#E2C9A6"), vest=hx("#8A6A50"))
    milk_bowl(cv, 860, 1560, 0.9)
    sayed(cv, 380, 1560, 1.34, expr="happy", arm_l=110, arm_r=104)


def s27(cv):
    barn(cv, sun_x=860, sun_y=450)
    milk_bowl(cv, 700, 1560, 1.0)
    cat(cv, 860, 1540, 0.86, expr="happy", sit=True, flip=True)
    father(cv, 380, 1560, 1.48, expr="happy", arm_l=110, arm_r=104)


def title_bg(cv):
    barn(cv, sun_x=850, sun_y=430)
    milk_bowl(cv, 680, 1560, 1.0)
    cat(cv, 820, 1540, 0.88, expr="happy", sit=True, flip=True)
    sayed(cv, 380, 1560, 1.34, expr="grin", arm_l=44, arm_r=30)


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
    cat(cv, 560, 1820, 1.5, expr="happy", sit=True)
    milk_bowl(cv, 780, 1830, 1.2)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep57/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 57)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
