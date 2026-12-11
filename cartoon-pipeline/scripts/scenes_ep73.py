#!/usr/bin/env python3
"""scenes_ep73.py - «الطَّاحونة اللي لَفَّت» (حكايات القَرية ٧٣) - 27 plates.

Act 1 (1-9)   ساحة الطاحونة صباحاً: الشراع واقف ما بيلفّش      mill yard, morning
Act 2 (10-18) الساحة عصراً + جوه الطاحونة: لفّ سقف الطاحونة      yard + mill inside
Act 3 (19-27) جوه الطاحونة + الساحة بالليل: الدقيق والعيش       mill inside + dusk
"""
import math
import random

import figures as F
import props as P
import scene_kit as K
from decor_lib import wheat_row
from paperart import hx, shade
from scenes_ep49 import grandpa
from scenes_ep59 import village

SKY_M = [(0.0, hx("#D6E4E0")), (0.45, hx("#EDE0BE")), (1.0, hx("#E8CE9E"))]
SKY_D = [(0.0, hx("#F4DCAE")), (0.45, hx("#EDC08A")), (1.0, hx("#D89E6E"))]


# ------------------------------------------------------------------ people
def karim(cv, x, y, s=1.22, expr="happy", flip=False, arm_l=16, arm_r=20):
    """كريم: قميص كريمي، صُدرة زرقا، شعر أسود."""
    F.boy(cv, x, y, s=s * 1.28, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#E8E2CE"), vest=hx("#4E7A8C"))


def miller(cv, x, y, s=1.34, expr="sad", flip=False, arm_l=16, arm_r=20):
    """عمّ سليم الطحّان: جلابية رمادية وعمامة بيضا."""
    s = s * 1.28
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#DCD2BC"), vest=hx("#8C7A5E"), hair=hx("#D9D3C6"))
    lay = cv.layer((x - 130 * s, y - 340 * s, x + 130 * s, y - 160 * s))
    lay.rr((x - 74 * s, y - 306 * s, x + 74 * s, y - 254 * s), 20, hx("#F2EBDC"))
    lay.rr((x - 90 * s, y - 284 * s, x + 90 * s, y - 248 * s), 16, hx("#E4D9C0"))
    lay.wobble(amp=1.0, seed=31)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=52))


def gpa(cv, x, y, s=1.34, **kw):
    grandpa(cv, x, y, s=s * 1.28, **kw)


# ------------------------------------------------------------------- props
def sack(cv, x, y_base, w=150, h=190, open_=False, flour=False):
    """شوال خيش، مقفول بحبل، أو مفتوح والدقيق باين منه."""
    col = hx("#D8C39C") if not flour else hx("#F1EADA")
    lay = cv.layer((x - w, y_base - h - 30, x + w, y_base + 20))
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base), 26, col)
    lay.rr((x - w / 2 + 10, y_base - h + 14, x + w / 2 - 10, y_base - 12), 20,
           shade(col, 1.06))
    if open_:
        lay.poly([(x - w / 2 + 6, y_base - h), (x + w / 2 - 6, y_base - h),
                  (x + w / 2 - 18, y_base - h - 54), (x - w / 2 + 18, y_base - h - 54)],
                 shade(col, 0.92))
        lay.ell((x - w / 2 + 20, y_base - h - 40, x + w / 2 - 20, y_base - h + 4),
                hx("#F6F1E4"))
    else:
        lay.rr((x - w / 2 - 6, y_base - h - 14, x + w / 2 + 6, y_base - h + 16), 12,
               shade(col, 0.9))
        lay.rr((x - 26, y_base - h - 24, x + 26, y_base - h + 6), 10, hx("#B98A52"))
    lay.wobble(amp=1.1, seed=19)
    cv.paste(lay, shadow=dict(dx=7, dy=12, blur=12, alpha=56))


