#!/usr/bin/env python3
"""Approved motion rig applied scene by scene to episode 40. Atomic clip writes."""
import asyncio, math,json,sys,subprocess,time,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from paperart import Canvas
from scene_engine import BG,PROPS
from plan_ep40 import PLAN
import motion_test as R
from ep40_voices import DIALOGUE

EP=Path('../episodes/ep40'); BUILD=EP/'build'
CAPTIONS_PATH=EP/'captions.json'
CAPTIONS=json.loads(CAPTIONS_PATH.read_text(encoding='utf-8'))
assert len(CAPTIONS)==29 and all(len(CAPTIONS[f'{i:02}'])==2 for i in range(1,28))
W,H,FPS=R.W,R.H,R.FPS
POSES=[(18,79,98,36),(13,50,69,24),(30,88,48,22),(33,67,106,65),(12,68,37,27),(25,111,73,45),(22,90,124,74),(45,121,87,51),(12,36,65,21)]


def put_text(im,lines):
 d=ImageDraw.Draw(im);d.rounded_rectangle((38,306,538,526),27,fill='#FAEED7',outline='#AC8066',width=2)
 for i,line in enumerate(lines):
  font=ImageFont.truetype(str(R.FONTS/'NotoSansArabic-Bold.ttf'),(47,25,22)[i]); d.text((288,365+i*52),line,font=font,anchor='mm',direction='rtl',language='ar',fill='#29343C')


def camera(m,u):
 e=.5-.5*math.cos(math.pi*u)
 return {'push':(1.022+.09*e,.50,.57),'pull':(1.12-.095*e,.50,.49),'pan_r':(1.11,.11+.76*e,.49),'pan_l':(1.11,.91-.82*e,.49),
 'tilt_up':(1.10,.50,.85-.72*e),'tilt_down':(1.10,.50,.13+.70*e),'diag_bl':(1.08,.8-.65*e,.16+.65*e),'diag_br':(1.10,.13+.71*e,.17+.61*e),
 'diag_tr':(1.09,.13+.74*e,.8-.72*e),'diag_tl':(1.09,.88-.76*e,.82-.68*e),'breathe':(1.04+.053*math.sin(math.pi*u),.48+.12*e,.50),
 'drift':(1.07+.038*e,.65-.33*e,.29+.31*e),'in':(1.025+.09*e,.50,.53),'out':(1.11-.084*e,.48,.5)}.get(m,(1.08,.2+.62*e,.48))


