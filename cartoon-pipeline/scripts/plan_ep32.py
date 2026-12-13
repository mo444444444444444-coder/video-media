"""plan_ep32 - «السُّؤالُ نِصفُ العِلم» (حكايات القرية ٣٢) - 29 plates.

New layered look (cinema.py): light haze + sun halo + motes behind the cast,
a paper-cut palm silhouette or grass tufts in front of it, and a different
camera move on every shot (assigned by new_episode's MOTIONS cycle).

Act 1 (1-9)   الكُتّاب، الدَّرس          D.kuttab
Act 2 (10-21) الكُتّاب ثم الفِناء         D.kuttab + E3.courtyard
Act 3 (22-27) صُندوق الأَسئِلَة          D.kuttab + K.village
"""
from scene_engine import A, Q

KUT = lambda sx=800, sy=460, books=True: ("kuttab", dict(sun_x=sx, sun_y=sy, books=books))
YARD = lambda sx=820, sy=430, st=2, tx=250, th=430: (
    "courtyard", dict(sun_x=sx, sun_y=sy, stage=st, tree_x=tx, tree_h=th))
VILL = lambda sx=320, sy=950: ("village", dict(sun_x=sx, sun_y=sy))

# --- layer helpers -----------------------------------------------------------
def AIR(sx, sy, rays=True, motes_n=14):
    out = [Q("sun_haze", x=sx, y=sy, alpha=40), Q("motes", n=motes_n, alpha=55)]
    if rays:
        out.append(Q("rays", x=sx, y=sy, alpha=13))
    return out


FG_L = []   # interiors: no outdoor silhouette inside a room
FG_R = []
FG_G = [Q("fg_grass", n=5, colour="#2A3826")]
FG_GL = []
FG_N = []

