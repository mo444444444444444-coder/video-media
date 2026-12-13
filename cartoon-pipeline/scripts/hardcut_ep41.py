#!/usr/bin/env python3
"""Approved motion rig applied scene by scene to episode 40. Atomic clip writes."""
import asyncio, math,json,sys,subprocess,time,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from paperart import Canvas
from scene_engine import BG,PROPS
from stage_ep41 import SHOTS,stage
from PIL import ImageChops
import motion_test as R
from speak_ep41 import speakers
from paperart import hx
_base_pal=R.pal
R.pal=lambda name: ('#A1BDCF','#4B637C','#30252C') if name=='yusuf' else _base_pal(name)

EP=Path('../episodes/ep41'); BUILD=EP/'build-hardcut'
CAPTIONS_PATH=EP/'captions.json'
CAPTIONS=json.loads(CAPTIONS_PATH.read_text(encoding='utf-8'))
assert len(CAPTIONS)==30 and all(len(CAPTIONS[f'{i:02}'])==2 for i in range(1,28))
W,H,FPS=R.W,R.H,R.FPS
POSES=[(18,79,98,36),(13,50,69,24),(30,88,48,22),(33,67,106,65),(12,68,37,27),(25,111,73,45),(22,90,124,74),(45,121,87,51),(12,36,65,21)]


def put_text(im,lines):
 d=ImageDraw.Draw(im);d.rounded_rectangle((38,306,538,526),27,fill='#FAEED7',outline='#AC8066',width=2)
 for i,line in enumerate(lines):
  font=ImageFont.truetype(str(R.FONTS/'NotoSansArabic-Bold.ttf'),(47,25,22)[i]); d.text((288,365+i*52),line,font=font,anchor='mm',direction='rtl',language='ar',fill='#29343C')


def captions_overlay(lines,kind):
 im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
 if kind=='scene':
  d.rounded_rectangle((40,810,536,979),23,fill='#281F37',outline='#ECC8A5',width=2)
  for j,txt in enumerate(lines):
   for size in (43,41,39,37,35,33,32):
    f=ImageFont.truetype(str(R.FONTS/'NotoSansArabic-Bold.ttf'),size); l,t,r,b=d.textbbox((0,0),txt,font=f,direction='rtl',language='ar');
    if b-t<=69 and r-l<=453: break
   else: raise ValueError((txt,r-l,b-t))
   d.text(((W-(r-l))/2-l,820+j*73+(70-(b-t))/2-t),txt,font=f,fill='#FFFFFF',direction='rtl',language='ar')
  d.rounded_rectangle((202,35,374,75),20,fill='#FFF7E9')
  d.ellipse((218,51,226,59),fill='#D99577')
  d.text((292,56),CAPTIONS['badge'][0],font=R.BADGE,direction='rtl',language='ar',anchor='mm',fill='#291F36')
 else:
  d.rounded_rectangle((30,172,546,400),28,fill='#FAE0C7',outline='#BD786E',width=3)
  for j,txt in enumerate(lines):
   size=(40,29,21)[j]; f=ImageFont.truetype(str(R.FONTS/'NotoSansArabic-Bold.ttf'),size); l,t,r,b=d.textbbox((0,0),txt,font=f,direction='rtl',language='ar'); assert r-l<=480;d.text(((W-(r-l))/2-l,196+j*65+(58-(b-t))/2-t),txt,font=f,fill='#30213F',direction='rtl',language='ar')
 return im,im.getbbox()

def camera(m,u):
 e=.5-.5*math.cos(math.pi*u)
 return {'push':(1.022+.09*e,.50,.57),'pull':(1.12-.095*e,.50,.49),'pan_r':(1.11,.11+.76*e,.49),'pan_l':(1.11,.91-.82*e,.49),
 'tilt_up':(1.10,.50,.85-.72*e),'tilt_down':(1.10,.50,.13+.70*e),'diag_bl':(1.08,.8-.65*e,.16+.65*e),'diag_br':(1.10,.13+.71*e,.17+.61*e),
 'diag_tr':(1.09,.13+.74*e,.8-.72*e),'diag_tl':(1.09,.88-.76*e,.82-.68*e),'breathe':(1.04+.053*math.sin(math.pi*u),.48+.12*e,.50),
 'drift':(1.07+.038*e,.65-.33*e,.29+.31*e),'in':(1.025+.09*e,.50,.53),'out':(1.11-.084*e,.48,.5)}.get(m,(1.08,.2+.62*e,.48))


