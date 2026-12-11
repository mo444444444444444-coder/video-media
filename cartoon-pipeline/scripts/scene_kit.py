#!/usr/bin/env python3
"""scene_kit.py - shared sets: the Nile village (exterior) and Salim's kitchen (interior)."""
import math

from PIL import ImageFilter

from paperart import hx, mix, shade
import props as P

WALL_D = [(0.0, hx("#F1D0A8")), (0.55, hx("#E6BA85")), (1.0, hx("#D6A26F"))]
WALL_N = [(0.0, hx("#3E5384")), (0.7, hx("#304164")), (1.0, hx("#253256"))]
FLOOR_D = hx("#A97A52")
FLOOR_N = hx("#4C3B42")
SKY_D = [(0.0, hx("#7FB2AE")), (0.40, hx("#EFC68F")), (0.62, hx("#F8DFAC")), (1.0, hx("#F2CE96"))]
SKY_N = [(0.0, hx("#1B2A4A")), (0.5, hx("#2C4470")), (1.0, hx("#3B5378"))]


def _blobs(cv, blobs, blur=55):
    lay = cv.layer((-20, -20, 1100, 1940))
    for (x, y, r, c) in blobs:
        lay.ell((x - r, y - r, x + r, y + r), hx(c))
    cv.paste(lay)
    cv.img = cv.img.filter(ImageFilter.GaussianBlur(blur))


def _glow(cv, x, y, r, colour, alpha, blur):
    lay = cv.layer((x - r * 2, y - r * 2, x + r * 2, y + r * 2))
    lay.ell((x - r, y - r, x + r, y + r), colour + (alpha,))
    cv.paste(lay)
    cv.img = cv.img.filter(ImageFilter.GaussianBlur(blur))


def village(cv, night=False, sun_x=250, sun_y=930, sun_r=105):
    cv.fill_grad(SKY_N if night else SKY_D)
    if night:
        P.moon(cv, sun_x, sun_y, sun_r * 0.8)
        for (x, y, r) in [(120, 420, 3), (300, 330, 2.4), (520, 520, 2.6), (760, 360, 3),
                          (880, 600, 2.2), (640, 260, 2.4), (200, 700, 2.2), (980, 300, 2.0)]:
            lay = cv.layer((x - 6, y - 6, x + 6, y + 6))
            lay.ell((x - r, y - r, x + r, y + r), (255, 250, 226))
            cv.paste(lay)
    else:
        _glow(cv, sun_x, sun_y, sun_r * 1.7, (255, 214, 150), 90, 90)
        P.sun(cv, sun_x, sun_y, sun_r, (248, 200, 118), glow=0.9)
        for (x, y, w) in [(180, 400, 210), (600, 320, 260), (430, 560, 150)]:
            lay = cv.layer((x - w, y - 60, x + w, y + 60))
            for k in range(3):
                lay.ell((x - w + k * w * 0.5, y - 26 + (k % 2) * 10,
                         x - w * 0.2 + k * w * 0.5, y + 26 + (k % 2) * 10),
                        (255, 248, 232, 120))
            cv.paste(lay)
        P.birds(cv, [(300, 250), (390, 200), (470, 268)], 0.9)

    P.hills(cv, (-30, 980, 1110, 1120), hx("#A9B48C") if not night else hx("#2B3F55"), amp=26, seed=4)
    P.hills(cv, (-30, 1040, 1110, 1140), hx("#8FA379") if not night else hx("#24344A"), amp=18, seed=7)
    P.water(cv, (-20, 1092, 1100, 1210),
            hx("#5E9AA0") if not night else hx("#20395C"),
            hx("#B7D8CE") if not night else hx("#43618C"), seed=5)
    P.boat(cv, 850, 1140, 110, (250, 244, 226) if not night else hx("#7C8DA6"),
           hx("#7A5233") if not night else hx("#1C2A38"))
    # far bank
    P.house(cv, 400, 1130, 300, 190, hx("#D8AE7C") if not night else hx("#2F4157"),
            hx("#B47C50") if not night else hx("#26364A"), seed=2)
    P.house(cv, 690, 1140, 230, 160, hx("#E0B98A") if not night else hx("#33465C"),
            hx("#BE8659") if not night else hx("#2A3B50"), seed=3)
    P.house(cv, 180, 1150, 190, 140, hx("#D3A878") if not night else hx("#2B3D52"),
            hx("#AC7449") if not night else hx("#233347"), seed=6)
    # ground
    P.ground(cv, 1205, hx("#E4C089") if not night else hx("#2A3B4C"), amp=14, seed=9)
    P.ground(cv, 1300, hx("#DCB47D") if not night else hx("#243346"), amp=12, seed=12)
    P.reeds(cv, 60, 1400, 260, hx("#6E8B58") if not night else hx("#1D3340"), seed=23)
    P.palm(cv, 130, 1330, 620, hx("#6E5136") if not night else hx("#1B2A38"),
           hx("#4E7C58") if not night else hx("#1F3A44"), seed=1)
    P.palm(cv, 950, 1350, 500, hx("#6E5136") if not night else hx("#1B2A38"),
           hx("#56875F") if not night else hx("#22404A"), seed=2)
    P.palm(cv, 320, 1280, 330, hx("#77583A") if not night else hx("#1B2A38"),
           hx("#5B8C63") if not night else hx("#234349"), seed=3)


