#!/usr/bin/env python3
import math, subprocess, sys
from pathlib import Path
import numpy as np
import os
from PIL import Image, ImageDraw, ImageFont,ImageFilter
from paperart import Canvas
from plan_ep40 import M, O, F
from scene_engine import BG

OUT=Path('/downloads/cartoon-motion-tests')
W,H,FPS=576,1024,24
INK='#342B32'; SKIN='#E6A979'; DARK='#B77758'; WHITE='#FFF7E9'
FONTS=Path('/usr/share/fonts/truetype/noto')
FONT=ImageFont.truetype(str(FONTS/'NotoSansArabic-Bold.ttf'),43)
BADGE=ImageFont.truetype(str(FONTS/'NotoSansArabic-Bold.ttf'),16)
T=math.tau

# Poses keyed for each beat, not a repeating walk or wave cycle.
SHOTS={
 1:dict(file='01-maryam-market', bg=M(19), name='maryam', center=(274,850), s=1.13, cap=('يا سَليمُ!','لِنَصنَعْ طائِرَةً'), blink=(1.35,3.38), stretch=.06,
        reach=[(0,22),(0.55,22),(1.30,91),(2.10,110),(2.72,86),(3.52,56),(5.1,28)], turn=[(0,0),(0.7,-5),(1.48,13),(2.76,7),(4.0,0)], wrist=[(0,8),(1.3,22),(2.1,48),(2.8,9),(5.1,10)]),
 2:dict(file='02-grandma-orchard', bg=O(24), name='granny', center=(400,920), s=1.35, cap=('هَلْ لِطائِرَتِكُما','ذَيلٌ طَويلٌ؟'),blink=(.93,2.76),stretch=.11,
        reach=[(0,12),(.38,19),(1.05,63),(1.55,77),(2.20,111),(3.4,54),(4.7,25)], turn=[(0,5),(.65,10),(1.6,-12),(2.45,-19),(3.5,-4)], wrist=[(0,4),(.7,8),(1.55,38),(2.5,14),(4.2,5)]),
 3:dict(file='03-salim-meadow', bg=F(37), name='salim', center=(190,811), s=.93, cap=('الذَّيلُ يُساعِدُها','عَلى الثَّباتِ'),blink=(1.03,4.03),stretch=.09,
        reach=[(0,68),(.52,77),(1.19,117),(2.05,137),(2.8,122),(3.17,112),(4.38,126),(5.5,103)], turn=[(0,-2),(.8,9),(1.5,16),(2.5,13),(3.36,4),(4.61,11),(5.5,2)], wrist=[(0,10),(1.2,27),(2.15,11),(3.3,15),(4.6,30),(5.5,10)])}


def interp(keys,t):
 for (a,v),(b,w) in zip(keys,keys[1:]):
    if t<=b:
      u=max(0,min(1,(t-a)/(b-a))); u=u*u*(3-2*u);return v+(w-v)*u
 return keys[-1][1]


def pal(name):
 return {'vendor':('#B89473','#566472','#BEB6A1'), 'maryam':('#D580A7','#884966','#3F272E'), 'granny':('#486D8D','#315471','#F4E8CA'), 'salim':('#FFE8C9','#785246','#392722'), 'teacher':('#EFE8DA','#8A7A62','#B9B2A6')}[name]


