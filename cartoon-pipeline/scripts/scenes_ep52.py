#!/usr/bin/env python3
"""scenes_ep52.py - «سِراجٌ في اللَّيل» (حكايات القرية ٥٢) — 27 plates.

Act 1 (1-9)   البيت في الضَّلَم: الخَيال عَلى الحيط          K.kitchen(night=True)
Act 2 (10-18) باب البيت والغيط في اللَّيل: البَهم            kitchen(night) + field(night)
Act 3 (19-27) صاحِب البَهم، وبَعدها الصُبح                    kitchen(night) + kitchen + village
"""
import figures as F
import props as P
import scene_kit as K
import decor_lib as D
import scenes_ep04 as E4
from paperart import hx, shade

LAMP = hx("#F4D98A")
LAMP_G = hx("#FBEBB8")
WOOL = hx("#EFE9DA")
WOOL_D = hx("#D3CBB6")
FACE = hx("#3A2A22")
BLANKET = hx("#B4705E")
WOOD = hx("#A97B4C")
DRESS_G = hx("#E7D7C0")
BRAID = hx("#3B2A22")
RIBBON = hx("#C8564B")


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


def sayed(cv, x, y, s=1.4, expr="happy", flip=False, arm_l=16, arm_r=20, crouch=0.0):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD2BE"), vest=hx("#6E6250"), crouch=crouch)


def father(cv, x, y, s=1.5, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#C9C0AC"), vest=hx("#5E5442"), hair=hx("#4A3A2C"))


def oldman(cv, x, y, s=1.5, expr="happy", flip=False, arm_l=16, arm_r=20):
    GREY = hx("#D9D3C6")
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#EFE7D4"), vest=hx("#9A8668"), hair=GREY)
    lay = cv.layer((x - 150 * s, y - 380 * s, x + 150 * s, y + 30 * s))
    hy = y - 250 * s
    lay.rr((x - 58 * s, hy - 96 * s, x + 58 * s, hy - 34 * s), 26 * s, hx("#EFE9DA"))
    lay.wobble(amp=1.1, seed=int(abs(x)) % 983)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=60))


def lamb(cv, x, y, s=1.0, flip=False, expr="sad", lie=False):
    """A small lamb. (x,y) = hooves on the ground (or belly, when lying)."""
    f = -1 if flip else 1
    lay = cv.layer((x - 200 * s, y - 240 * s, x + 200 * s, y + 20 * s))
    for sd in (-1, 1):
        for dx in (-42, 30):
            lx = x + dx * s
            lay.capsule((lx, y - 78 * s), (lx + sd * 3 * s, y - 6 * s), 12 * s, WOOL_D)
            lay.rr((lx - 10 * s, y - 14 * s, lx + 12 * s, y + 2 * s), 5 * s, FACE)
    body_h = 44 * s if lie else 70 * s
    lay.ell((x - 84 * s, y - body_h - 66 * s, x + 74 * s, y - 24 * s), WOOL)
    for i in range(7):
        bx = x - 74 * s + i * 25 * s
        lay.ell((bx - 26 * s, y - body_h - 96 * s + (i % 2) * 10 * s,
                 bx + 26 * s, y - body_h - 52 * s + (i % 2) * 10 * s), WOOL)
    # head
    hcx = x - 78 * s * f
    hcy = y - body_h - 74 * s
    lay.ell((hcx - 34 * s, hcy - 30 * s, hcx + 30 * s, hcy + 26 * s), WOOL)
    lay.ell((hcx - 30 * s, hcy - 8 * s, hcx + 6 * s, hcy + 26 * s), FACE)
    lay.ell((hcx - 22 * s, hcy - 14 * s, hcx - 10 * s, hcy - 2 * s), (250, 246, 236))
    lay.poly([(hcx + 2 * s, hcy - 26 * s), (hcx + 40 * s, hcy - 34 * s),
              (hcx + 16 * s, hcy - 6 * s)], WOOL_D)
    lay.poly([(hcx - 24 * s, hcy - 26 * s), (hcx - 54 * s, hcy - 40 * s),
              (hcx - 18 * s, hcy - 8 * s)], WOOL_D)
    lay.wobble(amp=1.1, seed=int(abs(x)) % 971)
    cv.paste(lay, shadow=dict(dx=5, dy=10, blur=12, alpha=75))


