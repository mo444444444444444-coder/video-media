#!/usr/bin/env python3
"""Join animated episode clips without duplicating the baked captions; align voice cues."""
import json,sys,subprocess as S
from pathlib import Path
EP=Path('../episodes/ep43').resolve(); B=EP/'build'
m=json.loads((B/'manifest.json').read_text()); CL=m['clips']; ST=m['starts']; TOTAL=m['total']; FPS=24
T='0.500'; P=10


def run(x): S.run(['ffmpeg','-y','-v','error',*x],check=True)

def audio():
 args=[]; fx=[]
 for i in range(27):
  args+=['-i',str(EP/f'audio/ep43_s{i+1:02}.mp3')]; ms=round((ST[i+1]+.35)*1000); fx.append(f'[{i}:a]aresample=48000,adelay={ms}:all=1[a{i}]')
 fx.append(''.join(f'[a{i}]' for i in range(27))+f'amix=inputs=27:normalize=0,alimiter=limit=.85:level=0,apad[mix]')
 run([*args,'-filter_complex',';'.join(fx),'-map','[mix]','-t',str(TOTAL),'-c:a','pcm_s16le',str(B/'motion-audio.wav')])

def seg(k):
 clips=CL[k*P:(k+1)*P]; start=ST[k*P]; end=ST[k*P+len(clips)-1]+clips[-1]['sec']; dur=(ST[(k+1)*P] if (k+1)*P<len(CL) else TOTAL)-start; args=[]; fx=[]; prior='[0:v]';
 for i,c in enumerate(clips):
  args+=['-i',c['file']]
  if i:
   off=ST[k*P+i]-start; fx.append(f'{prior}[{i}:v]xfade=transition={c.get("transition") or "fade"}:duration={T}:offset={off:.3f}[f{i}]'); prior=f'[f{i}]'
 # Internal shot transitions are blended. Segment boundaries are hard cuts on the same timestamp.
 fx.append(prior+'format=yuv420p[video]'); dst=B/f'animated-seg{k}.mp4'; temp=B/f'.animated-seg{k}.mp4'
 run([*args,'-filter_complex_threads','3','-filter_complex',';'.join(fx),'-map','[video]','-t',f'{dur:.3f}','-c:v','libx264','-threads','3','-preset','ultrafast','-crf','18',str(temp)]);temp.replace(dst)
 print('segment',k,'ok',flush=True)

def join():
 listing=B/'motion-segs.txt';listing.write_text(''.join(f"file '{B/f'animated-seg{k}.mp4'}'\n" for k in range(3)))
 dst=EP/'out'/'ep43_risala_fi_alsalla_r3_1080x1920.mp4';temp=EP/'out'/'.m43-output.mp4'
 run(['-f','concat','-safe','0','-i',str(listing),'-i',str(B/'motion-audio.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-t',str(TOTAL),'-movflags','+faststart',str(temp)]);temp.replace(dst)
 (B/'timing.json').write_text(json.dumps(dict(episode='ep43',total_sec=TOTAL,scenes=[dict(scene=c.get('sc',{}).get('n'),start=s,end=round(s+c['sec'],2),sec=c['sec'],kind=c['kind']) for c,s in zip(CL,ST)]),ensure_ascii=False,indent=1))
 print(dst,flush=True)

if __name__=='__main__':
 for a in sys.argv[1:]:
  if a=='audio':audio()
  elif a=='join':join()
  else:seg(int(a))
