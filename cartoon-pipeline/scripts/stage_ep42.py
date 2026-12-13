import random, math
from paperart import hx
import props as P

def stage(cv, set_id, seed):
 r=random.Random(seed); palettes={'clearing':('#A49E85','#D2C097','#E9BB7F'),'fields':('#55574F','#8F9B82','#D8AC78'),'shed':('#76534A','#B88862','#D6A477'),'wall':('#797368','#AFAD91','#BE875F'),'garden':('#F6C68E','#E2DCAA','#7B9B61')}; a,b,c=palettes[set_id];cv.fill_grad([(0,hx(a)),(.56,hx(b)),(1,hx(c))]);
 if set_id in ('fields','garden','clearing'):
  if set_id in ('garden','clearing'): P.sun(cv,810,340,93,hx('#FFF2AE'))
  else:
   layer=cv.layer((-10,110,1090,880));
   for x,y in [(200,300),(600,270),(970,400),(50,525)]:
    for j in range(4): layer.ell((x-170+j*76,y-60-j*7,x+120+j*35,y+82),(84,100,97,210))
   cv.paste(layer)
  P.hills(cv,(-40,980,1120,1340),hx('#899260'),amp=40,seed=seed);P.hills(cv,(-40,1070,1120,1450),hx('#687747'),amp=53,seed=seed+4);P.ground(cv,1170,hx('#B38761') if set_id=='garden' else hx('#78775F'),amp=26,seed=seed)
  if set_id=='garden':
   l=cv.layer((-20,1100,1100,1920));
   for j in range(28):
    x=r.randrange(50,1030);y=r.randrange(1230,1920); w=13+y/130
    l.line([(x,y),(x-3,y-45)],4,hx('#627C45'));l.ell((x-w,y-56,x+2,y-34),hx('#7E9E52'));l.ell((x-1,y-76,x+w,y-46),hx('#97B169'))
   cv.paste(l)
 else:
  l=cv.layer((-40,-20,1120,1940))
  if set_id=='shed':
   l.poly([(-20,100),(1100,50),(1100,435),(-20,670)],hx('#614742'));l.line([(0,628),(1100,399)],29,hx('#9C715D'))
   for x in (95,938):l.rr((x,370,x+65,1730),11,hx('#724B41'))
   l.rr((160,720,805,1225),20,hx('#82937A'));l.rr((187,747,780,1198),5,hx('#9DAA90')); l.line([(471,740),(471,1210)],15,hx('#6D6250'))
  else:
   for j in range(12):
    y=265+j*98
    for k in range(7):
     x=k*181-(j%2)*85; shade=r.choice(['#B5896F','#BE9176','#B08C75','#C1987F']);l.rr((x+4,y+4,x+174,y+89),10,hx(shade))
   l.poly([(-10,188),(1080,118),(1080,263),(-10,303)],hx('#6F655A'))
  cv.paste(l);P.ground(cv,1260,hx('#AC7754') if set_id=='shed' else hx('#997C61'),amp=15,seed=seed)

M='maryam';G='granny';Y='yusuf'
SHOTS=[('shed',(Y,M),'jar','wide'),('fields',(),None,'wide'),('shed',(Y,),None,'close'),('shed',(M,),None,'close'),('shed',(),'small','close'),('shed',(M,Y),'small','two'),('shed',(Y,),'small','close'),('shed',(Y,),'small','close'),('shed',(),'small','close'),('shed',(Y,M),'jar','two'),('wall',(G,),'jar','close'),('wall',(M,G,Y),'jar','wide'),('wall',(),'both','close'),('wall',(M,),'both','close'),('wall',(M,Y),'board','two'),('wall',(Y,),'board','close'),('wall',(Y,M),'both','two'),('wall',(),'both','close'),('wall',(G,M),'jar','two'),('fields',(),'jar','wide'),('garden',(G,),'jar','close'),('garden',(Y,G),'jar','two'),('garden',(M,),'small','close'),('garden',(Y,),'small','close'),('garden',(),'leaf','close'),('garden',(Y,M),'jar','two'),('garden',(G,),'jar','close'),('garden',(M,Y,G),None,'wide'),('garden',(M,Y),'leaf','wide')]
