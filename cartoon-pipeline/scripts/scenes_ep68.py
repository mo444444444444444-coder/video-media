#!/usr/bin/env python3
"""scenes_ep68.py - «أَحلى أَكل» (حكايات القَرية ٦٨) — 27 plates.

Act 1 (1-6)   المَطبَخ: سَلمى زَهقانة من الأَكل                kitchen
Act 2 (7-16)  الشَّارِع + بَيت هُدى: الصِينِيّة وَالفَرَح        street + simple room
Act 3 (17-27) الرُّجوع: الشُّكر                                street + kitchen
"""
import figures as F
import props as P
import scene_kit as K
from paperart import hx, shade
from scenes_ep58 import girl
from scenes_ep59 import umm, village

WOOD = hx("#A97B4C")
PLATE = hx("#F4EAD8")
RICE = hx("#F0E2C2")
STEW = hx("#C87A4E")
TRAY = hx("#B98B52")


# ------------------------------------------------------------------ people
def salma(cv, x, y, s=1.24, expr="happy", flip=False, arm_l=16, arm_r=20):
    girl(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
         dress=hx("#E9C7C0"))


def huda(cv, x, y, s=1.12, expr="happy", flip=False, arm_l=16, arm_r=20):
    girl(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
         dress=hx("#BFD3E2"))


def huda_bro(cv, x, y, s=0.98, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD6C2"), vest=hx("#8C6E58"))


# ------------------------------------------------------------------- props
def plate(cv, x, y, w, food=True, stew=STEW):
    lay = cv.layer((x - w, y - w * 0.7, x + w, y + w * 0.7))
    lay.ell((x - w * 0.5, y - w * 0.17, x + w * 0.5, y + w * 0.17), PLATE)
    if food:
        lay.ell((x - w * 0.34, y - w * 0.13, x + w * 0.30, y + w * 0.12), RICE)
        lay.ell((x - w * 0.15, y - w * 0.10, x + w * 0.15, y + w * 0.05), stew)
    lay.wobble(amp=0.7, seed=int(abs(x)) % 311)
    cv.paste(lay, shadow=dict(dx=4, dy=7, blur=9, alpha=45))


def tray(cv, x, y, w=300, h=120, plates=2):
    lay = cv.layer((x - w, y - h * 2, x + w, y + h * 2))
    lay.ell((x - w * 0.5, y - h * 0.30, x + w * 0.5, y + h * 0.30), TRAY)
    lay.ell((x - w * 0.44, y - h * 0.24, x + w * 0.44, y + h * 0.24), shade(TRAY, 1.12))
    lay.wobble(amp=0.8, seed=int(abs(x)) % 173)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=11, alpha=50))
    if plates >= 1:
        plate(cv, x - w * 0.17, y - h * 0.02, w * 0.30)
    if plates >= 2:
        plate(cv, x + w * 0.17, y - h * 0.02, w * 0.30)


# ------------------------------------------------------------------- sets
def kitchen_set(cv, plates=1, food=True, doorway=False):
    """The kitchen's own table carries the meal; the oil jar stays off it."""
    info = K.kitchen(cv, doorway=doorway, jar_present=False)
    tx, ty = info["table"]
    if plates >= 1:
        plate(cv, tx - 86, ty - 16, 146, food=food)
    if plates >= 2:
        plate(cv, tx + 86, ty - 16, 146, food=food)


def room(cv, window_x=740, rug_x=520, basket_x=930):
    """The neighbour's simple room: one window, a shelf, a mat, a low bed."""
    cv.fill_grad([(0.0, hx("#EBD3AC")), (0.55, hx("#E4C79C")), (1.0, hx("#D8B98C"))])
    K._blobs(cv, [(200, 300, 240, "#F2DDB6"), (860, 520, 240, "#EFD6AE"),
                  (520, 1000, 320, "#E6C79B")], blur=65)
    K._glow(cv, window_x, 600, 320, (255, 232, 186), 80, 90)
    P.window(cv, (window_x - 120, 430, window_x + 120, 700))
    P.beam(cv, [(window_x - 110, 450), (window_x + 110, 450),
                (window_x + 190, 1500), (window_x - 210, 1500)], (255, 232, 178), 30)
    # wall shelf with two jars
    P.shelf(cv, 170, 500, 900, hx("#8E5F3C"))
    P.jar(cv, 250, 900, 130, 100, hx("#BE7A50"))
    P.jar(cv, 400, 900, 120, 92, hx("#A9744E"))
    # floor
    lay = cv.layer((0, 1140, 1080, 1960))
    lay.rr((-30, 1200, 1110, 1960), 0, hx("#C9A276"))
    for i in range(5):
        lay.rr((-20, 1250 + i * 120, 1100, 1282 + i * 120), 6, hx("#BE9366"))
    lay.wobble(amp=1.0, seed=311)
    cv.paste(lay)
    # low bed on the right
    lay = cv.layer((650, 1230, 1060, 1560))
    lay.rr((672, 1300, 1044, 1490), 18, hx("#A97B4C"))
    lay.rr((690, 1310, 1030, 1466), 16, hx("#C9A67C"))
    lay.rr((700, 1352, 1036, 1482), 14, hx("#B8705C"))
    for i in range(3):
        lay.rr((712 + i * 100, 1360, 780 + i * 100, 1474), 9, hx("#C98270"))
    lay.rr((1006, 1244, 1044, 1352), 12, hx("#E7D7C0"))
    lay.wobble(amp=1.2, seed=55)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=13, alpha=55))
    P.jar(cv, 150, 1500, 150, 110, hx("#BE7A50"))
    P.stool(cv, 330, 1580, 140, 96, hx("#A97B4C"))
    P.rug(cv, rug_x, 1720, 540, 150, hx("#B8705C"), hx("#E7C89C"))
    P.basket(cv, basket_x, 1620, 140, 100, hx("#B8844E"), hx("#E2B46C"))


