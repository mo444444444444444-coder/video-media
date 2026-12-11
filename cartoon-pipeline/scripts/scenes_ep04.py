#!/usr/bin/env python3
"""scenes_ep04.py - «الأَمانَة» (حكايات القرية ٤) — plates.

New set for this episode: سوق القرية — wooden stalls with striped awnings,
crates of fruit, sacks, baskets, bolts of cloth, cobbled ground.
Same market, light changes across the episode: morning -> day -> sunset.
"""
import math

from PIL import Image, ImageDraw, ImageFilter

import figures as F
import props as P
import scene_kit as K
from paperart import Canvas, hx, mix, shade

SKY_DAY = [(0.0, hx("#8FC3B8")), (0.40, hx("#F2CE96")), (0.64, hx("#FBE5B6")), (1.0, hx("#F3D29C"))]
SKY_SET = [(0.0, hx("#5C6E9E")), (0.34, hx("#C98A6E")), (0.58, hx("#F0B472")), (1.0, hx("#F6CE93"))]
GROUND = hx("#D9B582")
GROUND_D = hx("#C39A66")
STONE = hx("#C9AC82")
WOOD = hx("#9A6B44")
WOOD_D = hx("#7A5233")
RED = hx("#C0654F")
CREAM = hx("#F0E2C4")
TEAL = hx("#5E8F92")
GOLD = (232, 186, 86)
SELLER_DRESS = hx("#DCD2BE")
SELLER_VEST = hx("#5E6E52")
SELLER_HAIR = (58, 44, 36)
SELLER_SKIN = (176, 122, 82)


def _dim(cv, alpha=45, colour=(40, 24, 14)):
    lay = cv.layer((-10, -10, 1090, 1930))
    lay.poly([(-10, -10), (1090, -10), (1090, 1930), (-10, 1930)], colour + (alpha,))
    cv.paste(lay)


def glow(cv, x, y, r, colour=(255, 236, 190), alpha=26):
    """soft local halo (blurred off-canvas so the plate keeps its edges)."""
    R = cv.R
    d = int(r * 4 * R)
    im = Image.new("RGBA", (d, d), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for k in range(9, 0, -1):
        rr = d / 2 * k / 9
        dr.ellipse([d / 2 - rr, d / 2 - rr, d / 2 + rr, d / 2 + rr], fill=colour + (alpha,))
    im = im.filter(ImageFilter.GaussianBlur(d * 0.05))
    base = cv.img.convert("RGBA")
    base.alpha_composite(im, (int(x * R - d / 2), int(y * R - d / 2)))
    cv.img = base.convert(cv.img.mode)


# ------------------------------------------------------------------ market bits
def crate(cv, x, y_top, w, h, fruit=(224, 138, 62), seed=3):
    lay = cv.layer((x - w / 2 - 20, y_top - 60, x + w / 2 + 20, y_top + h + 20))
    lay.rr((x - w / 2, y_top, x + w / 2, y_top + h), 6, WOOD)
    lay.rr((x - w / 2, y_top + h * 0.55, x + w / 2, y_top + h * 0.55 + 8), 3, WOOD_D)
    for i in range(3):
        fx = x - w / 2 + 14 + i * (w - 28) / 2.4
        for j in range(2):
            lay.ell((fx - 15, y_top - 20 - j * 16, fx + 15, y_top + 10 - j * 16), fruit)
            lay.ell((fx - 8, y_top - 16 - j * 16, fx + 2, y_top - 6 - j * 16), shade(fruit, 1.22))
    lay.wobble(amp=1.0, seed=seed)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=70))


def sack(cv, x, y_base, w, h, colour=(214, 196, 160), seed=5):
    lay = cv.layer((x - w, y_base - h - 20, x + w, y_base + 20))
    lay.ell((x - w / 2, y_base - h, x + w / 2, y_base), colour)
    lay.rr((x - w / 2 + 8, y_base - h - 16, x + w / 2 - 8, y_base - h + 22), 10, shade(colour, 0.92))
    lay.capsule((x - w / 2 + 10, y_base - h + 6), (x + w / 2 - 10, y_base - h + 6), 6, hx("#8E6B44"))
    lay.wobble(amp=1.2, seed=seed)
    cv.paste(lay, shadow=dict(dx=5, dy=8, blur=12, alpha=65))


def cloth_roll(cv, x, y_base, w, h, colour, seed=7):
    lay = cv.layer((x - w, y_base - h - 20, x + w, y_base + 20))
    lay.rr((x - w / 2, y_base - h, x + w / 2, y_base), 12, colour)
    lay.ell((x - w / 2 + 6, y_base - h + 6, x + w / 2 - 6, y_base - h + h * 0.5), shade(colour, 1.14))
    lay.rr((x - w / 2, y_base - h * 0.45, x + w / 2, y_base - h * 0.34), 4, shade(colour, 0.85))
    lay.wobble(amp=1.1, seed=seed)
    cv.paste(lay, shadow=dict(dx=5, dy=8, blur=12, alpha=60))


