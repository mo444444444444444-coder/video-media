#!/usr/bin/env python3
"""scenes_ep54.py - «أَوَّلُ جَرَّة» (حكايات القرية ٥٤) — 27 plates.

Act 1 (1-9)   الوِرْشَة: الطِّين وَأَوَّل جَرَّة مايلة              workshop()
Act 2 (10-18) بابا بَيِعمِل قُدّامُه، وَالجَرَّة القديمة           workshop()
Act 3 (19-27) تاني وتالت ورابعة، وبَعدها المَغرب                  workshop() + K.kitchen
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade

CLAY = hx("#C0743E")
CLAY_D = hx("#9E5A2E")
CLAY_L = hx("#D08C50")
WOOD = hx("#A97B4C")
WOOD_D = hx("#8A5F38")
WATER = hx("#5E9AA0")
DRESS_F = hx("#DCD2BE")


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


def fares(cv, x, y, s=1.4, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=DRESS_F, vest=hx("#8A6A50"), crouch=crouch)


def father(cv, x, y, s=1.5, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#C9C0AC"), vest=hx("#6E6250"), hair=hx("#4A3A2C"), crouch=crouch)


def mother(cv, x, y, s=1.5, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.granny(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
             dress=hx("#8E7A5E"))


def wheel(cv, x, y_base, r=150, lump=True):
    """A potter's wheel: stone base, spinning disc, a lump of clay on top."""
    lay = cv.layer((x - r * 1.6, y_base - r * 2.6, x + r * 1.6, y_base + 24))
    lay.rr((x - 46, y_base - 120, x + 46, y_base), 14, WOOD_D)
    lay.rr((x - 110, y_base - 136, x + 110, y_base - 112), 16, WOOD)
    lay.ell((x - r, y_base - 190, x + r, y_base - 128), hx("#8B8071"))
    lay.ell((x - r * 0.86, y_base - 182, x + r * 0.86, y_base - 136), hx("#A79C8C"))
    lay.wobble(amp=1.1, seed=41)
    cv.paste(lay, shadow=dict(dx=7, dy=13, blur=15, alpha=80))
    if lump:
        clay(cv, x, y_base - 176, 0.9)


def clay(cv, x, y, s=1.0, colour=CLAY):
    lay = cv.layer((x - 120 * s, y - 130 * s, x + 120 * s, y + 40 * s))
    lay.ell((x - 60 * s, y - 74 * s, x + 60 * s, y - 4 * s), colour)
    lay.ell((x - 44 * s, y - 96 * s, x + 44 * s, y - 40 * s), shade(colour, 1.08))
    lay.ell((x - 20 * s, y - 104 * s, x + 16 * s, y - 70 * s), shade(colour, 1.16))
    lay.wobble(amp=1.2, seed=43)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=9, alpha=55))


def pot(cv, x, y_base, h=170, w=150, lean=0.0, water=False, broken=False, seedn=47):
    """A thrown jar; lean tilts the whole thing."""
    lay = cv.layer((x - w * 2, y_base - h * 2, x + w * 2, y_base + 30))
    if broken:
        for i in range(5):
            px = x - w * 0.5 + i * w * 0.3
            lay.poly([(px, y_base), (px + w * 0.26, y_base - 26),
                      (px + w * 0.1, y_base + 6)], CLAY_D)
    else:
        cx = x + lean
        lay.poly([(cx - w * 0.34, y_base), (cx + w * 0.34, y_base),
                  (cx + w * 0.5 + lean * 0.4, y_base - h * 0.55),
                  (cx - w * 0.5 + lean * 0.4, y_base - h * 0.55)], CLAY)
        lay.ell((cx - w * 0.5 + lean * 0.4, y_base - h * 0.78,
                 cx + w * 0.5 + lean * 0.4, y_base - h * 0.34), CLAY)
        lay.rr((cx - w * 0.26 + lean * 0.7, y_base - h, cx + w * 0.26 + lean * 0.7,
                y_base - h * 0.82), w * 0.18, CLAY_L)
        lay.ell((cx - w * 0.20 + lean * 0.7, y_base - h * 0.96,
                 cx + w * 0.20 + lean * 0.7, y_base - h * 0.84), shade(CLAY, 0.72))
        if water:
            lay.ell((cx - w * 0.20 + lean * 0.7, y_base - h * 0.94,
                     cx + w * 0.20 + lean * 0.7, y_base - h * 0.85), WATER)
        lay.ell((cx - w * 0.34 + lean * 0.2, y_base - h * 0.44,
                 cx - w * 0.10 + lean * 0.2, y_base - h * 0.18), shade(CLAY, 1.10))
    lay.wobble(amp=1.2, seed=seedn)
    cv.paste(lay, shadow=dict(dx=5, dy=10, blur=12, alpha=70))


