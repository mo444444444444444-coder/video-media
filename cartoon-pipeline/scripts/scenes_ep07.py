#!/usr/bin/env python3
"""scenes_ep07.py - «إِيدٌ واحِدَةٌ لا تُسقِفُ بَيتًا» (حكايات القرية ٧) — 27 plates.

Act 1 (1-9)   الحقل والقناة المسدودة   decor_lib.field + big rock
Act 2 (10-18) السوق                    scenes_ep04.market
Act 3 (19-27) القناة والماء جرى         decor_lib.field + rope + water
"""
import math

import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep03 as E3
import scenes_ep04 as E4
import scenes_ep05 as E5
from paperart import Canvas, hx, mix, shade

ROCK = hx("#9A8E80")
ROCK_D = hx("#7E736A")
ROPE = hx("#C9A468")


def rock(cv, x, y_base, w=260, h=190, seed=7):
    lay = cv.layer((x - w, y_base - h - 40, x + w, y_base + 30))
    lay.ell((x - w / 2, y_base - h, x + w / 2, y_base), ROCK_D)
    lay.ell((x - w / 2 + 14, y_base - h + 12, x + w / 2 - 10, y_base - 16), ROCK)
    lay.ell((x - w / 4, y_base - h + 26, x + w / 6, y_base - h / 2), shade(ROCK, 1.12))
    lay.ell((x + w / 8, y_base - h / 2 - 10, x + w / 3, y_base - 24), shade(ROCK, 0.92))
    lay.wobble(amp=2.0, seed=seed)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=75))


