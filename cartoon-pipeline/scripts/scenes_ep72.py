#!/usr/bin/env python3
"""scenes_ep72.py - «شَمسية في المَطَر» (حكايات القَرية ٧٢) — 27 plates.

Act 1 (1-7)   الشَّارِع تَحت المَطَر: الشَّمسية                      rainy lane
Act 2 (8-19)  الشَّارِع + باب البيت: يوسُف بيدّي الشَّمسية             rainy lane, doorway
Act 3 (20-27) الشَّمس + المَدرَسة: الشَّمسية الوَرَق                   sunny yard
"""
import math
import random

import figures as F
import props as P
import scene_kit as K
from paperart import hx, shade
from scenes_ep58 import girl
from scenes_ep59 import umm, village
from scenes_ep68 import door_house
from scenes_ep70 import yard

RAIN = (206, 226, 236)
DARK = (0.0, hx("#7C8E9C"))
MID = (0.55, hx("#9FB0B8"))
LOW = (1.0, hx("#B9C4C2"))
SKY_SUN = [(0.0, hx("#CFE3DE")), (0.45, hx("#EBD9B4")), (1.0, hx("#E9CE9E"))]


# ------------------------------------------------------------------ people
def youssef(cv, x, y, s=1.24, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#D8E0C4"), vest=hx("#5E7A8C"), crouch=crouch)


def kid(cv, x, y, s=1.06, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#E0D2B4"), vest=hx("#8C6E58"), crouch=crouch)


# ------------------------------------------------------------------- props
def mother(cv, x, y, s=1.30, expr="happy", flip=False, arm_l=16, arm_r=20):
    SC = hx("#2E6B66")
    SC_D = hx("#24564F")
    hy = y - 250 * s
    lay = cv.layer((x - 200 * s, y - 440 * s, x + 200 * s, y + 30 * s))
    lay.rr((x - 100 * s, hy + 10 * s, x - 44 * s, y - 150 * s), 30 * s, SC)
    lay.rr((x + 44 * s, hy + 10 * s, x + 100 * s, y - 150 * s), 30 * s, SC)
    lay.rr((x - 96 * s, y - 230 * s, x + 96 * s, y - 150 * s), 34 * s, SC)
    lay.rr((x - 82 * s, hy - 118 * s, x + 82 * s, hy + 28 * s), 44 * s, SC)
    lay.wobble(amp=1.1, seed=int(abs(x)) % 733)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=13, alpha=55))
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCCBAE"), vest=hx("#7E6A5A"), hair=SC)
    lay = cv.layer((x - 120 * s, hy - 130 * s, x + 120 * s, hy + 40 * s))
    lay.arc((x - 76 * s, hy - 116 * s, x + 76 * s, hy + 8 * s), 198, 342, 15 * s, SC_D)
    cv.paste(lay)


def umbrella(cv, x, y, w=340, colour=hx("#C0392B"), open_=True, tilt=0.0):
    """open_=True: canopy centred on x with the grip at y. open_=False: furled,
    the grip sits at y and the canopy stands above it."""
    lay = cv.layer((x - w, y - w * 1.1, x + w, y + w * 0.5))
    if not open_:
        lay.capsule((x, y - w * 0.62), (x, y - 10), 11, hx("#6E5238"))
        lay.rr((x - w * 0.075, y - w * 0.98, x + w * 0.075, y - w * 0.30), 18, colour)
        for i in range(3):
            lay.rr((x - w * 0.085, y - w * 0.86 + i * w * 0.16, x + w * 0.085,
                    y - w * 0.83 + i * w * 0.16), 5, shade(colour, 0.84))
        lay.arc((x - w * 0.12, y - w * 0.06, x + w * 0.04, y + w * 0.06), 0, 180, 10,
                hx("#6E5238"))
        lay.wobble(amp=0.9, seed=int(abs(x)) % 293)
        cv.paste(lay, shadow=dict(dx=5, dy=9, blur=11, alpha=50))
        return
    lay.capsule((x, y - w * 0.34), (x, y + w * 0.36), 13, hx("#6E5238"))
    lay.chord((x - w * 0.50, y - w * 0.86, x + w * 0.50, y - w * 0.30), 180, 360, colour)
    lay.arc((x - w * 0.52, y - w * 0.86, x + w * 0.52, y + w * 0.10), 180, 360, 8,
            shade(colour, 0.86))
    for i in range(3):
        lay.capsule((x - w * 0.34 + i * w * 0.34, y - w * 0.60),
                    (x - w * 0.20 + i * w * 0.34, y - w * 0.34), 4, shade(colour, 0.9))
    lay.capsule((x - 14, y + w * 0.30), (x + 26, y + w * 0.34), 12, hx("#6E5238"))
    lay.wobble(amp=1.0, seed=int(abs(x)) % 293)
    cv.paste(lay, shadow=dict(dx=6, dy=11, blur=13, alpha=55))


