import random
from paperart import hx

def stage(cv,set_id,seed,phase):
 r=random.Random(seed)
 c={'morning':('#328C9B','#C2E8D7','#D9CB9E'),'noon':('#458FA5','#D3F3DA','#E9C48C'),'evening':('#426882','#9DBBB6','#E7AF81')}[phase]
 cv.fill_grad([(0,hx(c[0])),(.56,hx(c[1])),(1,hx(c[2]))]); l=cv.layer((-80,-30,1130,1930))
 # One separated disc, drawn only on shots where looking at the sky matters.
 if set_id=='sky':
  x,y={'morning':(232,443),'noon':(555,272),'evening':(843,591)}[phase]
  l.ell((x-81,y-81,x+81,y+81),hx('#FFF4BE'))
 for j,(height,col) in enumerate([(745,'#9AA28F'),(850,'#C6A57D'),(995,'#E0BD8C')]):
  pts=[(-80,1750),(-80,height+30),*[(x,height+r.randint(-87,80)) for x in range(0,1131,190)],(1130,height+42),(1130,1790)];l.poly(pts,hx(col))
 l.poly([(-80,1270),(265,1140),(697,1238),(1130,1147),(1130,1930),(-80,1930)],hx('#F2D4A2'))
 for j in range(14):
  x=r.randint(35,1030); y=r.randint(1125,1620); l.arc((x-33,y-8,x+58,y+12),6,169,3,hx('#CBA577'))
 if set_id=='ledge':
  l.poly([(-80,932),(1130,872),(1130,1200),(-80,1248)],hx('#B79572'))
  for x in range(-60,1130,170): l.line([(x,953),(x+20,1199)],6,hx('#997A62'))
 if set_id=='home':
  l.poly([(112,1298),(122,754),(577,619),(895,787),(887,1311)],hx('#C5AB76'));l.poly([(69,784),(571,576),(942,788),(927,834),(577,669),(84,823)],hx('#416676'));l.rr((460,826,649,1295),35,hx('#587C83'))
 cv.paste(l)

K='karim'; M='maryam'
SHOTS=[('sand',(K,M),'stick','wide'),('sand',(K,),'long','close'),('sand',(),'long','wide'),('sand',(K,),'gesture','wide'),('sand',(K,),'gesture','wide'),('ledge',(M,K),'long','two'),('sand',(M,K),'long','two'),('sand',(K,),'pebble','wide'),('ledge',(M,K),None,'wide'),('sand',(K,M),'short','wide'),('sand',(),'short','wide'),('sand',(),'pebble','wide'),('sand',(K,),'short','close'),('sky',(M,),None,'wide'),('sky',(),None,'wide'),('ledge',(M,K),None,'two'),('sand',(M,K),'stick','two'),('sand',(),'stick','wide'),('sand',(K,),'stick','wide'),('sky',(),None,'wide'),('sand',(),'late','wide'),('sand',(K,),'late','wide'),('sand',(K,),'stones','close'),('sand',(K,M),'late','wide'),('ledge',(M,),'notebook','close'),('ledge',(K,),'notebook','close'),('home',(M,K),'notebook','wide'),('home',(K,M),None,'two'),('sand',(M,K),'late','wide')]
