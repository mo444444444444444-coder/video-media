#!/usr/bin/env python3
"""scenes_ep70.py - «أَنا هَعمَلها» (حكايات القَرية ٧٠) — 27 plates.

Act 1 (1-8)   الأَوضة: يوسُف بيسأل وَأُمُّه بتعَلِّمُه            bedroom
Act 2 (9-17)  الصُّبح + المَدرَسة: بِنَفسُه                        bedroom + school yard
Act 3 (18-27) البيت: بيساعِد أُختُه                              bedroom + kitchen
"""
import figures as F
import props as P
import scene_kit as K
from paperart import hx, shade
from scenes_ep58 import girl
from scenes_ep59 import umm
from scenes_ep68 import kitchen_set, plate

WOOD = hx("#A97B4C")
WALL_A = hx("#DFC8A4")
WALL_B = hx("#D2B78E")
FLOOR = hx("#C09468")
SAND = hx("#E4C089")


# ------------------------------------------------------------------ people
def youssef(cv, x, y, s=1.24, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#D8E0C4"), vest=hx("#5E7A8C"), crouch=crouch)


def suha(cv, x, y, s=1.02, expr="happy", flip=False, arm_l=16, arm_r=20):
    girl(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
         dress=hx("#E7C7B4"))


# ------------------------------------------------------------------- props
def shoes(cv, x, y, w=300):
    lay = cv.layer((x - w, y - w * 0.6, x + w, y + w * 0.4))
    for sd in (-1, 1):
        cx_ = x + sd * w * 0.23
        lay.rr((cx_ - w * 0.21, y - w * 0.34, cx_ + w * 0.21, y - w * 0.06), 16, hx("#6E5238"))
        lay.rr((cx_ - w * 0.21, y - w * 0.14, cx_ + w * 0.21, y + w * 0.04), 12, hx("#3F3227"))
        lay.rr((cx_ - w * 0.13, y - w * 0.30, cx_ + w * 0.13, y - w * 0.20), 8, hx("#8A6A4C"))
    lay.wobble(amp=0.9, seed=int(abs(x)) % 199)
    cv.paste(lay, shadow=dict(dx=5, dy=8, blur=10, alpha=50))


def bag(cv, x, y, w=210, h=230, colour=hx("#B4733F")):
    lay = cv.layer((x - w, y - h - 40, x + w, y + 20))
    lay.rr((x - w * 0.5, y - h, x + w * 0.5, y), 16, colour)
    lay.rr((x - w * 0.5, y - h, x + w * 0.5, y - h * 0.78), 12, shade(colour, 1.14))
    lay.capsule((x - w * 0.16, y - h - 26), (x + w * 0.16, y - h - 26), 14, shade(colour, 0.82))
    lay.rr((x - w * 0.20, y - h * 0.52, x + w * 0.20, y - h * 0.34), 8, shade(colour, 0.88))
    lay.wobble(amp=1.0, seed=int(abs(x)) % 271)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=11, alpha=55))


# ------------------------------------------------------------------- sets
def bedroom(cv, window_x=790, bed_x=250, curtain=True):
    cv.fill_grad([(0.0, WALL_A), (0.55, hx("#D8BF9A")), (1.0, WALL_B)])
    K._blobs(cv, [(180, 300, 240, "#EDD7B2"), (860, 520, 250, "#E8CEA6"),
                  (520, 980, 320, "#DFC49C")], blur=65)
    K._glow(cv, window_x, 560, 320, (255, 232, 186), 80, 90)
    P.window(cv, (window_x - 130, 380, window_x + 130, 680))
    if curtain:
        lay = cv.layer((window_x + 120, 350, window_x + 300, 760))
        lay.rr((window_x + 130, 370, window_x + 270, 740), 12, hx("#C98A76"))
        for i in range(2):
            lay.rr((window_x + 142 + i * 52, 384, window_x + 172 + i * 52, 726), 8, hx("#B87A66"))
        lay.capsule((window_x + 118, 362), (window_x + 286, 362), 14, hx("#8E5F3C"))
        lay.wobble(amp=1.1, seed=41)
        cv.paste(lay, shadow=dict(dx=5, dy=10, blur=13, alpha=50))
    P.beam(cv, [(window_x - 120, 400), (window_x + 120, 400),
                (window_x + 200, 1500), (window_x - 220, 1500)], (255, 232, 178), 30)
    # floor
    lay = cv.layer((0, 1140, 1080, 1960))
    lay.rr((-30, 1200, 1110, 1960), 0, FLOOR)
    for i in range(5):
        lay.rr((-20, 1250 + i * 120, 1100, 1282 + i * 120), 6, hx("#B3875C"))
    lay.wobble(amp=1.0, seed=311)
    cv.paste(lay)
    # bed
    lay = cv.layer((bed_x - 190, 1240, bed_x + 210, 1560))
    lay.rr((bed_x - 180, 1310, bed_x + 200, 1490), 18, WOOD)
    lay.rr((bed_x - 168, 1320, bed_x + 188, 1470), 16, hx("#E7D7C0"))
    lay.rr((bed_x - 150, 1360, bed_x + 192, 1486), 14, hx("#7E9AB4"))
    for i in range(3):
        lay.rr((bed_x - 138 + i * 110, 1368, bed_x - 68 + i * 110, 1478), 9, hx("#93AEC6"))
    lay.rr((bed_x - 172, 1250, bed_x - 60, 1350), 12, hx("#F2EAD8"))
    lay.wobble(amp=1.2, seed=55)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=13, alpha=55))
    # chair with the school bag
    P.stool(cv, 860, 1570, 180, 120, hx("#A97B4C"))
    # a small framed picture over the bed
    lay = cv.layer((110, 450, 400, 720))
    lay.rr((120, 460, 390, 710), 12, hx("#8E5F3C"))
    lay.rr((140, 480, 370, 690), 6, hx("#CFE0DC"))
    lay.ell((186, 512, 250, 576), hx("#E8C87A"))
    lay.poly([(146, 676), (258, 570), (364, 676)], hx("#7E9A6A"))
    lay.wobble(amp=1.0, seed=131)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=55))
    P.rug(cv, 560, 1740, 520, 140, hx("#7E8C6A"), hx("#E7C89C"))


