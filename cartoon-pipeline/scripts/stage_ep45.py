from paperart import hx
import random
M,G,S='maryam','granny','salim'
# Zones preserve the direction of the action: the loom on the right, yarn door on the left, tea at the back.
SHOTS=[('room',(G,M),None,'two'),('room',(G,),None,'close'),('room',(M,),None,'two'),('room',(M,G),None,'two'),('room',(M,G),M,'two'),('yarn',(M,),M,'close'),('room',(M,),M,'close'),('room',(M,),M,'close'),('detail',(),None,'wide'),('room',(M,),None,'two'),('room',(M,G),None,'two'),('room',(M,G),None,'two'),('room',(G,),G,'close'),('room',(M,),M,'close'),('detail',(S,),S,'wide'),('yarn',(S,),S,'two'),('yarn',(S,M),S,'two'),('yarn',(S,),S,'close'),('room',(S,M),S,'two'),('room',(M,),M,'close'),('room',(M,),M,'close'),('detail',(),None,'wide'),('room',(M,G),None,'two'),('room',(G,),G,'close'),('tea',(M,),M,'close'),('tea',(M,),M,'two'),('tea',(M,G),None,'two'),('tea',(M,G),None,'two'),('tea',(G,M),None,'two')]

def stage(cv,zone,seed):
 cv.fill_grad([(0,hx('#362741')),(.42,hx('#71526A')),(.7,hx('#AE7A74')),(1,hx('#D1A179'))]);r=random.Random(seed);l=cv.layer((-20,-10,1100,1940));floor='#B58665'
 l.poly([(-20,1390),(1100,1230),(1100,1940),(-20,1940)],hx(floor)); l.poly([(214,1528),(700,1418),(946,1536),(516,1700)],hx('#7A495E'))
 for y in (0,39,78):l.line([(207+y,1577+y),(792+y,1437+y)],10,hx('#DEAD71'))
 wx=680 if zone!='yarn' else 160
 l.rr((wx,235,wx+283,713),79,hx('#413049'));l.rr((wx+25,262,wx+258,689),56,hx('#F1BF83'));l.poly([(wx+25,533),(wx+124,449),(wx+258,501),(wx+258,689),(wx+25,689)],hx('#AC966E'));l.line([(wx+140,276),(wx+140,690)],16,hx('#744D58'));l.line([(wx+24,475),(wx+257,475)],16,hx('#744D58'))
 for i in range(12):
  a=r.randint(35,1035); b=r.randint(195,1180);l.arc((a-13,b-7,a+31,b+8),9,167,2,hx('#94747E'))
 if zone in ('room','detail'):
  x=660 if zone=='room' else 545;y=600 if zone=='room' else 515;w=275 if zone=='room' else 450; h=530
  for k in (-1,1):l.rr((x+k*w/2-15,y-43,x+k*w/2+15,y+h+205),10,hx('#4F344B'));l.line([(x+k*w/2,y-28),(x+k*w/2,y+h+191)],6,hx('#AE7664'))
  for jj in (0,h):l.rr((x-w/2-27,y+jj-13,x+w/2+27,y+jj+17),11,hx('#CC8D62'));l.line([(x-w/2-16,y+jj-7),(x+w/2+16,y+jj-7)],4,hx('#E8AE78'))
  for j in range(27):
   q=x-w/2+8+j*(w-16)/26;l.line([(q,y+17),(q,y+h-10)],2,hx('#F6D3A5'))
  for j in range(8):
   v=y+h-20-j*17;l.line([(x-w/2+9,v),(x+w/2-8,v)],17,hx('#A6689B' if j%3 else '#D7A854'))
 if zone=='yarn':
  for i,col in enumerate(('#A86B9E','#CC9E53','#619477','#CA7B8C')):
   x=592+i*94;l.ell((x,1005,x+117,1133),hx(col));
   for j in range(4): l.arc((x+10,1013+j*10,x+105,1117+j*5),198,365,3,hx('#E1B29D'))
  l.line([(574,1149),(1050,1149)],23,hx('#5A3A4D'))
 if zone=='tea':
  l.rr((705,918,984,1000),12,hx('#F7CD9B')); l.rr((769,821,871,933),13,hx('#A3758C'));l.arc((854,837,912,897),258,100,11,hx('#E1AC8E'))
 cv.paste(l)
