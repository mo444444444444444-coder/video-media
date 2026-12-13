#!/usr/bin/env python3
"""scenes_ep29.py - «الجَرَّةُ وَالعَجَلَة» - 3 new decors (potter's yard / clay bank /
potter's shed) plus the approved interior room.

House rules in force:
  * no bird arcs or stray marks in the sky - the sun is a clean halo disc
  * trees only at the frame edges, tall, never behind a figure
  * the caption band (1480-1800) never cuts a body: outdoor feet on GROUND,
    indoor feet at y=1450 or higher
"""
import math
import random

import rig
import props as P
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _housefront, _palms, room

SALIM = dict(kind="boy", s=1.34)
RASHID = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#3E4A5E"), vest=hx("#4A3A2A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))

CLAY = (186, 118, 84)
CLAY_D = (150, 92, 64)
CLAY_L = (208, 148, 108)


# ---------------------------------------------------------------- props
def _wheel(cv, x, base, wet=True):
    """Potter's wheel: stone disc on a low post, a wet clay mound on top."""
    P._ground_shadow(cv, x, base, 118, 15, strength=0.9)
    lay = cv.layer((x - 240, base - 330, x + 240, base + 40))
    lay.rr((x - 26, base - 118, x + 26, base - 6), 8, (132, 100, 72))
    lay.ell((x - 118, base - 150, x + 118, base - 96), (156, 148, 136))
    lay.ell((x - 96, base - 144, x + 96, base - 104), (176, 168, 154))
    if wet:
        lay.ell((x - 62, base - 232, x + 62, base - 132), CLAY)
        lay.ell((x - 44, base - 224, x + 44, base - 150), CLAY_L)
    cv.paste(lay)


def _pot(cv, x, base, h=150, w=110, col=CLAY, broken=False):
    """A clay jar: body, shoulder, neck, rim."""
    P._ground_shadow(cv, x, base, w * 0.82, 12, strength=0.85)
    lay = cv.layer((x - w, base - h - 40, x + w, base + 30))
    lay.ell((x - w / 2, base - h, x + w / 2, base), col)
    lay.rr((x - w / 2 + 6, base - h * 0.86, x + w / 2 - 6, base - h * 0.30), 8, col)
    lay.rr((x - w * 0.22, base - h - 22, x + w * 0.22, base - h * 0.72), 6, col)
    lay.rr((x - w * 0.30, base - h - 28, x + w * 0.30, base - h - 12), 5,
           tuple(min(255, c + 22) for c in col))
    if broken:
        lay.line([(x - 6, base - h * 0.9), (x + 10, base - h * 0.55), (x - 4, base - h * 0.2)],
                 5, (78, 52, 40))
    cv.paste(lay)


def _rack(cv, x, base, w=260, h=210, pots=3):
    """Drying rack: two posts, a plank, jars standing on it."""
    P._ground_shadow(cv, x, base, w * 0.75, 12, strength=0.85)
    lay = cv.layer((x - w, base - h - 120, x + w, base + 26))
    lay.rr((x - w / 2, base - h, x - w / 2 + 16, base), 6, (132, 100, 72))
    lay.rr((x + w / 2 - 16, base - h, x + w / 2, base), 6, (132, 100, 72))
    lay.rr((x - w / 2 - 10, base - h - 14, x + w / 2 + 10, base - h + 6), 5, (150, 114, 82))
    cv.paste(lay)
    for k in range(pots):
        px = x - w / 2 + 52 + k * ((w - 104) / max(1, pots - 1))
        _pot(cv, px, base - h - 8, h=104, w=64)


def _kiln(cv, x, base, lit=True):
    P._ground_shadow(cv, x, base, 140, 18, strength=0.95)
    lay = cv.layer((x - 250, base - 420, x + 250, base + 40))
    lay.rr((x - 124, base - 120, x + 124, base - 4), 12, (150, 108, 78))
    lay.ell((x - 124, base - 262, x + 124, base - 88), (172, 116, 84))
    lay.ell((x - 92, base - 246, x + 92, base - 116), (190, 136, 98))
    lay.ell((x - 44, base - 150, x + 44, base - 96), (46, 32, 26))
    if lit:
        for k in range(5):
            rr = 76 - k * 12
            f = (k / 4.0) ** 1.3
            c = tuple(int((250, 170, 96)[i] * (1 - f) + 255 * f) for i in range(3))
            lay.ell((x - rr, base - 128 - rr * 0.8, x + rr, base - 128 + rr * 0.8), c)
    for k in range(4):
        bx = x - 84 + k * 56
        lay.rr((bx - 18, base - 112, bx + 18, base - 10), 4,
               (160, 116, 86) if k % 2 else (136, 94, 68))
    cv.paste(lay)


