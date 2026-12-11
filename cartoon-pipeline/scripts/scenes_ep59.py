#!/usr/bin/env python3
"""scenes_ep59.py - «الجَرَّةُ اللي جَمَعَت الصَّوت» (حكايات القَرية ٥٩) — 27 plates.

Act 1 (1-8)   ميدان القَرية: نادِر بَيتكلَّم، وَالجَدّ بيديه الجَرَّة      K.village
Act 2 (9-16)  البير وَالنَّخلَة، ثُمَّ الطَّاحونة، ثُمَّ القَعدة          road() + palm + mill
Act 3 (17-27) رُجوع لِلبَيت، الجَرَّة قُدّام الجَدّ                        K.village + bench
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
from paperart import hx, shade

WOOD = hx("#A97B4C")
CLAY = hx("#C08A5C")
CLAY_D = hx("#A2714A")
STONE = hx("#A79C8C")
STONE_D = hx("#8B8071")
GREY = hx("#D5CFC2")


# ------------------------------------------------------------------ people
def nadir(cv, x, y, s=1.34, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD2BE"), vest=hx("#7E8C6A"), crouch=crouch)


def grandpa(cv, x, y, s=1.5, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#F2EBD8"), vest=hx("#9A8668"), hair=GREY)
    lay = cv.layer((x - 150 * s, y - 380 * s, x + 150 * s, y + 30 * s))
    hy = y - 250 * s
    lay.rr((x - 58 * s, hy - 96 * s, x + 58 * s, hy - 34 * s), 26 * s, hx("#EFE9DA"))
    lay.rr((x - 58 * s, hy - 66 * s, x + 58 * s, hy - 48 * s), 10 * s, hx("#CFC4AC"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 983)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=60))


def neighbour(cv, x, y, s=1.28, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#D9C7A4"), vest=hx("#8A6A50"), crouch=crouch)


def umm(cv, x, y, s=1.40, expr="happy", flip=False, arm_l=16, arm_r=20):
    """The neighbour's mother: long dress and a head scarf drawn BEHIND the
    face, so the hood frames the face instead of covering it."""
    hy = y - 250 * s
    lay = cv.layer((x - 180 * s, y - 430 * s, x + 180 * s, y + 30 * s))
    # the drape that falls on the shoulders
    lay.poly([(x - 84 * s, hy - 26 * s), (x + 84 * s, hy - 26 * s),
              (x + 104 * s, y - 150 * s), (x - 104 * s, y - 150 * s)], hx("#A95346"))
    # the hood around the head
    lay.rr((x - 80 * s, hy - 122 * s, x + 80 * s, hy + 22 * s), 42 * s, hx("#B65C4E"))
    lay.rr((x - 80 * s, hy - 122 * s, x + 80 * s, hy - 96 * s), 20 * s, hx("#C1685A"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 971)
    cv.paste(lay, shadow=dict(dx=6, dy=11, blur=13, alpha=65))
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#E2C9A6"), vest=hx("#9C6E58"))


# ------------------------------------------------------------------- props
def jar(cv, x, y_base, h=210, w=200, colour=CLAY):
    P.jar(cv, x, y_base, h, w, colour)


def palm(cv, x, y_base, h=560, seed=7):
    P.palm(cv, x, y_base, h, seed=seed)


def sparrows(cv, pts=None, s=1.0):
    P.birds(cv, pts or [(300, 700), (420, 660), (540, 700), (660, 650)], s=s)


def mill(cv, x, y_base, w=460, h=330):
    """The village mill: a mud house with a big wooden wheel on its side."""
    P.house(cv, x, y_base, w, h, hx("#E0BC85"), hx("#B47C50"), seed=6)
    lay = cv.layer((x - w, y_base - h * 2, x + w, y_base))
    # wheel
    wx, wy, r = x - w * 0.58, y_base - h * 0.40, h * 0.40
    lay.ell((wx - r, wy - r, wx + r, wy + r), WOOD)
    lay.ell((wx - r * 0.78, wy - r * 0.78, wx + r * 0.78, wy + r * 0.78), hx("#E8D6B4"))
    for i in range(8):
        a = i * 3.14159 / 4
        lay.capsule((wx, wy), (wx + r * 0.72 * __import__("math").cos(a),
                               wy + r * 0.72 * __import__("math").sin(a)), 7, shade(WOOD, 0.86))
    lay.ell((wx - r * 0.20, wy - r * 0.20, wx + r * 0.20, wy + r * 0.20), shade(WOOD, 0.8))
    lay.wobble(amp=1.0, seed=83)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=13, alpha=65))


def bench(cv, x, y_base, w=300, h=90):
    P.bench(cv, x, y_base, w, h, WOOD)


def sack(cv, x, y_base, h=150, w=130):
    lay = cv.layer((x - w, y_base - h * 2, x + w, y_base + 20))
    lay.ell((x - w / 2, y_base - h, x + w / 2, y_base), hx("#D9C08E"))
    lay.rr((x - w * 0.22, y_base - h - 18, x + w * 0.22, y_base - h + 16), 10, hx("#C2A776"))
    lay.capsule((x, y_base - h - 20), (x, y_base - h - 52), 6, hx("#8B6A3E"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 809)
    cv.paste(lay, shadow=dict(dx=5, dy=10, blur=11, alpha=60))


def road(cv, sun_x=840, sun_y=430, crop="wheat"):
    D.field(cv, crop=crop, sun_x=sun_x, sun_y=sun_y)


def village(cv, sun_x=850, sun_y=440):
    K.village(cv, sun_x=sun_x, sun_y=sun_y)


def well(cv, x, y_base, w=290, h=140):
    lay = cv.layer((x - w, y_base - h * 3, x + w, y_base + 30))
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base), 24, STONE)
    lay.rr((x - w / 2, y_base - h * 0.72, x + w / 2, y_base - h * 0.30), 14, STONE_D)
    lay.rr((x - w / 2 - 12, y_base - h - 22, x + w / 2 + 12, y_base - h + 12), 16, hx("#C0B6A6"))
    lay.ell((x - w / 2 + 24, y_base - h - 12, x + w / 2 - 24, y_base - h + 6), hx("#4C4238"))
    lay.wobble(amp=1.1, seed=71)
    cv.paste(lay, shadow=dict(dx=7, dy=13, blur=14, alpha=80))
    for sd in (-1, 1):
        px = x + sd * (w / 2 - 10)
        lay2 = cv.layer((x - w, y_base - h * 3.6, x + w, y_base - h))
        lay2.rr((px - 11, y_base - h * 3.1, px + 11, y_base - h - 6), 8, WOOD)
        lay2.wobble(amp=1.0, seed=73 + sd)
        cv.paste(lay2, shadow=dict(dx=4, dy=8, blur=10, alpha=60))


# ------------------------------------------------------------------- act 1
def s01(cv):
    village(cv)
    nadir(cv, 560, 1560, 1.34, expr="happy", arm_l=104, arm_r=98)
    grandpa(cv, 820, 1560, 1.46, expr="worried", flip=True, arm_l=26, arm_r=30)


def s02(cv):
    village(cv)
    nadir(cv, 380, 1560, 1.34, expr="happy", arm_l=104, arm_r=98)
    umm(cv, 720, 1580, 1.36, expr="sad", flip=True, arm_l=26, arm_r=30)


def s03(cv):
    village(cv)
    grandpa(cv, 400, 1560, 1.48, expr="worried", arm_l=44, arm_r=30)
    nadir(cv, 720, 1560, 1.34, expr="happy", flip=True, arm_l=26, arm_r=30)


def s04(cv):
    village(cv)
    grandpa(cv, 400, 1560, 1.48, expr="sad", arm_l=44, arm_r=30)
    nadir(cv, 740, 1560, 1.34, expr="grin", flip=True, arm_l=110, arm_r=104)


def s05(cv):
    village(cv)
    grandpa(cv, 400, 1560, 1.48, expr="happy", arm_l=44, arm_r=30)
    jar(cv, 720, 1600, 200, 190)
    nadir(cv, 900, 1580, 1.20, expr="shock", flip=True, arm_l=26, arm_r=30)


def s06(cv):
    village(cv)
    grandpa(cv, 380, 1560, 1.44, expr="happy", arm_l=44, arm_r=30)
    jar(cv, 700, 1600, 200, 190)
    nadir(cv, 900, 1580, 1.20, expr="worried", flip=True, arm_l=110, arm_r=104)


def s07(cv):
    village(cv)
    grandpa(cv, 400, 1560, 1.48, expr="happy", arm_l=110, arm_r=104)
    nadir(cv, 760, 1560, 1.34, expr="happy", flip=True, arm_l=26, arm_r=30)


def s08(cv):
    village(cv, sun_x=300, sun_y=450)
    nadir(cv, 520, 1560, 1.34, expr="happy", arm_l=110, arm_r=104)
    jar(cv, 760, 1600, 210, 200)


# ------------------------------------------------------------------- act 2
def s09(cv):
    road(cv, sun_x=850, sun_y=450)
    well(cv, 760, 1450, 260, 130)
    nadir(cv, 420, 1560, 1.34, expr="happy", arm_l=26, arm_r=30)


def s10(cv):
    road(cv, sun_x=860, sun_y=460)
    palm(cv, 800, 1480, 580, seed=11)
    sparrows(cv, [(300, 720), (420, 676), (540, 720), (660, 668)])
    nadir(cv, 380, 1560, 1.34, expr="shock", arm_l=26, arm_r=30)


def s11(cv):
    road(cv, sun_x=860, sun_y=460)
    palm(cv, 260, 1480, 540, seed=13)
    nadir(cv, 640, 1560, 1.34, expr="happy", arm_l=44, arm_r=30)


def s12(cv):
    road(cv, sun_x=870, sun_y=470)
    mill(cv, 780, 1480, 440, 320)
    nadir(cv, 380, 1560, 1.34, expr="shock", arm_l=26, arm_r=30)


def s13(cv):
    road(cv, sun_x=870, sun_y=470)
    mill(cv, 800, 1480, 400, 300)
    bench(cv, 380, 1560, 300, 92)
    nadir(cv, 340, 1500, 1.20, expr="worried", arm_l=26, arm_r=30, crouch=0.30)
    neighbour(cv, 640, 1560, 1.26, expr="shock", flip=True, arm_l=110, arm_r=104)


def s14(cv):
    road(cv, sun_x=880, sun_y=480)
    mill(cv, 820, 1480, 380, 290)
    umm(cv, 420, 1560, 1.38, expr="sad", arm_l=44, arm_r=30)
    neighbour(cv, 700, 1560, 1.24, expr="sad", flip=True, arm_l=26, arm_r=30)


def s15(cv):
    road(cv, sun_x=880, sun_y=480)
    mill(cv, 840, 1480, 360, 280)
    sack(cv, 640, 1580, 150, 130)
    nadir(cv, 380, 1560, 1.32, expr="happy", arm_l=110, arm_r=104)
    neighbour(cv, 820, 1570, 1.22, expr="sad", flip=True, arm_l=26, arm_r=30)


def s16(cv):
    road(cv, sun_x=880, sun_y=490)
    mill(cv, 850, 1480, 340, 270)
    sack(cv, 300, 1580, 140, 120)
    nadir(cv, 560, 1560, 1.32, expr="happy", arm_l=26, arm_r=30)
    neighbour(cv, 800, 1570, 1.24, expr="grin", flip=True, arm_l=44, arm_r=30)


# ------------------------------------------------------------------- act 3
def s17(cv):
    village(cv, sun_x=300, sun_y=450)
    nadir(cv, 500, 1560, 1.34, expr="happy", arm_l=26, arm_r=30)
    jar(cv, 760, 1600, 220, 210)


def s18(cv):
    village(cv)
    bench(cv, 760, 1560, 320, 96)
    jar(cv, 400, 1600, 210, 200)
    nadir(cv, 620, 1560, 1.32, expr="happy", arm_l=44, arm_r=30)


def s19(cv):
    village(cv)
    grandpa(cv, 380, 1560, 1.48, expr="happy", arm_l=44, arm_r=30)
    jar(cv, 700, 1600, 200, 190)


def s20(cv):
    village(cv)
    grandpa(cv, 380, 1560, 1.48, expr="happy", arm_l=26, arm_r=30)
    nadir(cv, 700, 1560, 1.34, expr="grin", flip=True, arm_l=110, arm_r=104)
    jar(cv, 920, 1600, 190, 180)


def s21(cv):
    village(cv)
    grandpa(cv, 400, 1560, 1.48, expr="worried", arm_l=44, arm_r=30)
    nadir(cv, 740, 1560, 1.34, expr="happy", flip=True, arm_l=26, arm_r=30)


def s22(cv):
    village(cv)
    grandpa(cv, 400, 1560, 1.48, expr="happy", arm_l=44, arm_r=30)
    nadir(cv, 740, 1560, 1.34, expr="grin", flip=True, arm_l=110, arm_r=104)
    sparrows(cv, [(820, 760), (900, 720), (980, 770)], s=0.85)


def s23(cv):
    village(cv, sun_x=860, sun_y=450)
    grandpa(cv, 400, 1560, 1.48, expr="worried", arm_l=44, arm_r=30)
    nadir(cv, 740, 1560, 1.34, expr="sad", flip=True, arm_l=26, arm_r=30)


def s24(cv):
    village(cv, sun_x=860, sun_y=450)
    grandpa(cv, 380, 1560, 1.46, expr="sad", arm_l=26, arm_r=30)
    nadir(cv, 720, 1560, 1.32, expr="sorry", flip=True, arm_l=26, arm_r=30, crouch=0.14)
    jar(cv, 920, 1600, 190, 180)


def s25(cv):
    village(cv)
    grandpa(cv, 400, 1560, 1.48, expr="happy", arm_l=110, arm_r=104)
    nadir(cv, 740, 1560, 1.34, expr="shock", flip=True, arm_l=26, arm_r=30)


def s26(cv):
    village(cv)
    grandpa(cv, 380, 1560, 1.48, expr="happy", arm_l=44, arm_r=30)
    nadir(cv, 720, 1560, 1.34, expr="happy", flip=True, arm_l=26, arm_r=30)


def s27(cv):
    village(cv, sun_x=300, sun_y=450)
    grandpa(cv, 400, 1560, 1.48, expr="happy", arm_l=110, arm_r=104)
    nadir(cv, 720, 1560, 1.34, expr="grin", flip=True, arm_l=110, arm_r=104)


def title_bg(cv):
    village(cv, sun_x=850, sun_y=430)
    grandpa(cv, 400, 1560, 1.44, expr="happy", arm_l=44, arm_r=30)
    nadir(cv, 700, 1560, 1.30, expr="grin", flip=True, arm_l=110, arm_r=104)
    jar(cv, 920, 1600, 190, 180)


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
    jar(cv, 400, 1830, 230, 220)
    nadir(cv, 700, 1830, 1.42, expr="happy")


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep59/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 59)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