def render(i,c,sig):
 set_id,names,holder,distance=SHOTS[i]; kind=c['kind']; sec=c['sec']; n=round(sec*FPS); lines=CAPTIONS[f'{i:02}']; speaker=speakers.get(i,'narrator')
 actors=[(name, {'x':x,'y':({'close':1360,'two':1315,'wide':1305}[distance] + (k%2)*23), 's':{'close':(1.94 if len(names)==1 else 1.36),'two':(1.61 if len(names)==1 else 1.29),'wide':(1.12 if len(names)==3 else 1.37)}[distance], 'flip': x>540}) for k,(name,x) in enumerate(zip(names,([461+(i%4)*55] if len(names)==1 else [343,737] if len(names)==2 else [260,540,820])))];
 pcm=np.empty(0); shift=.35
 if kind=='scene':
  pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(EP/f'audio/ep41_s{i:02d}.mp3'),'-f','s16le','-ar','24000','-ac','1','-']),dtype='<i2').astype(np.float32)/32768
 def vol(t):
  a=max(0,round((t-shift-.020)*24000));b=max(0,min(len(pcm),round((t-shift+.020)*24000))); return float(np.sqrt(np.mean(pcm[a:b]**2))) if b>a else 0
 rms=[vol(j/FPS) for j in range(n)]; limit=max(.02,float(np.quantile([r for r in rms if r>.006],.85))) if len(pcm) else 1
 cv=Canvas(R=0.6,seed=241+i); stage(cv,set_id,59+(i//3)*2)
 base=cv.finish(grain=.65,vig=.12,scrim=.13).convert('RGBA').resize((W,H),Image.Resampling.LANCZOS)
 out=BUILD/f'clip{i:02}.mp4'; tmp=BUILD/f'.m41-{i:02}.mp4'
 cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=1080:1920:flags=lanczos,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17',str(tmp)]
 raw=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 selected=next((k for k,(name,v) in enumerate(actors) if name==speaker),-1)
 hand_range={k:[] for k in range(len(actors))}; blinks={k:[] for k in range(len(actors))}
 for j,r in enumerate(rms):
  t=j/FPS; u=j/(n-1); frame=base.copy(); lay=Image.new('RGBA',(W,H)); hands=[]
  for k,(name,v) in enumerate(actors):
   name={'hagg':'vendor'}.get(name,name); x=v['x']*.53333; y=v['y']*.53333 - (16 if i in (16,18,20,24) else 0); s=v['s']*(.57 if len(actors)==1 else .51)
   side=-1 if v.get('flip') else 1
   if i in (0,23,26,27,28): side=1 if v['x']>540 else -1
   if i in (2,3,4,6,17,20,22) and len(actors)==2: side=-1 if v['x']<540 else 1
   if i in (1,12,14,15,16,18) and len(names)<3: x=min(399,max(191,x))
   x=min(451,max(125,x)); close=distance=='close' and k==0
   if close:s*=1.06
   if set_id in ('span','east','west'): y+=13
   if len(actors)==3:s*=.88; x=288+(x-288)*.94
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
   if (i,k) in ((8,0),(25,0)):
    side=-1
    lo,hi=(123,145) if i==8 else (87,122)
    action=lo+(hi-lo)*(.5-.5*math.cos(t*1.25)); wrist=14+8*math.sin(t*1.2)
   coat,_,_=R.pal(name)
   R.torso(lay,x,y,s,name)
   _,trim,_=R.pal(name)
   R.limb(lay,x-side*43*s,y-194*s,36+4*math.sin(t*2.1+k),-26,-side,s,trim)
   if name=='granny':
    feet=ImageDraw.Draw(lay)
    for delta in (-27,27):
     q=x+delta*s; feet.rounded_rectangle((q-11*s,y-51*s,q+11*s,y-8*s),radius=round(8*s),fill='#35354C');feet.ellipse((q-20*s,y-18*s,q+20*s,y+1),fill='#525669')
   hd=R.face(name,s,nod,blink,amp,t); lay.alpha_composite(hd,(round(x-hd.width/2 + nod*.41*s),round(y-266*s-hd.height/2 + 2*math.sin(t*3.2))))
   hand=R.limb(lay,x+side*47*s,y-194*s,action,wrist,side,s,coat); hands.append(hand);hand_range[k].append(hand[1])
  actor_bounds=lay.getbbox()
  frame.alpha_composite(lay)
  d=ImageDraw.Draw(frame)
  if i==1:
   d.line([(316,592),(316,420)],fill='#BA9184',width=5)
   w=12*math.sin(t*3); d.polygon([(316,421),(370+w,437),(361+w,464),(316,457)],fill='#D28D79'); d.line([(319,435),(359+w,446)],fill='#EBB694',width=3)
  if set_id!='lane':
   d=ImageDraw.Draw(frame); off=math.sin(t*2)*11
   for q in range(3):
    yy=625+q*17; xx=(552+q*3 if set_id=='east' else 9+q*3); d.line((xx+off*.45,yy,xx+13+off*.45,yy),fill='#9990BB',width=2)
  if holder is not None or i==12:
   x,y=hands[names.index(holder)] if holder is not None else (340,654)
   if i==8:y-=5
   y+=25; flicker=math.sin(t*7)+.5*math.sin(t*13); sw=18+flicker*2
   l=Image.new('RGBA',(W,H));d=ImageDraw.Draw(l)
   for rr in range(80,6,-5):
    a=round((1-rr/88)**2*102);d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=(255,161,64,a))
   if i==12: d.ellipse((x-25,y+17,x+25,y+28),fill=(43,31,42,155))
   d.arc((x-12,y-27,x+12,y-6),180,360,fill='#FFE3B1',width=4);d.rounded_rectangle((x-sw/2,y-9,x+sw/2,y+22),4,fill='#EABC7E',outline='#6E4A47',width=4); d.polygon([(x,y-3),(x+5,y+9),(x,y+17),(x-4,y+8)],fill='#FFF0B8');frame.alpha_composite(l)
   if holder is not None:
    px,py=hands[names.index(holder)]; box=(round(px-11),round(py-8),round(px+12),round(py+11)); frame.alpha_composite(lay.crop(box),box[:2])
  z,cx,cy=camera(c['motion'],u); rw,rh=W/z,H/z; xx=(W-rw)*cx; yy=(H-rh)*cy
  if actor_bounds:
   ax,ay,bx,by=actor_bounds
   if holder is not None: ax=min(ax,x-16);bx=max(bx,x+16);by=max(by,y+26)
   hlo=max(0,bx-.935*W/z);hhi=min(W-rw,ax-.065*W/z)
   vlo=max(0,by-806/z);vhi=min(H-rh,ay-.065*H/z)
   assert hlo<=hhi and vlo<=vhi,(i,j,actor_bounds,(hlo,hhi,vlo,vhi))
   xx=min(hhi,max(hlo,xx)); yy=min(vhi,max(vlo,yy))
   av=((ax-xx)*z,(ay-yy)*z,(bx-xx)*z,(by-yy)*z); assert av[0]>=W*.06 and av[1]>=H*.06 and av[2]<=W*.94 and av[3]<807,(i,j,av)
  frame=frame.transform((W,H),Image.Transform.EXTENT,(xx,yy,xx+rw,yy+rh),Image.Resampling.BILINEAR)
  frame=frame.convert('RGB')
  raw.stdin.write(frame.tobytes())
 raw.stdin.close(); assert raw.wait()==0
 for k in hand_range: assert max(hand_range[k])-min(hand_range[k])>(10 if (i,k) in ((8,0),(25,0)) else 20) and min(blinks[k])<.1,(i,k)
 tmp.replace(out)
 (BUILD/f'.m41-{i:02}.ok').write_text(sig)
 print(i,c['kind'],speaker,c['motion'],n,'frames','arms',[(round(max(v)-min(v))) for v in hand_range.values()],flush=True)

if __name__=='__main__':
 m=json.loads((BUILD/'manifest.json').read_text()); sig=hashlib.sha256(b''.join(Path(n).read_bytes() for n in ['hardcut_ep41.py','motion_test.py','stage_ep41.py','../episodes/ep41/build-hardcut/manifest.json',CAPTIONS_PATH])).hexdigest()
 args=sys.argv[1:]; indices=list(map(int,args[1:])) if args[0]=='--only' else list(range(int(args[0]),int(args[1])+1)); start=time.monotonic()
 for i in indices:
  c=m['clips'][i]; state=BUILD/f'.m41-{i:02}.ok'; dst=BUILD/f'clip{i:02}.mp4'
  if state.exists() and state.read_text()==sig and dst.exists() and dst.stat().st_size>30000: continue
  if time.monotonic()-start>74: print('budget stop',i,flush=True); break
  render(i,c,sig)