def _basket(cv, x, base, w=110, h=86, col=(196, 166, 112)):
    P._ground_shadow(cv, x, base, w * 0.8, 10, strength=0.8)
    lay = cv.layer((x - w, base - h - 30, x + w, base + 26))
    lay.rr((x - w / 2, base - h, x + w / 2, base), 10, col)
    for k in range(3):
        lay.rr((x - w / 2 + 6, base - h + 18 + k * 22, x + w / 2 - 6, base - h + 30 + k * 22), 4,
               tuple(max(0, c - 30) for c in col))
    lay.rr((x - w / 2 - 4, base - h - 10, x + w / 2 + 4, base - h + 4), 6,
           tuple(max(0, c - 44) for c in col))
    cv.paste(lay)


def _spade(cv, x, base, h=250):
    P._ground_shadow(cv, x, base, 55, 10, strength=0.8)
    lay = cv.layer((x - 90, base - h - 40, x + 90, base + 26))
    lay.rr((x - 8, base - h, x + 8, base - 40), 5, (150, 114, 82))
    lay.rr((x - 34, base - 52, x + 34, base), 8, (172, 176, 180))
    cv.paste(lay)


# ---------------------------------------------------------------- decors
def potter_yard():
    """Rashid's yard: the wheel, drying racks, the kiln and stacked jars."""
    cv = Canvas(R=2.0, seed=601)
    cv.fill_grad([(0.0, hx("#BFD3DC")), (0.30, hx("#E2E4D2")), (0.56, hx("#F3E4C4")),
                  (0.78, hx("#EFD6AC")), (1.0, hx("#D8BE96"))])
    _sun(cv, 300, 430, 84, (250, 214, 156))
    _hills(cv, (178, 186, 176), y=1010, h=180, seed=603)
    _housefront(cv, -60, 420, 1040, col=(206, 172, 132), door=150)
    _wall(cv, WALL_TOP + 60, GROUND + 10, (192, 156, 116), cap=(164, 130, 94), x0=430, x1=700)
    _kiln(cv, 930, GROUND - 4, lit=True)
    _wheel(cv, 470, GROUND - 4)
    _rack(cv, 730, GROUND - 6, w=250, h=190, pots=3)
    _pot(cv, 200, GROUND - 6, h=170, w=120)
    _pot(cv, 300, GROUND - 6, h=120, w=86)
    _basket(cv, 620, GROUND - 6, w=96, h=78)
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=605)
    _stones(cv, GROUND - 50, GROUND + 6, 6, seed=607)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(36, 104), seed=609)
    return cv.img


def clay_pit():
    """The clay bank at the edge of the valley: strata, spade, baskets, a cart."""
    cv = Canvas(R=2.0, seed=611)
    cv.fill_grad([(0.0, hx("#C4D6DE")), (0.32, hx("#E4E6D4")), (0.58, hx("#F2E2C0")),
                  (0.80, hx("#EBD2A6")), (1.0, hx("#D2B78C"))])
    _sun(cv, 300, 430, 84, (250, 214, 156))
    _hills(cv, (170, 172, 158), y=980, h=200, seed=613)
    # clay bank: stacked strata filling the middle band
    lay = cv.layer((-40, 860, 1140, GROUND + 60))
    lay.rr((-40, 900, 1140, GROUND + 20), 0, (170, 112, 80))
    for k in range(4):
        lay.rr((-40, 920 + k * 110, 1140, 960 + k * 110), 0,
               (186, 126, 92) if k % 2 else (156, 100, 72))
    lay.rr((120, 830, 700, 940), 60, (196, 138, 100))     # a cut face
    cv.paste(lay)
    _spade(cv, 300, GROUND - 40, h=240)
    _basket(cv, 470, GROUND - 6, w=104, h=84)
    _basket(cv, 560, GROUND - 6, w=84, h=70)
    _pot(cv, 880, GROUND - 6, h=140, w=100)
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=615)
    _stones(cv, GROUND - 40, GROUND + 20, 10, seed=617)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=16, h=(34, 92), seed=619)
    return cv.img