def lamp(cv, x, y, s=1.0, glow=True):
    if glow:
        D.glow_local(cv, x, y - 20 * s, 210 * s, (255, 232, 176), 70)
    lay = cv.layer((x - 90 * s, y - 150 * s, x + 90 * s, y + 40 * s))
    lay.rr((x - 34 * s, y - 66 * s, x + 34 * s, y - 4 * s), 14 * s, hx("#C8A05E"))
    lay.ell((x - 22 * s, y - 58 * s, x + 22 * s, y - 10 * s), LAMP)
    lay.rr((x - 40 * s, y - 80 * s, x + 40 * s, y - 62 * s), 8 * s, hx("#9E7C42"))
    lay.capsule((x, y - 80 * s), (x, y - 96 * s), 5, hx("#8A6A3E"))
    lay.wobble(amp=1.0, seed=93)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=55))


def wall_shadow(cv, x, y, s=1.0):
    lay = cv.layer((x - 260 * s, y - 380 * s, x + 260 * s, y + 60 * s))
    lay.ell((x - 90 * s, y - 360 * s, x + 90 * s, y - 190 * s), (60, 52, 44, 90))
    lay.poly([(x - 80 * s, y - 200 * s), (x + 80 * s, y - 200 * s),
              (x + 150 * s, y + 40 * s), (x - 150 * s, y + 40 * s)], (60, 52, 44, 70))
    lay.wobble(amp=1.2, seed=97)
    cv.paste(lay)