def limb(canvas,sx,sy,a,b,side,s,coat):
 d=ImageDraw.Draw(canvas)
 def joint(x,y,r,fill): d.ellipse((x-r,y-r,x+r,y+r),fill=fill)
 r,q=map(math.radians,(a,a+b)); ex=sx+side*52*s*math.sin(r);ey=sy+52*s*math.cos(r)
 hx=ex+side*45*s*math.sin(q);hy=ey+45*s*math.cos(q)
 d.line([(sx,sy),(ex,ey)],fill=coat,width=round(32*s));joint(sx,sy,17*s,coat);joint(ex,ey,18*s,coat)
 fdx,fdy=hx-ex,hy-ey; fl=math.hypot(fdx,fdy) or 1.0; ux,uy=fdx/fl,fdy/fl; nx,ny=-uy,ux
 w0,w1=12.0*s,6.8*s
 d.polygon([(ex+nx*w0,ey+ny*w0),(hx+nx*w1,hy+ny*w1),(hx-nx*w1,hy-ny*w1),(ex-nx*w0,ey-ny*w0)],fill=SKIN)
 joint(ex,ey,11.5*s,SKIN);joint(hx,hy,6.8*s,SKIN)
 # Palm plus three short fingers and a thumb, following the wrist direction.
 fore=(side*math.sin(q),math.cos(q)); cross=(-fore[1],fore[0]); px=hx-fore[0]*4*s;py=hy-fore[1]*4*s
 d.ellipse((px-12*s,py-11*s,px+12*s,py+12*s),fill=SKIN)
 for j,l in enumerate([9.5,11.5,9.0]):
    across=(j-1)*6.0*s; fx=px+cross[0]*across+fore[0]*8*s;fy=py+cross[1]*across+fore[1]*8*s
    tx=fx+fore[0]*l*s;ty=fy+fore[1]*l*s
    d.line([(fx,fy),(tx,ty)],fill=SKIN,width=max(3,round(7.0*s)));joint(tx,ty,3.6*s,SKIN)
 tx=px+cross[0]*10.5*s+fore[0]*2*s;ty=py+cross[1]*10.5*s+fore[1]*2*s
 d.line([(px,py),(tx,ty)],fill=SKIN,width=round(8.0*s));joint(tx,ty,4.0*s,SKIN)
 return hx,hy


def torso(canvas,x,y,s,name,legs=True):
 d=ImageDraw.Draw(canvas); body,trim,_=pal(name)
 def p(u,v):return x+s*u,y+s*v
 def box(a,b,c,e):return (*p(a,b),*p(c,e))
 # soft ground shadow: blurred ellipse, 30% dark, scaled with the body
 if not os.environ.get('MT_NOSHADOW'):
  sh_w=int(95*s); sh_h=int(66*s)
  _sh=Image.new('RGBA',(sh_w,sh_h),(0,0,0,0)); _sd=ImageDraw.Draw(_sh)
  _sd.ellipse((int(sh_w*.05),int(sh_h*.05),int(sh_w*.95),int(sh_h*.95)),fill=(46,32,20,72))
  _sh=_sh.filter(ImageFilter.GaussianBlur(max(8,int(9*s))))
  canvas.alpha_composite(_sh,(int(x-sh_w/2),int(y-sh_h*.5)))
 if name!='granny' and legs:
    for side in (-1,1):
      d.rounded_rectangle(box(side*28-13,-88,side*28+13,-13),radius=round(10*s),fill=DARK)
      d.rounded_rectangle(box(side*29-22,-26,side*29+22,0),radius=round(9*s),fill=trim)
 if name=='granny':
    d.polygon([p(-44,-212),p(44,-212),p(64,-52),p(-66,-52)],fill=body)
 else:
    d.polygon([p(-51,-210),p(51,-210),p(76,-52),p(-78,-52)],fill=body)
 d.rounded_rectangle(box(-78,-76,76,-47),radius=round(10*s),fill=body)
 d.polygon([p(-46,-208),p(-23,-208),p(-20,-112),p(-54,-107)],fill=trim)
 d.polygon([p(46,-208),p(23,-208),p(20,-112),p(54,-107)],fill=trim)
 d.rounded_rectangle(box(-16,-236,16,-199),radius=round(9*s),fill=DARK)



