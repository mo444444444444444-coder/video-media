#!/usr/bin/env python3
"""scenes_ep65.py - «لَمّا قال عُمر لَأ» (حكايات القَرية ٦٥) — 27 plates.

Act 1 (1-8)   شَط التُّرعة: الصَّحاب بَينزِلوا، عُمر بَيقول لَأ        canal + village
Act 2 (9-18)  الرَّيِّس وَالمِرساة: إِنقاذ الوَلَد                      canal + boat
Act 3 (19-27) بُكرة: اللَّعِب بَعيد عَن المَيّة                        village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
from paperart import hx, shade
from scenes_ep47 import canal, splash
from scenes_ep58 import girl
from scenes_ep59 import village, palm, jar

WOOD = hx("#A97B4C")
WATER = hx("#5E9AA0")


# ------------------------------------------------------------------ people
def omar(cv, x, y, s=1.28, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD0B4"), vest=hx("#8A6A50"), crouch=crouch)


def rayes(cv, x, y, s=1.52, expr="happy", flip=False, arm_l=16, arm_r=20):
    """The ferryman: tall, a white cap, a moustache, a blue galabeya."""
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#CBD5DC"), vest=hx("#4E6470"))
    lay = cv.layer((x - 170 * s, y - 420 * s, x + 170 * s, y + 30 * s))
    hy = y - 250 * s
    lay.rr((x - 62 * s, hy - 118 * s, x + 62 * s, hy - 76 * s), 18 * s, hx("#F2ECDC"))
    lay.rr((x - 20 * s, hy - 52 * s, x + 20 * s, hy - 42 * s), 5 * s, hx("#4A3A2E"))
    lay.wobble(amp=1.0, seed=int(abs(x)) % 863)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=55))


def mate(cv, x, y, s=1.18, expr="happy", flip=False, arm_l=16, arm_r=20, vest=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#D6C8AA"), vest=vest or hx("#8A6A50"))


def sister(cv, x, y, s=1.04, expr="happy", flip=False, arm_l=16, arm_r=20):
    girl(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
         dress=hx("#E7D7C0"))


# ------------------------------------------------------------------- props
def boat(cv, x, y, w=300, sail=None):
    lay = cv.layer((x - w, y - 260, x + w, y + 90))
    lay.poly([(x - w / 2, y - 40), (x + w / 2, y - 40),
              (x + w * 0.34, y + 40), (x - w * 0.34, y + 40)], hx("#B4834E"))
    lay.rr((x - w * 0.40, y - 52, x + w * 0.40, y - 30), 10, hx("#8B6236"))
    lay.capsule((x - 26, y - 40), (x - 26, y - 150), 7, hx("#8B6236"))
    lay.wobble(amp=1.0, seed=127)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=13, alpha=65))


def pole(cv, x, y_top, y_base):
    lay = cv.layer((x - 80, y_top - 40, x + 80, y_base + 30))
    lay.capsule((x, y_top), (x + 26, y_base), 9, hx("#9A7442"))
    lay.wobble(amp=1.0, seed=131)
    cv.paste(lay, shadow=dict(dx=5, dy=10, blur=11, alpha=60))


def bank(cv):
    village(cv, sun_x=850, sun_y=430)
    canal(cv, y=1500, water=True, h=120)


# ------------------------------------------------------------------- act 1
def s01(cv):
    bank(cv)
    omar(cv, 400, 1480, 1.26, expr="happy", arm_l=26, arm_r=30)
    mate(cv, 680, 1490, 1.16, expr="happy", flip=True, arm_l=100, arm_r=94)


def s02(cv):
    bank(cv)
    omar(cv, 380, 1480, 1.24, expr="worried", arm_l=44, arm_r=30)
    mate(cv, 660, 1490, 1.16, expr="grin", flip=True, arm_l=110, arm_r=104)
    mate(cv, 860, 1500, 1.14, expr="grin", flip=True, arm_l=110, arm_r=104, vest=hx("#7C8AA0"))


def s03(cv):
    bank(cv)
    omar(cv, 400, 1480, 1.26, expr="worried", arm_l=44, arm_r=30)
    mate(cv, 720, 1490, 1.16, expr="sad", flip=True, arm_l=26, arm_r=30)


def s04(cv):
    bank(cv)
    omar(cv, 380, 1480, 1.24, expr="sad", arm_l=26, arm_r=30)
    mate(cv, 660, 1490, 1.16, expr="laugh", flip=True, arm_l=100, arm_r=94)
    mate(cv, 860, 1500, 1.14, expr="laugh", flip=True, arm_l=100, arm_r=94, vest=hx("#7C8AA0"))


def s05(cv):
    bank(cv)
    omar(cv, 440, 1480, 1.28, expr="sad", arm_l=26, arm_r=30)


def s06(cv):
    bank(cv)
    omar(cv, 320, 1480, 1.22, expr="sad", arm_l=26, arm_r=30)
    splash(cv, 760, 1560, 1.0)


def s07(cv):
    bank(cv)
    omar(cv, 340, 1480, 1.24, expr="worried", arm_l=26, arm_r=30, crouch=0.28)
    splash(cv, 800, 1570, 0.8)


def s08(cv):
    bank(cv)
    omar(cv, 340, 1480, 1.24, expr="shock", arm_l=100, arm_r=94)
    splash(cv, 820, 1580, 1.2)


# ------------------------------------------------------------------- act 2
def s09(cv):
    bank(cv)
    omar(cv, 380, 1480, 1.26, expr="shock", arm_l=110, arm_r=104)
    splash(cv, 860, 1580, 0.9)


def s10(cv):
    bank(cv)
    boat(cv, 720, 1560, 340)
    rayes(cv, 700, 1440, 1.34, expr="worried", flip=True, arm_l=110, arm_r=104)
    pole(cv, 560, 1300, 1600)
    splash(cv, 880, 1600, 0.6)


def s11(cv):
    bank(cv)
    boat(cv, 760, 1560, 320)
    rayes(cv, 720, 1450, 1.34, expr="sad", flip=True, arm_l=44, arm_r=30)
    mate(cv, 380, 1480, 1.14, expr="sorry", arm_l=26, arm_r=30)


def s12(cv):
    bank(cv)
    rayes(cv, 740, 1480, 1.40, expr="sad", flip=True, arm_l=44, arm_r=30)
    mate(cv, 380, 1480, 1.14, expr="sorry", arm_l=26, arm_r=30)
    mate(cv, 560, 1490, 1.12, expr="sorry", arm_l=26, arm_r=30, vest=hx("#7C8AA0"))


def s13(cv):
    bank(cv)
    rayes(cv, 740, 1480, 1.40, expr="worried", flip=True, arm_l=44, arm_r=30)
    omar(cv, 400, 1480, 1.24, expr="sad", arm_l=26, arm_r=30)


def s14(cv):
    bank(cv)
    rayes(cv, 720, 1480, 1.40, expr="worried", flip=True, arm_l=110, arm_r=104)
    omar(cv, 400, 1480, 1.24, expr="sorry", arm_l=44, arm_r=30)


def s15(cv):
    bank(cv)
    rayes(cv, 720, 1480, 1.40, expr="sad", flip=True, arm_l=44, arm_r=30)
    omar(cv, 400, 1480, 1.24, expr="sorry", arm_l=44, arm_r=30)


def s16(cv):
    bank(cv)
    rayes(cv, 720, 1480, 1.40, expr="happy", flip=True, arm_l=110, arm_r=104)
    omar(cv, 400, 1480, 1.24, expr="sorry", arm_l=26, arm_r=30)


def s17(cv):
    bank(cv)
    rayes(cv, 720, 1480, 1.40, expr="happy", flip=True, arm_l=44, arm_r=30)
    omar(cv, 400, 1480, 1.24, expr="sad", arm_l=44, arm_r=30)


def s18(cv):
    bank(cv)
    rayes(cv, 700, 1480, 1.40, expr="grin", flip=True, arm_l=110, arm_r=104)
    omar(cv, 380, 1480, 1.24, expr="happy", arm_l=26, arm_r=30)


# ------------------------------------------------------------------- act 3
def s19(cv):
    village(cv, sun_x=300, sun_y=450)
    omar(cv, 420, 1560, 1.26, expr="happy", arm_l=26, arm_r=30)
    mate(cv, 700, 1570, 1.16, expr="sorry", flip=True, arm_l=44, arm_r=30)
    mate(cv, 880, 1580, 1.14, expr="sorry", flip=True, arm_l=44, arm_r=30, vest=hx("#7C8AA0"))


def s20(cv):
    village(cv, sun_x=300, sun_y=450)
    omar(cv, 420, 1560, 1.26, expr="grin", arm_l=110, arm_r=104)
    mate(cv, 740, 1570, 1.16, expr="happy", flip=True, arm_l=26, arm_r=30)


def s21(cv):
    village(cv, sun_x=300, sun_y=450)
    omar(cv, 380, 1560, 1.26, expr="happy", arm_l=26, arm_r=30)
    mate(cv, 700, 1570, 1.16, expr="happy", flip=True, arm_l=44, arm_r=30)


def s22(cv):
    village(cv, sun_x=860, sun_y=450)
    omar(cv, 360, 1560, 1.24, expr="happy", arm_l=100, arm_r=94)
    mate(cv, 620, 1570, 1.16, expr="happy", flip=True, arm_l=100, arm_r=94)
    mate(cv, 840, 1580, 1.14, expr="happy", flip=True, arm_l=100, arm_r=94, vest=hx("#7C8AA0"))


def s23(cv):
    village(cv, sun_x=860, sun_y=450)
    rayes(cv, 740, 1560, 1.38, expr="grin", flip=True, arm_l=110, arm_r=104)
    omar(cv, 360, 1560, 1.24, expr="happy", arm_l=26, arm_r=30)


def s24(cv):
    village(cv, sun_x=860, sun_y=450)
    rayes(cv, 720, 1560, 1.36, expr="happy", flip=True, arm_l=44, arm_r=30)
    omar(cv, 380, 1560, 1.24, expr="happy", arm_l=110, arm_r=104)


def s25(cv):
    village(cv)
    sister(cv, 720, 1560, 1.02, expr="worried", flip=True, arm_l=44, arm_r=30)
    omar(cv, 420, 1560, 1.26, expr="happy", arm_l=26, arm_r=30)


def s26(cv):
    village(cv)
    sister(cv, 720, 1560, 1.02, expr="sad", flip=True, arm_l=26, arm_r=30)
    omar(cv, 420, 1560, 1.26, expr="sad", arm_l=44, arm_r=30)


def s27(cv):
    village(cv)
    rayes(cv, 720, 1560, 1.38, expr="grin", flip=True, arm_l=110, arm_r=104)
    omar(cv, 380, 1560, 1.26, expr="grin", arm_l=26, arm_r=30)


def title_bg(cv):
    bank(cv)
    rayes(cv, 720, 1470, 1.32, expr="happy", flip=True, arm_l=44, arm_r=30)
    omar(cv, 400, 1480, 1.22, expr="happy", arm_l=26, arm_r=30)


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
    omar(cv, 480, 1830, 1.38, expr="happy", arm_l=44, arm_r=30)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep65/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 65)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
