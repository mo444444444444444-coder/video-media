#!/usr/bin/env python3
"""scenes_ep45.py - «صَوتُ الجَرَس» (حكايات القرية ٤٥) — 27 plates.

Act 1 (1-9)   ساحة القرية والجَرَس، العَمّ حَسَن بيعلّم سَليم   K.village + bell
Act 2 (10-18) الناس بتجرى، والجَدّة بتعاتب، والدُّخان في حقل القَمح   K.village + D.field
Act 3 (19-27) الحقل والنار والمية، وبعدها الجَرَس في المَغرب        D.field + K.village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep05 as E5
from paperart import hx

BRASS = hx("#C79A3E")
BRASS_D = hx("#A97E2A")
ROPE_C = hx("#8A6A44")


def bell(cv, x, y, h=250, w=180):
    lay = cv.layer((x - w, y - h - 60, x + w, y + 50))
    lay.line([(x, y - h - 60), (x, y - h + 6)], 11, ROPE_C)
    lay.poly([(x - w * 0.40, y - h), (x + w * 0.40, y - h),
              (x + w * 0.50, y - h * 0.16), (x - w * 0.50, y - h * 0.16)], BRASS)
    lay.ell((x - w * 0.56, y - h * 0.24, x + w * 0.56, y - h * 0.02), BRASS_D)
    lay.ell((x - w * 0.44, y - h * 0.52, x + w * 0.44, y - h * 0.36), hx("#B8862F"))
    lay.ell((x - w * 0.30, y - h * 0.88, x + w * 0.10, y - h * 0.62), hx("#E7C983"))
    lay.ell((x - 16, y - 6, x + 16, y + 26), hx("#4E3E28"))
    lay.capsule((x, y - h), (x, y - h - 34), 8, hx("#4E3E28"))
    lay.wobble(amp=1.6, seed=61)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=16, alpha=70))


def bell_rope(cv, pts, w=10):
    lay = cv.layer((min(p[0] for p in pts) - 30, min(p[1] for p in pts) - 30,
                    max(p[0] for p in pts) + 30, max(p[1] for p in pts) + 30))
    lay.line(pts, w, ROPE_C)
    lay.wobble(amp=1.2, seed=67)
    cv.paste(lay)


def smoke(cv, x, y, s=1.0, alpha=130):
    lay = cv.layer((x - 340 * s, y - 480 * s, x + 340 * s, y + 180 * s))
    for (dx, dy, r) in [(-95, -30, 95), (5, -140, 115), (100, -55, 95),
                        (35, -255, 82), (-45, -310, 68)]:
        lay.ell((x + dx * s - r * s, y + dy * s - r * s,
                 x + dx * s + r * s, y + dy * s + r * s), (126, 124, 122, int(alpha * 0.85)))
    cv.paste(lay)


def fire(cv, x, y, s=1.0):
    lay = cv.layer((x - 220 * s, y - 260 * s, x + 220 * s, y + 60 * s))
    for (dx, dy, w, h, col) in [(-70, -10, 90, 150, hx("#E2622A")), (10, -30, 110, 200, hx("#F08A2C")),
                                (95, 0, 80, 130, hx("#D9541F")), (-10, -80, 60, 120, hx("#FFC65A"))]:
        lay.poly([(x + (dx - w / 2) * s, y + dy * s),
                  (x + (dx + w / 2) * s, y + dy * s),
                  (x + dx * s, y + (dy - h) * s)], col)
    lay.wobble(amp=2.0, seed=73)
    cv.paste(lay)
    D.glow_local(cv, x, y - 90 * s, int(230 * s), (255, 176, 92), 34)


def villager(cv, x, y, s=1.4, dress=None, vest=None, flip=False, arm_l=16, arm_r=20, expr="happy"):
    F.boy(cv, x, y, s=s, arm_l=arm_l, arm_r=arm_r, expr=expr, flip=flip,
          dress=dress or hx("#DCD2BE"), vest=vest or hx("#7C6A52"))


def square(cv, sun_x=830, sun_y=430):
    K.village(cv, night=False, sun_x=sun_x, sun_y=sun_y)
    P.palm(cv, 150, 1560, 720, seed=3)
    P.palm(cv, 930, 1560, 700, seed=8)
    bell(cv, 540, 1010, 195, 145)
    bell_rope(cv, [(546, 1010), (610, 1180), (628, 1350)], 10)


# ------------------------------------------------------------------- act 1
def s01(cv):
    square(cv)
    F.boy(cv, 400, 1560, s=1.42, expr="happy", arm_l=96, arm_r=90)


def s02(cv):
    square(cv, 840, 440)
    E5.yusuf(cv, 700, 1550, 1.52, arm_l=104, arm_r=98, expr="worried", flip=True)
    F.boy(cv, 420, 1560, s=1.44, expr="worried", arm_l=30, arm_r=26)


def s03(cv):
    square(cv, 850, 450)
    E5.yusuf(cv, 720, 1550, 1.50, arm_l=96, arm_r=90, expr="happy", flip=True)
    F.boy(cv, 400, 1560, s=1.46, expr="worried", arm_l=104, arm_r=98)


def s04(cv):
    square(cv, 860, 460)
    E5.yusuf(cv, 700, 1550, 1.56, arm_l=110, arm_r=104, expr="happy", flip=True)
    F.boy(cv, 410, 1560, s=1.44, expr="happy", arm_l=100, arm_r=94)


def s05(cv):
    square(cv, 870, 470)
    bell_rope(cv, [(546, 1010), (604, 1180), (566, 1350)], 10)
    F.boy(cv, 560, 1560, s=1.52, expr="grin", arm_l=112, arm_r=106)


def s06(cv):
    square(cv, 880, 470)
    P.dust(cv, 540, 1000, 90, seed=13)
    P.speedlines(cv, 540, 960, 6, 150, seed=23)
    F.boy(cv, 520, 1560, s=1.50, expr="grin", arm_l=110, arm_r=104)


def s07(cv):
    K.village(cv, night=False, sun_x=880, sun_y=470)
    P.palm(cv, 150, 1560, 720, seed=3)
    bell(cv, 540, 940, 250, 180)
    villager(cv, 300, 1550, 1.46, hx("#C8BFA6"), hx("#6E6250"), arm_l=104, arm_r=98, expr="shock")
    F.granny(cv, 700, 1540, s=1.56, expr="worried", arm_l=100, arm_r=94, flip=True)


def s08(cv):
    square(cv, 890, 480)
    villager(cv, 300, 1550, 1.44, hx("#BFC6D2"), hx("#5E6E52"), arm_l=96, arm_r=90, expr="worried")
    F.boy(cv, 620, 1560, s=1.52, expr="grin", arm_l=110, arm_r=104)


def s09(cv):
    K.village(cv, night=False, sun_x=890, sun_y=480)
    P.palm(cv, 930, 1560, 700, seed=8)
    villager(cv, 340, 1550, 1.42, hx("#C8BFA6"), hx("#6E6250"), flip=True, arm_l=30, arm_r=26, expr="sad")
    villager(cv, 700, 1550, 1.40, hx("#D6C8A8"), hx("#8A6A4A"), arm_l=26, arm_r=30, expr="sad")


# ------------------------------------------------------------------- act 2
def s10(cv):
    square(cv, 830, 470)
    F.boy(cv, 560, 1560, s=1.52, expr="grin", arm_l=112, arm_r=106)


def s11(cv):
    K.village(cv, night=False, sun_x=820, sun_y=470)
    villager(cv, 280, 1550, 1.46, hx("#C8BFA6"), hx("#6E6250"), arm_l=110, arm_r=104, expr="shock")
    F.boy(cv, 640, 1560, s=1.50, expr="grin", arm_l=108, arm_r=102)


def s12(cv):
    square(cv, 840, 450)
    F.granny(cv, 700, 1540, s=1.62, expr="sad", arm_l=100, arm_r=94, flip=True)
    F.boy(cv, 400, 1560, s=1.44, expr="worried", arm_l=26, arm_r=30)


def s13(cv):
    D.field(cv, sun_x=860, sun_y=440)
    smoke(cv, 760, 900, 1.0)
    F.boy(cv, 400, 1550, s=1.50, expr="shock", arm_l=110, arm_r=104)


def s14(cv):
    square(cv, 850, 460)
    bell_rope(cv, [(546, 1010), (604, 1190), (562, 1350)], 10)
    P.speedlines(cv, 540, 960, 6, 160, seed=31)
    F.boy(cv, 520, 1560, s=1.52, expr="shock", arm_l=112, arm_r=106)


def s15(cv):
    K.village(cv, night=False, sun_x=860, sun_y=460)
    villager(cv, 320, 1550, 1.44, hx("#BFC6D2"), hx("#5E6E52"), arm_l=96, arm_r=90, expr="worried")
    villager(cv, 700, 1550, 1.42, hx("#C8BFA6"), hx("#6E6250"), flip=True, arm_l=30, arm_r=26, expr="worried")


def s16(cv):
    D.field(cv, sun_x=870, sun_y=450)
    smoke(cv, 800, 880, 1.05)
    E5.yusuf(cv, 520, 1550, 1.56, arm_l=110, arm_r=104, expr="shock")


def s17(cv):
    D.field(cv, sun_x=880, sun_y=440)
    smoke(cv, 820, 860, 1.1)
    E5.yusuf(cv, 320, 1550, 1.52, arm_l=112, arm_r=106, expr="worried")
    villager(cv, 660, 1550, 1.46, hx("#D6C8A8"), hx("#8A6A4A"), flip=True, arm_l=110, arm_r=104, expr="worried")


def s18(cv):
    D.field(cv, sun_x=890, sun_y=430)
    smoke(cv, 840, 850, 1.15)
    fire(cv, 800, 1420, 0.8)
    F.boy(cv, 420, 1550, s=1.52, expr="shock", arm_l=110, arm_r=104)


# ------------------------------------------------------------------- act 3
def s19(cv):
    D.field(cv, sun_x=890, sun_y=430)
    smoke(cv, 850, 840, 1.1)
    fire(cv, 820, 1420, 0.9)
    villager(cv, 300, 1550, 1.44, hx("#C8BFA6"), hx("#6E6250"), arm_l=110, arm_r=104, expr="worried")
    F.boy(cv, 620, 1550, s=1.46, expr="worried", arm_l=104, arm_r=98)


def s20(cv):
    D.field(cv, sun_x=880, sun_y=440)
    smoke(cv, 840, 860, 0.8)
    P.jar(cv, 300, 1540, 190, 140)
    F.boy(cv, 560, 1550, s=1.52, expr="sad", arm_l=100, arm_r=94)


def s21(cv):
    D.field(cv, sun_x=870, sun_y=450)
    smoke(cv, 830, 870, 0.6)
    E5.yusuf(cv, 700, 1550, 1.56, arm_l=104, arm_r=98, expr="happy", flip=True)
    F.boy(cv, 400, 1550, s=1.46, expr="sad", arm_l=26, arm_r=30)


def s22(cv):
    D.field(cv, sun_x=860, sun_y=460)
    smoke(cv, 820, 880, 0.45)
    F.granny(cv, 720, 1540, s=1.58, expr="worried", arm_l=104, arm_r=98, flip=True)
    F.boy(cv, 400, 1550, s=1.44, expr="sad", arm_l=24, arm_r=28)


def s23(cv):
    square(cv, 250, 900)
    villager(cv, 300, 1550, 1.44, hx("#C8BFA6"), hx("#6E6250"), arm_l=100, arm_r=94, expr="happy")
    E5.yusuf(cv, 700, 1550, 1.52, arm_l=104, arm_r=98, expr="happy", flip=True)


def s24(cv):
    square(cv, 240, 890)
    E5.yusuf(cv, 680, 1550, 1.58, arm_l=110, arm_r=104, expr="happy", flip=True)
    villager(cv, 300, 1550, 1.42, hx("#BFC6D2"), hx("#5E6E52"), arm_l=104, arm_r=98, expr="happy")


def s25(cv):
    square(cv, 230, 880)
    F.boy(cv, 500, 1560, s=1.56, expr="grin", arm_l=112, arm_r=106)


def s26(cv):
    square(cv, 220, 870)
    villager(cv, 300, 1550, 1.42, hx("#D6C8A8"), hx("#8A6A4A"), arm_l=108, arm_r=102, expr="grin")
    F.granny(cv, 700, 1540, s=1.54, expr="happy", arm_l=100, arm_r=94, flip=True)
    F.boy(cv, 500, 1560, s=1.40, expr="grin", arm_l=106, arm_r=100)


def s27(cv):
    K.village(cv, night=True, sun_x=820, sun_y=380)
    P.palm(cv, 150, 1560, 720, seed=3)
    P.palm(cv, 930, 1560, 700, seed=8)
    bell(cv, 540, 1010, 195, 145)
    P.lantern(cv, 300, 1300, 180, glow=0.8)
    P.lantern(cv, 800, 1300, 180, glow=0.8)


def title_bg(cv):
    square(cv, 850, 440)
    bell(cv, 540, 980, 240, 175)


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
    bell(cv, 300, 1780, 130, 95)
    bell(cv, 780, 1780, 130, 95)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep45/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 45)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
