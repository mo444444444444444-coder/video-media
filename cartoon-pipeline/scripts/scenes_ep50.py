#!/usr/bin/env python3
"""scenes_ep50.py - «القَنطَرَةُ اللي بَنُوها» (حكايات القرية ٥٠) — 27 plates.

Act 1 (1-9)   القَناة والخَشَبَة القديمة: السَّيل كَسَرها     canal_field()
Act 2 (10-18) نُص القَناة، والخَشَب اللي مِش طَويل            canal_market()
Act 3 (19-27) العُبور، وبَعدها المَغرب عَلى القَنطَرَة         canal_field(night) + village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
import scenes_ep47 as E47
import scenes_ep49 as E49
from paperart import hx, shade

WOOD = hx("#A97B4C")
WOOD_D = hx("#8A5F38")
WOOD_L = hx("#C19565")
WATER = hx("#5E9AA0")

DRESS_S = hx("#E2C9A6")
DRESS_M = hx("#C9D3DC")


# ------------------------------------------------------------------ helpers
def plank(cv, x, y, w=300, h=36, colour=WOOD, seedn=5, grain=True):
    lay = cv.layer((x - w / 2 - 20, y - h * 2, x + w / 2 + 20, y + h * 2))
    lay.rr((x - w / 2, y - h / 2, x + w / 2, y + h / 2), h * 0.34, colour)
    lay.rr((x - w / 2, y + h * 0.10, x + w / 2, y + h / 2), h * 0.3, shade(colour, 0.9))
    if grain:
        for i in range(3):
            gx = x - w * 0.32 + i * w * 0.28
            lay.capsule((gx, y - h * 0.16), (gx + w * 0.16, y - h * 0.16), 2.2, shade(colour, 0.82))
    lay.wobble(amp=0.9, seed=seedn)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=10, alpha=60))


def saad(cv, x, y, s=1.4, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=DRESS_S, vest=hx("#8A6A50"), crouch=crouch)


def majed(cv, x, y, s=1.4, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=DRESS_M, vest=hx("#5E6E52"), crouch=crouch)


def villager(cv, x, y, s=1.36, expr="happy", flip=False, arm_l=16, arm_r=20, dress=None, vest=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=dress or hx("#DCD0B4"), vest=vest or hx("#7C6A52"))


def canal_field(cv, sun_x=850, sun_y=430, night=False):
    D.field(cv, night=night, sun_x=sun_x, sun_y=sun_y)
    E47.canal(cv, 1378, water=True, h=150)


def canal_market(cv, sun_x=840, sun_y=440):
    E4.market(cv, "day", sun_x=sun_x, sun_y=sun_y)
    E47.canal(cv, 1378, water=True, h=150)


def bridge(cv, y=1470, gap=False, wide=False):
    """The old crossing: planks laid over the canal, a gap in the middle."""
    if wide:
        plank(cv, 220, y, 400, 34, WOOD_D, 11)
        plank(cv, 860, y, 400, 34, WOOD_D, 13)
    else:
        plank(cv, 240, y, 420, 34, WOOD_D, 11)
        plank(cv, 840, y, 420, 34, WOOD_D, 13)
    if not gap:
        plank(cv, 540, y, 190, 34, WOOD, 15)


def broken_plank(cv, x, y, flip=False):
    f = -1 if flip else 1
    lay = cv.layer((x - 260, y - 120, x + 260, y + 140))
    lay.poly([(x - 150, y - 16), (x + 10, y - 24), (x + 14, y + 18), (x - 146, y + 20)], WOOD)
    lay.poly([(x + 24, y - 12), (x + 150, y - 34), (x + 156, y + 8), (x + 30, y + 22)], WOOD_D)
    lay.wobble(amp=1.3, seed=19)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=12, alpha=70))


def wood_pile(cv, x, y, n=4):
    for i in range(n):
        plank(cv, x + (i % 2) * 40 - 20, y - i * 34, 300, 30, WOOD if i % 2 else WOOD_L, 30 + i)


def gap_marks(cv, x, y, w=150):
    for i, dx in enumerate((-w, w)):
        lay = cv.layer((x + dx - 40, y - 90, x + dx + 40, y + 60))
        lay.capsule((x + dx, y - 40), (x + dx, y + 30), 4, hx("#C9A870"))
        lay.wobble(amp=1.4, seed=60 + i)
        cv.paste(lay)


# ------------------------------------------------------------------- act 1
def s01(cv):
    canal_field(cv)
    saad(cv, 300, 1386, 1.36, expr="happy", arm_l=26, arm_r=30)
    majed(cv, 780, 1386, 1.34, expr="happy", flip=True, arm_l=26, arm_r=30)


def s02(cv):
    canal_field(cv)
    bridge(cv, 1400)
    villager(cv, 300, 1386, 1.32, expr="happy", arm_l=26, arm_r=30)
    villager(cv, 760, 1386, 1.30, expr="happy", flip=True, arm_l=26, arm_r=30,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))


def s03(cv):
    canal_field(cv, sun_x=300, sun_y=470)
    broken_plank(cv, 620, 1408)
    E47.splash(cv, 540, 1390, 1.0)
    villager(cv, 280, 1386, 1.32, expr="scared", arm_l=112, arm_r=106)
    villager(cv, 820, 1386, 1.30, expr="scared", flip=True, arm_l=110, arm_r=104,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))


def s04(cv):
    canal_field(cv, sun_x=320, sun_y=480)
    wood_pile(cv, 480, 1388, 3)
    E49.grandpa(cv, 800, 1388, 1.40, expr="happy", flip=True, arm_l=110, arm_r=104)


def s05(cv):
    canal_field(cv, sun_x=840, sun_y=430)
    wood_pile(cv, 500, 1424, 3)
    saad(cv, 260, 1386, 1.34, expr="grin", arm_l=108, arm_r=102)
    majed(cv, 840, 1386, 1.32, expr="grin", flip=True, arm_l=106, arm_r=100)


def s06(cv):
    canal_field(cv)
    wood_pile(cv, 300, 1424, 3)
    saad(cv, 280, 1386, 1.34, expr="grin", arm_l=44, arm_r=30)
    majed(cv, 820, 1386, 1.32, expr="happy", flip=True, arm_l=44, arm_r=30)


def s07(cv):
    canal_field(cv)
    wood_pile(cv, 280, 1424, 3)
    saad(cv, 300, 1386, 1.34, expr="happy", arm_l=26, arm_r=30)
    majed(cv, 800, 1386, 1.32, expr="happy", flip=True, arm_l=26, arm_r=30)


def s08(cv):
    canal_field(cv, sun_x=860, sun_y=440)
    plank(cv, 300, 1400, 420, 34, WOOD, 21)
    plank(cv, 330, 1400, 420, 30, WOOD_L, 23)
    saad(cv, 300, 1380, 1.30, expr="happy", arm_l=100, arm_r=94, crouch=0.26)


def s09(cv):
    canal_market(cv)
    plank(cv, 820, 1400, 420, 34, WOOD, 25)
    plank(cv, 850, 1400, 420, 30, WOOD_L, 27)
    majed(cv, 820, 1386, 1.30, expr="happy", flip=True, arm_l=100, arm_r=94, crouch=0.26)


# ------------------------------------------------------------------- act 2
def s10(cv):
    canal_field(cv, sun_x=850, sun_y=440)
    plank(cv, 260, 1400, 420, 34, WOOD, 21)
    plank(cv, 820, 1400, 420, 34, WOOD_L, 27)
    gap_marks(cv, 540, 1390, 140)
    saad(cv, 220, 1386, 1.28, expr="worried", arm_l=26, arm_r=30)
    majed(cv, 860, 1386, 1.26, expr="worried", flip=True, arm_l=26, arm_r=30)


def s11(cv):
    canal_field(cv, sun_x=860, sun_y=450)
    plank(cv, 300, 1400, 400, 34, WOOD, 21)
    gap_marks(cv, 620, 1400, 120)
    saad(cv, 300, 1386, 1.32, expr="sad", arm_l=100, arm_r=94)


def s12(cv):
    canal_market(cv, sun_x=860, sun_y=450)
    plank(cv, 800, 1400, 400, 34, WOOD_L, 27)
    gap_marks(cv, 560, 1400, 120)
    majed(cv, 800, 1386, 1.30, expr="sad", flip=True, arm_l=100, arm_r=94)


def s13(cv):
    canal_field(cv, sun_x=300, sun_y=470)
    saad(cv, 380, 1386, 1.30, expr="sad", arm_l=26, arm_r=30, crouch=0.30)
    majed(cv, 700, 1386, 1.28, expr="sad", flip=True, arm_l=26, arm_r=30, crouch=0.30)


def s14(cv):
    canal_field(cv, sun_x=310, sun_y=480)
    saad(cv, 340, 1386, 1.32, expr="worried", arm_l=110, arm_r=104)
    majed(cv, 740, 1386, 1.30, expr="worried", flip=True, arm_l=26, arm_r=30)


def s15(cv):
    canal_market(cv, sun_x=840, sun_y=450)
    majed(cv, 600, 1386, 1.34, expr="worried", flip=True, arm_l=110, arm_r=104)


def s16(cv):
    canal_field(cv, sun_x=840, sun_y=440)
    saad(cv, 300, 1386, 1.34, expr="grin", arm_l=110, arm_r=104)
    majed(cv, 820, 1386, 1.32, expr="grin", flip=True, arm_l=108, arm_r=102)


def s17(cv):
    canal_field(cv, sun_x=850, sun_y=440)
    plank(cv, 300, 1400, 420, 34, WOOD, 21)
    plank(cv, 800, 1400, 420, 34, WOOD_L, 27)
    saad(cv, 330, 1386, 1.24, expr="happy", arm_l=44, arm_r=30, crouch=0.18)
    majed(cv, 790, 1386, 1.22, expr="happy", flip=True, arm_l=44, arm_r=30, crouch=0.18)


def s18(cv):
    canal_field(cv, sun_x=860, sun_y=450)
    bridge(cv, 1390, gap=False, wide=True)
    villager(cv, 280, 1386, 1.30, expr="grin", arm_l=110, arm_r=104)
    villager(cv, 820, 1386, 1.28, expr="grin", flip=True, arm_l=108, arm_r=102,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))


# ------------------------------------------------------------------- act 3
def s19(cv):
    canal_field(cv, sun_x=870, sun_y=450)
    bridge(cv, 1390, gap=False, wide=True)
    saad(cv, 380, 1386, 1.32, expr="grin", arm_l=44, arm_r=30)
    majed(cv, 700, 1386, 1.30, expr="grin", flip=True, arm_l=104, arm_r=98)


def s20(cv):
    canal_field(cv, sun_x=870, sun_y=460)
    bridge(cv, 1390, gap=False, wide=True)
    saad(cv, 300, 1386, 1.32, expr="grin", arm_l=110, arm_r=104)
    majed(cv, 820, 1386, 1.30, expr="grin", flip=True, arm_l=108, arm_r=102)


def s21(cv):
    canal_field(cv, sun_x=880, sun_y=460)
    bridge(cv, 1390, gap=False, wide=True)
    villager(cv, 220, 1388, 1.24, expr="grin", arm_l=110, arm_r=104)
    villager(cv, 430, 1390, 1.10, expr="laugh", arm_l=100, arm_r=94, dress=hx("#E2C9A6"))
    villager(cv, 650, 1390, 1.08, expr="laugh", arm_l=100, arm_r=94, dress=hx("#D9C3A8"))
    villager(cv, 880, 1388, 1.22, expr="grin", flip=True, arm_l=108, arm_r=102,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))


def s22(cv):
    canal_field(cv, sun_x=880, sun_y=470)
    bridge(cv, 1390, gap=False, wide=True)
    E49.grandpa(cv, 400, 1386, 1.46, expr="happy", arm_l=110, arm_r=104)
    saad(cv, 720, 1386, 1.26, expr="grin", flip=True, arm_l=26, arm_r=30)
    majed(cv, 900, 1388, 1.22, expr="grin", flip=True, arm_l=26, arm_r=30)


def s23(cv):
    canal_field(cv, sun_x=300, sun_y=560)
    bridge(cv, 1390, gap=False, wide=True)
    saad(cv, 400, 1386, 1.30, expr="happy", arm_l=26, arm_r=30, crouch=0.34)
    majed(cv, 700, 1386, 1.28, expr="happy", flip=True, arm_l=26, arm_r=30, crouch=0.34)


def s24(cv):
    canal_field(cv, sun_x=290, sun_y=570)
    bridge(cv, 1390, gap=False, wide=True)
    majed(cv, 620, 1386, 1.32, expr="sad", flip=True, arm_l=104, arm_r=98)


def s25(cv):
    canal_field(cv, sun_x=300, sun_y=580)
    bridge(cv, 1390, gap=False, wide=True)
    saad(cv, 420, 1386, 1.32, expr="sad", arm_l=104, arm_r=98)
    majed(cv, 740, 1386, 1.30, expr="worried", flip=True, arm_l=26, arm_r=30)


def s26(cv):
    canal_field(cv, sun_x=310, sun_y=580)
    bridge(cv, 1390, gap=False, wide=True)
    saad(cv, 400, 1386, 1.32, expr="grin", arm_l=110, arm_r=104)
    majed(cv, 720, 1386, 1.30, expr="grin", flip=True, arm_l=108, arm_r=102)


def s27(cv):
    canal_field(cv, sun_x=860, sun_y=440)
    bridge(cv, 1390, gap=False, wide=True)
    villager(cv, 260, 1388, 1.24, expr="grin", arm_l=44, arm_r=30)
    saad(cv, 480, 1388, 1.18, expr="happy", arm_l=26, arm_r=30)
    majed(cv, 660, 1388, 1.16, expr="happy", flip=True, arm_l=26, arm_r=30)
    villager(cv, 880, 1388, 1.22, expr="grin", flip=True, arm_l=44, arm_r=30,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))


def title_bg(cv):
    canal_field(cv, sun_x=850, sun_y=430)
    bridge(cv, 1390, gap=False, wide=True)
    saad(cv, 420, 1386, 1.22, expr="grin", arm_l=44, arm_r=30)
    majed(cv, 680, 1386, 1.20, expr="grin", flip=True, arm_l=44, arm_r=30)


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
    plank(cv, 400, 1800, 300, 30, WOOD, 41)
    plank(cv, 690, 1800, 300, 30, WOOD_L, 43)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep50/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 50)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
