#!/usr/bin/env python3
"""decor_lib.py - the decor library for «حكايات القرية».

Four more reusable sets (the other four live in scene_kit.py / scenes_ep03.py /
scenes_ep04.py):

  field()        حقل وقناة مية وبيادر        - wheat / corn / cotton
  forest_oasis() غابة وواحة                  - dense trees + pool
  kuttab()       الكُتّاب (فصل القرية)         - interior, shelves, low desks
  night_sky()    ليل وسماء نجوم               - village silhouette under stars

Every set draws in 1080x1920 coordinates and returns a dict of anchor points
(ground line, etc.) so scene code can place characters.

    python3 decor_lib.py --R 1.0 --out /tmp/decor
"""
import math

import props as P
import scene_kit as K
from paperart import Canvas, hx, mix, shade

SKY_DAY = [(0.0, hx("#8FC3B8")), (0.40, hx("#F2CE96")), (0.64, hx("#FBE5B6")), (1.0, hx("#F3D29C"))]
SKY_NIGHT = [(0.0, hx("#101A33")), (0.45, hx("#1B2A4A")), (0.78, hx("#33406B")), (1.0, hx("#5A5170"))]
SKY_DUSK = [(0.0, hx("#3B4A78")), (0.35, hx("#8A6E9A")), (0.62, hx("#E09A6E")), (1.0, hx("#F3C48C"))]
WALL = hx("#EFD6AE")
WALL_D = hx("#DDBC90")


def glow_local(cv, x, y, r, colour=(255, 236, 190), alpha=26):
    """halo that is blurred off-canvas, so it never softens the plate."""
    from PIL import Image as _I, ImageDraw as _D, ImageFilter as _F
    R = cv.R
    d = int(r * 4 * R)
    im = _I.new("RGBA", (d, d), (0, 0, 0, 0))
    dr = _D.Draw(im)
    for k in range(9, 0, -1):
        rr = d / 2 * k / 9
        dr.ellipse([d / 2 - rr, d / 2 - rr, d / 2 + rr, d / 2 + rr], fill=colour + (alpha,))
    im = im.filter(_F.GaussianBlur(d * 0.05))
    base = cv.img.convert("RGBA")
    base.alpha_composite(im, (int(x * R - d / 2), int(y * R - d / 2)))
    cv.img = base.convert(cv.img.mode)


def _stars(cv, pts, colour=(255, 250, 226)):
    for (x, y, r) in pts:
        lay = cv.layer((x - r - 6, y - r - 6, x + r + 6, y + r + 6))
        lay.ell((x - r, y - r, x + r, y + r), colour)
        lay.ell((x - r * 2.6, y - r * 2.6, x + r * 2.6, y + r * 2.6), colour + (60,))
        cv.paste(lay)


def _sun(cv, x, y, r, night=False):
    if night:
        P.moon(cv, x, y, r * 0.8)
    else:
        K._glow(cv, x, y, r * 1.8, (255, 214, 150), 95, 95)
        P.sun(cv, x, y, r, (248, 198, 112), glow=0.95)


# --------------------------------------------------------------------- field
def wheat_row(cv, y, x0, x1, n, h, colour, seed=3):
    lay = cv.layer((x0 - 40, y - h - 40, x1 + 40, y + 20))
    for i in range(n):
        x = x0 + i * (x1 - x0) / max(1, n - 1)
        hh = h * (0.75 + 0.25 * math.sin(i * 1.7 + seed))
        lean = math.sin(i * 0.9 + seed) * 12
        lay.capsule((x, y), (x + lean, y - hh), 5, shade(colour, 0.92))
        lay.ell((x + lean - 9, y - hh - 22, x + lean + 9, y - hh + 6), shade(colour, 1.1))
        lay.ell((x + lean - 6, y - hh - 30, x + lean + 6, y - hh - 12), shade(colour, 1.18))
    lay.wobble(amp=1.0, seed=seed)
    cv.paste(lay)


def scarecrow(cv, x, y_base, h=300, seed=5):
    lay = cv.layer((x - 140, y_base - h - 60, x + 140, y_base + 20))
    lay.rr((x - 8, y_base - h, x + 8, y_base), 6, hx("#8A6242"))
    lay.rr((x - 110, y_base - h * 0.72, x + 110, y_base - h * 0.66), 7, hx("#8A6242"))
    lay.poly([(x - 54, y_base - h * 0.86), (x + 54, y_base - h * 0.86),
              (x + 70, y_base - h * 0.40), (x - 70, y_base - h * 0.40)], hx("#C4795A"))
    lay.ell((x - 40, y_base - h - 16, x + 40, y_base - h + 48), hx("#D8C39C"))
    lay.ell((x - 44, y_base - h - 30, x + 44, y_base - h - 2), hx("#B9964E"))
    lay.rr((x - 44, y_base - h - 12, x + 44, y_base - h + 2), 6, hx("#A8843F"))
    lay.wobble(amp=1.3, seed=seed)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=80))


