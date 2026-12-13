"""plan_ep35 - «الجارُ قَبلَ الدّار» (حكايات القرية ٣٥) - 29 plates.

Rose-gold grade. Sets: courtyard -> neighbour's room (kitchen set) -> village.
Layers: sun halo + motes outdoors, warm lamp glow indoors, grass tufts in front.
"""
from scene_engine import A, Q

YARD = lambda sx=820, sy=430, st=2, tx=250, th=430: (
    "courtyard", dict(sun_x=sx, sun_y=sy, stage=st, tree_x=tx, tree_h=th))
KIT = lambda shift=0, jars=3: ("kitchen", dict(jars=jars, table_shift=shift))
VILL = lambda sx=320, sy=950: ("village", dict(sun_x=sx, sun_y=sy))

FG_G = [Q("fg_grass", n=5, colour="#2A3524")]
FG_N = []
def AIR(sx, sy, n=14, rays=False):
    out = [Q("sun_haze", x=sx, y=sy, alpha=38), Q("motes", n=n, alpha=50)]
    if rays:
        out.append(Q("rays", x=sx, y=sy, alpha=12))
    return out
def LAMP(x=820, y=1300):
    # lantern goes in props; the atmos list only carries air effects
    return [Q("sun_haze", x=x, y=y - 120, r=360, alpha=34), Q("motes", n=10, alpha=45)]

