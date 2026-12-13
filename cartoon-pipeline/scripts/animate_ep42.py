#!/usr/bin/env python3
"""Approved motion rig applied scene by scene to episode 40. Atomic clip writes."""
import asyncio, math,json,sys,subprocess,time,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from paperart import Canvas
from scene_engine import BG,PROPS
from stage_ep42 import SHOTS,stage
from PIL import ImageChops
import motion_test as R
from speak_ep42 import speakers
from paperart import hx
_base_pal=R.pal
R.pal=lambda name: ('#A1BDCF','#4B637C','#30252C') if name=='yusuf' else _base_pal(name)

EP=Path('../episodes/ep42'); BUILD=EP/'build'
CAPTIONS_PATH=EP/'captions.json'
SIT_SCENES={1}  # caption says a character sits here; pose comes from the shared rig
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
  d.rounded_rectangle((40,825,536,978),23,fill='#263328',outline='#F2D891',width=2); d.rounded_rectangle((40,825,48,978),4,fill='#D2AB59');
  for j,txt in enumerate(lines):
   for size in (43,41,39,37,35,33,32):
    f=ImageFont.truetype(str(R.FONTS/'NotoSansArabic-Bold.ttf'),size); l,t,r,b=d.textbbox((0,0),txt,font=f,direction='rtl',language='ar');
    if b-t<=69 and r-l<=453: break
   else: raise ValueError((txt,r-l,b-t))
   d.text(((W-(r-l))/2-l,830+j*71+(70-(b-t))/2-t),txt,font=f,fill='#FFF5DB',direction='rtl',language='ar')
  d.rounded_rectangle((202,35,374,75),20,fill='#FFF7E9')
  d.ellipse((218,51,226,59),fill='#D2AB59')
  d.text((292,56),CAPTIONS['badge'][0],font=R.BADGE,direction='rtl',language='ar',anchor='mm',fill='#291F36')
 else:
  d.rounded_rectangle((30,172,546,400),28,fill='#F4E8BB',outline='#C08054',width=3)
  for j,txt in enumerate(lines):
   size=(40,29,21)[j]; f=ImageFont.truetype(str(R.FONTS/'NotoSansArabic-Bold.ttf'),size); l,t,r,b=d.textbbox((0,0),txt,font=f,direction='rtl',language='ar'); assert r-l<=480;d.text(((W-(r-l))/2-l,196+j*65+(58-(b-t))/2-t),txt,font=f,fill='#3C3926',direction='rtl',language='ar')
 return im,im.getbbox()

def camera(m,u):
 e=.5-.5*math.cos(math.pi*u)
 return {'push':(1.022+.09*e,.50,.57),'pull':(1.12-.095*e,.50,.49),'pan_r':(1.11,.11+.76*e,.49),'pan_l':(1.11,.91-.82*e,.49),
 'tilt_up':(1.10,.50,.85-.72*e),'tilt_down':(1.10,.50,.13+.70*e),'diag_bl':(1.08,.8-.65*e,.16+.65*e),'diag_br':(1.10,.13+.71*e,.17+.61*e),
 'diag_tr':(1.09,.13+.74*e,.8-.72*e),'diag_tl':(1.09,.88-.76*e,.82-.68*e),'breathe':(1.04+.053*math.sin(math.pi*u),.48+.12*e,.50),
 'drift':(1.07+.038*e,.65-.33*e,.29+.31*e),'in':(1.025+.09*e,.50,.53),'out':(1.11-.084*e,.48,.5)}.get(m,(1.08,.2+.62*e,.48))