def field(cv, night=False, crop="wheat", sun_x=820, sun_y=420, sun_r=95, seed=5):
    cv.fill_grad(SKY_NIGHT if night else SKY_DAY)
    if night:
        _stars(cv, [(120, 380, 2.6), (330, 300, 2.2), (560, 430, 2.4), (900, 340, 2.6), (720, 240, 2)])
    _sun(cv, sun_x, sun_y, sun_r, night)
    P.birds(cv, [(300, 280), (380, 240), (460, 296)], 0.85)
    P.hills(cv, (-30, 1030, 1110, 1180), hx("#B9C094") if not night else hx("#26364A"), amp=22, seed=4)
    P.hills(cv, (-30, 1100, 1110, 1200), hx("#A3B07C") if not night else hx("#1F2E42"), amp=14, seed=7)
    P.palm(cv, 60, 1200, 300, hx("#6E5136"), hx("#4E7C58"), seed=4)
    P.house(cv, 930, 1205, 240, 190, hx("#DCB183") if not night else hx("#2F4157"),
            hx("#B57C50") if not night else hx("#26364A"), seed=2)
    col = {"wheat": hx("#D9B45E"), "corn": hx("#9BB35E"), "cotton": hx("#E4DECE")}.get(crop, hx("#D9B45E"))
    if night:
        col = shade(col, 0.45)
    P.ground(cv, 1210, hx("#C9A870") if not night else hx("#2A3B4C"), amp=12, seed=9)
    # rows receding
    for i, (yy, hh, nn) in enumerate([(1330, 120, 16), (1440, 150, 14), (1580, 190, 12)]):
        wheat_row(cv, yy, 40 - i * 10, 1040 + i * 10, nn, hh, col, seed=seed + i)
    P.water(cv, (660, 1358, 1100, 1408), hx("#5E9AA0") if not night else hx("#20395C"),
            hx("#B7D8CE") if not night else hx("#43618C"), seed=5)
    scarecrow(cv, 210, 1330, 300, seed=6)
    P.basket(cv, 120, 1700, 150, 104, hx("#B8844E") if not night else hx("#4A3A46"),
             hx("#E2B46C") if not night else hx("#6A5546"))
    P.jar(cv, 980, 1690, 120, 92, hx("#BE7A50") if not night else hx("#4B4256"))
    return dict(ground=1580)


# --------------------------------------------------------------- forest/oasis
def tree_simple(cv, x, y_base, h=520, leaf=("#5B8C63", "#4A7A54", "#6E9A5C"), trunk=hx("#6E5136"), seed=3):
    lay = cv.layer((x - h * 0.55, y_base - h - 80, x + h * 0.55, y_base + 20))
    lay.poly([(x - h * 0.05, y_base), (x + h * 0.05, y_base),
              (x + h * 0.03, y_base - h * 0.62), (x - h * 0.03, y_base - h * 0.62)], trunk)
    for sd in (-1, 1):
        lay.capsule((x, y_base - h * 0.5), (x + sd * h * 0.18, y_base - h * 0.72), h * 0.022, trunk)
    blobs = [(0, -0.74, 0.30), (-0.26, -0.66, 0.24), (0.26, -0.66, 0.24),
             (-0.13, -0.86, 0.22), (0.15, -0.88, 0.21)]
    for (dx, dy, r) in blobs:
        lay.ell((x + dx * h - r * h, y_base + dy * h - r * h * 0.8,
                 x + dx * h + r * h, y_base + dy * h + r * h * 0.8), leaf[1])
    for (dx, dy, r) in blobs:
        lay.ell((x + dx * h - r * h * 0.9, y_base + dy * h - r * h * 0.9,
                 x + dx * h + r * h * 0.85, y_base + dy * h + r * h * 0.5), leaf[0])
    for (dx, dy, r) in blobs[:3]:
        lay.ell((x + dx * h - r * h * 0.5, y_base + dy * h - r * h * 0.8,
                 x + dx * h + r * h * 0.2, y_base + dy * h - r * h * 0.15), leaf[2])
    lay.wobble(amp=1.2, seed=seed)
    cv.paste(lay, shadow=dict(dx=10, dy=14, blur=20, alpha=85))


