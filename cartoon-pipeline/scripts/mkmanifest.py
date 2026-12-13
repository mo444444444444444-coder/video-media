#!/usr/bin/env python3
"""mkmanifest.py <epNN> - rebuild build/manifest.json from the spec + real audio."""
import json, subprocess, sys
from pathlib import Path
ep=sys.argv[1]; epd=Path(f'../episodes/{ep}'); FADE=0.5
spec=json.loads((epd/'spec.json').read_text(encoding='utf-8'))
clips=[]
t=spec.get('title_card') or {}
if t.get('image'): clips.append(dict(kind='title', image=t['image'], sec=float(t.get('sec',4.5)), motion=t.get('motion','in')))
nf=(spec.get('audio') or {}).get('scene_files') or []
for i,sc in enumerate(spec['scenes']):
    c=dict(kind='scene', image=sc['image'], sec=float(sc['sec']), motion=sc.get('motion','in'), sc=sc, transition=sc.get('transition'))
    f=epd/nf[i] if i < len(nf) else None
    if f and f.exists():
        d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f)],capture_output=True,text=True).stdout.strip() or 0)
        c['sec']=round(max(c['sec'], d+1.0),2)
    clips.append(c)
m=spec.get('moral_card') or {}
if m.get('image'): clips.append(dict(kind='moral', image=m['image'], sec=float(m.get('sec',6.0)), motion=m.get('motion','out')))
starts=[];tt=0.0
for i,c in enumerate(clips):
    starts.append(round(tt,3)); tt += c['sec'] - (FADE if i<len(clips)-1 else 0.0)
total=round(starts[-1]+clips[-1]['sec'],3)
for i,c in enumerate(clips): c['file']=str((epd/'build'/f"clip{i:02d}.mp4").resolve())
(epd/'build'/'manifest.json').write_text(json.dumps(dict(clips=clips,starts=starts,total=total),ensure_ascii=False,indent=1),encoding='utf-8')
print('manifest', total)