def blanket(cv, x, y, w=300, h=210):
    lay = cv.layer((x - w, y - h * 1.4, x + w, y + h))
    lay.rr((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 26, BLANKET)
    for i in range(3):
        lay.capsule((x - w / 2 + 20, y - h / 2 + 30 + i * 46),
                    (x + w / 2 - 20, y - h / 2 + 40 + i * 46), 5, shade(BLANKET, 0.9))
    lay.wobble(amp=1.6, seed=99)
    cv.paste(lay, shadow=dict(dx=6, dy=12, blur=14, alpha=70))


def rope_knot(cv, x, y, s=1.0):
    lay = cv.layer((x - 90 * s, y - 70 * s, x + 90 * s, y + 70 * s))
    lay.capsule((x - 60 * s, y + 20 * s), (x + 40 * s, y - 18 * s), 7 * s, hx("#8B6A3E"))
    lay.capsule((x - 40 * s, y - 24 * s), (x + 56 * s, y + 24 * s), 7 * s, hx("#8B6A3E"))
    lay.ell((x - 14 * s, y - 14 * s, x + 14 * s, y + 14 * s), hx("#A98452"))
    lay.wobble(amp=1.4, seed=101)
    cv.paste(lay)


def straw(cv, x, y, n=9, w=220):
    for i in range(n):
        sx = x - w / 2 + (i * 37) % w
        lay = cv.layer((sx - 40, y - 40, sx + 40, y + 20))
        lay.capsule((sx - 24, y + 6), (sx + 22, y - 12), 3.4, hx("#D8B45E"))
        lay.wobble(amp=1.2, seed=110 + i)
        cv.paste(lay)


def night_room(cv, lamp_on=False, lamp_x=760, lamp_y=1400):
    K.kitchen(cv, night=True)
    if lamp_on:
        lamp(cv, lamp_x, lamp_y, 1.0)


# ------------------------------------------------------------------- act 1
def s01(cv):
    K.kitchen(cv)
    father(cv, 400, 1560, 1.52, expr="happy", arm_l=44, arm_r=30)
    sayed(cv, 720, 1560, 1.42, expr="happy", flip=True, arm_l=26, arm_r=30)


def s02(cv):
    night_room(cv, lamp_on=True)
    sayed(cv, 420, 1560, 1.44, expr="happy", arm_l=100, arm_r=94)


def s03(cv):
    night_room(cv, lamp_on=False)
    wall_shadow(cv, 720, 1560, 1.0)
    sayed(cv, 380, 1560, 1.44, expr="scared", arm_l=112, arm_r=106)


def s04(cv):
    night_room(cv, lamp_on=False)
    sayed(cv, 420, 1600, 1.42, expr="scared", arm_l=26, arm_r=30, crouch=0.40)
    blanket(cv, 420, 1420, 340, 200)


def s05(cv):
    night_room(cv, lamp_on=False)
    sayed(cv, 400, 1600, 1.42, expr="shock", arm_l=112, arm_r=106, crouch=0.30)


def s06(cv):
    night_room(cv, lamp_on=False)
    sayed(cv, 400, 1600, 1.42, expr="scared", arm_l=104, arm_r=98, crouch=0.34)
    blanket(cv, 400, 1440, 320, 180)


def s07(cv):
    night_room(cv, lamp_on=False)
    sayed(cv, 420, 1600, 1.42, expr="worried", arm_l=26, arm_r=30, crouch=0.24)


def s08(cv):
    night_room(cv, lamp_on=True, lamp_x=700, lamp_y=1420)
    sayed(cv, 380, 1560, 1.44, expr="worried", arm_l=44, arm_r=30)


def s09(cv):
    night_room(cv, lamp_on=True, lamp_x=620, lamp_y=1400)
    sayed(cv, 320, 1560, 1.44, expr="worried", arm_l=110, arm_r=104)


# ------------------------------------------------------------------- act 2
def s10(cv):
    D.field(cv, night=True, sun_x=840, sun_y=380)
    rope_knot(cv, 700, 1500, 1.0)
    lamb(cv, 720, 1500, 0.86, expr="sad")
    sayed(cv, 300, 1560, 1.42, expr="worried", arm_l=110, arm_r=104)
    lamp(cv, 480, 1480, 0.9)


def s11(cv):
    D.field(cv, night=True, sun_x=850, sun_y=390)
    lamb(cv, 720, 1500, 0.86, expr="sad")
    sayed(cv, 380, 1560, 1.42, expr="shock", arm_l=112, arm_r=106)
    lamp(cv, 540, 1470, 0.85)


def s12(cv):
    D.field(cv, night=True, sun_x=860, sun_y=400)
    lamb(cv, 720, 1500, 0.86, expr="sad")
    rope_knot(cv, 700, 1490, 0.9)
    sayed(cv, 400, 1580, 1.42, expr="worried", arm_l=104, arm_r=98, crouch=0.34)
    lamp(cv, 520, 1470, 0.8)


def s13(cv):
    D.field(cv, night=True, sun_x=860, sun_y=400)
    lamb(cv, 700, 1500, 0.86, expr="happy", flip=True)
    sayed(cv, 420, 1560, 1.42, expr="grin", arm_l=44, arm_r=30)
    lamp(cv, 540, 1460, 0.8)


def s14(cv):
    D.field(cv, night=True, sun_x=870, sun_y=410)
    lamb(cv, 700, 1520, 0.86, expr="happy")
    sayed(cv, 400, 1560, 1.44, expr="grin", arm_l=110, arm_r=104)
    lamp(cv, 540, 1470, 0.8)


def s15(cv):
    D.field(cv, night=True, sun_x=870, sun_y=410)
    lamb(cv, 760, 1520, 0.86, expr="happy")
    sayed(cv, 400, 1560, 1.44, expr="happy", arm_l=26, arm_r=30, flip=True)
    lamp(cv, 600, 1470, 0.85)


def s16(cv):
    night_room(cv, lamp_on=True, lamp_x=760, lamp_y=1420)
    straw(cv, 700, 1560, 10, 240)
    lamb(cv, 700, 1540, 0.86, expr="happy", lie=True)
    sayed(cv, 340, 1560, 1.42, expr="happy", arm_l=44, arm_r=30)


def s17(cv):
    night_room(cv, lamp_on=True, lamp_x=780, lamp_y=1420)
    lamb(cv, 700, 1540, 0.86, expr="happy", lie=True)
    sayed(cv, 360, 1600, 1.40, expr="happy", arm_l=104, arm_r=98, crouch=0.36)


def s18(cv):
    night_room(cv, lamp_on=True, lamp_x=780, lamp_y=1420)
    lamb(cv, 700, 1540, 0.86, expr="happy", lie=True)
    sayed(cv, 380, 1560, 1.42, expr="shock", arm_l=112, arm_r=106)


# ------------------------------------------------------------------- act 3
def s19(cv):
    night_room(cv, lamp_on=True, lamp_x=700, lamp_y=1420)
    oldman(cv, 760, 1560, 1.48, expr="worried", flip=True, arm_l=110, arm_r=104)
    sayed(cv, 360, 1560, 1.42, expr="worried", arm_l=110, arm_r=104)


def s20(cv):
    night_room(cv, lamp_on=True, lamp_x=700, lamp_y=1420)
    oldman(cv, 640, 1560, 1.50, expr="sad", arm_l=104, arm_r=98)


def s21(cv):
    night_room(cv, lamp_on=True, lamp_x=760, lamp_y=1420)
    lamb(cv, 760, 1540, 0.86, expr="happy", lie=True)
    oldman(cv, 460, 1560, 1.48, expr="grin", arm_l=44, arm_r=30)
    sayed(cv, 300, 1560, 1.38, expr="grin", arm_l=26, arm_r=30)


def s22(cv):
    night_room(cv, lamp_on=True, lamp_x=800, lamp_y=1420)
    oldman(cv, 660, 1560, 1.48, expr="happy", flip=True, arm_l=44, arm_r=30)
    lamb(cv, 860, 1560, 0.86, expr="happy", flip=True)
    sayed(cv, 380, 1560, 1.40, expr="happy", arm_l=110, arm_r=104)


def s23(cv):
    night_room(cv, lamp_on=False)
    sayed(cv, 460, 1560, 1.44, expr="happy", arm_l=26, arm_r=30)


def s24(cv):
    night_room(cv, lamp_on=False)
    sayed(cv, 420, 1580, 1.44, expr="grin", arm_l=110, arm_r=104)


def s25(cv):
    K.kitchen(cv)
    father(cv, 720, 1560, 1.52, expr="happy", flip=True, arm_l=110, arm_r=104)
    sayed(cv, 400, 1560, 1.44, expr="grin", arm_l=108, arm_r=102)


def s26(cv):
    K.kitchen(cv)
    father(cv, 400, 1560, 1.52, expr="happy", arm_l=44, arm_r=30)
    sayed(cv, 700, 1560, 1.44, expr="grin", flip=True, arm_l=110, arm_r=104)


def s27(cv):
    K.kitchen(cv)
    father(cv, 400, 1560, 1.52, expr="happy", arm_l=110, arm_r=104)
    sayed(cv, 720, 1560, 1.44, expr="grin", flip=True, arm_l=26, arm_r=30)


def title_bg(cv):
    night_room(cv, lamp_on=True, lamp_x=760, lamp_y=1430)
    lamb(cv, 740, 1540, 0.86, expr="happy", lie=True)
    sayed(cv, 380, 1560, 1.42, expr="grin", arm_l=44, arm_r=30)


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
    lamp(cv, 540, 1800, 2.3)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep52/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 52)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