def rain(cv, n=210, slant=0.32, alpha=95, seed=7):
    rnd = random.Random(seed)
    lay = cv.layer((0, 0, 1080, 1920))
    for _ in range(n):
        x = rnd.uniform(-60, 1140)
        y = rnd.uniform(120, 1760)
        ln = rnd.uniform(46, 96)
        lay.line([(x, y), (x - ln * slant, y + ln)], rnd.choice([3, 4]), RAIN + (alpha,))
    cv.paste(lay)


def puddle(cv, x, y, w=380):
    lay = cv.layer((x - w, y - w * 0.5, x + w, y + w * 0.4))
    lay.ell((x - w * 0.46, y - w * 0.15, x + w * 0.46, y + w * 0.15), hx("#8FA9B8"))
    lay.ell((x - w * 0.28, y - w * 0.08, x + w * 0.18, y + w * 0.07), hx("#B7D8CE"))
    lay.wobble(amp=1.3, seed=int(abs(x)) % 191)
    cv.paste(lay)


# ------------------------------------------------------------------- sets
def rain_lane(cv, sun_x=320, sun_y=430, puddles=True, tree=True):
    village(cv, sun_x=sun_x, sun_y=sun_y)
    # grey the sky down over the sunny village
    lay = cv.layer((0, 0, 1080, 1500))
    lay.rr((-30, -30, 1110, 1500), 0, (120, 136, 146, 132))
    cv.paste(lay)
    if tree:
        lay = cv.layer((760, 760, 1080, 1500))
        lay.rr((900, 900, 948, 1500), 16, hx("#6E5136"))
        for (cx_, cy_, r) in [(930, 860, 150), (820, 940, 120), (1010, 950, 110)]:
            lay.ell((cx_ - r, cy_ - r * 0.8, cx_ + r, cy_ + r * 0.8), hx("#4E7C58"))
        lay.wobble(amp=1.4, seed=37)
        cv.paste(lay, shadow=dict(dx=7, dy=12, blur=15, alpha=65))
    if puddles:
        puddle(cv, 520, 1700, 420)
        puddle(cv, 850, 1620, 260)


def house_window(cv, x0=870, y0=900, x1=980, y1=990):
    """A real window: wooden frame, two cross bars, a sill under it."""
    lay = cv.layer((x0 - 20, y0 - 20, x1 + 20, y1 + 30))
    lay.rr((x0 - 9, y0 - 9, x1 + 9, y1 + 9), 6, hx("#6E4A2E"))
    lay.rr((x0, y0, x1, y1), 3, hx("#9ACBD6"))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    lay.rr((cx - 5, y0, cx + 5, y1), 0, hx("#6E4A2E"))
    lay.rr((x0, cy - 5, x1, cy + 5), 0, hx("#6E4A2E"))
    lay.rr((x0 - 18, y1 + 8, x1 + 18, y1 + 22), 4, hx("#B9885A"))
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=11, alpha=60))


def wet_door(cv):
    village(cv, sun_x=860, sun_y=430)
    lay = cv.layer((0, 0, 1080, 1500))
    lay.rr((-30, -30, 1110, 1500), 0, (120, 136, 146, 130))
    cv.paste(lay)
    door_house(cv, 700)
    house_window(cv)
    puddle(cv, 460, 1700, 380)


