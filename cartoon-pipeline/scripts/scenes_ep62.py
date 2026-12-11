#!/usr/bin/env python3
"""scenes_ep62.py - «شُغلُ كَريم» (حكايات القَرية ٦٢) — 27 plates.

Act 1 (1-6)   الحوش: كَريم بَيلعَب، وَسَلمى بَتَشتغِل            village
Act 2 (7-16)  الصُّبح: البير، السَّطلة، وَالعَجين                 village + well
Act 3 (17-27) الحوش تاني: الكَنَس، وَالكورة، وَالجَدّة            village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
from paperart import hx, shade
from scenes_ep58 import girl
from scenes_ep59 import jar, palm, village, well

WOOD = hx("#A97B4C")
TIN = hx("#9AA6A8")
TIN_D = hx("#7C888A")
WATER = hx("#7FB4C4")


# ------------------------------------------------------------------ people
def karim(cv, x, y, s=1.30, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD0B4"), vest=hx("#7C8AA0"), crouch=crouch)


def salma(cv, x, y, s=1.26, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    girl(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
         dress=hx("#E7D7C0"), crouch=crouch)


def jadda(cv, x, y, s=1.34, expr="happy", flip=False, arm_l=16, arm_r=20):
    """The grandmother: a white head scarf behind the face, a long dress."""
    hy = y - 250 * s
    lay = cv.layer((x - 180 * s, y - 430 * s, x + 180 * s, y + 30 * s))
    lay.poly([(x - 86 * s, hy - 26 * s), (x + 86 * s, hy - 26 * s),
              (x + 106 * s, y - 150 * s), (x - 106 * s, y - 150 * s)], hx("#E8E1CE"))
    lay.rr((x - 82 * s, hy - 124 * s, x + 82 * s, hy + 22 * s), 44 * s, hx("#F2ECDC"))
    lay.rr((x - 82 * s, hy - 124 * s, x + 82 * s, hy - 98 * s), 20 * s, hx("#DCD3BE"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 937)
    cv.paste(lay, shadow=dict(dx=6, dy=11, blur=13, alpha=65))
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DED3B6"), vest=hx("#9A8668"), hair=hx("#E4DECD"))


# ------------------------------------------------------------------- props
def bucket(cv, x, y_base, w=150, h=130, full=False):
    lay = cv.layer((x - w, y_base - h * 2, x + w, y_base + 20))
    lay.poly([(x - w * 0.5, y_base - h), (x + w * 0.5, y_base - h),
              (x + w * 0.36, y_base), (x - w * 0.36, y_base)], TIN)
    lay.rr((x - w * 0.52, y_base - h - 16, x + w * 0.52, y_base - h + 8), 10, TIN_D)
    lay.ell((x - w * 0.36, y_base - h - 8, x + w * 0.36, y_base - h + 4), hx("#5F6A6C"))
    if full:
        lay.ell((x - w * 0.34, y_base - h - 4, x + w * 0.34, y_base - h + 10), WATER)
    # handle
    lay.capsule((x - w * 0.5, y_base - h - 10), (x, y_base - h - h * 0.55), 6, hx("#6E5A46"))
    lay.capsule((x, y_base - h - h * 0.55), (x + w * 0.5, y_base - h - 10), 6, hx("#6E5A46"))
    lay.wobble(amp=1.0, seed=int(abs(x)) % 919)
    cv.paste(lay, shadow=dict(dx=6, dy=11, blur=12, alpha=70))


def ball(cv, x, y, r=46):
    P.ball(cv, x, y, r, hx("#C8564B"))


def broom(cv, x, y_base, h=300):
    lay = cv.layer((x - 140, y_base - h - 30, x + 140, y_base + 20))
    lay.capsule((x + 30, y_base - h), (x - 20, y_base - 40), 9, hx("#8B6A3E"))
    lay.poly([(x - 62, y_base - 46), (x + 12, y_base - 40), (x + 30, y_base), (x - 46, y_base)],
             hx("#C9A24E"))
    for i in range(5):
        lay.capsule((x - 50 + i * 15, y_base - 20), (x - 56 + i * 15, y_base + 6), 4, hx("#A9863E"))
    lay.wobble(amp=1.1, seed=101)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=11, alpha=65))


def dough(cv, x, y_base, w=250, h=90):
    lay = cv.layer((x - w, y_base - h * 2, x + w, y_base + 20))
    lay.rr((x - w * 0.5, y_base - h, x + w * 0.5, y_base), 18, hx("#C89A6A"))
    lay.ell((x - w * 0.44, y_base - h - 22, x + w * 0.44, y_base - h + 18), hx("#EFE0BE"))
    lay.ell((x - w * 0.30, y_base - h - 14, x + w * 0.10, y_base - h + 10), hx("#F7EBD2"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 907)
    cv.paste(lay, shadow=dict(dx=6, dy=11, blur=12, alpha=65))


# ------------------------------------------------------------------- act 1
def s01(cv):
    village(cv)
    karim(cv, 400, 1560, 1.30, expr="happy", arm_l=26, arm_r=30)
    salma(cv, 720, 1560, 1.24, expr="happy", flip=True, arm_l=26, arm_r=30)


def s02(cv):
    village(cv, sun_x=860, sun_y=450)
    karim(cv, 380, 1560, 1.30, expr="grin", arm_l=100, arm_r=94)
    ball(cv, 640, 1150, 44)
    salma(cv, 840, 1570, 1.22, expr="sad", flip=True, arm_l=44, arm_r=30)


def s03(cv):
    village(cv, sun_x=860, sun_y=450)
    salma(cv, 420, 1560, 1.24, expr="sad", arm_l=44, arm_r=30)
    bucket(cv, 700, 1600, 140, 120, full=True)
    karim(cv, 900, 1580, 1.16, expr="grin", flip=True, arm_l=100, arm_r=94)


def s04(cv):
    village(cv)
    jadda(cv, 760, 1560, 1.34, expr="worried", flip=True, arm_l=44, arm_r=30)
    karim(cv, 380, 1560, 1.28, expr="happy", arm_l=26, arm_r=30)


def s05(cv):
    village(cv)
    jadda(cv, 760, 1560, 1.34, expr="sad", flip=True, arm_l=44, arm_r=30)
    karim(cv, 380, 1560, 1.28, expr="grin", arm_l=100, arm_r=94)


def s06(cv):
    village(cv)
    jadda(cv, 380, 1560, 1.36, expr="grin", arm_l=110, arm_r=104)
    karim(cv, 760, 1560, 1.28, expr="shock", flip=True, arm_l=26, arm_r=30)


# ------------------------------------------------------------------- act 2
def s07(cv):
    village(cv, sun_x=300, sun_y=430)
    jadda(cv, 720, 1560, 1.34, expr="happy", flip=True, arm_l=44, arm_r=30)
    karim(cv, 400, 1560, 1.26, expr="sad", arm_l=26, arm_r=30, crouch=0.18)


def s08(cv):
    village(cv, sun_x=300, sun_y=440)
    jadda(cv, 700, 1560, 1.34, expr="happy", flip=True, arm_l=44, arm_r=30)
    bucket(cv, 420, 1600, 150, 125)
    karim(cv, 240, 1580, 1.18, expr="worried", arm_l=26, arm_r=30)


def s09(cv):
    village(cv, sun_x=300, sun_y=440)
    jadda(cv, 720, 1560, 1.34, expr="sad", flip=True, arm_l=26, arm_r=30)
    bucket(cv, 400, 1600, 150, 125)
    karim(cv, 560, 1580, 1.22, expr="sad", arm_l=26, arm_r=30, crouch=0.14)


def s10(cv):
    village(cv, sun_x=300, sun_y=450)
    jadda(cv, 720, 1560, 1.34, expr="happy", flip=True, arm_l=110, arm_r=104)
    bucket(cv, 400, 1600, 150, 125)
    karim(cv, 240, 1580, 1.18, expr="worried", arm_l=44, arm_r=30)


def s11(cv):
    village(cv, sun_x=860, sun_y=460)
    well(cv, 760, 1440, 250, 128)
    jadda(cv, 420, 1540, 1.28, expr="happy", arm_l=44, arm_r=30)
    karim(cv, 620, 1560, 1.16, expr="sad", flip=True, arm_l=26, arm_r=30, crouch=0.12)


def s12(cv):
    village(cv, sun_x=860, sun_y=460)
    well(cv, 780, 1440, 250, 128)
    bucket(cv, 560, 1600, 150, 128, full=True)
    karim(cv, 340, 1560, 1.20, expr="happy", arm_l=100, arm_r=94)


def s13(cv):
    village(cv, sun_x=860, sun_y=470)
    karim(cv, 480, 1560, 1.26, expr="worried", arm_l=100, arm_r=94)
    bucket(cv, 700, 1600, 140, 120, full=True)
    P.dust(cv, 760, 1640, 90, hx("#CFE0E4"), 120, seed=9)


def s14(cv):
    village(cv, sun_x=860, sun_y=470)
    karim(cv, 520, 1560, 1.28, expr="laugh", arm_l=110, arm_r=104)
    bucket(cv, 760, 1600, 140, 120, full=True)


def s15(cv):
    village(cv)
    salma(cv, 720, 1560, 1.24, expr="happy", flip=True, arm_l=44, arm_r=30)
    dough(cv, 400, 1600, 240, 86)


def s16(cv):
    village(cv)
    salma(cv, 380, 1560, 1.26, expr="grin", arm_l=110, arm_r=104)
    karim(cv, 760, 1560, 1.26, expr="happy", flip=True, arm_l=26, arm_r=30)
    bucket(cv, 940, 1600, 130, 110, full=True)


# ------------------------------------------------------------------- act 3
def s17(cv):
    village(cv, sun_x=300, sun_y=450)
    karim(cv, 520, 1560, 1.30, expr="grin", arm_l=110, arm_r=104)


def s18(cv):
    village(cv, sun_x=300, sun_y=450)
    broom(cv, 720, 1600, 300)
    karim(cv, 420, 1560, 1.28, expr="happy", arm_l=100, arm_r=94)


def s19(cv):
    village(cv)
    jadda(cv, 760, 1560, 1.34, expr="shock", flip=True, arm_l=44, arm_r=30)
    karim(cv, 380, 1560, 1.28, expr="grin", arm_l=26, arm_r=30)


def s20(cv):
    village(cv)
    jadda(cv, 760, 1560, 1.34, expr="happy", flip=True, arm_l=44, arm_r=30)
    karim(cv, 380, 1560, 1.28, expr="happy", arm_l=110, arm_r=104)


def s21(cv):
    village(cv, sun_x=860, sun_y=450)
    jadda(cv, 740, 1560, 1.36, expr="grin", flip=True, arm_l=110, arm_r=104)
    karim(cv, 360, 1560, 1.28, expr="happy", arm_l=26, arm_r=30)


def s22(cv):
    village(cv, sun_x=860, sun_y=450)
    salma(cv, 700, 1560, 1.24, expr="happy", flip=True, arm_l=44, arm_r=30)
    karim(cv, 400, 1560, 1.28, expr="happy", arm_l=44, arm_r=30)
    bucket(cv, 900, 1600, 130, 110)


def s23(cv):
    village(cv, sun_x=300, sun_y=450)
    karim(cv, 420, 1560, 1.28, expr="grin", arm_l=100, arm_r=94)
    ball(cv, 680, 1200, 44)
    F.boy(cv, 820, 1570, s=1.14, expr="happy", flip=True, arm_l=44, arm_r=30,
          dress=hx("#D6C8AA"), vest=hx("#8A6A50"))


def s24(cv):
    village(cv, sun_x=300, sun_y=450)
    karim(cv, 420, 1560, 1.28, expr="worried", arm_l=26, arm_r=30)
    F.boy(cv, 700, 1570, s=1.14, expr="happy", flip=True, arm_l=44, arm_r=30,
          dress=hx("#D6C8AA"), vest=hx("#7C8AA0"))


def s25(cv):
    village(cv, sun_x=300, sun_y=450)
    karim(cv, 520, 1560, 1.28, expr="happy", arm_l=110, arm_r=104)
    F.boy(cv, 820, 1570, s=1.14, expr="shock", flip=True, arm_l=26, arm_r=30,
          dress=hx("#D6C8AA"), vest=hx("#8A6A50"))


def s26(cv):
    village(cv)
    karim(cv, 480, 1560, 1.28, expr="happy", arm_l=100, arm_r=94)
    bucket(cv, 720, 1600, 140, 120, full=True)


def s27(cv):
    village(cv)
    jadda(cv, 720, 1560, 1.36, expr="grin", flip=True, arm_l=110, arm_r=104)
    karim(cv, 380, 1560, 1.28, expr="grin", arm_l=110, arm_r=104)


def title_bg(cv):
    village(cv, sun_x=850, sun_y=430)
    jadda(cv, 700, 1560, 1.32, expr="happy", flip=True, arm_l=44, arm_r=30)
    karim(cv, 420, 1560, 1.26, expr="happy", arm_l=100, arm_r=94)
    bucket(cv, 900, 1600, 130, 110)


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
    karim(cv, 460, 1830, 1.40, expr="happy", arm_l=100, arm_r=94)
    bucket(cv, 720, 1840, 140, 120, full=True)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep62/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 62)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
