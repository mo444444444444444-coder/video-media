"""plan_ep36 - «الهُدوءُ أَقوى مِنَ الغَضَب» (حكايات القرية ٣٦) - 29 plates.

Mint grade. Sets: courtyard (tower) -> kuttab (lesson) -> market (calming a man).
Layers: sun halo + motes outdoors, grass tufts in front.
"""
from scene_engine import A, Q

YARD = lambda sx=820, sy=430, st=2, tx=250, th=430: (
    "courtyard", dict(sun_x=sx, sun_y=sy, stage=st, tree_x=tx, tree_h=th))
KUT = lambda sx=800, sy=460: ("kuttab", dict(sun_x=sx, sun_y=sy))
MKT = lambda sx=820, sy=430, tone="day", crowd=0: (
    "market", dict(sun_x=sx, sun_y=sy, tone=tone, crowd=crowd))

FG_G = [Q("fg_grass", n=5, colour="#26331F")]
FG_N = []
def AIR(sx, sy, n=14, rays=False):
    out = [Q("sun_haze", x=sx, y=sy, alpha=38), Q("motes", n=n, alpha=50)]
    if rays:
        out.append(Q("rays", x=sx, y=sy, alpha=12))
    return out

def TOWER(x=780, y_base=1700, blocks=4):
    return [Q("crate", x=x, y_top=y_base - 120 * i - 110, w=150, h=110) for i in range(blocks)]

