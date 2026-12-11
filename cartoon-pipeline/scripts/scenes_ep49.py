#!/usr/bin/env python3
"""scenes_ep49.py - «العَنزَةُ اللي ضاعَت» (حكايات القرية ٤٩) — 27 plates.

Act 1 (1-9)   البيت والطَّريق لِلمَرعى: الحَبل بَيِنفَكّ     garden() + path()
Act 2 (10-18) الدَّوران في الحَقل، ثُمَّ الشَّجَرَة الكَبيرة   D.field + D.forest_oasis
Act 3 (19-27) الرُّجوع، والاعتِذار لِلجَدّ                    path() + garden()
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade

FUR = hx("#EFE6D2")
FUR_D = hx("#D9CCB2")
HORN = hx("#B9A98C")
HOOF = hx("#6B5A48")
ROPE = hx("#8B6A3E")
DRESS_G = hx("#E7D7C0")
BRAID = hx("#3B2A22")
RIBBON = hx("#C8564B")
LEAF = hx("#6E9A5C")


# ------------------------------------------------------------------ helpers
def girl(cv, x, y, s=1.0, arm_l=16, arm_r=20, expr="happy", flip=False,
         dress=None, crouch=0.0, head_tilt=0.0):
    d = dress or DRESS_G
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
        lay.ell((bx - r, cy - r, bx + r, cy + r), BRAID)
    bx = x + (56 * f) * s
    lay.ell((bx - 12 * s, y - 244 * s, bx + 12 * s, y - 220 * s), RIBBON)
    lay.wobble(amp=1.2, seed=int(abs(x)) % 997)
    cv.paste(lay, shadow=dict(dx=7, dy=12, blur=14, alpha=80))


def grandpa(cv, x, y, s=1.5, expr="happy", flip=False, arm_l=16, arm_r=20):
    """The grandfather: white hair, white galabeya, a cloth cap."""
    GREY = hx("#D9D3C6")
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#F2EBD8"), vest=hx("#9A8668"), hair=GREY)
    lay = cv.layer((x - 150 * s, y - 380 * s, x + 150 * s, y + 30 * s))
    hy = y - 250 * s
    lay.rr((x - 58 * s, hy - 96 * s, x + 58 * s, hy - 34 * s), 26 * s, hx("#EFE9DA"))
    lay.rr((x - 58 * s, hy - 66 * s, x + 58 * s, hy - 48 * s), 10 * s, hx("#CFC4AC"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 983)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=60))


def friend(cv, x, y, s=1.4, expr="grin", flip=False, arm_l=16, arm_r=20, dress=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=dress or hx("#E2C9A6"), vest=hx("#8A6A50"))


def goat(cv, x, y, s=1.0, flip=False, expr="happy", graze=False, rope_from=None):
    """A small paper goat. (x,y) = hooves on the ground."""
    f = -1 if flip else 1
    lay = cv.layer((x - 260 * s, y - 300 * s, x + 260 * s, y + 24 * s))
    # legs
    for sd in (-1, 1):
        for dx in (-64, 42):
            lx = x + dx * s
            lay.capsule((lx, y - 110 * s), (lx + sd * 4 * s, y - 8 * s), 15 * s, FUR_D)
            lay.rr((lx - 13 * s, y - 16 * s, lx + 15 * s, y + 2 * s), 6 * s, HOOF)
    # body
    lay.ell((x - 110 * s, y - 210 * s, x + 96 * s, y - 88 * s), FUR)
    lay.ell((x - 96 * s, y - 196 * s, x + 60 * s, y - 110 * s), shade(FUR, 1.05))
    # tail
    lay.capsule((x + 92 * s, y - 176 * s), (x + 128 * s, y - 214 * s), 11 * s, FUR_D)
    # neck + head
    nx = x - 96 * s
    ny = y - 208 * s
    lay.capsule((nx + 18 * s, ny + 30 * s), (nx - 10 * s, ny - 26 * s), 34 * s, FUR)
    hcx = nx - 24 * s
    hcy = ny - 44 * s + (26 * s if graze else 0)
    lay.ell((hcx - 40 * s, hcy - 34 * s, hcx + 34 * s, hcy + 30 * s), FUR)
    lay.ell((hcx - 46 * s, hcy + 4 * s, hcx + 6 * s, hcy + 30 * s), shade(FUR, 0.97))
    # ears + horns
    lay.poly([(hcx + 6 * s, hcy - 26 * s), (hcx + 46 * s, hcy - 40 * s),
              (hcx + 22 * s, hcy - 4 * s)], FUR_D)
    lay.capsule((hcx - 6 * s, hcy - 30 * s), (hcx - 22 * s, hcy - 62 * s), 9 * s, HORN)
    lay.capsule((hcx + 12 * s, hcy - 30 * s), (hcx + 2 * s, hcy - 64 * s), 8 * s, HORN)
    # face
    lay.ell((hcx - 26 * s, hcy - 10 * s, hcx - 12 * s, hcy + 6 * s), (54, 44, 38))
    lay.ell((hcx - 40 * s, hcy + 16 * s, hcx - 18 * s, hcy + 30 * s), shade(FUR, 0.9))
    if expr == "sad":
        lay.capsule((hcx - 22 * s, hcy + 12 * s), (hcx - 6 * s, hcy + 16 * s), 3 * s, (120, 96, 78))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 991)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=13, alpha=80))
    if rope_from:
        rx, ry = rope_from
        lay2 = cv.layer((min(rx, hcx) - 40, min(ry, hcy) - 60, max(rx, hcx) + 60, max(ry, hcy) + 60))
        lay2.capsule((hcx - 6 * s, hcy + 20 * s), (rx, ry), 5, ROPE)
        lay2.wobble(amp=1.4, seed=7)
        cv.paste(lay2)


def rope_end(cv, x0, y0, x1, y1, w=8):
    lay = cv.layer((min(x0, x1) - 40, min(y0, y1) - 40, max(x0, x1) + 40, max(y0, y1) + 40))
    lay.capsule((x0, y0), (x1, y1), w, ROPE)
    lay.wobble(amp=1.6, seed=11)
    cv.paste(lay)


def leash(cv, gx, gy, gs, hx_, hy_):
    """Lead rope from a hand at (hx_,hy_) to the goat's neck."""
    nx = gx - 118 * gs
    ny = gy - 248 * gs
    rope_end(cv, hx_, hy_, nx, ny, w=8)