def potter_shed():
    """Inside the shed: shelves of finished jars, the wheel, a water jar, a lantern."""
    cv = Canvas(R=2.0, seed=621)
    cv.fill_grad([(0.0, hx("#4A3A2E")), (0.36, hx("#6E5540")), (0.68, hx("#8A6A4C")),
                  (1.0, hx("#9A7854"))])
    lay = cv.layer((-40, 300, 1140, GROUND + 60))
    lay.rr((-40, 300, 1140, GROUND + 40), 0, (146, 108, 78))
    for k in range(9):
        lay.rr((-40, 320 + k * 118, 1140, 336 + k * 118), 0, (158, 118, 86))
    cv.paste(lay)
    # shelf of finished jars on the back wall
    lay = cv.layer((520, 700, 1140, 1120))
    lay.rr((560, 980, 1110, 1000), 5, (120, 88, 62))
    lay.rr((560, 800, 1110, 820), 5, (120, 88, 62))
    cv.paste(lay)
    for k in range(4):
        _pot(cv, 620 + k * 130, 996, h=120, w=84)
        _pot(cv, 620 + k * 130, 816, h=104, w=74)
    _wheel(cv, 380, GROUND - 6, wet=True)
    _basket(cv, 640, GROUND - 6, w=96, h=76)
    _pot(cv, 780, GROUND - 6, h=170, w=118)
    lay = cv.layer((-40, GROUND - 40, 1140, BAND_Y + 60))
    lay.rr((-40, GROUND - 16, 1140, BAND_Y + 40), 0, (118, 88, 64))
    for k in range(14):
        lay.rr((-40 + k * 88, GROUND - 14, 30 + k * 88, GROUND - 4), 3, (134, 100, 74))
    cv.paste(lay)
    return cv.img


DECOR = dict(potter_yard=potter_yard, clay_pit=clay_pit, potter_shed=potter_shed, room=room)