PLAN = dict(
    ep="ep36",
    tint=("#CFE9DC", 0.08),
    grain=0.95,
    vig=0.27,
    plates={
        "title": dict(bg=YARD(820, 430),
                      cast=[A("salim", 400, 1620, 1.85, "happy", 100, 94),
                            A("granny", 720, 1610, 1.80, "happy", 60, 66, flip=True)],
                      props=TOWER(900, 1720, 3),
                      fg=FG_G, atmos=AIR(820, 430, rays=True)),
        # ---- act 1: الفِناء
        "s01": dict(bg=YARD(820, 430),
                    cast=[A("salim", 470, 1620, 1.95, "happy", 110, 96)],
                    props=TOWER(800, 1720, 4),
                    fg=FG_G, atmos=AIR(820, 430)),
        "s02": dict(bg=YARD(830, 435),
                    cast=[A("karim", 620, 1620, 1.90, "shock", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "shock", 20, 30)],
                    props=[Q("crate", x=860, y_top=1620, w=150, h=110),
                           Q("crate", x=740, y_top=1680, w=140, h=100)],
                    fg=FG_N, atmos=AIR(830, 435)),
        "s03": dict(bg=YARD(840, 440),
                    cast=[A("salim", 470, 1620, 2.00, "shock", 110, 104)],
                    props=[Q("speedlines", x=470, y=1200, n=5)],
                    fg=FG_G, atmos=AIR(840, 440)),
        "s04": dict(bg=YARD(850, 445),
                    cast=[A("karim", 600, 1620, 1.95, "sorry", 100, 94, flip=True),
                          A("salim", 380, 1620, 1.78, "shock", 20, 30)],
                    fg=FG_N, atmos=AIR(850, 445)),
        "s05": dict(bg=YARD(860, 450),
                    cast=[A("salim", 470, 1620, 2.05, "shock", 110, 104)]),
        "s06": dict(bg=YARD(870, 455),
                    cast=[A("karim", 560, 1620, 1.85, "sad", 86, 90)],
                    fg=FG_G, atmos=AIR(870, 455)),
        "s07": dict(bg=YARD(880, 460),
                    cast=[A("granny", 700, 1600, 2.00, "worried", 96, 102, flip=True),
                          A("salim", 380, 1620, 1.78, "shock", 24, 30)],
                    fg=FG_N, atmos=AIR(880, 460)),
        "s08": dict(bg=YARD(880, 460),
                    cast=[A("granny", 700, 1600, 2.05, "calm", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "sorry", 24, 30)]),
        "s09": dict(bg=YARD(880, 460),
                    cast=[A("salim", 470, 1620, 2.00, "sorry", 100, 94)],
                    fg=FG_G, atmos=AIR(880, 460)),
        "s10": dict(bg=YARD(880, 460),
                    cast=[A("granny", 700, 1600, 2.05, "happy", 96, 102, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)]),
        "s11": dict(bg=YARD(880, 460),
                    cast=[A("salim", 470, 1620, 1.95, "calm", 96, 104)],
                    fg=FG_G, atmos=AIR(880, 460)),
        # ---- act 2
        "s12": dict(bg=YARD(880, 460),
                    cast=[A("salim", 420, 1620, 1.90, "sorry", 110, 104),
                          A("karim", 660, 1620, 1.86, "sorry", 60, 66)]),
        "s13": dict(bg=YARD(880, 460),
                    cast=[A("karim", 620, 1620, 1.95, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.80, "happy", 24, 30)],
                    fg=FG_G, atmos=AIR(880, 460)),
        "s14": dict(bg=YARD(880, 460),
                    cast=[A("salim", 380, 1620, 1.78, "happy", 110, 96),
                          A("karim", 600, 1620, 1.76, "happy", 110, 96)],
                    props=TOWER(820, 1720, 3)),
        "s15": dict(bg=YARD(880, 460),
                    cast=[A("salim", 380, 1620, 1.78, "grin", 110, 104),
                          A("karim", 600, 1620, 1.76, "grin", 110, 104)],
                    props=TOWER(820, 1680, 5),
                    fg=FG_G, atmos=AIR(880, 460, rays=True)),
        "s16": dict(bg=KUT(800, 460),
                    cast=[A("hagg", 700, 1610, 2.00, "calm", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)]),
        "s17": dict(bg=KUT(810, 465),
                    cast=[A("hagg", 680, 1610, 2.05, "calm", 110, 104, flip=True)],
                    fg=FG_N, atmos=AIR(810, 465, n=10)),
        "s18": dict(bg=KUT(820, 470),
                    cast=[A("yusuf", 600, 1620, 1.95, "sorry", 100, 94, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)]),
        "s19": dict(bg=KUT(830, 475),
                    cast=[A("hagg", 680, 1610, 2.05, "happy", 110, 104, flip=True),
                          A("yusuf", 380, 1620, 1.75, "calm", 24, 30)],
                    fg=FG_N, atmos=AIR(830, 475, n=10)),
        "s20": dict(bg=KUT(840, 480),
                    cast=[A("salim", 340, 1620, 1.72, "calm", 96, 104),
                          A("yusuf", 520, 1620, 1.70, "calm", 96, 104),
                          A("karim", 700, 1620, 1.68, "calm", 96, 104)]),
        # ---- act 3: السوق
        "s21": dict(bg=MKT(820, 430),
                    cast=[A("salim", 380, 1620, 1.80, "shock", 24, 30),
                          A("hagg", 640, 1610, 1.95, "shock", 110, 104, flip=True)],
                    fg=FG_G, atmos=AIR(820, 430)),
        "s22": dict(bg=MKT(830, 435),
                    cast=[A("salim", 420, 1620, 1.88, "calm", 110, 104),
                          A("hagg", 680, 1610, 1.92, "shock", 60, 66, flip=True)]),
        "s23": dict(bg=MKT(840, 440),
                    cast=[A("hagg", 620, 1610, 2.00, "sorry", 86, 90, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)],
                    fg=FG_G, atmos=AIR(840, 440)),
        "s24": dict(bg=MKT(850, 445),
                    cast=[A("hagg", 640, 1610, 2.00, "calm", 110, 104, flip=True)],
                    fg=FG_N, atmos=AIR(850, 445)),
        "s25": dict(bg=MKT(860, 450, crowd=2),
                    cast=[A("hagg", 620, 1610, 1.95, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    fg=FG_G, atmos=AIR(860, 450)),
        "s26": dict(bg=YARD(820, 430),
                    cast=[A("granny", 700, 1600, 2.00, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)]),
        "s27": dict(bg=YARD(830, 435),
                    cast=[A("salim", 470, 1620, 2.05, "grin", 110, 104),
                          A("granny", 800, 1610, 1.80, "happy", 60, 66, flip=True)],
                    fg=FG_G, atmos=AIR(830, 435, rays=True)),
    },
    moral=dict(palette=["#EAF5EF", "#DEEEE6", "#CFE3D8"],
               props=[Q("crate", x=300, y_top=1740, w=150, h=110),
                      Q("lantern", x=760, y=1700, h=160),
                      Q("grass", x=520, y_base=1870, s=1.3, colour=(120, 170, 100))]),
)