def yard(cv, sun_x=860, sun_y=420):
    """The school yard: a wall, a bench, one palm."""
    cv.fill_grad([(0.0, hx("#CFE3DE")), (0.45, hx("#EBD9B4")), (1.0, hx("#E9CE9E"))])
    K._glow(cv, sun_x, sun_y, 320, (255, 226, 170), 90, 90)
    P.sun(cv, sun_x, sun_y, 100, (248, 200, 118), glow=0.9)
    for (x, y, w) in [(220, 340, 220), (640, 300, 240)]:
        lay = cv.layer((x - w, y - 56, x + w, y + 56))
        for k in range(3):
            lay.ell((x - w + k * w * 0.5, y - 24, x - w * 0.2 + k * w * 0.5, y + 24),
                    (255, 250, 236, 115))
        cv.paste(lay)
    P.hills(cv, (-30, 1000, 1110, 1140), hx("#B9BF95"), amp=22, seed=17)
    P.ground(cv, 1240, SAND, amp=14, seed=9)
    P.ground(cv, 1360, hx("#D3A870"), amp=12, seed=12)
    # school wall
    lay = cv.layer((-40, 900, 1120, 1320))
    lay.rr((-40, 940, 1120, 1300), 8, hx("#E0C9A2"))
    lay.rr((-40, 920, 1120, 966), 8, hx("#C9A87E"))
    for i in range(4):
        lay.rr((60 + i * 260, 1010, 220 + i * 260, 1150), 10, hx("#8FBECB"))
    lay.wobble(amp=1.2, seed=101)
    cv.paste(lay, shadow=dict(dx=8, dy=14, blur=16, alpha=70))
    P.palm(cv, 980, 1330, 700, hx("#6E5136"), hx("#4E7C58"), seed=4)
    P.bench(cv, 300, 1620, 300, 110, hx("#A97B4C"))


# ------------------------------------------------------------------- act 1
def s01(cv):
    bedroom(cv)
    youssef(cv, 520, 1660, 1.20, expr="shock", arm_l=96, arm_r=90)


def s02(cv):
    bedroom(cv, window_x=320)
    umm(cv, 700, 1660, 1.34, expr="happy", flip=True, arm_l=40, arm_r=30)
    youssef(cv, 400, 1660, 1.18, expr="happy", arm_l=20, arm_r=26)
    shoes(cv, 560, 1666, 330)


def s03(cv):
    bedroom(cv)
    youssef(cv, 520, 1660, 1.20, expr="worried", arm_l=96, arm_r=90)


def s04(cv):
    bedroom(cv, window_x=320)
    umm(cv, 720, 1660, 1.34, expr="happy", flip=True, arm_l=104, arm_r=98)
    bag(cv, 860, 1450, 210, 230)
    youssef(cv, 400, 1660, 1.18, expr="happy", arm_l=20, arm_r=26)


def s05(cv):
    bedroom(cv)
    umm(cv, 680, 1660, 1.34, expr="happy", flip=True, arm_l=40, arm_r=104)
    youssef(cv, 360, 1660, 1.18, expr="worried", arm_l=16, arm_r=20)


def s06(cv):
    bedroom(cv, window_x=320)
    youssef(cv, 480, 1660, 1.22, expr="sorry", arm_l=16, arm_r=60)


def s07(cv):
    bedroom(cv)
    umm(cv, 660, 1660, 1.30, expr="happy", flip=True, arm_l=104, arm_r=98)
    youssef(cv, 340, 1660, 1.16, expr="happy", arm_l=40, arm_r=30)
    shoes(cv, 560, 1666, 320)
    bag(cv, 860, 1450, 180, 200)


def s08(cv):
    bedroom(cv, window_x=320)
    umm(cv, 640, 1660, 1.34, expr="happy", flip=True, arm_l=40, arm_r=100)
    youssef(cv, 360, 1660, 1.18, expr="happy", arm_l=20, arm_r=26)


