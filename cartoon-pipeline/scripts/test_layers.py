from scene_engine import A, Q

PLAN = dict(
    ep="test", tint=("#FFD9A6", 0.08), grain=1.0, vig=0.28,
    plates={
        "t1": dict(bg=("field", dict(sun_x=820, sun_y=420, crop="wheat")),
                   cast=[A("salim", 470, 1640, 1.95, "happy", 100, 94)],
                   props=[Q("basket", x=820, y_base=1690, w=160, h=110)],
                   fg=[Q("fg_palm", side="right", h=1050, x=1010),
                       Q("fg_grass", n=5)],
                   atmos=[Q("sun_haze", x=820, y=420, alpha=44),
                          Q("rays", x=820, y=420, alpha=14),
                          Q("motes", n=16, alpha=55)]),
        "t2": dict(bg=("village", dict(sun_x=320, sun_y=950)),
                   cast=[A("granny", 700, 1630, 1.85, "happy", 96, 102, flip=True),
                         A("salim", 380, 1640, 1.80, "happy", 24, 30)],
                   fg=[Q("fg_palm", side="left", h=1150, x=80),
                       Q("fg_grass", n=4, colour="#2A3826")],
                   atmos=[Q("motes", n=14, alpha=50)]),
        "t3": dict(bg=("courtyard", dict(sun_x=880, sun_y=460, stage=2, tree_x=250, tree_h=430)),
                   cast=[A("salim", 470, 1640, 2.0, "grin", 110, 104)],
                   fg=[Q("fg_palm", side="left", h=980, x=60),
                       Q("fg_grass", n=4)],
                   atmos=[Q("sun_haze", x=880, y=460, alpha=40)]),
    },
    moral=dict(palette=["#FBF3E6", "#F4E7D2", "#EBD8BC"], props=[Q("jar", x=300, y_base=1850, h=160, w=115)]),
)