def windmill(cv, x, y_base, h=780, w=310, angle=0.0, sails=True):
    """الطاحونة: برج مخروطي، سقف خشب، وأربع أشرعة على محور واحد."""
    top = y_base - h
    lay = cv.layer((x - w - 60, top - 120, x + w + 60, y_base + 40))
    lay.poly([(x - w / 2, y_base), (x + w / 2, y_base),
              (x + w * 0.30, top + 46), (x - w * 0.30, top + 46)], hx("#D8C6A4"))
    lay.rr((x - w * 0.56, y_base - 74, x + w * 0.56, y_base), 12, hx("#BFA983"))
    lay.rr((x - 54, y_base - 216, x + 54, y_base - 40), 12, hx("#8A5C38"))
    lay.rr((x - 40, y_base - 200, x + 40, y_base - 54), 7, hx("#A06B42"))
    lay.rr((x - 34, top + 250, x + 34, top + 318), 7, hx("#6E4A2E"))
    lay.rr((x - 26, top + 258, x + 26, top + 310), 4, hx("#9ACBD6"))
    lay.poly([(x - w * 0.38, top + 52), (x + w * 0.38, top + 52),
              (x + w * 0.12, top - 58), (x - w * 0.12, top - 58)], hx("#B57C50"))
    lay.rr((x - w * 0.42, top + 34, x + w * 0.42, top + 66), 10, hx("#9E6A44"))
    lay.wobble(amp=1.4, seed=73)
    cv.paste(lay, shadow=dict(dx=10, dy=16, blur=16, alpha=64))
    if not sails:
        return
    hub = (x, top + 44)
    R = 330.0
    sl = cv.layer((hub[0] - R - 80, hub[1] - R - 80, hub[0] + R + 80, hub[1] + R + 80))
    for k in range(4):
        a = angle + k * math.pi / 2
        ca, sa = math.cos(a), math.sin(a)
        px, py = -sa, ca
        p1 = (hub[0] + ca * 66, hub[1] + sa * 66)
        p2 = (hub[0] + ca * R, hub[1] + sa * R)
        sl.line([p1, p2], 13, hx("#7A5636"))
        off = 60
        sl.poly([p1, p2, (p2[0] + px * off, p2[1] + py * off),
                 (p1[0] + px * off, p1[1] + py * off)], hx("#F4EEDC"))
        sl.line([p1, (p1[0] + px * off, p1[1] + py * off)], 7, hx("#7A5636"))
    sl.ell((hub[0] - 36, hub[1] - 36, hub[0] + 36, hub[1] + 36), hx("#6E4A2E"))
    sl.ell((hub[0] - 18, hub[1] - 18, hub[0] + 18, hub[1] + 18), hx("#9E7A52"))
    cv.paste(sl, shadow=dict(dx=8, dy=12, blur=14, alpha=60))


def cloth_flag(cv, x, y, h=260, dirn=1):
    """خِرقة على عصاية: بنشوف بيها منين الريح بتيجي."""
    lay = cv.layer((x - 160, y - h - 40, x + 160, y + 30))
    lay.rr((x - 6, y - h, x + 6, y), 4, hx("#8A6440"))
    lay.poly([(x, y - h + 16), (x + 150 * dirn, y - h + 4),
              (x + 138 * dirn, y - h + 74), (x, y - h + 88)], hx("#E9DCC0"))
    lay.wobble(amp=2.2, seed=47)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=10, alpha=48))


# -------------------------------------------------------------------- sets
def mill_yard(cv, sun_x=250, sun_y=900, dusk=False, angle=0.0, sails=True):
    village(cv, sun_x=sun_x, sun_y=sun_y)
    lay = cv.layer((0, 0, 1080, 1920))
    lay.rr((-30, 1130, 1110, 1920), 0, (0, 0, 0, 0))
    cv.paste(lay)
    P.ground(cv, 1230, hx("#D3B57E") if not dusk else hx("#B98C5E"), amp=14, seed=21)
    windmill(cv, 790, 1230, 780, 310, angle=angle, sails=sails)
    lay = cv.layer((0, 1250, 700, 1400))
    for i in range(7):
        x0 = 20 + i * 96
        lay.rr((x0, 1290, x0 + 16, 1400), 6, hx("#8A6440"))
    lay.rr((10, 1300, 690, 1326), 8, hx("#9E7A52"))
    lay.rr((10, 1340, 690, 1364), 8, hx("#9E7A52"))
    lay.wobble(amp=1.4, seed=57)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=52))
    P.jar(cv, 140, 1720, 130, 96, hx("#BE7A50"))
    sack(cv, 960, 1740, 130, 160)


