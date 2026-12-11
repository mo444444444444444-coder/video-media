#!/usr/bin/env python3
"""scenes_ep47.py - «الحَجَرُ اللي في الجِيب» (حكايات القرية ٤٧) — 27 plates.

Act 1 (1-9)   الكُتّاب، وبعدها البيت: أول حَجَر            D.kuttab + K.kitchen
Act 2 (10-18) السُّوق والحَقل، والجِيب بَيِتقَّل            E4.market + D.field
Act 3 (19-27) الرُّجوع لِكَريم، ورَمي الحِجارَة في القَناة  D.kuttab + D.field
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
import scenes_ep05 as E5
from paperart import hx, shade

STONE = hx("#9A8E80")
STONE_D = hx("#7E736A")


def stone(cv, x, y, r=26, seed=7, shadow=True):
    lay = cv.layer((x - r * 2, y - r * 2, x + r * 2, y + r * 2))
    lay.ell((x - r, y - r * 0.8, x + r, y + r * 0.8), STONE_D)
    lay.ell((x - r * 0.8, y - r * 0.7, x + r * 0.8, y + r * 0.5), STONE)
    lay.ell((x - r * 0.4, y - r * 0.5, x + r * 0.1, y - r * 0.1), shade(STONE, 1.14))
    lay.wobble(amp=1.0, seed=seed)
    if shadow:
        cv.paste(lay, shadow=dict(dx=4, dy=7, blur=9, alpha=60))
    else:
        cv.paste(lay)


def pile(cv, x, y, n=9, spread=170, r=30, seed=3):
    """A heap of grudges: n stones lying together on the ground."""
    for i in range(n):
        row = i // 4
        col = i % 4
        sx = x - spread / 2 + col * (spread / 3.2) + (18 if row % 2 else -14)
        sy = y - row * r * 1.1
        stone(cv, sx, sy, r * (0.85 + 0.1 * ((i + seed) % 3)), seed=seed + i * 7)


def heavy(cv, x, y, s=1.0, n=6):
    """Stones bulging out of a pocket, drawn around the boy's hip."""
    for i in range(n):
        stone(cv, x + (-16 + (i % 3) * 16) * s, y + (-6 - (i // 3) * 18) * s, 11 * s, seed=11 + i * 3)


def villager(cv, x, y, s=1.4, dress=None, vest=None, flip=False, arm_l=16, arm_r=20, expr="happy"):
    F.boy(cv, x, y, s=s, arm_l=arm_l, arm_r=arm_r, expr=expr, flip=flip,
          dress=dress or hx("#DCD2BE"), vest=vest or hx("#7C6A52"))


def karim(cv, x, y, s=1.4, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#C9D3DC"), vest=hx("#5E6E52"))


def canal(cv, y=1560, water=True, h=90):
    lay = cv.layer((-30, y - 40, 1110, y + h + 40))
    lay.poly([(-30, y), (1110, y), (1110, y + h), (-30, y + h)], hx("#C0A574"))
    if water:
        lay.poly([(-30, y + 12), (1110, y + 12), (1110, y + h - 12), (-30, y + h - 12)], hx("#5E9AA0"))
        for i in range(6):
            xx = 60 + i * 180
            lay.capsule((xx, y + 30), (xx + 90, y + 30), 6, hx("#8FBEB4"))
    lay.wobble(amp=1.2, seed=33)
    cv.paste(lay)


def splash(cv, x, y, s=1.0):
    lay = cv.layer((x - 130 * s, y - 100 * s, x + 130 * s, y + 60 * s))
    for (dx, dy, r) in [(-44, -12, 16), (-16, -44, 12), (18, -32, 14), (46, -8, 11), (0, 6, 18)]:
        lay.ell((x + dx * s - r * s, y + dy * s - r * s,
                 x + dx * s + r * s, y + dy * s + r * s), (206, 234, 232))
    cv.paste(lay)


# ------------------------------------------------------------------- act 1
def s01(cv):
    D.kuttab(cv, sun_x=820, sun_y=460)
    F.boy(cv, 380, 1540, s=1.50, expr="sad", arm_l=104, arm_r=98)
    karim(cv, 700, 1540, 1.48, expr="sad", flip=True, arm_l=100, arm_r=94)


def s02(cv):
    D.kuttab(cv, sun_x=830, sun_y=470)
    F.boy(cv, 420, 1540, s=1.54, expr="sad", arm_l=26, arm_r=30)


def s03(cv):
    K.kitchen(cv)
    F.granny(cv, 720, 1520, s=1.60, expr="worried", arm_l=100, arm_r=94, flip=True)
    F.boy(cv, 400, 1540, s=1.50, expr="sad", arm_l=24, arm_r=28)


def s04(cv):
    K.kitchen(cv)
    F.granny(cv, 740, 1520, s=1.60, expr="sad", arm_l=104, arm_r=98, flip=True)
    F.boy(cv, 400, 1540, s=1.52, expr="sad", arm_l=104, arm_r=98)


def s05(cv):
    K.kitchen(cv)
    F.granny(cv, 720, 1520, s=1.58, expr="happy", arm_l=110, arm_r=104, flip=True)
    stone(cv, 500, 1330, 24, seed=5)


def s06(cv):
    K.kitchen(cv)
    stone(cv, 500, 1330, 24, seed=5)
    F.boy(cv, 400, 1540, s=1.52, expr="worried", arm_l=100, arm_r=94)


def s07(cv):
    K.kitchen(cv)
    F.granny(cv, 740, 1520, s=1.60, expr="happy", arm_l=100, arm_r=94, flip=True)
    F.boy(cv, 400, 1540, s=1.50, expr="worried", arm_l=26, arm_r=30)


def s08(cv):
    K.kitchen(cv)
    F.boy(cv, 420, 1540, s=1.52, expr="sad", arm_l=100, arm_r=94)
    heavy(cv, 512, 1330, 1.0, 4)



def s09(cv):
    K.kitchen(cv)
    F.boy(cv, 420, 1540, s=1.54, crouch=0.92, expr="sad", arm_l=26, arm_r=30)
    heavy(cv, 512, 1320, 1.1, 6)



# ------------------------------------------------------------------- act 2
def s10(cv):
    E4.market(cv, "day", sun_x=830, sun_y=430)
    F.boy(cv, 380, 1540, s=1.48, crouch=0.94, expr="sad", arm_l=104, arm_r=98)
    heavy(cv, 442, 1340, 1.0, 6)

    P.jar(cv, 760, 1520, 200, 150)


def s11(cv):
    E4.market(cv, "day", sun_x=820, sun_y=440)
    heavy(cv, 472, 1330, 1.0, 6)
    F.granny(cv, 720, 1520, s=1.56, expr="worried", arm_l=100, arm_r=94, flip=True)
    F.boy(cv, 400, 1540, s=1.46, crouch=0.94, expr="sad", arm_l=24, arm_r=28)


def s12(cv):
    E4.market(cv, "day", sun_x=820, sun_y=440)
    F.boy(cv, 420, 1540, s=1.48, expr="sad", arm_l=96, arm_r=90)
    heavy(cv, 492, 1330, 1.0, 5)



def s13(cv):
    D.field(cv, sun_x=850, sun_y=430)
    villager(cv, 760, 1540, 1.42, hx("#C8BFA6"), hx("#6E6250"), flip=True, arm_l=110, arm_r=104, expr="grin")
    F.boy(cv, 380, 1540, s=1.46, crouch=0.96, expr="sad", arm_l=100, arm_r=94)


def s14(cv):
    D.field(cv, sun_x=860, sun_y=440)
    F.boy(cv, 420, 1540, s=1.50, crouch=0.92, expr="sad", arm_l=26, arm_r=30)
    heavy(cv, 492, 1330, 1.0, 5)



def s15(cv):
    D.field(cv, sun_x=860, sun_y=450)
    pile(cv, 520, 1400, 9, 190, 26, seed=3)
    F.boy(cv, 420, 1540, s=1.48, crouch=1.10, expr="sad", arm_l=100, arm_r=94)


def s16(cv):
    D.field(cv, sun_x=870, sun_y=450)
    pile(cv, 560, 1400, 9, 190, 26, seed=3)
    F.granny(cv, 760, 1520, s=1.54, expr="sad", arm_l=24, arm_r=28, flip=True)
    F.boy(cv, 380, 1540, s=1.46, crouch=1.10, expr="sad", arm_l=24, arm_r=28)


def s17(cv):
    D.field(cv, sun_x=870, sun_y=460)
    pile(cv, 540, 1410, 9, 200, 26, seed=3)
    F.boy(cv, 400, 1540, s=1.50, crouch=1.05, expr="worried", arm_l=104, arm_r=98)


def s18(cv):
    D.field(cv, sun_x=880, sun_y=460)
    pile(cv, 560, 1410, 9, 200, 26, seed=3)
    F.granny(cv, 400, 1520, s=1.56, expr="happy", arm_l=104, arm_r=98)
    F.boy(cv, 700, 1540, s=1.46, expr="worried", arm_l=26, arm_r=30)


# ------------------------------------------------------------------- act 3
def s19(cv):
    D.kuttab(cv, sun_x=840, sun_y=460)
    F.boy(cv, 420, 1540, s=1.52, expr="happy", arm_l=100, arm_r=94)


def s20(cv):
    D.kuttab(cv, sun_x=850, sun_y=470)
    pile(cv, 760, 1450, 8, 170, 24, seed=9)
    karim(cv, 720, 1540, 1.48, expr="sad", flip=True, arm_l=24, arm_r=28)
    F.boy(cv, 380, 1540, s=1.48, expr="worried", arm_l=96, arm_r=90)


def s21(cv):
    D.kuttab(cv, sun_x=850, sun_y=470)
    pile(cv, 780, 1450, 8, 170, 24, seed=9)
    karim(cv, 720, 1540, 1.50, expr="sad", flip=True, arm_l=26, arm_r=30)
    F.boy(cv, 380, 1540, s=1.50, expr="grin", arm_l=110, arm_r=104)


def s22(cv):
    D.kuttab(cv, sun_x=860, sun_y=480)
    pile(cv, 800, 1450, 8, 170, 24, seed=9)
    karim(cv, 720, 1540, 1.50, expr="grin", flip=True, arm_l=110, arm_r=104)
    F.boy(cv, 400, 1540, s=1.48, expr="grin", arm_l=108, arm_r=102)


def s23(cv):
    D.field(cv, sun_x=860, sun_y=450)
    canal(cv, 1520, water=True)
    F.boy(cv, 360, 1500, s=1.48, expr="grin", arm_l=110, arm_r=104)
    karim(cv, 700, 1500, 1.46, expr="grin", flip=True, arm_l=108, arm_r=102)


def s24(cv):
    D.field(cv, sun_x=870, sun_y=450)
    canal(cv, 1500, water=True)
    splash(cv, 540, 1460, 1.0)
    F.boy(cv, 340, 1480, s=1.48, expr="grin", arm_l=112, arm_r=106)
    karim(cv, 740, 1480, 1.46, expr="grin", flip=True, arm_l=110, arm_r=104)


def s25(cv):
    D.field(cv, sun_x=870, sun_y=450)
    canal(cv, 1500, water=True)
    splash(cv, 640, 1450, 0.9)
    E5.yusuf(cv, 520, 1480, 1.54, arm_l=104, arm_r=98, expr="happy")
    F.boy(cv, 300, 1480, s=1.44, expr="grin", arm_l=108, arm_r=102)


def s26(cv):
    K.kitchen(cv)
    F.granny(cv, 720, 1520, s=1.60, expr="happy", arm_l=104, arm_r=98, flip=True)
    F.boy(cv, 400, 1540, s=1.54, expr="grin", arm_l=110, arm_r=104)


def s27(cv):
    K.kitchen(cv)
    F.granny(cv, 400, 1520, s=1.58, expr="happy", arm_l=104, arm_r=98)
    F.boy(cv, 700, 1540, s=1.50, expr="grin", arm_l=108, arm_r=102, flip=True)


def title_bg(cv):
    D.field(cv, sun_x=850, sun_y=430)
    pile(cv, 540, 1420, 9, 220, 28, seed=3)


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
    pile(cv, 540, 1820, 7, 190, 24, seed=13)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep47/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 47)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