# ------------------------------------------------------------------- act 1
def s01(cv):
    rain_lane(cv, puddles=False)
    rain(cv, 150, seed=3)


def s02(cv):
    rain_lane(cv, puddles=False, tree=False)
    youssef(cv, 480, 1620, 1.20, expr="happy", arm_l=40, arm_r=30)
    umbrella(cv, 566, 1470, 300, open_=False)


def s03(cv):
    rain_lane(cv)
    rain(cv, 240, seed=5)
    youssef(cv, 460, 1620, 1.20, expr="shock", arm_l=20, arm_r=90)


def s04(cv):
    rain_lane(cv, sun_x=860, sun_y=450)
    rain(cv, 220, seed=9)
    youssef(cv, 500, 1620, 1.20, expr="happy", arm_l=40, arm_r=100)
    umbrella(cv, 560, 1280, 380)


def s05(cv):
    rain_lane(cv)
    rain(cv, 220, seed=11)
    kid(cv, 880, 1620, 1.04, expr="sad", flip=True, arm_l=90, arm_r=84, crouch=0.20)


def s06(cv):
    rain_lane(cv, sun_x=860, sun_y=450)
    rain(cv, 230, seed=13)
    kid(cv, 860, 1620, 1.04, expr="sad", flip=True, arm_l=90, arm_r=84, crouch=0.25)
    puddle(cv, 700, 1700, 300)


def s07(cv):
    rain_lane(cv)
    rain(cv, 210, seed=15)
    youssef(cv, 420, 1620, 1.18, expr="worried", arm_l=40, arm_r=100)
    umbrella(cv, 480, 1290, 360)
    kid(cv, 880, 1620, 1.04, expr="sad", flip=True, arm_l=90, arm_r=84, crouch=0.20)


# ------------------------------------------------------------------- act 2
def s08(cv):
    rain_lane(cv, sun_x=320, sun_y=450)
    rain(cv, 200, seed=17)
    youssef(cv, 440, 1620, 1.18, expr="happy", arm_l=40, arm_r=100)
    umbrella(cv, 520, 1290, 380)
    kid(cv, 820, 1620, 1.04, expr="worried", flip=True, arm_l=40, arm_r=30)


def s09(cv):
    rain_lane(cv)
    rain(cv, 200, seed=19)
    kid(cv, 720, 1620, 1.06, expr="worried", flip=True, arm_l=16, arm_r=70)
    youssef(cv, 380, 1620, 1.16, expr="happy", arm_l=40, arm_r=100)
    umbrella(cv, 460, 1300, 340)


def s10(cv):
    rain_lane(cv, sun_x=860, sun_y=450)
    rain(cv, 190, seed=21)
    youssef(cv, 380, 1620, 1.18, expr="happy", arm_l=104, arm_r=96)
    umbrella(cv, 620, 1330, 340)


def s11(cv):
    rain_lane(cv)
    rain(cv, 190, seed=23)
    kid(cv, 700, 1620, 1.06, expr="shock", flip=True, arm_l=40, arm_r=30)
    youssef(cv, 380, 1620, 1.16, expr="happy", arm_l=20, arm_r=26)


def s12(cv):
    rain_lane(cv, sun_x=320, sun_y=450)
    rain(cv, 180, seed=25)
    youssef(cv, 400, 1620, 1.18, expr="grin", arm_l=40, arm_r=100)
    kid(cv, 720, 1620, 1.06, expr="happy", flip=True, arm_l=20, arm_r=26)


def s13(cv):
    rain_lane(cv)
    rain(cv, 190, seed=27)
    kid(cv, 620, 1620, 1.06, expr="happy", flip=True, arm_l=40, arm_r=100)
    umbrella(cv, 700, 1300, 340)
    youssef(cv, 340, 1620, 1.16, expr="happy", arm_l=20, arm_r=26)