def rope(cv, pts, w=9):
    lay = cv.layer((min(p[0] for p in pts) - 30, min(p[1] for p in pts) - 30,
                    max(p[0] for p in pts) + 30, max(p[1] for p in pts) + 30))
    lay.line(pts, w, ROPE)
    lay.line(pts, max(2, w // 3), shade(ROPE, 1.15))
    lay.wobble(amp=1.0, seed=41)
    cv.paste(lay)


def canal(cv, y=1560, water=True, h=90):
    lay = cv.layer((-30, y - 40, 1110, y + h + 40))
    lay.poly([(-30, y), (1110, y), (1110, y + h), (-30, y + h)], hx("#C0A574"))
    if water:
        lay.poly([(-30, y + 12), (1110, y + 12), (1110, y + h - 12), (-30, y + h - 12)],
                 hx("#5E9AA0"))
        for i in range(6):
            xx = 60 + i * 180
            lay.capsule((xx, y + 30), (xx + 90, y + 30), 6, hx("#8FBEB4"))
    lay.wobble(amp=1.2, seed=33)
    cv.paste(lay)


def splash(cv, x, y, s=1.0):
    lay = cv.layer((x - 120 * s, y - 90 * s, x + 120 * s, y + 60 * s))
    for (dx, dy, r) in [(-40, -10, 16), (-14, -40, 12), (18, -30, 14), (44, -6, 11), (0, 6, 18)]:
        lay.ell((x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s),
                (206, 234, 232))
    cv.paste(lay)


def villager(cv, x, y, s=1.4, dress=None, vest=None, flip=False, arm_l=16, arm_r=20, expr="happy"):
    F.boy(cv, x, y, s=s, arm_l=arm_l, arm_r=arm_r, expr=expr, flip=flip,
          dress=dress or hx("#DCD2BE"), vest=vest or hx("#7C6A52"))


# ------------------------------------------------------------------- act 1
def s01(cv):
    D.field(cv, sun_x=840, sun_y=420)
    F.granny(cv, 780, 1540, s=1.60, expr="sad", arm_l=60, arm_r=68, flip=True)
    F.boy(cv, 420, 1550, s=1.48, expr="worried", arm_l=30, arm_r=26)


def s02(cv):
    D.field(cv, sun_x=840, sun_y=420)
    F.granny(cv, 780, 1540, s=1.60, expr="sad", arm_l=104, arm_r=110, flip=True)
    F.boy(cv, 420, 1550, s=1.48, expr="shock", arm_l=34, arm_r=30)


def s03(cv):
    D.field(cv, sun_x=860, sun_y=410)
    canal(cv, 1520, water=False)
    rock(cv, 720, 1560, 280, 200)
    F.boy(cv, 400, 1540, s=1.56, crouch=0.7, expr="worried", arm_l=92, arm_r=86)


def s04(cv):
    D.field(cv, sun_x=860, sun_y=410)
    canal(cv, 1520, water=False)
    rock(cv, 700, 1570, 300, 215)
    P.dust(cv, 560, 1520, 50, seed=29)
    F.boy(cv, 380, 1540, s=1.56, crouch=0.8, expr="sad", arm_l=100, arm_r=94)


def s05(cv):
    D.field(cv, sun_x=870, sun_y=400)
    canal(cv, 1520, water=False)
    rock(cv, 760, 1570, 300, 215)
    F.boy(cv, 420, 1580, s=1.46, crouch=1.25, expr="sad", arm_l=20, arm_r=24)


def s06(cv):
    D.field(cv, sun_x=870, sun_y=400)
    canal(cv, 1500, water=False)
    rock(cv, 780, 1560, 300, 210)
    F.boy(cv, 380, 1540, s=1.46, expr="worried", arm_l=98, arm_r=92)
    E5.yusuf(cv, 600, 1545, 1.44, arm_l=96, arm_r=100, expr="worried", flip=True)


def s07(cv):
    D.field(cv, sun_x=880, sun_y=390)
    canal(cv, 1500, water=False)
    rock(cv, 800, 1560, 300, 210)
    E5.yusuf(cv, 560, 1545, 1.50, arm_l=104, arm_r=98, expr="sad")


def s08(cv):
    D.field(cv, sun_x=880, sun_y=390)
    F.boy(cv, 480, 1550, s=1.60, expr="happy", arm_l=108, arm_r=102)


def s09(cv):
    D.field(cv, sun_x=880, sun_y=390)
    F.granny(cv, 760, 1540, s=1.66, expr="happy", arm_l=24, arm_r=30, flip=True)
    F.boy(cv, 400, 1550, s=1.50, expr="happy", arm_l=100, arm_r=94)


# ------------------------------------------------------------------- act 2
def s10(cv):
    E4.market(cv, "day", sun_x=830, sun_y=420)
    F.boy(cv, 380, 1540, s=1.52, expr="shock", arm_l=110, arm_r=104)
    E5.yusuf(cv, 640, 1545, 1.48, arm_l=108, arm_r=102, expr="shock", flip=True)


def s11(cv):
    E4.market(cv, "day", sun_x=820, sun_y=430)
    villager(cv, 760, 1530, 1.58, hx("#C8BFA6"), hx("#6E6250"), flip=True, arm_l=20, arm_r=26)
    F.boy(cv, 400, 1540, s=1.48, expr="sad", arm_l=96, arm_r=90)


def s12(cv):
    E4.market(cv, "day", sun_x=820, sun_y=430)
    villager(cv, 700, 1530, 1.56, hx("#BFC6D2"), hx("#5E6E52"), flip=True, arm_l=104, arm_r=110)
    F.boy(cv, 360, 1540, s=1.46, expr="sad", arm_l=30, arm_r=26)


def s13(cv):
    E4.market(cv, "day", sun_x=810, sun_y=430)
    F.boy(cv, 460, 1550, s=1.58, expr="sad", arm_l=92, arm_r=86)
    E5.yusuf(cv, 720, 1545, 1.50, arm_l=20, arm_r=24, expr="sad", flip=True)


def s14(cv):
    E4.market(cv, "day", sun_x=800, sun_y=430)
    E4.seller(cv, 700, 1530, 1.62, expr="happy", arm_l=104, arm_r=110, flip=True)
    F.boy(cv, 380, 1540, s=1.48, expr="worried", arm_l=30, arm_r=26)


def s15(cv):
    E4.market(cv, "day", sun_x=800, sun_y=430)
    E4.seller(cv, 640, 1540, 1.70, expr="grin", arm_l=110, arm_r=104, flip=True)
    rope(cv, [(560, 1330), (700, 1300)], 10)
    F.boy(cv, 340, 1550, s=1.50, expr="grin", arm_l=104, arm_r=98)


def s16(cv):
    E4.market(cv, "day", sun_x=790, sun_y=430)
    villager(cv, 700, 1530, 1.60, hx("#D6C8A8"), hx("#8A6A4A"), flip=True, arm_l=108, arm_r=102)
    F.boy(cv, 360, 1540, s=1.48, expr="happy", arm_l=100, arm_r=94)


def s17(cv):
    E4.market(cv, "day", sun_x=790, sun_y=430)
    villager(cv, 660, 1535, 1.56, hx("#C2B0B8"), hx("#6E4A52"), flip=True, arm_l=100, arm_r=96)
    F.boy(cv, 340, 1540, s=1.46, expr="happy", arm_l=96, arm_r=90)


def s18(cv):
    E4.market(cv, "day", sun_x=780, sun_y=430)
    F.boy(cv, 480, 1550, s=1.62, expr="grin", arm_l=112, arm_r=106)
    E5.yusuf(cv, 760, 1545, 1.48, arm_l=108, arm_r=102, expr="grin", flip=True)


# ------------------------------------------------------------------- act 3
def s19(cv):
    D.field(cv, sun_x=840, sun_y=430)
    canal(cv, 1520, water=False)
    rock(cv, 720, 1560, 300, 210)
    F.boy(cv, 340, 1540, s=1.44, expr="worried", arm_l=96, arm_r=90)
    E5.yusuf(cv, 520, 1545, 1.40, arm_l=92, arm_r=88, expr="worried")


def s20(cv):
    D.field(cv, sun_x=840, sun_y=430)
    canal(cv, 1500, water=False)
    rock(cv, 740, 1550, 300, 210)
    rope(cv, [(300, 1520), (520, 1480), (700, 1460)], 9)
    E4.seller(cv, 260, 1540, 1.50, expr="happy", arm_l=100, arm_r=94)


def s21(cv):
    D.field(cv, sun_x=850, sun_y=430)
    canal(cv, 1500, water=False)
    rock(cv, 780, 1550, 300, 210)
    rope(cv, [(200, 1510), (480, 1470), (740, 1450)], 9)
    F.boy(cv, 300, 1550, s=1.52, expr="grin", arm_l=112, arm_r=106)


def s22(cv):
    D.field(cv, sun_x=860, sun_y=420)
    canal(cv, 1500, water=False)
    rock(cv, 700, 1550, 290, 205)
    rope(cv, [(160, 1500), (420, 1460), (690, 1450)], 9)
    villager(cv, 200, 1540, 1.44, hx("#C8BFA6"), hx("#6E6250"), arm_l=104, arm_r=98)
    F.boy(cv, 380, 1550, s=1.40, expr="grin", arm_l=110, arm_r=104)


def s23(cv):
    D.field(cv, sun_x=860, sun_y=420)
    canal(cv, 1480, water=True)
    rock(cv, 860, 1520, 240, 170)
    splash(cv, 620, 1500, 1.0)
    F.boy(cv, 340, 1550, s=1.48, expr="grin", arm_l=110, arm_r=104)


def s24(cv):
    D.field(cv, sun_x=870, sun_y=410)
    canal(cv, 1480, water=True)
    rock(cv, 900, 1520, 230, 165)
    F.boy(cv, 380, 1550, s=1.50, expr="grin", arm_l=108, arm_r=102)
    E5.yusuf(cv, 600, 1545, 1.44, arm_l=104, arm_r=98, expr="grin", flip=True)


def s25(cv):
    D.field(cv, sun_x=870, sun_y=410)
    canal(cv, 1480, water=True)
    E4.seller(cv, 700, 1540, 1.56, expr="grin", arm_l=108, arm_r=102, flip=True)
    F.boy(cv, 380, 1550, s=1.48, expr="happy", arm_l=104, arm_r=98)


def s26(cv):
    D.field(cv, sun_x=880, sun_y=400)
    canal(cv, 1490, water=True)
    F.granny(cv, 760, 1540, s=1.64, expr="happy", arm_l=24, arm_r=30, flip=True)
    F.boy(cv, 400, 1550, s=1.50, expr="happy", arm_l=100, arm_r=94)


def s27(cv):
    D.field(cv, sun_x=880, sun_y=400)
    canal(cv, 1490, water=True)
    F.granny(cv, 400, 1540, s=1.56, expr="happy", arm_l=24, arm_r=28)
    F.boy(cv, 680, 1550, s=1.46, expr="grin", arm_l=110, arm_r=104)
    E5.yusuf(cv, 900, 1545, 1.36, arm_l=106, arm_r=100, expr="grin", flip=True)


def title_bg(cv):
    D.field(cv, sun_x=850, sun_y=420)
    canal(cv, 1540, water=True)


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
    rock(cv, 300, 1850, 150, 110)
    rope(cv, [(120, 1780), (300, 1740), (480, 1760)], 7)
    lay = cv.layer((60, 1820, 1040, 1900))
    lay.line([(80, 1874), (300, 1860), (620, 1872), (1010, 1856)], 12, hx("#6E8B5A"))
    lay.wobble(amp=1.0, seed=71)
    cv.paste(lay)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep07/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 21)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
