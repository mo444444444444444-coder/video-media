#!/usr/bin/env python3
"""scenes_ep61.py - «سالِم اللي سأل» (حكايات القَرية ٦١) — 27 plates.

Act 1 (1-9)   الكُتّاب: السَّبورة، وَسالِم بَيرفَع إيدُه           D.kuttab
Act 2 (10-18) بَعد الحَصة: الشِّيخ بَيفهِّم سالِم، ثُمَّ الدَّرَج      kuttab + steps
Act 3 (19-27) بُكرة تانية: سالِم قَرا، وَبَقى يِسأل               kuttab + village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
from paperart import hx, shade

WOOD = hx("#A97B4C")
BOARD = hx("#3F4A44")
BOARD_D = hx("#2F3833")
CHALK = hx("#E9E4D4")
STONE = hx("#B7AC98")
STONE_D = hx("#9A8F7C")


# ------------------------------------------------------------------ people
def salem(cv, x, y, s=1.30, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD0B4"), vest=hx("#6E8A6A"), crouch=crouch)


def sheikh(cv, x, y, s=1.46, expr="happy", flip=False, arm_l=16, arm_r=20):
    """The kuttab teacher: white turban, white beard, a long dark robe."""
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#E6DCC2"), vest=hx("#5E6B58"), hair=hx("#D9D3C6"))
    lay = cv.layer((x - 190 * s, y - 430 * s, x + 190 * s, y + 30 * s))
    hy = y - 250 * s
    # turban
    lay.ell((x - 72 * s, hy - 132 * s, x + 72 * s, hy - 62 * s), hx("#F3EEDF"))
    lay.rr((x - 74 * s, hy - 104 * s, x + 74 * s, hy - 74 * s), 14 * s, hx("#E4DCC6"))
    # beard: a small wedge on the chin, clear of the mouth
    lay.poly([(x - 26 * s, y - 196 * s), (x + 26 * s, y - 196 * s),
              (x + 10 * s, y - 146 * s), (x - 10 * s, y - 146 * s)], hx("#EFEADB"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 941)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=60))


def kid(cv, x, y, s=1.16, expr="happy", flip=False, arm_l=16, arm_r=20, vest=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#D6C8AA"), vest=vest or hx("#8A6A50"))


# ------------------------------------------------------------------- props
def blackboard(cv, x, y_top, w=560, h=340, marks=True):
    lay = cv.layer((x - w, y_top - 40, x + w, y_top + h + 60))
    lay.rr((x - w / 2, y_top, x + w / 2, y_top + h), 16, WOOD)
    lay.rr((x - w / 2 + 18, y_top + 18, x + w / 2 - 18, y_top + h - 18), 10, BOARD)
    lay.rr((x - w / 2 + 30, y_top + h - 8, x + w / 2 - 30, y_top + h + 16), 8, hx("#C1935F"))
    if marks:
        # a few chalk strokes that read as one written word
        for i in range(4):
            bx = x - w * 0.26 + i * w * 0.14
            lay.capsule((bx, y_top + h * 0.36), (bx + 8, y_top + h * 0.66), 6, CHALK)
        lay.ell((x - w * 0.30, y_top + h * 0.34, x - w * 0.22, y_top + h * 0.44), CHALK)
    lay.wobble(amp=1.0, seed=61)
    cv.paste(lay, shadow=dict(dx=7, dy=13, blur=14, alpha=80))


def steps(cv, x, y_base, w=460, n=4, h=64):
    lay = cv.layer((x - w, y_base - h * (n + 2), x + w, y_base + 30))
    for i in range(n):
        wid = w * (1 - i * 0.13)
        top = y_base - i * h
        lay.rr((x - wid / 2, top - h, x + wid / 2, top), 8, STONE if i % 2 == 0 else STONE_D)
    lay.wobble(amp=1.2, seed=67)
    cv.paste(lay, shadow=dict(dx=8, dy=14, blur=15, alpha=80))


def kuttab(cv, night=False):
    D.kuttab(cv, night=night, books=True, seed=61)


def village(cv, sun_x=850, sun_y=440):
    K.village(cv, sun_x=sun_x, sun_y=sun_y)


# ------------------------------------------------------------------- act 1
def s01(cv):
    kuttab(cv)
    blackboard(cv, 540, 700, 520, 320)
    salem(cv, 380, 1560, 1.26, expr="happy", arm_l=26, arm_r=30)


def s02(cv):
    kuttab(cv)
    salem(cv, 560, 1560, 1.28, expr="sorry", arm_l=26, arm_r=30, crouch=0.08)
    kid(cv, 820, 1560, 1.14, expr="happy", flip=True, arm_l=44, arm_r=30)


def s03(cv):
    kuttab(cv)
    blackboard(cv, 520, 660, 560, 340)
    sheikh(cv, 300, 1560, 1.40, expr="happy", arm_l=110, arm_r=104)


def s04(cv):
    kuttab(cv)
    blackboard(cv, 540, 640, 600, 360)
    sheikh(cv, 320, 1560, 1.38, expr="happy", flip=True, arm_l=110, arm_r=104)


def s05(cv):
    kuttab(cv)
    blackboard(cv, 540, 660, 560, 340)
    salem(cv, 500, 1560, 1.30, expr="worried", arm_l=104, arm_r=98)
    kid(cv, 820, 1570, 1.12, expr="happy", flip=True, arm_l=26, arm_r=30)


def s06(cv):
    kuttab(cv)
    blackboard(cv, 520, 660, 560, 340)
    sheikh(cv, 300, 1560, 1.40, expr="happy", arm_l=44, arm_r=30)
    salem(cv, 760, 1560, 1.28, expr="worried", flip=True, arm_l=26, arm_r=30)


def s07(cv):
    kuttab(cv)
    blackboard(cv, 520, 640, 600, 360)
    salem(cv, 540, 1560, 1.30, expr="sorry", arm_l=26, arm_r=30)


def s08(cv):
    kuttab(cv)
    salem(cv, 400, 1560, 1.28, expr="sorry", arm_l=26, arm_r=30)
    kid(cv, 660, 1580, 1.14, expr="laugh", arm_l=100, arm_r=94)
    kid(cv, 840, 1580, 1.14, expr="laugh", flip=True, arm_l=100, arm_r=94, vest=hx("#7C8AA0"))


def s09(cv):
    kuttab(cv)
    sheikh(cv, 340, 1560, 1.40, expr="sad", arm_l=44, arm_r=30)
    salem(cv, 760, 1560, 1.26, expr="sorry", flip=True, arm_l=26, arm_r=30, crouch=0.14)


# ------------------------------------------------------------------- act 2
def s10(cv):
    kuttab(cv)
    sheikh(cv, 380, 1560, 1.42, expr="happy", arm_l=44, arm_r=30)
    salem(cv, 760, 1560, 1.28, expr="sorry", flip=True, arm_l=26, arm_r=30)


def s11(cv):
    kuttab(cv)
    sheikh(cv, 380, 1560, 1.42, expr="worried", arm_l=110, arm_r=104)
    salem(cv, 780, 1560, 1.28, expr="sorry", flip=True, arm_l=26, arm_r=30)


def s12(cv):
    kuttab(cv)
    sheikh(cv, 380, 1560, 1.42, expr="worried", arm_l=26, arm_r=30)
    salem(cv, 780, 1560, 1.28, expr="sad", flip=True, arm_l=44, arm_r=30)


def s13(cv):
    kuttab(cv)
    sheikh(cv, 380, 1560, 1.42, expr="sad", arm_l=44, arm_r=30)
    salem(cv, 780, 1560, 1.28, expr="sorry", flip=True, arm_l=26, arm_r=30)


def s14(cv):
    kuttab(cv)
    sheikh(cv, 380, 1560, 1.42, expr="happy", arm_l=44, arm_r=30)
    salem(cv, 780, 1560, 1.28, expr="sorry", flip=True, arm_l=26, arm_r=30, crouch=0.10)


def s15(cv):
    kuttab(cv)
    sheikh(cv, 380, 1560, 1.42, expr="grin", arm_l=110, arm_r=104)
    salem(cv, 780, 1560, 1.28, expr="shock", flip=True, arm_l=26, arm_r=30)


def s16(cv):
    kuttab(cv)
    sheikh(cv, 380, 1560, 1.42, expr="happy", arm_l=44, arm_r=30)
    salem(cv, 780, 1560, 1.28, expr="sorry", flip=True, arm_l=26, arm_r=30)


def s17(cv):
    kuttab(cv)
    sheikh(cv, 400, 1560, 1.42, expr="happy", arm_l=110, arm_r=104)
    salem(cv, 800, 1560, 1.28, expr="happy", flip=True, arm_l=44, arm_r=30)


def s18(cv):
    village(cv, sun_x=860, sun_y=450)
    steps(cv, 700, 1560, 520, 4, 62)
    sheikh(cv, 420, 1500, 1.34, expr="happy", arm_l=44, arm_r=30)
    salem(cv, 780, 1430, 1.22, expr="happy", flip=True, arm_l=44, arm_r=30, crouch=0.30)


# ------------------------------------------------------------------- act 3
def s19(cv):
    village(cv, sun_x=860, sun_y=450)
    steps(cv, 720, 1560, 500, 4, 60)
    sheikh(cv, 420, 1490, 1.32, expr="happy", arm_l=110, arm_r=104)
    salem(cv, 800, 1420, 1.20, expr="worried", flip=True, arm_l=44, arm_r=30, crouch=0.28)


def s20(cv):
    village(cv, sun_x=300, sun_y=460)
    steps(cv, 720, 1560, 500, 4, 60)
    sheikh(cv, 420, 1490, 1.32, expr="grin", arm_l=44, arm_r=30)
    salem(cv, 800, 1420, 1.20, expr="happy", flip=True, arm_l=26, arm_r=30, crouch=0.28)


def s21(cv):
    kuttab(cv)
    blackboard(cv, 540, 660, 560, 340)
    salem(cv, 480, 1560, 1.30, expr="happy", arm_l=104, arm_r=98)


def s22(cv):
    kuttab(cv)
    blackboard(cv, 520, 660, 560, 340)
    sheikh(cv, 300, 1560, 1.40, expr="happy", arm_l=44, arm_r=30)
    salem(cv, 760, 1560, 1.28, expr="happy", flip=True, arm_l=104, arm_r=98)


def s23(cv):
    kuttab(cv)
    blackboard(cv, 520, 640, 600, 360)
    salem(cv, 520, 1560, 1.30, expr="grin", arm_l=104, arm_r=98)
    kid(cv, 840, 1580, 1.12, expr="shock", flip=True, arm_l=26, arm_r=30)


def s24(cv):
    kuttab(cv)
    sheikh(cv, 380, 1560, 1.42, expr="grin", arm_l=110, arm_r=104)
    salem(cv, 800, 1560, 1.28, expr="happy", flip=True, arm_l=26, arm_r=30)
    kid(cv, 980, 1590, 1.06, expr="happy", flip=True, arm_l=26, arm_r=30, vest=hx("#7C8AA0"))


def s25(cv):
    kuttab(cv)
    blackboard(cv, 540, 660, 540, 330)
    salem(cv, 500, 1560, 1.30, expr="happy", arm_l=104, arm_r=98)
    kid(cv, 800, 1580, 1.12, expr="happy", flip=True, arm_l=26, arm_r=30)


def s26(cv):
    village(cv, sun_x=860, sun_y=450)
    salem(cv, 620, 1560, 1.30, expr="happy", arm_l=44, arm_r=30)
    kid(cv, 860, 1580, 1.12, expr="worried", flip=True, arm_l=44, arm_r=30)


def s27(cv):
    village(cv, sun_x=300, sun_y=460)
    salem(cv, 420, 1560, 1.30, expr="grin", arm_l=110, arm_r=104)
    kid(cv, 760, 1580, 1.16, expr="happy", flip=True, arm_l=26, arm_r=30)


def title_bg(cv):
    kuttab(cv)
    blackboard(cv, 540, 660, 540, 330)
    sheikh(cv, 340, 1560, 1.30, expr="happy", arm_l=44, arm_r=30)
    salem(cv, 760, 1560, 1.22, expr="happy", flip=True, arm_l=104, arm_r=98)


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
    salem(cv, 460, 1830, 1.42, expr="happy", arm_l=104, arm_r=98)
    kid(cv, 760, 1830, 1.30, expr="happy", flip=True, arm_l=26, arm_r=30)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep61/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 61)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
