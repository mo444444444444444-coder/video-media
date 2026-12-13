#!/usr/bin/env python3
"""Join animated episode clips without duplicating the baked captions; align voice cues."""
import json,sys,subprocess as S
from pathlib import Path
from animate_ep31 import captions_overlay,CAPTIONS
from PIL import Image
EP=Path('../episodes/ep31').resolve(); B=EP/'build-motion'
m=json.loads((B/'manifest.json').read_text()); CL=m['clips']; ST=m['starts']; TOTAL=m['total']; FPS=24
T='0.500'; P=10


def run(x): S.run(['ffmpeg','-y','-v','error',*x],check=True)

def audio():
 args=[]; fx=[]
 for i in range(27):
  args+=['-i',str(EP/f'audio/ep31_s{i+1:02}.mp3')]; ms=round((ST[i+1]+.35)*1000); fx.append(f'[{i}:a]aresample=48000,adelay={ms}:all=1[a{i}]')
 fx.append(''.join(f'[a{i}]' for i in range(27))+f'amix=inputs=27:normalize=0,alimiter=limit=.85:level=0,apad[mix]')
 run([*args,'-filter_complex',';'.join(fx),'-map','[mix]','-t',str(TOTAL),'-c:a','pcm_s16le',str(B/'motion-audio.wav')])

def seg(k):
 left=k*P; right=min(len(CL),left+P)
 cuts=[round(v*FPS) for v in ST]+[round(TOTAL*FPS)]
 args=[]; fx=[]
 for i in range(left,right):
  args+=['-i',CL[i]['file']]; n=cuts[i+1]-cuts[i]
  fx.append(f'[{i-left}:v]trim=end_frame={n},setpts=PTS-STARTPTS[c{i}]')
 fx.append(''.join(f'[c{i}]' for i in range(left,right))+f'concat=n={right-left}:v=1:a=0,setsar=1,settb=1/24,setpts=N[base]')
 for i in range(left,right):
  overlay,_=captions_overlay(CAPTIONS[f'{i:02}'],CL[i]['kind']); overlay.save(B/f'cap{i:02}.png')
 # One transparent still per caption. Timestamp it on the hard-cut frame.
 listing=B/f'caps{k}.txt'
 listing.write_text(''.join(f"file '{B/f'cap{i:02}.png'}'\noption framerate 24\n" for i in range(left,right)))
 args+=['-f','concat','-safe','0','-i',str(listing)]
 pts='0'
 for i in reversed(range(left,right)):
  pts=f'if(eq(N,{i-left}),{cuts[i]-cuts[left]},{pts})'
 fx.append(f"[{right-left}:v]settb=1/24,setpts='{pts}',scale=1080:1920:flags=lanczos,format=rgba[caps]")
 fx.append('[base][caps]overlay=format=yuv420:eof_action=repeat:repeatlast=1,format=yuv420p[video]')
 dst=B/f'animated-seg{k}.mp4'; temp=B/f'.animated-seg{k}.mp4'
 run([*args,'-filter_complex_threads','3','-filter_complex',';'.join(fx),'-map','[video]','-r','24','-c:v','libx264','-threads','4','-preset','ultrafast','-crf','18',str(temp)])
 actual=int(S.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',str(temp)])); assert actual==cuts[right]-cuts[left],(actual,cuts[right]-cuts[left]); temp.replace(dst)
 print('segment',k,'ok',actual,flush=True)

def join():
 listing=B/'motion-segs.txt';listing.write_text(''.join(f"file '{B/f'animated-seg{k}.mp4'}'\n" for k in range(3)))
 dst=EP/'out'/'ep31_alkhair_yaood_r6_1080x1920.mp4';temp=EP/'out'/'.m31-output.mp4'
 run(['-f','concat','-safe','0','-i',str(listing),'-i',str(B/'motion-audio.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-t',str(TOTAL),'-movflags','+faststart',str(temp)]);temp.replace(dst)
 (B/'timing.json').write_text(json.dumps(dict(episode='ep31',total_sec=TOTAL,scenes=[dict(scene=c.get('sc',{}).get('n'),start=s,end=round(s+c['sec'],2),sec=c['sec'],kind=c['kind']) for c,s in zip(CL,ST)]),ensure_ascii=False,indent=1))
 print(dst,flush=True)

if __name__=='__main__':
 for a in sys.argv[1:]:
  if a=='audio':audio()
  elif a=='join':join()
  else:seg(int(a))
