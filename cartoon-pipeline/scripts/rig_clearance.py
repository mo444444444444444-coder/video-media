#!/usr/bin/env python3
"""Numeric caption clearance from the rig: actor foot line vs caption card top (no pixels)."""
import re,sys,json,importlib
from pathlib import Path
def ep_data(ep):
    src=Path(f'animate_ep{ep}.py').read_text(encoding='utf-8')
    m=re.search(r"actors=\[\(name, \{'x'.*?'y':\(?\{([^}]*)\}",src,re.S)
    ytab={}
    if m:
        for k,v in re.findall(r"'(\w+)':(-?\d+)",m.group(1)): ytab[k]=int(v)
    raise_amt=40.0 if re.search(r"\*\.53333 - 40",src) else 0.0
    card=re.search(r"d\.rounded_rectangle\(\(40,(\d+),536,(\d+)\)",src)
    card_top=int(card.group(1)) if card else 812
    return ytab,raise_amt,card_top
def main(ep):
    ytab,raise_amt,card=ep_data(ep)
    sys.path.insert(0,'.')
    st=importlib.import_module(f'stage_ep{ep}')
    p=Path(f'../episodes/ep{ep}/build-motion/manifest.json')
    if not p.exists(): p=Path(f'../episodes/ep{ep}/build/manifest.json')
    man=json.loads(p.read_text())
    out=[]
    for i,c in enumerate(man['clips']):
        if c['kind']!='scene': continue
        cast=st.SHOTS[i][1]; dist=st.SHOTS[i][3]
        if not cast or dist not in ytab: continue
        low=0
        for k,name in enumerate(cast):
            y=(ytab[dist]+(k%2)*38)*0.53333 - raise_amt - (16 if i in (16,18,20,24) else 0)
            s=2.0*(1.30 if 'granny' in str(name) else 1.0)
            low=max(low,y+2+2*s*0.6)
        out.append((round((card-low)*1.25),i,dist))
    out.sort()
    print(f'ep{ep} card_top={card} raise={raise_amt} ytab={ytab}')
    print(f'  worst {out[:4]}  ->  {"PASS" if out[0][0]>=150 else "FAIL"}')
for e in sys.argv[1:]: main(e)