def kitchen(cv, night=False, jar_present=True, jars=3, table_shift=0, doorway=True):
    cv.fill_grad(WALL_N if night else WALL_D)
    if not night:
        _blobs(cv, [(150, 260, 210, "#E9C08C"), (820, 200, 240, "#F2D2A2"),
                    (500, 760, 300, "#DFB07C"), (980, 900, 200, "#E7BE8E")], blur=60)
        _glow(cv, 790, 420, 300, (255, 226, 168), 85, 90)
    else:
        _blobs(cv, [(200, 300, 220, "#3A4E77"), (780, 240, 200, "#2A3A5A"),
                    (540, 820, 300, "#2B3A57")], blur=60)
        _glow(cv, 790, 420, 260, (150, 180, 235), 60, 90)

    # doorway (depth)
    if doorway:
        lay = cv.layer((-30, 620, 170, 1520))
        lay.poly([(-30, 1520), (-30, 780), (62, 690), (150, 780), (150, 1520)],
                 hx("#8A5C38") if not night else hx("#3A2F3C"))
        lay.poly([(0, 1520), (0, 810), (62, 740), (128, 810), (128, 1520)],
                 hx("#5E3D28") if not night else hx("#241E2C"))
        cv.paste(lay, shadow=dict(dx=6, dy=8, blur=16, alpha=60))

    # window
    if night:
        lay = cv.layer((660, 300, 920, 580))
        lay.rr((646, 286, 934, 594), 12, hx("#1B2637"))
        lay.rr((660, 300, 920, 580), 4, hx("#24365A"))
        lay.ell((752, 330, 832, 410), (246, 242, 222))
        lay.ell((782, 340, 822, 380), (226, 222, 202))
        lay.rr((786, 300, 794, 580), 3, hx("#1B2637"))
        lay.rr((660, 436, 920, 444), 3, hx("#1B2637"))
        cv.paste(lay)
        P.beam(cv, [(660, 320), (920, 320), (720, 1400), (330, 1400)], (190, 214, 255), 26)
    else:
        P.window(cv, (660, 300, 920, 580), night=False)
        P.beam(cv, [(660, 320), (920, 320), (760, 1430), (360, 1430)], (255, 230, 168), 34)

    # wall dressing
    lay = cv.layer((170, 350, 400, 600))
    lay.rr((190, 370, 380, 560), 8, hx("#C98A56") if not night else hx("#4A3B4A"))
    for i in range(4):
        lay.rr((200, 388 + i * 40, 370, 396 + i * 40), 3,
               hx("#B4764A") if not night else hx("#3E3242"))
    for i in range(-1, 8):
        lay.capsule((205 + i * 24, 556), (203 + i * 24, 588), 6,
                    hx("#E6CFA8") if not night else hx("#5A4A56"))
    lay.wobble(amp=1.0, seed=71)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=50))
    P.garlic(cv, 560, 300, 190, (238, 232, 216) if not night else (200, 198, 190))

    # shelf + small jars
    P.shelf(cv, 210, 560, 880, hx("#8E5F3C") if not night else hx("#3A3244"))
    for i in range(jars):
        xs = 280 + i * 105
        P.jar(cv, xs, 880, 118 + (i % 2) * 26, 84 + (i % 2) * 14,
              hx("#BE7A50") if not night else hx("#4B4256"))
    if not jar_present:
        lay = cv.layer((470, 850, 560, 890))
        lay.ell((478, 858, 552, 882), (255, 255, 255, 34))
        cv.paste(lay)

    # floor
    fy = 1500
    P.ground(cv, fy, FLOOR_D if not night else FLOOR_N, amp=8, seed=21)
    lay = cv.layer((-20, fy - 20, 1100, fy + 40))
    lay.rr((-20, fy - 6, 1100, fy + 26), 8, shade(FLOOR_D if not night else FLOOR_N, 0.86))
    cv.paste(lay)
    P.rug(cv, 545, 1700, 620, 150, hx("#A9503F") if not night else hx("#4A3242"),
          hx("#E2BE8C") if not night else hx("#6A5060"))
    P.basket(cv, 175, 1600, 130, 96, hx("#B8844E") if not night else hx("#4A3A46"),
             hx("#E2B46C") if not night else hx("#6A5546"))

    # table + the big oil jar
    tx = 800 + table_shift
    P.table(cv, tx, 1150, 330, 340, hx("#9A6B44") if not night else hx("#3B3143"))
    if jar_present:
        P.jar(cv, tx, 1148, 250, 200, hx("#BE7A50") if not night else hx("#4B4256"))
        lay = cv.layer((tx - 100, 1140, tx + 100, 1160))
        lay.ell((tx - 96, 1144, tx + 96, 1158), (250, 236, 208, 60))
        cv.paste(lay)
    return dict(table=(tx, 1150), shelf_y=880, floor_y=fy)