# ------------------------------------------------------------------- act 2
def s09(cv):
    bedroom(cv)
    youssef(cv, 500, 1660, 1.22, expr="happy", arm_l=60, arm_r=40)


def s10(cv):
    bedroom(cv)
    youssef(cv, 520, 1660, 1.18, expr="happy", arm_l=16, arm_r=20, crouch=0.30)
    shoes(cv, 300, 1666, 340)


def s11(cv):
    bedroom(cv, window_x=320)
    bag(cv, 860, 1450, 210, 230)
    youssef(cv, 460, 1660, 1.20, expr="happy", arm_l=104, arm_r=90)


def s12(cv):
    bedroom(cv)
    youssef(cv, 500, 1660, 1.22, expr="worried", arm_l=96, arm_r=90)


def s13(cv):
    kitchen_set(cv, plates=1)
    umm(cv, 620, 1680, 1.32, expr="happy", flip=True, arm_l=40, arm_r=104)


def s14(cv):
    kitchen_set(cv, plates=1)
    youssef(cv, 420, 1680, 1.20, expr="happy", arm_l=104, arm_r=90)


def s15(cv):
    yard(cv)
    F.boy(cv, 660, 1600, s=1.14, expr="worried", flip=True, arm_l=16, arm_r=20,
          dress=hx("#DCD0B4"), vest=hx("#8C6E58"))
    youssef(cv, 420, 1600, 1.20, expr="happy", arm_l=20, arm_r=26)


def s16(cv):
    yard(cv, sun_x=320, sun_y=440)
    F.boy(cv, 660, 1600, s=1.16, expr="happy", flip=True, arm_l=104, arm_r=90,
          dress=hx("#DCD0B4"), vest=hx("#8C6E58"))
    youssef(cv, 420, 1600, 1.20, expr="happy", arm_l=16, arm_r=100)


def s17(cv):
    yard(cv, sun_x=860, sun_y=440)
    youssef(cv, 480, 1600, 1.22, expr="grin", arm_l=40, arm_r=30)


# ------------------------------------------------------------------- act 3
def s18(cv):
    bedroom(cv)
    suha(cv, 640, 1660, 1.02, expr="sad", flip=True, arm_l=90, arm_r=84)
    youssef(cv, 360, 1660, 1.18, expr="worried", arm_l=40, arm_r=30)


def s19(cv):
    bedroom(cv, window_x=320)
    youssef(cv, 460, 1660, 1.22, expr="happy", arm_l=16, arm_r=70)
    suha(cv, 720, 1660, 1.00, expr="sad", flip=True, arm_l=16, arm_r=20)


def s20(cv):
    bedroom(cv)
    suha(cv, 660, 1660, 1.00, expr="worried", flip=True, arm_l=16, arm_r=60)
    youssef(cv, 380, 1660, 1.18, expr="happy", arm_l=20, arm_r=26)


def s21(cv):
    bedroom(cv, window_x=320)
    youssef(cv, 420, 1660, 1.18, expr="happy", arm_l=104, arm_r=90)
    suha(cv, 700, 1660, 1.00, expr="happy", flip=True, arm_l=16, arm_r=20)
    shoes(cv, 560, 1666, 310)


def s22(cv):
    bedroom(cv)
    suha(cv, 520, 1660, 1.04, expr="grin", arm_l=104, arm_r=96)
    shoes(cv, 760, 1666, 320)


def s23(cv):
    bedroom(cv, window_x=320)
    umm(cv, 820, 1660, 1.30, expr="happy", flip=True, arm_l=40, arm_r=30)
    youssef(cv, 420, 1660, 1.18, expr="happy", arm_l=20, arm_r=26)
    suha(cv, 620, 1660, 1.00, expr="happy", flip=True, arm_l=16, arm_r=20)


def s24(cv):
    bedroom(cv)
    umm(cv, 700, 1660, 1.34, expr="worried", flip=True, arm_l=40, arm_r=104)
    youssef(cv, 380, 1660, 1.18, expr="happy", arm_l=20, arm_r=26)


def s25(cv):
    bedroom(cv, window_x=320)
    youssef(cv, 460, 1660, 1.22, expr="happy", arm_l=16, arm_r=70)


def s26(cv):
    bedroom(cv)
    youssef(cv, 420, 1660, 1.20, expr="grin", arm_l=104, arm_r=96)
    suha(cv, 700, 1660, 1.02, expr="grin", flip=True, arm_l=104, arm_r=96)


def s27(cv):
    bedroom(cv, window_x=320)
    umm(cv, 700, 1660, 1.34, expr="grin", flip=True, arm_l=104, arm_r=96)
    youssef(cv, 400, 1660, 1.18, expr="happy", arm_l=20, arm_r=26)


def title_bg(cv):
    bedroom(cv)
    youssef(cv, 400, 1660, 1.18, expr="happy", arm_l=104, arm_r=90)
    bag(cv, 860, 1450, 200, 220)
    shoes(cv, 560, 1666, 310)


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
    shoes(cv, 760, 1780, 140)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep70/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 70)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
