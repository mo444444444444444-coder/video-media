#!/usr/bin/env python3
"""scenes_ep69.py - «بَلَح بُدري» (حكايات القَرية ٦٩) — 27 plates.

Act 1 (1-8)   جِنينة النَّخل: البَلَح البُدري                    palm grove
Act 2 (9-18)  سَطح البيت: البَلَح نَشِف                           rooftop
Act 3 (19-27) الجِنينة تاني: الصَّبر وَالبَلَح الحِلو              palm grove, ripe
"""
import math

import figures as F
import props as P
import scene_kit as K
from paperart import hx, shade
from scenes_ep49 import grandpa
from scenes_ep53 import palm_big
from scenes_ep59 import umm
import scenes_ep53 as P53

SAND = hx("#E4C089")
SAND_D = hx("#D3A870")
TRUNK = hx("#8A6A48")
LEAF = hx("#4E7C58")
LEAF_L = hx("#6E9A5C")
RIPE = hx("#C0392B")
RIPE_D = hx("#96281B")
UNRIPE = hx("#9DBF6A")
UNRIPE_D = hx("#84A858")
BAG = hx("#B8844E")


# ------------------------------------------------------------------ people
def yasin(cv, x, y, s=1.24, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#E4D6B8"), vest=hx("#7E6E8C"), crouch=crouch)


def saad(cv, x, y, s=1.42, expr="happy", flip=False, arm_l=16, arm_r=20):
    grandpa(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r)


# ------------------------------------------------------------------- props
def palm(cv, x, y_base, h=1080, ripe=True, seedn=5):
    P53.DATE = RIPE if ripe else UNRIPE
    P53.DATE_D = RIPE_D if ripe else UNRIPE_D
    palm_big(cv, x, y_base, h=h, seedn=seedn, dates=True)


def bag(cv, x, y_base, w=300, h=250, dates=True):
    """A full cloth bag of dates, tied at the top."""
    lay = cv.layer((x - w, y_base - h - 90, x + w, y_base + 20))
    lay.poly([(x - w * 0.42, y_base - h), (x + w * 0.42, y_base - h),
              (x + w * 0.52, y_base), (x - w * 0.52, y_base)], BAG)
    lay.poly([(x - w * 0.42, y_base - h), (x + w * 0.42, y_base - h),
              (x + w * 0.30, y_base - h * 0.52), (x - w * 0.30, y_base - h * 0.52)],
             shade(BAG, 1.12))
    lay.capsule((x - w * 0.30, y_base - h - 40), (x + w * 0.30, y_base - h - 40), 26, shade(BAG, 0.86))
    if dates:
        for i in range(7):
            dx_ = x - w * 0.30 + (i % 4) * w * 0.18
            dy_ = y_base - h - 26 - (i // 4) * 22
            lay.ell((dx_ - 14, dy_ - 16, dx_ + 14, dy_ + 16), RIPE if i % 2 else RIPE_D)
    lay.wobble(amp=1.2, seed=int(abs(x)) % 419)
    cv.paste(lay, shadow=dict(dx=7, dy=12, blur=14, alpha=65))


def date_hand(cv, x, y, w=120, ripe=True):
    lay = cv.layer((x - w, y - w, x + w, y + w))
    for i in range(4):
        lay.ell((x - w * 0.4 + i * w * 0.26, y - 16, x - w * 0.4 + i * w * 0.26 + w * 0.24, y + 18),
                (RIPE if ripe else UNRIPE) if i % 2 else (RIPE_D if ripe else UNRIPE_D))
    lay.wobble(amp=0.8, seed=int(abs(x)) % 233)
    cv.paste(lay)


# ------------------------------------------------------------------- sets
def grove(cv, ripe=True, sun_x=860, sun_y=420, palms=3):
    cv.fill_grad([(0.0, hx("#CFE3DE")), (0.45, hx("#EBD9B4")), (1.0, hx("#E9CE9E"))])
    K._glow(cv, sun_x, sun_y, 320, (255, 226, 170), 90, 90)
    P.sun(cv, sun_x, sun_y, 100, (248, 200, 118), glow=0.9)
    for (x, y, w) in [(200, 360, 220), (620, 300, 240)]:
        lay = cv.layer((x - w, y - 60, x + w, y + 60))
        for k in range(3):
            lay.ell((x - w + k * w * 0.5, y - 26, x - w * 0.2 + k * w * 0.5, y + 26),
                    (255, 248, 232, 110))
        cv.paste(lay)
    P.hills(cv, (-30, 980, 1110, 1120), hx("#B9BF95"), amp=24, seed=11)
    P.hills(cv, (-30, 1040, 1110, 1150), hx("#9FAE80"), amp=16, seed=13)
    P.ground(cv, 1210, SAND, amp=14, seed=9)
    P.ground(cv, 1330, SAND_D, amp=12, seed=12)
    if palms >= 3:
        palm(cv, 170, 1330, 900, ripe=ripe, seedn=3)
        palm(cv, 950, 1340, 830, ripe=ripe, seedn=7)
    palm(cv, 560, 1380, 1180, ripe=ripe, seedn=5)


def rooftop(cv, sun_x=780, sun_y=380):
    """The roof of the house: a low parapet, the sky, a washing line."""
    cv.fill_grad([(0.0, hx("#CFE3DE")), (0.4, hx("#EFDCB8")), (1.0, hx("#E7CB9C"))])
    K._glow(cv, sun_x, sun_y, 320, (255, 228, 176), 90, 90)
    P.sun(cv, sun_x, sun_y, 96, (248, 202, 122), glow=0.9)
    for (x, y, w) in [(230, 330, 210), (640, 280, 230)]:
        lay = cv.layer((x - w, y - 56, x + w, y + 56))
        for k in range(3):
            lay.ell((x - w + k * w * 0.5, y - 24, x - w * 0.2 + k * w * 0.5, y + 24),
                    (255, 250, 236, 115))
        cv.paste(lay)
    # far rooftops
    lay = cv.layer((0, 980, 1080, 1240))
    for (x, w, h) in [(120, 240, 120), (430, 280, 150), (780, 260, 110)]:
        lay.rr((x - w / 2, 1160 - h, x + w / 2, 1180), 10, hx("#D6B084"))
        lay.rr((x - w / 2 - 14, 1150 - h, x + w / 2 + 14, 1172 - h), 8, hx("#B9885A"))
    lay.wobble(amp=1.2, seed=61)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=55))
    # roof floor
    lay = cv.layer((0, 1180, 1080, 1960))
    lay.rr((-30, 1200, 1110, 1960), 0, hx("#CBAE84"))
    for i in range(5):
        lay.rr((-20, 1250 + i * 120, 1100, 1282 + i * 120), 6, hx("#BF9F74"))
    lay.wobble(amp=1.0, seed=317)
    cv.paste(lay)
    # parapet
    lay = cv.layer((0, 1180, 1080, 1300))
    lay.rr((-20, 1190, 1100, 1290), 10, hx("#C08C5E"))
    lay.rr((-20, 1178, 1100, 1210), 8, hx("#D3A277"))
    lay.wobble(amp=1.1, seed=87)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=60))
    # washing line
    lay = cv.layer((80, 380, 1010, 760))
    lay.capsule((90, 470), (1000, 430), 5, hx("#8A6A48"))
    for (cx_, cy_, w_, h_, col) in [(220, 470, 90, 130, hx("#7FA8C4")),
                                    (420, 460, 80, 120, hx("#C4705E")),
                                    (640, 450, 96, 140, hx("#D9B45E"))]:
        lay.rr((cx_ - w_ / 2, cy_, cx_ + w_ / 2, cy_ + h_), 8, col)
        lay.rr((cx_ - w_ / 2, cy_ + h_ * 0.62, cx_ + w_ / 2, cy_ + h_), 6, shade(col, 0.88))
    lay.wobble(amp=1.4, seed=29)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=11, alpha=45))
    P.mat = None
    P.rug(cv, 520, 1700, 560, 150, hx("#B8705C"), hx("#E7C89C"))