def face(name,s,angle,blink,voice,t):
 # Independent rig surface. The eye and mouth shapes are drawn onto the head before the joint rotates.
 N=236*s; head=Image.new('RGBA',(round(N),round(N))); d=ImageDraw.Draw(head)
 cx=117;cy=114; body,trim,hair=pal(name)
 def box(a,b,c,e):return ((cx+a)*s,(cy+b)*s,(cx+c)*s,(cy+e)*s)
 def el(a,b,c,e,col):d.ellipse(box(a,b,c,e),fill=col)
 def arc(a,b,c,e,start,end,col,width):d.arc(box(a,b,c,e),start,end,fill=col,width=max(1,round(width*s)))
 dx=min(7,max(-7,angle*.35))
 if name=='teacher':
    el(-69,-70,70,57,'#B9B2A6')
    for u,v,r in [(-40,-40,21),(-17,-52,23),(11,-55,21),(35,-43,19),(49,-36,16)]:el(u-r,v-r,u+r,v+r,'#B9B2A6')
 elif name=='yusuf':
    el(-69,-70,70,55,hair); el(-66,-56,66,4,hair); el(-64,-36,64,-8,hair)
 elif name=='karim':
    el(-66,-64,66,40,hair); el(-60,-38,60,-6,hair)
 elif name=='granny':
    for side in (-1,1):
      u=56*side+dx;el(u-10,-3,u+10,19,DARK)
    el(-71,-81,71,73,'#EFE5D1'); el(-64,-60,65,79,'#F7EDD8')
    el(-70,52,70,118,'#F7EDD8'); el(-62,56,62,112,'#F1E3C8')
 else:
    el(-69,-70,70,57,hair)
    for i,(u,v) in enumerate([(-57,-27),(-50,-51),(-28,-65),(-3,-73),(22,-71),(47,-57),(61,-35)]):
      el(u-20,v-20,u+21,v+18,hair)
 el(-57+dx,-52,58+dx,63,SKIN)
 if name!='granny':
    for side in (-1,1):
      u=56*side+dx;el(u-10,-3,u+10,19,DARK)
 if name=='granny':
    el(-59,-73,60,-40,'#F8EED7'); arc(-59,-59,60,-33,0,180,'#E9D4AB',4)
    for u in range(-42,51,17):el(u-2,-45,u+2,-40,'#A46D48')
    # forehead lines, flat and thin
    arc(-27,-36,27,-29,200,340,'#CBA98F',2)
    arc(-24,-30,24,-24,200,340,'#D3B39A',2)
 else:
    for u,v,r in [(-40,-40,21),(-17,-52,23),(11,-55,21),(35,-43,19),(49,-36,16)]:el(u-r,v-r,u+r,v+r,hair)
    if name=='maryam':
      for delta in (-1,0,1):el(41+delta*7,-48+abs(delta)*3,48+delta*7,-41+abs(delta)*3,'#EB997D')
 for u in (-26+dx,26+dx):
    if name=='granny': arc(u-16,-22,u+16,-8,203,337,'#B49B85',4)
    else: arc(u-16,-26,u+16,-7,199,342,'#6A4136',4)
    if blink<.25: arc(u-13,5,u+13,15,0,180,'#62413F',4)
    else:
      h=14*blink*(.76 if name=='granny' else 1.0);el(u-14,8-h,u+14,8+h,WHITE)
      look=dx*.50;el(u-7+look,8-h*.69,u+7+look,8+h*.7,INK)
      if blink>.55:el(u-4+look,2,u+look,6,'white')
      if name=='granny' and blink>.55:
        el(u-15,8-h-1,u+15,8-h+6,SKIN)
        arc(u-15,8-h,u+15,8+h+1,202,338,'#7E5A4A',3)
      if name=='granny':
        out=1 if u>0 else -1
        for dy,dl in ((-1,6),(4,5)):
          d.line([((cx+u+out*14)*s,(cy+8+dy)*s),((cx+u+out*(14+dl))*s,(cy+8+dy-4)*s)],fill='#C6A48E',width=max(1,round(2*s)))
        arc(u-12,12,u+12,22,25,155,'#E2C9B6',2)
 for u in (-43+dx,43+dx):
    if name=='granny': el(u-8,26,u+8,33,'#E6B29E')
    else: el(u-9,24,u+10,34,'#D98D7B')
 if name=='granny':
    for sgn in (-1,1):
      pts=[(dx+sgn*12,20),(dx+sgn*17,26),(dx+sgn*19,32),(dx+sgn*18,37)]
      d.line([((cx+x)*s,(cy+y)*s) for x,y in pts],fill='#C99C7E',width=max(1,round(2*s)),joint='curve')
    # soft chin shadow so the jaw reads against the veil
    arc(-22,46,22,62,26,154,'#E0B78F',2)
 if name=='karim':
    el(-58,-84,58,-42,'#C9A24E'); el(-62,-52,62,-42,'#B08A33')
    d.line([(u*s,v*s) for u,v in [(-54,-48),(54,-44)]],fill='#8E6B22',width=max(2,round(4*s)))
 if name=='teacher':
    el(-58,22,-14,72,'#E6DFCE'); el(14,22,58,72,'#E6DFCE'); el(-34,46,34,80,'#F1EADA')
    el(-74,-90,74,-52,'#E7DCC6'); el(-60,-102,60,-64,'#F4EDDD')
    for u,v in [(-44,-78),(-14,-86),(16,-86),(44,-80)]:
      d.line([(u*s,v*s),((u+6)*s,(v+34)*s)],fill='#D9CBAF',width=max(1,round(3*s)))
    d.line([(u*s,v*s) for u,v in [(-72,-56),(72,-52)]],fill='#C2B08A',width=max(2,round(5*s)))
    d.line([(u*s,v*s) for u,v in [(-70,-88),(70,-84)]],fill='#DCCFB4',width=max(2,round(4*s)))
 arc(dx-7,13,dx+7,25,0,162,'#C48B64',2)
 if voice>.15:
    wide=(9 if name=='granny' else 10)+3*(.5+.5*math.sin(t*22)); high=3+8*voice if name=='granny' else 3+9*voice
    yc=34 if name=='granny' else 40
    el(dx-wide,yc-high*.54,dx+wide,yc+high*.9,'#68373D')
    if voice>.48:el(dx-wide*.53,yc+high*.34,dx+wide*.53,yc+high*.73,'#E39594')
 elif name=='granny':
    arc(dx-16,28,dx+16,40,15,165,'#A2605C',3)
 else: arc(dx-17,29,dx+17,49,13,167,'#754342',4)
 return head.rotate(-angle,Image.Resampling.BICUBIC,expand=False)


