#!/usr/bin/env python3
"""Feet must sit at least 150px above the caption bar (720x1280 delivery)."""
import json,subprocess,sys
from pathlib import Path
import numpy as np
from PIL import Image
PLUM=np.array([0x35,0x24,0x38])
COLS=[np.array(c) for c in [(0x6B,0x4A,0x2F),(0x4A,0x32,0x20),(0x48,0x6D,0x8D),(0x31,0x54,0x71)]]
def shot(src,t):
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',src,'-frames:v','1','-vf','scale=720:1280','/tmp/_clr.png'],check=True)
    return np.asarray(Image.open('/tmp/_clr.png').convert('RGB')).astype(int)
def measure(a):
    h,w,_=a.shape
    card=None
    for y in range(int(h*0.55),h):
        if np.sum(np.all(np.abs(a[y]-PLUM)<20,axis=1))>250: card=y;break
    if card is None: return None,None
    feet=None
    for y in range(int(h*0.45),max(int(h*0.45),card-6)):
        seg=a[y,200:520]
        n=sum(int(np.sum(np.all(np.abs(seg-c)<26,axis=1))) for c in COLS)
        if n>25: feet=y
    return card,feet
def main(master,ep):
    man=json.loads((Path(ep)/'build-motion'/'manifest.json').read_text())
    res=[]
    for i,c in enumerate(man['clips']):
        a=shot(master,man['starts'][i]+c['sec']*0.55)
        card,feet=measure(a)
        if card is None or feet is None: continue
        res.append((card-feet,i))
    res.sort()
    print('worst 6 (clearance_px, clip):',[(int(d),i) for d,i in res[:6]])
    print('PASS' if res and res[0][0]>=150 else 'FAIL','worst',int(res[0][0]) if res else None)
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
