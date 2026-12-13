#!/usr/bin/env python3
"""Approved motion rig applied scene by scene to episode 32. Atomic clip writes."""
import asyncio, math,json,sys,subprocess,time,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from paperart import Canvas
from scene_engine import BG,PROPS
from stage_ep33 import SHOTS,stage
from PIL import ImageChops
import motion_test as R
import bird_prop as BP
from speak_ep33 import speakers
from paperart import hx
_base_pal=R.pal
R.pal=lambda name: {'yusuf':('#C6D2DC','#5E6C7A','#34281E'),'salim':('#FFE8C9','#785246','#392722'),'karim':('#8FB6C9','#3E6B4F','#3A2A1E'),'granny':('#486D8D','#315471','#F4E8CA'),'vendor':('#B89473','#566472','#BEB6A1'),'maryam':('#D580A7','#884966','#3F272E')}.get(name) or _base_pal(name)

EP=Path('../episodes/ep33'); BUILD=EP/'build-motion'
CAPTIONS_PATH=EP/'captions.json'
BLANKET_SCENES={1}  # scene 02 «فَخافَ واختَبَأ تَحتَ الغِطاء»: the blanket must be drawn over him; nothing is removed
CAPTIONS=json.loads(CAPTIONS_PATH.read_text(encoding='utf-8'))
assert len(CAPTIONS)==30 and all(1<=len(CAPTIONS[f'{i:02}'])<=2 for i in range(1,28))
W,H,FPS=R.W,R.H,R.FPS
POSES=[(18,79,98,36),(13,50,69,24),(30,88,48,22),(33,67,106,65),(12,68,37,27),(25,111,73,45),(22,90,124,74),(45,121,87,51),(12,36,65,21)]


def put_text(im,lines):
 d=ImageDraw.Draw(im);d.rounded_rectangle((38,306,538,526),27,fill='#FAEED7',outline='#AC8066',width=2)
 for i,line in enumerate(lines):
  font=ImageFont.truetype(str(R.FONTS/'NotoSansArabic-Bold.ttf'),(47,25,22)[i]); d.text((288,365+i*52),line,font=font,anchor='mm',direction='rtl',language='ar',fill='#29343C')


def _wrap(text,size,maxw,nlines,font_path):
 f=ImageFont.truetype(str(font_path),size); words=text.split()
 def wd(t):
  l,t0,r,b=ImageDraw.Draw(Image.new('RGB',(4,4))).textbbox((0,0),t,font=f,direction='rtl',language='ar'); return r-l
 if wd(text)<=maxw:
  return [text]
 if nlines==2:
  best=None
  for k in range(1,len(words)):
   a=' '.join(words[:k]); b=' '.join(words[k:])
   m=max(wd(a),wd(b))
   if m<=maxw and (best is None or m<best[0]): best=(m,[a,b])
  return best[1] if best else None
 best=None
 for k in range(1,len(words)-1):
  for j in range(k+1,len(words)):
   parts=[' '.join(words[:k]),' '.join(words[k:j]),' '.join(words[j:])]
   m=max(wd(p) for p in parts)
   if m<=maxw and (best is None or m<best[0]): best=(m,parts)
 return best[1] if best else None