def stall(cv, x, y_base, w=340, h=430, c1=RED, c2=CREAM, fruit=(224, 138, 62), seed=3):
    """wooden stall: two posts, striped awning, counter with a crate."""
    top = y_base - h
    lay = cv.layer((x - w / 2 - 60, top - 80, x + w / 2 + 60, y_base + 30))
    for sd in (-1, 1):
        px = x + sd * (w / 2 - 18)
        lay.rr((px - 9, top + 40, px + 9, y_base), 6, WOOD_D)
    # awning
    n = 7
    for i in range(n):
        xa = x - w / 2 - 26 + i * (w + 52) / n
        xb = xa + (w + 52) / n
        lay.poly([(xa, top), (xb, top), (xb - 4, top + 96), (xa + 4, top + 96)],
                 c1 if i % 2 == 0 else c2)
    lay.rr((x - w / 2 - 30, top - 12, x + w / 2 + 30, top + 6), 6, shade(c1, 0.86))
    for i in range(n):          # scalloped edge
        xa = x - w / 2 - 26 + i * (w + 52) / n
        lay.ell((xa + 4 - 12, top + 82, xa + 4 + 26, top + 116),
                c1 if i % 2 == 0 else c2)
    # counter
    lay.rr((x - w / 2, y_base - 150, x + w / 2, y_base - 96), 8, WOOD)
    lay.rr((x - w / 2 - 8, y_base - 162, x + w / 2 + 8, y_base - 138), 6, shade(WOOD, 1.1))
    for i in range(3):
        lay.rr((x - w / 2 + 20 + i * 40, y_base - 96, x - w / 2 + 46 + i * 40, y_base - 20), 5,
               shade(WOOD_D, 0.95))
    lay.wobble(amp=1.2, seed=seed)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=18, alpha=80))
    crate(cv, x - w / 4, y_base - 168, w * 0.42, 74, fruit, seed + 1)
    crate(cv, x + w / 4, y_base - 168, w * 0.42, 74, shade(fruit, 0.9), seed + 2)


def bag(cv, x, y, s=1.0, open_top=True):
    """small cloth pouch with coins."""
    lay = cv.layer((x - 70 * s, y - 90 * s, x + 70 * s, y + 40 * s))
    lay.ell((x - 34 * s, y - 46 * s, x + 34 * s, y + 26 * s), hx("#C9A468"))
    lay.poly([(x - 22 * s, y - 44 * s), (x + 22 * s, y - 44 * s),
              (x + 12 * s, y - 74 * s), (x - 12 * s, y - 74 * s)], hx("#B08F55"))
    lay.capsule((x - 14 * s, y - 66 * s), (x + 14 * s, y - 66 * s), 5 * s, hx("#8B6B3E"))
    for (dx, dy) in [(-10, -74), (2, -80), (12, -72)]:
        lay.ell((x + dx * s - 9 * s, y + dy * s - 9 * s, x + dx * s + 9 * s, y + dy * s + 9 * s), GOLD)
    lay.ell((x - 20 * s, y - 30 * s, x - 6 * s, y - 6 * s), hx("#DDBD86"))
    lay.wobble(amp=0.9, seed=int(x) % 211)
    cv.paste(lay, shadow=dict(dx=4, dy=8, blur=10, alpha=60))


def coins(cv, x, y, n=3, s=1.0):
    lay = cv.layer((x - 80, y - 40, x + 80, y + 40))
    for i in range(n):
        cx = x + (i - 1) * 26 * s
        cy = y + (i % 2) * 8 * s
        lay.ell((cx - 13 * s, cy - 6 * s, cx + 13 * s, cy + 6 * s), GOLD)
        lay.ell((cx - 7 * s, cy - 4 * s, cx + 3 * s, cy + 1 * s), shade(GOLD, 1.25))
    cv.paste(lay, shadow=dict(dx=2, dy=4, blur=6, alpha=45))