PLAN = dict(
    ep="ep32",
    tint=("#FFE3C4", 0.09),
    grain=0.9,
    vig=0.27,
    plates={
        "title": dict(bg=KUT(800, 460),
                      cast=[A("salim", 400, 1620, 1.85, "happy", 100, 94),
                            A("hagg", 720, 1610, 1.85, "calm", 60, 66, flip=True)],
                      fg=FG_G, atmos=AIR(800, 460)),
        # ---- act 1: الكُتّاب
        "s01": dict(bg=KUT(800, 460),
                    cast=[A("hagg", 700, 1610, 2.00, "calm", 110, 104, flip=True),
                          A("salim", 360, 1620, 1.75, "calm", 20, 30)],
                    fg=FG_L, atmos=AIR(800, 460)),
        "s02": dict(bg=KUT(810, 465),
                    cast=[A("hagg", 660, 1610, 2.05, "happy", 110, 104, flip=True)],
                    fg=FG_N, atmos=AIR(810, 465, rays=False, motes_n=10)),
        "s03": dict(bg=KUT(820, 470),
                    cast=[A("salim", 340, 1620, 1.72, "calm", 20, 30),
                          A("yusuf", 520, 1620, 1.70, "calm", 20, 30),
                          A("maryam", 700, 1620, 1.68, "calm", 20, 30)],
                    fg=FG_R, atmos=AIR(820, 470)),
        "s04": dict(bg=KUT(830, 475),
                    cast=[A("salim", 470, 1620, 1.95, "worried", 86, 90)],
                    fg=FG_G, atmos=AIR(830, 475, rays=False)),
        "s05": dict(bg=KUT(840, 480),
                    cast=[A("salim", 470, 1620, 2.00, "sad", 100, 94)],
                    fg=FG_N, atmos=AIR(840, 480, rays=False, motes_n=8)),
        "s06": dict(bg=KUT(850, 480),
                    cast=[A("salim", 470, 1620, 2.05, "sorry", 86, 90)],
                    fg=FG_L, atmos=AIR(850, 480, rays=False)),
        "s07": dict(bg=KUT(860, 480),
                    cast=[A("yusuf", 600, 1620, 1.95, "calm", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.78, "worried", 20, 30)],
                    fg=FG_R, atmos=AIR(860, 480)),
        "s08": dict(bg=KUT(870, 480),
                    cast=[A("hagg", 680, 1610, 2.00, "happy", 110, 104, flip=True),
                          A("yusuf", 380, 1620, 1.75, "happy", 20, 30)],
                    fg=FG_G, atmos=AIR(870, 480, rays=False)),
        "s09": dict(bg=KUT(880, 480),
                    cast=[A("salim", 470, 1620, 2.00, "calm", 110, 96)],
                    fg=FG_GL, atmos=AIR(880, 480)),
        # ---- act 2
        "s10": dict(bg=KUT(880, 480),
                    cast=[A("salim", 460, 1620, 2.00, "worried", 110, 96),
                          A("hagg", 760, 1610, 1.85, "calm", 60, 66, flip=True)],
                    fg=FG_L, atmos=AIR(880, 480)),
        "s11": dict(bg=KUT(880, 480),
                    cast=[A("karim", 600, 1620, 1.95, "grin", 110, 104, flip=True),
                          A("maryam", 400, 1620, 1.72, "grin", 110, 104)],
                    fg=FG_N, atmos=AIR(880, 480, rays=False, motes_n=10)),
        "s12": dict(bg=KUT(880, 480),
                    cast=[A("hagg", 700, 1610, 2.05, "grin", 110, 104, flip=True)],
                    fg=FG_R, atmos=AIR(880, 480)),
        "s13": dict(bg=KUT(880, 480),
                    cast=[A("hagg", 660, 1610, 2.00, "calm", 110, 104, flip=True),
                          A("salim", 360, 1620, 1.75, "happy", 20, 30)],
                    fg=FG_G, atmos=AIR(880, 480, rays=False)),
        "s14": dict(bg=KUT(880, 480),
                    cast=[A("karim", 560, 1620, 1.95, "sorry", 100, 94)],
                    fg=FG_L, atmos=AIR(880, 480, rays=False, motes_n=9)),
        "s15": dict(bg=KUT(880, 480),
                    cast=[A("maryam", 560, 1620, 1.95, "sorry", 100, 94)],
                    fg=FG_R, atmos=AIR(880, 480)),
        "s16": dict(bg=KUT(880, 480),
                    cast=[A("hagg", 700, 1610, 2.05, "happy", 110, 104, flip=True),
                          A("salim", 360, 1620, 1.78, "happy", 24, 30)],
                    fg=FG_GL, atmos=AIR(880, 480)),
        "s17": dict(bg=KUT(880, 480),
                    cast=[A("salim", 340, 1620, 1.72, "happy", 110, 96),
                          A("yusuf", 520, 1620, 1.70, "happy", 110, 96),
                          A("karim", 700, 1620, 1.68, "happy", 110, 96)],
                    fg=FG_N, atmos=AIR(880, 480, rays=False)),
        "s18": dict(bg=KUT(880, 480),
                    cast=[A("salim", 470, 1620, 2.00, "grin", 110, 104)],
                    fg=FG_G, atmos=AIR(880, 480)),
        "s19": dict(bg=YARD(820, 430),
                    cast=[A("yusuf", 620, 1620, 1.95, "calm", 100, 94, flip=True),
                          A("salim", 380, 1620, 1.80, "calm", 24, 30)],
                    fg=[Q("fg_grass", n=5, colour="#2A3826")], atmos=AIR(820, 430)),
        "s20": dict(bg=YARD(830, 435),
                    cast=[A("salim", 470, 1620, 2.00, "calm", 110, 104)],
                    fg=[Q("fg_grass", n=5, colour="#2A3826")], atmos=AIR(830, 435)),
        "s21": dict(bg=YARD(840, 440),
                    cast=[A("salim", 380, 1620, 1.80, "happy", 86, 90),
                          A("karim", 600, 1620, 1.76, "happy", 86, 90)],
                    fg=[Q("fg_grass", n=5, colour="#2A3826")], atmos=AIR(840, 440, rays=False)),
        # ---- act 3
        "s22": dict(bg=KUT(820, 470),
                    cast=[A("hagg", 660, 1610, 2.00, "grin", 110, 104, flip=True)],
                    props=[Q("table", x=880, y_top=1500, w=200, h=190)],
                    fg=FG_N, atmos=AIR(820, 470)),
        "s23": dict(bg=KUT(830, 475),
                    cast=[A("hagg", 680, 1610, 2.05, "happy", 110, 104, flip=True)],
                    props=[Q("table", x=880, y_top=1500, w=200, h=190)],
                    fg=FG_L, atmos=AIR(830, 475, rays=False)),
        "s24": dict(bg=KUT(840, 480),
                    cast=[A("salim", 360, 1620, 1.75, "happy", 96, 104),
                          A("maryam", 560, 1620, 1.72, "happy", 96, 104)],
                    props=[Q("table", x=880, y_top=1500, w=200, h=190)],
                    fg=FG_R, atmos=AIR(840, 480)),
        "s25": dict(bg=KUT(850, 480),
                    cast=[A("hagg", 660, 1610, 2.00, "happy", 110, 104, flip=True)],
                    fg=FG_G, atmos=AIR(850, 480)),
        "s26": dict(bg=KUT(860, 480),
                    cast=[A("salim", 380, 1620, 1.78, "grin", 110, 104),
                          A("yusuf", 600, 1620, 1.75, "grin", 110, 104)],
                    fg=FG_GL, atmos=AIR(860, 480, rays=False)),
        "s27": dict(bg=VILL(320, 950),
                    cast=[A("salim", 470, 1620, 2.05, "grin", 110, 104),
                          A("hagg", 800, 1610, 1.80, "happy", 60, 66, flip=True)],
                    fg=[Q("fg_grass", n=5, colour="#26331F")], atmos=[Q("motes", n=12, alpha=50)]),
    },
    moral=dict(palette=["#FBF2E4", "#F5E7D0", "#ECDBBC"],
               props=[Q("table", x=540, y_top=1800, w=260, h=110),
                      Q("jar", x=300, y_base=1850, h=160, w=115),
                      Q("lantern", x=880, y=1700, h=150)]),
)
