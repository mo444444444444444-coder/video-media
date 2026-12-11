#!/usr/bin/env python3
"""scenes_ep60.py - «كِلمةُ آسِف» (حكايات القَرية ٦٠) — 27 plates.

Act 1 (1-10)   الحوش: الكورة، وَالجَرَّة اللي اتكَسَرَت          village + jar
Act 2 (11-20)  البَيت (المَطبخ) ثُمَّ الحوش: القَرار وَالاعتِذار    K.kitchen + village
Act 3 (21-27)  تَصلِيح الجَرَّة، وَالكِلمة السَّهلة                 village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
from paperart import hx, shade
from scenes_ep59 import jar, umm, palm, road, village

WOOD = hx("#A97B4C")
CLAY = hx("#C08A5C")
GREY = hx("#CFC8B8")
GINGER = hx("#B58B5E")


# ------------------------------------------------------------------ people
def tariq(cv, x, y, s=1.34, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#D9CBB0"), vest=hx("#7C8AA0"), crouch=crouch)


def amm(cv, x, y, s=1.48, expr="happy", flip=False, arm_l=16, arm_r=20):
    """Uncle Salim, the neighbour: grey hair, a short beard, a brown galabeya."""
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#EADFC4"), vest=hx("#8A6A50"), hair=GREY)
    lay = cv.layer((x - 160 * s, y - 400 * s, x + 160 * s, y + 30 * s))
    lay.ell((x - 22 * s, y - 218 * s, x + 22 * s, y - 182 * s), hx("#D8D0BE"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 967)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=60))


def kid(cv, x, y, s=1.24, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD0B4"), vest=hx("#8A7A5E"))


# ------------------------------------------------------------------- props
def ball(cv, x, y, r=44):
    P.ball(cv, x, y, r, hx("#C8564B"))


def shards(cv, x, y, n=5, size=42):
    P.shards(cv, x, y, n, size, hx("#A2714A"), seed=13)


def curtain(cv, x, y_top, w=420, h=520):
    P.curtain(cv, x, y_top, w, h, hx("#B0604E"))


def home(cv, night=False):
    K.kitchen(cv, night=night, jar_present=False, jars=2, table_shift=40)


def bench(cv, x, y_base, w=300, h=90):
    P.bench(cv, x, y_base, w, h, WOOD)


# ------------------------------------------------------------------- act 1
def s01(cv):
    village(cv)
    tariq(cv, 520, 1560, 1.34, expr="happy", arm_l=100, arm_r=94)
    ball(cv, 800, 1180, 46)


def s02(cv):
    village(cv)
    jar(cv, 740, 1600, 250, 230)
    tariq(cv, 420, 1560, 1.34, expr="happy", arm_l=26, arm_r=30)


def s03(cv):
    village(cv, sun_x=860, sun_y=450)
    jar(cv, 700, 1600, 240, 220)
    ball(cv, 560, 1200, 44)
    tariq(cv, 360, 1560, 1.34, expr="shock", arm_l=100, arm_r=94)


def s04(cv):
    village(cv, sun_x=860, sun_y=450)
    jar(cv, 720, 1600, 220, 210, hx("#B8845A"))
    shards(cv, 760, 1620, 5, 46)
    tariq(cv, 360, 1560, 1.34, expr="shock", arm_l=26, arm_r=30)


def s05(cv):
    village(cv, sun_x=860, sun_y=450)
    shards(cv, 740, 1620, 5, 44)
    tariq(cv, 480, 1560, 1.34, expr="worried", arm_l=44, arm_r=30)


def s06(cv):
    village(cv, sun_x=300, sun_y=460)
    jar(cv, 880, 1600, 250, 230)
    shards(cv, 660, 1620, 4, 40)
    tariq(cv, 420, 1560, 1.34, expr="worried", arm_l=100, arm_r=94, crouch=0.22)


def s07(cv):
    village(cv)
    amm(cv, 760, 1560, 1.44, expr="worried", flip=True, arm_l=26, arm_r=30)
    tariq(cv, 400, 1560, 1.30, expr="worried", arm_l=26, arm_r=30)


def s08(cv):
    village(cv)
    amm(cv, 740, 1560, 1.46, expr="sad", flip=True, arm_l=110, arm_r=104)
    tariq(cv, 380, 1560, 1.30, expr="sorry", arm_l=26, arm_r=30, crouch=0.10)


# ------------------------------------------------------------------- act 2
def s09(cv):
    village(cv)
    amm(cv, 780, 1560, 1.44, expr="sad", flip=True, arm_l=44, arm_r=30)
    tariq(cv, 420, 1560, 1.30, expr="sorry", arm_l=26, arm_r=30)


def s10(cv):
    village(cv, sun_x=300, sun_y=460)
    amm(cv, 760, 1560, 1.42, expr="happy", flip=True, arm_l=44, arm_r=30)
    tariq(cv, 400, 1560, 1.30, expr="sorry", arm_l=26, arm_r=30)


def s11(cv):
    home(cv)
    tariq(cv, 560, 1560, 1.30, expr="sad", arm_l=26, arm_r=30, crouch=0.34)


def s12(cv):
    home(cv)
    umm(cv, 400, 1560, 1.40, expr="worried", arm_l=44, arm_r=30)
    tariq(cv, 720, 1560, 1.30, expr="sorry", flip=True, arm_l=26, arm_r=30)


def s13(cv):
    home(cv)
    umm(cv, 400, 1560, 1.40, expr="worried", arm_l=44, arm_r=30)
    tariq(cv, 740, 1560, 1.30, expr="sad", flip=True, arm_l=26, arm_r=30)


def s14(cv):
    home(cv)
    umm(cv, 380, 1560, 1.42, expr="sad", arm_l=44, arm_r=30)
    tariq(cv, 740, 1560, 1.30, expr="sorry", flip=True, arm_l=26, arm_r=30, crouch=0.12)


def s15(cv):
    home(cv)
    umm(cv, 380, 1560, 1.42, expr="happy", arm_l=44, arm_r=30)
    tariq(cv, 740, 1560, 1.30, expr="shock", flip=True, arm_l=26, arm_r=30)


def s16(cv):
    village(cv, sun_x=860, sun_y=450)
    tariq(cv, 520, 1560, 1.32, expr="happy", arm_l=26, arm_r=30)


def s17(cv):
    village(cv, sun_x=860, sun_y=450)
    amm(cv, 760, 1560, 1.44, expr="worried", flip=True, arm_l=26, arm_r=30)
    tariq(cv, 400, 1560, 1.32, expr="sorry", arm_l=44, arm_r=30)


def s18(cv):
    village(cv)
    amm(cv, 740, 1560, 1.46, expr="happy", flip=True, arm_l=44, arm_r=30)
    tariq(cv, 400, 1560, 1.32, expr="sorry", arm_l=26, arm_r=30)


def s19(cv):
    village(cv)
    amm(cv, 760, 1560, 1.44, expr="happy", flip=True, arm_l=26, arm_r=30)
    tariq(cv, 400, 1560, 1.32, expr="happy", arm_l=110, arm_r=104)


def s20(cv):
    village(cv, sun_x=300, sun_y=460)
    amm(cv, 740, 1560, 1.46, expr="grin", flip=True, arm_l=110, arm_r=104)
    tariq(cv, 400, 1560, 1.32, expr="happy", arm_l=26, arm_r=30)


# ------------------------------------------------------------------- act 3
def s21(cv):
    village(cv, sun_x=860, sun_y=450)
    amm(cv, 760, 1560, 1.42, expr="happy", flip=True, arm_l=26, arm_r=30)
    tariq(cv, 400, 1560, 1.30, expr="happy", arm_l=100, arm_r=94)
    shards(cv, 580, 1620, 4, 40)


def s22(cv):
    village(cv, sun_x=860, sun_y=450)
    amm(cv, 780, 1560, 1.40, expr="happy", flip=True, arm_l=44, arm_r=30)
    tariq(cv, 420, 1560, 1.28, expr="happy", arm_l=100, arm_r=94)
    shards(cv, 600, 1640, 4, 40)


def s23(cv):
    village(cv, sun_x=860, sun_y=450)
    jar(cv, 720, 1600, 230, 215)
    shards(cv, 720, 1620, 3, 34)
    amm(cv, 400, 1560, 1.38, expr="happy", arm_l=44, arm_r=30)
    tariq(cv, 940, 1580, 1.18, expr="happy", flip=True, arm_l=100, arm_r=94)


def s24(cv):
    village(cv, sun_x=300, sun_y=460)
    jar(cv, 700, 1600, 240, 220)
    amm(cv, 400, 1560, 1.40, expr="grin", arm_l=110, arm_r=104)
    tariq(cv, 940, 1580, 1.18, expr="happy", flip=True, arm_l=26, arm_r=30)


def s25(cv):
    village(cv)
    jar(cv, 720, 1600, 240, 220)
    amm(cv, 400, 1560, 1.44, expr="grin", arm_l=44, arm_r=30)


def s26(cv):
    village(cv, sun_x=860, sun_y=450)
    jar(cv, 900, 1600, 200, 190)
    amm(cv, 700, 1560, 1.40, expr="happy", flip=True, arm_l=26, arm_r=30)
    tariq(cv, 360, 1560, 1.32, expr="sorry", arm_l=26, arm_r=30)


def s27(cv):
    village(cv, sun_x=300, sun_y=460)
    jar(cv, 880, 1600, 210, 200)
    amm(cv, 620, 1560, 1.44, expr="happy", flip=True, arm_l=110, arm_r=104)
    tariq(cv, 320, 1560, 1.32, expr="grin", arm_l=110, arm_r=104)


def title_bg(cv):
    village(cv, sun_x=850, sun_y=430)
    jar(cv, 800, 1600, 240, 220)
    tariq(cv, 420, 1560, 1.30, expr="happy", arm_l=44, arm_r=30)
    amm(cv, 620, 1560, 1.34, expr="happy", flip=True, arm_l=26, arm_r=30)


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
    jar(cv, 820, 1830, 220, 205)
    tariq(cv, 440, 1830, 1.42, expr="happy", arm_l=44, arm_r=30)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep60/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 60)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
