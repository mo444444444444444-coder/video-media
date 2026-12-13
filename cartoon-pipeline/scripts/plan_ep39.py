"""plan_ep39 - «ساعِد نَفسَك» (حكايات القرية ٣٩) - 29 plates.

Cool-mint grade. Sets: kitchen (home chores) -> courtyard -> kuttab (helping a friend).
Layers: lamp glow indoors, sun halo + motes + grass outdoors.
"""
from scene_engine import A, Q

KIT = lambda shift=0, jars=3: ("kitchen", dict(jars=jars, table_shift=shift))
YARD = lambda sx=820, sy=430, st=2, tx=250, th=430: (
    "courtyard", dict(sun_x=sx, sun_y=sy, stage=st, tree_x=tx, tree_h=th))
KUT = lambda sx=800, sy=460: ("kuttab", dict(sun_x=sx, sun_y=sy))

FG_G = [Q("fg_grass", n=5, colour="#27301F")]
FG_N = []
def AIR(sx, sy, n=14, rays=False):
    out = [Q("sun_haze", x=sx, y=sy, alpha=36), Q("motes", n=n, alpha=48)]
    if rays:
        out.append(Q("rays", x=sx, y=sy, alpha=12))
    return out
def LAMP(x=860, y=1280):
    return [Q("sun_haze", x=x, y=y - 120, r=360, alpha=32), Q("motes", n=9, alpha=42)]

