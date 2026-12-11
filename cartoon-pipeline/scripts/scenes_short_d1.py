#!/usr/bin/env python3
"""scenes_short_d1.py - «الزَّهرة اللي في الشَّارِع» (شورت يومي) - 5 plates.

1) زهرة عطشانة في الشارع والناس عدّت وسابت
2) يوسف بيسقيها من كوباية
3) كل يوم، وبقى عندها ورق أخضر
4) الشارع كله قعد في ضلّها
5) كارت المثل
"""
import math

import figures as F
import props as P
import scene_kit as K
from decor_lib import tree_simple
from paperart import hx, shade
from scenes_ep59 import village

SKY = [(0.0, hx("#D9E7E2")), (0.45, hx("#F0E3C2")), (1.0, hx("#E9D0A2"))]


def youssef(cv, x, y, s=1.55, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#E8E2CE"), vest=hx("#4E7A8C"))


def kid(cv, x, y, s=1.45, expr="happy", flip=False, arm_l=16, arm_r=20):
    F.boy(cv, x, y, s=s, expr=expr, flip=flip, arm_l=arm_l, arm_r=arm_r,
          dress=hx("#E2D6C0"), vest=hx("#A2664E"))


def wall(cv):
    lay = cv.layer((0, 1180, 1080, 1500))
    lay.rr((-20, 1200, 1100, 1500), 0, hx("#D9C6A2"))
    for i in range(4):
        lay.rr((-20, 1200 + i * 76, 1100, 1216 + i * 76), 0, hx("#CBB58F"))
    for i in range(8):
        bx = i * 150 + (40 if i % 2 else 0)
        lay.rr((bx, 1200, bx + 6, 1500), 0, hx("#CBB58F"))
    lay.rr((-20, 1174, 1100, 1214), 10, hx("#BFA983"))
    lay.wobble(amp=1.4, seed=11)
    cv.paste(lay, shadow=dict(dx=0, dy=10, blur=14, alpha=55))


def street(cv, sun_x=250, sun_y=420):
    village(cv, sun_x=sun_x, sun_y=sun_y)
    wall(cv)
    P.ground(cv, 1490, hx("#D3B57E"), amp=14, seed=21)


def plant(cv, x, y_base, kind="dry"):
    """زهرة: ناشفة / مسقيّة / بورق أخضر وفِلّة."""
    lay = cv.layer((x - 200, y_base - 420, x + 200, y_base + 30))
    lay.ell((x - 110, y_base - 26, x + 110, y_base + 16), hx("#A9855C") if kind == "dry"
            else hx("#7E6244"))
    if kind == "dry":
        lay.line([(x, y_base), (x - 10, y_base - 250)], 14, hx("#8A6E42"))
        for (dx, dy, w, h) in [(-78, -150, 62, 26), (74, -186, 58, 24), (-64, -232, 52, 22)]:
            lay.ell((x + dx - w, y_base + dy - h, x + dx + w, y_base + dy + h), hx("#B99A5E"))
        lay.ell((x - 34, y_base - 316, x + 26, y_base - 254), hx("#B08C4E"))
        lay.line([(x - 10, y_base - 250), (x - 4, y_base - 286)], 9, hx("#8A6E42"))
    elif kind == "wet":
        lay.line([(x, y_base), (x - 6, y_base - 260)], 15, hx("#5E7A3E"))
        for (dx, dy, w, h) in [(-82, -150, 64, 28), (78, -188, 60, 26), (-66, -230, 54, 24),
                               (62, -256, 46, 20)]:
            lay.ell((x + dx - w, y_base + dy - h, x + dx + w, y_base + dy + h), hx("#6F9A52"))
        lay.ell((x - 48, y_base - 330, x + 20, y_base - 262), hx("#7AA65A"))
        lay.ell((x - 30, y_base - 318, x + 4, y_base - 282), hx("#8FB86A"))
    else:
        lay.line([(x, y_base), (x - 4, y_base - 300)], 16, hx("#4F6E3C"))
        for (dx, dy, w, h) in [(-96, -180, 70, 30), (92, -212, 66, 28), (-84, -250, 60, 26),
                               (80, -282, 56, 24), (-52, -320, 46, 20)]:
            lay.ell((x + dx - w, y_base + dy - h, x + dx + w, y_base + dy + h), hx("#6F9A52"))
        for a in range(7):
            ang = a * 2 * math.pi / 7
            cx_, cy_ = x + math.cos(ang) * 44, y_base - 384 + math.sin(ang) * 44
            lay.ell((cx_ - 32, cy_ - 32, cx_ + 32, cy_ + 32), hx("#E2A0A8"))
        lay.ell((x - 24, y_base - 408, x + 24, y_base - 360), hx("#E8C766"))
    lay.wobble(amp=1.2, seed=27)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=52))


