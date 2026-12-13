"""stage_ep39 - backgrounds for the rebuilt ep39 «ساعِد نَفسَك».

Zones: room (Salim's home - the kitchen interior doubles as the family room),
kuttab (the lesson room where Yusuf forgets his book).
"""
import random
from scene_engine import BG as _BG, tint

BG=dict(_BG); BG['room']=_BG['kitchen']; BG['room_evening']=_BG['kitchen']

S,G,Y,T='salim','granny','yusuf','teacher'
KW={'room':dict(jar_present=True,jars=3,table_shift=0,doorway=True,floor_y=1250),
    'kuttab':dict(sun_x=800,sun_y=460,books=True,floor_y=1250),
    'room_evening':dict(night=True,jar_present=True,jars=3,table_shift=0,doorway=True,floor_y=1250)}

# (zone, cast, holder, distance)
SHOTS=[('room',(S,G),None,'two'),
 ('room',(S,),None,'close'),('room',(S,G),None,'two'),('room',(G,),None,'close'),
 ('room',(S,),None,'close'),('room',(G,),None,'close'),('room',(S,),None,'close'),
 ('room',(S,G),None,'two'),('room',(G,),None,'close'),('room',(S,G),None,'two'),
 ('room',(G,),None,'close'),('room',(S,),None,'close'),('room',(S,),None,'close'),
 ('room',(S,),None,'close'),('room',(S,),None,'close'),('room',(G,),None,'close'),
 ('room',(S,),None,'close'),('room',(S,),None,'close'),('room',(S,),None,'close'),
 ('room',(S,),None,'close'),('room',(S,G),None,'two'),('kuttab',(Y,S),None,'two'),
 ('kuttab',(S,Y),None,'two'),('kuttab',(S,Y),None,'two'),('kuttab',(T,),None,'close'),
 ('room_evening',(S,G),None,'two'),('room_evening',(G,),None,'close'),('room_evening',(S,),None,'close'),
 ('room',(S,G),None,'two')]

def stage(cv,zone,seed):
 r=random.Random(seed)
 BG[zone](cv,**KW[zone])
 if zone=='room_evening':
  tint(cv,'#FFB070',0.22)
  tint(cv,'#26305C',0.18)