PLAN = dict(
    ep="ep35",
    tint=("#F2D3C4", 0.09),
    grain=0.95,
    vig=0.27,
    plates={
        "title": dict(bg=YARD(820, 430),
                      cast=[A("salim", 400, 1620, 1.85, "happy", 100, 94),
                            A("granny", 720, 1610, 1.80, "happy", 60, 66, flip=True)],
                      props=[Q("basket", x=920, y_base=1690, w=160, h=110)],
                      fg=FG_G, atmos=AIR(820, 430, rays=True)),
        # ---- act 1: الفِناء (سماع الطَّرق)
        "s01": dict(bg=YARD(820, 430),
                    cast=[A("salim", 470, 1620, 2.00, "shock", 110, 104)],
                    fg=FG_G, atmos=AIR(820, 430)),
        "s02": dict(bg=YARD(830, 435),
                    cast=[A("granny", 700, 1600, 2.00, "worried", 96, 102, flip=True),
                          A("salim", 380, 1620, 1.78, "worried", 24, 30)],
                    fg=FG_N, atmos=AIR(830, 435)),
        "s03": dict(bg=YARD(840, 440),
                    cast=[A("salim", 470, 1620, 1.95, "calm", 110, 96)],
                    fg=FG_G, atmos=AIR(840, 440)),
        "s04": dict(bg=YARD(850, 445),
                    cast=[A("granny", 680, 1600, 2.05, "calm", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    fg=FG_N, atmos=AIR(850, 445)),
        "s05": dict(bg=YARD(860, 450),
                    cast=[A("salim", 470, 1620, 1.95, "happy", 96, 104)],
                    props=[Q("basket", x=800, y_base=1700, w=170, h=115),
                           Q("jar", x=940, y_base=1690, h=150, w=110)],
                    fg=FG_G, atmos=AIR(860, 450)),
        "s06": dict(bg=KIT(shift=-40, jars=2),
                    cast=[A("salim", 400, 1620, 1.85, "calm", 96, 104),
                          A("granny", 680, 1600, 1.80, "calm", 60, 66, flip=True)],
                    fg=FG_N, atmos=LAMP(860, 1320)),
        "s07": dict(bg=KIT(shift=-20, jars=2),
                    cast=[A("hagg", 660, 1610, 1.95, "sorry", 86, 90, flip=True)],
                    fg=FG_N, atmos=LAMP(880, 1320)),
        "s08": dict(bg=KIT(jars=2),
                    cast=[A("hagg", 640, 1610, 2.00, "calm", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.75, "happy", 20, 30)],
                    fg=FG_N, atmos=LAMP(880, 1320)),
        "s09": dict(bg=KIT(jars=2),
                    cast=[A("salim", 470, 1620, 1.95, "worried", 100, 94)],
                    fg=FG_N, atmos=[Q("motes", n=8, alpha=40)]),
        # ---- act 2: بَيت الجار
        "s10": dict(bg=KIT(jars=2),
                    cast=[A("salim", 470, 1620, 1.95, "calm", 110, 96)],
                    props=[Q("lantern", x=820, y=1240, h=190)],
                    fg=FG_N, atmos=LAMP(820, 1240)),
        "s11": dict(bg=KIT(shift=40, jars=2),
                    cast=[A("granny", 700, 1600, 2.00, "happy", 110, 104, flip=True)],
                    props=[Q("table", x=900, y_top=1520, w=200, h=185),
                           Q("jar", x=880, y_base=1560, h=120, w=90)],
                    fg=FG_N, atmos=LAMP(880, 1300)),
        "s12": dict(bg=KIT(shift=40, jars=2),
                    cast=[A("hagg", 640, 1610, 2.00, "happy", 110, 104, flip=True),
                          A("granny", 400, 1600, 1.80, "happy", 60, 66)],
                    fg=FG_N, atmos=LAMP(880, 1300)),
        "s13": dict(bg=KIT(shift=20, jars=2),
                    cast=[A("hagg", 620, 1610, 2.05, "worried", 96, 102, flip=True)],
                    fg=FG_N, atmos=LAMP(880, 1320)),
        "s14": dict(bg=KIT(shift=20, jars=2),
                    cast=[A("granny", 700, 1600, 2.00, "calm", 110, 104, flip=True),
                          A("hagg", 380, 1610, 1.78, "calm", 24, 30)],
                    fg=FG_N, atmos=LAMP(880, 1320)),
        "s15": dict(bg=VILL(320, 950),
                    cast=[A("yusuf", 600, 1620, 1.90, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.80, "happy", 24, 30)],
                    fg=FG_G, atmos=AIR(320, 950)),
        "s16": dict(bg=VILL(330, 955),
                    cast=[A("yusuf", 560, 1620, 1.95, "grin", 110, 104)],
                    fg=FG_N, atmos=AIR(330, 955)),
        "s17": dict(bg=KIT(jars=1),
                    cast=[A("salim", 380, 1620, 1.78, "happy", 96, 104),
                          A("karim", 600, 1620, 1.76, "happy", 96, 104)],
                    props=[Q("bed", x=880, y_base=1700, w=300, h=160)],
                    fg=FG_N, atmos=LAMP(860, 1280)),
        "s18": dict(bg=KIT(jars=1),
                    cast=[A("karim", 600, 1620, 1.95, "grin", 110, 104, flip=True)],
                    props=[Q("window", box=(760, 620, 1000, 1000))],
                    fg=FG_N, atmos=LAMP(860, 1280)),
        "s19": dict(bg=KIT(jars=1),
                    cast=[A("salim", 470, 1620, 1.95, "grin", 110, 104)],
                    props=[Q("window", box=(760, 620, 1000, 1000)),
                           Q("beam", pts=[(820, 700), (520, 1500)], alpha=38)],
                    fg=FG_N, atmos=[Q("sun_haze", x=880, y=760, alpha=42)]),
        "s20": dict(bg=KIT(jars=2),
                    cast=[A("hagg", 640, 1610, 2.00, "grin", 110, 104, flip=True)],
                    fg=FG_N, atmos=LAMP(880, 1300)),
        "s21": dict(bg=VILL(340, 960),
                    cast=[A("hagg", 620, 1620, 1.95, "happy", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    fg=FG_G, atmos=AIR(340, 960)),
        "s22": dict(bg=VILL(350, 965),
                    cast=[A("hagg", 600, 1620, 2.00, "grin", 110, 104, flip=True)],
                    fg=FG_N, atmos=AIR(350, 965)),
        # ---- act 3: الفِناء
        "s23": dict(bg=YARD(820, 430),
                    cast=[A("salim", 360, 1620, 1.76, "happy", 96, 104),
                          A("karim", 540, 1620, 1.74, "happy", 96, 104),
                          A("yusuf", 720, 1620, 1.72, "happy", 96, 104)],
                    fg=FG_G, atmos=AIR(820, 430)),
        "s24": dict(bg=YARD(830, 435),
                    cast=[A("karim", 600, 1620, 1.95, "calm", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "calm", 24, 30)],
                    fg=FG_N, atmos=AIR(830, 435)),
        "s25": dict(bg=YARD(840, 440),
                    cast=[A("granny", 700, 1600, 2.00, "happy", 110, 104, flip=True),
                          A("hagg", 380, 1610, 1.78, "happy", 24, 30)],
                    fg=FG_G, atmos=AIR(840, 440)),
        "s26": dict(bg=YARD(850, 445),
                    cast=[A("hagg", 640, 1610, 2.00, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "happy", 24, 30)],
                    fg=FG_N, atmos=AIR(850, 445, rays=True)),
        "s27": dict(bg=YARD(860, 450),
                    cast=[A("salim", 470, 1620, 2.05, "grin", 110, 104),
                          A("granny", 800, 1610, 1.80, "happy", 60, 66, flip=True)],
                    fg=FG_G, atmos=AIR(860, 450, rays=True)),
    },
    moral=dict(palette=["#FBF0E8", "#F6E5D8", "#EED6C4"],
               props=[Q("basket", x=300, y_base=1850, w=180, h=120),
                      Q("lantern", x=760, y=1700, h=160),
                      Q("jar", x=520, y_base=1860, h=150, w=110)]),
)
