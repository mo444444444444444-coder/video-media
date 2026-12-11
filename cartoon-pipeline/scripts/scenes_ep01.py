#!/usr/bin/env python3
"""scenes_ep01.py - the 10 paper-cutout plates for episode 1: الجَرَّة المكسورة."""
import math
import sys

import figures as F
import props as P
import scene_kit as K
from paperart import Canvas, hx, mix, shade


def _dim(cv, alpha=95, colour=(28, 20, 16)):
    lay = cv.layer((-10, -10, 1090, 1930))
    lay.poly([(-10, -10), (1090, -10), (1090, 1930), (-10, 1930)], colour + (alpha,))
    cv.paste(lay)


def _hearts(cv, x, y, s=1.0, colour=(206, 92, 96)):
    lay = cv.layer((x - 200 * s, y - 120 * s, x + 200 * s, y + 120 * s))
    for i, (dx, dy, k) in enumerate([(0, 0, 1.0), (-70, 40, 0.65), (66, 46, 0.55)]):
        hx_, hy_ = x + dx * s, y + dy * s
        r = 26 * s * k
        lay.ell((hx_ - r, hy_ - r * 1.2, hx_, hy_ + r * 0.2), colour)
        lay.ell((hx_, hy_ - r * 1.2, hx_ + r, hy_ + r * 0.2), colour)
        lay.poly([(hx_ - r * 0.95, hy_ - r * 0.1), (hx_ + r * 0.95, hy_ - r * 0.1),
                  (hx_, hy_ + r * 1.15)], colour)
    lay.wobble(amp=1.0, seed=int(x) % 313)
    cv.paste(lay)


# ------------------------------------------------------------------ plates
def title_bg(cv):
    K.village(cv, sun_x=250, sun_y=980, sun_r=118)


def s01(cv):
    """قرية على النيل، سليم بيجري بالكورة."""
    K.village(cv, sun_x=760, sun_y=880, sun_r=110)
    P.dust(cv, 250, 1560, 46, seed=31)
    P.ball(cv, 480, 1430, 46)
    F.boy(cv, 330, 1580, s=1.35, expr="grin", arm_l=78, arm_r=58)


def s02(cv):
    """جوه المطبخ، بيلعب بالكورة جنب جرة الزيت."""
    K.kitchen(cv)
    F.boy(cv, 470, 1490, s=1.95, expr="grin", arm_l=128, arm_r=152)
    P.ball(cv, 706, 812, 54)
    P.dust(cv, 340, 1480, 40, seed=33)


def s03(cv):
    """الكورة تخبط الجرة وتكسرها."""
    k = K.kitchen(cv, jar_present=False)
    tx, ty = k["table"]
    jar = P.jar(cv, tx, ty, 250, 200, dry=True)
    cv.paste_rotated(jar, -42, (tx, ty), shadow=dict(dx=6, dy=12, blur=12, alpha=55))
    P.oil(cv, tx - 40, ty - 10, 300, 120, seed=41)
    P.oil(cv, tx - 120, 1520, 340, 90, seed=43)
    P.shards(cv, tx - 90, 1400, 4, 34, seed=45)
    P.speedlines(cv, tx - 30, ty - 190, 6, 150, seed=47)
    P.ball(cv, 610, 1130, 52)
    F.boy(cv, 400, 1490, s=1.85, expr="scared", arm_l=126, arm_r=138)


def s04(cv):
    """حامل الشقفة وخايف."""
    K.kitchen(cv, jar_present=False)
    _dim(cv, 42)
    P.oil(cv, 720, 1552, 230, 62, seed=51)
    F.boy(cv, 450, 1520, s=1.72, expr="worried", arm_l=34, arm_r=22, flip=True)
    P.shards(cv, 566, 1402, 2, 26, seed=53)


def s05(cv):
    """الجدة بتسأل: فين الجرة؟"""
    K.kitchen(cv, jar_present=False, jars=2)
    F.granny(cv, 780, 1500, s=1.85, expr="worried", arm_r=78, arm_l=22, flip=True)
    F.boy(cv, 320, 1510, s=1.62, expr="worried", arm_l=14, arm_r=14, flip=True)
    P.oil(cv, 690, 1560, 200, 56, seed=55)