def tree(cv, x, y_base, h=560):
    D.tree_simple(cv, x, y_base, h)


def footprints(cv, x, y, n=4, dx=46, dy=-18):
    for i in range(n):
        fx = x + i * dx
        fy = y + i * dy
        lay = cv.layer((fx - 40, fy - 40, fx + 40, fy + 40))
        lay.ell((fx - 15, fy - 9, fx + 15, fy + 9), hx("#9C7A52"))
        lay.ell((fx - 9, fy - 5, fx + 9, fy + 5), hx("#7E6242"))
        lay.wobble(amp=1.0, seed=13 + i)
        cv.paste(lay)


def eaten_leaves(cv, x, y, n=5):
    for i in range(n):
        lx = x + (i * 74 % 320) - 140
        ly = y - (i % 3) * 26
        lay = cv.layer((lx - 40, ly - 30, lx + 40, ly + 30))
        lay.poly([(lx - 26, ly), (lx - 6, ly - 18), (lx + 18, ly - 6), (lx - 2, ly + 12)], LEAF)
        lay.ell((lx + 6, ly - 4, lx + 20, ly + 8), hx("#C9A870"))
        lay.wobble(amp=1.2, seed=31 + i)
        cv.paste(lay, shadow=dict(dx=3, dy=6, blur=7, alpha=45))


def garden(cv, sun_x=840, sun_y=440):
    D.field(cv, sun_x=sun_x, sun_y=sun_y)
    lay = cv.layer((-20, 1200, 1100, 1330))
    lay.rr((-20, 1216, 1100, 1310), 12, hx("#C9A579"))
    for i in range(7):
        lay.rr((60 + i * 150, 1186, 130 + i * 150, 1226), 9, hx("#B8926A"))
    lay.wobble(amp=1.2, seed=44)
    cv.paste(lay, shadow=dict(dx=4, dy=10, blur=12, alpha=70))


def path(cv, sun_x=860, sun_y=430):
    D.field(cv, crop="corn", sun_x=sun_x, sun_y=sun_y)


def oasis(cv, sun_x=830, sun_y=400):
    D.forest_oasis(cv, sun_x=sun_x, sun_y=sun_y)


# ------------------------------------------------------------------- act 1
def s01(cv):
    garden(cv)
    grandpa(cv, 720, 1520, 1.54, expr="happy", flip=True, arm_l=100, arm_r=94)
    goat(cv, 580, 1520, 0.64, expr="happy")
    girl(cv, 300, 1540, s=1.40, expr="happy", arm_l=26, arm_r=30)