def door_house(cv, x=720):
    """The small house at the end of the lane, with its door."""
    lay = cv.layer((x - 340, 600, x + 350, 1600))
    lay.rr((x - 320, 700, x + 330, 1600), 14, hx("#D9B287"))
    lay.rr((x - 350, 650, x + 360, 730), 12, hx("#B9885A"))
    lay.rr((x - 120, 990, x + 110, 1540), 12, hx("#8A5C38"))
    lay.rr((x - 100, 1010, x + 90, 1520), 8, hx("#A06B42"))
    lay.ell((x + 58, 1262, x + 86, 1294), hx("#E8C87A"))
    lay.rr((x + 170, 900, x + 280, 990), 8, hx("#8FBECB"))
    lay.wobble(amp=1.2, seed=77)
    cv.paste(lay, shadow=dict(dx=9, dy=15, blur=16, alpha=70))


def street(cv, sun_x=850, sun_y=430):
    village(cv, sun_x=sun_x, sun_y=sun_y)


# ------------------------------------------------------------------- act 1
def s01(cv):
    kitchen_set(cv, plates=0, doorway=True)
    salma(cv, 430, 1680, 1.24, expr="happy", arm_l=40, arm_r=30)


def s02(cv):
    kitchen_set(cv, plates=1)
    salma(cv, 430, 1680, 1.24, expr="happy", arm_l=22, arm_r=26)


def s03(cv):
    kitchen_set(cv, plates=1)
    salma(cv, 400, 1680, 1.24, expr="sad", arm_l=92, arm_r=86)
    umm(cv, 620, 1680, 1.34, expr="worried", flip=True, arm_l=20, arm_r=16)


def s04(cv):
    kitchen_set(cv, plates=1)
    umm(cv, 620, 1680, 1.34, expr="worried", flip=True, arm_l=20, arm_r=16)
    salma(cv, 360, 1680, 1.22, expr="sad", arm_l=16, arm_r=20)


def s05(cv):
    kitchen_set(cv, plates=1, doorway=True)
    umm(cv, 620, 1680, 1.34, expr="happy", flip=True, arm_l=40, arm_r=104)
    salma(cv, 380, 1680, 1.22, expr="worried", arm_l=16, arm_r=20)


def s06(cv):
    kitchen_set(cv, plates=1)
    salma(cv, 430, 1680, 1.24, expr="worried", arm_l=62, arm_r=44)


# ------------------------------------------------------------------- act 2
def s07(cv):
    street(cv, sun_x=300, sun_y=450)
    umm(cv, 700, 1580, 1.34, expr="happy", flip=True, arm_l=104, arm_r=100)
    salma(cv, 380, 1580, 1.22, expr="happy", arm_l=26, arm_r=30)
    tray(cv, 700, 1300, 280, 110)


def s08(cv):
    street(cv, sun_x=860, sun_y=440)
    door_house(cv, 720)
    umm(cv, 720, 1580, 1.34, expr="happy", flip=True, arm_l=104, arm_r=100)
    salma(cv, 430, 1580, 1.22, expr="happy", arm_l=26, arm_r=30)
    tray(cv, 720, 1300, 270, 105)


def s09(cv):
    street(cv, sun_x=860, sun_y=440)
    door_house(cv, 720)
    huda(cv, 720, 1580, 1.12, expr="happy", arm_l=46, arm_r=30)
    umm(cv, 330, 1580, 1.30, expr="happy", flip=True, arm_l=104, arm_r=100)
    salma(cv, 190, 1580, 1.18, expr="happy", arm_l=20, arm_r=26)
    tray(cv, 330, 1320, 240, 96)


def s10(cv):
    room(cv)
    huda(cv, 700, 1700, 1.14, expr="happy", flip=True, arm_l=16, arm_r=72)
    salma(cv, 360, 1700, 1.22, expr="happy", arm_l=20, arm_r=26)