def render(i,c,sig):
 set_id,names,holder,distance=SHOTS[i]; kind=c['kind']; sec=c['sec']; n=round(sec*FPS); lines=CAPTIONS[f'{i:02}']; speaker=speakers.get(i,'narrator')
 actors=[(name, {'x':x,'y':({'close':1350,'two':1340,'wide':1330}[distance] + (k%2)*38), 's':{'close':2.32,'two':1.95,'wide':(1.39 if len(names)==3 else 1.55)}[distance], 'flip': x>540}) for k,(name,x) in enumerate(zip(names,([420+(i%3)*106] if len(names)==1 else [298,715] if len(names)==2 else [219,536,851])))];
 pcm=np.empty(0); shift=.35
 if kind=='scene':
  pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(EP/f'audio/ep42_s{i:02d}.mp3'),'-f','s16le','-ar','24000','-ac','1','-']),dtype='<i2').astype(np.float32)/32768
 def vol(t):
  a=max(0,round((t-shift-.020)*24000));b=max(0,min(len(pcm),round((t-shift+.020)*24000))); return float(np.sqrt(np.mean(pcm[a:b]**2))) if b>a else 0
 rms=[vol(j/FPS) for j in range(n)]; limit=max(.02,float(np.quantile([r for r in rms if r>.006],.85))) if len(pcm) else 1
 cv=Canvas(R=0.6,seed=421+i); stage(cv,'clearing' if i==19 else set_id,141+(i//3)*2)
 base=cv.finish(grain=.65,vig=.12,scrim=.13).convert('RGBA').resize((W,H),Image.Resampling.LANCZOS)
 out=BUILD/f'clip{i:02}.mp4'; tmp=BUILD/f'.m42-{i:02}.mp4'
 cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=1080:1920:flags=lanczos,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17',str(tmp)]
 raw=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 overlay,bbox=captions_overlay(lines,kind); overlay=overlay.crop(bbox)
 selected=next((k for k,(name,v) in enumerate(actors) if name==speaker),-1)
 hand_range={k:[] for k in range(len(actors))}; blinks={k:[] for k in range(len(actors))}
 for j,r in enumerate(rms):
  t=j/FPS; u=j/(n-1); frame=base.copy(); lay=Image.new('RGBA',(W,H)); hands=[]
  for k,(name,v) in enumerate(actors):
   name={'hagg':'vendor'}.get(name,name); x=v['x']*.53333; y=v['y']*.53333 - 40 - (16 if i in (16,18,20,24) else 0); s=v['s']*.57
   side=-1 if v.get('flip') else 1
   if i in (0,23,26,27,28): side=1 if v['x']>540 else -1
   if i in (2,3,4,6,17,20,22) and len(actors)==2: side=-1 if v['x']<540 else 1
   if i in (1,12,14,15,16,18) and len(names)<3: x=min(399,max(191,x))
   x=min(451,max(125,x)); close=distance=='close' and k==0
   if close:s*=1.06
   sh=s
   if name=='granny':
    s*=(1.10 if close else 1.30); sh=s*(0.83 if close else 0.70)
   pv=POSES[(i*4+k*5+3)%len(POSES)]; start,first,peak,settle=pv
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
   if i in (15,16,22,23):
    action=(30+24*math.sin(t*.98+k)) if i>=22 else (66+22*math.sin(t*1.3+k)); wrist=14+13*math.sin(t*.75)
   coat,_,_=R.pal(name)
   R.limb(lay,x-side*46*s,y-194*s,13+4*math.sin(t*2.1+k),14,-side,s,coat)
   R.torso(lay,x,y,s,name)
   if name=='granny':
    feet=ImageDraw.Draw(lay)
    for delta in (-27,27):
     q=x+delta*s
     feet.rounded_rectangle((q-9*s,y-56*s,q+9*s,y-26*s),radius=round(5*s),fill=R.SKIN)
     feet.rounded_rectangle((q-13*s,y-32*s,q+13*s,y-9*s),radius=round(6*s),fill='#6B4A2F')
     feet.ellipse((q-17*s,y-15*s,q+18*s,y+2),fill='#4A3220')
   hd=R.face(name,sh,nod,blink,amp,t); lay.alpha_composite(hd,(round(x-hd.width/2 + nod*.41*s),round(y-268*s-hd.height/2 + 2*math.sin(t*3.2))))
   hand=R.limb(lay,x+side*47*s,y-194*s,action,wrist,side,s,coat); hands.append(hand);hand_range[k].append(hand[1])
  frame.alpha_composite(lay)
  fx=Image.new('RGBA',(W,H));d=ImageDraw.Draw(fx)
  if i in range(1,19):
   for q in range(33 if set_id=='fields' else 12):
    xx=((q*73+33)%576) if set_id=='fields' else 346+((q*71)%202); yy=(int(t*228)+q*123)%(H-150)
    if set_id=='fields' or yy>515: d.line((xx,yy,xx-5,yy+20),fill=(191,217,208,91),width=2)
  if holder:
   cx0=360 if not names or names[0] in ('yusuf','granny') else 332; cy0=795
   if names and holder in ('jar','small') and hands: cx0,cy0=hands[0][0],hands[0][1]+34
   if not names: cy0=1150
   if holder in ('jar','small','both'):
    w=41 if holder!='small' else 24; h=87 if holder!='small' else 40
    if i in (4,8,12,17): cx0,cy0=290,750
    if i in (22,23): cx0,cy0=hands[0][0],hands[0][1]+28
    d.rounded_rectangle((cx0-w,cy0-h,cx0+w,cy0),14,fill='#B96E4B',outline='#7C4F40',width=4)
    d.ellipse((cx0-w*.67,cy0-h-9,cx0+w*.67,cy0-h+7),fill='#6C493A',outline='#E4A078',width=3)
    if i in (7,8,17,21):d.ellipse((cx0-w*.46,cy0-h-4,cx0+w*.46,cy0-h+4),fill='#7FC4B6')
    if i in (22,23):
     for q in range(6):
      fall=(t*145+q*9)%62; d.ellipse((cx0+16+fall*.35,cy0-25+fall,cx0+21+fall*.35,cy0-19+fall),fill='#B7E3D6')
     lx,ly=cx0+39,cy0+40; d.line((lx,ly+16,lx,ly-14),fill='#476647',width=4);d.ellipse((lx-23,ly-32,lx+2,ly-10),fill='#92BC69');d.ellipse((lx-2,ly-39,lx+25,ly-17),fill='#83AB5E')
    if i in (4,7,8,17):
     for q in range(6):
      yy=cy0-h-((t*218+q*25)%151); d.ellipse((cx0-3,yy,cx0+3,yy+8),fill='#B9E5D7')
   if holder in ('board','both'):
    x0,x1,y0,y1=167,454,675,738
    if holder=='both':x0,x1,y0,y1=135,286,582,665
    if i==15: x0,y0=hands[0];x1,y1=x0+171,y0+44
    if i==16: x0,y0=hands[0];x1,y1=hands[1];
    if x0>x1: x0,x1,y0,y1=x1,x0,y1,y0
    d.polygon([(x0,y0),(x1,y1),(x1,y1+16),(x0,y0+15)],fill='#A16D4E',outline='#5F4237');d.line((x0,y0+2,x1,y1+2),fill='#D9AA71',width=3)
    if i>=16:
     for q in range(5):
      v=(t*1.1+q*.21)%1; px=x0+(x1-x0)*v;py=y0+(y1-y0)*v;d.ellipse((px-5,py-4,px+5,py+3),fill='#A2DACE')
   if holder=='leaf':
    xx,yy=302,697; d.line((xx-38,yy+73,xx,yy),fill='#426548',width=7);d.ellipse((xx-11,yy-23,xx+110,yy+23),fill='#77A96D');d.line((xx,yy,xx+90,yy),fill='#C0D491',width=3);dy=math.sin(t*5)*1.5;d.ellipse((xx+56,yy-13+dy,xx+72,yy+2+dy),fill='#A8E3D3');d.ellipse((xx+60,yy-10+dy,xx+64,yy-6+dy),fill='#FFF8E0')
  frame.alpha_composite(fx)
  z,cx,cy=camera(c['motion'],u); rw,rh=W/z,H/z; xx=(W-rw)*cx; yy=(H-rh)*cy
  frame=frame.transform((W,H),Image.Transform.EXTENT,(xx,yy,xx+rw,yy+rh),Image.Resampling.BILINEAR)
  frame.alpha_composite(overlay,bbox[:2]);frame=frame.convert('RGB')
  raw.stdin.write(frame.tobytes())
 raw.stdin.close(); assert raw.wait()==0
 for k in hand_range: assert max(hand_range[k])-min(hand_range[k])>20 and min(blinks[k])<.1,(i,k)
 tmp.replace(out)
 (BUILD/f'.m42-{i:02}.ok').write_text(sig)
 print(i,c['kind'],speaker,c['motion'],n,'frames','arms',[(round(max(v)-min(v))) for v in hand_range.values()],flush=True)

if __name__=='__main__':
 m=json.loads((BUILD/'manifest.json').read_text()); sig=hashlib.sha256(b''.join(Path(n).read_bytes() for n in ['animate_ep42.py','motion_test.py','stage_ep42.py','../episodes/ep42/build/manifest.json',CAPTIONS_PATH])).hexdigest()
 args=sys.argv[1:]; indices=list(map(int,args[1:])) if args[0]=='--only' else list(range(int(args[0]),int(args[1])+1)); start=time.monotonic()
 for i in indices:
  c=m['clips'][i]; state=BUILD/f'.m42-{i:02}.ok'; dst=BUILD/f'clip{i:02}.mp4'
  if state.exists() and state.read_text()==sig and dst.exists() and dst.stat().st_size>30000: continue
  if time.monotonic()-start>74: print('budget stop',i,flush=True); break
  render(i,c,sig)