def mill_in(cv, flour=0.6, sacks=2, light=1.0):
    """جوه الطاحونة: حجر طاحون واقف على حامل خشب، قمع فوقه، شوالات، وباب مفتوح."""
    cv.fill_grad([(0.0, hx("#4B3729")), (0.5, hx("#6B4E36")), (1.0, hx("#7E5C40"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for i in range(9):
        x0 = i * 124
        lay.rr((x0, 0, x0 + 116, 1920), 0, hx("#7A583C") if i % 2 else hx("#71503A"))
    lay.rr((-10, 1000, 1090, 1034), 0, hx("#5C412C"))
    lay.rr((0, 930, 92, 1920), 0, hx("#5C412C"))
    lay.rr((988, 930, 1080, 1920), 0, hx("#5C412C"))
    lay.wobble(amp=1.6, seed=71)
    cv.paste(lay)
    lay = cv.layer((700, 700, 1110, 1660))
    lay.rr((790, 760, 1070, 1600), 10, hx("#F2DFAF"))
    lay.rr((806, 776, 1054, 1600), 8, hx("#F8EBC6"))
    lay.rr((756, 726, 806, 1620), 8, hx("#6A4A32"))
    lay.rr((1054, 726, 1104, 1620), 8, hx("#6A4A32"))
    lay.rr((756, 700, 1104, 752), 8, hx("#6A4A32"))
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=50))
    lay = cv.layer((700, 1500, 1090, 1920))
    lay.poly([(800, 1560), (1080, 1560), (1090, 1900), (700, 1900)], hx("#F4E4B8") + (70,))
    cv.paste(lay)
    lay = cv.layer((150, 900, 700, 1760))
    lay.rr((200, 1470, 640, 1600), 16, hx("#6A4A32"))
    lay.rr((236, 1420, 296, 1620), 8, hx("#7A5636"))
    lay.rr((544, 1420, 604, 1620), 8, hx("#7A5636"))
    lay.ell((246, 1040, 594, 1460), hx("#9E958A"))
    lay.ell((286, 1076, 554, 1424), hx("#B6ADA0"))
    lay.ell((400, 1218, 440, 1258), hx("#6A4A32"))
    lay.rr((356, 1196, 484, 1230), 8, hx("#7A5636"))
    lay.rr((414, 980, 452, 1060), 10, hx("#7A5636"))
    lay.poly([(360, 900), (506, 900), (456, 1000), (410, 1000)], hx("#B98A52"))
    lay.rr((416, 1000, 450, 1040), 6, hx("#B98A52"))
    lay.wobble(amp=1.2, seed=37)
    cv.paste(lay, shadow=dict(dx=10, dy=16, blur=16, alpha=70))
    # أرضية الطاحونة: بلاكه خشب
    lay = cv.layer((0, 1640, 1080, 1920))
    lay.rr((-20, 1660, 1100, 1930), 0, hx("#5E4530"))
    for i in range(7):
        lay.rr((i * 168, 1660, i * 168 + 150, 1930), 0, hx("#6B4E36") if i % 2 else hx("#64482F"))
    lay.wobble(amp=1.4, seed=43)
    cv.paste(lay, shadow=dict(dx=0, dy=-8, blur=14, alpha=60))
    for i in range(sacks):
        sack(cv, 300 + i * 190, 1700, 150, 180, open_=(i == 0), flour=(i == 0))
    if flour > 0:
        P.dust(cv, 450, 1520, 140, (246, 240, 224), int(110 * flour), seed=29)
        P.dust(cv, 620, 1600, 100, (246, 240, 224), int(80 * flour), seed=31)


def yard_dusk(cv):
    cv.fill_grad(SKY_D)
    K._blobs(cv, [(200, 320, 220, "#F6E0B8"), (880, 420, 240, "#EFCFA0"),
                  (520, 1500, 300, "#E7BE92")], blur=70)
    P.sun(cv, 250, 900, 118, (250, 196, 120), 0.55)
    P.hills(cv, (-30, 980, 1110, 1200), hx("#C79A6A"), amp=30, seed=11)
    P.ground(cv, 1230, hx("#B98C5E"), amp=14, seed=21)
    windmill(cv, 790, 1230, 780, 310, angle=0.55, sails=True)
    P.jar(cv, 300, 1690, 130, 96, hx("#BE7A50"))


def night_yard(cv):
    cv.fill_grad([(0.0, hx("#1E2A3C")), (0.5, hx("#2C3B4E")), (1.0, hx("#3B4A56"))])
    K._glow(cv, 250, 400, 240, (250, 240, 200), 90, 90)
    P.moon(cv, 250, 400, 84)
    P.hills(cv, (-30, 980, 1110, 1200), hx("#243244"), amp=30, seed=11)
    P.ground(cv, 1230, hx("#2B3A46"), amp=14, seed=21)
    windmill(cv, 790, 1230, 780, 310, angle=1.1, sails=True)


# ------------------------------------------------------------------- act 1
def s01(cv):
    mill_yard(cv, angle=0.0, sails=True)
    miller(cv, 430, 1700, 1.30, expr="sad", arm_l=8, arm_r=8)


def s02(cv):
    mill_yard(cv, angle=0.0)
    for i, x in enumerate((200, 360, 520)):
        sack(cv, x, 1720, 120, 150)


def s03(cv):
    mill_yard(cv, angle=0.0)
    miller(cv, 470, 1700, 1.34, expr="sad", arm_l=12, arm_r=96)


def s04(cv):
    mill_yard(cv, angle=0.0)
    miller(cv, 380, 1720, 1.24, expr="sad", arm_l=10, arm_r=10)


def s05(cv):
    mill_yard(cv, angle=0.0)
    miller(cv, 660, 1700, 1.30, expr="sad", flip=True, arm_l=18, arm_r=18)
    sack(cv, 380, 1710, 130, 160)


def s06(cv):
    mill_yard(cv, angle=0.0)
    karim(cv, 330, 1720, 1.18, expr="sad", arm_l=14, arm_r=14)


def s07(cv):
    mill_yard(cv, angle=0.0)
    karim(cv, 430, 1720, 1.24, expr="happy", arm_l=86, arm_r=16)


def s08(cv):
    mill_yard(cv, angle=0.0)
    karim(cv, 460, 1700, 1.30, expr="happy", arm_l=150, arm_r=16)


def s09(cv):
    mill_yard(cv, angle=0.0)
    karim(cv, 470, 1710, 1.30, expr="sad", arm_l=120, arm_r=120)


# ------------------------------------------------------------------- act 2
def s10(cv):
    mill_yard(cv, sun_x=330, angle=0.0)
    gpa(cv, 640, 1720, 1.34, expr="happy", flip=True, arm_l=20, arm_r=20)
    karim(cv, 380, 1720, 1.16, expr="happy", arm_l=96, arm_r=16)


def s11(cv):
    mill_yard(cv, sun_x=330, angle=0.0)
    gpa(cv, 380, 1720, 1.30, expr="happy", arm_l=22, arm_r=22)
    karim(cv, 660, 1720, 1.16, expr="happy", flip=True, arm_l=20, arm_r=94)


def s12(cv):
    mill_yard(cv, sun_x=330, angle=0.0)
    gpa(cv, 380, 1720, 1.34, expr="happy", arm_l=120, arm_r=18)
    cloth_flag(cv, 690, 1700, 300, dirn=1)


def s13(cv):
    mill_yard(cv, sun_x=330, angle=0.0)
    karim(cv, 470, 1720, 1.28, expr="grin", arm_l=150, arm_r=16)
    cloth_flag(cv, 730, 1700, 280, dirn=1)


def s14(cv):
    mill_yard(cv, sun_x=330, angle=0.0)
    gpa(cv, 470, 1700, 1.36, expr="grin", arm_l=30, arm_r=120)


def s15(cv):
    mill_yard(cv, sun_x=330, angle=0.0)
    gpa(cv, 380, 1720, 1.26, expr="happy", arm_l=96, arm_r=16)
    karim(cv, 640, 1720, 1.16, expr="happy", flip=True, arm_l=16, arm_r=96)


def s16(cv):
    mill_yard(cv, sun_x=330, angle=0.25)
    gpa(cv, 380, 1720, 1.22, expr="happy", arm_l=110, arm_r=16)
    karim(cv, 300, 1720, 1.10, expr="happy", arm_l=104, arm_r=16)


def s17(cv):
    mill_yard(cv, sun_x=330, angle=0.62)


def s18(cv):
    mill_in(cv, flour=0.15, sacks=2)


# ------------------------------------------------------------------- act 3
def s19(cv):
    mill_in(cv, flour=0.55, sacks=2)
    miller(cv, 620, 1700, 1.26, expr="grin", flip=True, arm_l=100, arm_r=100)


def s20(cv):
    mill_in(cv, flour=0.8, sacks=2)
    sack(cv, 560, 1690, 150, 190, open_=True, flour=True)


def s21(cv):
    mill_in(cv, flour=0.4, sacks=2)
    miller(cv, 380, 1700, 1.24, expr="grin", arm_l=120, arm_r=16)
    karim(cv, 640, 1700, 1.16, expr="happy", flip=True, arm_l=16, arm_r=16)


def s22(cv):
    mill_in(cv, flour=0.3, sacks=2)
    karim(cv, 470, 1700, 1.24, expr="grin", arm_l=140, arm_r=16)


def s23(cv):
    mill_yard(cv, sun_x=300, angle=0.9)
    gpa(cv, 300, 1700, 1.30, expr="happy", arm_l=16, arm_r=100)


def s24(cv):
    yard_dusk(cv)
    miller(cv, 380, 1700, 1.26, expr="happy", arm_l=110, arm_r=16)


def s25(cv):
    yard_dusk(cv)
    karim(cv, 330, 1700, 1.26, expr="grin", arm_l=110, arm_r=110)


def s26(cv):
    night_yard(cv)
    karim(cv, 360, 1720, 1.22, expr="happy", arm_l=16, arm_r=20)


def s27(cv):
    night_yard(cv)
    karim(cv, 470, 1700, 1.30, expr="happy", arm_l=20, arm_r=120)


# --------------------------------------------------------------- cards
def title_bg(cv):
    mill_yard(cv, angle=0.35)
    karim(cv, 360, 1700, 1.24, expr="happy", arm_l=40, arm_r=110)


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
    karim(cv, 400, 1830, 1.30, expr="grin", arm_l=104, arm_r=96)
    sack(cv, 700, 1800, 150, 190, open_=True, flour=True)


PLATES = {"title": title_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = globals()[f"s{_i:02d}"]
PLATES["moral"] = moral_bg
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep73/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 73)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
