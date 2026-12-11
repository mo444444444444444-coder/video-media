#!/usr/bin/env python3
"""scenes_ep51.py - «الغَريبُ اللي عِندَ البير» (حكايات القرية ٥١) — 27 plates.

Act 1 (1-9)   ميدان القَرية والبیر الناشِف: الغَريب الجُعان   K.village + well()
Act 2 (10-18) البیر: الحَبل المَحشور، ومَيّه لِلنّاس           K.village(night=False)
Act 3 (19-27) الاعتِذار، وبَعدها البيت والطَّريق               K.village + kitchen + field
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade

STONE = hx("#A79C8C")
STONE_D = hx("#8B8071")
STONE_L = hx("#C0B6A6")
ROPE = hx("#8B6A3E")
WOOD = hx("#A97B4C")
DRESS_G = hx("#E7D7C0")
BRAID = hx("#3B2A22")
RIBBON = hx("#C8564B")
RAG = hx("#C2B294")


# ------------------------------------------------------------------ helpers
def girl(cv, x, y, s=1.0, arm_l=16, arm_r=20, expr="happy", flip=False,
         dress=None, crouch=0.0, head_tilt=0.0):
    d = dress or DRESS_G
    F.boy(cv, x, y, s=s, arm_l=arm_l, arm_r=arm_r, expr=expr, flip=flip,
          dress=d, crouch=crouch, head_tilt=head_tilt)
    f = -1 if flip else 1
    by = y + crouch * 52 * s
    lay = cv.layer((x - 170 * s, y - 390 * s, x + 170 * s, y + 30 * s))
    lay.poly([(x - 50 * s, by - 146 * s), (x + 50 * s, by - 146 * s),
              (x + 86 * s, by - 56 * s), (x - 86 * s, by - 56 * s)], d)
    lay.rr((x - 86 * s, by - 74 * s, x + 86 * s, by - 56 * s), 9 * s, shade(d, 0.92))
    for i in range(5):
        cy = y - 232 * s + i * 25 * s
        r = (17 - i * 1.7) * s
        bx = x + (56 * f) * s
        lay.ell((bx - r, cy - r, bx + r, cy + r), BRAID)
    bx = x + (56 * f) * s
    lay.ell((bx - 12 * s, y - 244 * s, bx + 12 * s, y - 220 * s), RIBBON)
    lay.wobble(amp=1.2, seed=int(abs(x)) % 997)
    cv.paste(lay, shadow=dict(dx=7, dy=12, blur=14, alpha=80))


def stranger(cv, x, y, s=1.4, expr="sad", flip=False, arm_l=16, arm_r=20, crouch=0.0, beard=True):
    """The traveller: patched galabeya, a ragged hem, a short beard."""
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=RAG, vest=hx("#8A7358"), crouch=crouch, hair=hx("#4A3A2C"))
    by = y + crouch * 52 * s
    lay = cv.layer((x - 160 * s, y - 400 * s, x + 160 * s, y + 20 * s))
    # torn hem
    pts = [(x - 66 * s, by - 74 * s)]
    for i in range(7):
        pts.append((x - 66 * s + i * 19 * s, by - 44 * s + (12 * s if i % 2 else -4 * s)))
    pts.append((x + 66 * s, by - 74 * s))
    lay.poly(pts, RAG)
    # patches
    lay.rr((x - 34 * s, by - 176 * s, x + 4 * s, by - 140 * s), 6 * s, hx("#A99674"))
    lay.rr((x + 18 * s, by - 132 * s, x + 52 * s, by - 100 * s), 6 * s, hx("#B7A583"))
    if beard:
        lay.ell((x - 17 * s, y - 208 * s, x + 17 * s, y - 186 * s), hx("#6B5844"))
        lay.rr((x - 13 * s, y - 200 * s, x + 13 * s, y - 192 * s), 4 * s, hx("#7C6952"))
    lay.wobble(amp=1.2, seed=int(abs(x)) % 977)
    cv.paste(lay, shadow=dict(dx=6, dy=11, blur=13, alpha=70))


def villager(cv, x, y, s=1.36, expr="happy", flip=False, arm_l=16, arm_r=20, dress=None, vest=None):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=dress or hx("#DCD0B4"), vest=vest or hx("#7C6A52"))


def mother(cv, x, y, s=1.46, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.granny(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
             dress=hx("#8E7A5E"))


def well(cv, x, y_base, w=310, h=150, rope=True, bucket=True, broken=False, water=False):
    lay = cv.layer((x - w, y_base - h * 3, x + w, y_base + 30))
    # body
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base), 26, STONE)
    lay.rr((x - w / 2, y_base - h * 0.72, x + w / 2, y_base - h * 0.30), 14, STONE_D)
    for i in range(5):
        bx = x - w / 2 + 14 + i * (w - 28) / 4
        lay.capsule((bx, y_base - h + 10), (bx, y_base - 6), 3, shade(STONE, 0.88))
    # rim
    lay.rr((x - w / 2 - 12, y_base - h - 22, x + w / 2 + 12, y_base - h + 12), 16, STONE_L)
    # opening
    lay.ell((x - w / 2 + 22, y_base - h - 12, x + w / 2 - 22, y_base - h + 6), hx("#4C4238"))
    if water:
        lay.ell((x - w / 2 + 34, y_base - h - 4, x + w / 2 - 34, y_base - h + 4), hx("#5E9AA0"))
    lay.wobble(amp=1.1, seed=71)
    cv.paste(lay, shadow=dict(dx=7, dy=13, blur=14, alpha=80))

    # wooden posts + crossbar
    for sd in (-1, 1):
        px = x + sd * (w / 2 - 10)
        lay2 = cv.layer((x - w, y_base - h * 3.6, x + w, y_base - h))
        lay2.rr((px - 11, y_base - h * 3.1, px + 11, y_base - h - 6), 8, WOOD)
        lay2.wobble(amp=1.0, seed=73 + sd)
        cv.paste(lay2, shadow=dict(dx=4, dy=8, blur=10, alpha=60))
    lay3 = cv.layer((x - w, y_base - h * 3.6, x + w, y_base - h))
    lay3.rr((x - w / 2 + 2, y_base - h * 3.16, x + w / 2 - 2, y_base - h * 3.02), 10, shade(WOOD, 0.9))
    lay3.wobble(amp=1.0, seed=77)
    cv.paste(lay3, shadow=dict(dx=4, dy=8, blur=10, alpha=55))

    if rope and not broken:
        lay4 = cv.layer((x - w, y_base - h * 3.4, x + w, y_base))
        lay4.capsule((x, y_base - h * 3.06), (x, y_base - h - 40), 6, ROPE)
        lay4.wobble(amp=1.6, seed=79)
        cv.paste(lay4)
        if bucket:
            lay5 = cv.layer((x - 70, y_base - h - 80, x + 70, y_base - h + 10))
            lay5.rr((x - 40, y_base - h - 52, x + 40, y_base - h + 6), 12, WOOD)
            lay5.rr((x - 40, y_base - h - 34, x + 40, y_base - h - 22), 6, shade(WOOD, 0.86))
            lay5.wobble(amp=1.0, seed=81)
            cv.paste(lay5, shadow=dict(dx=4, dy=8, blur=9, alpha=55))
    if broken:
        lay6 = cv.layer((x - w, y_base - h * 3.4, x + w, y_base))
        lay6.capsule((x, y_base - h * 3.06), (x + 8, y_base - h - 96), 6, ROPE)
        lay6.capsule((x - 10, y_base - h - 40), (x + 24, y_base - h - 6), 5, ROPE)
        lay6.wobble(amp=1.8, seed=83)
        cv.paste(lay6)


def bucket_full(cv, x, y, s=1.0):
    lay = cv.layer((x - 90, y - 120, x + 90, y + 30))
    lay.rr((x - 46 * s, y - 70 * s, x + 46 * s, y + 6 * s), 12 * s, WOOD)
    lay.rr((x - 46 * s, y - 70 * s, x + 46 * s, y - 56 * s), 8 * s, hx("#5E9AA0"))
    lay.capsule((x - 40 * s, y - 70 * s), (x + 40 * s, y - 70 * s), 4, ROPE)
    lay.wobble(amp=1.0, seed=85)
    cv.paste(lay, shadow=dict(dx=4, dy=9, blur=10, alpha=60))


def splash(cv, x, y, s=1.0):
    lay = cv.layer((x - 140 * s, y - 110 * s, x + 140 * s, y + 70 * s))
    for (dx, dy, r) in [(-48, -14, 16), (-18, -48, 12), (20, -34, 14), (50, -10, 11), (0, 4, 18)]:
        lay.ell((x + dx * s - r * s, y + dy * s - r * s,
                 x + dx * s + r * s, y + dy * s + r * s), (206, 234, 232))
    cv.paste(lay)


def square(cv, sun_x=250, sun_y=930, night=False):
    K.village(cv, night=night, sun_x=sun_x, sun_y=sun_y)


# ------------------------------------------------------------------- act 1
def s01(cv):
    square(cv)
    well(cv, 620, 1470, 250, 120, rope=False, broken=True)
    stranger(cv, 300, 1560, 1.42, expr="sad", arm_l=26, arm_r=30)


def s02(cv):
    square(cv)
    well(cv, 760, 1470, 240, 115, rope=False, broken=True)
    villager(cv, 320, 1560, 1.34, expr="worried", arm_l=34, arm_r=30)
    villager(cv, 500, 1580, 1.28, expr="worried", flip=True, arm_l=34, arm_r=30,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))


def s03(cv):
    square(cv)
    well(cv, 780, 1470, 240, 115, rope=False, broken=True)
    stranger(cv, 380, 1560, 1.44, expr="sad", arm_l=110, arm_r=104)


def s04(cv):
    square(cv)
    well(cv, 700, 1470, 240, 115, rope=False, broken=True)
    villager(cv, 340, 1560, 1.36, expr="sad", arm_l=44, arm_r=30)
    stranger(cv, 880, 1570, 1.32, expr="sad", flip=True, arm_l=26, arm_r=30)


def s05(cv):
    square(cv)
    well(cv, 780, 1470, 240, 115, rope=False, broken=True)
    stranger(cv, 420, 1600, 1.44, expr="sad", arm_l=104, arm_r=98, crouch=0.42)


def s06(cv):
    square(cv)
    well(cv, 800, 1470, 240, 115, rope=False, broken=True)
    stranger(cv, 380, 1600, 1.42, expr="sad", arm_l=104, arm_r=98, crouch=0.40)
    girl(cv, 700, 1560, s=1.42, expr="happy", flip=True, arm_l=44, arm_r=30)


def s07(cv):
    square(cv)
    well(cv, 820, 1470, 230, 110, rope=False, broken=True)
    stranger(cv, 420, 1580, 1.42, expr="worried", arm_l=110, arm_r=104, crouch=0.20)
    girl(cv, 700, 1560, s=1.40, expr="happy", flip=True, arm_l=26, arm_r=30)


def s08(cv):
    square(cv)
    well(cv, 820, 1470, 230, 110, rope=False, broken=True)
    girl(cv, 420, 1560, s=1.44, expr="happy", arm_l=26, arm_r=30)


def s09(cv):
    square(cv)
    well(cv, 800, 1470, 240, 115, rope=False, broken=True)
    stranger(cv, 400, 1560, 1.42, expr="happy", arm_l=44, arm_r=30)
    girl(cv, 700, 1560, s=1.40, expr="happy", flip=True, arm_l=26, arm_r=30)


# ------------------------------------------------------------------- act 2
def s10(cv):
    square(cv)
    stranger(cv, 620, 1560, 1.16, expr="worried", arm_l=110, arm_r=104)
    well(cv, 620, 1470, 260, 120, rope=True, bucket=False, broken=True)
    girl(cv, 300, 1560, s=1.40, expr="worried", arm_l=110, arm_r=104)


def s11(cv):
    square(cv)
    well(cv, 640, 1470, 260, 120, rope=True, bucket=False, broken=True)
    splash(cv, 640, 1300, 0.7)
    girl(cv, 320, 1560, s=1.42, expr="scared", arm_l=112, arm_r=106)


def s12(cv):
    square(cv)
    well(cv, 760, 1470, 250, 115, rope=True, bucket=False, broken=True)
    villager(cv, 300, 1560, 1.32, expr="scared", arm_l=112, arm_r=106)
    villager(cv, 520, 1580, 1.26, expr="scared", flip=True, arm_l=110, arm_r=104,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))


def s13(cv):
    square(cv)
    well(cv, 760, 1470, 250, 115, rope=False, broken=True)
    stranger(cv, 400, 1560, 1.44, expr="happy", arm_l=110, arm_r=104)


def s14(cv):
    square(cv)
    well(cv, 780, 1470, 250, 115, rope=False, broken=True)
    stranger(cv, 400, 1560, 1.44, expr="happy", arm_l=108, arm_r=102)
    girl(cv, 700, 1560, s=1.40, expr="grin", flip=True, arm_l=26, arm_r=30)


def s15(cv):
    square(cv)
    well(cv, 760, 1470, 250, 115, rope=True, bucket=True, water=True)
    bucket_full(cv, 380, 1520, 1.0)
    stranger(cv, 560, 1560, 1.36, expr="grin", arm_l=44, arm_r=30)
    girl(cv, 880, 1570, s=1.32, expr="grin", flip=True, arm_l=110, arm_r=104)


def s16(cv):
    square(cv)
    well(cv, 800, 1470, 250, 115, rope=True, bucket=True, water=True)
    villager(cv, 300, 1560, 1.30, expr="grin", arm_l=110, arm_r=104)
    villager(cv, 470, 1580, 1.14, expr="laugh", arm_l=100, arm_r=94, dress=hx("#E2C9A6"))
    girl(cv, 630, 1580, s=1.12, expr="laugh", arm_l=100, arm_r=94, flip=True)


def s17(cv):
    square(cv)
    well(cv, 820, 1470, 240, 112, rope=True, bucket=True, water=True)
    villager(cv, 320, 1560, 1.34, expr="sad", arm_l=26, arm_r=30)
    villager(cv, 500, 1580, 1.26, expr="sad", flip=True, arm_l=26, arm_r=30,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))


def s18(cv):
    square(cv)
    well(cv, 820, 1470, 240, 112, rope=True, bucket=True, water=True)
    villager(cv, 400, 1560, 1.38, expr="sad", arm_l=104, arm_r=98)


# ------------------------------------------------------------------- act 3
def s19(cv):
    square(cv)
    well(cv, 820, 1470, 240, 112, rope=True, bucket=True, water=True)
    girl(cv, 420, 1560, s=1.46, expr="grin", arm_l=110, arm_r=104)


def s20(cv):
    square(cv)
    well(cv, 820, 1470, 240, 112, rope=True, bucket=True, water=True)
    stranger(cv, 420, 1560, 1.44, expr="grin", arm_l=110, arm_r=104)


def s21(cv):
    square(cv)
    well(cv, 820, 1470, 240, 112, rope=True, bucket=True, water=True)
    villager(cv, 300, 1560, 1.32, expr="happy", arm_l=44, arm_r=30)
    P.basket(cv, 560, 1580, 190, 100)
    stranger(cv, 800, 1560, 1.36, expr="happy", flip=True, arm_l=26, arm_r=30)


def s22(cv):
    square(cv)
    well(cv, 830, 1470, 240, 112, rope=True, bucket=True, water=True)
    stranger(cv, 400, 1560, 1.44, expr="grin", arm_l=110, arm_r=104)
    girl(cv, 700, 1560, s=1.42, expr="grin", flip=True, arm_l=26, arm_r=30)


def s23(cv):
    K.kitchen(cv)
    girl(cv, 400, 1560, s=1.46, expr="grin", arm_l=110, arm_r=104)
    mother(cv, 720, 1540, 1.52, expr="happy", flip=True, arm_l=26, arm_r=30)


def s24(cv):
    K.kitchen(cv)
    mother(cv, 400, 1540, 1.54, expr="happy", arm_l=110, arm_r=104)
    girl(cv, 720, 1560, s=1.44, expr="grin", flip=True, arm_l=26, arm_r=30)


def s25(cv):
    D.field(cv, sun_x=300, sun_y=470)
    stranger(cv, 380, 1560, 1.36, expr="happy", arm_l=44, arm_r=30)
    girl(cv, 620, 1560, s=1.34, expr="happy", flip=True, arm_l=26, arm_r=30)


def s26(cv):
    square(cv, sun_x=850, sun_y=430)
    well(cv, 820, 1470, 240, 112, rope=True, bucket=True, water=True)
    girl(cv, 400, 1560, s=1.46, expr="grin", arm_l=110, arm_r=104)
    villager(cv, 640, 1580, 1.14, expr="laugh", arm_l=100, arm_r=94, dress=hx("#E2C9A6"))
    villager(cv, 800, 1590, 1.10, expr="laugh", flip=True, arm_l=100, arm_r=94,
             dress=hx("#D3DCC4"), vest=hx("#6C7A50"))


def s27(cv):
    square(cv, sun_x=850, sun_y=440)
    well(cv, 800, 1470, 250, 115, rope=True, bucket=True, water=True)
    bucket_full(cv, 400, 1540, 0.9)
    villager(cv, 620, 1560, 1.30, expr="grin", arm_l=44, arm_r=30)
    girl(cv, 860, 1570, s=1.26, expr="grin", flip=True, arm_l=26, arm_r=30)


def title_bg(cv):
    square(cv, sun_x=850, sun_y=440)
    well(cv, 760, 1470, 260, 120, rope=True, bucket=True, water=True)
    stranger(cv, 380, 1560, 1.40, expr="happy", arm_l=44, arm_r=30)
    girl(cv, 620, 1560, s=1.34, expr="grin", flip=True, arm_l=26, arm_r=30)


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
    bucket_full(cv, 540, 1800, 1.9)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep51/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 51)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
