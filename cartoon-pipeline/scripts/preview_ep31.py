import sys
from PIL import Image
from paperart import Canvas
import motion_test as R
from stage_ep31 import stage
_base=R.pal
R.pal=lambda name: {'yusuf':('#C6D2DC','#5E6C7A','#34281E'),'salim':('#FFE8C9','#785246','#392722'),
 'karim':('#8FB6C9','#3E6B4F','#3A2A1E'),'granny':('#486D8D','#315471','#F4E8CA'),
 'vendor':('#B89473','#566472','#BEB6A1'),'maryam':('#D580A7','#884966','#3F272E')}.get(name) or _base(name)

def shot(zone,names,seed,out):
 cv=Canvas(R=0.6,seed=seed); stage(cv,zone,seed)
 base=cv.finish(grain=.65,vig=.12,scrim=.13).convert('RGBA').resize((1080,1920),Image.Resampling.LANCZOS)
 lay=Image.new('RGBA',(1080,1920))
 xs={1:[540],2:[380,700],3:[330,560,790]}[len(names)]
 for n,x in zip(names,xs):
  s=1.75*(.57 if len(names)==1 else .51)*{'salim':1.0,'yusuf':.95,'karim':.90}.get(n,1.0)*(1.4)
  y=1560
  R.torso(lay,x,y,s,n)
  hd=R.face(n,s,0,1.0,0,0.4); lay.alpha_composite(hd,(round(x-hd.width/2),round(y-266*s-hd.height/2)))
 base.alpha_composite(lay); base.convert('RGB').save(out,quality=90)
 print(zone,names,out,flush=True)

shot('yard',['salim','karim'],59,'/tmp/p_yard.png')
shot('village',['karim'],61,'/tmp/p_village.png')
shot('market',['vendor','salim'],63,'/tmp/p_market.png')
shot('yard_night',['salim','granny'],65,'/tmp/p_night.png')
shot('village_b',['karim','maryam'],67,'/tmp/p_vill_b.png')
shot('yard_b',['salim','karim','granny'],69,'/tmp/p_yard_b.png')