def seller(cv, x, y, s=1.0, arm_l=12, arm_r=12, expr="happy", flip=False, shadow=True):
    """the fruit seller: same rig as Salim, taller, with a cap and a moustache."""
    F.boy(cv, x, y, s=s, arm_l=arm_l, arm_r=arm_r, expr=expr, flip=flip,
          shadow=shadow, dress=SELLER_DRESS, vest=SELLER_VEST,
          hair=SELLER_HAIR, skin=SELLER_SKIN)
    f = -1 if flip else 1
    by = y
    cx = x
    hy = by - 250 * s
    lay = cv.layer((cx - 90 * s, hy - 120 * s, cx + 90 * s, hy + 80 * s))
    # skull cap
    lay.ell((cx - 48 * s, hy - 84 * s, cx + 48 * s, hy - 34 * s), hx("#EDE2C8"))
    lay.rr((cx - 50 * s, hy - 56 * s, cx + 50 * s, hy - 40 * s), 8 * s, hx("#D9C9A6"))
    # moustache
    lay.capsule((cx - 20 * s, hy + 26 * s), (cx + 20 * s, hy + 26 * s), 6 * s, SELLER_HAIR)
    lay.wobble(amp=0.9, seed=int(abs(x)) % 187)
    cv.paste(lay)


def granny_panel(cv, cx, cy, r=250):
    """paper circle with granny inside — used for the remembered words."""
    lay = cv.layer((cx - r - 40, cy - r - 40, cx + r + 40, cy + r + 40))
    lay.ell((cx - r, cy - r, cx + r, cy + r), hx("#FBF0D8"))
    lay.ell((cx - r + 16, cy - r + 16, cx + r - 16, cy + r - 16), hx("#F3E3C2"))
    lay.wobble(amp=1.4, seed=83)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=20, alpha=70))
    F.granny(cv, cx, cy + r * 0.72, s=r / 330.0 * 1.25, expr="happy", arm_l=22, arm_r=26)


def market(cv, tone="day", sun_x=820, sun_y=430, sun_r=95, stalls=True, seed=5, crowd=0):
    sky = SKY_SET if tone == "sunset" else SKY_DAY
    cv.fill_grad(sky)
    if tone == "sunset":
        glow(cv, sun_x, sun_y, sun_r * 2.2, (255, 190, 130), 30)
        P.sun(cv, sun_x, sun_y, sun_r, (247, 176, 96), glow=0.9)
    else:
        K._glow(cv, sun_x, sun_y, sun_r * 1.8, (255, 214, 150), 95, 95)
        P.sun(cv, sun_x, sun_y, sun_r, (248, 198, 112), glow=0.95)
        for (x, y, w) in [(200, 300, 200), (640, 240, 230)]:
            lay = cv.layer((x - w, y - 60, x + w, y + 60))
            for k in range(3):
                lay.ell((x - w + k * w * 0.5, y - 26 + (k % 2) * 12,
                         x - w * 0.2 + k * w * 0.5, y + 26 + (k % 2) * 12), (255, 249, 236, 110))
            cv.paste(lay)
        P.birds(cv, [(470, 290), (552, 250), (630, 300)], 0.8)

    # far side of the market: low houses + palms
    P.hills(cv, (-30, 1070, 1110, 1200), hx("#B9C094"), amp=16, seed=4)
    P.palm(cv, 70, 1210, 300, hx("#6E5136"), hx("#4E7C58"), seed=4)
    P.palm(cv, 1020, 1220, 280, hx("#6E5136"), hx("#56875F"), seed=6)
    P.house(cv, 210, 1215, 260, 200, hx("#DCB183"), hx("#B57C50"), seed=2)
    P.house(cv, 900, 1220, 240, 180, hx("#D6A878"), hx("#AC7449"), seed=3)

    P.ground(cv, 1230, GROUND if tone != "sunset" else mix(GROUND, hx("#E0A878"), 0.35), amp=10, seed=11)
    P.ground(cv, 1520, GROUND_D if tone != "sunset" else mix(GROUND_D, hx("#C88A62"), 0.4), amp=8, seed=13)
    # cobbles
    lay = cv.layer((-20, 1250, 1100, 1900))
    for row in range(6):
        yy = 1300 + row * 92
        for k in range(9):
            xx = 40 + k * 128 + (row % 2) * 64
            rw = 46 + (row % 3) * 8
            lay.ell((xx - rw, yy - 13, xx + rw, yy + 13), STONE + (150,))
    lay.wobble(amp=1.2, seed=31)
    cv.paste(lay)

    if stalls:
        stall(cv, 190, 1250, 330, 420, RED, CREAM, (224, 138, 62), seed=3)
        stall(cv, 880, 1258, 330, 420, TEAL, CREAM, (198, 76, 58), seed=6)
    sack(cv, 400, 1330, 70, 120, seed=9)
    sack(cv, 470, 1340, 58, 100, (196, 168, 122), seed=10)
    cloth_roll(cv, 700, 1330, 96, 150, hx("#B9574A"), seed=7)
    cloth_roll(cv, 770, 1336, 80, 130, hx("#6C8FA8"), seed=8)
    P.basket(cv, 960, 1700, 140, 100, hx("#B8844E"), hx("#E2B46C"))
    P.jar(cv, 108, 1640, 120, 90, hx("#BE7A50"))
    P.rug(cv, 600, 1720, 560, 140, hx("#A9503F"), hx("#E2BE8C"))
    if tone == "sunset":
        _dim(cv, 34, (60, 24, 10))
    return dict(ground=1520)


