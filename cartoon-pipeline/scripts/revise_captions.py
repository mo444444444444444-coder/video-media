#!/usr/bin/env python3
"""Rebuild a changed segment from original uncaptioned clips and reviewed caption JSON."""
import json, math, subprocess as S, sys
from pathlib import Path
from assemble_long import parse_ts
from render_episode import FADE

def run(args): S.run(['ffmpeg','-y','-v','error',*args],check=True)
def info(p): return json.loads(S.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=width,height,nb_read_packets','-of','json',str(p)]))['streams'][0]

i,stage=sys.argv[1:];ep=Path(f'../episodes/ep{i}').resolve();b=ep/'build';r=b/'caption-revision';r.mkdir(exist_ok=True); man=json.loads((b/'manifest.json').read_text());caps=json.loads((ep/'captions.json').read_text());assert len(caps)==29; clips,starts=man['clips'],man['starts'];
if stage=='join':
 p=r/'segments.txt';p.write_text(''.join(f"file '{r/f'seg{k}.mp4' if (r/f'seg{k}.mp4').is_file() else b/f'seg{k}.mp4'}'\n" for k in range(3))); src=Path(f'/downloads/logs/ep{i}-1080.mp4');dst=r/'master.mp4';tmp=r/'.master.mp4';run(['-f','concat','-safe','0','-i',str(p),'-i',str(src),'-map','0:v','-map','1:a','-c','copy','-t',str(man['total']),'-movflags','+faststart',str(tmp)]);assert info(tmp)==info(src);tmp.replace(dst);print(i,stage,flush=True);sys.exit()
k=int(stage); j=k*10; end=min(j+10,len(clips));group=clips[j:end];origin=starts[j]; original=b/f'seg{k}.mp4'; n=int(info(original)['nb_read_packets']);ass=b/f'seg{k}.ass'; lines=[]; changes=[]
for l in ass.read_text().splitlines(keepends=True):
 if l.startswith('Dialogue:'):
  parts=l.rstrip('\r\n').split(',',9)
  if parts[3]=='Cap':
   st,en=(parse_ts(t)+origin for t in parts[1:3]); mid=(st+en)/2
   candidates=[a for a in range(1,28) if starts[a]+.44<=mid<=starts[a]+clips[a]['sec']-.29]
   assert len(candidates)==1,(k,mid,candidates)
   a=candidates[0];text='\\N'.join(caps[f'{a:02}']);
   if text!=parts[-1]: changes.append(a); parts[-1]=text; l=','.join(parts)+'\n'
 lines.append(l)
if not changes: print('unchanged',i,k,flush=True);sys.exit()
ass=r/f'seg{k}.ass'; ass.write_text(''.join(lines));args=[]; filters=[]; prev='[0:v]'
for a,c in enumerate(group):
 args+=['-threads','2','-i',c['file']]
 if a:
  offset=starts[j+a]-origin; filters.append(f'{prev}[{a}:v]xfade=transition={c.get("transition") or "fade"}:duration={FADE}:offset={offset:.3f}[x{a}]');prev=f'[x{a}]'
filters.append(f'{prev}ass={ass}[out]');tmp=r/f'.seg{k}.mp4'; out=r/f'seg{k}.mp4';run([*args,'-filter_complex_threads','3','-filter_complex',';'.join(filters),'-map','[out]','-c:v','libx264','-threads','4','-preset','ultrafast','-crf','17','-pix_fmt','yuv420p','-frames:v',str(n),str(tmp)]);assert info(tmp)==info(original);tmp.replace(out);print(i,k,changes,n,flush=True)
