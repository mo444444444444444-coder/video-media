#!/usr/bin/env python3
"""Approved motion rig applied scene by scene to episode 40. Atomic clip writes."""
import asyncio, math,json,sys,subprocess,time,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from paperart import Canvas
from scene_engine import BG,PROPS
from stage_ep44 import SHOTS,stage
from PIL import ImageChops
import motion_test as R
from speak_ep44 import speakers
from paperart import hx
_base_pal=R.pal
R.pal=lambda name: ('#F5B954','#89643D','#49372A') if name=='karim' else _base_pal(name)

EP=Path('../episodes/ep44'); BUILD=EP/'build'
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
  d.rounded_rectangle((40,810,536,979),23,fill='#183945',outline='#E5F5E5',width=2)
  for j,txt in enumerate(lines):
   for size in (43,41,39,37,35,33,32):
    f=ImageFont.truetype(str(R.FONTS/'NotoSansArabic-Bold.ttf'),size); l,t,r,b=d.textbbox((0,0),txt,font=f,direction='rtl',language='ar');
    if b-t<=69 and r-l<=453: break
   else: raise ValueError((txt,r-l,b-t))
   d.text(((W-(r-l))/2-l,820+j*73+(70-(b-t))/2-t),txt,font=f,fill='#FFFFFF',direction='rtl',language='ar')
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
 actors=[(name, {'x':x,'y':({'close':1610,'two':1550,'wide':1440}[distance] + (k%2)*38), 's':{'close':1.92,'two':1.37,'wide':1.39}[distance], 'flip': x>540}) for k,(name,x) in enumerate(zip(names,([510+(i%3)*20] if len(names)==1 else [357,670] if len(names)==2 else [230,540,850])))];
 pcm=np.empty(0); shift=.35
 if kind=='scene':
  pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(EP/f'audio/ep44_s{i:02d}.mp3'),'-f','s16le','-ar','24000','-ac','1','-']),dtype='<i2').astype(np.float32)/32768
 def vol(t):
  a=max(0,round((t-shift-.020)*24000));b=max(0,min(len(pcm),round((t-shift+.020)*24000))); return float(np.sqrt(np.mean(pcm[a:b]**2))) if b>a else 0
 rms=[vol(j/FPS) for j in range(n)]; limit=max(.02,float(np.quantile([r for r in rms if r>.006],.85))) if len(pcm) else 1
 cv=Canvas(R=0.6,seed=431+i); stage(cv,set_id,61+(i//5)*7,'morning' if i<9 else 'noon' if i<19 else 'evening')
 base=cv.finish(grain=.65,vig=.12,scrim=.13).convert('RGBA').resize((W,H),Image.Resampling.LANCZOS)
 out=BUILD/f'clip{i:02}.mp4'; tmp=BUILD/f'.m44-{i:02}.mp4'
 cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=1080:1920:flags=lanczos,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17',str(tmp)]
 raw=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 selected=next((k for k,(name,v) in enumerate(actors) if name==speaker),-1)
 hand_range={k:[] for k in range(len(actors))}; blinks={k:[] for k in range(len(actors))}
 for j,r in enumerate(rms):
  t=j/FPS; u=j/(n-1); frame=base.copy(); lay=Image.new('RGBA',(W,H)); hands=[]; safehands=[]
  for k,(name,v) in enumerate(actors):
   name={'hagg':'vendor'}.get(name,name); x=v['x']*.53333; y=v['y']*.53333 - (16 if i in (16,18,20,24) else 0); s=v['s']*.57
   side=-1 if v.get('flip') else 1
   if len(actors)==2: side=1 if k==0 else -1
   close=distance=='close' and k==0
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
   if holder=='gesture': action=44+42*math.sin(t*1.2); wrist=12+12*math.cos(t)
   coat,_,_=R.pal(name)
   R.torso(lay,x,y,s,name)
   # Arms sit on the torso layer so both shoulders and palms survive occlusion.
   other=R.limb(lay,x-side*48*s,y-191*s,27+6*math.sin(t*2.1+k),17,-side,s,coat)
   hd=R.face(name,s,nod,blink,amp,t); lay.alpha_composite(hd,(round(x-hd.width/2 + nod*.41*s),round(y-266*s-hd.height/2 + 2*math.sin(t*3.2))))
   action=min(125,max(14,action)); hand=R.limb(lay,x+side*47*s,y-194*s,action,wrist,side,s,coat); hands.append(hand);hand_range[k].append(hand[1]); safehands.extend([(hand,s),(other,s)])
  d=ImageDraw.Draw(frame)
  if holder in ('long','short','pebble','stick','late','stones','gesture'):
   x,y=(282,748) if holder!='gesture' else (281,758)
   dx,dy={'long':(156,-56),'short':(53,-20),'late':(-158,-42),'pebble':(142,-57),'stick':(47,-17),'stones':(-126,-25),'gesture':(132,-50)}[holder]
   if holder=='gesture':
    off=23*math.sin(t*1.2); d.polygon([(x-37,y),(x+21,y),(x+dx+31,y+dy),(x+dx+37,y+dy+off),(x+dx+9,y+dy+off+7),(x+dx-5,y+dy+12),(x-13,y+9)],fill='#968F83');d.ellipse((x+dx-34,y+dy-30,x+dx+20,y+dy+4),fill='#968F83')
   else:
    if holder in ('stick','late','stones'):
     d.polygon([(x-4,y+4),(x+dx-3,y+dy+3),(x+dx+5,y+dy-2),(x+5,y-4)],fill='#968F83'); d.line((x,y,x+2,y-147),fill='#775436',width=12); d.line((x-1,y-5,x+1,y-144),fill='#B48757',width=4); d.ellipse((x-4,y-153,x+8,y-143),fill='#A97B52')
    else:
     # Directional human silhouette, not a bare diagonal mark. Match the shadow to Karim's feet when he is on screen.
     if holder in ('long','short') and 'karim' in names:
      k=names.index('karim'); actor=actors[k][1]; x=actor['x']*.53333; y=actor['y']*.53333 + math.sin(t*2+k)*2 - (16 if i in (16,18,20,24) else 0); dx=min(dx,510-x)
     t0=(x+dx*.75,y+dy*.74);tx=x+dx;ty=y+dy
     d.polygon([(x-12,y+6),(x+22,y-5),(t0[0]+17,t0[1]-10),(t0[0]-4,t0[1]-17),(x-2,y-3)],fill='#968F83'); d.ellipse((tx-14,ty-16,tx+15,ty+4),fill='#968F83');
     d.polygon([(t0[0]-12,t0[1]-2),(t0[0]-42,t0[1]+7),(t0[0]-45,t0[1]+1),(t0[0]-17,t0[1]-10),(t0[0]+25,t0[1]-4),(t0[0]+21,t0[1]+1)],fill='#968F83')
    for ox,oy in ([(147,-54)] if i<18 else [(147,-54),(51,-21)] if i<21 else [(147,-54),(51,-21),(-151,-42)]):
     if i>=7: d.ellipse((x+ox-10,y+oy-6,x+ox+10,y+oy+6),fill='#597E82')
   if i in (7,18,21) and hands:
    hx0,hy=hands[0];d.ellipse((hx0-7,hy-5,hx0+7,hy+5),fill='#64898E')
  if not names:
   # Visible windblown dry grass, with a fixed root and moving tips.
   g=ImageDraw.Draw(frame)
   for k,(gx,gy) in enumerate(((104,705),(459,756))):
    for m in (-1,0,1):
     dx=13*math.sin(t*2.4+k)+m*17; g.line((gx,gy,gx+dx*.4,gy-18,gx+dx,gy-35-5*m),width=3,fill='#666F53'); g.ellipse((gx+dx-4,gy-40-5*m,gx+dx+4,gy-29-5*m),fill='#8E916B')
  frame.alpha_composite(lay)
  if holder=='notebook' and hands:
   x,y=hands[0]; x+=32 if x<W/2 else -32; d=ImageDraw.Draw(frame); d.rounded_rectangle((x-41,y-25,x+41,y+36),8,fill='#F8E9B9',outline='#486B72',width=4); d.line((x,y-22,x,y+34),fill='#77989B',width=3); d.line((x-28,y+7,x-10,y+17),fill='#A38C76',width=3);d.ellipse((x+10,y-11,x+25,y+2),outline='#BB8455',width=2)
   # Restore the gripping fingers above the book edge from the real arm layer.
   hx0,hy=hands[0]; box=(int(hx0-12),int(hy-9),int(hx0+13),int(hy+12)); frame.alpha_composite(lay.crop(box),box[:2])
  z,cx,cy=camera(c['motion'],u); rw,rh=W/z,H/z; xx=(W-rw)*cx; yy=(H-rh)*cy
  for (hx0,hy),sz in safehands:
   margin=17*sz
   assert xx+.06*rw+margin <= hx0 <= xx+.94*rw-margin and yy+.06*rh+margin <= hy <= yy+.94*rh-margin,(i,j,hx0,hy)
  frame=frame.transform((W,H),Image.Transform.EXTENT,(xx,yy,xx+rw,yy+rh),Image.Resampling.BILINEAR)
  frame=frame.convert('RGB')
  raw.stdin.write(frame.tobytes())
 raw.stdin.close(); assert raw.wait()==0
 for k in hand_range: assert max(hand_range[k])-min(hand_range[k])>20 and min(blinks[k])<.1,(i,k)
 tmp.replace(out)
 (BUILD/f'.m44-{i:02}.ok').write_text(sig)
 print(i,c['kind'],speaker,c['motion'],n,'frames','arms',[(round(max(v)-min(v))) for v in hand_range.values()],flush=True)

if __name__=='__main__':
 m=json.loads((BUILD/'manifest.json').read_text()); sig=hashlib.sha256(b''.join(Path(n).read_bytes() for n in ['animate_ep44.py','motion_test.py','stage_ep44.py','../episodes/ep44/build/manifest.json',CAPTIONS_PATH])).hexdigest()
 args=sys.argv[1:]; indices=list(map(int,args[1:])) if args[0]=='--only' else list(range(int(args[0]),int(args[1])+1)); start=time.monotonic()
 for i in indices:
  c=m['clips'][i]; state=BUILD/f'.m44-{i:02}.ok'; dst=BUILD/f'clip{i:02}.mp4'
  if state.exists() and state.read_text()==sig and dst.exists() and dst.stat().st_size>30000: continue
  if time.monotonic()-start>74: print('budget stop',i,flush=True); break
  render(i,c,sig)
