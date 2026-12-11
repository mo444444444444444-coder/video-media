#!/usr/bin/env python3
"""scenes_ep66.py - «الحَصّالة» (حكايات القَرية ٦٦) — 27 plates.

Act 1 (1-7)   القَرية: القِرشين وَالحَلَوى، ثُمَّ الشِّتا وَالمَطَر    village + rain
Act 2 (8-18)  البَيت: الجَدّة وَالحَصّالة                          K.kitchen + money box
Act 3 (19-27) السُّوق: الشِّنطة، ثُمَّ الشِّتا الجاي                  village + market
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade
from scenes_ep58 import girl
from scenes_ep59 import umm, village, palm, jar

WOOD = hx("#A97B4C")
GOLD = hx("#D9A93E")
GOLD_D = hx("#B98A2A")
RED = hx("#B45C4C")
RAIN = (222, 234, 240)


# ------------------------------------------------------------------ people
def yassin(cv, x, y, s=1.26, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD0B4"), vest=hx("#8A6A50"), crouch=crouch)


def jadda(cv, x, y, s=1.34, expr="happy", flip=False, arm_l=16, arm_r=20):
    hy = y - 250 * s
    lay = cv.layer((x - 180 * s, y - 430 * s, x + 180 * s, y + 30 * s))
    lay.poly([(x - 86 * s, hy - 26 * s), (x + 86 * s, hy - 26 * s),
              (x + 106 * s, y - 150 * s), (x - 106 * s, y - 150 * s)], hx("#E8E1CE"))
    lay.rr((x - 82 * s, hy - 124 * s, x + 82 * s, hy + 22 * s), 44 * s, hx("#F2ECDC"))
    lay.rr((x - 82 * s, hy - 124 * s, x + 82 * s, hy - 98 * s), 20 * s, hx("#DCD3BE"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 937)
    cv.paste(lay, shadow=dict(dx=6, dy=11, blur=13, alpha=65))
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DED3B6"), vest=hx("#9A8668"), hair=hx("#E4DECD"))


def sister(cv, x, y, s=1.06, expr="happy", flip=False, arm_l=16, arm_r=20):
    girl(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
         dress=hx("#E7D7C0"))


# ------------------------------------------------------------------- props
def coin(cv, x, y, r=16):
    lay = cv.layer((x - r * 2, y - r * 2, x + r * 2, y + r * 2))
    lay.ell((x - r, y - r, x + r, y + r), GOLD_D)
    lay.ell((x - r * 0.72, y - r * 0.72, x + r * 0.72, y + r * 0.72), GOLD)
    lay.wobble(amp=0.8, seed=int(abs(x)) % 811)
    cv.paste(lay, shadow=dict(dx=3, dy=6, blur=8, alpha=55))


def coins(cv, x, y, n=7, spread=90):
    for i in range(n):
        coin(cv, x - spread / 2 + (i % 4) * (spread / 3), y - (i // 4) * 26, 15)


def hassala(cv, x, y_base, w=170, h=190, open_=False):
    """A clay money box with a coin slot."""
    lay = cv.layer((x - w, y_base - h * 1.6, x + w, y_base + 20))
    lay.ell((x - w / 2, y_base - h, x + w / 2, y_base), RED)
    lay.rr((x - w * 0.34, y_base - h * 1.34, x + w * 0.34, y_base - h * 0.92), 18, RED)
    lay.rr((x - w * 0.30, y_base - h * 1.30, x + w * 0.30, y_base - h * 1.16),
           6, hx("#7C3A30") if not open_ else hx("#3A2A22"))
    lay.rr((x - w * 0.40, y_base - h * 0.62, x + w * 0.40, y_base - h * 0.48), 6, shade(RED, 0.86))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 797)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=13, alpha=70))


def sweets(cv, x, y_base, w=280):
    """A tray of little sweets on the market stall."""
    lay = cv.layer((x - w, y_base - 160, x + w, y_base + 20))
    lay.rr((x - w / 2, y_base - 34, x + w / 2, y_base), 12, hx("#C1935F"))
    for i in range(6):
        cx = x - w * 0.36 + i * (w * 0.145)
        lay.ell((cx - 24, y_base - 68, cx + 24, y_base - 30), [hx("#E2A03F"), hx("#D9714F"),
                                                               hx("#E6C05A")][i % 3])
    lay.wobble(amp=1.0, seed=139)
    cv.paste(lay, shadow=dict(dx=6, dy=11, blur=12, alpha=65))


def schoolbag(cv, x, y_base, w=190, h=210):
    lay = cv.layer((x - w, y_base - h * 1.6, x + w, y_base + 20))
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base), 26, hx("#5F7C9A"))
    lay.rr((x - w * 0.42, y_base - h * 1.16, x + w * 0.42, y_base - h * 0.90), 16, hx("#4E6A86"))
    lay.rr((x - w * 0.30, y_base - h * 0.66, x + w * 0.30, y_base - h * 0.40), 10, hx("#C9A24E"))
    lay.wobble(amp=1.0, seed=149)
    cv.paste(lay, shadow=dict(dx=7, dy=13, blur=14, alpha=75))


def rain(cv, n=90, seed=7):
    """Grey weather and falling rain over whatever is already drawn."""
    import random
    rnd = random.Random(seed)
    lay = cv.layer((0, 0, 1080, 1920))
    lay.d.rectangle(lay._b((0, 0, 1080, 1920)), fill=(120, 140, 160, 46))
    for _ in range(n):
        x0 = rnd.uniform(-40, 1100)
        y0 = rnd.uniform(0, 1900)
        ln = rnd.uniform(46, 96)
        lay.capsule((x0, y0), (x0 - ln * 0.32, y0 + ln), 3, RAIN + (110,))
    cv.paste(lay)


def kitchen(cv):
    K.kitchen(cv, jar_present=True, jars=2, table_shift=30)


def market(cv):
    E4.market(cv)


# ------------------------------------------------------------------- act 1
def s01(cv):
    village(cv)
    yassin(cv, 460, 1560, 1.26, expr="happy", arm_l=100, arm_r=94)
    coin(cv, 660, 1300, 18)
    coin(cv, 720, 1340, 16)


def s02(cv):
    village(cv, sun_x=860, sun_y=450)
    yassin(cv, 420, 1560, 1.26, expr="grin", arm_l=110, arm_r=104)
    sweets(cv, 740, 1600, 260)


def s03(cv):
    village(cv, sun_x=860, sun_y=450)
    sister(cv, 720, 1560, 1.04, expr="worried", flip=True, arm_l=44, arm_r=30)
    yassin(cv, 400, 1560, 1.24, expr="happy", arm_l=26, arm_r=30)
    sweets(cv, 900, 1610, 210)


def s04(cv):
    village(cv, sun_x=860, sun_y=450)
    sister(cv, 720, 1560, 1.04, expr="sad", flip=True, arm_l=26, arm_r=30)
    yassin(cv, 400, 1560, 1.24, expr="grin", arm_l=110, arm_r=104)


def s05(cv):
    village(cv, sun_x=300, sun_y=430)
    rain(cv, 110, seed=11)


def s06(cv):
    village(cv, sun_x=300, sun_y=430)
    rain(cv, 90, seed=13)
    yassin(cv, 480, 1560, 1.22, expr="sad", arm_l=44, arm_r=30)


def s07(cv):
    kitchen(cv)
    rain(cv, 40, seed=17)
    yassin(cv, 560, 1560, 1.24, expr="sad", arm_l=26, arm_r=30, crouch=0.24)


# ------------------------------------------------------------------- act 2
def s08(cv):
    kitchen(cv)
    jadda(cv, 700, 1560, 1.32, expr="happy", flip=True, arm_l=44, arm_r=30)
    yassin(cv, 380, 1560, 1.22, expr="sad", arm_l=26, arm_r=30)


def s09(cv):
    kitchen(cv)
    jadda(cv, 700, 1560, 1.32, expr="happy", flip=True, arm_l=110, arm_r=104)
    hassala(cv, 420, 1600, 160, 180)
    yassin(cv, 300, 1580, 1.12, expr="worried", arm_l=26, arm_r=30)


def s10(cv):
    kitchen(cv)
    jadda(cv, 720, 1560, 1.30, expr="grin", flip=True, arm_l=110, arm_r=104)
    hassala(cv, 440, 1600, 160, 180, open_=True)
    coins(cv, 700, 1560, 6, 110)


def s11(cv):
    kitchen(cv)
    jadda(cv, 720, 1560, 1.30, expr="happy", flip=True, arm_l=44, arm_r=30)
    yassin(cv, 380, 1560, 1.22, expr="shock", arm_l=26, arm_r=30)
    coins(cv, 700, 1600, 5, 100)


def s12(cv):
    kitchen(cv)
    jadda(cv, 700, 1560, 1.32, expr="sad", flip=True, arm_l=44, arm_r=30)
    yassin(cv, 380, 1560, 1.22, expr="sorry", arm_l=26, arm_r=30)
    coins(cv, 700, 1610, 5, 100)


def s13(cv):
    kitchen(cv)
    jadda(cv, 700, 1560, 1.32, expr="happy", flip=True, arm_l=44, arm_r=30)
    yassin(cv, 380, 1560, 1.22, expr="worried", arm_l=110, arm_r=104)


def s14(cv):
    kitchen(cv)
    jadda(cv, 720, 1560, 1.30, expr="happy", flip=True, arm_l=110, arm_r=104)
    hassala(cv, 420, 1600, 130, 150)
    yassin(cv, 300, 1580, 1.12, expr="happy", arm_l=26, arm_r=30)


def s15(cv):
    kitchen(cv)
    hassala(cv, 560, 1600, 150, 170)
    yassin(cv, 380, 1560, 1.22, expr="happy", arm_l=100, arm_r=94)
    coin(cv, 660, 1330, 16)


def s16(cv):
    kitchen(cv)
    hassala(cv, 560, 1600, 160, 180)
    yassin(cv, 380, 1560, 1.22, expr="grin", arm_l=110, arm_r=104)


def s17(cv):
    kitchen(cv)
    hassala(cv, 560, 1600, 190, 210)
    yassin(cv, 340, 1560, 1.20, expr="shock", arm_l=26, arm_r=30)


def s18(cv):
    kitchen(cv)
    hassala(cv, 560, 1600, 180, 200, open_=True)
    coins(cv, 800, 1600, 6, 110)
    yassin(cv, 340, 1560, 1.20, expr="grin", arm_l=110, arm_r=104)


# ------------------------------------------------------------------- act 3
def s19(cv):
    kitchen(cv)
    schoolbag(cv, 700, 1600, 180, 200)
    yassin(cv, 380, 1560, 1.24, expr="happy", arm_l=110, arm_r=104)


def s20(cv):
    market(cv)
    schoolbag(cv, 700, 1600, 170, 190)
    yassin(cv, 400, 1560, 1.22, expr="grin", arm_l=100, arm_r=94)


def s21(cv):
    village(cv)
    sister(cv, 720, 1560, 1.04, expr="shock", flip=True, arm_l=26, arm_r=30)
    yassin(cv, 420, 1560, 1.24, expr="happy", arm_l=44, arm_r=30)
    schoolbag(cv, 900, 1610, 150, 170)


def s22(cv):
    village(cv)
    sister(cv, 720, 1560, 1.04, expr="worried", flip=True, arm_l=44, arm_r=30)
    yassin(cv, 420, 1560, 1.24, expr="grin", arm_l=110, arm_r=104)


def s23(cv):
    village(cv)
    sister(cv, 700, 1560, 1.04, expr="grin", flip=True, arm_l=110, arm_r=104)
    yassin(cv, 400, 1560, 1.24, expr="happy", arm_l=44, arm_r=30)


def s24(cv):
    village(cv, sun_x=300, sun_y=430)
    rain(cv, 60, seed=19)
    jadda(cv, 720, 1560, 1.30, expr="happy", flip=True, arm_l=44, arm_r=30)
    yassin(cv, 380, 1560, 1.22, expr="happy", arm_l=26, arm_r=30)


def s25(cv):
    kitchen(cv)
    umm(cv, 700, 1560, 1.38, expr="worried", flip=True, arm_l=44, arm_r=30)
    yassin(cv, 380, 1560, 1.22, expr="happy", arm_l=26, arm_r=30)


def s26(cv):
    kitchen(cv)
    umm(cv, 700, 1560, 1.38, expr="happy", flip=True, arm_l=44, arm_r=30)
    yassin(cv, 380, 1560, 1.22, expr="grin", arm_l=110, arm_r=104)


def s27(cv):
    kitchen(cv)
    jadda(cv, 720, 1560, 1.32, expr="grin", flip=True, arm_l=110, arm_r=104)
    yassin(cv, 380, 1560, 1.24, expr="happy", arm_l=26, arm_r=30)


def title_bg(cv):
    village(cv, sun_x=850, sun_y=430)
    jadda(cv, 700, 1560, 1.28, expr="happy", flip=True, arm_l=44, arm_r=30)
    yassin(cv, 420, 1560, 1.22, expr="happy", arm_l=26, arm_r=30)
    hassala(cv, 900, 1600, 140, 160)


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
    yassin(cv, 440, 1830, 1.38, expr="happy", arm_l=44, arm_r=30)
    hassala(cv, 760, 1850, 150, 170)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep66/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 66)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