def s06(cv):
    """بالليل، مش قادر ينام."""
    K.kitchen(cv, night=True, jar_present=False, jars=2)
    K._glow(cv, 330, 560, 96, (255, 206, 138), 40, 50)
    P.lantern(cv, 330, 470, 120, glow=0.7)
    K._glow(cv, 545, 1150, 220, (130, 160, 215), 26, 90)
    K._glow(cv, 545, 1420, 230, (255, 214, 160), 34, 70)

    lay = cv.layer((260, 1020, 830, 1620))
    lay.rr((300, 1082, 790, 1226), 18, hx("#5A4630"))
    lay.rr((286, 1190, 804, 1570), 16, hx("#6B5138"))
    lay.rr((330, 1150, 700, 1258), 22, (238, 232, 216))
    cv.paste(lay, shadow=dict(dx=7, dy=10, blur=16, alpha=65))
    F.boy(cv, 545, 1580, s=1.60, expr="worried", arm_l=16, arm_r=16)
    lay = cv.layer((300, 1240, 800, 1600))
    lay.rr((330, 1292, 762, 1540), 28, hx("#5E8C7A"))
    lay.rr((330, 1292, 762, 1348), 28, hx("#729F8B"))
    for i in range(3):
        lay.ell((410 + i * 118, 1372, 472 + i * 118, 1416), hx("#82B29A"))
    lay.rr((308, 1530, 784, 1574), 12, hx("#4E7767"))
    lay.wobble(amp=1.0, seed=57)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=55))


def s07(cv):
    """بيقدم الشقفة ويعتذر."""
    K.kitchen(cv, jar_present=False, jars=2)
    P.lantern(cv, 920, 430, 100, glow=0.55)
    F.granny(cv, 790, 1500, s=1.8, expr="happy", arm_l=34, arm_r=44, flip=True)
    F.boy(cv, 350, 1510, s=1.68, expr="sorry", arm_l=86, arm_r=80)
    P.shards(cv, 470, 1330, 2, 24, seed=59)


def s08(cv):
    """حضن، والعبرة."""
    K.kitchen(cv, jar_present=False, jars=3)
    P.lantern(cv, 930, 430, 96, glow=0.5)
    F.granny(cv, 560, 1510, s=1.9, expr="happy", arm_l=74, arm_r=74)
    F.boy(cv, 610, 1490, s=1.36, expr="happy", arm_l=104, arm_r=104)
    _hearts(cv, 790, 800, 1.1)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#FBF3E2")), (0.6, hx("#F7EAD2")), (1.0, hx("#EFDBBB"))])
    K._blobs(cv, [(180, 300, 240, "#F6E3C4"), (900, 420, 260, "#F3DDBC"),
                  (520, 1600, 340, "#EED4AE"), (1000, 1400, 200, "#F2DFC0")], blur=70)
    K._glow(cv, 540, 950, 520, (255, 238, 205), 90, 110)
    # decorative border
    lay = cv.layer((0, 0, 1080, 1920))
    lay.rr((46, 46, 1034, 1874), 34, (0, 0, 0, 0))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#C99A5E") + (150,),
                                width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#C99A5E"))
    cv.paste(lay)
    P.lantern(cv, 132, 150, 175, glow=0.5)
    P.lantern(cv, 948, 150, 175, glow=0.5)
    # olive branch along the bottom
    lay = cv.layer((100, 1450, 980, 1900))
    lay.line([(120, 1840), (400, 1720), (700, 1790), (960, 1690)], 13, hx("#6E8B5A"))
    for i in range(11):
        t = i / 10.0
        x = 140 + t * 790
        y = 1830 - math.sin(t * 3.1) * 100
        lay.ell((x - 30, y - 13, x + 30, y + 13), hx("#7FA067"))
        lay.ell((x - 24, y + 8, x + 24, y + 32), hx("#688A54"))
    lay.wobble(amp=1.1, seed=61)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=40))


PLATES = {
    "title": title_bg, "s01": s01, "s02": s02, "s03": s03, "s04": s04,
    "s05": s05, "s06": s06, "s07": s07, "s08": s08, "moral": moral_bg,
}
ORDER = ["title", "s01", "s02", "s03", "s04", "s05", "s06", "s07", "s08", "moral"]


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep01/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 1)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.16 if n == "s06" else 0.3)
        print("wrote", p)


if __name__ == "__main__":
    main()
