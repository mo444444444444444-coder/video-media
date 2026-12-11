#!/usr/bin/env python3
"""scenes_ep05.py - «الرَّحمَةُ لا تَضيع» (حكايات القرية ٥) — 27 plates.

Three acts, three sets (borrowed from the decor library):
  1-9   فناء بيت الجدة   (scenes_ep03.courtyard)
 10-18  السوق            (scenes_ep04.market + seller)
 19-27  شاطئ النيل       (scene_kit.village + boat)
"""
import math

import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
import scenes_ep04 as E4
from paperart import Canvas, hx, mix, shade

YUSUF_DRESS = (198, 210, 220)
YUSUF_VEST = (94, 108, 122)
YUSUF_HAIR = (52, 40, 34)
YUSUF_SKIN = (186, 130, 88)
BIRD_BODY = hx("#7C8FA8")
BIRD_WING = hx("#9FB2C6")
BIRD_BEAK = hx("#E0A24E")


def bird(cv, x, y, s=1.0, pose="sit", flip=False):
    """small paper bird. pose: sit / fly / sing / weak"""
    f = -1 if flip else 1
    lay = cv.layer((x - 120 * s, y - 120 * s, x + 120 * s, y + 100 * s))
    # tail
    lay.poly([(x - 26 * f * s, y - 4 * s), (x - 70 * f * s, y - 22 * s),
              (x - 66 * f * s, y + 4 * s), (x - 24 * f * s, y + 10 * s)], BIRD_BODY)
    # body
    lay.ell((x - 34 * s, y - 22 * s, x + 34 * s, y + 26 * s), BIRD_BODY)
    lay.ell((x - 22 * s, y - 16 * s, x + 16 * s, y + 14 * s), shade(BIRD_BODY, 1.12))
    # head
    lay.ell((x + 18 * f * s - 20 * s, y - 46 * s, x + 18 * f * s + 20 * s, y - 6 * s), BIRD_BODY)
    lay.ell((x + 30 * f * s - 7 * s, y - 34 * s, x + 30 * f * s + 3 * s, y - 24 * s), (250, 248, 240))
    lay.poly([(x + 34 * f * s, y - 26 * s), (x + 54 * f * s, y - 20 * s),
              (x + 34 * f * s, y - 14 * s)], BIRD_BEAK)
    # wing
    if pose == "fly":
        lay.poly([(x - 6 * s, y - 14 * s), (x - 16 * f * s, y - 74 * s),
                  (x + 22 * f * s, y - 40 * s), (x + 10 * s, y - 6 * s)], BIRD_WING)
        lay.poly([(x - 4 * s, y + 6 * s), (x - 30 * f * s, y + 44 * s),
                  (x + 18 * f * s, y + 30 * s), (x + 12 * s, y + 4 * s)], BIRD_WING)
    elif pose == "sing":
        lay.ell((x - 14 * s, y - 10 * s, x + 16 * s, y + 18 * s), BIRD_WING)
        lay.ell((x + 40 * f * s - 5 * s, y - 46 * s, x + 40 * f * s + 5 * s, y - 36 * s),
                shade(BIRD_BEAK, 1.2))
    else:
        lay.ell((x - 18 * s, y - 8 * s, x + 14 * s, y + 20 * s), BIRD_WING)
    # legs
    for dx in (-6, 8):
        lay.capsule((x + dx * s, y + 20 * s), (x + dx * s, y + 40 * s), 3 * s, BIRD_BEAK)
    lay.wobble(amp=0.8, seed=int(abs(x)) % 173)
    cv.paste(lay, shadow=dict(dx=3, dy=6, blur=8, alpha=45))


def nest_basket(cv, x, y, s=1.0, with_bird=True, pose="sit"):
    P.basket(cv, x, y, 150 * s, 104 * s, hx("#B8844E"), hx("#EFE0BE"))
    if with_bird:
        bird(cv, x - 4 * s, y - 104 * s, 0.95 * s, pose=pose)