def cup(cv, x, y, s=1.0, colour=hx("#9ACBD6")):
    lay = cv.layer((x - 90 * s, y - 120 * s, x + 90 * s, y + 20 * s))
    lay.rr((x - 46 * s, y - 96 * s, x + 46 * s, y), 10 * s, colour)
    lay.rr((x - 38 * s, y - 88 * s, x + 38 * s, y - 62 * s), 6 * s, hx("#7FB6C4"))
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=10, alpha=50))


# ------------------------------------------------------------------ plates
def s01(cv):
    street(cv)
    plant(cv, 470, 1510, "dry")
    kid(cv, 210, 1840, 1.42, expr="happy", arm_l=20, arm_r=90)
    kid(cv, 830, 1850, 1.40, expr="happy", flip=True, arm_l=86, arm_r=18)


def s02(cv):
    street(cv)
    plant(cv, 470, 1510, "dry")
    youssef(cv, 720, 1850, 1.55, expr="happy", flip=True, arm_l=150, arm_r=20)
    cup(cv, 575, 1700, 1.25)


def s03(cv):
    street(cv, sun_x=300, sun_y=380)
    plant(cv, 470, 1510, "wet")
    youssef(cv, 710, 1850, 1.52, expr="grin", flip=True, arm_l=104, arm_r=24)


def big_tree(cv, x, y_base, h=980):
    """شجرة بجد: جذع وفروع وخمس مجموعات ورق."""
    lay = cv.layer((x - h * 0.75, y_base - h - 60, x + h * 0.75, y_base + 20))
    lay.poly([(x - 44, y_base), (x + 44, y_base), (x + 26, y_base - h * 0.62),
              (x - 26, y_base - h * 0.62)], hx("#7A5636"))
    for sd in (-1, 1):
        lay.line([(x, y_base - h * 0.44), (x + sd * h * 0.22, y_base - h * 0.60)], 16, hx("#7A5636"))
        lay.line([(x + sd * h * 0.18, y_base - h * 0.58), (x + sd * h * 0.30, y_base - h * 0.72)],
                 11, hx("#7A5636"))
    for (dx, dy, r, c) in [(0, -0.80, 210, "#5B8C63"), (-0.26, -0.68, 160, "#4A7A54"),
                           (0.26, -0.68, 160, "#4A7A54"), (-0.14, -0.92, 150, "#6E9A5C"),
                           (0.16, -0.94, 145, "#6E9A5C")]:
        lay.ell((x + dx * h - r, y_base + dy * h - r, x + dx * h + r, y_base + dy * h + r), hx(c))
    lay.wobble(amp=1.6, seed=13)
    cv.paste(lay, shadow=dict(dx=12, dy=18, blur=18, alpha=60))


def s04(cv):
    street(cv, sun_x=880, sun_y=380)
    big_tree(cv, 480, 1520, 900)
    youssef(cv, 250, 1850, 1.45, expr="happy", arm_l=20, arm_r=20)
    kid(cv, 810, 1855, 1.42, expr="happy", flip=True, arm_l=18, arm_r=18)


def s05(cv):
    cv.fill_grad([(0.0, hx("#FBF3E2")), (0.6, hx("#F7EAD2")), (1.0, hx("#EFDBBB"))])
    K._blobs(cv, [(180, 300, 240, "#F6E3C4"), (900, 420, 260, "#F3DDBC"),
                  (520, 1600, 340, "#EED4AE")], blur=70)
    K._glow(cv, 540, 950, 520, (255, 238, 205), 90, 110)
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#C99A5E") + (150,), width=max(2, int(4 * lay.R)))
    cv.paste(lay)
    plant(cv, 720, 1600, "green")
    youssef(cv, 360, 1850, 1.55, expr="grin", arm_l=104, arm_r=96)


PLATES = {"s01": s01, "s02": s02, "s03": s03, "s04": s04, "s05": s05}
ORDER = ["s01", "s02", "s03", "s04", "s05"]


def main():
    import argparse
    from paperart import Canvas
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/shorts/plates/d1")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 101)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.28)
        print("wrote", p)


if __name__ == "__main__":
    main()
