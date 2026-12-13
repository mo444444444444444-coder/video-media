import random
from paperart import hx
import props as P

def stage(cv,set_id,seed,opening=False):
 r=random.Random(seed); shaded={'patio':('#F2DAC7','#DDB0A1','#B98378'),'table':('#F2DBBA','#C98779','#C59170'),'alley':('#EECAC4','#D5938C','#C79784'),'door':('#F5D4BB','#E0A198','#CA8C7D')}; a,b,c=shaded[set_id]; cv.fill_grad([(0,hx(a)),(.52,hx(b)),(1,hx(c))]);
 l=cv.layer((-50,120,1130,1910));
 if set_id=='alley':
  for side in [-1,1]:
   x=540+side*650; z=540+side*65; top=520 if side==1 else 360; l.poly([(x,top),(z,907),(z,1230),(x,1830)],hx('#BA7B76' if side==1 else '#DB9E8B')); l.line([(x,top),(z,907)],16,hx('#975F61'))
   for q in (1,2,3):
    a=q/4; w=80+a*58; xx=z+(x-z)*a; yy=972-(a*265);l.rr((xx-w*.5,yy,xx+w*.5,yy+110+80*a),12,hx('#81576A'))
  l.poly([(-20,1890),(470,1226),(610,1226),(1090,1890)],hx('#E1B4A0'))
 else:
  l.poly([(-30,598),(1120,548),(1120,1366),(-30,1350)],hx('#D6A18E' if set_id!='table' else '#E8B594'))
  for q in range(12):
   y=670+q*60;l.line([(-30,y),(1120,y-38)],2,(132,89,82,52))
  if set_id in ('patio','table'):
   for x in (145,915):
    l.rr((x-90,710,x+90,1071),38,hx('#845F74')); l.rr((x-68,731,x+68,1052),24,hx('#EECB9D'));l.line([(x,736),(x,1043)],8,hx('#986872'));l.line([(x-63,900),(x+63,900)],9,hx('#986872'))
   for x,y in [(80,1275),(991,1360),(790,1266)]:
    l.poly([(x-42,y),(x+41,y),(x+26,y+120),(x-28,y+120)],hx('#A76458'))
    for q in range(5):
     dx=r.randint(-76,76); yy=y-80-r.randint(0,85);l.line([(x,y),(x+dx,yy)],5,hx('#73795D'));l.ell((x+dx-17,yy-23,x+dx+21,yy+16),hx('#949579'))
  if set_id=='door':
   px=520 if seed%2 else 740;l.rr((px-148,675,px+146,1412),113,hx('#795064'));l.rr((px-121,708,px+122,1414),96,hx('#976981'));l.line([(px,745),(px,1410)],10,hx('#754C61'));l.ell((px+48,1094,px+69,1114),hx('#EABA78'));l.rr((px-176,1388,px+174,1444),9,hx('#AF7F7A'))
  if set_id=='door' and opening:
   l.rr((px-121,708,px+122,1414),96,hx('#513D56'));l.poly([(px-115,755),(px-215,815),(px-211,1434),(px-115,1414)],hx('#996F87'));l.ell((px-193,1094,px-178,1110),hx('#EABA78'))
  if set_id=='table':l.rr((105,1420,984,1690),20,hx('#B78563'));l.rr((82,1385,1002,1454),26,hx('#CD9D72'));l.line([(178,1690),(166,1780)],21,hx('#875D50'));l.line([(930,1690),(947,1780)],21,hx('#875D50'))
 cv.paste(l)
M='maryam';G='granny';Y='yusuf';S='salim'
SHOTS=[('door',(M,S),'basket','wide'),('patio',(M,),'basket','close'),('patio',(S,),'hold','close'),('patio',(S,M),'hold','two'),('alley',(),'basket','wide'),('patio',(M,S),'basket','two'),('table',(),'orange','close'),('table',(M,),'pencil','close'),('table',(G,),'letter','close'),('patio',(G,S,M),'pencil','wide'),('table',(S,),'pencil','close'),('table',(S,M),'letter','two'),('patio',(M,),'ball','close'),('table',(M,S),'letter','two'),('table',(S,),'draw','close'),('table',(),'pack','close'),('table',(M,S),'pack','two'),('alley',(M,S),'hold','wide'),('door',(M,),None,'close'),('door',(Y,),'handoff','close'),('door',(S,Y),'read','two'),('door',(Y,),'draw','close'),('door',(),'draw','close'),('door',(Y,M,S),None,'wide'),('door',(S,Y,M),'pieces','wide'),('door',(Y,),'pieces','close'),('door',(Y,M),None,'two'),('alley',(M,S),None,'wide'),('patio',(M,S,Y),'basket','wide')]