def grains(cv, x, y, n=6, s=1.0):
    lay = cv.layer((x - 60 * s, y - 40 * s, x + 60 * s, y + 40 * s))
    for i in range(n):
        gx = x + (i - n / 2) * 13 * s
        gy = y + (i % 2) * 9 * s
        lay.ell((gx - 7 * s, gy - 5 * s, gx + 7 * s, gy + 5 * s), hx("#E2C27A"))
    cv.paste(lay, shadow=dict(dx=2, dy=4, blur=6, alpha=40))


def cup(cv, x, y, s=1.0):
    lay = cv.layer((x - 40 * s, y - 60 * s, x + 40 * s, y + 20 * s))
    lay.rr((x - 22 * s, y - 34 * s, x + 22 * s, y + 8 * s), 8 * s, hx("#EFE6CE"))
    lay.ell((x - 22 * s, y - 40 * s, x + 22 * s, y - 26 * s), hx("#FBF6E8"))
    cv.paste(lay, shadow=dict(dx=3, dy=6, blur=8, alpha=45))


def small_boat(cv, x, y, s=1.0):
    lay = cv.layer((x - 120 * s, y - 60 * s, x + 120 * s, y + 50 * s))
    lay.poly([(x - 80 * s, y - 6 * s), (x + 80 * s, y - 6 * s),
              (x + 54 * s, y + 30 * s), (x - 54 * s, y + 30 * s)], hx("#8A5C38"))
    lay.rr((x - 78 * s, y - 12 * s, x + 78 * s, y), 5 * s, hx("#A9773F"))
    lay.rr((x - 30 * s, y - 46 * s, x + 30 * s, y - 12 * s), 4 * s, hx("#B9C9CF"))
    lay.wobble(amp=0.9, seed=int(x) % 149)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=55))


def yusuf(cv, x, y, s=1.5, arm_l=12, arm_r=12, expr="happy", flip=False):
    F.boy(cv, x, y, s=s, arm_l=arm_l, arm_r=arm_r, expr=expr, flip=flip,
          dress=YUSUF_DRESS, vest=YUSUF_VEST, hair=YUSUF_HAIR, skin=YUSUF_SKIN)


# ------------------------------------------------------------------- act 1
def s01(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=840, sun_y=430)
    P.stool(cv, 470, 1520, 110, 110, hx("#9A6B44"))
    F.boy(cv, 470, 1480, s=1.44, crouch=1.30, expr="happy", arm_l=88, arm_r=92)
    cup(cv, 560, 1380, 1.0)


def s02(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=860, sun_y=420)
    P.speedlines(cv, 830, 1120, 5, 110, (250, 244, 226), 150, seed=19)
    F.boy(cv, 470, 1530, s=1.60, expr="shock", arm_l=64, arm_r=72, head_tilt=-6)


def s03(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=860, sun_y=430)
    bird(cv, 690, 1510, 1.45, pose="weak", flip=True)
    F.boy(cv, 520, 1530, s=1.62, crouch=0.95, expr="worried", arm_l=74, arm_r=68)


def s04(cv):
    E3.courtyard(cv, stage=2, tree_x=240, tree_h=430, sun_x=870, sun_y=430)
    F.boy(cv, 560, 1600, s=2.10, expr="happy", arm_l=86, arm_r=90)
    bird(cv, 560, 1210, 1.05, pose="sit")


def s05(cv):
    E3.courtyard(cv, stage=2, tree_x=240, tree_h=430, sun_x=850, sun_y=430)
    nest_basket(cv, 700, 1520, 1.35, True, "sit")
    F.boy(cv, 420, 1530, s=1.58, expr="happy", arm_l=96, arm_r=88)


def s06(cv):
    E3.courtyard(cv, stage=2, tree_x=240, tree_h=430, sun_x=830, sun_y=430)
    F.boy(cv, 400, 1530, s=1.58, expr="happy", arm_l=30, arm_r=26)
    F.granny(cv, 760, 1520, s=1.70, expr="happy", arm_l=62, arm_r=70, flip=True)