# six camera setups so consecutive scenes never share a framing
A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="potter_yard", cam=A, actors=[_actor(RASHID, 700, seed=0.4, arm_l=34, arm_r=40)]),
    2: dict(decor="potter_yard", cam=C, actors=[_actor(SALIM, 620, seed=0.9, arm_l=42, arm_r=48),
                                              _actor(RASHID, 840, flip=True, seed=1.7, mute=True)]),
    3: dict(decor="clay_pit", cam=E, actors=[_actor(RASHID, 640, seed=1.2, arm_l=36, arm_r=42)]),
    4: dict(decor="clay_pit", cam=B, actors=[_actor(SALIM, 700, flip=True, seed=1.6, arm_l=44, arm_r=50),
                                            _actor(RASHID, 880, flip=True, seed=2.0, mute=True)]),
    5: dict(decor="potter_yard", cam=D, actors=[_actor(RASHID, 620, seed=0.7, arm_l=30, arm_r=36)]),
    6: dict(decor="potter_yard", cam=F, actors=[_actor(RASHID, 640, seed=1.8, arm_l=38, arm_r=44),
                                              _actor(SALIM, 460, seed=2.4, mute=True)]),
    7: dict(decor="potter_yard", cam=A, actors=[_actor(SALIM, 620, seed=1.1, arm_l=46, arm_r=52)]),
    8: dict(decor="potter_yard", cam=C, actors=[_actor(RASHID, 800, flip=True, seed=0.6, arm_l=32, arm_r=38)]),
    9: dict(decor="potter_yard", cam=E, actors=[_actor(SALIM, 700, flip=True, seed=1.5, arm_l=40, arm_r=46)]),
    10: dict(decor="room", cam=B, actors=[_actor(SALIM, 470, y=1450, seed=2.1, arm_l=24, arm_r=30)]),
    11: dict(decor="room", cam=D, actors=[_actor(UMM, 640, y=1450, flip=True, seed=1.3, arm_l=38, arm_r=44)]),
    12: dict(decor="potter_yard", cam=F, actors=[_actor(SALIM, 640, seed=1.0, arm_l=34, arm_r=40)]),
    13: dict(decor="potter_yard", cam=C, actors=[_actor(SALIM, 660, seed=1.7, arm_l=28, arm_r=34)]),
    14: dict(decor="potter_yard", cam=A, actors=[_actor(SALIM, 620, seed=0.5, arm_l=30, arm_r=36)]),
    15: dict(decor="potter_yard", cam=E, actors=[_actor(SALIM, 640, seed=1.4, arm_l=26, arm_r=32),
                                               _actor(RASHID, 860, flip=True, seed=2.2, mute=True)]),
    16: dict(decor="potter_yard", cam=B, actors=[_actor(RASHID, 700, flip=True, seed=0.9, arm_l=36, arm_r=42)]),
    17: dict(decor="potter_yard", cam=D, actors=[_actor(SALIM, 620, seed=2.0, arm_l=44, arm_r=50)]),
    18: dict(decor="potter_shed", cam=C, actors=[_actor(SALIM, 520, y=GROUND - 20, seed=1.2, arm_l=38, arm_r=44)]),
    19: dict(decor="potter_shed", cam=F, actors=[_actor(SALIM, 560, seed=0.7, arm_l=30, arm_r=36)]),
    20: dict(decor="potter_shed", cam=A, actors=[_actor(SALIM, 540, seed=1.9, arm_l=42, arm_r=48)]),
    21: dict(decor="potter_shed", cam=E, actors=[_actor(RASHID, 620, y=GROUND - 20, seed=1.1, arm_l=34, arm_r=40)]),
    22: dict(decor="potter_shed", cam=B, actors=[_actor(RASHID, 660, y=GROUND - 20, seed=0.6, arm_l=46, arm_r=52)]),
    23: dict(decor="potter_shed", cam=D, actors=[_actor(RASHID, 700, y=GROUND - 20, flip=True, seed=1.5, arm_l=40, arm_r=46)]),
    24: dict(decor="potter_yard", cam=C, actors=[_actor(SALIM, 660, seed=1.8, arm_l=44, arm_r=50)]),
    25: dict(decor="potter_yard", cam=A, actors=[_actor(SALIM, 620, seed=0.9, arm_l=38, arm_r=44),
                                               _actor(RASHID, 840, flip=True, seed=1.4, mute=True)]),
    26: dict(decor="potter_yard", cam=F, actors=[_actor(SALIM, 700, flip=True, seed=1.3, arm_l=42, arm_r=48)]),
    27: dict(decor="potter_yard", cam=D, actors=[_actor(SALIM, 640, seed=2.0, arm_l=40, arm_r=46)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    cv = Canvas(R=2.0, seed=631)
    cv.fill_grad([(0.0, hx("#BFD3DC")), (0.30, hx("#E2E4D2")), (0.56, hx("#F3E4C4")),
                  (0.78, hx("#EFD6AC")), (1.0, hx("#D8BE96"))])
    _sun(cv, 300, 430, 84, (250, 214, 156))
    _hills(cv, (178, 186, 176), y=990, h=180, seed=633)
    _housefront(cv, -60, 420, 1040, col=(206, 172, 132), door=150)
    _kiln(cv, 900, GROUND - 4, lit=True)
    _wheel(cv, 470, GROUND - 4)
    _pot(cv, 220, GROUND - 6, h=180, w=126)
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=635)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(34, 96), seed=637)
    return cv.img


def moral_card():
    cv = Canvas(R=2.0, seed=641)
    cv.fill_grad([(0.0, hx("#BFD3DC")), (0.30, hx("#E2E4D2")), (0.56, hx("#F3E4C4")),
                  (0.78, hx("#EFD6AC")), (1.0, hx("#D8BE96"))])
    _sun(cv, 300, 430, 84, (250, 214, 156))
    _hills(cv, (178, 186, 176), y=1000, h=170, seed=643)
    _rack(cv, 700, GROUND - 6, w=250, h=190, pots=3)
    _pot(cv, 300, GROUND - 6, h=170, w=120)
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=645)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(30, 84), seed=647)
    return cv.img


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep29/images")
    out.mkdir(parents=True, exist_ok=True)
    if "--cards" in sys.argv:
        title_card().convert("RGB").save(out / "title.png")
        moral_card().convert("RGB").save(out / "moral.png")
        print("cards written to", out)
