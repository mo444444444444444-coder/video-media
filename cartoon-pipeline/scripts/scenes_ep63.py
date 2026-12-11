#!/usr/bin/env python3
"""scenes_ep63.py - «سَيف وَالغَضَب» (حكايات القَرية ٦٣) — 27 plates.

Act 1 (1-6)   مَلعَب القَرية: الخسارة، الزَّعيق، وَالصَّحاب بَيمشوا   village
Act 2 (7-16)  تِحت الشَّجَرة: الأَب بَيفهِّم سَيف                    village + tree
Act 3 (17-27) بُكرة: سَيف بَيعُد لِخَمْسة، وَيكسَب                     village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
from paperart import hx, shade
from scenes_ep58 import girl
from scenes_ep59 import jar, palm, village, well

WOOD = hx("#A97B4C")


# ------------------------------------------------------------------ people
def saif(cv, x, y, s=1.30, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD0B4"), vest=hx("#8A6A50"), crouch=crouch)


def abu(cv, x, y, s=1.52, expr="happy", flip=False, arm_l=16, arm_r=20):
    """Saif's father: taller, a moustache, a dark green vest."""
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#EADFC4"), vest=hx("#5E6B58"))
    lay = cv.layer((x - 160 * s, y - 400 * s, x + 160 * s, y + 30 * s))
    hy = y - 250 * s
    lay.rr((x - 20 * s, hy - 52 * s, x + 20 * s, hy - 42 * s), 5 * s, hx("#4A3A2E"))
    lay.wobble(amp=1.0, seed=int(abs(x)) % 929)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=55))