def s14(cv):
    rain_lane(cv, sun_x=860, sun_y=450)
    rain(cv, 250, seed=29)
    youssef(cv, 520, 1620, 1.20, expr="happy", arm_l=40, arm_r=100, crouch=0.15)


def s15(cv):
    wet_door(cv)
    rain(cv, 170, seed=31)
    mother(cv, 780, 1640, 1.28, expr="worried", flip=True, arm_l=40, arm_r=30)
    youssef(cv, 460, 1640, 1.18, expr="happy", arm_l=20, arm_r=26)


def s16(cv):
    wet_door(cv)
    rain(cv, 150, seed=33)
    mother(cv, 760, 1640, 1.28, expr="worried", flip=True, arm_l=40, arm_r=104)
    youssef(cv, 440, 1640, 1.18, expr="happy", arm_l=16, arm_r=60)


def s17(cv):
    wet_door(cv)
    rain(cv, 120, seed=35)
    mother(cv, 740, 1640, 1.26, expr="happy", flip=True, arm_l=40, arm_r=104)
    youssef(cv, 440, 1640, 1.16, expr="happy", arm_l=20, arm_r=26)


def s18(cv):
    wet_door(cv)
    rain(cv, 110, seed=37)
    mother(cv, 700, 1640, 1.28, expr="worried", flip=True, arm_l=20, arm_r=60)
    youssef(cv, 420, 1640, 1.18, expr="happy", arm_l=20, arm_r=26)


def s19(cv):
    wet_door(cv)
    rain(cv, 90, seed=39)
    youssef(cv, 480, 1640, 1.20, expr="grin", arm_l=104, arm_r=96)


# ------------------------------------------------------------------- act 3
def s20(cv):
    yard(cv)
    youssef(cv, 480, 1600, 1.20, expr="happy", arm_l=40, arm_r=30)


def s21(cv):
    yard(cv, sun_x=320, sun_y=440)
    youssef(cv, 480, 1600, 1.20, expr="happy", arm_l=20, arm_r=26)


def s22(cv):
    yard(cv, sun_x=860, sun_y=440)
    kid(cv, 700, 1600, 1.08, expr="happy", flip=True, arm_l=40, arm_r=30)
    youssef(cv, 420, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def s23(cv):
    yard(cv)
    kid(cv, 660, 1600, 1.08, expr="grin", flip=True, arm_l=60, arm_r=40)
    umbrella(cv, 760, 1420, 250, open_=False)
    youssef(cv, 400, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def s24(cv):
    yard(cv, sun_x=320, sun_y=440)
    kid(cv, 640, 1600, 1.08, expr="happy", flip=True, arm_l=104, arm_r=96)
    umbrella(cv, 740, 1400, 240, open_=False)
    youssef(cv, 380, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def s25(cv):
    yard(cv)
    kid(cv, 620, 1600, 1.08, expr="grin", flip=True, arm_l=100, arm_r=40)
    youssef(cv, 400, 1600, 1.18, expr="shock", arm_l=20, arm_r=70)


def s26(cv):
    yard(cv, sun_x=860, sun_y=440)
    youssef(cv, 420, 1600, 1.20, expr="grin", arm_l=104, arm_r=96)
    kid(cv, 680, 1600, 1.08, expr="grin", flip=True, arm_l=40, arm_r=30)


def s27(cv):
    yard(cv, sun_x=320, sun_y=440)
    kid(cv, 680, 1600, 1.08, expr="grin", flip=True, arm_l=104, arm_r=96)
    youssef(cv, 400, 1600, 1.20, expr="grin", arm_l=104, arm_r=96)


def title_bg(cv):
    rain_lane(cv)
    rain(cv, 180, seed=41)
    youssef(cv, 460, 1620, 1.18, expr="happy", arm_l=40, arm_r=100)
    umbrella(cv, 540, 1290, 380)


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
    youssef(cv, 420, 1830, 1.32, expr="grin", arm_l=104, arm_r=96)
    umbrella(cv, 740, 1660, 300)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep72/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 72)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
