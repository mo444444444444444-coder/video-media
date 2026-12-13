#!/usr/bin/env python3
"""Analytic clearance: actor feet vs caption card top, from the stage spec."""
import json,sys,importlib
from pathlib import Path
CARD_TOP_576={2:812,3:796}
def main(ep):
    sys.path.insert(0,str(Path(__file__).parent))
    st=importlib.import_module(f'stage_ep{ep}')
    man=json.loads(Path(f'../episodes/ep{ep}/build-motion/manifest.json').read_text())
    worst=(10**9,None,None)
    for i,c in enumerate(man['clips']):
        if c['kind']!='scene': continue
        shots=st.SHOTS[i]; cast=shots[1]
        if not cast: continue
        # actor y values come from the shot tuple; fall back to the renderer default
        ymax=0
        for actor in cast:
            yv=getattr(st,f'Y_{actor}',None)
            if yv is None:
                yv=shots[2] if isinstance(shots[2],(int,float)) else None
            if yv: ymax=max(ymax,yv)
        if not ymax: continue
        feet=(ymax*0.53333-40+2)*1.25
        clear=CARD_TOP_576[2]*1.25-feet
        if clear<worst[0]: worst=(clear,i,ymax)
    print('worst clearance %.0f px (clip %s, stage y %s)'%worst if worst[1] is not None else 'no data')
main(sys.argv[1])