def s07(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=170, sun_y=380, sun_r=74)
    P.moon(cv, 930, 360, 50)
    nest_basket(cv, 700, 1520, 1.25, True, "sit")
    F.boy(cv, 420, 1530, s=1.54, expr="happy", arm_l=88, arm_r=80)


def s08(cv):
    E3.courtyard(cv, stage=2, tree_x=250, tree_h=430, sun_x=850, sun_y=430)
    nest_basket(cv, 720, 1530, 1.45, True, "fly")
    F.boy(cv, 420, 1530, s=1.56, expr="grin", arm_l=100, arm_r=94)


def s09(cv):
    E3.courtyard(cv, stage=2, tree_x=240, tree_h=430, sun_x=820, sun_y=440)
    F.granny(cv, 780, 1520, s=1.72, expr="happy", arm_l=24, arm_r=30, flip=True)
    F.boy(cv, 400, 1530, s=1.56, expr="happy", arm_l=104, arm_r=98)


# ------------------------------------------------------------------- act 2
def s10(cv):
    E4.market(cv, "day", sun_x=840, sun_y=420)
    F.boy(cv, 470, 1530, s=1.54, expr="happy", arm_l=94, arm_r=88)
    nest_basket(cv, 330, 1430, 0.9, True, "sit")


def s11(cv):
    E4.market(cv, "day", sun_x=800, sun_y=430)
    F.boy(cv, 380, 1530, s=1.50, expr="happy", arm_l=92, arm_r=86)
    nest_basket(cv, 250, 1440, 0.85, True, "sit")
    yusuf(cv, 760, 1520, 1.46, arm_l=16, arm_r=20, expr="happy", flip=True)


def s12(cv):
    E4.market(cv, "day", sun_x=780, sun_y=430)
    F.boy(cv, 420, 1560, s=1.90, expr="worried", arm_l=88, arm_r=84)
    yusuf(cv, 700, 1550, 1.86, arm_l=96, arm_r=100, expr="grin", flip=True)
    E4.coins(cv, 690, 1300, 4, 1.15)


def s13(cv):
    E4.market(cv, "day", sun_x=760, sun_y=430)
    F.boy(cv, 430, 1550, s=1.92, expr="worried", arm_l=112, arm_r=104)
    yusuf(cv, 720, 1540, 1.84, arm_l=20, arm_r=24, expr="sad", flip=True)


def s14(cv):
    E4.market(cv, "day", sun_x=760, sun_y=430)
    yusuf(cv, 640, 1560, s=2.05, arm_l=104, arm_r=110, expr="grin", flip=True)
    F.boy(cv, 300, 1570, s=1.86, expr="sad", arm_l=24, arm_r=28)


def s15(cv):
    E4.market(cv, "day", sun_x=780, sun_y=430)
    F.boy(cv, 500, 1560, s=2.00, expr="happy", arm_l=116, arm_r=110)
    bird(cv, 760, 1060, 0.95, pose="fly", flip=True)


def s16(cv):
    E4.market(cv, "day", sun_x=780, sun_y=430)
    yusuf(cv, 640, 1550, s=1.95, arm_l=18, arm_r=22, expr="sad", flip=True)
    F.boy(cv, 320, 1560, s=1.88, expr="happy", arm_l=92, arm_r=86)


def s17(cv):
    E4.market(cv, "day", sun_x=770, sun_y=430)
    F.boy(cv, 380, 1540, s=1.56, expr="happy", arm_l=100, arm_r=94)
    E4.seller(cv, 800, 1520, 1.62, expr="grin", arm_l=104, arm_r=98, flip=True)


def s18(cv):
    E4.market(cv, "day", sun_x=770, sun_y=430)
    E4.seller(cv, 620, 1550, 1.90, expr="happy", arm_l=92, arm_r=88, flip=True)
    grains(cv, 480, 1330, 7, 1.15)
    F.boy(cv, 300, 1560, s=1.84, expr="grin", arm_l=104, arm_r=98)


