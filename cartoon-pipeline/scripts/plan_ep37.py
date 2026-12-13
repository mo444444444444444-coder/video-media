"""plan_ep37 - «النَّومُ بُكرِيًّا قُوَّة» (حكايات القرية ٣٧) - 29 plates.

Lavender grade. Sets: courtyard at night (bedroom beat) -> kuttab -> courtyard morning.
Layers: moon halo + fireflies at night, sun halo + motes by day, grass in front.
"""
from scene_engine import A, Q

YARD = lambda sx=820, sy=430, st=2, tx=250, th=430, night=False: (
    "courtyard", dict(sun_x=sx, sun_y=sy, stage=st, tree_x=tx, tree_h=th, night=night))
KUT = lambda sx=800, sy=460: ("kuttab", dict(sun_x=sx, sun_y=sy))
KIT = lambda shift=0: ("kitchen", dict(jars=3, table_shift=shift))

FG_G = [Q("fg_grass", n=5, colour="#232A22")]
FG_N = []
def AIR(sx, sy, n=14, rays=False):
    out = [Q("sun_haze", x=sx, y=sy, alpha=36), Q("motes", n=n, alpha=48)]
    if rays:
        out.append(Q("rays", x=sx, y=sy, alpha=12))
    return out
def NIGHT_AIR(sx, sy, n=16):
    return [Q("motes", n=n, alpha=62, colour="#FFE9A8"), Q("sun_haze", x=sx, y=sy, alpha=26)]

