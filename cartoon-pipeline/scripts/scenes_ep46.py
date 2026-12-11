#!/usr/bin/env python3
"""scenes_ep46.py - «العُصفورُ اللي رَجَع» (حكايات القرية ٤٦) — 27 plates.

Act 1 (1-9)   البُستان والبِركة، وبعدها المطبخ             D.forest_oasis + K.kitchen
Act 2 (10-18) العُصفور بِيِخف، والقَفَص والشُّبّاك          K.kitchen + D.forest_oasis
Act 3 (19-27) الطَّيران، الشِّتا، والرَّبيع والعُش          D.field + D.forest_oasis
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep05 as E5
from paperart import hx

BODY = hx("#8FA9C6")
BODY_D = hx("#6E88A6")
WING = hx("#B9CBDD")
BEAK = hx("#E0A045")


def bird(cv, x, y, s=1.0, wing="fold", flip=False, tilt=0):
    """A small paper bird: wing='fold' | 'open' | 'hurt' (lying down)."""
    f = -1 if flip else 1
    lay = cv.layer((x - 150 * s, y - 150 * s, x + 150 * s, y + 120 * s))
    if wing == "hurt":
        lay.ell((x - 62 * s, y - 34 * s, x + 58 * s, y + 30 * s), BODY_D)
        lay.ell((x - 30 * s, y - 46 * s, x + 44 * s, y + 16 * s), BODY)
        lay.capsule((x - 40 * s, y - 6 * s), (x - 96 * s, y + 16 * s), 14 * s, BODY_D)
        lay.ell((x + 34 * s, y - 54 * s, x + 78 * s, y - 10 * s), BODY)
        lay.poly([(x + f * 74 * s, y - 36 * s), (x + f * 104 * s, y - 30 * s),
                  (x + f * 74 * s, y - 22 * s)], BEAK)
    else:
        lay.ell((x - 58 * s, y - 40 * s, x + 50 * s, y + 34 * s), BODY)
        lay.ell((x + 26 * s, y - 78 * s, x + 76 * s, y - 22 * s), BODY)
        lay.poly([(x + f * 72 * s, y - 56 * s), (x + f * 104 * s, y - 48 * s),
                  (x + f * 72 * s, y - 40 * s)], BEAK)
        lay.ell((x + f * 54 * s - 6 * s, y - 58 * s, x + f * 54 * s + 6 * s, y - 46 * s), hx("#2C2118"))
        if wing == "open":
            lay.poly([(x - 10 * s, y - 30 * s), (x - 120 * s, y - 96 * s),
                      (x - 30 * s, y + 10 * s)], WING)
            lay.poly([(x + 10 * s, y - 34 * s), (x + 118 * s, y - 104 * s),
                      (x + 34 * s, y + 6 * s)], WING)
        else:
            lay.poly([(x - 16 * s, y - 28 * s), (x - 74 * s, y - 6 * s),
                      (x - 6 * s, y + 24 * s)], WING)
        lay.capsule((x - 56 * s, y + 4 * s), (x - 96 * s, y + 18 * s), 10 * s, BODY_D)
    lay.wobble(amp=1.0, seed=83)
    if tilt:
        cv.paste(lay)
    else:
        cv.paste(lay, shadow=dict(dx=5, dy=9, blur=10, alpha=55))


def nest(cv, x, y, s=1.0):
    lay = cv.layer((x - 120 * s, y - 80 * s, x + 120 * s, y + 60 * s))
    lay.ell((x - 92 * s, y - 26 * s, x + 92 * s, y + 34 * s), hx("#B98A52"))
    lay.ell((x - 78 * s, y - 34 * s, x + 78 * s, y + 12 * s), hx("#D2A868"))
    for i in range(7):
        lay.line([(x - 80 * s + i * 24 * s, y + 26 * s), (x - 60 * s + i * 24 * s, y - 12 * s)],
                 5, hx("#A87B46"))
    lay.wobble(amp=1.2, seed=87)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=60))


def cage(cv, x, y, s=1.0):
    lay = cv.layer((x - 130 * s, y - 260 * s, x + 130 * s, y + 40 * s))
    lay.poly([(x - 96 * s, y), (x + 96 * s, y), (x + 78 * s, y - 200 * s),
              (x - 78 * s, y - 200 * s)], hx("#D9C6A6") + (235,))
    for i in range(6):
        lay.line([(x - 80 * s + i * 32 * s, y - 6 * s), (x - 64 * s + i * 32 * s, y - 196 * s)],
                 6, hx("#8A6A44"))
    lay.ell((x - 84 * s, y - 226 * s, x + 84 * s, y - 176 * s), hx("#8A6A44"))
    lay.capsule((x, y - 236 * s), (x, y - 262 * s), 8, hx("#8A6A44"))
    lay.wobble(amp=1.0, seed=91)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=60))


def window(cv, box=(620, 520, 980, 1020)):
    P.window(cv, box, night=False)


def garden(cv, sun_x=800, sun_y=420):
    D.forest_oasis(cv, sun_x=sun_x, sun_y=sun_y, pool=True, seed=5)


# ------------------------------------------------------------------- act 1
def s01(cv):
    garden(cv, 820, 420)
    F.boy(cv, 420, 1550, s=1.50, expr="worried", arm_l=96, arm_r=90)


def s02(cv):
    garden(cv, 830, 430)
    bird(cv, 640, 1500, 1.0, wing="hurt")
    F.boy(cv, 420, 1550, s=1.52, expr="sad", arm_l=104, arm_r=98)


def s03(cv):
    garden(cv, 840, 440)
    bird(cv, 660, 1480, 0.9, wing="hurt")
    F.boy(cv, 400, 1550, s=1.54, expr="worried", arm_l=100, arm_r=94)


def s04(cv):
    garden(cv, 850, 450)
    bird(cv, 520, 1330, 0.85, wing="hurt")
    F.boy(cv, 480, 1550, s=1.56, expr="sad", arm_l=110, arm_r=104)


def s05(cv):
    K.kitchen(cv)
    bird(cv, 700, 1290, 0.85, wing="fold")
    F.boy(cv, 420, 1540, s=1.50, expr="happy", arm_l=104, arm_r=98)


def s06(cv):
    K.kitchen(cv)
    bird(cv, 720, 1280, 0.85, wing="fold")
    F.granny(cv, 420, 1520, s=1.62, expr="worried", arm_l=100, arm_r=94)


def s07(cv):
    K.kitchen(cv)
    bird(cv, 700, 1270, 0.85, wing="fold")
    F.boy(cv, 430, 1540, s=1.54, expr="happy", arm_l=112, arm_r=106)


def s08(cv):
    K.kitchen(cv)
    F.granny(cv, 460, 1520, s=1.64, expr="sad", arm_l=24, arm_r=28)


def s09(cv):
    K.kitchen(cv)
    bird(cv, 690, 1260, 0.9, wing="fold")
    F.boy(cv, 420, 1540, s=1.52, expr="happy", arm_l=104, arm_r=98)


# ------------------------------------------------------------------- act 2
def s10(cv):
    K.kitchen(cv)
    bird(cv, 700, 1240, 0.95, wing="open")
    F.boy(cv, 420, 1540, s=1.50, expr="grin", arm_l=110, arm_r=104)


def s11(cv):
    K.kitchen(cv)
    bird(cv, 660, 1180, 0.95, wing="open")
    F.boy(cv, 420, 1540, s=1.54, expr="grin", arm_l=112, arm_r=106)


def s12(cv):
    K.kitchen(cv)
    window(cv)
    bird(cv, 760, 1000, 0.9, wing="fold")
    F.boy(cv, 380, 1540, s=1.48, expr="worried", arm_l=96, arm_r=90)


def s13(cv):
    K.kitchen(cv)
    window(cv)
    bird(cv, 760, 990, 0.9, wing="fold")
    F.boy(cv, 400, 1540, s=1.50, expr="sad", arm_l=100, arm_r=94)


def s14(cv):
    K.kitchen(cv)
    window(cv)
    F.granny(cv, 720, 1520, s=1.58, expr="happy", arm_l=104, arm_r=98, flip=True)
    F.boy(cv, 380, 1540, s=1.46, expr="worried", arm_l=30, arm_r=26)


def s15(cv):
    K.kitchen(cv)
    cage(cv, 700, 1480, 0.9)
    F.boy(cv, 400, 1540, s=1.50, expr="happy", arm_l=104, arm_r=98)


def s16(cv):
    K.kitchen(cv)
    cage(cv, 720, 1480, 0.9)
    window(cv, (200, 520, 520, 1020))
    bird(cv, 340, 1000, 0.85, wing="fold")
    F.boy(cv, 560, 1540, s=1.48, expr="sad", arm_l=26, arm_r=30)


def s17(cv):
    K.kitchen(cv)
    cage(cv, 760, 1480, 0.9)
    window(cv, (200, 520, 520, 1020))
    F.granny(cv, 420, 1520, s=1.58, expr="happy", arm_l=104, arm_r=98)


def s18(cv):
    K.kitchen(cv)
    cage(cv, 780, 1480, 0.9)
    F.boy(cv, 400, 1540, s=1.52, expr="sad", arm_l=24, arm_r=28)


# ------------------------------------------------------------------- act 3
def s19(cv):
    K.kitchen(cv)
    window(cv)
    bird(cv, 760, 980, 0.9, wing="fold")
    F.boy(cv, 400, 1540, s=1.52, expr="sad", arm_l=100, arm_r=94)


def s20(cv):
    K.kitchen(cv)
    window(cv)
    bird(cv, 780, 960, 0.9, wing="open")
    F.boy(cv, 420, 1540, s=1.54, expr="sad", arm_l=104, arm_r=98)


def s21(cv):
    garden(cv, 850, 430)
    bird(cv, 700, 900, 0.8, wing="open")
    F.boy(cv, 420, 1550, s=1.50, expr="sad", arm_l=104, arm_r=98)


def s22(cv):
    garden(cv, 860, 440)
    F.boy(cv, 460, 1550, s=1.52, expr="sad", arm_l=26, arm_r=30)
    F.granny(cv, 740, 1540, s=1.56, expr="worried", arm_l=100, arm_r=94, flip=True)


def s23(cv):
    D.field(cv, night=False, crop="wheat", sun_x=840, sun_y=430)
    F.boy(cv, 460, 1550, s=1.50, expr="sad", arm_l=26, arm_r=30)


def s24(cv):
    garden(cv, 850, 430)
    bird(cv, 760, 1180, 0.9, wing="fold")
    nest(cv, 760, 1240, 0.9)
    F.boy(cv, 380, 1550, s=1.50, expr="happy", arm_l=108, arm_r=102)


def s25(cv):
    garden(cv, 840, 430)
    nest(cv, 740, 1200, 1.0)
    bird(cv, 740, 1140, 0.9, wing="open")
    F.granny(cv, 420, 1540, s=1.56, expr="happy", arm_l=104, arm_r=98)


def s26(cv):
    garden(cv, 830, 430)
    nest(cv, 760, 1210, 1.0)
    bird(cv, 760, 1150, 0.9, wing="fold")
    F.boy(cv, 420, 1550, s=1.56, expr="grin", arm_l=112, arm_r=106)


def s27(cv):
    garden(cv, 820, 420)
    nest(cv, 740, 1200, 1.0)
    bird(cv, 740, 1140, 0.9, wing="open")
    F.granny(cv, 380, 1540, s=1.54, expr="happy", arm_l=104, arm_r=98)
    F.boy(cv, 660, 1550, s=1.48, expr="grin", arm_l=108, arm_r=102)


def title_bg(cv):
    garden(cv, 830, 420)
    bird(cv, 620, 1180, 1.1, wing="open")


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
    nest(cv, 300, 1800, 1.0)
    bird(cv, 300, 1740, 0.85, wing="fold")
    bird(cv, 780, 1760, 0.75, wing="open")


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep46/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 46)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