# ------------------------------------------------------------------- act 3
def s19(cv):
    K.village(cv, sun_x=250, sun_y=980, sun_r=120)
    E3._dim(cv, 26, (60, 24, 10))
    F.boy(cv, 620, 1530, s=1.56, expr="happy", arm_l=92, arm_r=86)
    nest_basket(cv, 470, 1450, 0.95, True, "sit")


def s20(cv):
    K.village(cv, sun_x=230, sun_y=990, sun_r=118)
    E3._dim(cv, 26, (60, 24, 10))
    F.boy(cv, 520, 1540, s=1.80, expr="happy", arm_l=112, arm_r=104)
    bird(cv, 660, 1200, 0.95, pose="fly", flip=True)


def s21(cv):
    K.village(cv, sun_x=220, sun_y=1000, sun_r=116)
    E3._dim(cv, 22, (60, 24, 10))
    bird(cv, 620, 1010, 1.10, pose="fly")
    bird(cv, 800, 940, 0.8, pose="fly", flip=True)
    F.boy(cv, 380, 1550, s=1.48, expr="grin", arm_l=108, arm_r=102)


def s22(cv):
    K.village(cv, sun_x=860, sun_y=980, sun_r=112)
    F.boy(cv, 640, 1540, s=1.52, expr="happy", arm_l=100, arm_r=94)
    F.granny(cv, 880, 1530, s=1.56, expr="happy", arm_l=24, arm_r=28, flip=True)


def s23(cv):
    K.village(cv, sun_x=840, sun_y=990, sun_r=110)
    bird(cv, 660, 1160, 0.95, pose="sing")
    small_boat(cv, 830, 1150, 0.85)
    F.boy(cv, 380, 1540, s=1.50, expr="shock", arm_l=104, arm_r=98)


def s24(cv):
    K.village(cv, sun_x=840, sun_y=990, sun_r=110)
    small_boat(cv, 850, 1150, 0.9)
    F.granny(cv, 640, 1530, s=1.62, expr="shock", arm_l=110, arm_r=104, flip=True)
    F.boy(cv, 380, 1540, s=1.48, expr="happy", arm_l=100, arm_r=94)


def s25(cv):
    K.village(cv, sun_x=830, sun_y=1000, sun_r=110)
    F.boy(cv, 520, 1550, s=1.70, expr="grin", arm_l=92, arm_r=86)
    small_boat(cv, 560, 1330, 0.62)


def s26(cv):
    K.village(cv, sun_x=180, sun_y=980, sun_r=104)
    F.granny(cv, 400, 1530, s=1.60, expr="happy", arm_l=24, arm_r=28)
    F.boy(cv, 700, 1540, s=1.50, expr="happy", arm_l=104, arm_r=98)


def s27(cv):
    K.village(cv, sun_x=200, sun_y=970, sun_r=106)
    F.granny(cv, 420, 1530, s=1.56, expr="happy", arm_l=24, arm_r=28)
    F.boy(cv, 680, 1540, s=1.46, expr="grin", arm_l=110, arm_r=104)
    bird(cv, 560, 900, 1.05, pose="fly")
    bird(cv, 700, 830, 0.8, pose="fly", flip=True)


def title_bg(cv):
    E3.courtyard(cv, stage=2, tree_x=280, tree_h=470, sun_x=830, sun_y=430)
    nest_basket(cv, 800, 1560, 1.15, True, "sit")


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
    P.lantern(cv, 132, 150, 175, glow=0.5)
    P.lantern(cv, 948, 150, 175, glow=0.5)
    nest_basket(cv, 300, 1850, 1.35, True, "sit")
    bird(cv, 800, 1560, 1.15, pose="fly")
    bird(cv, 940, 1470, 0.85, pose="fly", flip=True)
    lay = cv.layer((60, 1820, 1040, 1900))
    lay.line([(80, 1874), (300, 1860), (620, 1872), (1010, 1856)], 12, hx("#6E8B5A"))
    lay.wobble(amp=1.0, seed=67)
    cv.paste(lay)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep05/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 21)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.18 if n in ("s19", "s20", "s21") else 0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