def captions_overlay(lines,kind):
 im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
 if kind=='scene':
  text=' '.join(x for x in lines if x)
  fp=R.FONTS/'NotoSansArabic-Bold.ttf'
  chosen=None
  for nlines in (2,3):
   for size in (43,41,39,37,35,33,32,31,30,29,28,27):
    parts=_wrap(text,size,468,nlines,fp)
    if parts: chosen=(parts,size,nlines); break
   if chosen: break
  if not chosen: raise ValueError(('caption does not fit',text))
  parts,size,nlines=chosen
  nlines=len(parts)
  top=812 if nlines<=2 else 796; lead=72 if nlines<=2 else 54
  d.rounded_rectangle((40,top,536,982),23,fill='#352438',outline='#F2C38B',width=2)
  f=ImageFont.truetype(str(fp),size)
  for j,txt in enumerate(parts):
   l,t,r,b=d.textbbox((0,0),txt,font=f,direction='rtl',language='ar')
   d.text(((W-(r-l))/2-l,top+14+j*lead+(lead-8-(b-t))/2-t),txt,font=f,fill='#FFFFFF',direction='rtl',language='ar')
  d.rounded_rectangle((202,35,374,75),20,fill='#FFF7E9')
  d.ellipse((218,51,226,59),fill='#D99577')
  d.text((292,56),CAPTIONS['badge'][0],font=R.BADGE,direction='rtl',language='ar',anchor='mm',fill='#291F36')
 else:
  d.rounded_rectangle((30,172,546,400),28,fill='#F1CEA4',outline='#C57B86',width=3)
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
 actors=[(name, {'x':x,'y':({'close':1300,'two':1272,'wide':1262}[distance] + (k%2)*23), 's':{'close':(1.94 if len(names)==1 else 1.36),'two':(1.61 if len(names)==1 else 1.29),'wide':(1.0 if len(names)==3 else 1.37)}[distance], 'flip': x>540}) for k,(name,x) in enumerate(zip(names,([461+(i%4)*55] if len(names)==1 else [343,737] if len(names)==2 else [330,560,790])))];
 seat = False
 if seat:
  actors=[(n,dict(v,y=v['y']+55)) for k,(n,v) in enumerate(actors)]
 if distance=='close':
  _sh=110 if set_id in ('lane','courtyard') or set_id.startswith('yard') else -110
  actors=[(n,dict(v,x=v['x']+_sh)) for n,v in actors]
 pcm=np.empty(0); shift=.35
 if kind=='scene':
  pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(EP/f'audio/ep33_s{i:02d}.mp3'),'-f','s16le','-ar','24000','-ac','1','-']),dtype='<i2').astype(np.float32)/32768
 def vol(t):
  a=max(0,round((t-shift-.020)*24000));b=max(0,min(len(pcm),round((t-shift+.020)*24000))); return float(np.sqrt(np.mean(pcm[a:b]**2))) if b>a else 0
 rms=[vol(j/FPS) for j in range(n)]; limit=max(.02,float(np.quantile([r for r in rms if r>.006],.85))) if len(pcm) else 1
 cv=Canvas(R=0.6,seed=1181+i); stage(cv,set_id,59+(i//3)*2)
 base=cv.finish(grain=.65,vig=.12,scrim=.13).convert('RGBA').resize((W,H),Image.Resampling.LANCZOS)
 out=BUILD/f'clip{i:02}.mp4'; tmp=BUILD/f'.m31-{i:02}.mp4'
 cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=1080:1920:flags=lanczos,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17',str(tmp)]
 raw=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 selected=next((k for k,(name,v) in enumerate(actors) if name==speaker),-1)
 hand_range={k:[] for k in range(len(actors))}; blinks={k:[] for k in range(len(actors))}; mm=[]
 for j,r in enumerate(rms):
  t=j/FPS; u=j/(n-1); frame=base.copy(); lay=Image.new('RGBA',(W,H)); hands=[]
  for k,(name,v) in enumerate(actors):
   name={'hagg':'vendor','umm':'maryam'}.get(name,name); x=v['x']*.53333; y=v['y']*.53333 - (16 if i in (16,18,20,24) else 0); s=v['s']*(.57 if len(actors)==1 else .51)*{'salim':1.0,'yusuf':0.95,'karim':0.90}.get(name,1.0)
   side=-1 if v.get('flip') else 1
   if len(actors)==2: side=1 if k==0 else -1
   if i==8 and k==1: x+=9
   if i in (1,12,14,15,16,18) and len(names)<3: x=min(399,max(191,x))
   x=min(451,max(125,x)); close=distance=='close' and k==0
   if close:s*=1.06
   sh=s
   if name=='granny':
    s*=(1.10 if distance=='close' else 1.55); sh=s*(0.83 if distance=='close' else 0.70)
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
   if len(actors)==1 and i in (6,7,12,13,19,20,23,24):
    side=1; x=234; action=55+47*math.sin(.88*t); wrist=9+9*math.sin(1.28*t)
   if i==25 and k==0:
    side=1; x=293; y-=29
    action=R.interp([(0,24),(1.0,52),(3.12,104),(5.72,104),(8.8,38)],t); wrist=R.interp([(0,9),(2.9,8),(5.75,8),(8.9,21)],t)
   coat,_,_=R.pal(name)
   if i in BLANKET_SCENES and k==0:
    action=26+16*math.sin(t*1.1); wrist=10
   R.torso(lay,x,y,s,name,legs=not seat)
   # Draw resting sleeve in front, articulated out from the actual shoulder.
   _,trim,_=R.pal(name)
   passive=43+5*math.sin(t*1.75+k)
   if not (i in BLANKET_SCENES and k==0):
    R.limb(lay,x-side*44*s,y-194*s,passive,-23,-side,s,trim)
   if name=='granny':
    feet=ImageDraw.Draw(lay)
    for delta in (-27,27):
     q=x+delta*s
     feet.rounded_rectangle((q-9*s,y-54*s,q+9*s,y-16*s),radius=round(5*s),fill=R.SKIN)
     feet.rounded_rectangle((q-12*s,y-30*s,q+12*s,y-2*s),radius=round(6*s),fill='#6B4A2F')
     feet.ellipse((q-15*s,y-10*s,q+16*s,y+3),fill='#4A3220')
   hd=R.face(name,sh,nod,blink,amp,t); hpos=(round(x-hd.width/2 + nod*.41*s),round(y-268*s-hd.height/2 + 2*math.sin(t*3.2))); lay.alpha_composite(hd,hpos)
   hand=R.limb(lay,x+side*47*s,y-194*s,action,wrist,side,s,coat); hands.append(hand);hand_range[k].append(hand[1])
   if i in BLANKET_SCENES and k==0:
    # scene 02: hiding under the blanket, only his face out
    bl=ImageDraw.Draw(lay); t0=y-198*s; b0=y+8*s
    bl.ellipse((x-120*s,b0-26*s,x+120*s,b0+16*s),fill=(60,42,24,70))          # soft shadow on the sand
    hem=[(x-118*s,b0-10*s),(x-88*s,b0+4*s),(x-52*s,b0-6*s),(x-14*s,b0+6*s),(x+24*s,b0-6*s),(x+62*s,b0+4*s),(x+96*s,b0-8*s),(x+122*s,b0+2*s)]
    bl.polygon([(x-74*s,t0)]+hem+[(x+74*s,t0)],fill='#C7A06B')                # cloth body
    bl.polygon([(x-74*s,t0),(x-6*s,t0),(x-2*s,b0),(x-118*s,b0-10*s)],fill='#D3B27C')  # lit side
    for fx,w in ((-58,5),(-20,4),(18,5),(56,4)):
     bl.line((x+fx*s,t0+26*s,x+fx*1.22*s,b0-18*s),fill='#A9834F',width=max(2,int(w*s)))
    for fx in (-40,6,46):
     bl.line((x+fx*s,t0+40*s,x+fx*1.14*s,b0-30*s),fill='#B98F58',width=max(2,int(2*s)))
    bl.line((x-74*s,t0+2*s,x+74*s,t0+2*s),fill='#8F6B3E',width=max(2,int(4*s)))
  actor_bounds=lay.getbbox()
  d=ImageDraw.Draw(frame)
  # ground detail goes UNDER the actors: grass tufts must never cross a hem
  if set_id in ('courtyard','lane','yard'):
   d.polygon([(-40,1024),(-40,872),(70,860),(150,874),(250,856),(360,872),(452,858),(556,874),(620,1024)],fill='#B99C71')
   d.polygon([(-40,1024),(-40,926),(120,918),(260,932),(400,916),(560,930),(620,1024)],fill='#AE9068')
   for gx,gh in [(46,44),(112,30),(214,24),(330,38),(420,26),(500,46)]:
    gy=946+(gx%4)*8
    for dx,dy,col in ((-13,-gh+10,'#5E7F46'),(0,-gh-6,'#4F7038'),(13,-gh+12,'#6E9150')):
     d.line([(gx,gy),(gx+dx,gy+dy)],fill=col,width=8)
   for px,py,pr in [(84,1000,15),(268,1016,11),(372,994,13),(528,1010,9)]:
    d.ellipse((px-pr,py-pr*.62,px+pr,py+pr*.62),fill='#C9AE84',outline='#A98D64',width=2)
  frame.alpha_composite(lay)
  d=ImageDraw.Draw(frame)
  if set_id=='yard_seat':
   # they sit cross-legged on a woven mat: a flat mat ellipse under their hem
   _by=(actor_bounds[3]-52) if actor_bounds else 684
   d.ellipse((96,_by-8,484,_by+34),fill='#C9A472',outline='#A5824F')
   d.arc((120,_by-2,460,_by+26),200,340,fill='#B08B5E',width=3)
   d.arc((150,_by+4,430,_by+24),200,340,fill='#B08B5E',width=3)
  if set_id=='market_bag':
   # a burlap sack on the sand: pear-shaped belly pinched into a small tied neck, two flaps up
   _sx,_sy=340,766
   d.ellipse((_sx-48,_sy-9,_sx+48,_sy+7),fill=(78,54,28,75))
   d.ellipse((_sx-54,_sy-92,_sx+54,_sy),fill='#A8854F')
   d.polygon([(_sx-34,_sy-78),(_sx-15,_sy-106),(_sx+15,_sy-106),(_sx+34,_sy-78)],fill='#A8854F')
   d.ellipse((_sx-42,_sy-78,_sx+22,_sy-14),fill='#BE9C63')
   d.polygon([(_sx-15,_sy-104),(_sx-15,_sy-120),(_sx+15,_sy-120),(_sx+15,_sy-104)],fill='#96733F')
   d.polygon([(_sx-14,_sy-118),(_sx-42,_sy-134),(_sx-46,_sy-116),(_sx-12,_sy-102)],fill='#96733F')
   d.polygon([(_sx+14,_sy-118),(_sx+42,_sy-134),(_sx+46,_sy-116),(_sx+12,_sy-102)],fill='#96733F')
   d.line((_sx-26,_sy-120,_sx-40,_sy-126),fill='#7E5C30',width=3)
   d.line((_sx+26,_sy-120,_sx+40,_sy-126),fill='#7E5C30',width=3)
   d.line((_sx-20,_sy-110,_sx+20,_sy-112),fill='#5E3F20',width=7)
   d.line((_sx+2,_sy-112,_sx+9,_sy-98),fill='#5E3F20',width=4)
   d.arc((_sx-36,_sy-62,_sx+36,_sy-6),205,335,fill='#8A6A3C',width=3)
  if not names:
   y=586+7*math.sin(t*1.8); x=270+68*math.sin(t*1.4)
   d.line((137,561,x,y,413,561),fill='#CA7BB0' if i==8 else '#91C297',width=5)
   d.polygon([(x-33,y),(x-17,y-9),(x+17,y-9),(x+33,y),(x+17,y+9),(x-17,y+9)],fill='#AE734F',outline='#F3CA8D',width=3)
  z,cx,cy=camera(c['motion'],u)
  if (set_id in ('courtyard','lane','yard') or set_id.startswith('yard')) and len(actors)<3: z*=1.12
  if len(actors)==3: z=min(z,1.05)
  rw,rh=W/z,H/z; xx=(W-rw)*cx; yy=(H-rh)*cy
  if actor_bounds:
   ax,ay,bx,by=actor_bounds
   if holder is not None: ax=min(ax,x-27);bx=max(bx,x+(61 if i in (24,25) else 31));by=max(by,y+35)
   hlo=max(0,bx-.945*W/z);hhi=min(W-rw,ax-.055*W/z)
   vlo=max(0,by-.72*H/z);vhi=min(H-rh,ay-.09*H/z)
   assert hlo<=hhi and vlo<=vhi,(i,j,actor_bounds,(hlo,hhi,vlo,vhi))
   xx=min(hhi,max(hlo,xx)); yy=min(vhi,max(vlo,yy))
   av=((ax-xx)*z,(ay-yy)*z,(bx-xx)*z,(by-yy)*z); assert av[0]>=W*.05 and av[1]>=H*.05 and av[2]<=W*.95 and av[3]<807
   mm.append(min(av[0],av[1],W-av[2],H-av[3])/W*100),(i,j,av)
  frame=frame.transform((W,H),Image.Transform.EXTENT,(xx,yy,xx+rw,yy+rh),Image.Resampling.BILINEAR)
  frame=frame.convert('RGB')
  BIRD_PROP={8:'perch',9:'perch',11:'perch',13:'perch',14:'fly',16:'perch',17:'basket'}
  if i in BIRD_PROP:
   bd=ImageDraw.Draw(frame); mode=BIRD_PROP[i]
   if mode=='basket':
    BP.bird(bd,404,682,1.55,'basket'); BP.basket(bd,404,714,180,60)
   elif mode=='fly':
    BP.bird(bd,352,336+9*math.sin(t*2.4),1.2,'fly')
   else:
    bd.line((26,410,268,352),fill='#5B3E2A',width=11)
    bd.ellipse((60,372,116,404),fill='#5E7C4A')
    BP.bird(bd,212,362,1.95,'perch')
  raw.stdin.write(frame.tobytes())
 raw.stdin.close(); assert raw.wait()==0
 for k in hand_range: assert max(hand_range[k])-min(hand_range[k])>(10 if (i,k) in ((8,0),(25,0)) else 20) and min(blinks[k])<.1,(i,k)
 tmp.replace(out)
 (BUILD/f'.m31-{i:02}.ok').write_text(sig)
 print(i,c['kind'],speaker,c['motion'],n,'frames','arms',[(round(max(v)-min(v))) for v in hand_range.values()],'min_margin',round(min(mm),1) if mm else None,flush=True)

if __name__=='__main__':
 m=json.loads((BUILD/'manifest.json').read_text()); sig=hashlib.sha256(b''.join(Path(n).read_bytes() for n in ['animate_ep33.py','motion_test.py','stage_ep33.py','speak_ep33.py','../episodes/ep33/build-motion/manifest.json',CAPTIONS_PATH])).hexdigest()
 args=sys.argv[1:]; indices=list(map(int,args[1:])) if args[0]=='--only' else list(range(int(args[0]),int(args[1])+1)); start=time.monotonic()
 for i in indices:
  c=m['clips'][i]; state=BUILD/f'.m31-{i:02}.ok'; dst=BUILD/f'clip{i:02}.mp4'
  if state.exists() and state.read_text()==sig and dst.exists() and dst.stat().st_size>30000: continue
  if time.monotonic()-start>104: print('budget stop',i,flush=True); break
  render(i,c,sig)
