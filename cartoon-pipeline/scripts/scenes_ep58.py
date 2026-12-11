#!/usr/bin/env python3
"""scenes_ep58.py - «العَجوزُ اللي بَيمشي بِهُدوء» (حكايات القرية ٥٨) — 27 plates.

Act 1 (1-9)   ميدان القَرية: الضَّحِك، وَالطَّريق لِلبَيت          K.village + well()
Act 2 (10-18) الطَّريق تِحت الشَّجَرة: البير وَالمَدرَسة            road() + tree
Act 3 (19-27) تَكميل الطَّريق، وبَيت العَجوز                       road() + village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade

STONE = hx("#A79C8C")
STONE_D = hx("#8B8071")
STONE_L = hx("#C0B6A6")
WOOD = hx("#A97B4C")
CANE = hx("#8B6A3E")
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


def saad(cv, x, y, s=1.4, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=DRESS_S, vest=hx("#8A6A50"), crouch=crouch)


def villager(cv, x, y, s=1.34, expr="happy", flip=False, arm_l=16, arm_r=20, dress=None, vest=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=dress or hx("#DCD0B4"), vest=vest or hx("#7C6A52"))


def grandpa(cv, x, y, s=1.5, expr="happy", flip=False, arm_l=16, arm_r=20):
    GREY = hx("#D9D3C6")
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#F2EBD8"), vest=hx("#9A8668"), hair=GREY)
    lay = cv.layer((x - 150 * s, y - 380 * s, x + 150 * s, y + 30 * s))
    hy = y - 250 * s
    lay.rr((x - 58 * s, hy - 96 * s, x + 58 * s, hy - 34 * s), 26 * s, hx("#EFE9DA"))
    lay.rr((x - 58 * s, hy - 66 * s, x + 58 * s, hy - 48 * s), 10 * s, hx("#CFC4AC"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 983)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=60))


def oldman(cv, x, y, s=1.5, expr="happy", flip=False, arm_l=16, arm_r=20, cane=True):
    """The old man of the village: white galabeya, a long cane."""
    GREY = hx("#D5CFC2")
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#EDE5D2"), vest=hx("#8A7A5E"), hair=GREY)
    lay = cv.layer((x - 160 * s, y - 400 * s, x + 160 * s, y + 30 * s))
    hy = y - 250 * s
    lay.rr((x - 60 * s, hy - 92 * s, x + 60 * s, hy - 40 * s), 22 * s, hx("#E7E0CE"))
    # beard
    lay.ell((x - 24 * s, y - 212 * s, x + 24 * s, y - 176 * s), hx("#DCD5C6"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 977)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=60))
    if cane:
        f = -1 if flip else 1
        cx0 = x + 66 * f * s
        lay2 = cv.layer((x - 200 * s, y - 340 * s, x + 200 * s, y + 30 * s))
        lay2.capsule((cx0, y - 330 * s), (cx0 + 12 * f * s, y - 4 * s), 7 * s, CANE)
        lay2.capsule((cx0 - 10 * f * s, y - 344 * s), (cx0 + 12 * f * s, y - 330 * s), 8 * s, shade(CANE, 0.86))
        lay2.wobble(amp=1.0, seed=91)
        cv.paste(lay2, shadow=dict(dx=4, dy=8, blur=9, alpha=55))


def well(cv, x, y_base, w=290, h=140):
    lay = cv.layer((x - w, y_base - h * 3, x + w, y_base + 30))
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base), 24, STONE)
    lay.rr((x - w / 2, y_base - h * 0.72, x + w / 2, y_base - h * 0.30), 14, STONE_D)
    lay.rr((x - w / 2 - 12, y_base - h - 22, x + w / 2 + 12, y_base - h + 12), 16, STONE_L)
    lay.ell((x - w / 2 + 24, y_base - h - 12, x + w / 2 - 24, y_base - h + 6), hx("#4C4238"))
    lay.wobble(amp=1.1, seed=71)
    cv.paste(lay, shadow=dict(dx=7, dy=13, blur=14, alpha=80))
    for sd in (-1, 1):
        px = x + sd * (w / 2 - 10)
        lay2 = cv.layer((x - w, y_base - h * 3.6, x + w, y_base - h))
        lay2.rr((px - 11, y_base - h * 3.1, px + 11, y_base - h - 6), 8, WOOD)
        lay2.wobble(amp=1.0, seed=73 + sd)
        cv.paste(lay2, shadow=dict(dx=4, dy=8, blur=10, alpha=60))
    lay3 = cv.layer((x - w, y_base - h * 3.6, x + w, y_base - h))
    lay3.rr((x - w / 2 + 2, y_base - h * 3.16, x + w / 2 - 2, y_base - h * 3.02), 10, shade(WOOD, 0.9))
    lay3.wobble(amp=1.0, seed=77)
    cv.paste(lay3, shadow=dict(dx=4, dy=8, blur=10, alpha=55))


def school(cv, x, y_base, w=420, h=300):
    P.house(cv, x, y_base, w, h, hx("#E4C089"), hx("#B47C50"), seed=5)
    lay = cv.layer((x - w, y_base - h * 2, x + w, y_base))
    for i in range(3):
        wx = x - w * 0.28 + i * w * 0.28
        lay.rr((wx - 30, y_base - h * 0.62, wx + 30, y_base - h * 0.30), 8, hx("#6E7F8C"))
    lay.capsule((x, y_base - h - 10), (x, y_base - h - 150), 5, hx("#8B6A3E"))
    lay.poly([(x, y_base - h - 150), (x + 90, y_base - h - 118), (x, y_base - h - 88)], hx("#C8564B"))
    lay.wobble(amp=1.1, seed=79)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=13, alpha=65))


def tree(cv, x, y_base, h=560):
    D.tree_simple(cv, x, y_base, h)


def road(cv, sun_x=840, sun_y=430, crop="wheat"):
    D.field(cv, crop=crop, sun_x=sun_x, sun_y=sun_y)


def village(cv, sun_x=850, sun_y=440):
    K.village(cv, sun_x=sun_x, sun_y=sun_y)


# ------------------------------------------------------------------- act 1
def s01(cv):
    village(cv)
    oldman(cv, 720, 1560, 1.34, expr="happy", flip=True, arm_l=26, arm_r=30)


def s02(cv):
    village(cv)
    oldman(cv, 820, 1560, 1.30, expr="happy", flip=True, arm_l=26, arm_r=30)
    saad(cv, 380, 1560, 1.34, expr="laugh", arm_l=100, arm_r=94)
    villager(cv, 560, 1580, 1.24, expr="laugh", arm_l=100, arm_r=94, dress=hx("#E2C9A6"))


def s03(cv):
    village(cv)
    grandpa(cv, 700, 1560, 1.46, expr="sad", flip=True, arm_l=26, arm_r=30)
    saad(cv, 380, 1560, 1.34, expr="worried", arm_l=26, arm_r=30)


def s04(cv):
    village(cv)
    grandpa(cv, 400, 1560, 1.48, expr="sad", arm_l=110, arm_r=104)
    saad(cv, 720, 1560, 1.34, expr="worried", flip=True, arm_l=26, arm_r=30)


def s05(cv):
    village(cv)
    grandpa(cv, 400, 1560, 1.48, expr="sad", arm_l=44, arm_r=30)
    saad(cv, 720, 1560, 1.34, expr="shock", flip=True, arm_l=112, arm_r=106)


def s06(cv):
    village(cv)
    grandpa(cv, 400, 1560, 1.48, expr="happy", arm_l=110, arm_r=104)
    saad(cv, 720, 1560, 1.34, expr="sad", flip=True, arm_l=26, arm_r=30)


def s07(cv):
    village(cv)
    oldman(cv, 760, 1560, 1.32, expr="happy", flip=True, arm_l=26, arm_r=30)
    saad(cv, 400, 1560, 1.34, expr="worried", arm_l=26, arm_r=30)


def s08(cv):
    road(cv, sun_x=300, sun_y=440)
    oldman(cv, 720, 1560, 1.32, expr="happy", flip=True, arm_l=26, arm_r=30)
    saad(cv, 420, 1560, 1.34, expr="worried", arm_l=26, arm_r=30)


def s09(cv):
    road(cv, sun_x=310, sun_y=450)
    oldman(cv, 740, 1560, 1.32, expr="happy", flip=True, arm_l=26, arm_r=30)
    saad(cv, 400, 1560, 1.34, expr="sad", arm_l=104, arm_r=98)


# ------------------------------------------------------------------- act 2
def s10(cv):
    road(cv, sun_x=850, sun_y=450)
    oldman(cv, 720, 1560, 1.34, expr="laugh", flip=True, arm_l=110, arm_r=104)
    saad(cv, 400, 1560, 1.34, expr="sad", arm_l=26, arm_r=30)


def s11(cv):
    road(cv, sun_x=860, sun_y=460)
    oldman(cv, 740, 1560, 1.32, expr="happy", flip=True, arm_l=26, arm_r=30)
    saad(cv, 400, 1560, 1.34, expr="sad", arm_l=26, arm_r=30, crouch=0.20)


def s12(cv):
    road(cv, sun_x=860, sun_y=460)
    oldman(cv, 720, 1560, 1.34, expr="happy", flip=True, arm_l=110, arm_r=104)
    saad(cv, 420, 1560, 1.34, expr="worried", arm_l=104, arm_r=98, crouch=0.18)


def s13(cv):
    road(cv, sun_x=870, sun_y=470)
    tree(cv, 760, 1480, 560)
    oldman(cv, 620, 1540, 1.28, expr="happy", flip=True, arm_l=26, arm_r=30)
    saad(cv, 400, 1580, 1.26, expr="happy", arm_l=104, arm_r=98, crouch=0.42)


def s14(cv):
    road(cv, sun_x=870, sun_y=470)
    tree(cv, 820, 1480, 540)
    well(cv, 520, 1420, 240, 120)
    oldman(cv, 760, 1540, 1.26, expr="happy", flip=True, arm_l=110, arm_r=104)


def s15(cv):
    road(cv, sun_x=880, sun_y=480)
    tree(cv, 840, 1480, 540)
    well(cv, 520, 1420, 240, 120)
    saad(cv, 320, 1560, 1.30, expr="worried", arm_l=26, arm_r=30)


def s16(cv):
    road(cv, sun_x=880, sun_y=480)
    tree(cv, 860, 1480, 520)
    well(cv, 500, 1420, 240, 120)
    oldman(cv, 720, 1540, 1.30, expr="happy", flip=True, arm_l=110, arm_r=104)


def s17(cv):
    road(cv, sun_x=880, sun_y=490)
    tree(cv, 860, 1480, 520)
    oldman(cv, 700, 1540, 1.30, expr="happy", flip=True, arm_l=44, arm_r=30)
    saad(cv, 380, 1560, 1.32, expr="shock", arm_l=26, arm_r=30)


def s18(cv):
    road(cv, sun_x=880, sun_y=490)
    school(cv, 780, 1470, 400, 290)
    oldman(cv, 400, 1540, 1.30, expr="happy", arm_l=110, arm_r=104)


# ------------------------------------------------------------------- act 3
def s19(cv):
    road(cv, sun_x=870, sun_y=480)
    school(cv, 800, 1470, 400, 290)
    saad(cv, 400, 1560, 1.32, expr="worried", arm_l=110, arm_r=104)


def s20(cv):
    road(cv, sun_x=870, sun_y=480)
    school(cv, 820, 1470, 380, 280)
    oldman(cv, 400, 1540, 1.32, expr="happy", arm_l=44, arm_r=30)
    saad(cv, 700, 1560, 1.30, expr="worried", flip=True, arm_l=26, arm_r=30)


def s21(cv):
    road(cv, sun_x=300, sun_y=480)
    school(cv, 840, 1470, 380, 280)
    saad(cv, 400, 1560, 1.34, expr="grin", arm_l=110, arm_r=104)
    oldman(cv, 640, 1540, 1.30, expr="happy", flip=True, arm_l=26, arm_r=30)


def s22(cv):
    road(cv, sun_x=300, sun_y=490)
    school(cv, 850, 1470, 380, 280)
    saad(cv, 400, 1560, 1.34, expr="grin", arm_l=110, arm_r=104)
    oldman(cv, 680, 1540, 1.30, expr="happy", flip=True, arm_l=44, arm_r=30)


def s23(cv):
    road(cv, sun_x=310, sun_y=490)
    school(cv, 860, 1470, 360, 270)
    saad(cv, 380, 1560, 1.34, expr="happy", arm_l=26, arm_r=30)
    oldman(cv, 620, 1540, 1.28, expr="happy", flip=True, arm_l=26, arm_r=30)


def s24(cv):
    village(cv, sun_x=860, sun_y=450)
    oldman(cv, 720, 1560, 1.34, expr="grin", flip=True, arm_l=110, arm_r=104)
    saad(cv, 400, 1560, 1.34, expr="happy", arm_l=26, arm_r=30)


def s25(cv):
    village(cv, sun_x=860, sun_y=450)
    oldman(cv, 700, 1560, 1.34, expr="happy", flip=True, arm_l=26, arm_r=30)
    saad(cv, 400, 1560, 1.34, expr="grin", arm_l=110, arm_r=104)


def s26(cv):
    village(cv, sun_x=300, sun_y=450)
    oldman(cv, 760, 1560, 1.30, expr="happy", flip=True, arm_l=110, arm_r=104)
    saad(cv, 400, 1560, 1.34, expr="grin", arm_l=110, arm_r=104)


def s27(cv):
    village(cv, sun_x=850, sun_y=450)
    grandpa(cv, 400, 1560, 1.48, expr="happy", arm_l=110, arm_r=104)
    saad(cv, 720, 1560, 1.34, expr="grin", flip=True, arm_l=26, arm_r=30)


def title_bg(cv):
    road(cv, sun_x=850, sun_y=430)
    tree(cv, 820, 1480, 540)
    oldman(cv, 620, 1540, 1.30, expr="happy", flip=True, arm_l=26, arm_r=30)
    saad(cv, 380, 1560, 1.30, expr="grin", arm_l=26, arm_r=30)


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
    oldman(cv, 520, 1820, 1.5, expr="happy")


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep58/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 58)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