PLAN = dict(
    ep="ep37",
    tint=("#E2D6F0", 0.08),
    grain=0.95,
    vig=0.29,
    plates={
        "title": dict(bg=YARD(760, 360, 2, 250, 430, night=True),
                      cast=[A("salim", 400, 1620, 1.85, "calm", 100, 94),
                            A("granny", 720, 1610, 1.80, "happy", 60, 66, flip=True)],
                      props=[Q("lantern", x=880, y=1360, h=170)],
                      fg=FG_G, atmos=NIGHT_AIR(760, 360)),
        # ---- act 1: اللَّيل
        "s01": dict(bg=KIT(shift=20),
                    cast=[A("salim", 470, 1620, 1.95, "grin", 110, 104)],
                    props=[Q("bed", x=800, y_base=1720, w=320, h=170),
                           Q("lantern", x=200, y=1300, h=160)],
                    fg=FG_N, atmos=[Q("motes", n=10, alpha=45)]),
        "s02": dict(bg=KIT(shift=20),
                    cast=[A("granny", 700, 1600, 2.00, "calm", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "sorry", 24, 30)],
                    fg=FG_N, atmos=[Q("motes", n=8, alpha=40)]),
        "s03": dict(bg=KIT(shift=20),
                    cast=[A("salim", 470, 1620, 1.95, "grin", 110, 104)],
                    props=[Q("bed", x=800, y_base=1720, w=320, h=170)]),
        "s04": dict(bg=KIT(shift=20),
                    cast=[A("salim", 470, 1620, 1.90, "happy", 110, 96)],
                    props=[Q("bed", x=800, y_base=1720, w=320, h=170),
                           Q("lantern", x=200, y=1300, h=160)],
                    fg=FG_N, atmos=[Q("motes", n=9, alpha=40)]),
        # ---- act 2: الكُتّاب
        "s05": dict(bg=YARD(820, 430),
                    cast=[A("salim", 470, 1620, 1.95, "sad", 86, 90)],
                    fg=FG_G, atmos=AIR(820, 430)),
        "s06": dict(bg=YARD(830, 435),
                    cast=[A("salim", 470, 1620, 1.90, "sorry", 100, 94)],
                    fg=FG_N, atmos=AIR(830, 435)),
        "s07": dict(bg=KUT(800, 460),
                    cast=[A("salim", 470, 1620, 1.95, "sad", 86, 90)],
                    props=[Q("table", x=880, y_top=1500, w=200, h=190)],
                    fg=FG_N, atmos=AIR(800, 460, n=10)),
        "s08": dict(bg=KUT(810, 465),
                    cast=[A("hagg", 700, 1610, 2.00, "worried", 96, 102, flip=True),
                          A("salim", 380, 1620, 1.78, "sad", 24, 30)]),
        "s09": dict(bg=KUT(820, 470),
                    cast=[A("salim", 470, 1620, 1.95, "sorry", 100, 94)]),
        "s10": dict(bg=KUT(830, 475),
                    cast=[A("hagg", 680, 1610, 2.05, "calm", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)],
                    fg=FG_N, atmos=AIR(830, 475, n=10)),
        "s11": dict(bg=KUT(840, 480),
                    cast=[A("yusuf", 600, 1620, 1.95, "sorry", 100, 94, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)]),
        "s12": dict(bg=KUT(850, 480),
                    cast=[A("hagg", 680, 1610, 2.05, "happy", 110, 104, flip=True)]),
        "s13": dict(bg=KUT(860, 480),
                    cast=[A("salim", 340, 1620, 1.72, "happy", 96, 104),
                          A("yusuf", 520, 1620, 1.70, "happy", 96, 104),
                          A("karim", 700, 1620, 1.68, "happy", 96, 104)],
                    fg=FG_N, atmos=AIR(860, 480, n=10)),
        # ---- act 3
        "s14": dict(bg=KIT(shift=-30),
                    cast=[A("salim", 470, 1620, 1.95, "calm", 96, 104)],
                    props=[Q("table", x=880, y_top=1520, w=200, h=185)]),
        "s15": dict(bg=KIT(shift=-30),
                    cast=[A("salim", 470, 1620, 1.95, "happy", 110, 96)],
                    props=[Q("ball", x=820, y=1660, r=52)],
                    fg=FG_N, atmos=[Q("motes", n=8, alpha=38)]),
        "s16": dict(bg=KIT(shift=-30),
                    cast=[A("salim", 470, 1620, 1.85, "calm", 86, 90)],
                    props=[Q("bed", x=800, y_base=1720, w=320, h=170),
                           Q("lantern", x=200, y=1300, h=160)]),
        "s17": dict(bg=YARD(820, 430),
                    cast=[A("salim", 470, 1620, 2.00, "grin", 110, 104)],
                    fg=FG_G, atmos=AIR(820, 430, rays=True)),
        "s18": dict(bg=YARD(830, 435),
                    cast=[A("salim", 400, 1620, 1.85, "happy", 96, 104),
                          A("granny", 700, 1600, 1.80, "happy", 60, 66, flip=True)],
                    fg=FG_N, atmos=AIR(830, 435)),
        "s19": dict(bg=KUT(820, 470),
                    cast=[A("salim", 470, 1620, 1.95, "happy", 110, 104)]),
        "s20": dict(bg=KUT(830, 475),
                    cast=[A("salim", 470, 1620, 2.00, "grin", 110, 104)],
                    props=[Q("table", x=880, y_top=1500, w=200, h=190)],
                    fg=FG_N, atmos=AIR(830, 475, n=10)),
        "s21": dict(bg=KUT(840, 480),
                    cast=[A("hagg", 680, 1610, 2.05, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)]),
        "s22": dict(bg=KUT(850, 480),
                    cast=[A("salim", 470, 1620, 2.00, "calm", 100, 94)],
                    fg=FG_N, atmos=AIR(850, 480, n=10)),
        "s23": dict(bg=YARD(820, 430),
                    cast=[A("salim", 380, 1620, 1.78, "happy", 110, 96),
                          A("yusuf", 600, 1620, 1.76, "happy", 110, 96)],
                    props=[Q("ball", x=880, y=1650, r=52)],
                    fg=FG_G, atmos=AIR(820, 430)),
        "s24": dict(bg=YARD(830, 435),
                    cast=[A("yusuf", 600, 1620, 1.95, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)]),
        "s25": dict(bg=YARD(840, 440),
                    cast=[A("granny", 700, 1600, 2.00, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)],
                    fg=FG_G, atmos=AIR(840, 440, rays=True)),
        "s26": dict(bg=YARD(850, 445),
                    cast=[A("salim", 470, 1620, 2.00, "happy", 110, 96)]),
        "s27": dict(bg=YARD(860, 450),
                    cast=[A("salim", 470, 1620, 2.05, "grin", 110, 104),
                          A("granny", 800, 1610, 1.80, "happy", 60, 66, flip=True)],
                    fg=FG_G, atmos=AIR(860, 450, rays=True)),
    },
    moral=dict(palette=["#F1ECF7", "#E8E1F2", "#DCD2EC"],
               props=[Q("bed", x=520, y_base=1860, w=300, h=150),
                      Q("lantern", x=300, y=1700, h=160),
                      Q("moon", x=820, y=1740, r=80)]),
)