def mate(cv, x, y, s=1.20, expr="happy", flip=False, arm_l=16, arm_r=20, vest=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#D6C8AA"), vest=vest or hx("#8A6A50"))


def sister(cv, x, y, s=1.06, expr="happy", flip=False, arm_l=16, arm_r=20):
    girl(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
         dress=hx("#E7D7C0"))


# ------------------------------------------------------------------- props
def ball(cv, x, y, r=48):
    P.ball(cv, x, y, r, hx("#C8564B"))


def tree(cv, x, y_base, h=620):
    D.tree_simple(cv, x, y_base, h)


# ------------------------------------------------------------------- act 1
def s01(cv):
    village(cv)
    saif(cv, 380, 1560, 1.28, expr="happy", arm_l=100, arm_r=94)
    mate(cv, 640, 1570, 1.18, expr="happy", flip=True, arm_l=100, arm_r=94)
    ball(cv, 520, 1180, 44)


def s02(cv):
    village(cv, sun_x=860, sun_y=450)
    saif(cv, 380, 1560, 1.28, expr="sad", arm_l=100, arm_r=94)
    ball(cv, 700, 900, 44)
    mate(cv, 860, 1570, 1.16, expr="shock", flip=True, arm_l=26, arm_r=30)


def s03(cv):
    village(cv, sun_x=860, sun_y=450)
    saif(cv, 420, 1560, 1.28, expr="sad", arm_l=44, arm_r=30)
    mate(cv, 720, 1570, 1.16, expr="happy", flip=True, arm_l=26, arm_r=30)
    mate(cv, 900, 1580, 1.14, expr="happy", flip=True, arm_l=26, arm_r=30, vest=hx("#7C8AA0"))


def s04(cv):
    village(cv, sun_x=860, sun_y=450)
    saif(cv, 480, 1560, 1.30, expr="laugh", arm_l=110, arm_r=104)
    ball(cv, 760, 1300, 42)


def s05(cv):
    village(cv, sun_x=300, sun_y=460)
    saif(cv, 440, 1560, 1.26, expr="sad", arm_l=26, arm_r=30)
    mate(cv, 760, 1570, 1.16, expr="sad", flip=True, arm_l=26, arm_r=30)


def s06(cv):
    village(cv, sun_x=300, sun_y=460)
    tree(cv, 800, 1500, 600)
    saif(cv, 460, 1560, 1.26, expr="sad", arm_l=26, arm_r=30, crouch=0.30)


# ------------------------------------------------------------------- act 2
def s07(cv):
    village(cv, sun_x=300, sun_y=470)
    tree(cv, 820, 1500, 620)
    abu(cv, 480, 1560, 1.44, expr="worried", arm_l=44, arm_r=30)
    saif(cv, 300, 1580, 1.16, expr="sad", flip=True, arm_l=26, arm_r=30, crouch=0.34)


def s08(cv):
    village(cv, sun_x=300, sun_y=470)
    tree(cv, 840, 1500, 600)
    abu(cv, 420, 1560, 1.44, expr="worried", arm_l=110, arm_r=104)
    saif(cv, 720, 1580, 1.20, expr="sad", flip=True, arm_l=26, arm_r=30, crouch=0.26)


def s09(cv):
    village(cv, sun_x=300, sun_y=470)
    tree(cv, 840, 1500, 600)
    abu(cv, 420, 1560, 1.44, expr="sad", arm_l=44, arm_r=30)
    saif(cv, 720, 1580, 1.20, expr="sorry", flip=True, arm_l=44, arm_r=30, crouch=0.22)


def s10(cv):
    village(cv, sun_x=300, sun_y=470)
    tree(cv, 840, 1500, 600)
    abu(cv, 400, 1560, 1.44, expr="sad", arm_l=44, arm_r=30)
    saif(cv, 740, 1580, 1.20, expr="sorry", flip=True, arm_l=26, arm_r=30)


def s11(cv):
    village(cv, sun_x=300, sun_y=470)
    tree(cv, 840, 1500, 600)
    abu(cv, 400, 1560, 1.44, expr="sad", arm_l=26, arm_r=30)
    saif(cv, 740, 1580, 1.20, expr="sad", flip=True, arm_l=26, arm_r=30, crouch=0.16)


def s12(cv):
    village(cv, sun_x=300, sun_y=470)
    tree(cv, 840, 1500, 600)
    abu(cv, 400, 1560, 1.44, expr="happy", arm_l=110, arm_r=104)
    saif(cv, 740, 1580, 1.20, expr="shock", flip=True, arm_l=26, arm_r=30)


def s13(cv):
    village(cv, sun_x=300, sun_y=470)
    tree(cv, 840, 1500, 600)
    abu(cv, 400, 1560, 1.44, expr="happy", arm_l=44, arm_r=30)
    saif(cv, 740, 1580, 1.20, expr="worried", flip=True, arm_l=44, arm_r=30)


def s14(cv):
    village(cv, sun_x=300, sun_y=470)
    tree(cv, 840, 1500, 600)
    abu(cv, 400, 1560, 1.44, expr="happy", arm_l=110, arm_r=104)
    saif(cv, 740, 1580, 1.20, expr="happy", flip=True, arm_l=26, arm_r=30)


def s15(cv):
    village(cv, sun_x=300, sun_y=470)
    tree(cv, 840, 1500, 600)
    abu(cv, 400, 1560, 1.44, expr="grin", arm_l=44, arm_r=30)
    saif(cv, 740, 1580, 1.20, expr="happy", flip=True, arm_l=44, arm_r=30)


def s16(cv):
    village(cv, sun_x=300, sun_y=470)
    tree(cv, 840, 1500, 600)
    abu(cv, 400, 1560, 1.44, expr="happy", arm_l=44, arm_r=30)
    saif(cv, 740, 1580, 1.20, expr="happy", flip=True, arm_l=26, arm_r=30)


# ------------------------------------------------------------------- act 3
def s17(cv):
    village(cv, sun_x=860, sun_y=450)
    saif(cv, 380, 1560, 1.28, expr="happy", arm_l=26, arm_r=30)
    mate(cv, 660, 1570, 1.18, expr="happy", flip=True, arm_l=44, arm_r=30)
    ball(cv, 520, 1180, 42)


def s18(cv):
    village(cv, sun_x=860, sun_y=450)
    saif(cv, 400, 1560, 1.28, expr="sad", arm_l=44, arm_r=30)
    mate(cv, 700, 1570, 1.16, expr="grin", flip=True, arm_l=100, arm_r=94)


def s19(cv):
    village(cv, sun_x=860, sun_y=450)
    saif(cv, 480, 1560, 1.30, expr="sorry", arm_l=26, arm_r=30)


def s20(cv):
    village(cv, sun_x=860, sun_y=450)
    saif(cv, 480, 1560, 1.30, expr="happy", arm_l=110, arm_r=104)
    mate(cv, 760, 1570, 1.16, expr="shock", flip=True, arm_l=26, arm_r=30)


def s21(cv):
    village(cv, sun_x=860, sun_y=450)
    saif(cv, 380, 1560, 1.26, expr="happy", arm_l=44, arm_r=30)
    mate(cv, 620, 1570, 1.16, expr="shock", flip=True, arm_l=26, arm_r=30)
    mate(cv, 820, 1580, 1.14, expr="shock", flip=True, arm_l=26, arm_r=30, vest=hx("#7C8AA0"))


def s22(cv):
    village(cv, sun_x=860, sun_y=450)
    saif(cv, 360, 1560, 1.26, expr="happy", arm_l=26, arm_r=30)
    mate(cv, 700, 1570, 1.18, expr="grin", flip=True, arm_l=110, arm_r=104)


def s23(cv):
    village(cv, sun_x=300, sun_y=460)
    saif(cv, 400, 1560, 1.28, expr="happy", arm_l=100, arm_r=94)
    mate(cv, 720, 1570, 1.16, expr="happy", flip=True, arm_l=100, arm_r=94)
    ball(cv, 560, 1180, 42)


def s24(cv):
    village(cv, sun_x=300, sun_y=460)
    saif(cv, 440, 1560, 1.30, expr="grin", arm_l=110, arm_r=104)
    mate(cv, 760, 1570, 1.16, expr="sad", flip=True, arm_l=26, arm_r=30)


def s25(cv):
    village(cv)
    abu(cv, 720, 1560, 1.46, expr="grin", flip=True, arm_l=110, arm_r=104)
    saif(cv, 380, 1560, 1.28, expr="happy", arm_l=26, arm_r=30)


def s26(cv):
    village(cv)
    sister(cv, 720, 1560, 1.02, expr="worried", flip=True, arm_l=44, arm_r=30)
    saif(cv, 420, 1560, 1.28, expr="happy", arm_l=26, arm_r=30)


def s27(cv):
    village(cv)
    sister(cv, 700, 1560, 1.02, expr="happy", flip=True, arm_l=26, arm_r=30)
    saif(cv, 400, 1560, 1.28, expr="grin", arm_l=110, arm_r=104)


def title_bg(cv):
    village(cv, sun_x=850, sun_y=430)
    abu(cv, 700, 1560, 1.34, expr="happy", flip=True, arm_l=44, arm_r=30)
    saif(cv, 420, 1560, 1.26, expr="happy", arm_l=26, arm_r=30)
    ball(cv, 900, 1300, 40)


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
    saif(cv, 480, 1830, 1.40, expr="happy", arm_l=44, arm_r=30)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep63/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 63)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