PLAN = dict(
    ep="ep39",
    tint=("#D9E6E2", 0.08),
    grain=0.95,
    vig=0.27,
    plates={
        "title": dict(bg=YARD(820, 430),
                      cast=[A("salim", 400, 1620, 1.85, "happy", 100, 94),
                            A("granny", 720, 1610, 1.80, "happy", 60, 66, flip=True)],
                      fg=FG_G, atmos=AIR(820, 430, rays=True)),
        # ---- act 1: البَيت
        "s01": dict(bg=KIT(shift=30),
                    cast=[A("salim", 520, 1620, 1.95, "calm", 110, 96)],
                    props=[Q("bed", x=820, y_base=1720, w=320, h=170)],
                    fg=FG_N, atmos=LAMP()),
        "s02": dict(bg=KIT(shift=30),
                    cast=[A("salim", 520, 1620, 2.00, "happy", 110, 104)]),
        "s03": dict(bg=KIT(shift=10),
                    cast=[A("granny", 700, 1600, 2.00, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    props=[Q("jar", x=880, y_base=1560, h=140, w=100)],
                    fg=FG_N, atmos=LAMP()),
        "s04": dict(bg=KIT(shift=10),
                    cast=[A("salim", 470, 1620, 1.95, "calm", 110, 96)]),
        "s05": dict(bg=KIT(shift=10),
                    cast=[A("granny", 680, 1600, 2.00, "calm", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    fg=FG_N, atmos=LAMP()),
        "s06": dict(bg=KIT(jars=2),
                    cast=[A("salim", 470, 1620, 2.00, "happy", 110, 104)],
                    props=[Q("window", box=(760, 620, 1000, 1000))]),
        "s07": dict(bg=KIT(jars=2),
                    cast=[A("granny", 700, 1600, 2.00, "worried", 96, 102, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)],
                    fg=FG_N, atmos=LAMP()),
        "s08": dict(bg=KIT(jars=2),
                    cast=[A("granny", 680, 1600, 2.05, "calm", 110, 104, flip=True)]),
        "s09": dict(bg=KIT(jars=2),
                    cast=[A("salim", 470, 1620, 1.95, "sorry", 100, 94)]),
        "s10": dict(bg=KIT(jars=2),
                    cast=[A("granny", 700, 1600, 2.00, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)],
                    fg=FG_N, atmos=LAMP()),
        "s11": dict(bg=KIT(jars=2),
                    cast=[A("salim", 470, 1620, 1.95, "calm", 96, 104)],
                    props=[Q("jar", x=820, y_base=1580, h=150, w=105)]),
        "s12": dict(bg=KIT(jars=2),
                    cast=[A("salim", 470, 1620, 2.00, "happy", 110, 96)],
                    props=[Q("jar", x=820, y_base=1580, h=150, w=105),
                           Q("water", box=(560, 1700, 900, 1760))]),
        "s13": dict(bg=KIT(jars=2),
                    cast=[A("salim", 470, 1620, 1.95, "shock", 110, 104)],
                    props=[Q("water", box=(500, 1700, 980, 1780))],
                    fg=FG_N, atmos=LAMP()),
        "s14": dict(bg=KIT(jars=2),
                    cast=[A("salim", 470, 1620, 1.95, "sorry", 86, 90)]),
        "s15": dict(bg=KIT(jars=2),
                    cast=[A("granny", 700, 1600, 2.00, "calm", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "sorry", 24, 30)],
                    fg=FG_N, atmos=LAMP()),
        "s16": dict(bg=KIT(jars=2),
                    cast=[A("salim", 470, 1620, 2.00, "grin", 110, 104)],
                    props=[Q("jar", x=820, y_base=1580, h=150, w=105)]),
        "s17": dict(bg=KIT(jars=2),
                    cast=[A("salim", 470, 1620, 2.05, "grin", 110, 104)],
                    fg=FG_N, atmos=LAMP()),
        # ---- act 2: الفِناء
        "s18": dict(bg=YARD(820, 430),
                    cast=[A("salim", 470, 1620, 1.95, "happy", 110, 96)],
                    fg=FG_G, atmos=AIR(820, 430)),
        "s19": dict(bg=YARD(830, 435),
                    cast=[A("salim", 470, 1620, 1.90, "calm", 96, 104)],
                    props=[Q("bed", x=860, y_base=1720, w=300, h=160)]),
        "s20": dict(bg=YARD(840, 440),
                    cast=[A("granny", 700, 1600, 2.00, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    fg=FG_G, atmos=AIR(840, 440)),
        # ---- act 3: الكُتّاب
        "s21": dict(bg=KUT(800, 460),
                    cast=[A("yusuf", 600, 1620, 1.95, "sad", 86, 90, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)],
                    fg=FG_N, atmos=AIR(800, 460, n=10)),
        "s22": dict(bg=KUT(810, 465),
                    cast=[A("salim", 470, 1620, 1.95, "happy", 110, 104)]),
        "s23": dict(bg=KUT(820, 470),
                    cast=[A("salim", 420, 1620, 1.90, "happy", 110, 96),
                          A("yusuf", 660, 1620, 1.86, "happy", 60, 66)],
                    props=[Q("table", x=880, y_top=1500, w=200, h=190)],
                    fg=FG_N, atmos=AIR(820, 470, n=10)),
        "s24": dict(bg=KUT(830, 475),
                    cast=[A("hagg", 680, 1610, 2.05, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)]),
        "s25": dict(bg=YARD(850, 445),
                    cast=[A("granny", 700, 1600, 2.00, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    fg=FG_G, atmos=AIR(850, 445, rays=True)),
        "s26": dict(bg=YARD(860, 450),
                    cast=[A("granny", 680, 1600, 2.05, "grin", 110, 104, flip=True)]),
        "s27": dict(bg=YARD(870, 455),
                    cast=[A("salim", 470, 1620, 2.05, "grin", 110, 104),
                          A("granny", 800, 1610, 1.80, "happy", 60, 66, flip=True)],
                    fg=FG_G, atmos=AIR(870, 455, rays=True)),
    },
    moral=dict(palette=["#ECF4F1", "#E1EDE8", "#D2E2DC"],
               props=[Q("jar", x=320, y_base=1860, h=150, w=110),
                      Q("basket", x=740, y_base=1860, w=170, h=115),
                      Q("lantern", x=540, y=1700, h=160)]),
)