def kite(im,x,y,a,s=1,tail=True,red=False):
 d=ImageDraw.Draw(im);theta=math.radians(a)
 def p(u,v):return (x+s*(u*math.cos(theta)-v*math.sin(theta)),y+s*(u*math.sin(theta)+v*math.cos(theta)))
 if tail:
    wave=math.sin(a*.18)*19
    # Broad silk ribbon, sewn onto the tip with three tied strips.
    path=[(0,47),(-6,59),(-15,71),(-19,83),(-18+wave*.2,95),(-9+wave*.49,108),(6+wave*.79,122),(17+wave,135),(16+wave,149)]
    offsets=[9,10,10,9,9,8,7,7,4]
    outline=[p(u-w,v) for (u,v),w in zip(path,offsets)]+[p(u+w,v) for (u,v),w in reversed(list(zip(path,offsets)))]
    d.polygon(outline,fill='#C26255');d.line([p(u+w*.50,v) for (u,v),w in zip(path,offsets)],fill='#F0A27A',width=round(2.3*s))
    for j in (2,4,6):
      u,v=path[j]; d.polygon([p(u,v),p(u-21,v-8),p(u-17,v+10),p(u,v+2),p(u+20,v+10),p(u+17,v-8)],fill='#F6C376' if j!=4 else '#F2DBC1')
 d.polygon([p(0,-54),p(42,0),p(0,52),p(-42,0)],fill='#883B40' if red else '#316B91')
 d.polygon([p(0,-48),p(36,0),p(0,44)],fill='#DB7162' if red else '#91D0D5')
 d.line([p(-38,0),p(38,0)],fill='#244E75',width=round(3*s))
 return p(0,26)


def subtitle(image,lines):
 d=ImageDraw.Draw(image); rect=(42,826,534,977)
 d.rounded_rectangle(rect,23,fill=(27,36,45),outline='#E1D0A6',width=2)
 d.rounded_rectangle((42,826,51,977),4,fill='#F0B751')
 for j,c in enumerate(lines):
    width=d.textlength(c,font=FONT,direction='rtl',language='ar'); assert width<446,(c,width)
    top=833+j*67; l,t,r,b=d.textbbox((0,0),c,font=FONT,direction='rtl',language='ar')
    assert b-t<=75,(c,b-t)
    d.text(((W-(r-l))/2-l,top+(68-(b-t))/2-t),c,font=FONT,fill=WHITE,direction='rtl',language='ar')
 d.rounded_rectangle((202,35,374,75),20,fill=WHITE)
 d.ellipse((218,51,226,59),fill='#E89347')
 d.text((292,56),'الكرتون زمان',font=BADGE,direction='rtl',language='ar',anchor='mm',fill='#233040')


