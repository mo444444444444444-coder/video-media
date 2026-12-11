#!/usr/bin/env python3
"""scenes_ep48.py - «الحَبَّةُ اللي صَبَرَت» (حكايات القرية ٤٨) — 27 plates.

Act 1 (1-9)   بُستان الجَدِّ: الحَبَّة في التُّراب           garden()
Act 2 (10-18) السُّوق، وبَعدها البُستان: الوَرَقَة الصَّغيرَة  E4.market + garden()
Act 3 (19-27) الحَصاد، وبَعدها البيت: الخُبز               garden() + K.kitchen
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade

GREEN = hx("#6E9A5C")
GREEN_D = hx("#54804A")
GREEN_L = hx("#8FB86A")
GRAIN = hx("#D8B45E")
GRAIN_D = hx("#BE9642")
RIBBON = hx("#C8564B")
BRAID = hx("#3B2A22")
DRESS_G = hx("#E7D7C0")


# ------------------------------------------------------------------ helpers
def girl(cv, x, y, s=1.0, arm_l=16, arm_r=20, expr="happy", flip=False,
         dress=None, crouch=0.0, head_tilt=0.0):
    """Nada: the boy rig, a flared skirt and one braid down the side."""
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


def hassan(cv, x, y, s=1.4, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#D3DCC4"), vest=hx("#6C7A50"), crouch=crouch)


def grandpa(cv, x, y, s=1.5, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.granny(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
             dress=hx("#8E7A5E"))


def seed(cv, x, y, r=13, seedn=4):
    lay = cv.layer((x - r * 3, y - r * 3, x + r * 3, y + r * 3))
    lay.ell((x - r, y - r * 0.7, x + r, y + r * 0.7), hx("#B08A52"))
    lay.ell((x - r * 0.5, y - r * 0.45, x + r * 0.1, y - r * 0.05), shade(hx("#B08A52"), 1.16))
    lay.wobble(amp=0.8, seed=seedn)
    cv.paste(lay, shadow=dict(dx=3, dy=5, blur=6, alpha=50))


def sprout(cv, x, y, h=110, leaves=2, colour=GREEN, seedn=5):
    """Two leaves on a stem, grown out of (x,y) on the ground."""
    lay = cv.layer((x - h * 0.9, y - h * 1.4, x + h * 0.9, y + 20))
    lay.capsule((x, y), (x, y - h), max(4.0, h * 0.055), GREEN_D)
    for sd in (-1, 1):
        if abs(sd) > leaves:
            continue
        lay.poly([(x, y - h * 0.72), (x + sd * h * 0.62, y - h * 1.06),
                  (x + sd * h * 0.30, y - h * 0.50)], colour)
    lay.wobble(amp=1.1, seed=seedn)
    cv.paste(lay, shadow=dict(dx=4, dy=7, blur=8, alpha=48))


def stalk(cv, x, y, h=430, ripe=False, seedn=7, lean=0.0):
    """A wheat ear on its stem. ripe -> gold grains, else green."""
    c = GRAIN if ripe else GREEN
    cd = GRAIN_D if ripe else GREEN_D
    lay = cv.layer((x - 140, y - h - 160, x + 140, y + 24))
    top = (x + lean, y - h)
    lay.capsule((x, y), top, 7, cd)
    for i in range(9):
        t = i / 8.0
        gx = x + lean * t + (0 if i % 2 else 9)
        gy = y - h * (0.42 + 0.58 * t)
        r = 15 - 5 * t
        lay.ell((gx - r, gy - r * 1.5, gx + r, gy + r * 1.5), c)
        lay.ell((gx - 9 + 9, gy - r * 1.3, gx + 9 + 9, gy + r * 1.3), shade(c, 0.93))
    lay.wobble(amp=1.0, seed=seedn)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=10, alpha=52))


def hole(cv, x, y, w=110, h=26):
    lay = cv.layer((x - w, y - h * 3, x + w, y + h * 2))
    lay.ell((x - w, y - h, x + w, y + h), hx("#8A6A48"))
    lay.ell((x - w * 0.78, y - h * 0.62, x + w * 0.78, y + h * 0.3), hx("#6B5036"))
    lay.wobble(amp=1.0, seed=21)
    cv.paste(lay)


def garden(cv, sun_x=840, sun_y=440, rows=True, wall=True):
    D.field(cv, sun_x=sun_x, sun_y=sun_y)
    if wall:
        lay = cv.layer((-20, 1200, 1100, 1330))
        lay.rr((-20, 1216, 1100, 1310), 12, hx("#C9A579"))
        for i in range(7):
            lay.rr((60 + i * 150, 1186, 130 + i * 150, 1226), 9, hx("#B8926A"))
        lay.wobble(amp=1.2, seed=44)
        cv.paste(lay, shadow=dict(dx=4, dy=10, blur=12, alpha=70))
    P.house(cv, 900, 1250, 260, 210)
    if rows:
        D.wheat_row(cv, 1450, -40, 1120, 9, 120, hx("#CBB27A"))


def kitchen(cv):
    K.kitchen(cv)


# ------------------------------------------------------------------- act 1
def s01(cv):
    garden(cv)
    girl(cv, 420, 1540, s=1.50, expr="grin", arm_l=104, arm_r=98, crouch=0.10)
    seed(cv, 520, 1360, 14, 3)


def s02(cv):
    garden(cv)
    girl(cv, 380, 1540, s=1.48, expr="happy", arm_l=110, arm_r=104)
    hassan(cv, 720, 1540, 1.46, expr="happy", flip=True, arm_l=26, arm_r=30)


def s03(cv):
    garden(cv)
    hassan(cv, 700, 1540, 1.50, expr="laugh", flip=True, arm_l=100, arm_r=94)
    girl(cv, 380, 1540, s=1.46, expr="worried", arm_l=24, arm_r=28)


def s04(cv):
    garden(cv)
    hole(cv, 520, 1420)
    girl(cv, 380, 1540, s=1.50, expr="happy", arm_l=96, arm_r=90, crouch=0.32)
    seed(cv, 560, 1400, 12, 5)


def s05(cv):
    garden(cv)
    hole(cv, 520, 1420)
    girl(cv, 400, 1540, s=1.50, expr="happy", arm_l=100, arm_r=94, crouch=0.26)
    P.jar(cv, 720, 1500, 170, 130, hx("#7FA6B4"))


def s06(cv):
    garden(cv, sun_x=300, sun_y=400)
    girl(cv, 460, 1540, s=1.52, expr="happy", arm_l=112, arm_r=106)


def s07(cv):
    garden(cv, sun_x=300, sun_y=400)
    hole(cv, 560, 1430)
    girl(cv, 400, 1540, s=1.50, expr="sad", arm_l=26, arm_r=30, crouch=0.14)


def s08(cv):
    garden(cv, sun_x=320, sun_y=410)
    hole(cv, 560, 1430)
    girl(cv, 420, 1540, s=1.50, expr="worried", arm_l=100, arm_r=94, crouch=0.12)


def s09(cv):
    garden(cv, sun_x=840, sun_y=430)
    hole(cv, 460, 1440)
    hassan(cv, 700, 1540, 1.46, expr="worried", flip=True, arm_l=96, arm_r=90, crouch=0.30)


# ------------------------------------------------------------------- act 2
def s10(cv):
    E4.market(cv, "day", sun_x=830, sun_y=430)
    P.basket(cv, 780, 1500, 230, 120)
    hassan(cv, 380, 1540, 1.46, expr="sad", arm_l=26, arm_r=30)


def s11(cv):
    E4.market(cv, "day", sun_x=820, sun_y=440)
    P.basket(cv, 780, 1500, 230, 120)
    hassan(cv, 400, 1540, 1.46, expr="worried", arm_l=104, arm_r=98)
    girl(cv, 700, 1540, s=1.44, expr="happy", flip=True, arm_l=26, arm_r=30)


def s12(cv):
    garden(cv, sun_x=860, sun_y=440)
    hole(cv, 520, 1440)
    sprout(cv, 520, 1440, 120, 2, GREEN_L, 9)
    girl(cv, 360, 1540, s=1.50, expr="grin", arm_l=110, arm_r=104, crouch=0.16)


def s13(cv):
    garden(cv, sun_x=860, sun_y=450)
    sprout(cv, 520, 1440, 120, 2, GREEN_L, 9)
    girl(cv, 360, 1540, s=1.48, expr="grin", arm_l=108, arm_r=102)
    grandpa(cv, 720, 1520, 1.50, expr="happy", flip=True, arm_l=104, arm_r=98)


def s14(cv):
    garden(cv, sun_x=870, sun_y=450)
    sprout(cv, 500, 1440, 120, 2, GREEN_L, 9)
    hassan(cv, 700, 1540, 1.46, expr="laugh", flip=True, arm_l=100, arm_r=94)
    girl(cv, 360, 1540, s=1.46, expr="sad", arm_l=24, arm_r=28)


def s15(cv):
    garden(cv, sun_x=300, sun_y=420)
    sprout(cv, 540, 1440, 150, 2, GREEN, 11)
    girl(cv, 400, 1540, s=1.50, expr="worried", arm_l=100, arm_r=94, crouch=0.16)
    P.jar(cv, 700, 1500, 170, 130, hx("#7FA6B4"))


def s16(cv):
    garden(cv, sun_x=310, sun_y=420)
    sprout(cv, 540, 1440, 150, 2, GREEN, 11, )
    girl(cv, 420, 1540, s=1.50, expr="scared", arm_l=112, arm_r=106)
    for i, (dx, dy) in enumerate([(-90, -40), (-60, -90), (40, -110), (80, -30)]):
        lay = cv.layer((540 + dx - 90, 1300 + dy - 40, 540 + dx + 90, 1300 + dy + 40))
        lay.capsule((540 + dx - 70, 1300 + dy + 14), (540 + dx + 70, 1300 + dy - 14), 7, hx("#DDEBEC"))
        lay.wobble(amp=1.0, seed=30 + i)
        cv.paste(lay)


def s17(cv):
    garden(cv, sun_x=320, sun_y=430)
    sprout(cv, 560, 1440, 160, 2, GREEN, 11)
    for i, (sx, r) in enumerate([(470, 26), (640, 24), (520, 22), (600, 28), (420, 20)]):
        lay = cv.layer((sx - r * 2, 1450 - r * 2, sx + r * 2, 1470 + r * 2))
        lay.ell((sx - r, 1450 - r * 0.8, sx + r, 1450 + r * 0.8), hx("#9A8E80"))
        lay.ell((sx - r * 0.7, 1450 - r * 0.6, sx + r * 0.6, 1450 + r * 0.4), hx("#B0A597"))
        lay.wobble(amp=1.0, seed=50 + i)
        cv.paste(lay, shadow=dict(dx=4, dy=7, blur=8, alpha=55))
    girl(cv, 400, 1540, s=1.48, expr="happy", arm_l=104, arm_r=98, crouch=0.26)


def s18(cv):
    D.field(cv, night=True, sun_x=860, sun_y=360)
    sprout(cv, 560, 1440, 170, 2, GREEN_D, 11)
    girl(cv, 420, 1540, s=1.50, expr="sad", arm_l=100, arm_r=94, crouch=0.42)


# ------------------------------------------------------------------- act 3
def s19(cv):
    garden(cv, sun_x=860, sun_y=440)
    stalk(cv, 560, 1440, 470, ripe=True, lean=12)
    girl(cv, 340, 1540, s=1.48, expr="grin", arm_l=110, arm_r=104)


def s20(cv):
    garden(cv, sun_x=860, sun_y=450)
    stalk(cv, 520, 1440, 470, ripe=True, lean=10)
    stalk(cv, 800, 1440, 300, ripe=False, seedn=13, lean=-8)
    hassan(cv, 720, 1540, 1.44, expr="sad", flip=True, arm_l=26, arm_r=30)
    girl(cv, 330, 1540, s=1.44, expr="worried", arm_l=24, arm_r=28)


def s21(cv):
    garden(cv, sun_x=870, sun_y=450)
    stalk(cv, 800, 1440, 300, ripe=False, seedn=13, lean=-8)
    hassan(cv, 720, 1540, 1.46, expr="sad", flip=True, arm_l=96, arm_r=90, crouch=0.14)


def s22(cv):
    garden(cv, sun_x=870, sun_y=460)
    stalk(cv, 520, 1440, 470, ripe=True, lean=10)
    hassan(cv, 780, 1540, 1.44, expr="happy", flip=True, arm_l=104, arm_r=98)
    girl(cv, 340, 1540, s=1.46, expr="grin", arm_l=110, arm_r=104)


def s23(cv):
    garden(cv, sun_x=850, sun_y=430)
    stalk(cv, 480, 1440, 470, ripe=True, lean=8)
    stalk(cv, 640, 1440, 440, ripe=True, seedn=17, lean=-10)
    girl(cv, 360, 1540, s=1.48, expr="grin", arm_l=108, arm_r=102, crouch=0.16)


def s24(cv):
    garden(cv, sun_x=850, sun_y=430)
    girl(cv, 400, 1540, s=1.50, expr="grin", arm_l=104, arm_r=98)
    for i, (gx, gy) in enumerate([(560, 1300), (610, 1270), (660, 1300), (585, 1240), (635, 1235)]):
        seed(cv, gx, gy, 15, 60 + i)


def s25(cv):
    kitchen(cv)
    P.basket(cv, 760, 1500, 240, 130)
    grandpa(cv, 400, 1520, 1.54, expr="happy", arm_l=104, arm_r=98)
    girl(cv, 700, 1540, s=1.44, expr="grin", flip=True, arm_l=108, arm_r=102)


def s26(cv):
    kitchen(cv)
    P.basket(cv, 800, 1500, 250, 140)
    girl(cv, 400, 1540, s=1.50, expr="grin", arm_l=110, arm_r=104)
    hassan(cv, 700, 1540, 1.44, expr="happy", flip=True, arm_l=26, arm_r=30)


def s27(cv):
    kitchen(cv)
    grandpa(cv, 400, 1520, 1.54, expr="happy", arm_l=104, arm_r=98)
    girl(cv, 700, 1540, s=1.48, expr="grin", flip=True, arm_l=108, arm_r=102)
    hassan(cv, 940, 1560, 1.34, expr="happy", flip=True, arm_l=24, arm_r=28)


def title_bg(cv):
    garden(cv, sun_x=850, sun_y=430)
    stalk(cv, 560, 1450, 480, ripe=True, lean=10)
    girl(cv, 330, 1540, s=1.44, expr="grin", arm_l=110, arm_r=104)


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
    for i, sx in enumerate([430, 540, 650]):
        stalk(cv, sx, 1780, 240, ripe=True, seedn=70 + i, lean=(i - 1) * 10)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep48/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 48)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