def s02(cv):
    path(cv)
    goat(cv, 740, 1520, 0.66, expr="happy")
    girl(cv, 320, 1540, s=1.44, expr="happy", arm_l=44, arm_r=30)
    leash(cv, 740, 1520, 0.66, 292, 1372)


def s03(cv):
    path(cv)
    friend(cv, 720, 1540, 1.40, expr="grin", flip=True, arm_l=110, arm_r=104, dress=hx("#DCD0B4"))
    friend(cv, 900, 1560, 1.34, expr="laugh", flip=True, arm_l=100, arm_r=94, dress=hx("#D9C3A8"))
    girl(cv, 380, 1540, s=1.44, expr="happy", arm_l=26, arm_r=30)
    goat(cv, 620, 1560, 0.56, expr="happy")


def s04(cv):
    path(cv)
    girl(cv, 420, 1540, s=1.44, expr="happy", arm_l=34, arm_r=30)
    friend(cv, 760, 1540, 1.40, expr="grin", flip=True, arm_l=110, arm_r=104, dress=hx("#DCD0B4"))


def s05(cv):
    path(cv)
    tree(cv, 760, 1460, 420)
    goat(cv, 800, 1500, 0.58, expr="happy", flip=True)
    rope_end(cv, 806, 1380, 776, 1420)
    girl(cv, 320, 1540, s=1.44, expr="grin", arm_l=108, arm_r=102)
    friend(cv, 540, 1540, 1.36, expr="grin", flip=True, arm_l=104, arm_r=98, dress=hx("#DCD0B4"))


def s06(cv):
    path(cv)
    tree(cv, 760, 1460, 420)
    rope_end(cv, 742, 1300, 762, 1404)
    lay = cv.layer((720, 1390, 800, 1450))
    lay.capsule((752, 1406), (774, 1428), 6, ROPE)
    lay.capsule((766, 1420), (786, 1442), 5, ROPE)
    lay.wobble(amp=1.6, seed=9)
    cv.paste(lay)
    girl(cv, 400, 1540, s=1.44, expr="scared", arm_l=112, arm_r=106)


def s07(cv):
    path(cv, sun_x=880, sun_y=440)
    girl(cv, 460, 1540, s=1.46, expr="scared", arm_l=112, arm_r=106)
    for i, (bx, by) in enumerate([(200, 900), (900, 880)]):
        lay = cv.layer((bx - 90, by - 60, bx + 90, by + 60))
        lay.capsule((bx - 60, by + 26), (bx + 60, by - 26), 6, hx("#E4EDE8"))
        lay.wobble(amp=1.2, seed=50 + i)
        cv.paste(lay)


def s08(cv):
    D.field(cv, sun_x=300, sun_y=440)
    girl(cv, 520, 1540, s=1.48, expr="scared", arm_l=26, arm_r=30)


def s09(cv):
    D.field(cv, sun_x=320, sun_y=450)
    girl(cv, 420, 1540, s=1.46, expr="worried", arm_l=34, arm_r=30)


# ------------------------------------------------------------------- act 2
def s10(cv):
    D.field(cv, crop="corn", sun_x=840, sun_y=430)
    footprints(cv, 420, 1480, 4, 52, -14)
    girl(cv, 700, 1540, s=1.44, expr="worried", flip=True, arm_l=34, arm_r=30, crouch=0.24)


def s11(cv):
    D.field(cv, crop="corn", sun_x=840, sun_y=440)
    eaten_leaves(cv, 560, 1500, 5)
    footprints(cv, 300, 1520, 3, 48, -10)
    girl(cv, 660, 1540, s=1.44, expr="worried", flip=True, arm_l=100, arm_r=94, crouch=0.30)


def s12(cv):
    D.field(cv, crop="corn", sun_x=850, sun_y=440)
    footprints(cv, 340, 1520, 5, 56, -8)
    girl(cv, 640, 1540, s=1.44, expr="worried", flip=True, arm_l=34, arm_r=30, crouch=0.22)


def s13(cv):
    D.field(cv, crop="corn", sun_x=860, sun_y=450)
    grandpa(cv, 760, 1520, 1.48, expr="happy", flip=True, arm_l=44, arm_r=30)
    P.jar(cv, 900, 1560, 130, 100, hx("#7FA6B4"))
    girl(cv, 380, 1540, s=1.44, expr="worried", arm_l=100, arm_r=94)


def s14(cv):
    D.field(cv, crop="corn", sun_x=860, sun_y=450)
    grandpa(cv, 740, 1520, 1.50, expr="happy", flip=True, arm_l=104, arm_r=98)
    girl(cv, 360, 1540, s=1.44, expr="sad", arm_l=110, arm_r=104)


