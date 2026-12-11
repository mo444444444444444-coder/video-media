#!/usr/bin/env python3
"""scenes_ep44.py - «القِنديلُ الصَّغير» (حكايات القرية ٤٤) — 27 plates.

Act 1 (1-9)   مطبخ الجدة بالليل، وبعدها أول الدَّرب   K.kitchen(night) + D.night_sky
Act 2 (10-18) نصف الدَّرب: العَمّ سالِم والولد بجرته  D.night_sky + فانوس
Act 3 (19-27) بيت العَمّ سالِم والرجوع                K.kitchen(night) + D.night_sky
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep05 as E5
from paperart import hx

LAMP = (255, 214, 138)


def villager(cv, x, y, s=1.4, dress=None, vest=None, flip=False, arm_l=16, arm_r=20, expr="happy"):
    F.boy(cv, x, y, s=s, arm_l=arm_l, arm_r=arm_r, expr=expr, flip=flip,
          dress=dress or hx("#DCD2BE"), vest=vest or hx("#7C6A52"))


def alley(cv, seed=5, moon_x=830, moon_y=380, rooftops=True):
    D.night_sky(cv, moon_x=moon_x, moon_y=moon_y, rooftops=rooftops, seed=seed)


def lamp(cv, x, y, h=190, glow=0.75):
    """y is the ground line; the lantern is carried at hand height."""
    y = y - 250
    P.lantern(cv, x, y, h, glow=glow)
    D.glow_local(cv, x, y - h * 0.55, int(h * 1.25), LAMP, 34)


# ------------------------------------------------------------------- act 1
def s01(cv):
    K.kitchen(cv, night=True)
    P.lantern(cv, 760, 1300, 210, glow=0.8)
    F.granny(cv, 430, 1520, s=1.62, expr="happy", arm_l=24, arm_r=30)
    F.boy(cv, 720, 1540, s=1.46, expr="happy", arm_l=100, arm_r=94, flip=True)


def s02(cv):
    K.kitchen(cv, night=True)
    P.lantern(cv, 740, 1290, 200, glow=0.55)
    F.granny(cv, 470, 1520, s=1.70, expr="worried", arm_l=104, arm_r=110)


def s03(cv):
    K.kitchen(cv, night=True)
    P.lantern(cv, 700, 1300, 205, glow=0.6)
    F.boy(cv, 480, 1540, s=1.62, expr="happy", arm_l=112, arm_r=104)


def s04(cv):
    K.kitchen(cv, night=True)
    P.lantern(cv, 720, 1300, 195, glow=0.5)
    F.granny(cv, 420, 1520, s=1.66, expr="happy", arm_l=104, arm_r=98)
    F.boy(cv, 740, 1540, s=1.44, expr="worried", arm_l=30, arm_r=26, flip=True)


def s05(cv):
    K.kitchen(cv, night=True)
    lamp(cv, 620, 1330, 200)
    F.boy(cv, 480, 1540, s=1.60, expr="grin", arm_l=110, arm_r=104)


def s06(cv):
    alley(cv, seed=7, moon_x=850, moon_y=360)
    lamp(cv, 460, 1520, 175)
    F.boy(cv, 460, 1550, s=1.50, expr="worried", arm_l=96, arm_r=90)


def s07(cv):
    alley(cv, seed=9, moon_x=820, moon_y=380)
    lamp(cv, 420, 1520, 170, glow=0.6)
    F.boy(cv, 420, 1550, s=1.56, expr="scared", arm_l=30, arm_r=26)


def s08(cv):
    alley(cv, seed=11, moon_x=840, moon_y=370)
    lamp(cv, 520, 1500, 215, glow=0.95)
    F.boy(cv, 460, 1550, s=1.52, expr="worried", arm_l=104, arm_r=98)


def s09(cv):
    alley(cv, seed=13, moon_x=860, moon_y=360)
    lamp(cv, 560, 1490, 220, glow=1.0)
    F.boy(cv, 430, 1550, s=1.50, expr="happy", arm_l=100, arm_r=94)


# ------------------------------------------------------------------- act 2
def s10(cv):
    alley(cv, seed=15, moon_x=800, moon_y=400)
    lamp(cv, 380, 1500, 165, glow=0.4)
    E5.yusuf(cv, 700, 1540, 1.52, arm_l=20, arm_r=24, expr="sad", flip=True)
    F.boy(cv, 400, 1550, s=1.44, expr="worried", arm_l=96, arm_r=90)


def s11(cv):
    alley(cv, seed=17, moon_x=810, moon_y=390)
    lamp(cv, 480, 1490, 200, glow=0.9)
    E5.yusuf(cv, 720, 1540, 1.54, arm_l=104, arm_r=98, expr="happy", flip=True)
    F.boy(cv, 420, 1550, s=1.46, expr="happy", arm_l=108, arm_r=102)


def s12(cv):
    alley(cv, seed=19, moon_x=820, moon_y=380)
    lamp(cv, 520, 1490, 205, glow=0.95)
    E5.yusuf(cv, 720, 1540, 1.56, arm_l=110, arm_r=104, expr="grin", flip=True)
    F.boy(cv, 430, 1550, s=1.44, expr="happy", arm_l=100, arm_r=94)


def s13(cv):
    alley(cv, seed=21, moon_x=830, moon_y=370)
    lamp(cv, 520, 1480, 210, glow=0.95)
    villager(cv, 760, 1540, 1.44, hx("#C8BFA6"), hx("#6E6250"), flip=True, arm_l=96, arm_r=90, expr="worried")
    F.boy(cv, 400, 1550, s=1.42, expr="happy", arm_l=104, arm_r=98)


def s14(cv):
    alley(cv, seed=23, moon_x=840, moon_y=370)
    lamp(cv, 540, 1470, 215, glow=1.0)
    villager(cv, 760, 1540, 1.46, hx("#BFC6D2"), hx("#5E6E52"), flip=True, arm_l=104, arm_r=98, expr="happy")
    F.boy(cv, 420, 1550, s=1.44, expr="grin", arm_l=110, arm_r=104)


def s15(cv):
    alley(cv, seed=25, moon_x=850, moon_y=360)
    lamp(cv, 560, 1460, 220, glow=1.0)
    villager(cv, 300, 1540, 1.40, hx("#C8BFA6"), hx("#6E6250"), arm_l=100, arm_r=94, expr="happy")
    E5.yusuf(cv, 760, 1540, 1.48, arm_l=104, arm_r=98, expr="grin", flip=True)
    F.boy(cv, 530, 1550, s=1.38, expr="happy", arm_l=104, arm_r=98)


def s16(cv):
    alley(cv, seed=27, moon_x=860, moon_y=350)
    lamp(cv, 600, 1470, 200, glow=0.7)
    P.house(cv, 820, 1520, 320, 300, seed=41)
    F.boy(cv, 380, 1550, s=1.46, expr="worried", arm_l=96, arm_r=90)


def s17(cv):
    alley(cv, seed=29, moon_x=870, moon_y=350)
    lamp(cv, 560, 1480, 195, glow=0.65)
    E5.yusuf(cv, 720, 1540, 1.54, arm_l=20, arm_r=24, expr="sad", flip=True)
    F.boy(cv, 400, 1550, s=1.44, expr="worried", arm_l=100, arm_r=94)


def s18(cv):
    alley(cv, seed=31, moon_x=880, moon_y=340)
    lamp(cv, 480, 1490, 205, glow=0.9)
    F.boy(cv, 400, 1550, s=1.52, expr="worried", arm_l=112, arm_r=106)


# ------------------------------------------------------------------- act 3
def s19(cv):
    alley(cv, seed=33, moon_x=880, moon_y=340)
    lamp(cv, 500, 1500, 195, glow=0.8)
    E5.yusuf(cv, 300, 1540, 1.48, arm_l=100, arm_r=94, expr="worried")
    F.boy(cv, 560, 1550, s=1.44, expr="worried", arm_l=104, arm_r=98)


def s20(cv):
    K.kitchen(cv, night=True, jar_present=False)
    lamp(cv, 300, 1330, 190, glow=0.85)
    E5.yusuf(cv, 700, 1520, 1.60, arm_l=24, arm_r=30, expr="sad", flip=True)
    F.boy(cv, 420, 1540, s=1.44, expr="worried", arm_l=96, arm_r=90)


def s21(cv):
    K.kitchen(cv, night=True, jar_present=False)
    lamp(cv, 330, 1320, 200, glow=1.0)
    E5.yusuf(cv, 720, 1520, 1.64, arm_l=104, arm_r=98, expr="worried", flip=True)
    F.boy(cv, 430, 1540, s=1.46, expr="happy", arm_l=104, arm_r=98)


def s22(cv):
    K.kitchen(cv, night=True)
    lamp(cv, 380, 1310, 215, glow=1.0)
    E5.yusuf(cv, 700, 1520, 1.62, arm_l=100, arm_r=94, expr="happy", flip=True)
    F.boy(cv, 420, 1540, s=1.46, expr="happy", arm_l=108, arm_r=102)


def s23(cv):
    K.kitchen(cv, night=True)
    lamp(cv, 420, 1300, 220, glow=1.0)
    E5.yusuf(cv, 720, 1520, 1.60, arm_l=24, arm_r=30, expr="grin", flip=True)
    F.boy(cv, 430, 1540, s=1.48, expr="happy", arm_l=100, arm_r=94)


def s24(cv):
    K.kitchen(cv, night=True)
    lamp(cv, 400, 1300, 215, glow=1.0)
    P.jar(cv, 700, 1520, 220, 160)
    E5.yusuf(cv, 820, 1520, 1.54, arm_l=104, arm_r=98, expr="happy", flip=True)
    F.boy(cv, 420, 1540, s=1.46, expr="grin", arm_l=108, arm_r=102)


def s25(cv):
    alley(cv, seed=35, moon_x=860, moon_y=360)
    lamp(cv, 380, 1490, 200, glow=0.95)
    lamp(cv, 760, 1470, 185, glow=0.85)
    F.boy(cv, 480, 1550, s=1.48, expr="happy", arm_l=104, arm_r=98)


def s26(cv):
    alley(cv, seed=37, moon_x=850, moon_y=370)
    lamp(cv, 560, 1470, 210, glow=1.0)
    villager(cv, 760, 1540, 1.42, hx("#C8BFA6"), hx("#6E6250"), flip=True, arm_l=104, arm_r=98, expr="happy")
    F.boy(cv, 400, 1550, s=1.44, expr="happy", arm_l=108, arm_r=102)


def s27(cv):
    K.kitchen(cv, night=True)
    lamp(cv, 620, 1310, 215, glow=1.0)
    F.granny(cv, 420, 1520, s=1.64, expr="happy", arm_l=104, arm_r=98)
    F.boy(cv, 720, 1540, s=1.46, expr="grin", arm_l=110, arm_r=104, flip=True)


def title_bg(cv):
    alley(cv, seed=41, moon_x=840, moon_y=380)
    lamp(cv, 540, 1500, 230, glow=1.0)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#121A2A")), (0.55, hx("#182338")), (1.0, hx("#0E1626"))])
    K._blobs(cv, [(180, 320, 240, "#20304C"), (900, 440, 260, "#1B2A42"),
                  (520, 1600, 340, "#17223A"), (1000, 1380, 200, "#1E2C46")], blur=70)
    K._glow(cv, 540, 950, 520, (255, 226, 170), 60, 110)
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#C9A25E") + (150,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#C9A25E"))
    cv.paste(lay)
    P.lantern(cv, 132, 150, 175, glow=0.7)
    P.lantern(cv, 948, 150, 175, glow=0.7)
    P.lantern(cv, 300, 1840, 150, glow=0.6)
    P.lantern(cv, 780, 1840, 150, glow=0.6)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep44/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 44)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.30)
        print("wrote", p)


if __name__ == "__main__":
    main()