def shelf_jars(cv, x, y, n=3, old=False):
    P.shelf(cv, x - 220, x + 220, y)
    for i in range(n):
        px = x - 150 + i * 150
        if old and i == 0:
            pot(cv, px, y - 6, 120, 100, lean=-26, seedn=51)
        else:
            pot(cv, px, y - 6, 130 + (i % 2) * 30, 110, seedn=53 + i)


def workshop(cv):
    K.kitchen(cv, table_shift=-40)
    # extra pots and a bench of clay lumps
    P.jar(cv, 960, 1520, 150, 120, CLAY)
    P.jar(cv, 880, 1560, 110, 92, CLAY_D)
    clay(cv, 200, 1580, 0.8)


def kitchen(cv):
    K.kitchen(cv)


# ------------------------------------------------------------------- act 1
def s01(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=True)
    father(cv, 380, 1580, 1.46, expr="happy", arm_l=44, arm_r=30)
    fares(cv, 900, 1580, 1.30, expr="happy", flip=True, arm_l=26, arm_r=30)


def s02(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=True)
    father(cv, 400, 1580, 1.48, expr="happy", arm_l=110, arm_r=104)
    fares(cv, 880, 1580, 1.32, expr="worried", flip=True, arm_l=26, arm_r=30)


def s03(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=True)
    fares(cv, 560, 1580, 1.36, expr="worried", arm_l=104, arm_r=98, crouch=0.20)


def s04(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=True)
    fares(cv, 560, 1580, 1.36, expr="laugh", arm_l=104, arm_r=98, crouch=0.16)


def s05(cv):
    workshop(cv)
    wheel(cv, 720, 1560, 150, lump=True)
    father(cv, 400, 1580, 1.48, expr="happy", arm_l=44, arm_r=30)
    fares(cv, 580, 1580, 1.34, expr="happy", arm_l=104, arm_r=98, crouch=0.14)


def s06(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=False)
    pot(cv, 700, 1400, 150, 140, lean=-38, seedn=57)
    fares(cv, 420, 1580, 1.36, expr="sad", arm_l=104, arm_r=98, crouch=0.18)


def s07(cv):
    workshop(cv)
    wheel(cv, 720, 1560, 150, lump=False)
    pot(cv, 720, 1400, 150, 140, lean=-44, seedn=57)
    fares(cv, 420, 1580, 1.36, expr="sad", arm_l=26, arm_r=30)


def s08(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=False)
    pot(cv, 700, 1560, 60, 130, broken=True, seedn=59)
    fares(cv, 400, 1580, 1.38, expr="sad", arm_l=110, arm_r=104)


def s09(cv):
    workshop(cv)
    wheel(cv, 720, 1560, 150, lump=False)
    clay(cv, 720, 1400, 0.85)
    father(cv, 400, 1580, 1.48, expr="sad", arm_l=104, arm_r=98)


# ------------------------------------------------------------------- act 2
def s10(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=False)
    pot(cv, 700, 1400, 175, 150, seedn=61)
    father(cv, 420, 1580, 1.46, expr="happy", arm_l=104, arm_r=98, crouch=0.18)


def s11(cv):
    workshop(cv)
    wheel(cv, 720, 1560, 150, lump=False)
    pot(cv, 720, 1400, 175, 150, seedn=61)
    father(cv, 420, 1580, 1.48, expr="happy", arm_l=110, arm_r=104)
    fares(cv, 900, 1580, 1.30, expr="worried", flip=True, arm_l=26, arm_r=30)


def s12(cv):
    workshop(cv)
    father(cv, 420, 1580, 1.48, expr="happy", arm_l=44, arm_r=30)
    fares(cv, 820, 1580, 1.32, expr="shock", flip=True, arm_l=112, arm_r=106)


