"""plan_ep38 - «الوَعدُ دَين» (حكايات القرية ٣٨) - 29 plates.

Gold grade. Sets: courtyard -> field (the promise kept) -> village.
Layers: sun halo + motes + grass tufts in front, ridge for depth.
"""
from scene_engine import A, Q

YARD = lambda sx=820, sy=430, st=2, tx=250, th=430: (
    "courtyard", dict(sun_x=sx, sun_y=sy, stage=st, tree_x=tx, tree_h=th))
FLD = lambda sx=820, sy=420, crop="wheat": ("field", dict(sun_x=sx, sun_y=sy, crop=crop))
VILL = lambda sx=320, sy=950: ("village", dict(sun_x=sx, sun_y=sy))

FG_G = [Q("fg_grass", n=5, colour="#2A3320")]
FG_N = []
def AIR(sx, sy, n=14, rays=False):
    out = [Q("sun_haze", x=sx, y=sy, alpha=38), Q("motes", n=n, alpha=50)]
    if rays:
        out.append(Q("rays", x=sx, y=sy, alpha=12))
    return out
SACKS = lambda x=820, y=1700: [Q("sack", x=x, y_base=y, w=180, h=170),
                               Q("sack", x=x + 190, y_base=y - 20, w=160, h=150)]

PLAN = dict(
    ep="ep38",
    tint=("#F7E3B8", 0.09),
    grain=0.95,
    vig=0.27,
    plates={
        "title": dict(bg=YARD(820, 430),
                      cast=[A("salim", 400, 1620, 1.85, "happy", 100, 94),
                            A("karim", 700, 1620, 1.80, "happy", 60, 66, flip=True)],
                      fg=FG_G, atmos=AIR(820, 430, rays=True)),
        # ---- act 1: الفِناء (الوَعد واللَّعب)
        "s01": dict(bg=YARD(820, 430),
                    cast=[A("salim", 400, 1620, 1.85, "happy", 110, 104),
                          A("karim", 660, 1620, 1.82, "happy", 60, 66)],
                    fg=FG_G, atmos=AIR(820, 430)),
        "s02": dict(bg=YARD(830, 435),
                    cast=[A("karim", 620, 1620, 1.95, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.80, "happy", 24, 30)]),
        "s03": dict(bg=YARD(840, 440),
                    cast=[A("yusuf", 600, 1620, 1.90, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    props=[Q("ball", x=880, y=1650, r=52)],
                    fg=FG_G, atmos=AIR(840, 440)),
        "s04": dict(bg=YARD(850, 445),
                    cast=[A("salim", 470, 1620, 1.95, "grin", 110, 104)]),
        "s05": dict(bg=YARD(860, 450),
                    cast=[A("salim", 400, 1620, 1.85, "happy", 110, 96),
                          A("yusuf", 640, 1620, 1.80, "happy", 110, 96)],
                    props=[Q("ball", x=880, y=1450, r=46)],
                    fg=FG_G, atmos=AIR(860, 450)),
        "s06": dict(bg=YARD(870, 455),
                    cast=[A("salim", 470, 1620, 1.95, "calm", 100, 94)],
                    fg=FG_N, atmos=AIR(870, 455)),
        # ---- act 2: الحَقل
        "s07": dict(bg=FLD(820, 420),
                    cast=[A("karim", 560, 1640, 1.90, "sad", 86, 90)],
                    fg=FG_G, atmos=AIR(820, 420)),
        "s08": dict(bg=FLD(830, 425),
                    cast=[A("karim", 470, 1640, 1.90, "sorry", 110, 96)],
                    props=SACKS(760, 1700),
                    fg=FG_N, atmos=AIR(830, 425)),
        "s09": dict(bg=FLD(840, 430),
                    cast=[A("karim", 470, 1640, 1.80, "sad", 86, 90)],
                    props=SACKS(800, 1700),
                    fg=FG_G, atmos=AIR(840, 430)),
        "s10": dict(bg=FLD(850, 435),
                    cast=[A("salim", 470, 1640, 1.95, "grin", 110, 104)],
                    fg=FG_N, atmos=AIR(850, 435, rays=True)),
        "s11": dict(bg=FLD(860, 440),
                    cast=[A("salim", 380, 1640, 1.80, "shock", 24, 30),
                          A("karim", 620, 1640, 1.80, "sad", 60, 66)],
                    props=SACKS(860, 1700),
                    fg=FG_G, atmos=AIR(860, 440)),
        "s12": dict(bg=FLD(870, 445),
                    cast=[A("salim", 470, 1640, 1.95, "worried", 100, 94)]),
        "s13": dict(bg=FLD(880, 450),
                    cast=[A("karim", 620, 1640, 1.95, "sad", 100, 94, flip=True),
                          A("salim", 380, 1640, 1.78, "sorry", 24, 30)],
                    fg=FG_N, atmos=AIR(880, 450)),
        "s14": dict(bg=FLD(880, 450),
                    cast=[A("salim", 470, 1640, 1.95, "sorry", 86, 90)],
                    fg=FG_G, atmos=AIR(880, 450)),
        "s15": dict(bg=FLD(880, 450),
                    cast=[A("salim", 470, 1640, 2.00, "sorry", 110, 104)]),
        "s16": dict(bg=FLD(880, 450),
                    cast=[A("karim", 620, 1640, 1.95, "calm", 110, 104, flip=True),
                          A("salim", 380, 1640, 1.78, "sorry", 24, 30)],
                    fg=FG_N, atmos=AIR(880, 450)),
        "s17": dict(bg=FLD(880, 450),
                    cast=[A("salim", 470, 1640, 2.00, "happy", 110, 96)]),
        "s18": dict(bg=FLD(880, 450),
                    cast=[A("salim", 380, 1640, 1.78, "happy", 110, 96),
                          A("karim", 600, 1640, 1.76, "happy", 110, 96)],
                    props=SACKS(860, 1700),
                    fg=FG_G, atmos=AIR(880, 450)),
        "s19": dict(bg=FLD(880, 450),
                    cast=[A("salim", 400, 1640, 1.82, "happy", 96, 104),
                          A("karim", 640, 1640, 1.78, "happy", 96, 104)],
                    fg=FG_N, atmos=AIR(880, 450, rays=True)),
        "s20": dict(bg=FLD(880, 450),
                    cast=[A("karim", 600, 1640, 1.95, "grin", 110, 104, flip=True),
                          A("salim", 380, 1640, 1.78, "happy", 24, 30)]),
        # ---- act 3: الحارَة
        "s21": dict(bg=VILL(320, 950),
                    cast=[A("yusuf", 600, 1620, 1.90, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.80, "happy", 24, 30)],
                    fg=FG_G, atmos=AIR(320, 950)),
        "s22": dict(bg=VILL(330, 955),
                    cast=[A("salim", 470, 1620, 2.00, "calm", 110, 104)]),
        "s23": dict(bg=VILL(340, 960),
                    cast=[A("yusuf", 600, 1620, 1.95, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    fg=FG_N, atmos=AIR(340, 960)),
        "s24": dict(bg=VILL(350, 965),
                    cast=[A("salim", 380, 1620, 1.78, "happy", 96, 104),
                          A("karim", 600, 1620, 1.76, "happy", 96, 104)],
                    props=[Q("ball", x=880, y=1650, r=48)]),
        "s25": dict(bg=YARD(820, 430),
                    cast=[A("granny", 700, 1600, 2.00, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    fg=FG_G, atmos=AIR(820, 430)),
        "s26": dict(bg=YARD(830, 435),
                    cast=[A("karim", 600, 1620, 1.95, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)]),
        "s27": dict(bg=YARD(840, 440),
                    cast=[A("salim", 470, 1620, 2.05, "grin", 110, 104),
                          A("granny", 800, 1610, 1.80, "happy", 60, 66, flip=True)],
                    fg=FG_G, atmos=AIR(840, 440, rays=True)),
    },
    moral=dict(palette=["#FCF4E2", "#F7EBCF", "#EFDEBB"],
               props=[Q("sack", x=340, y_base=1870, w=180, h=170),
                      Q("basket", x=740, y_base=1860, w=170, h=115),
                      Q("lantern", x=540, y=1700, h=160)]),
)
