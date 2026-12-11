#!/usr/bin/env python3
"""scenes_ep64.py - «مَيّة وَصابون» (حكايات القَرية ٦٤) — 27 plates.

Act 1 (1-6)   الحوش بِالنهار، ثُمَّ اللَّيل: المَغص                   village + kitchen(night)
Act 2 (7-18)  اللَّيل: الجَدّة، الصَّابونة، المَيّة السَّودا           kitchen(night) + basin
Act 3 (19-27) بُكرة: الحَنَفِيّة، إيدين نَضيفين                       village + basin
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
from paperart import hx, shade
from scenes_ep58 import girl
from scenes_ep59 import umm, jar, palm, village, well

WOOD = hx("#A97B4C")
TIN = hx("#9AA6A8")
TIN_D = hx("#7C888A")
WATER = hx("#8FBECB")
DIRTY = hx("#8A7B62")


# ------------------------------------------------------------------ people
def anas(cv, x, y, s=1.28, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0, dirty=False):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD0B4"), vest=hx("#7C8AA0"), crouch=crouch)
    if dirty:
        lay = cv.layer((x - 140 * s, y - 240 * s, x + 140 * s, y + 20 * s))
        for sd in (-1, 1):
            lay.ell((x + sd * 78 * s - 16 * s, y - 150 * s, x + sd * 78 * s + 16 * s, y - 118 * s), DIRTY)
        lay.wobble(amp=1.0, seed=int(abs(x)) % 883)
        cv.paste(lay)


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


def mate(cv, x, y, s=1.18, expr="happy", flip=False, arm_l=16, arm_r=20, vest=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#D6C8AA"), vest=vest or hx("#8A6A50"))


# ------------------------------------------------------------------- props
def basin(cv, x, y_base, w=320, h=170, dirty=False, soap=False):
    """A stone basin with a tap and a bowl of water."""
    lay = cv.layer((x - w, y_base - h * 2.4, x + w, y_base + 20))
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base), 20, hx("#B7AC98"))
    lay.rr((x - w / 2 + 16, y_base - h - 8, x + w / 2 - 16, y_base - h + 26), 16, hx("#C7BCA6"))
    lay.ell((x - w / 2 + 30, y_base - h - 6, x + w / 2 - 30, y_base - h + 34),
            DIRTY if dirty else WATER)
    # tap
    lay.rr((x - 12, y_base - h - 96, x + 12, y_base - h - 30), 8, TIN)
    lay.capsule((x, y_base - h - 96), (x + 54, y_base - h - 96), 9, TIN_D)
    lay.rr((x + 42, y_base - h - 100, x + 62, y_base - h - 74), 6, TIN)
    lay.wobble(amp=1.0, seed=int(abs(x)) % 877)
    cv.paste(lay, shadow=dict(dx=7, dy=13, blur=14, alpha=80))
    if soap:
        lay2 = cv.layer((x - w, y_base - 60, x + w, y_base + 30))
        lay2.rr((x + w * 0.30, y_base - 34, x + w * 0.52, y_base - 6), 8, hx("#EFE7D2"))
        lay2.wobble(amp=1.0, seed=113)
        cv.paste(lay2, shadow=dict(dx=5, dy=9, blur=10, alpha=55))


def bed(cv, x, y_base, w=460, h=200):
    P.bed(cv, x, y_base, w, h, WOOD, hx("#8FA98F"))


def ball(cv, x, y, r=44):
    P.ball(cv, x, y, r, hx("#C8564B"))


def night_room(cv):
    K.kitchen(cv, night=True, jar_present=True, jars=2, table_shift=30)


# ------------------------------------------------------------------- act 1
def s01(cv):
    village(cv)
    anas(cv, 480, 1560, 1.28, expr="happy", arm_l=100, arm_r=94, dirty=True)
    ball(cv, 760, 1200, 42)


def s02(cv):
    village(cv, sun_x=860, sun_y=450)
    anas(cv, 480, 1560, 1.28, expr="happy", arm_l=110, arm_r=104, dirty=True)


def s03(cv):
    village(cv)
    umm(cv, 700, 1560, 1.40, expr="worried", flip=True, arm_l=44, arm_r=30)
    anas(cv, 360, 1560, 1.26, expr="happy", arm_l=26, arm_r=30, dirty=True)


def s04(cv):
    village(cv)
    umm(cv, 700, 1560, 1.40, expr="sad", flip=True, arm_l=44, arm_r=30)
    anas(cv, 360, 1560, 1.26, expr="grin", arm_l=110, arm_r=104, dirty=True)


def s05(cv):
    night_room(cv)
    bed(cv, 520, 1520, 440, 190)
    anas(cv, 480, 1420, 1.18, expr="worried", arm_l=44, arm_r=30, crouch=0.40)


def s06(cv):
    night_room(cv)
    anas(cv, 480, 1560, 1.24, expr="sad", arm_l=44, arm_r=30, crouch=0.10)


# ------------------------------------------------------------------- act 2
def s07(cv):
    night_room(cv)
    umm(cv, 380, 1560, 1.36, expr="worried", arm_l=44, arm_r=30)
    anas(cv, 740, 1560, 1.22, expr="sad", flip=True, arm_l=44, arm_r=30, crouch=0.12)


def s08(cv):
    night_room(cv)
    umm(cv, 380, 1560, 1.36, expr="sad", arm_l=44, arm_r=30)
    anas(cv, 740, 1560, 1.22, expr="sad", flip=True, arm_l=44, arm_r=30, crouch=0.16)


def s09(cv):
    night_room(cv)
    jadda(cv, 740, 1560, 1.32, expr="worried", flip=True, arm_l=44, arm_r=30)
    anas(cv, 360, 1560, 1.22, expr="sad", arm_l=44, arm_r=30, crouch=0.14)


def s10(cv):
    night_room(cv)
    jadda(cv, 740, 1560, 1.32, expr="worried", flip=True, arm_l=26, arm_r=30)
    anas(cv, 360, 1560, 1.22, expr="sorry", arm_l=26, arm_r=30)


def s11(cv):
    night_room(cv)
    jadda(cv, 720, 1560, 1.32, expr="sad", flip=True, arm_l=44, arm_r=30)
    anas(cv, 360, 1560, 1.22, expr="sorry", arm_l=26, arm_r=30, crouch=0.10)


def s12(cv):
    night_room(cv)
    jadda(cv, 720, 1560, 1.32, expr="sad", flip=True, arm_l=26, arm_r=30)
    anas(cv, 380, 1560, 1.22, expr="sorry", arm_l=26, arm_r=30)
    lay = None


def s13(cv):
    night_room(cv)
    jadda(cv, 400, 1560, 1.32, expr="happy", arm_l=110, arm_r=104)
    anas(cv, 760, 1560, 1.22, expr="worried", flip=True, arm_l=26, arm_r=30)


def s14(cv):
    night_room(cv)
    basin(cv, 620, 1560, 300, 160, dirty=True, soap=True)
    jadda(cv, 300, 1560, 1.30, expr="happy", arm_l=44, arm_r=30)
    anas(cv, 900, 1560, 1.16, expr="worried", flip=True, arm_l=44, arm_r=30)


def s15(cv):
    night_room(cv)
    basin(cv, 620, 1560, 310, 165, dirty=True, soap=True)
    anas(cv, 380, 1560, 1.22, expr="shock", arm_l=44, arm_r=30)


def s16(cv):
    night_room(cv)
    basin(cv, 620, 1560, 310, 165, dirty=True, soap=True)
    anas(cv, 360, 1560, 1.22, expr="shock", arm_l=110, arm_r=104)


def s17(cv):
    night_room(cv)
    basin(cv, 620, 1560, 310, 165, dirty=True, soap=True)
    jadda(cv, 300, 1560, 1.30, expr="happy", arm_l=44, arm_r=30)


def s18(cv):
    night_room(cv)
    basin(cv, 640, 1560, 310, 165, dirty=False, soap=True)
    anas(cv, 380, 1560, 1.22, expr="happy", arm_l=110, arm_r=104)


# ------------------------------------------------------------------- act 3
def s19(cv):
    village(cv, sun_x=300, sun_y=450)
    anas(cv, 480, 1560, 1.26, expr="happy", arm_l=100, arm_r=94)
    ball(cv, 760, 1240, 40)


def s20(cv):
    village(cv, sun_x=300, sun_y=450)
    basin(cv, 700, 1560, 280, 150, dirty=False, soap=True)
    anas(cv, 380, 1560, 1.24, expr="happy", arm_l=44, arm_r=30)


def s21(cv):
    village(cv, sun_x=300, sun_y=450)
    basin(cv, 720, 1560, 280, 150, dirty=False, soap=True)
    anas(cv, 400, 1560, 1.24, expr="grin", arm_l=110, arm_r=104)


def s22(cv):
    village(cv)
    umm(cv, 720, 1560, 1.40, expr="grin", flip=True, arm_l=110, arm_r=104)
    anas(cv, 380, 1560, 1.24, expr="happy", arm_l=44, arm_r=30)


def s23(cv):
    night_room(cv)
    bed(cv, 520, 1520, 440, 190)
    anas(cv, 480, 1420, 1.18, expr="happy", arm_l=26, arm_r=30, crouch=0.40)


def s24(cv):
    village(cv, sun_x=860, sun_y=450)
    basin(cv, 820, 1580, 240, 130, dirty=False, soap=True)
    anas(cv, 460, 1560, 1.24, expr="happy", arm_l=44, arm_r=30)
    mate(cv, 660, 1570, 1.16, expr="happy", flip=True, arm_l=26, arm_r=30)


def s25(cv):
    village(cv, sun_x=860, sun_y=450)
    anas(cv, 460, 1560, 1.24, expr="happy", arm_l=44, arm_r=30)
    mate(cv, 700, 1570, 1.16, expr="shock", flip=True, arm_l=26, arm_r=30)
    mate(cv, 880, 1580, 1.14, expr="shock", flip=True, arm_l=26, arm_r=30, vest=hx("#7C8AA0"))


def s26(cv):
    village(cv, sun_x=860, sun_y=450)
    anas(cv, 480, 1560, 1.26, expr="grin", arm_l=44, arm_r=30)
    mate(cv, 760, 1570, 1.16, expr="happy", flip=True, arm_l=44, arm_r=30)


def s27(cv):
    village(cv)
    jadda(cv, 720, 1560, 1.34, expr="grin", flip=True, arm_l=110, arm_r=104)
    anas(cv, 380, 1560, 1.24, expr="happy", arm_l=26, arm_r=30)


def title_bg(cv):
    village(cv, sun_x=850, sun_y=430)
    jadda(cv, 700, 1560, 1.30, expr="happy", flip=True, arm_l=44, arm_r=30)
    anas(cv, 420, 1560, 1.24, expr="happy", arm_l=26, arm_r=30)
    basin(cv, 920, 1600, 210, 120, dirty=False, soap=True)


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
    anas(cv, 460, 1830, 1.38, expr="happy", arm_l=110, arm_r=104)
    basin(cv, 780, 1850, 210, 120, dirty=False, soap=True)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep64/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 64)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
