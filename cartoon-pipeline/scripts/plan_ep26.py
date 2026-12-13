"""plan_ep26 - «الوَقتُ أَثمَنُ مِنَ الذَّهَب» (حكايات القرية ٢٦) - 29 plates.

Act 1 (1-5)   الفناء والبيت، صباح       K.kitchen + E3.courtyard
Act 2 (6-12)  الكُتّاب، تأخير            D.kuttab
Act 3 (13-27) الصباح التالي والمَساء     E3.courtyard + D.kuttab + K.village
"""
from scene_engine import A, Q

KIT = lambda shift=0: ("kitchen", dict(jars=3, table_shift=shift))
YARD = lambda sx=820, sy=430, st=2, tx=250, th=430, night=False: (
    "courtyard", dict(sun_x=sx, sun_y=sy, stage=st, tree_x=tx, tree_h=th, night=night))
KUT = lambda sx=800, sy=460, books=True: ("kuttab", dict(sun_x=sx, sun_y=sy, books=books))
VILL = lambda sx=320, sy=950, night=False: ("village", dict(sun_x=sx, sun_y=sy, night=night))

PLAN = dict(
    ep="ep26",
    tint=("#FFE9CC", 0.10),
    grain=1.1,
    vig=0.29,
    plates={
        "title": dict(
            bg=YARD(820, 430),
            cast=[A("salim", 400, 1620, 1.85, "grin", 100, 94),
                  A("granny", 780, 1610, 1.75, "happy", 60, 66, flip=True)],
            props=[Q("ball", x=980, y=1650, r=54)]),
        # ---- act 1
        "s01": dict(bg=YARD(820, 430),
                    cast=[A("granny", 740, 1600, 2.00, "calm", 110, 104, flip=True),
                          A("salim", 400, 1620, 1.80, "happy", 24, 30)]),
        "s02": dict(bg=YARD(830, 435),
                    cast=[A("salim", 470, 1620, 2.00, "grin", 110, 104)]),
        "s03": dict(bg=YARD(840, 440),
                    cast=[A("salim", 470, 1620, 2.05, "grin", 110, 96)],
                    props=[Q("ball", x=700, y=1600, r=56)]),
        "s04": dict(bg=YARD(860, 450),
                    cast=[A("salim", 450, 1620, 2.00, "happy", 110, 96)],
                    props=[Q("ball", x=740, y=1520, r=52)]),
        "s05": dict(bg=YARD(880, 460),
                    cast=[A("salim", 470, 1620, 1.95, "shock", 100, 94)]),
        # ---- act 2: الكُتّاب
        "s06": dict(bg=KUT(800, 460),
                    cast=[A("salim", 460, 1620, 1.90, "worried", 100, 94)]),
        "s07": dict(bg=KUT(810, 465),
                    cast=[A("salim", 470, 1620, 1.95, "sad", 86, 90)],
                    props=[Q("table", x=880, y_top=1500, w=200, h=190)]),
        "s08": dict(bg=KUT(820, 470),
                    cast=[A("hagg", 720, 1610, 2.05, "calm", 96, 102, flip=True),
                          A("salim", 360, 1620, 1.75, "sorry", 20, 30)]),
        "s09": dict(bg=KUT(830, 475),
                    cast=[A("salim", 470, 1620, 1.95, "sorry", 86, 90, sit=1.0)]),
        "s10": dict(bg=KUT(840, 480),
                    cast=[A("salim", 460, 1620, 2.00, "sad", 100, 94)],
                    props=[Q("table", x=180, y_top=1500, w=190, h=180)]),
        "s11": dict(bg=KUT(850, 480),
                    cast=[A("yusuf", 640, 1620, 1.95, "calm", 96, 102, flip=True),
                          A("salim", 380, 1620, 1.80, "sad", 24, 30)]),
        "s12": dict(bg=KUT(860, 480),
                    cast=[A("salim", 480, 1620, 2.05, "sorry", 100, 94)]),
        # ---- act 3
        "s13": dict(bg=KIT(),
                    cast=[A("salim", 470, 1620, 2.00, "calm", 110, 96)]),
        "s14": dict(bg=KIT(),
                    cast=[A("salim", 470, 1620, 1.95, "happy", 110, 96)]),
        "s15": dict(bg=KIT(shift=60),
                    cast=[A("salim", 500, 1620, 1.95, "calm", 96, 104)],
                    props=[Q("table", x=820, y_top=1520, w=200, h=180)]),
        "s16": dict(bg=KUT(820, 460),
                    cast=[A("salim", 470, 1620, 2.00, "grin", 110, 104)]),
        "s17": dict(bg=KUT(830, 465),
                    cast=[A("salim", 480, 1620, 1.95, "happy", 96, 104)],
                    props=[Q("table", x=180, y_top=1520, w=190, h=180)]),
        "s18": dict(bg=KUT(840, 470),
                    cast=[A("hagg", 720, 1610, 2.05, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.80, "happy", 24, 30)]),
        "s19": dict(bg=KUT(850, 475),
                    cast=[A("salim", 470, 1620, 2.00, "grin", 100, 94)]),
        "s20": dict(bg=YARD(820, 430),
                    cast=[A("salim", 420, 1620, 1.85, "happy", 100, 94),
                          A("yusuf", 660, 1620, 1.80, "happy", 86, 90)],
                    props=[Q("table", x=880, y_top=1520, w=190, h=180)]),
        "s21": dict(bg=YARD(830, 435),
                    cast=[A("yusuf", 640, 1620, 1.95, "grin", 110, 104, flip=True),
                          A("salim", 380, 1620, 1.80, "happy", 24, 30)]),
        "s22": dict(bg=YARD(840, 440),
                    cast=[A("salim", 470, 1620, 2.00, "calm", 100, 94)]),
        "s23": dict(bg=YARD(850, 445),
                    cast=[A("granny", 720, 1600, 2.00, "happy", 96, 102, flip=True),
                          A("salim", 380, 1620, 1.80, "happy", 24, 30)]),
        "s24": dict(bg=YARD(860, 450),
                    cast=[A("salim", 480, 1620, 2.00, "grin", 110, 104)]),
        "s25": dict(bg=YARD(870, 455),
                    cast=[A("granny", 700, 1600, 2.05, "happy", 110, 104, flip=True),
                          A("salim", 360, 1620, 1.80, "calm", 24, 30)]),
        "s26": dict(bg=KIT(shift=-40),
                    cast=[A("salim", 520, 1620, 1.95, "happy", 110, 96)],
                    props=[Q("window", box=(180, 700, 420, 1060))]),
        "s27": dict(bg=VILL(320, 950),
                    cast=[A("salim", 470, 1620, 2.05, "grin", 110, 104),
                          A("granny", 800, 1610, 1.80, "happy", 60, 66, flip=True)]),
    },
    moral=dict(palette=["#FDF4E4", "#F7EBD3", "#EFDFC0"],
               props=[Q("table", x=540, y_top=1800, w=260, h=110),
                      Q("lantern", x=300, y=1700, h=150),
                      Q("shelf", x0=680, x1=980, y=1760)]),
)
