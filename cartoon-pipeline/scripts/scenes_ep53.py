#!/usr/bin/env python3
"""scenes_ep53.py - «التَّمرةُ الحَلوَة» (حكايات القرية ٥٣) — 27 plates.

Act 1 (1-9)   النَّخلة في الحَقل: الشَّوك والتَّمر              palm_field()
Act 2 (10-18) النّاس تِحت النَّخلة، والسَّقي                  palm_field() + market
Act 3 (19-27) تَوزيع التَّمر، وبَعدها البيت والصيف             palm_field() + K.kitchen
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade

TRUNK = hx("#8A6A48")
TRUNK_D = hx("#6E5136")
LEAF = hx("#4E7C58")
LEAF_L = hx("#6E9A5C")
DATE = hx("#C8772E")
DATE_D = hx("#A55D22")
ROPE = hx("#8B6A3E")
BASKET = hx("#B8844E")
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


def villager(cv, x, y, s=1.36, expr="happy", flip=False, arm_l=16, arm_r=20, dress=None, vest=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=dress or hx("#DCD0B4"), vest=vest or hx("#7C6A52"))


def oldman(cv, x, y, s=1.4, expr="happy", flip=False, arm_l=16, arm_r=20):
    grandpa(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r)


def palm_big(cv, x, y_base, h=1050, seedn=5, dates=True):
    """A tall date palm with a crown of fronds and hanging date clusters."""
    lay = cv.layer((x - h * 0.75, y_base - h - 260, x + h * 0.75, y_base + 24))
    # trunk with rings
    lay.poly([(x - 26, y_base), (x + 26, y_base),
              (x + 15, y_base - h), (x - 15, y_base - h)], TRUNK)
    for i in range(14):
        ty = y_base - 40 - i * (h - 80) / 14
        w = 26 - 10 * i / 14
        lay.capsule((x - w, ty), (x + w, ty), 4, TRUNK_D)
    # crown: drooping fronds, two segments each
    import math
    top = y_base - h
    lay.ell((x - 34, top - 26, x + 34, top + 30), TRUNK_D)
    for i in range(11):
        a = -178 + i * 17.8
        rad = math.radians(a)
        mx = x + math.cos(rad) * 165
        my = top + math.sin(rad) * 78 - 10
        ex = x + math.cos(rad) * 330
        ey = top + math.sin(rad) * 150 + 120
        col = LEAF if i % 2 else LEAF_L
        lay.capsule((x, top + 6), (mx, my), 20, col)
        lay.capsule((mx, my), (ex, ey), 13, col)
        for k in range(5):
            t = 0.45 + k * 0.13
            px = mx + (ex - mx) * t
            py = my + (ey - my) * t
            lay.capsule((px, py), (px + 26, py + 16), 5, shade(col, 0.9))
    for i in range(7):
        a = -160 + i * 24
        rad = math.radians(a)
        ex = x + math.cos(rad) * 200
        ey = top + math.sin(rad) * 90 + 30
        lay.capsule((x, top + 14), (ex, ey), 12, LEAF_L if i % 2 else LEAF)
    if dates:
        for sd in (-1, 1):
            cx_ = x + sd * 62
            for k in range(4):
                lay.capsule((cx_, top + 34), (cx_ + sd * 16, top + 34 + k * 44), 3, TRUNK_D)
            for k in range(9):
                dx_ = cx_ + sd * 14 + (k % 3) * 9 - 9
                dy_ = top + 70 + (k // 3) * 26
                lay.ell((dx_ - 9, dy_ - 11, dx_ + 9, dy_ + 11), DATE if k % 2 else DATE_D)
    lay.wobble(amp=1.3, seed=seedn)
    cv.paste(lay, shadow=dict(dx=10, dy=16, blur=18, alpha=85))


def rope_hang(cv, x0, y0, x1, y1):
    lay = cv.layer((min(x0, x1) - 40, min(y0, y1) - 40, max(x0, x1) + 40, max(y0, y1) + 40))
    lay.capsule((x0, y0), (x1, y1), 7, ROPE)
    lay.wobble(amp=1.4, seed=61)
    cv.paste(lay)


def dates_in_hand(cv, x, y, n=6, s=1.0):
    for i in range(n):
        dx = x + ((i % 3) - 1) * 26 * s
        dy = y - (i // 3) * 26 * s
        lay = cv.layer((dx - 40, dy - 40, dx + 40, dy + 40))
        lay.ell((dx - 11 * s, dy - 14 * s, dx + 11 * s, dy + 14 * s), DATE if i % 2 else DATE_D)
        lay.wobble(amp=1.0, seed=70 + i)
        cv.paste(lay, shadow=dict(dx=3, dy=6, blur=7, alpha=50))


def basket_dates(cv, x, y_base, w=200, h=110, n=10):
    P.basket(cv, x, y_base, w, h, BASKET, hx("#E2B46C"))
    for i in range(n):
        dx = x - w * 0.3 + (i * 37) % int(w * 0.6)
        dy = y_base - h * 0.62 - (i % 3) * 12
        lay = cv.layer((dx - 26, dy - 26, dx + 26, dy + 26))
        lay.ell((dx - 11, dy - 14, dx + 11, dy + 14), DATE if i % 2 else DATE_D)
        lay.wobble(amp=0.9, seed=80 + i)
        cv.paste(lay)


def palm_field(cv, sun_x=840, sun_y=430, crop="wheat"):
    D.field(cv, crop=crop, sun_x=sun_x, sun_y=sun_y)


def market(cv, sun_x=840, sun_y=440):
    E4.market(cv, "day", sun_x=sun_x, sun_y=sun_y)


# ------------------------------------------------------------------- act 1
def s01(cv):
    palm_field(cv, sun_x=300, sun_y=430)
    palm_big(cv, 760, 1500, 1020, 5)
    rope_hang(cv, 760, 620, 700, 1210)
    sayed(cv, 748, 1210, 0.92, expr="happy", flip=True, arm_l=110, arm_r=104)


def s02(cv):
    palm_field(cv, sun_x=310, sun_y=440)
    palm_big(cv, 780, 1500, 1020, 5)
    sayed(cv, 380, 1540, 1.42, expr="sad", arm_l=26, arm_r=30)


def s03(cv):
    palm_field(cv, sun_x=320, sun_y=450)
    palm_big(cv, 800, 1500, 1020, 5)
    sayed(cv, 380, 1540, 1.42, expr="sad", arm_l=104, arm_r=98)


def s04(cv):
    palm_field(cv, sun_x=330, sun_y=450)
    palm_big(cv, 800, 1500, 1020, 5)
    grandpa(cv, 400, 1540, 1.50, expr="happy", arm_l=44, arm_r=30)
    sayed(cv, 700, 1540, 1.40, expr="worried", flip=True, arm_l=26, arm_r=30)


def s05(cv):
    palm_field(cv, sun_x=840, sun_y=430)
    palm_big(cv, 700, 1500, 1080, 5)
    grandpa(cv, 340, 1540, 1.48, expr="happy", arm_l=110, arm_r=104)
    sayed(cv, 520, 1540, 1.36, expr="worried", flip=True, arm_l=26, arm_r=30)


def s06(cv):
    palm_field(cv, sun_x=850, sun_y=440)
    palm_big(cv, 720, 1500, 1100, 5)
    grandpa(cv, 380, 1540, 1.48, expr="happy", arm_l=44, arm_r=30)


def s07(cv):
    palm_field(cv, sun_x=860, sun_y=440)
    palm_big(cv, 740, 1500, 1080, 5)
    sayed(cv, 400, 1540, 1.42, expr="worried", arm_l=110, arm_r=104)


def s08(cv):
    palm_field(cv, sun_x=860, sun_y=450)
    palm_big(cv, 720, 1500, 1080, 5)
    grandpa(cv, 400, 1540, 1.48, expr="happy", arm_l=110, arm_r=104)


def s09(cv):
    palm_field(cv, sun_x=870, sun_y=450)
    palm_big(cv, 760, 1500, 1060, 5)
    villager(cv, 300, 1560, 1.30, expr="happy", arm_l=26, arm_r=30)
    villager(cv, 470, 1580, 1.24, expr="happy", flip=True, arm_l=26, arm_r=30,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))
    sayed(cv, 900, 1560, 1.26, expr="worried", flip=True, arm_l=26, arm_r=30)


# ------------------------------------------------------------------- act 2
def s10(cv):
    market(cv)
    oldman(cv, 700, 1540, 1.42, expr="happy", flip=True, arm_l=110, arm_r=104)
    sayed(cv, 380, 1540, 1.40, expr="worried", arm_l=26, arm_r=30)


def s11(cv):
    market(cv)
    girl(cv, 720, 1540, s=1.36, expr="grin", flip=True, arm_l=110, arm_r=104)
    sayed(cv, 380, 1540, 1.40, expr="worried", arm_l=26, arm_r=30)


def s12(cv):
    palm_field(cv, sun_x=860, sun_y=450)
    palm_big(cv, 780, 1500, 1060, 5)
    sayed(cv, 400, 1540, 1.42, expr="sad", arm_l=104, arm_r=98, crouch=0.16)


def s13(cv):
    palm_field(cv, sun_x=860, sun_y=460)
    palm_big(cv, 780, 1500, 1060, 5)
    grandpa(cv, 400, 1540, 1.50, expr="happy", arm_l=110, arm_r=104)
    sayed(cv, 700, 1540, 1.38, expr="worried", flip=True, arm_l=26, arm_r=30)


def s14(cv):
    palm_field(cv, sun_x=870, sun_y=460)
    palm_big(cv, 800, 1500, 1060, 5)
    sayed(cv, 400, 1540, 1.42, expr="happy", arm_l=44, arm_r=30)
    P.jar(cv, 620, 1560, 160, 120, hx("#7FA6B4"))


def s15(cv):
    palm_field(cv, sun_x=870, sun_y=470)
    palm_big(cv, 800, 1500, 1060, 5)
    grandpa(cv, 400, 1540, 1.50, expr="happy", arm_l=110, arm_r=104)
    sayed(cv, 700, 1540, 1.40, expr="grin", flip=True, arm_l=26, arm_r=30)


def s16(cv):
    palm_field(cv, sun_x=850, sun_y=440)
    palm_big(cv, 720, 1500, 1080, 5)
    rope_hang(cv, 720, 620, 664, 1200)
    sayed(cv, 706, 1200, 0.92, expr="grin", flip=True, arm_l=110, arm_r=104)


def s17(cv):
    palm_field(cv, sun_x=850, sun_y=450)
    palm_big(cv, 780, 1500, 1060, 5)
    dates_in_hand(cv, 470, 1420, 6, 1.0)
    sayed(cv, 400, 1540, 1.42, expr="happy", arm_l=104, arm_r=98)


def s18(cv):
    palm_field(cv, sun_x=860, sun_y=450)
    palm_big(cv, 800, 1500, 1060, 5)
    basket_dates(cv, 620, 1560, 210, 110, 10)
    sayed(cv, 380, 1540, 1.40, expr="happy", arm_l=44, arm_r=30)


# ------------------------------------------------------------------- act 3
def s19(cv):
    market(cv)
    oldman(cv, 720, 1540, 1.42, expr="happy", flip=True, arm_l=44, arm_r=30)
    sayed(cv, 400, 1540, 1.40, expr="grin", arm_l=110, arm_r=104)
    basket_dates(cv, 560, 1560, 170, 90, 7)


def s20(cv):
    market(cv)
    oldman(cv, 700, 1540, 1.44, expr="grin", flip=True, arm_l=110, arm_r=104)
    basket_dates(cv, 480, 1560, 170, 90, 7)
    sayed(cv, 320, 1540, 1.36, expr="happy", arm_l=26, arm_r=30)


def s21(cv):
    K.kitchen(cv)
    girl(cv, 720, 1560, s=1.44, expr="happy", flip=True, arm_l=110, arm_r=104)
    sayed(cv, 400, 1560, 1.42, expr="grin", arm_l=26, arm_r=30)


def s22(cv):
    K.kitchen(cv)
    girl(cv, 400, 1560, s=1.46, expr="happy", arm_l=110, arm_r=104)
    sayed(cv, 700, 1560, 1.42, expr="happy", flip=True, arm_l=26, arm_r=30)


def s23(cv):
    palm_field(cv, sun_x=850, sun_y=440)
    palm_big(cv, 800, 1500, 1060, 5)
    P.jar(cv, 600, 1560, 150, 110, hx("#7FA6B4"))
    sayed(cv, 420, 1540, 1.42, expr="happy", arm_l=44, arm_r=30)


def s24(cv):
    palm_field(cv, sun_x=860, sun_y=450)
    palm_big(cv, 760, 1500, 1080, 5)
    sayed(cv, 400, 1540, 1.42, expr="grin", arm_l=110, arm_r=104)


def s25(cv):
    palm_field(cv, sun_x=870, sun_y=450)
    palm_big(cv, 780, 1500, 1060, 5)
    sayed(cv, 400, 1540, 1.42, expr="grin", arm_l=26, arm_r=30)


def s26(cv):
    palm_field(cv, sun_x=880, sun_y=460)
    palm_big(cv, 780, 1500, 1060, 5)
    grandpa(cv, 400, 1540, 1.50, expr="laugh", arm_l=110, arm_r=104)
    sayed(cv, 700, 1540, 1.40, expr="laugh", flip=True, arm_l=26, arm_r=30)


def s27(cv):
    market(cv)
    basket_dates(cv, 620, 1560, 230, 120, 12)
    villager(cv, 340, 1540, 1.32, expr="grin", arm_l=110, arm_r=104)
    villager(cv, 880, 1540, 1.28, expr="grin", flip=True, arm_l=108, arm_r=102,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))


def title_bg(cv):
    palm_field(cv, sun_x=850, sun_y=430)
    palm_big(cv, 740, 1500, 1080, 5)
    sayed(cv, 380, 1540, 1.40, expr="grin", arm_l=44, arm_r=30)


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
    dates_in_hand(cv, 540, 1800, 9, 2.6)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep53/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 53)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
