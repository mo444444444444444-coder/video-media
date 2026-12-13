#!/usr/bin/env python3
"""scene_engine.py - data-driven plate renderer for «حكايات القرية».

A plate is a dict:  dict(bg=("village", {...}), cast=[...], props=[...])

    python3 scene_engine.py plan_ep20 --out ../episodes/ep20/images --R 2.0 \
        --only title,s01,s02

The plan module lives in scripts/ (plan_epNN.py) and exports PLAN.
Use the A() helper for a character and Q() for a prop to keep plans terse:
    A("salim", 430, 1560, 1.55, "happy", 100, 94)   # name,x,y,s,expr,arm_l,arm_r
    Q("basket", x=200, y_base=1560)
"""
import argparse
import importlib
import sys
from functools import partial

import numpy as np
from PIL import Image

import cinema as C
import decor_lib as D
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
import scenes_ep04 as E4
import scenes_ep05 as E5
import scenes_ep06 as E6
from paperart import Canvas, hx, shade

BG = {
    "village": K.village, "kitchen": K.kitchen, "courtyard": E3.courtyard,
    "market": E4.market, "field": D.field, "forest": D.forest_oasis,
    "kuttab": D.kuttab, "night": D.night_sky,
}

CAST = {
    "salim": F.boy,
    "granny": F.granny,
    "yusuf": partial(F.boy, dress=(198, 210, 220), vest=(94, 108, 122),
                     hair=(52, 40, 34), skin=(186, 130, 88)),
    "seller": E4.seller,
    "sailor": E6.sailor,
    "karim": partial(F.boy, dress=hx("#8FB6C9"), vest=hx("#3E6B4F"),
                     hair=hx("#3A2A1E"), skin=hx("#C98F62")),
    "hagg": partial(F.boy, dress=hx("#EDE8DA"), vest=hx("#8A7A62"),
                    hair=(198, 196, 190), skin=hx("#A9744A")),
    "woman": partial(F.granny, dress=hx("#8E5C7A")),
    "umm": partial(F.granny, dress=hx("#5E7C6A")),
    "maryam": partial(F.boy, dress=hx("#E2A8B6"), vest=hx("#B0567A"),
                      hair=hx("#2E2118"), skin=hx("#D2A077")),
}

PROPS = {
    "jar": P.jar, "ball": P.ball, "sun": P.sun, "moon": P.moon, "hills": P.hills,
    "water": P.water, "ground": P.ground, "palm": P.palm, "house": P.house,
    "window": P.window, "shelf": P.shelf, "table": P.table, "bench": P.bench,
    "bed": P.bed, "lantern": P.lantern, "oil": P.oil, "shards": P.shards,
    "dust": P.dust, "speedlines": P.speedlines, "beam": P.beam, "curtain": P.curtain,
    "rug": P.rug, "basket": P.basket, "boat": P.boat, "birds": P.birds,
    "reeds": P.reeds, "garlic": P.garlic, "stool": P.stool,
    "tree": E3.tree, "jug": E3.jug, "fence": E3.fence, "pots": E3.pots,
    "grass": E3.grass, "laundry": E3.laundry, "leaf_glow": E3.leaf_glow,
    "crate": E4.crate, "sack": E4.sack, "cloth_roll": E4.cloth_roll,
    "stall": E4.stall, "bag": E4.bag, "coins": E4.coins,
    "bird": E5.bird, "nest": E5.nest_basket, "grains": E5.grains, "cup": E5.cup,
    "small_boat": E5.small_boat,
    "kite": E6.kite, "sail_boat": E6.sail_boat, "string_line": E6.string_line,
}


def A(name, x, y, s=1.55, expr="happy", arm_l=12, arm_r=12, **kw):
    """sit=1.0 marks a scene where the caption has the character sitting down.
    The pose itself comes from the shared rig; until it lands the flag is inert."""
    return (name, dict(x=x, y=y, s=s, expr=expr, arm_l=arm_l, arm_r=arm_r, **kw))


def Q(name, **kw):
    return (name, kw)


def tint(cv, colour, alpha):
    arr = np.asarray(cv.img).astype(np.float32)
    c = np.array(hx(colour), dtype=np.float32) / 255.0
    arr = arr * (1 - alpha) + (arr * c) * alpha
    cv.img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def draw_plate(cv, plate):
    """Layer stack: bg -> distant silhouette -> fog -> cast -> props ->
    foreground -> atmosphere -> grain/vignette. Each layer is optional."""
    bg = plate.get("bg")
    if bg:
        name, kw = bg if isinstance(bg, tuple) else (bg, {})
        BG[name](cv, **(kw or {}))
    C.apply(cv, plate.get("depth"))
    C.apply(cv, plate.get("fog"))
    for name, kw in plate.get("cast", []):
        CAST[name](cv, **(kw or {}))
    for name, kw in plate.get("props", []):
        PROPS[name](cv, **(kw or {}))
    C.apply(cv, plate.get("fg"))
    C.apply(cv, plate.get("atmos"))
    if plate.get("finish", True):
        C.finish(cv, grain=plate.get("grain", 0.8), vig=plate.get("vig", 0.30))


def moral_card(cv, palette, props=None):
    cv.fill_grad([(0.0, hx(palette[0])), (0.6, hx(palette[1])), (1.0, hx(palette[2]))])
    K._blobs(cv, [(180, 300, 240, palette[0]), (900, 420, 260, palette[1]),
                  (520, 1600, 340, palette[2]), (1000, 1400, 200, palette[0])], blur=70)
    K._glow(cv, 540, 950, 520, (255, 238, 205), 90, 110)
    lay = cv.layer((0, 0, 1080, 1920))
    edge = shade(hx(palette[2]), 0.78)
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=edge + (150,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), edge)
    cv.paste(lay)
    P.lantern(cv, 132, 150, 175, glow=0.5)
    P.lantern(cv, 948, 150, 175, glow=0.5)
    for name, kw in (props or []):
        PROPS[name](cv, **(kw or {}))
    lay = cv.layer((60, 1820, 1040, 1900))
    lay.line([(80, 1874), (300, 1860), (620, 1872), (1010, 1856)], 12,
             shade(hx(palette[2]), 0.62))
    lay.wobble(amp=1.0, seed=69)
    cv.paste(lay)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--out", required=True)
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    sys.path.insert(0, ".")
    PLAN = importlib.import_module(a.plan).PLAN
    plates = PLAN["plates"]
    all_names = list(plates) + (["moral"] if PLAN.get("moral") else [])
    names = a.only.split(",") if a.only else all_names
    tint_spec = PLAN.get("tint")
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 21)
        if n == "moral":
            spec = PLAN.get("moral") or {}
            moral_card(cv, spec.get("palette", ["#FBF3E2", "#F7EAD2", "#EFDBBB"]),
                       spec.get("props"))
        else:
            draw_plate(cv, plates[n])
        if tint_spec:
            tint(cv, tint_spec[0], tint_spec[1])
        p = f"{a.out}/{n}.png"
        cv.save(p, grain=PLAN.get("grain", 1.0), vig=PLAN.get("vig", 0.28))
        print("wrote", p, flush=True)


if __name__ == "__main__":
    main()
