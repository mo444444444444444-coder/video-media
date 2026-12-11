#!/usr/bin/env python3
"""scenes_ep56.py - «البِطِّيخةُ اللي اتقَسَمت» (حكايات القرية ٥٦) — 27 plates.

Act 1 (1-9)   الحَقل: البِطِّيخة وَالشَّد                         melon_field()
Act 2 (10-18) الجَدَّة وَالسِّكِّينة، والقِسمة                   melon_field()
Act 3 (19-27) بِطِّيخة تانية، وبَعدها التَّمرة                   melon_field() + village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade

RIND = hx("#4E8C4A")
RIND_D = hx("#3B6E39")
RIND_L = hx("#6FA85E")
FLESH = hx("#D8564E")
FLESH_L = hx("#E8766A")
SEED = hx("#3A2A22")
KNIFE = hx("#B9BEC4")
HANDLE = hx("#8A5F38")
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


def grandma(cv, x, y, s=1.46, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.granny(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
             dress=hx("#8E7A5E"))


def villager(cv, x, y, s=1.34, expr="happy", flip=False, arm_l=16, arm_r=20, dress=None, vest=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=dress or hx("#DCD0B4"), vest=vest or hx("#7C6A52"))


def melon(cv, x, y, r=90, seedn=11, cut=False, half=False):
    """A watermelon on the ground; cut=True shows a cut face."""
    lay = cv.layer((x - r * 2.2, y - r * 2.4, x + r * 2.2, y + r))
    lay.ell((x - r * 1.35, y - r * 1.1, x + r * 1.35, y + r * 0.2), RIND_D)
    lay.ell((x - r * 1.28, y - r * 1.05, x + r * 1.28, y + r * 0.08), RIND)
    for i in range(5):
        lay.capsule((x - r * 0.9 + i * r * 0.45, y - r * 0.95),
                    (x - r * 0.7 + i * r * 0.45, y - r * 0.05), r * 0.10, RIND_L)
    if cut:
        lay.ell((x - r * 0.9, y - r * 1.6, x + r * 0.9, y - r * 0.5), FLESH)
        lay.ell((x - r * 0.78, y - r * 1.5, x + r * 0.78, y - r * 0.62), FLESH_L)
        for i in range(5):
            sx = x - r * 0.5 + (i % 3) * r * 0.45
            sy = y - r * 1.25 + (i // 3) * r * 0.26
            lay.ell((sx - 7, sy - 11, sx + 7, sy + 11), SEED)
    lay.wobble(amp=1.2, seed=seedn)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=14, alpha=75))


def melon_half(cv, x, y, r=100, seedn=13, flip=False):
    """A half melon standing on its rind, flesh facing the camera."""
    f = -1 if flip else 1
    lay = cv.layer((x - r * 1.6, y - r * 2.2, x + r * 1.6, y + 20))
    lay.ell((x - r, y - r * 1.9, x + r, y - r * 0.1), RIND_D)
    lay.ell((x - r * 0.92, y - r * 1.82, x + r * 0.92, y - r * 0.18), FLESH)
    lay.ell((x - r * 0.80, y - r * 1.74, x + r * 0.80, y - r * 0.26), FLESH_L)
    lay.ell((x - r * 0.98, y - r * 0.42, x + r * 0.98, y - r * 0.02), RIND)
    for i in range(4):
        sx = x - r * 0.45 + (i % 2) * r * 0.55 * f
        sy = y - r * 1.2 + (i // 2) * r * 0.45
        lay.ell((sx - 8, sy - 12, sx + 8, sy + 12), SEED)
    lay.wobble(amp=1.2, seed=seedn)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=14, alpha=75))


def knife(cv, x, y, s=1.0, angle=0.0):
    lay = cv.layer((x - 200 * s, y - 200 * s, x + 200 * s, y + 200 * s))
    lay.rr((x - 120 * s, y - 12 * s, x + 10 * s, y + 12 * s), 6 * s, KNIFE)
    lay.rr((x - 12 * s, y - 14 * s, x + 110 * s, y + 14 * s), 10 * s, HANDLE)
    lay.wobble(amp=1.0, seed=17)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=9, alpha=55))


def melon_field(cv, sun_x=840, sun_y=430, crop="corn"):
    D.field(cv, crop=crop, sun_x=sun_x, sun_y=sun_y)


def village(cv, sun_x=850, sun_y=440):
    K.village(cv, sun_x=sun_x, sun_y=sun_y)


# ------------------------------------------------------------------- act 1
def s01(cv):
    melon_field(cv)
    melon(cv, 720, 1520, 96, 11)
    saad(cv, 380, 1560, 1.38, expr="grin", arm_l=110, arm_r=104)
    ammar(cv, 920, 1560, 1.34, expr="grin", flip=True, arm_l=110, arm_r=104)


def s02(cv):
    melon_field(cv)
    melon(cv, 700, 1520, 96, 11)
    saad(cv, 400, 1560, 1.38, expr="happy", arm_l=44, arm_r=30)
    ammar(cv, 900, 1560, 1.34, expr="worried", flip=True, arm_l=26, arm_r=30)


def s03(cv):
    melon_field(cv)
    melon(cv, 700, 1520, 96, 11)
    ammar(cv, 400, 1560, 1.38, expr="happy", arm_l=44, arm_r=30)
    saad(cv, 900, 1560, 1.34, expr="worried", flip=True, arm_l=26, arm_r=30)


def s04(cv):
    melon_field(cv)
    melon(cv, 700, 1520, 96, 11)
    saad(cv, 480, 1560, 1.36, expr="sad", arm_l=104, arm_r=98)
    ammar(cv, 900, 1560, 1.32, expr="sad", flip=True, arm_l=104, arm_r=98)


def s05(cv):
    melon_field(cv)
    melon(cv, 700, 1520, 96, 11)
    grandma(cv, 300, 1560, 1.44, expr="worried", arm_l=110, arm_r=104)
    saad(cv, 560, 1560, 1.30, expr="worried", arm_l=26, arm_r=30)
    ammar(cv, 880, 1560, 1.26, expr="worried", flip=True, arm_l=26, arm_r=30)


def s06(cv):
    melon_field(cv)
    melon(cv, 720, 1520, 96, 11)
    grandma(cv, 400, 1560, 1.46, expr="happy", arm_l=110, arm_r=104)


def s07(cv):
    melon_field(cv)
    melon(cv, 740, 1520, 96, 11)
    saad(cv, 420, 1560, 1.34, expr="sad", arm_l=26, arm_r=30)
    ammar(cv, 620, 1580, 1.28, expr="sad", flip=True, arm_l=26, arm_r=30)


def s08(cv):
    melon_field(cv)
    melon(cv, 760, 1520, 96, 11)
    grandma(cv, 400, 1560, 1.46, expr="happy", arm_l=44, arm_r=30)
    knife(cv, 620, 1420, 0.9)


def s09(cv):
    melon_field(cv)
    melon(cv, 800, 1520, 96, 11)
    saad(cv, 420, 1560, 1.36, expr="worried", arm_l=44, arm_r=30)
    knife(cv, 560, 1440, 0.85)
    grandma(cv, 940, 1560, 1.30, expr="happy", flip=True, arm_l=26, arm_r=30)


# ------------------------------------------------------------------- act 2
def s10(cv):
    melon_field(cv)
    melon(cv, 800, 1520, 96, 11)
    grandma(cv, 400, 1560, 1.46, expr="happy", arm_l=110, arm_r=104)
    ammar(cv, 900, 1560, 1.32, expr="worried", flip=True, arm_l=26, arm_r=30)


def s11(cv):
    melon_field(cv)
    melon(cv, 780, 1520, 96, 11)
    knife(cv, 620, 1440, 0.85)
    saad(cv, 420, 1560, 1.36, expr="worried", arm_l=44, arm_r=30)


def s12(cv):
    melon_field(cv)
    melon_half(cv, 480, 1540, 104, 13)
    melon_half(cv, 700, 1540, 104, 15, flip=True)
    saad(cv, 300, 1580, 1.28, expr="happy", arm_l=44, arm_r=30)
    knife(cv, 900, 1480, 0.85)


def s13(cv):
    melon_field(cv)
    melon_half(cv, 480, 1540, 104, 13)
    melon_half(cv, 700, 1540, 104, 15, flip=True)
    ammar(cv, 400, 1580, 1.34, expr="worried", arm_l=104, arm_r=98, crouch=0.16)


def s14(cv):
    melon_field(cv)
    melon_half(cv, 460, 1540, 104, 13)
    melon_half(cv, 680, 1540, 104, 15, flip=True)
    ammar(cv, 880, 1580, 1.32, expr="laugh", flip=True, arm_l=110, arm_r=104)


def s15(cv):
    melon_field(cv)
    melon_half(cv, 480, 1540, 100, 13)
    melon_half(cv, 680, 1540, 100, 15, flip=True)
    saad(cv, 320, 1600, 1.26, expr="grin", arm_l=104, arm_r=98, crouch=0.40)
    ammar(cv, 860, 1600, 1.24, expr="grin", flip=True, arm_l=104, arm_r=98, crouch=0.40)


def s16(cv):
    melon_field(cv)
    ammar(cv, 420, 1580, 1.34, expr="worried", arm_l=110, arm_r=104)
    saad(cv, 700, 1580, 1.30, expr="happy", flip=True, arm_l=26, arm_r=30)


def s17(cv):
    melon_field(cv)
    saad(cv, 420, 1580, 1.34, expr="happy", arm_l=110, arm_r=104)
    ammar(cv, 700, 1580, 1.30, expr="worried", flip=True, arm_l=26, arm_r=30)


def s18(cv):
    melon_field(cv)
    grandma(cv, 400, 1560, 1.46, expr="laugh", arm_l=110, arm_r=104)
    saad(cv, 700, 1580, 1.26, expr="grin", flip=True, arm_l=26, arm_r=30)
    ammar(cv, 880, 1580, 1.22, expr="grin", flip=True, arm_l=26, arm_r=30)


# ------------------------------------------------------------------- act 3
def s19(cv):
    melon_field(cv, sun_x=860, sun_y=450)
    melon(cv, 720, 1520, 96, 21)
    saad(cv, 400, 1560, 1.34, expr="grin", arm_l=110, arm_r=104)
    ammar(cv, 920, 1560, 1.30, expr="grin", flip=True, arm_l=110, arm_r=104)


def s20(cv):
    melon_field(cv, sun_x=860, sun_y=450)
    melon(cv, 740, 1520, 96, 21)
    saad(cv, 400, 1560, 1.34, expr="happy", arm_l=44, arm_r=30)
    ammar(cv, 900, 1560, 1.30, expr="happy", flip=True, arm_l=44, arm_r=30)


def s21(cv):
    melon_field(cv, sun_x=870, sun_y=460)
    melon_half(cv, 480, 1540, 104, 23)
    melon_half(cv, 700, 1540, 104, 25, flip=True)
    ammar(cv, 300, 1580, 1.28, expr="happy", arm_l=44, arm_r=30)
    knife(cv, 900, 1480, 0.8)


def s22(cv):
    melon_field(cv, sun_x=870, sun_y=460)
    melon_half(cv, 500, 1540, 96, 23)
    saad(cv, 320, 1600, 1.24, expr="grin", arm_l=104, arm_r=98, crouch=0.36)
    ammar(cv, 820, 1600, 1.22, expr="grin", flip=True, arm_l=104, arm_r=98, crouch=0.36)


def s23(cv):
    village(cv)
    villager(cv, 320, 1560, 1.26, expr="happy", arm_l=44, arm_r=30)
    villager(cv, 520, 1580, 1.20, expr="happy", flip=True, arm_l=26, arm_r=30,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))
    saad(cv, 760, 1560, 1.22, expr="grin", arm_l=110, arm_r=104)


def s24(cv):
    village(cv)
    villager(cv, 720, 1560, 1.16, expr="worried", flip=True, arm_l=26, arm_r=30,
             dress=hx("#E2C9A6"), vest=hx("#8A6A50"))
    saad(cv, 380, 1560, 1.34, expr="happy", arm_l=26, arm_r=30)


def s25(cv):
    village(cv)
    villager(cv, 720, 1560, 1.18, expr="happy", flip=True, arm_l=44, arm_r=30,
             dress=hx("#E2C9A6"), vest=hx("#8A6A50"))
    saad(cv, 380, 1560, 1.34, expr="grin", arm_l=110, arm_r=104)


def s26(cv):
    village(cv)
    villager(cv, 700, 1560, 1.18, expr="grin", flip=True, arm_l=110, arm_r=104,
             dress=hx("#E2C9A6"), vest=hx("#8A6A50"))
    saad(cv, 380, 1560, 1.34, expr="happy", arm_l=26, arm_r=30)


def s27(cv):
    village(cv)
    grandma(cv, 860, 1560, 1.38, expr="happy", flip=True, arm_l=110, arm_r=104)
    saad(cv, 400, 1560, 1.36, expr="grin", arm_l=110, arm_r=104)


def title_bg(cv):
    melon_field(cv, sun_x=850, sun_y=430)
    melon(cv, 740, 1520, 104, 11)
    saad(cv, 400, 1560, 1.34, expr="grin", arm_l=44, arm_r=30)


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
    melon_half(cv, 440, 1810, 120, 31)
    melon_half(cv, 680, 1810, 120, 33, flip=True)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep56/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 56)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