def forest_oasis(cv, night=False, sun_x=780, sun_y=400, pool=True, seed=5):
    cv.fill_grad(SKY_NIGHT if night else SKY_DAY)
    if night:
        _stars(cv, [(140, 320, 2.4), (420, 260, 2.2), (700, 360, 2.6), (960, 300, 2.2)])
    _sun(cv, sun_x, sun_y, 88, night)
    # far canopy band
    lay = cv.layer((-30, 900, 1110, 1260))
    for i in range(9):
        x = -20 + i * 135
        r = 120 + (i % 3) * 26
        lay.ell((x - r, 1010 - r * 0.5, x + r, 1010 + r * 0.5),
                hx("#3F6A4C") if not night else hx("#1C3040"))
    cv.paste(lay)
    P.ground(cv, 1250, hx("#BFAE7A") if not night else hx("#26364A"), amp=12, seed=11)
    tree_simple(cv, 180, 1270, 560, seed=3)
    tree_simple(cv, 900, 1290, 620, seed=4)
    tree_simple(cv, 560, 1230, 430,
                leaf=(hx("#6E9A5C"), hx("#557E4A"), hx("#8CB46C")), seed=5)
    if pool:
        lay = cv.layer((160, 1400, 940, 1620))
        lay.ell((190, 1420, 910, 1580), hx("#5E9AA0") if not night else hx("#20395C"))
        lay.ell((240, 1440, 780, 1540), hx("#7FB6B0") if not night else hx("#2B4A6C"))
        lay.wobble(amp=1.4, seed=21)
        cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=60))
        for (x, y, hh) in [(180, 1620, 220), (260, 1640, 170), (820, 1630, 200), (900, 1650, 150)]:
            P.reeds(cv, x, y, hh, hx("#6E8B58") if not night else hx("#1D3340"), seed=int(x) % 90)
    P.ground(cv, 1640, hx("#B3A170") if not night else hx("#1F2E42"), amp=10, seed=13)
    for (gx, gs) in [(340, 1.0), (700, 0.8), (1000, 0.9), (100, 0.7)]:
        P.reeds(cv, gx, 1700, 120 * gs, hx("#7C9A5E") if not night else hx("#22343F"), seed=int(gx) % 77)
    return dict(ground=1640)


# -------------------------------------------------------------------- kuttab
def arch_window(cv, box, night=False):
    x0, y0, x1, y1 = box
    lay = cv.layer((x0 - 30, y0 - 40, x1 + 30, y1 + 30))
    lay.rr((x0 - 14, y0 - 14, x1 + 14, y1 + 14), 16, hx("#8A6242") if not night else hx("#3A3244"))
    lay.ell((x0, y0 - 6, x1, y0 + (x1 - x0)), hx("#2B3A57") if night else hx("#9FC6C0"))
    lay.rr((x0, y0 + (x1 - x0) * 0.4, x1, y1), 6, hx("#2B3A57") if night else hx("#B7D4CE"))
    lay.rr((x0 + (x1 - x0) / 2 - 5, y0, x0 + (x1 - x0) / 2 + 5, y1), 4,
           hx("#8A6242") if not night else hx("#3A3244"))
    lay.rr((x0, y0 + (y1 - y0) * 0.55, x1, y0 + (y1 - y0) * 0.55 + 9), 4,
           hx("#8A6242") if not night else hx("#3A3244"))
    lay.wobble(amp=1.1, seed=int(x0) % 191)
    cv.paste(lay, shadow=dict(dx=6, dy=9, blur=14, alpha=60))


def low_desk(cv, x, y_base, w=300, h=90, seed=3):
    lay = cv.layer((x - w, y_base - h - 30, x + w, y_base + 20))
    lay.poly([(x - w / 2, y_base - h), (x + w / 2, y_base - h),
              (x + w / 2 - 14, y_base), (x - w / 2 + 14, y_base)], hx("#A87B4E"))
    lay.rr((x - w / 2 + 8, y_base - h - 10, x + w / 2 - 8, y_base - h + 12), 6, hx("#C1935F"))
    lay.rr((x - w / 2 + 30, y_base - h - 4, x + w / 2 - 34, y_base - h + 8), 3, hx("#F2E6C8"))
    lay.wobble(amp=1.0, seed=seed)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=70))


