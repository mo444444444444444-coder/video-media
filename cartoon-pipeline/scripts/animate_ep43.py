#!/usr/bin/env python3
"""Approved motion rig applied scene by scene to episode 40. Atomic clip writes."""
import asyncio, math,json,sys,subprocess,time,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from paperart import Canvas
from scene_engine import BG,PROPS
from stage_ep43 import SHOTS,stage
from PIL import ImageChops
import motion_test as R
from speak_ep43 import speakers
from paperart import hx
_base_pal=R.pal
R.pal=lambda name: ('#A1BDCF','#4B637C','#30252C') if name=='yusuf' else _base_pal(name)

EP=Path('../episodes/ep43'); BUILD=EP/'build'
CAPTIONS_PATH=EP/'captions.json'
SIT_SCENES={0, 23}  # caption says a character sits here; pose comes from the shared rig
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
  d.rounded_rectangle((40,825,536,978),23,fill='#3C2B3D',outline='#F2D0BC',width=2); d.rounded_rectangle((40,825,48,978),4,fill='#E49C9D');
  for j,txt in enumerate(lines):
   for size in (43,41,39,37,35,33,32):
    f=ImageFont.truetype(str(R.FONTS/'NotoSansArabic-Bold.ttf'),size); l,t,r,b=d.textbbox((0,0),txt,font=f,direction='rtl',language='ar');
    if b-t<=69 and r-l<=453: break
   else: raise ValueError((txt,r-l,b-t))
   d.text(((W-(r-l))/2-l,830+j*71+(70-(b-t))/2-t),txt,font=f,fill='#FFF5DB',direction='rtl',language='ar')
  d.rounded_rectangle((202,35,374,75),20,fill='#FFF7E9')
  d.ellipse((218,51,226,59),fill='#E49C9D')
  d.text((292,56),CAPTIONS['badge'][0],font=R.BADGE,direction='rtl',language='ar',anchor='mm',fill='#291F36')
 else:
  d.rounded_rectangle((30,172,546,400),28,fill='#F8DFC9',outline='#C98291',width=3)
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
 actors=[(name, {'x':x,'y':({'close':1350,'two':1340,'wide':1330}[distance] + (k%2)*38), 's':{'close':2.32,'two':1.95,'wide':(1.39 if len(names)==3 else 1.55)}[distance], 'flip': x>540}) for k,(name,x) in enumerate(zip(names,([380+(i%4)*67] if len(names)==1 else [297,739] if len(names)==2 else [230,540,850])))];
 pcm=np.empty(0); shift=.35
 if kind=='scene':
  pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(EP/f'audio/ep43_s{i:02d}.mp3'),'-f','s16le','-ar','24000','-ac','1','-']),dtype='<i2').astype(np.float32)/32768
 def vol(t):
  a=max(0,round((t-shift-.020)*24000));b=max(0,min(len(pcm),round((t-shift+.020)*24000))); return float(np.sqrt(np.mean(pcm[a:b]**2))) if b>a else 0
 rms=[vol(j/FPS) for j in range(n)]; limit=max(.02,float(np.quantile([r for r in rms if r>.006],.85))) if len(pcm) else 1
 cv=Canvas(R=0.6,seed=431+i); stage(cv,set_id,71+(i//3)*3,opening=(i in (19,20)))
 base=cv.finish(grain=.65,vig=.12,scrim=.13).convert('RGBA').resize((W,H),Image.Resampling.LANCZOS)
 out=BUILD/f'clip{i:02}.mp4'; tmp=BUILD/f'.m43-{i:02}.mp4'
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
   pv=POSES[(i*5+k*2+1)%len(POSES)]; start,first,peak,settle=pv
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
   if i in (3,17,20): side=1 if k==0 else -1
   if i in (2,3,14,17,20,21) and k==0:
    action=50+27*math.sin(t*.97); wrist=10+8*math.sin(t*1.2)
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
   hd=R.face(name,s,nod,blink,amp,t); lay.alpha_composite(hd,(round(x-hd.width/2 + nod*.41*s),round(y-266*s-hd.height/2 + 2*math.sin(t*3.2))))
   hand=R.limb(lay,x+side*47*s,y-194*s,action,wrist,side,s,coat); hands.append(hand);hand_range[k].append(hand[1])
  frame.alpha_composite(lay)
  d=ImageDraw.Draw(frame)
  if holder:
   x,y=(329,769) if len(names) else (288,696)
   if holder in ('hold','handoff','pencil','read') and hands: x,y=hands[0][0],hands[0][1]+22
   if holder in ('basket','hold','handoff','pack','dates','orange'):
    d.arc((x-41,y-62,x+41,y+11),180,360,fill='#854D50',width=6)
    d.rounded_rectangle((x-56,y-27,x+56,y+29),16,fill='#BA7F5E',outline='#7B4C45',width=4)
    for q in (-36,-18,0,18,36):d.line((x+q,y-19,x+q*.88,y+22),fill='#D79C70',width=3)
    for q in (-10,5,20):d.line((x-45,y+q,x+45,y+q),fill='#9F664F',width=2)
    if holder in ('dates','orange','pack','handoff'):
     d.ellipse((x-26,y-46,x-7,y-25),fill='#704042');d.ellipse((x-9,y-48,x+9,y-26),fill='#864C48')
    if holder in ('orange','pack','handoff'):
     d.ellipse((x+5,y-53,x+36,y-22),fill='#DB813F',outline='#AA542D',width=2)
   if holder in ('letter','pencil','pack','read','draw'):
    if holder=='draw': x,y=281,672
    if holder=='pack':y-=37
    w=83 if holder=='draw' else 52; h=57 if holder=='draw' else 34
    d.polygon([(x-w,y-h),(x+w,y-h-10),(x+w+5,y+h),(x-w-5,y+h+4)],fill='#F8DEB3',outline='#A77E6F',width=3)
    for q in range(3):
     t0=x-35+min(1,t*.34)*q*6;d.line((t0,y-14+q*12,x+18,y-16+q*12),fill='#AA7A75',width=2)
    if holder in ('draw','read'):
     rr=26 if holder=='draw' else 12;x0=x+42 if holder=='draw' else x+33
     d.ellipse((x0-rr,y-rr,x0+rr,y+rr),outline='#A06E6D',width=3);d.arc((x0-rr*.6,y-rr,x0+rr*.6,y+rr),45,255,fill='#A06E6D',width=3)
    d.line((x-34,y+8,x+26,y-4),fill='#E0A03C',width=8)
    d.line((x+26,y-4,x+42,y-8),fill='#3F3A44',width=7)
    d.line((x-34,y+8,x-44,y+10),fill='#D9768E',width=8)
    if holder=='pencil': pass
   if holder=='pieces':
    for q in range(3):
     xx=x-45+q*43+4*math.sin(t+q);d.pieslice((xx-32,y-39,xx+32,y+24),12,166,fill='#F5AD65',outline='#AF6249',width=3)
   if holder=='ball':d.ellipse((x-45,y-56,x+40,y+20),fill='#CA839D',outline='#905F7A',width=4);d.arc((x-11,y-53,x+21,y+23),70,250,fill='#F2C3B2',width=3)
  z,cx,cy=camera(c['motion'],u); rw,rh=W/z,H/z; xx=(W-rw)*cx; yy=(H-rh)*cy
  frame=frame.transform((W,H),Image.Transform.EXTENT,(xx,yy,xx+rw,yy+rh),Image.Resampling.BILINEAR)
  frame.alpha_composite(overlay,bbox[:2]);frame=frame.convert('RGB')
  raw.stdin.write(frame.tobytes())
 raw.stdin.close(); assert raw.wait()==0
 for k in hand_range: assert max(hand_range[k])-min(hand_range[k])>20 and min(blinks[k])<.1,(i,k)
 tmp.replace(out)
 (BUILD/f'.m43-{i:02}.ok').write_text(sig)
 print(i,c['kind'],speaker,c['motion'],n,'frames','arms',[(round(max(v)-min(v))) for v in hand_range.values()],flush=True)

if __name__=='__main__':
 m=json.loads((BUILD/'manifest.json').read_text()); sig=hashlib.sha256(b''.join(Path(n).read_bytes() for n in ['animate_ep43.py','motion_test.py','stage_ep43.py','../episodes/ep43/build/manifest.json',CAPTIONS_PATH])).hexdigest()
 args=sys.argv[1:]; indices=list(map(int,args[1:])) if args[0]=='--only' else list(range(int(args[0]),int(args[1])+1)); start=time.monotonic()
 for i in indices:
  c=m['clips'][i]; state=BUILD/f'.m43-{i:02}.ok'; dst=BUILD/f'clip{i:02}.mp4'
  if state.exists() and state.read_text()==sig and dst.exists() and dst.stat().st_size>30000: continue
  if time.monotonic()-start>74: print('budget stop',i,flush=True); break
  render(i,c,sig)
