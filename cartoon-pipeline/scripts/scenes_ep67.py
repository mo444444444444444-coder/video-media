#!/usr/bin/env python3
"""scenes_ep67.py - «الشُّغل الصَّح» (حكايات القَرية ٦٧) — 27 plates.

Act 1 (1-6)   جِنينة عَمّ فَتحي: السَّقي وَالتَّقصير                  village + garden
Act 2 (7-16)  رُجوع عَمّ فَتحي: الزَّرع أَصفَر                           garden + neighbour
Act 3 (17-27) التَّصلِيح: الزَّرع رَجَع أَخضَر                            garden green
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
from paperart import hx, shade
from scenes_ep58 import girl
from scenes_ep59 import umm, village, palm, jar, well

WOOD = hx("#A97B4C")
TIN = hx("#9AA6A8")
TIN_D = hx("#7C888A")
WATER = hx("#8FBECB")
GREEN = hx("#5B8C63")
GREEN_D = hx("#4A7A54")
DRY = hx("#C2A54E")
DRY_D = hx("#A98C3E")
SOIL = hx("#9A7550")


# ------------------------------------------------------------------ people
def hussein(cv, x, y, s=1.26, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD0B4"), vest=hx("#6E8A6A"), crouch=crouch)


def fat_hi(cv, x, y, s=1.50, expr="happy", flip=False, arm_l=16, arm_r=20):
    """The neighbour, Uncle Fathy: tall, a grey moustache, a brown vest."""
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#E4D6B8"), vest=hx("#7A6248"), hair=hx("#CFC8B8"))
    lay = cv.layer((x - 170 * s, y - 420 * s, x + 170 * s, y + 30 * s))
    hy = y - 250 * s
    lay.rr((x - 22 * s, hy - 52 * s, x + 22 * s, hy - 41 * s), 5 * s, hx("#8A7A66"))
    lay.wobble(amp=1.0, seed=int(abs(x)) % 887)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=55))


# ------------------------------------------------------------------- props
def can(cv, x, y_base, w=150, h=130, water=True):
    """A watering can."""
    lay = cv.layer((x - w, y_base - h * 2, x + w, y_base + 20))
    lay.rr((x - w * 0.34, y_base - h, x + w * 0.34, y_base), 16, TIN)
    lay.capsule((x + w * 0.30, y_base - h * 0.72), (x + w * 0.80, y_base - h * 1.20), 10, TIN_D)
    lay.ell((x + w * 0.72, y_base - h * 1.34, x + w * 0.94, y_base - h * 1.10), TIN_D)
    lay.capsule((x - w * 0.30, y_base - h * 1.02), (x, y_base - h * 1.46), 8, TIN_D)
    lay.capsule((x, y_base - h * 1.46), (x + w * 0.30, y_base - h * 1.02), 8, TIN_D)
    if water:
        for i in range(4):
            lay.capsule((x + w * 0.80 + i * 10, y_base - h * 1.10),
                        (x + w * 0.66 + i * 12, y_base - h * 0.30), 3, WATER)
    lay.wobble(amp=1.0, seed=int(abs(x)) % 859)
    cv.paste(lay, shadow=dict(dx=6, dy=11, blur=12, alpha=70))


def garden(cv, rows=3, x0=140, x1=940, y0=1480, dry=False, flowers=False):
    """Rows of little plants on soil; dry ones go yellow."""
    import math
    for r in range(rows):
        yy = y0 + r * 62
        lay = cv.layer((0, yy - 120, 1080, yy + 40))
        lay.rr((x0 - 30, yy - 16, x1 + 30, yy + 26), 12, SOIL)
        n = 7
        for i in range(n):
            px = x0 + (x1 - x0) * i / (n - 1)
            h = 74 - r * 8
            col = DRY_D if dry else GREEN_D
            lay.capsule((px, yy + 6), (px, yy - h), 5, col)
            for sd in (-1, 1):
                lay.ell((px + sd * 16 - 20, yy - h - 6, px + sd * 16 + 20, yy - h + 26),
                        DRY if dry else GREEN)
            if flowers and not dry and i % 3 == 1:
                lay.ell((px - 12, yy - h - 26, px + 12, yy - h - 2), hx("#D9714F"))
        lay.wobble(amp=1.0, seed=151 + r)
        cv.paste(lay, shadow=dict(dx=5, dy=10, blur=11, alpha=55))


def wall(cv):
    """A low garden wall behind the rows."""
    lay = cv.layer((0, 1250, 1080, 1500))
    lay.rr((-40, 1290, 1120, 1420), 16, hx("#C4A77E"))
    for i in range(9):
        lay.rr((-20 + i * 128, 1272, 78 + i * 128, 1300), 8, hx("#D2B78E"))
    lay.wobble(amp=1.2, seed=157)
    cv.paste(lay, shadow=dict(dx=7, dy=13, blur=14, alpha=70))


def yard(cv, sun_x=850, sun_y=430, dry=False, flowers=False):
    village(cv, sun_x=sun_x, sun_y=sun_y)
    garden(cv, 2, 120, 960, 1500, dry=dry, flowers=flowers)


# ------------------------------------------------------------------- act 1
def s01(cv):
    village(cv)
    hussein(cv, 460, 1560, 1.26, expr="happy", arm_l=26, arm_r=30)


def s02(cv):
    village(cv)
    fat_hi(cv, 720, 1560, 1.44, expr="happy", flip=True, arm_l=44, arm_r=30)
    hussein(cv, 380, 1560, 1.24, expr="happy", arm_l=26, arm_r=30)


def s03(cv):
    village(cv)
    fat_hi(cv, 720, 1560, 1.44, expr="happy", flip=True, arm_l=110, arm_r=104)
    hussein(cv, 380, 1560, 1.24, expr="grin", arm_l=110, arm_r=104)


def s04(cv):
    yard(cv)
    hussein(cv, 420, 1560, 1.24, expr="happy", arm_l=100, arm_r=94)
    can(cv, 760, 1600, 140, 120)


def s05(cv):
    yard(cv, sun_x=860, sun_y=450)
    hussein(cv, 420, 1560, 1.24, expr="happy", arm_l=44, arm_r=30)
    can(cv, 760, 1600, 130, 110)


def s06(cv):
    yard(cv, sun_x=300, sun_y=460)
    hussein(cv, 480, 1560, 1.24, expr="happy", arm_l=26, arm_r=30)
    can(cv, 760, 1600, 130, 110, water=False)


# ------------------------------------------------------------------- act 2
def s07(cv):
    yard(cv, sun_x=300, sun_y=460, dry=True)
    fat_hi(cv, 720, 1560, 1.42, expr="worried", flip=True, arm_l=44, arm_r=30)


def s08(cv):
    yard(cv, sun_x=860, sun_y=450, dry=True)
    fat_hi(cv, 740, 1560, 1.42, expr="sad", flip=True, arm_l=110, arm_r=104)


def s09(cv):
    yard(cv, sun_x=860, sun_y=450, dry=True)
    fat_hi(cv, 740, 1560, 1.42, expr="sad", flip=True, arm_l=44, arm_r=30)
    hussein(cv, 360, 1560, 1.22, expr="sorry", arm_l=26, arm_r=30)


def s10(cv):
    yard(cv, sun_x=860, sun_y=450, dry=True)
    fat_hi(cv, 720, 1560, 1.42, expr="worried", flip=True, arm_l=44, arm_r=30)
    hussein(cv, 360, 1560, 1.22, expr="sorry", arm_l=44, arm_r=30)


def s11(cv):
    yard(cv, sun_x=300, sun_y=450, dry=True)
    fat_hi(cv, 720, 1560, 1.42, expr="sad", flip=True, arm_l=44, arm_r=30)
    hussein(cv, 360, 1560, 1.22, expr="sorry", arm_l=26, arm_r=30)


def s12(cv):
    yard(cv, sun_x=300, sun_y=450, dry=True)
    fat_hi(cv, 720, 1560, 1.42, expr="sad", flip=True, arm_l=26, arm_r=30)
    hussein(cv, 360, 1560, 1.22, expr="sorry", arm_l=26, arm_r=30, crouch=0.16)


def s13(cv):
    yard(cv, sun_x=300, sun_y=450, dry=True)
    fat_hi(cv, 720, 1560, 1.42, expr="worried", flip=True, arm_l=44, arm_r=30)
    hussein(cv, 360, 1560, 1.22, expr="sad", arm_l=44, arm_r=30)


def s14(cv):
    yard(cv, sun_x=300, sun_y=450, dry=True)
    fat_hi(cv, 720, 1560, 1.42, expr="sad", flip=True, arm_l=110, arm_r=104)
    hussein(cv, 360, 1560, 1.22, expr="shock", arm_l=26, arm_r=30)


def s15(cv):
    yard(cv, sun_x=300, sun_y=450, dry=True)
    fat_hi(cv, 740, 1560, 1.42, expr="sad", flip=True, arm_l=26, arm_r=30)
    hussein(cv, 360, 1560, 1.22, expr="sorry", arm_l=26, arm_r=30, crouch=0.14)


def s16(cv):
    yard(cv, sun_x=300, sun_y=450, dry=True)
    fat_hi(cv, 740, 1560, 1.42, expr="worried", flip=True, arm_l=44, arm_r=30)
    hussein(cv, 360, 1560, 1.22, expr="sorry", arm_l=44, arm_r=30)


# ------------------------------------------------------------------- act 3
def s17(cv):
    yard(cv, sun_x=860, sun_y=450, dry=True)
    hussein(cv, 420, 1560, 1.24, expr="happy", arm_l=100, arm_r=94)
    can(cv, 760, 1600, 140, 120)


def s18(cv):
    yard(cv, sun_x=860, sun_y=450)
    hussein(cv, 420, 1560, 1.24, expr="happy", arm_l=44, arm_r=30)
    can(cv, 780, 1600, 130, 110)


def s19(cv):
    yard(cv, sun_x=300, sun_y=450, flowers=True)
    hussein(cv, 480, 1560, 1.24, expr="grin", arm_l=110, arm_r=104)


def s20(cv):
    yard(cv, sun_x=300, sun_y=450, flowers=True)
    fat_hi(cv, 720, 1560, 1.42, expr="grin", flip=True, arm_l=110, arm_r=104)
    hussein(cv, 360, 1560, 1.22, expr="happy", arm_l=26, arm_r=30)


def s21(cv):
    yard(cv, sun_x=300, sun_y=450, flowers=True)
    fat_hi(cv, 720, 1560, 1.42, expr="happy", flip=True, arm_l=44, arm_r=30)
    hussein(cv, 360, 1560, 1.22, expr="happy", arm_l=44, arm_r=30)


def s22(cv):
    village(cv, sun_x=860, sun_y=450)
    fat_hi(cv, 700, 1560, 1.42, expr="happy", flip=True, arm_l=44, arm_r=30)
    hussein(cv, 380, 1560, 1.22, expr="happy", arm_l=26, arm_r=30)


def s23(cv):
    village(cv, sun_x=860, sun_y=450)
    fat_hi(cv, 700, 1560, 1.42, expr="happy", flip=True, arm_l=110, arm_r=104)
    hussein(cv, 380, 1560, 1.22, expr="happy", arm_l=26, arm_r=30)


def s24(cv):
    village(cv, sun_x=860, sun_y=450)
    fat_hi(cv, 700, 1560, 1.42, expr="grin", flip=True, arm_l=44, arm_r=30)
    hussein(cv, 380, 1560, 1.22, expr="grin", arm_l=110, arm_r=104)


def s25(cv):
    yard(cv, sun_x=300, sun_y=450, flowers=True)
    hussein(cv, 480, 1560, 1.24, expr="happy", arm_l=44, arm_r=30)
    can(cv, 800, 1600, 130, 110)


def s26(cv):
    yard(cv, sun_x=300, sun_y=450, flowers=True)
    fat_hi(cv, 720, 1560, 1.42, expr="grin", flip=True, arm_l=110, arm_r=104)
    hussein(cv, 360, 1560, 1.22, expr="happy", arm_l=26, arm_r=30)


def s27(cv):
    yard(cv, sun_x=300, sun_y=450, flowers=True)
    fat_hi(cv, 720, 1560, 1.42, expr="happy", flip=True, arm_l=110, arm_r=104)
    hussein(cv, 360, 1560, 1.22, expr="happy", arm_l=26, arm_r=30)


def title_bg(cv):
    yard(cv, sun_x=850, sun_y=430, flowers=True)
    fat_hi(cv, 700, 1560, 1.34, expr="happy", flip=True, arm_l=44, arm_r=30)
    hussein(cv, 400, 1560, 1.20, expr="happy", arm_l=100, arm_r=94)
    can(cv, 920, 1600, 120, 100)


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
    hussein(cv, 460, 1830, 1.36, expr="happy", arm_l=44, arm_r=30)
    can(cv, 760, 1840, 130, 110)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep67/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 67)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