def main(index):
 cfg=SHOTS[index]; audio=OUT/f'voice-{index}.mp3'; pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(audio),'-f','s16le','-ar','24000','-ac','1','-']),dtype='<i2').astype(np.float32)/32768
 shift=.24; length=max({1:4.9,2:4.25,3:5.15}[index],len(pcm)/24000+shift+.52)
 rms=[]
 for i in range(math.ceil(length*FPS)):
    a=max(0,round((i/FPS-shift-.020)*24000));b=max(0,min(len(pcm),round((i/FPS-shift+.018)*24000)))
    rms.append(float(np.sqrt(np.mean(pcm[a:b]**2))) if b>a else 0)
 limit=max(.023,float(np.quantile([r for r in rms if r>.007],.85)))
 cv=Canvas(R=.60,seed=50+index); bg,kw=cfg['bg']; BG[bg](cv,**kw); backdrop=cv.finish(grain=.6,vig=.18,scrim=.32).convert('RGB').resize((W,H),Image.Resampling.LANCZOS)
 raw=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',str(audio),'-af','adelay=240:all=1,apad=pad_dur=1','-t',str(len(rms)/FPS),'-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(OUT/(cfg['file']+'.mp4'))],stdin=subprocess.PIPE)
 masks=[]; pose=[]
 for i,r in enumerate(rms):
    t=i/FPS; u=t/length; prog=u*u*(3-2*u)
    openness=min(1,max(0,(r-.011)/max(.012,limit-.011)))**.57
    blink=1.0
    for when in cfg['blink']:
      z=abs(t-when)/.105
      if z<1:blink=min(blink,z*z)
    a=interp(cfg['reach'],t); b=interp(cfg['wrist'],t); yaw=interp(cfg['turn'],t)
    canvas=Image.new('RGBA',(W,H)); x,y=cfg['center'];s=cfg['s']; n=cfg['name']; coat,_,_=pal(n)
    # Layer order: far arm > torso > head with eye/mouth > near arm > kite/string > foreground.
    side=-1 if index==2 else 1
    sx=x+side*46*s; sy=y-192*s
    limb(canvas,x-side*48*s,y-192*s,18+6*math.sin(t*2),8,-side,s,coat)
    torso(canvas,x,y,s,n)
    head=face(n,s,yaw,blink,openness,t)
    canvas.alpha_composite(head,(round(x-head.width/2 + yaw*.41*s),round(y-266*s-head.height/2 + 2.7*math.sin(t*3.2))))
    hand=limb(canvas,sx,sy,a,b,side,s,coat)
    if index==3:
      kx=400+37*math.sin(.8+t*1.45); ky=334-125*prog+17*math.sin(t*2.1); tilt=14*math.sin(t*2+.45)
      connect=(kx-4,ky+19); d=ImageDraw.Draw(canvas); d.line([hand,((hand[0]+connect[0])/2+17,(hand[1]+connect[1])/2+13),connect],fill='#F8EAD1',width=3)
      kite(canvas,kx,ky,tilt,s=1.24,tail=True)
    elif index==1:
      kite(canvas,463,473+8*math.sin(t*2),-9+6*math.sin(t*2.3),s=.83,tail=True)
    else:
      kite(canvas,176,658,-31+2*math.sin(t*1.2),s=.65,tail=False)
    frame=Image.alpha_composite(backdrop.convert('RGBA'),canvas)
    zoom=1.06+cfg['stretch']*prog
    rw,rh=W/zoom,H/zoom
    xx=(W-rw)*(.12+.80*prog if index==1 else .74-.46*prog if index==2 else .44+.18*prog)
    yy=(H-rh)*(.45 if index!=3 else .83-.77*prog)
    frame=frame.transform((W,H),Image.Transform.EXTENT,(xx,yy,xx+rw,yy+rh),Image.Resampling.BICUBIC).convert('RGB')
    subtitle(frame,cfg['cap']); raw.stdin.write(frame.tobytes())
    pose.append((i,t,openness,blink,yaw,hand,xx,yy,r))
    if i in ([round(cfg['blink'][0]*FPS),round(cfg['reach'][-3][0]*FPS),round((length-.48)*FPS)]): frame.save(OUT/f'{index}-frame-{i:03}.jpg',quality=94)
 raw.stdin.close(); assert raw.wait()==0
 voiced=[p for p in pose if p[-1]>.025]; quiet=[p for p in pose if p[-1]<.008]; assert voiced and quiet
 assert min(p[3] for p in pose)<.06 and max(p[3] for p in pose)==1
 assert max(p[4] for p in pose)-min(p[4] for p in pose)>12
 print(f'{index}: {len(pose)} frames, hand travel {max(x[5][1] for x in pose)-min(x[5][1] for x in pose):.0f}px vertical; head rotation {min(q[4] for q in pose):.1f}° to {max(q[4] for q in pose):.1f}°; voiced mouth mean {np.mean([x[2] for x in voiced]):.2f}; quiet max {max(x[2] for x in quiet):.2f}; blink {min(p[3] for p in pose):.2f}; camera {cfg["stretch"]:.0%} zoom change')

if __name__=='__main__':main(int(sys.argv[1]))