def render(i,c,sig):
 plate=PLAN['plates']['title' if not i else f's{i:02d}'] if i<28 else PLAN['plates']['s27']; kind=c['kind']; sec=c['sec']; n=round(sec*FPS); sc=c.get('sc',{}); lines=CAPTIONS[f'{i:02}']; speaker=DIALOGUE.get(i,('narrator',''))[0]
 pcm=np.empty(0); shift=.35
 if kind=='scene':
  pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(EP/f'audio/ep40_s{i:02d}.mp3'),'-f','s16le','-ar','24000','-ac','1','-']),dtype='<i2').astype(np.float32)/32768
 def vol(t):
  a=max(0,round((t-shift-.020)*24000));b=max(0,min(len(pcm),round((t-shift+.020)*24000))); return float(np.sqrt(np.mean(pcm[a:b]**2))) if b>a else 0
 rms=[vol(j/FPS) for j in range(n)]; limit=max(.02,float(np.quantile([r for r in rms if r>.006],.85))) if len(pcm) else 1
 cv=Canvas(R=0.6,seed=120+i)
 bg,kw=plate['bg']; BG[bg](cv,**kw)
 import cinema as C
 C.apply(cv,plate.get('depth'));C.apply(cv,plate.get('fog'))
 for p,v in plate.get('props',[]):
  if p not in ('kite40','string_line'): PROPS[p](cv,**v)
 C.apply(cv,plate.get('atmos')); C.apply(cv,plate.get('fg'))
 base=cv.finish(grain=.58,vig=.16,scrim=.24).convert('RGBA').resize((W,H),Image.Resampling.LANCZOS)
 out=BUILD/f'clip{i:02}.mp4'; tmp=BUILD/f'.m40-{i:02}.mp4'
 cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=1080:1920:flags=lanczos,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17',str(tmp)]
 raw=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 actors=plate.get('cast',[]); selected=next((k for k,(name,v) in enumerate(actors) if name==speaker),-1)
 hand_range={k:[] for k in range(len(actors))}; blinks={k:[] for k in range(len(actors))}
 for j,r in enumerate(rms):
  t=j/FPS; u=j/(n-1); frame=base.copy(); lay=Image.new('RGBA',(W,H)); hands=[]
  for k,(name,v) in enumerate(actors):
   name={'hagg':'vendor'}.get(name,name); x=v['x']*.53333; y=v['y']*.53333 - (16 if i in (16,18,20,24) else 0); s=v['s']*.57
   side=-1 if v.get('flip') else 1
   if i in (0,23,26,27,28): side=1 if v['x']>540 else -1
   if i in (2,3,4,6,17,20,22) and len(actors)==2: side=-1 if v['x']<540 else 1
   if i in (1,12,14,15,16,18,19): x=min(399,max(191,x))
   x=min(451,max(125,x)); close=i in (1,5,14,16,18,25) and k==0
   if close:s*=1.06
   pv=POSES[(i*2+k*3)%len(POSES)]; start,first,peak,settle=pv
   if i in (7,8,20,22,23,27) and k==0:start+=36; first+=21; peak=min(146,peak+32)
   if i in (9,11,17) and k==0:peak+=26
   l1=.70+(i%4)*.31+k*.38; l2=2.55+(i%3)*.48; l3=max(l2+.50,len(pcm)/24000-.38)
   action=R.interp([(0,start),(l1,first),(l2,peak),(l3,first*.8),(sec-.15,settle)],t) + 4*math.sin(t*(1.7+k*.5)); wrist=8+12*math.sin(t*2.2+i*.43)+13*u
   nod=R.interp([(0,-4*side),(.7,0),(l1+1,12*side),(l3,-6*side),(sec-.25,4*side)],t)+math.sin(t*3+k)*1.8
   blink=1.
   for when in (.73+(i%5)*.22+k*.34,4.2+k*.4+(i%3)*.25,7.9+(i%4)*.12):
    z=abs(t-when)/.12
    if z<1:blink=min(blink,z*z)
   blinks[k].append(blink)
   y+=math.sin(t*2.0+k)*2
   amp=(min(1,max(0,(r-.011)/max(.012,limit-.011)))**.57) if k==selected else 0
   coat,_,_=R.pal(name)
   R.limb(lay,x-side*46*s,y-194*s,13+4*math.sin(t*2.1+k),14,-side,s,coat)
   R.torso(lay,x,y,s,name)
   hd=R.face(name,s,nod,blink,amp,t); lay.alpha_composite(hd,(round(x-hd.width/2 + nod*.41*s),round(y-266*s-hd.height/2 + 2*math.sin(t*3.2))))
   hand=R.limb(lay,x+side*47*s,y-194*s,action,wrist,side,s,coat); hands.append(hand);hand_range[k].append(hand[1])
  kite_layer=Image.new('RGBA',(W,H)); dk=ImageDraw.Draw(kite_layer)
  for p,v in plate.get('props',[]):
   if p!='kite40': continue
   x,y=v['x']*.533,v['y']*.533; s=v['s']*.63; angle=v.get('angle',0)
   airborne=i in (0,1,2,8,10,23,24,25,26,27,28)
   if i in (0,23,24,25,26,27,28): x+=19*math.sin(t*1.84); y-=45*u+11*math.sin(t*2.1); angle+=14*math.sin(t*1.73+.5)
   elif airborne: x+=9*math.sin(t*2); y+=5*math.sin(t*2.2); angle+=8*math.sin(t*2)
   else: angle+=6*math.sin(t*1.4); y+=4*math.sin(t*2)
   if i==7 and len(hands)>1: x,y=hands[1][0]-18,min(744,hands[1][1]+37)
   if i in (9,11): x,y=min(441,max(124,x)),min(751,y)
   if i in (0,23,26,27,28):
    if i==26: x=88+8*math.sin(t*1.7); y=min(y,378)
    elif i in (0,28): x=451+12*math.sin(t*1.28); y=195-31*u+11*math.sin(t*1.8)
    else: x=min(506,max(461,x+35)); y=min(y,431)
   if i in (15,16,17,18,20,21,22) and hands:
    x,y=hands[0][0]+18,hands[0][1]-23
   if i in (0,8,10,23,24,25,26,27,28):
    holder=next((k for k,(_,v) in enumerate(actors) if v['x']>540),0) if i in (0,23,27,28) else next((k for k,(_,v) in enumerate(actors) if v['x']<540),0) if i==26 else 0
    origin=hands[holder] if hands else (-20,832)
    a=(x-2,y+13); dk.line([origin,((origin[0]+a[0])/2+3,(origin[1]+a[1])/2+8),a],fill='#FFF1D9',width=3)
   if i in (7,9,11) and hands: dk.line([hands[0],(x,y+15)],fill='#FFF1D9',width=2)
   R.kite(kite_layer,x,y,angle,s,tail=v.get('tail',False),red=v.get('red',False))
  frame.alpha_composite(lay);frame.alpha_composite(kite_layer)
  z,cx,cy=camera(c['motion'],u); rw,rh=W/z,H/z; xx=(W-rw)*cx; yy=(H-rh)*cy
  frame=frame.transform((W,H),Image.Transform.EXTENT,(xx,yy,xx+rw,yy+rh),Image.Resampling.BICUBIC).convert('RGB')
  if kind=='scene': R.subtitle(frame,lines)
  else: put_text(frame,lines)
  raw.stdin.write(frame.tobytes())
 raw.stdin.close(); assert raw.wait()==0
 for k in hand_range: assert max(hand_range[k])-min(hand_range[k])>20 and min(blinks[k])<.1,(i,k)
 tmp.replace(out)
 (BUILD/f'.m40-{i:02}.ok').write_text(sig)
 print(i,c['kind'],speaker,c['motion'],n,'frames','arms',[(round(max(v)-min(v))) for v in hand_range.values()],flush=True)

if __name__=='__main__':
 m=json.loads((BUILD/'manifest.json').read_text()); sig=hashlib.sha256(b''.join(Path(n).read_bytes() for n in ['animate_ep40.py','motion_test.py','plan_ep40.py','../episodes/ep40/build/manifest.json',CAPTIONS_PATH])).hexdigest()
 args=sys.argv[1:]; indices=list(map(int,args[1:])) if args[0]=='--only' else list(range(int(args[0]),int(args[1])+1)); start=time.monotonic()
 for i in indices:
  c=m['clips'][i]; state=BUILD/f'.m40-{i:02}.ok'; dst=BUILD/f'clip{i:02}.mp4'
  if state.exists() and state.read_text()==sig and dst.exists() and dst.stat().st_size>30000: continue
  if time.monotonic()-start>74: print('budget stop',i,flush=True); break
  render(i,c,sig)
