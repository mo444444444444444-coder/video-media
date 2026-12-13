"""stage_ep32 - backgrounds for the rebuilt ep32 «السُّؤالُ نِصفُ العِلم».

Zones: kuttab (the lesson room), yard (courtyard break), lane (village outside).
Each shot keeps the action's direction: the teacher and the board on the right,
the children's mat on the left.
"""
import random
from scene_engine import BG

T,Y,S,K,M='teacher','yusuf','salim','karim','maryam'
KW={'kuttab':dict(sun_x=800,sun_y=460,books=True,floor_y=1250),
    'courtyard':dict(sun_x=820,sun_y=430,stage=2,tree_x=250,tree_h=430),
    'village':dict(sun_x=320,sun_y=950)}

# (zone, cast, holder, distance)
SHOTS=[('kuttab',(T,S),None,'two'),
 ('kuttab',(T,),None,'close'),('kuttab',(T,S),None,'two'),('kuttab',(S,),None,'close'),
 ('kuttab',(S,),None,'close'),('kuttab',(S,),None,'close'),('kuttab',(Y,),None,'close'),
 ('kuttab',(Y,),None,'close'),('kuttab',(T,),None,'close'),('kuttab',(S,T),None,'two'),
 ('kuttab',(S,T),None,'two'),('kuttab',(K,Y),None,'two'),('kuttab',(T,S),None,'two'),
 ('kuttab',(T,S,Y),None,'wide'),('kuttab',(K,),None,'close'),('kuttab',(M,),None,'close'),
 ('kuttab',(T,S),None,'two'),('kuttab',(T,S,Y),None,'wide'),('courtyard',(Y,S),None,'two'),
 ('courtyard',(Y,),None,'close'),('courtyard',(S,M),None,'two'),('courtyard',(S,M,Y),None,'wide'),
 ('kuttab',(T,),None,'close'),('kuttab',(T,S),None,'two'),('kuttab',(S,M,Y),None,'wide'),
 ('kuttab',(T,S),None,'two'),('kuttab',(K,Y),None,'two'),('kuttab',(T,S),None,'two'),
 ('kuttab',(S,M,Y),None,'wide')]

def stage(cv,zone,seed):
 r=random.Random(seed)
 BG[zone](cv,**KW[zone])