def s11(cv):
    room(cv)
    P.table(cv, 560, 1420, 380, 80, WOOD)
    plate(cv, 500, 1410, 110)
    plate(cv, 620, 1412, 96, food=False)
    salma(cv, 300, 1700, 1.20, expr="worried", arm_l=16, arm_r=20)


def s12(cv):
    room(cv)
    P.table(cv, 600, 1420, 400, 80, WOOD)
    tray(cv, 600, 1382, 280, 108)
    umm(cv, 270, 1700, 1.30, expr="happy", arm_l=30, arm_r=100)


def s13(cv):
    room(cv)
    huda(cv, 540, 1700, 1.12, expr="grin", arm_l=112, arm_r=104)
    huda_bro(cv, 760, 1700, 1.00, expr="grin", arm_l=112, arm_r=104)


def s14(cv):
    room(cv)
    salma(cv, 330, 1700, 1.22, expr="happy", arm_l=16, arm_r=20)
    huda(cv, 650, 1700, 1.10, expr="grin", flip=True, arm_l=30, arm_r=24)
    huda_bro(cv, 850, 1700, 0.94, expr="grin", flip=True, arm_l=30, arm_r=24)


def s15(cv):
    room(cv)
    huda(cv, 660, 1700, 1.12, expr="happy", flip=True, arm_l=16, arm_r=82)
    salma(cv, 380, 1700, 1.22, expr="happy", arm_l=20, arm_r=26)


def s16(cv):
    room(cv)
    salma(cv, 470, 1700, 1.24, expr="sorry", arm_l=16, arm_r=16)


# ------------------------------------------------------------------- act 3
def s17(cv):
    street(cv, sun_x=300, sun_y=470)
    salma(cv, 420, 1580, 1.22, expr="sorry", arm_l=16, arm_r=20)
    umm(cv, 710, 1580, 1.34, expr="happy", flip=True, arm_l=20, arm_r=16)


def s18(cv):
    street(cv, sun_x=320, sun_y=470)
    umm(cv, 700, 1580, 1.34, expr="worried", flip=True, arm_l=62, arm_r=44)
    salma(cv, 370, 1580, 1.22, expr="sorry", arm_l=16, arm_r=20)


def s19(cv):
    street(cv, sun_x=340, sun_y=470)
    salma(cv, 430, 1580, 1.22, expr="sorry", arm_l=16, arm_r=100)
    umm(cv, 740, 1580, 1.34, expr="happy", flip=True, arm_l=20, arm_r=16)


def s20(cv):
    street(cv, sun_x=340, sun_y=470)
    umm(cv, 690, 1580, 1.34, expr="happy", flip=True, arm_l=40, arm_r=100)
    salma(cv, 350, 1580, 1.22, expr="happy", arm_l=20, arm_r=26)


def s21(cv):
    kitchen_set(cv, plates=1, doorway=True)
    salma(cv, 430, 1680, 1.24, expr="happy", arm_l=64, arm_r=46)
    umm(cv, 620, 1680, 1.32, expr="happy", flip=True, arm_l=30, arm_r=92)


def s22(cv):
    kitchen_set(cv, plates=2)
    salma(cv, 470, 1680, 1.24, expr="happy", arm_l=20, arm_r=24)


def s23(cv):
    kitchen_set(cv, plates=2)
    salma(cv, 460, 1680, 1.24, expr="grin", arm_l=112, arm_r=104)


def s24(cv):
    kitchen_set(cv, plates=2)
    umm(cv, 620, 1680, 1.32, expr="grin", flip=True, arm_l=112, arm_r=104)
    salma(cv, 380, 1680, 1.22, expr="happy", arm_l=20, arm_r=26)


def s25(cv):
    street(cv, sun_x=850, sun_y=430)
    huda(cv, 700, 1580, 1.12, expr="happy", flip=True, arm_l=20, arm_r=26)
    salma(cv, 400, 1580, 1.22, expr="happy", arm_l=16, arm_r=72)


def s26(cv):
    street(cv, sun_x=850, sun_y=430)
    salma(cv, 420, 1580, 1.22, expr="grin", arm_l=30, arm_r=100)
    huda(cv, 690, 1580, 1.12, expr="grin", flip=True, arm_l=30, arm_r=100)


def s27(cv):
    kitchen_set(cv, plates=2)
    umm(cv, 620, 1680, 1.32, expr="grin", flip=True, arm_l=112, arm_r=104)
    salma(cv, 420, 1680, 1.24, expr="happy", arm_l=20, arm_r=26)


def title_bg(cv):
    kitchen_set(cv, plates=2)
    salma(cv, 400, 1680, 1.24, expr="happy", arm_l=64, arm_r=46)
    huda(cv, 700, 1680, 1.14, expr="happy", flip=True, arm_l=46, arm_r=30)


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
    salma(cv, 420, 1830, 1.34, expr="grin", arm_l=112, arm_r=104)
    tray(cv, 740, 1640, 260, 100)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep68/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 68)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
