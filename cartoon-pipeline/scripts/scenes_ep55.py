#!/usr/bin/env python3
"""scenes_ep55.py - «الحَمامَةُ اللي استَنَّت» (حكايات القرية ٥٥) — 27 plates.

Act 1 (1-9)   السَّطح: الوَعد، واللَّعِب اللي نِسّى                roof()
Act 2 (10-18) السَّطح فاضي، وباب عَمّار                          roof() + K.village
Act 3 (19-27) بِناء البِيت قَبل المَغرَب، والحَمامَة               roof(dusk) + village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade

WOOD = hx("#A97B4C")
WOOD_D = hx("#8A5F38")
WOOD_L = hx("#C19565")
STONE = hx("#C9A579")
STONE_D = hx("#B8926A")
DRESS_S = hx("#DCD2BE")
DRESS_A = hx("#C9D3DC")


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


def ammar(cv, x, y, s=1.4, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=DRESS_A, vest=hx("#5E6E52"), crouch=crouch)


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


def plank(cv, x, y, w=280, h=30, colour=WOOD, seedn=5):
    lay = cv.layer((x - w / 2 - 20, y - h * 2, x + w / 2 + 20, y + h * 2))
    lay.rr((x - w / 2, y - h / 2, x + w / 2, y + h / 2), h * 0.34, colour)
    lay.rr((x - w / 2, y + h * 0.08, x + w / 2, y + h / 2), h * 0.3, shade(colour, 0.9))
    lay.wobble(amp=0.9, seed=seedn)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=10, alpha=60))


def dove(cv, x, y, s=1.0, flip=False, fly=False):
    lay = cv.layer((x - 200 * s, y - 200 * s, x + 200 * s, y + 100 * s))
    W = hx("#F2EEE4")
    WD = hx("#D6D0C2")
    lay.ell((x - 54 * s, y - 46 * s, x + 50 * s, y + 22 * s), W)
    lay.ell((x - 34 * s, y - 40 * s, x + 30 * s, y - 2 * s), shade(W, 1.04))
    lay.ell((x - 30 * s, y - 62 * s, x + 34 * s, y + 6 * s), WD)
    hcx = x - 62 * s
    hcy = y - 54 * s
    lay.ell((hcx - 26 * s, hcy - 24 * s, hcx + 24 * s, hcy + 20 * s), W)
    lay.poly([(hcx - 20 * s, hcy + 2 * s), (hcx - 44 * s, hcy + 8 * s),
              (hcx - 18 * s, hcy + 16 * s)], hx("#D99A4E"))
    lay.ell((hcx - 8 * s, hcy - 10 * s, hcx + 4 * s, hcy + 2 * s), (54, 44, 38))
    if fly:
        lay.poly([(x - 10 * s, y - 40 * s), (x + 60 * s, y - 130 * s),
                  (x + 40 * s, y - 24 * s)], WD)
    else:
        lay.poly([(x - 6 * s, y - 30 * s), (x + 26 * s, y - 8 * s),
                  (x - 4 * s, y + 6 * s)], WD)
    lay.capsule((x + 44 * s, y - 6 * s), (x + 88 * s, y - 2 * s), 6 * s, WD)
    lay.wobble(amp=1.1, seed=int(abs(x)) % 967)
    cv.paste(lay, shadow=dict(dx=5, dy=10, blur=11, alpha=65))


def cote(cv, x, y_base, h=340, w=260, built=False):
    """A dove-cote: four posts, a platform, and a box with holes."""
    for sd in (-1, 1):
        lay = cv.layer((x - w, y_base - h * 1.6, x + w, y_base + 20))
        lay.rr((x + sd * w * 0.36 - 12, y_base - h, x + sd * w * 0.36 + 12, y_base), 7, WOOD_D)
        lay.wobble(amp=1.0, seed=31 + sd)
        cv.paste(lay, shadow=dict(dx=4, dy=8, blur=9, alpha=55))
    lay2 = cv.layer((x - w, y_base - h * 1.9, x + w, y_base))
    lay2.rr((x - w * 0.5, y_base - h * 1.24, x + w * 0.5, y_base - h * 0.94), 10, WOOD)
    if built:
        lay2.rr((x - w * 0.46, y_base - h * 1.86, x + w * 0.46, y_base - h * 1.18), 14, WOOD_L)
        lay2.poly([(x - w * 0.54, y_base - h * 1.86), (x, y_base - h * 2.14),
                   (x + w * 0.54, y_base - h * 1.86)], WOOD_D)
        for i in range(3):
            for j in range(2):
                hx_ = x - w * 0.26 + i * w * 0.26
                hy_ = y_base - h * 1.70 + j * 30
                lay2.ell((hx_ - 14, hy_ - 14, hx_ + 14, hy_ + 14), hx("#4C4238"))
    lay2.wobble(amp=1.1, seed=37)
    cv.paste(lay2, shadow=dict(dx=6, dy=12, blur=13, alpha=70))


def roof(cv, dusk=False, sun_x=840, sun_y=420):
    D.field(cv, sun_x=sun_x, sun_y=sun_y)
    # the rooftop we stand on: a low parapet across the lower third
    lay = cv.layer((-30, 1180, 1110, 1900))
    lay.rr((-30, 1330, 1110, 1900), 0, hx("#CBA87C"))
    lay.rr((-30, 1330, 1110, 1360), 0, hx("#BE9A6E"))
    lay.rr((-30, 1216, 1110, 1340), 14, STONE)
    lay.rr((-30, 1216, 1110, 1246), 8, shade(STONE, 1.09))
    for i in range(6):
        lay.rr((-10 + i * 190, 1186, 90 + i * 190, 1228), 9, STONE_D)
    if dusk:
        lay.poly([(-30, 1330), (1110, 1330), (1110, 1900), (-30, 1900)],
                 (198, 150, 108, 30))
    lay.wobble(amp=1.2, seed=53)
    cv.paste(lay, shadow=dict(dx=6, dy=14, blur=16, alpha=80))


def wood_stack(cv, x, y, n=3):
    for i in range(n):
        plank(cv, x + (i % 2) * 36 - 18, y - i * 30, 260, 26, WOOD if i % 2 else WOOD_L, 60 + i)


def nails(cv, x, y, n=5):
    for i in range(n):
        lay = cv.layer((x - 60 + i * 22, y - 40, x - 20 + i * 22, y + 20))
        lay.capsule((x - 40 + i * 22, y), (x - 12 + i * 22, y - 6), 4, hx("#8B8071"))
        lay.ell((x - 14 + i * 22, y - 12, x - 4 + i * 22, y), hx("#9A9082"))
        lay.wobble(amp=0.8, seed=70 + i)
        cv.paste(lay)


def doorstep(cv, sun_x=840, sun_y=430):
    K.village(cv, sun_x=sun_x, sun_y=sun_y)


# ------------------------------------------------------------------- act 1
def s01(cv):
    roof(cv)
    cote(cv, 720, 1560, 300, 230)
    saad(cv, 380, 1580, 1.38, expr="happy", arm_l=44, arm_r=30)
    ammar(cv, 900, 1580, 1.34, expr="happy", flip=True, arm_l=26, arm_r=30)


def s02(cv):
    roof(cv)
    cote(cv, 740, 1560, 300, 230)
    ammar(cv, 420, 1580, 1.40, expr="happy", arm_l=110, arm_r=104)
    saad(cv, 760, 1580, 1.34, expr="happy", flip=True, arm_l=26, arm_r=30)


def s03(cv):
    roof(cv)
    cote(cv, 760, 1560, 300, 230)
    saad(cv, 420, 1580, 1.40, expr="grin", arm_l=110, arm_r=104)
    ammar(cv, 760, 1580, 1.34, expr="grin", flip=True, arm_l=110, arm_r=104)


def s04(cv):
    roof(cv, sun_x=300, sun_y=430)
    cote(cv, 780, 1560, 300, 230)
    wood_stack(cv, 420, 1560, 3)
    nails(cv, 640, 1540, 4)
    saad(cv, 380, 1580, 1.38, expr="happy", arm_l=44, arm_r=30)


def s05(cv):
    roof(cv, sun_x=320, sun_y=440)
    cote(cv, 780, 1560, 300, 230)
    wood_stack(cv, 420, 1560, 3)
    villager(cv, 700, 1580, 1.34, expr="grin", flip=True, arm_l=110, arm_r=104,
             dress=hx("#E2C9A6"), vest=hx("#8A6A50"))
    saad(cv, 380, 1580, 1.38, expr="worried", arm_l=26, arm_r=30)


def s06(cv):
    roof(cv, sun_x=330, sun_y=450)
    cote(cv, 800, 1560, 300, 230)
    wood_stack(cv, 400, 1560, 3)
    saad(cv, 560, 1580, 1.38, expr="worried", arm_l=104, arm_r=98)
    villager(cv, 880, 1580, 1.30, expr="happy", flip=True, arm_l=26, arm_r=30,
             dress=hx("#E2C9A6"), vest=hx("#8A6A50"))


def s07(cv):
    roof(cv, sun_x=340, sun_y=450)
    cote(cv, 820, 1560, 300, 230)
    wood_stack(cv, 380, 1560, 3)
    villager(cv, 600, 1580, 1.30, expr="laugh", flip=True, arm_l=100, arm_r=94,
             dress=hx("#E2C9A6"), vest=hx("#8A6A50"))
    saad(cv, 300, 1580, 1.34, expr="grin", arm_l=100, arm_r=94)


def s08(cv):
    roof(cv, sun_x=860, sun_y=450)
    cote(cv, 760, 1560, 300, 230)
    ammar(cv, 420, 1580, 1.40, expr="sad", arm_l=26, arm_r=30, crouch=0.30)


def s09(cv):
    roof(cv, sun_x=870, sun_y=470)
    cote(cv, 780, 1560, 300, 230)
    ammar(cv, 420, 1580, 1.40, expr="sad", arm_l=104, arm_r=98, crouch=0.36)


# ------------------------------------------------------------------- act 2
def s10(cv):
    roof(cv, sun_x=880, sun_y=480)
    cote(cv, 800, 1560, 300, 230)
    ammar(cv, 420, 1580, 1.40, expr="sad", arm_l=26, arm_r=30)


def s11(cv):
    roof(cv, sun_x=880, sun_y=490)
    cote(cv, 820, 1560, 300, 230)
    wood_stack(cv, 460, 1560, 2)
    ammar(cv, 300, 1580, 1.36, expr="sad", arm_l=44, arm_r=30)


def s12(cv):
    roof(cv, sun_x=870, sun_y=470)
    cote(cv, 800, 1560, 300, 230)
    saad(cv, 460, 1580, 1.38, expr="happy", arm_l=26, arm_r=30)


def s13(cv):
    roof(cv, sun_x=870, sun_y=480)
    cote(cv, 820, 1560, 300, 230)
    saad(cv, 460, 1580, 1.38, expr="shock", arm_l=112, arm_r=106)


def s14(cv):
    roof(cv, sun_x=880, sun_y=490)
    cote(cv, 820, 1560, 300, 230)
    saad(cv, 460, 1580, 1.38, expr="sad", arm_l=104, arm_r=98, crouch=0.42)


def s15(cv):
    doorstep(cv, sun_x=850, sun_y=440)
    saad(cv, 400, 1580, 1.38, expr="worried", arm_l=110, arm_r=104)


def s16(cv):
    doorstep(cv, sun_x=860, sun_y=450)
    ammar(cv, 640, 1580, 1.40, expr="sad", flip=True, arm_l=26, arm_r=30)
    saad(cv, 380, 1580, 1.36, expr="sad", arm_l=26, arm_r=30)


def s17(cv):
    doorstep(cv, sun_x=860, sun_y=450)
    ammar(cv, 620, 1580, 1.42, expr="sad", flip=True, arm_l=104, arm_r=98)
    saad(cv, 380, 1580, 1.36, expr="sad", arm_l=104, arm_r=98)


def s18(cv):
    doorstep(cv, sun_x=870, sun_y=460)
    ammar(cv, 640, 1580, 1.40, expr="worried", flip=True, arm_l=26, arm_r=30)
    saad(cv, 380, 1580, 1.38, expr="grin", arm_l=110, arm_r=104)


# ------------------------------------------------------------------- act 3
def s19(cv):
    doorstep(cv, sun_x=870, sun_y=460)
    ammar(cv, 620, 1580, 1.40, expr="grin", flip=True, arm_l=110, arm_r=104)
    saad(cv, 380, 1580, 1.38, expr="grin", arm_l=110, arm_r=104)


def s20(cv):
    roof(cv, sun_x=300, sun_y=560)
    cote(cv, 800, 1560, 300, 230)
    wood_stack(cv, 420, 1560, 3)
    saad(cv, 340, 1580, 1.34, expr="happy", arm_l=44, arm_r=30)
    ammar(cv, 620, 1580, 1.30, expr="happy", flip=True, arm_l=26, arm_r=30)


def s21(cv):
    roof(cv, sun_x=290, sun_y=570)
    cote(cv, 800, 1560, 300, 230)
    wood_stack(cv, 400, 1560, 2)
    saad(cv, 340, 1580, 1.36, expr="grin", arm_l=104, arm_r=98, crouch=0.16)
    ammar(cv, 600, 1580, 1.32, expr="grin", flip=True, arm_l=104, arm_r=98, crouch=0.16)


def s22(cv):
    roof(cv, sun_x=280, sun_y=580)
    cote(cv, 780, 1560, 340, 250, built=True)
    saad(cv, 340, 1580, 1.34, expr="grin", arm_l=110, arm_r=104)
    ammar(cv, 560, 1580, 1.30, expr="grin", flip=True, arm_l=110, arm_r=104)


def s23(cv):
    roof(cv, sun_x=860, sun_y=440)
    cote(cv, 780, 1560, 340, 250, built=True)
    dove(cv, 640, 1220, 0.86)
    saad(cv, 380, 1580, 1.36, expr="grin", arm_l=26, arm_r=30)


def s24(cv):
    roof(cv, sun_x=860, sun_y=450)
    cote(cv, 800, 1560, 340, 250, built=True)
    dove(cv, 660, 1230, 0.84, flip=True)
    ammar(cv, 420, 1580, 1.38, expr="laugh", arm_l=110, arm_r=104)


def s25(cv):
    roof(cv, sun_x=870, sun_y=450)
    cote(cv, 800, 1560, 340, 250, built=True)
    dove(cv, 660, 1230, 0.84)
    saad(cv, 420, 1580, 1.38, expr="grin", arm_l=110, arm_r=104)


def s26(cv):
    doorstep(cv, sun_x=860, sun_y=440)
    cote(cv, 900, 1500, 300, 220, built=True)
    dove(cv, 760, 1180, 0.7, fly=True)
    saad(cv, 380, 1580, 1.34, expr="happy", arm_l=44, arm_r=30)
    ammar(cv, 580, 1580, 1.32, expr="happy", flip=True, arm_l=26, arm_r=30)


def s27(cv):
    doorstep(cv, sun_x=860, sun_y=450)
    cote(cv, 900, 1500, 300, 220, built=True)
    grandpa(cv, 400, 1580, 1.48, expr="happy", arm_l=110, arm_r=104)
    saad(cv, 700, 1580, 1.32, expr="grin", flip=True, arm_l=26, arm_r=30)


def title_bg(cv):
    roof(cv, sun_x=850, sun_y=430)
    cote(cv, 780, 1560, 340, 250, built=True)
    dove(cv, 660, 1230, 0.8)
    saad(cv, 380, 1580, 1.34, expr="grin", arm_l=44, arm_r=30)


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
    dove(cv, 540, 1790, 1.5)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep55/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 55)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