def kuttab(cv, night=False, sun_x=800, sun_y=460, books=True, seed=5):
    cv.fill_grad([(0.0, WALL_D if not night else hx("#3A3A52")),
                  (0.55, WALL if not night else hx("#33334A")),
                  (1.0, shade(WALL, 1.04) if not night else hx("#2B2B42"))])
    if not night:
        K._blobs(cv, [(160, 280, 220, "#E9C08C"), (860, 240, 240, "#F2D2A2"),
                      (520, 800, 300, "#DFB07C")], blur=60)
    else:
        K._blobs(cv, [(200, 300, 220, "#3A4E77"), (820, 260, 200, "#2A3A5A")], blur=60)
    arch_window(cv, (700, 330, 900, 700), night)
    arch_window(cv, (180, 380, 330, 660), night)
    if not night:
        P.beam(cv, [(700, 350), (900, 350), (800, 1500), (420, 1500)], (255, 230, 168), 30)
    # book shelves
    if books:
        P.shelf(cv, 380, 660, 560, hx("#8E5F3C") if not night else hx("#3A3244"))
        for i in range(7):
            lay = cv.layer((390 + i * 38, 500, 420 + i * 38, 560))
            lay.rr((390 + i * 38, 500 + (i % 3) * 6, 420 + i * 38, 560),
                   3, [hx("#B9574A"), hx("#6C8FA8"), hx("#C9A24E"), hx("#7C9A5E")][i % 4]
                   if not night else hx("#4A4258"))
            cv.paste(lay, shadow=dict(dx=3, dy=6, blur=8, alpha=45))
    # floor + rug + desks
    fy = 1420
    P.ground(cv, fy, hx("#A97A52") if not night else hx("#3B3346"), amp=8, seed=21)
    P.rug(cv, 540, 1660, 620, 170, hx("#A9503F") if not night else hx("#4A3242"),
          hx("#E2BE8C") if not night else hx("#6A5060"))
    low_desk(cv, 330, 1520, 320, 96, seed=4)
    low_desk(cv, 760, 1560, 300, 90, seed=6)
    P.jar(cv, 980, 1450, 110, 84, hx("#BE7A50") if not night else hx("#4B4256"))
    P.lantern(cv, 130, 150, 175, glow=0.55)
    P.lantern(cv, 950, 150, 175, glow=0.55)
    return dict(ground=1520, floor_y=fy)


# ----------------------------------------------------------------- night sky
def night_sky(cv, moon_x=800, moon_y=420, rooftops=True, seed=5):
    cv.fill_grad(SKY_NIGHT)
    _stars(cv, [(90, 300, 2.6), (250, 380, 2.2), (400, 250, 3.0), (520, 470, 2.2),
                (640, 330, 2.4), (760, 560, 2.0), (880, 260, 2.8), (980, 470, 2.2),
                (180, 560, 2.0), (700, 180, 2.2), (330, 170, 2.0), (1010, 620, 2.0)])
    glow_local(cv, moon_x, moon_y, 200, (170, 190, 240), 26)
    P.moon(cv, moon_x, moon_y, 78)
    # hills + village silhouette
    P.hills(cv, (-30, 1080, 1110, 1240), hx("#1B2740"), amp=20, seed=4)
    lay = cv.layer((-30, 1050, 1110, 1300))
    for (x, w, hh) in [(90, 150, 120), (280, 120, 90), (470, 170, 140), (700, 130, 100),
                       (880, 160, 130), (1030, 110, 85)]:
        lay.rr((x, 1240 - hh, x + w, 1240), 6, hx("#131E33"))
        lay.poly([(x - 10, 1240 - hh), (x + w + 10, 1240 - hh),
                  (x + w / 2, 1240 - hh - 46)], hx("#0F1828"))
        lay.rr((x + w * 0.35, 1240 - hh + 30, x + w * 0.6, 1240 - hh + 66), 4, (255, 214, 140, 200))
    lay.wobble(amp=1.2, seed=31)
    cv.paste(lay)
    P.ground(cv, 1250, hx("#243346"), amp=10, seed=9)
    if rooftops:
        lay = cv.layer((-30, 1500, 1110, 1930))
        lay.rr((-30, 1560, 1110, 1930), 10, hx("#3A3244"))
        lay.rr((-30, 1520, 1110, 1570), 8, hx("#4A3F52"))
        for i in range(9):
            lay.rr((-30 + i * 130, 1480, -30 + i * 130 + 40, 1530), 6, hx("#554868"))
        cv.paste(lay, shadow=dict(dx=0, dy=-10, blur=18, alpha=70))
        P.lantern(cv, 880, 1430, 165, glow=0.75)
        P.jar(cv, 200, 1520, 120, 90, hx("#4B4256"))
    P.palm(cv, 60, 1300, 320, hx("#1B2A38"), hx("#1F3A44"), seed=4)
    P.palm(cv, 1000, 1310, 280, hx("#1B2A38"), hx("#22404A"), seed=6)
    return dict(ground=1250)


SETS = {"field": field, "forest_oasis": forest_oasis, "kuttab": kuttab, "night_sky": night_sky}


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/tmp/decor")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else list(SETS)
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 31)
        SETS[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.22 if n == "night_sky" else 0.3)
        print("wrote", p)


if __name__ == "__main__":
    main()