# ------------------------------------------------------------------- act 1
def crown_close(cv):
    """A close-up of the crown: drooping fronds and date clusters fill the frame."""
    cv.fill_grad([(0.0, hx("#D7E6DE")), (0.5, hx("#EFE0BE")), (1.0, hx("#E7CB9C"))])
    K._glow(cv, 540, 700, 520, (255, 228, 176), 90, 110)
    lay = cv.layer((0, 0, 1080, 1920))
    CY = 620
    lay.poly([(496, 1920), (584, 1920), (568, 900), (512, 900)], TRUNK)
    lay.ell((498, CY - 40, 582, CY + 34), TRUNK)
    for i in range(9):
        a = -188 + i * 23.5
        rad = math.radians(a)
        ex = 540 + math.cos(rad) * 600
        ey = CY + math.sin(rad) * 340 + 300
        lay.capsule((540, CY), (ex, ey), 54, LEAF if i % 2 else LEAF_L)
        for k in range(7):
            t = 0.34 + k * 0.11
            px = 540 + (ex - 540) * t
            py = CY + (ey - CY) * t
            lay.capsule((px, py), (px + 70, py + 48), 14, shade(LEAF, 0.92))
    for sd in (-1, 1):
        cx_ = 540 + sd * 170
        for k in range(3):
            lay.capsule((cx_, CY + 40), (cx_ + sd * 16, CY + 130 + k * 52), 8, TRUNK)
        for k in range(12):
            dx_ = cx_ + sd * 20 + (k % 3) * 26 - 26
            dy_ = CY + 170 + (k // 3) * 52
            lay.ell((dx_ - 20, dy_ - 24, dx_ + 20, dy_ + 24), RIPE if k % 2 else RIPE_D)
    lay.wobble(amp=1.3, seed=5)
    cv.paste(lay, shadow=dict(dx=10, dy=16, blur=20, alpha=80))


def s01(cv):
    """Opening: a close-up of the crown, no people — a different first shot."""
    crown_close(cv)


def s02(cv):
    grove(cv, ripe=True)
    yasin(cv, 480, 1600, 1.20, expr="happy", arm_l=20, arm_r=26)


def s03(cv):
    grove(cv, ripe=True, sun_x=320, sun_y=440)
    yasin(cv, 480, 1600, 1.22, expr="grin", arm_l=104, arm_r=98)


def s04(cv):
    grove(cv, ripe=True, sun_x=860, sun_y=430)
    yasin(cv, 540, 1560, 1.16, expr="happy", arm_l=120, arm_r=110, crouch=0.55)


def s05(cv):
    grove(cv, ripe=True, sun_x=320, sun_y=430)
    yasin(cv, 400, 1600, 1.20, expr="happy", arm_l=40, arm_r=30)
    bag(cv, 720, 1620, 300, 240)


def s06(cv):
    grove(cv, ripe=True)
    saad(cv, 760, 1600, 1.38, expr="happy", flip=True, arm_l=40, arm_r=100)
    yasin(cv, 420, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)
    bag(cv, 590, 1640, 210, 170)


def s07(cv):
    grove(cv, ripe=True, sun_x=320, sun_y=430)
    saad(cv, 700, 1600, 1.38, expr="worried", flip=True, arm_l=40, arm_r=104)
    yasin(cv, 380, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)
    bag(cv, 560, 1650, 200, 165)


def s08(cv):
    grove(cv, ripe=True, sun_x=320, sun_y=430)
    yasin(cv, 480, 1600, 1.22, expr="grin", arm_l=96, arm_r=90)
    bag(cv, 760, 1630, 250, 210)


# ------------------------------------------------------------------- act 2
def s09(cv):
    rooftop(cv)
    bag(cv, 600, 1640, 300, 250)
    yasin(cv, 300, 1660, 1.18, expr="happy", arm_l=40, arm_r=30)


def s10(cv):
    rooftop(cv, sun_x=320, sun_y=400)
    yasin(cv, 480, 1660, 1.22, expr="happy", arm_l=16, arm_r=110)
    date_hand(cv, 700, 1330, 110)


def s11(cv):
    rooftop(cv, sun_x=320, sun_y=400)
    yasin(cv, 480, 1660, 1.22, expr="shock", arm_l=16, arm_r=70)


def s12(cv):
    rooftop(cv, sun_x=320, sun_y=400)
    yasin(cv, 480, 1660, 1.22, expr="sad", arm_l=16, arm_r=110)


def s13(cv):
    rooftop(cv)
    yasin(cv, 300, 1660, 1.18, expr="happy", arm_l=40, arm_r=30)
    for i in range(6):
        lay = cv.layer((420 + i * 80, 1420, 500 + i * 80, 1480))
        lay.ell((424 + i * 80, 1424, 496 + i * 80, 1476), RIPE if i % 2 else RIPE_D)
        cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=55))