def s13(cv):
    workshop(cv)
    shelf_jars(cv, 760, 1180, 2, old=True)
    father(cv, 420, 1580, 1.48, expr="happy", arm_l=110, arm_r=104)


def s14(cv):
    workshop(cv)
    shelf_jars(cv, 760, 1180, 2, old=True)
    fares(cv, 460, 1580, 1.38, expr="worried", arm_l=110, arm_r=104)


def s15(cv):
    workshop(cv)
    shelf_jars(cv, 760, 1180, 2, old=True)
    fares(cv, 460, 1580, 1.38, expr="worried", arm_l=26, arm_r=30)


def s16(cv):
    workshop(cv)
    shelf_jars(cv, 760, 1180, 2, old=True)
    father(cv, 420, 1580, 1.48, expr="happy", arm_l=104, arm_r=98)


def s17(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=True)
    fares(cv, 540, 1580, 1.36, expr="worried", arm_l=104, arm_r=98, crouch=0.18)


def s18(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=False)
    pot(cv, 700, 1400, 150, 140, lean=-18, seedn=63)
    fares(cv, 420, 1580, 1.36, expr="worried", arm_l=104, arm_r=98, crouch=0.16)


# ------------------------------------------------------------------- act 3
def s19(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=False)
    pot(cv, 700, 1400, 150, 140, lean=-16, seedn=63)
    fares(cv, 420, 1580, 1.38, expr="happy", arm_l=110, arm_r=104)


def s20(cv):
    workshop(cv)
    wheel(cv, 720, 1560, 150, lump=False)
    pot(cv, 720, 1400, 170, 145, seedn=65)
    fares(cv, 420, 1580, 1.38, expr="grin", arm_l=104, arm_r=98, crouch=0.14)


def s21(cv):
    workshop(cv)
    wheel(cv, 720, 1560, 150, lump=False)
    pot(cv, 720, 1400, 175, 150, water=True, seedn=67)
    fares(cv, 420, 1580, 1.38, expr="grin", arm_l=44, arm_r=30)


def s22(cv):
    workshop(cv)
    wheel(cv, 760, 1560, 150, lump=False)
    pot(cv, 760, 1400, 175, 150, water=True, seedn=67)
    fares(cv, 400, 1580, 1.38, expr="grin", arm_l=110, arm_r=104)
    father(cv, 940, 1580, 1.32, expr="happy", flip=True, arm_l=26, arm_r=30)


def s23(cv):
    workshop(cv)
    shelf_jars(cv, 760, 1180, 3, old=True)
    father(cv, 420, 1580, 1.48, expr="happy", arm_l=110, arm_r=104)


def s24(cv):
    kitchen(cv)
    mother(cv, 700, 1560, 1.50, expr="happy", flip=True, arm_l=110, arm_r=104)
    fares(cv, 380, 1580, 1.40, expr="grin", arm_l=26, arm_r=30)


def s25(cv):
    kitchen(cv)
    mother(cv, 420, 1560, 1.52, expr="happy", arm_l=110, arm_r=104)
    fares(cv, 760, 1580, 1.40, expr="happy", flip=True, arm_l=26, arm_r=30)


def s26(cv):
    kitchen(cv)
    mother(cv, 700, 1560, 1.50, expr="grin", flip=True, arm_l=44, arm_r=30)
    fares(cv, 400, 1580, 1.42, expr="grin", arm_l=110, arm_r=104)


def s27(cv):
    workshop(cv)
    shelf_jars(cv, 760, 1180, 3, old=True)
    father(cv, 400, 1580, 1.48, expr="grin", arm_l=110, arm_r=104)
    fares(cv, 900, 1580, 1.32, expr="grin", flip=True, arm_l=26, arm_r=30)


def title_bg(cv):
    workshop(cv)
    wheel(cv, 700, 1560, 150, lump=False)
    pot(cv, 700, 1400, 175, 150, water=True, seedn=67)
    fares(cv, 400, 1580, 1.36, expr="grin", arm_l=44, arm_r=30)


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
    pot(cv, 460, 1810, 210, 180, lean=-12, seedn=69)
    pot(cv, 700, 1810, 240, 200, seedn=71)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep54/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 54)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