def s15(cv):
    D.field(cv, crop="corn", sun_x=870, sun_y=450)
    grandpa(cv, 760, 1520, 1.48, expr="happy", flip=True, arm_l=110, arm_r=104)
    girl(cv, 360, 1540, s=1.44, expr="grin", arm_l=108, arm_r=102)


def s16(cv):
    D.field(cv, sun_x=250, sun_y=520)
    girl(cv, 480, 1540, s=1.46, expr="worried", arm_l=26, arm_r=30, crouch=0.10)


def s17(cv):
    oasis(cv)
    tree(cv, 780, 1480, 560)
    goat(cv, 800, 1500, 0.60, expr="happy", flip=True, graze=True)
    girl(cv, 360, 1540, s=1.46, expr="grin", arm_l=110, arm_r=104)


def s18(cv):
    oasis(cv, sun_x=800, sun_y=430)
    goat(cv, 760, 1500, 0.60, expr="happy", flip=True)
    girl(cv, 560, 1540, s=1.46, expr="sad", arm_l=104, arm_r=98, crouch=0.16)


# ------------------------------------------------------------------- act 3
def s19(cv):
    D.field(cv, sun_x=240, sun_y=500)
    goat(cv, 760, 1520, 0.62, expr="happy")
    girl(cv, 400, 1540, s=1.46, expr="worried", arm_l=44, arm_r=30)
    leash(cv, 760, 1520, 0.62, 372, 1372)


def s20(cv):
    garden(cv, sun_x=250, sun_y=470)
    grandpa(cv, 760, 1520, 1.54, expr="worried", flip=True, arm_l=26, arm_r=30)
    girl(cv, 380, 1540, s=1.44, expr="sad", arm_l=26, arm_r=30)
    goat(cv, 640, 1560, 0.54, expr="sad")


def s21(cv):
    garden(cv, sun_x=250, sun_y=470)
    grandpa(cv, 760, 1520, 1.54, expr="sad", flip=True, arm_l=34, arm_r=30)
    girl(cv, 380, 1540, s=1.46, expr="sad", arm_l=104, arm_r=98)


def s22(cv):
    garden(cv, sun_x=260, sun_y=470)
    grandpa(cv, 700, 1520, 1.56, expr="happy", flip=True, arm_l=104, arm_r=98)
    girl(cv, 400, 1540, s=1.46, expr="sad", arm_l=34, arm_r=30)


def s23(cv):
    garden(cv, sun_x=270, sun_y=480)
    grandpa(cv, 720, 1520, 1.56, expr="sad", flip=True, arm_l=110, arm_r=104)
    girl(cv, 400, 1540, s=1.46, expr="worried", arm_l=26, arm_r=30)


def s24(cv):
    garden(cv, sun_x=280, sun_y=480)
    grandpa(cv, 720, 1520, 1.54, expr="happy", flip=True, arm_l=100, arm_r=94)
    girl(cv, 400, 1540, s=1.46, expr="grin", arm_l=110, arm_r=104)


def s25(cv):
    garden(cv, sun_x=840, sun_y=430)
    goat(cv, 760, 1520, 0.64, expr="happy")
    girl(cv, 380, 1540, s=1.46, expr="grin", arm_l=44, arm_r=30)
    leash(cv, 760, 1520, 0.64, 352, 1370)


def s26(cv):
    garden(cv, sun_x=850, sun_y=440)
    goat(cv, 620, 1520, 0.64, expr="happy")
    girl(cv, 360, 1540, s=1.44, expr="grin", arm_l=26, arm_r=30)
    friend(cv, 900, 1540, 1.36, expr="grin", flip=True, arm_l=110, arm_r=104, dress=hx("#DCD0B4"))


def s27(cv):
    garden(cv, sun_x=850, sun_y=440)
    grandpa(cv, 400, 1520, 1.54, expr="happy", arm_l=110, arm_r=104)
    girl(cv, 700, 1540, s=1.46, expr="grin", flip=True, arm_l=26, arm_r=30)
    goat(cv, 920, 1560, 0.56, expr="happy", flip=True)


def title_bg(cv):
    garden(cv, sun_x=850, sun_y=430)
    goat(cv, 620, 1520, 0.66, expr="happy")
    girl(cv, 380, 1540, s=1.42, expr="grin", arm_l=44, arm_r=30)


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
    rope_end(cv, 360, 1780, 720, 1800, w=6)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep49/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 49)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