def s14(cv):
    rooftop(cv, sun_x=860, sun_y=400)
    for i in range(6):
        lay = cv.layer((300 + i * 90, 1430, 380 + i * 90, 1478))
        lay.ell((306 + i * 90, 1434, 374 + i * 90, 1474), hx("#6B5B4A"))
        cv.paste(lay, shadow=dict(dx=4, dy=7, blur=9, alpha=50))
    bag(cv, 780, 1660, 260, 200, dates=False)


def s15(cv):
    rooftop(cv)
    umm(cv, 700, 1660, 1.34, expr="worried", flip=True, arm_l=40, arm_r=30)
    yasin(cv, 360, 1660, 1.18, expr="sorry", arm_l=16, arm_r=20)


def s16(cv):
    rooftop(cv, sun_x=320, sun_y=400)
    umm(cv, 660, 1660, 1.36, expr="worried", flip=True, arm_l=40, arm_r=104)
    yasin(cv, 340, 1660, 1.18, expr="sorry", arm_l=16, arm_r=20)


def s17(cv):
    rooftop(cv, sun_x=320, sun_y=400)
    yasin(cv, 460, 1660, 1.22, expr="sorry", arm_l=16, arm_r=60)


def s18(cv):
    rooftop(cv)
    umm(cv, 700, 1660, 1.34, expr="happy", flip=True, arm_l=40, arm_r=100)
    yasin(cv, 360, 1660, 1.18, expr="worried", arm_l=16, arm_r=20)