# ------------------------------------------------------------------ scenes
def s01(cv):
    market(cv, "day", sun_x=840, sun_y=420)
    coins(cv, 760, 1590, 3, 1.15)
    bag(cv, 700, 1555, 1.30)
    F.boy(cv, 400, 1525, s=1.60, expr="worried", arm_l=52, arm_r=60)


def s02(cv):
    market(cv, "day", sun_x=200, sun_y=430)
    bag(cv, 600, 1400, 1.0)
    F.boy(cv, 640, 1520, s=1.56, expr="worried", arm_l=92, arm_r=86, head_tilt=6)


def s03(cv):
    market(cv, "day", sun_x=860, sun_y=400, stalls=False)
    granny_panel(cv, 700, 880, 235)
    F.boy(cv, 380, 1530, s=1.58, expr="sad", arm_l=20, arm_r=24)


def s04(cv):
    market(cv, "day", sun_x=820, sun_y=440)
    F.boy(cv, 360, 1530, s=1.52, expr="happy", arm_l=78, arm_r=66)
    bag(cv, 300, 1400, 0.85)
    seller(cv, 830, 1490, s=1.60, expr="sad", arm_l=16, arm_r=20, flip=True)


def s05(cv):
    market(cv, "day", sun_x=780, sun_y=420)
    F.boy(cv, 380, 1520, s=1.52, expr="happy", arm_l=104, arm_r=96)
    bag(cv, 470, 1420, 0.8)
    seller(cv, 800, 1490, s=1.60, expr="shock", arm_l=112, arm_r=104, flip=True)


def s06(cv):
    market(cv, "day", sun_x=760, sun_y=430)
    F.boy(cv, 380, 1520, s=1.50, expr="grin", arm_l=96, arm_r=100)
    seller(cv, 820, 1490, s=1.58, expr="grin", arm_l=88, arm_r=96, flip=True)
    P.basket(cv, 520, 1450, 130, 96, hx("#B8844E"), hx("#E2B46C"))


def s07(cv):
    market(cv, "sunset", sun_x=860, sun_y=430)
    F.boy(cv, 400, 1520, s=1.52, expr="happy", arm_l=100, arm_r=94)
    P.basket(cv, 540, 1450, 128, 94, hx("#B8844E"), hx("#E2B46C"))
    seller(cv, 820, 1490, s=1.56, expr="happy", arm_l=24, arm_r=30, flip=True)


def s08(cv):
    market(cv, "sunset", sun_x=180, sun_y=410, sun_r=80)
    F.granny(cv, 380, 1520, s=1.62, expr="happy", arm_l=24, arm_r=30)
    F.boy(cv, 700, 1525, s=1.46, expr="happy", arm_l=106, arm_r=106)
    P.basket(cv, 880, 1470, 118, 88, hx("#B8844E"), hx("#E2B46C"))


def title_bg(cv):
    market(cv, "day", sun_x=830, sun_y=430)
    bag(cv, 880, 1560, 1.05)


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
    P.lantern(cv, 132, 150, 175, glow=0.5)
    P.lantern(cv, 948, 150, 175, glow=0.5)
    # little market still-life along the bottom
    cloth_roll(cv, 190, 1850, 90, 150, hx("#B9574A"), seed=17)
    cloth_roll(cv, 300, 1856, 74, 130, hx("#6C8FA8"), seed=18)
    bag(cv, 470, 1830, 1.15)
    P.basket(cv, 700, 1850, 150, 104, hx("#B8844E"), hx("#E2B46C"))
    P.jar(cv, 890, 1840, 120, 92, hx("#BE7A50"))
    for gx in (120, 1000):
        glow(cv, gx, 1830, 70, (255, 240, 200), 20)
    lay = cv.layer((60, 1830, 1040, 1900))
    lay.line([(80, 1880), (300, 1866), (620, 1878), (1010, 1862)], 12, hx("#8E6B44"))
    lay.wobble(amp=1.0, seed=65)
    cv.paste(lay)


PLATES = {"title": title_bg, "s01": s01, "s02": s02, "s03": s03, "s04": s04,
          "s05": s05, "s06": s06, "s07": s07, "s08": s08, "moral": moral_bg}
ORDER = ["title", "s01", "s02", "s03", "s04", "s05", "s06", "s07", "s08", "moral"]


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep04/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 21)
        PLATES[n](cv)
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=1.0, vig=0.16 if n in ("s07", "s08") else 0.3)
        print("wrote", p)


if __name__ == "__main__":
    main()
