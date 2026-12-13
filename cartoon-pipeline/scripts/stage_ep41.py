"""Blocking and backdrops for the bridge story. All on-screen words are in captions.json."""
from paperart import hx
import props as P
import random,math

def stage(cv,set_id,seed):
 r=random.Random(seed); palette={'lane':('#372747','#76566E','#BB826F'),'east':('#242C50','#525478','#A57887'),'span':('#342D5A','#665480','#826F8F'),'west':('#2D294F','#5D5372','#A87576')}; a,b,c=palette[set_id]
 cv.fill_grad([(0,hx(a)),(.62,hx(b)),(1,hx(c))]); moon=(850,265) if set_id in ('east','lane') else (208,299); P.moon(cv,*moon,48)
 stars=cv.layer((0,0,1080,890));
 for x,y in [(r.randint(20,1060),r.randint(105,790)) for _ in range(43)]:stars.ell((x,y,x+4,y+4),(255,222,182,170))
 cv.paste(stars); P.hills(cv,(-20,960,1100,1400),hx('#4D405F'),amp=57,seed=seed);P.hills(cv,(-20,1050,1100,1550),hx('#36304E'),amp=65,seed=seed+8)
 if set_id=='lane':
  for j,(x,y,w,h) in enumerate([(80,1260,260,360),(400,1150,210,230),(647,1100,180,210),(960,1240,260,370)]): P.house(cv,x,y,w,h,wall=hx(['#887185','#80617B','#796582','#9D7080'][j]),roof=hx('#4A354E'),seed=seed+j)
  P.ground(cv,1250,hx('#5F4B65'),amp=23,seed=seed);return
 P.water(cv,(-35,1180,1115,1935),hx('#4D4F76'),hx('#8077A2'),seed=seed)
 lay=cv.layer((-50,1040,1130,1950));
 if set_id=='east': poly=[(-20,1120),(460,1150),(720,1210),(960,1264),(1140,1510),(1140,1930),(-20,1930)]
 elif set_id=='west': poly=[(660,1140),(1100,1080),(1100,1930),(-20,1930),(82,1440),(191,1260),(356,1190)]
 else: poly=[(426,1060),(652,1060),(898,1220),(1100,1910),(-20,1910),(182,1220)]
 if set_id=='span':
  def edge(y):
   if y<1220:
    p=(y-1060)/160;return 426-244*p,652+246*p
   p=(y-1220)/690;return 182-202*p,898+202*p
  for y in (1186,1305,1435):
   l,r=edge(y)
   for x in (l+12,r-12):
    lay.line([(x,y),(x,y+82)],24,hx('#352B48')); lay.line([(x-6,y+24),(x-6,y+80)],5,hx('#87666F'))
 lay.poly(poly,hx('#694C62'))
 if set_id=='span':
  for j in range(12):
   y=1084+71*j; l,r=edge(y); lay.line([(l+6,y),(r-5,y+7)],6,hx('#4B374E'))
  for side in (0,1):
   for y in (1070,1150,1230,1360,1510,1700):
    x=edge(y)[side];lay.line([(x,y-50),(x,y+4)],12,hx('#9A777A'))
   lay.line([(edge(y)[side],y-50) for y in (1070,1150,1230,1360,1510,1700,1810)],7,hx('#BB9182'))
 cv.paste(lay)

M='maryam';G='granny';S='salim';Y='yusuf'
# Each row: set, people in visual order, who holds lantern, shot distance.
SHOTS=[('span',(M,G),M,'wide'),('lane',(),None,'wide'),('lane',(M,),M,'close'),('lane',(G,M),M,'two'),('east',(M,G),M,'wide'),('east',(M,),M,'close'),('east',(S,),None,'two'),('east',(S,M),M,'two'),('east',(M,S),M,'close'),('east',(S,),None,'wide'),('east',(G,M),M,'two'),('span',(M,),M,'close'),('span',(),None,'close'),('span',(S,M),M,'two'),('span',(M,S),M,'wide'),('span',(M,S),M,'two'),('span',(G,M),M,'wide'),('span',(G,M),M,'close'),('span',(M,),M,'two'),('span',(G,M,S),M,'wide'),('west',(S,G,M),M,'wide'),('west',(S,),None,'close'),('west',(S,M),M,'two'),('west',(M,S),S,'two'),('span',(Y,),None,'close'),('west',(S,Y),S,'two'),('span',(S,Y),S,'wide'),('lane',(S,M,Y),S,'wide'),('west',(M,S),S,'wide')]