# ------------------------------------------------------------------- act 3
def s19(cv):
    grove(cv, ripe=True, sun_x=320, sun_y=440)
    yasin(cv, 420, 1600, 1.18, expr="sorry", arm_l=40, arm_r=30)
    bag(cv, 640, 1640, 230, 190)
    saad(cv, 880, 1600, 1.32, expr="happy", flip=True, arm_l=20, arm_r=26)


def s20(cv):
    grove(cv, ripe=True, sun_x=860, sun_y=440)
    saad(cv, 700, 1600, 1.40, expr="happy", flip=True, arm_l=40, arm_r=30)
    yasin(cv, 360, 1600, 1.18, expr="sorry", arm_l=16, arm_r=70)


def s21(cv):
    grove(cv, ripe=True, sun_x=860, sun_y=440)
    saad(cv, 720, 1600, 1.40, expr="grin", flip=True, arm_l=104, arm_r=98)
    yasin(cv, 380, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def s22(cv):
    grove(cv, ripe=True, sun_x=320, sun_y=440)
    saad(cv, 760, 1600, 1.36, expr="happy", flip=True, arm_l=60, arm_r=40)
    yasin(cv, 420, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def s23(cv):
    grove(cv, ripe=True, sun_x=860, sun_y=430)
    yasin(cv, 480, 1600, 1.20, expr="happy", arm_l=104, arm_r=30)


def s24(cv):
    grove(cv, ripe=True, sun_x=860, sun_y=430)
    saad(cv, 700, 1600, 1.38, expr="happy", flip=True, arm_l=40, arm_r=110)
    yasin(cv, 360, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def s25(cv):
    grove(cv, ripe=True, sun_x=320, sun_y=440)
    yasin(cv, 480, 1600, 1.22, expr="grin", arm_l=104, arm_r=98)
    date_hand(cv, 760, 1330, 120)


def s26(cv):
    grove(cv, ripe=True, sun_x=860, sun_y=440)
    yasin(cv, 420, 1600, 1.20, expr="grin", arm_l=60, arm_r=40)
    F.boy(cv, 640, 1600, s=1.10, expr="grin", flip=True, arm_l=40, arm_r=30,
          dress=hx("#DCD0B4"), vest=hx("#6E8A6A"))
    F.boy(cv, 840, 1600, s=1.06, expr="grin", flip=True, arm_l=30, arm_r=24,
          dress=hx("#E7D7C0"), vest=hx("#8C6E58"))
    date_hand(cv, 540, 1400, 100)


def s27(cv):
    grove(cv, ripe=True, sun_x=320, sun_y=430)
    saad(cv, 720, 1600, 1.40, expr="grin", flip=True, arm_l=104, arm_r=98)
    yasin(cv, 360, 1600, 1.18, expr="happy", arm_l=20, arm_r=26)


def title_bg(cv):
    grove(cv, ripe=True, sun_x=860, sun_y=420)
    yasin(cv, 400, 1600, 1.18, expr="happy", arm_l=104, arm_r=98)
    bag(cv, 700, 1640, 240, 200)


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
    yasin(cv, 420, 1830, 1.34, expr="grin", arm_l=104, arm_r=98)
    date_hand(cv, 760, 1620, 130)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep69/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 69)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
