"""stage_ep31 - backgrounds for the rebuilt ep31 «الخَيرُ يَعود» (الحَلَقَة الأَخيرَة).

Zones: yard (the courtyard where Ahmed arrives and where the story ends at night),
village (the lane and the water corner), market (the grocer's market).
Sky birds are retired for good, so no zone draws them.
"""
import random
from scene_engine import BG as _BG, tint

BG=dict(_BG)
BASE={'yard':'courtyard','yard_b':'courtyard','yard_night':'courtyard','night_b':'courtyard',
      'village':'village','village_b':'village'}

S,G,K,Y,V,MM='salim','granny','karim','yusuf','vendor','maryam'

KW={
 'yard':dict(sun_x=820,sun_y=430,stage=2,tree_x=250,tree_h=430),
 'yard_b':dict(sun_x=880,sun_y=460,stage=3,tree_x=880,tree_h=400),
 'yard_night':dict(sun_x=820,sun_y=430,stage=2,tree_x=250,tree_h=430,night=True),
 'night_b':dict(sun_x=880,sun_y=460,stage=3,tree_x=880,tree_h=400,night=True),
 'village':dict(sun_x=320,sun_y=950),
 'village_b':dict(sun_x=350,sun_y=965),
}

# (zone, cast, holder, distance)  ep33: night courtyard -> the bird -> morning with friends
SHOTS=[
 ('yard_night',(S,G,K),None,'wide'),   # title
 ('yard_night',(S,),None,'close'),     # 01 hears a sound
 ('yard_night',(S,),None,'two'),       # 02 hides under the blanket
 ('yard_night',(S,),None,'close'),     # 03 "it must be a monster"
 ('yard_night',(S,),None,'close'),     # 04 calls granny
 ('yard_night',(S,G),None,'two'),      # 05 granny comes with a lamp
 ('yard_night',(G,),None,'close'),     # 06 "give me your hand"
 ('yard_night',(S,G),None,'two'),      # 07 they walk to the yard
 ('yard_night',(S,G),None,'two'),      # 08 they find the small bird
 ('night_b',(S,G),None,'two'),         # 09 the bird flutters and cries
 ('night_b',(G,),None,'close'),        # 10 "the sound was from him"
 ('yard_night',(S,),None,'close'),     # 11 salim laughs at himself
 ('yard_night',(S,),None,'close'),     # 12 "I was afraid of a bird"
 ('yard_night',(G,),None,'close'),     # 13 "fear grows in the dark"
 ('night_b',(S,G),None,'two'),         # 14 the wind moves the branch
 ('night_b',(S,),None,'two'),          # 15 the bird slips from the tree
 ('yard_night',(S,),None,'close'),     # 16 "let us help him"
 ('yard_night',(S,G),None,'two'),      # 17 brings a basket under the branch
 ('night_b',(S,G),None,'two'),         # 18 the bird comes down into the basket
 ('yard_night',(G,),None,'close'),     # 19 "you are brave now"
 ('yard_night',(S,),None,'close'),     # 20 "the fear went when I looked"
 ('yard',(S,K),None,'two'),            # 21 morning: tells his friends
 ('yard',(K,),None,'close'),           # 22 karim is afraid of the dark
 ('yard',(S,K),None,'two'),            # 23 salim's advice
 ('yard',(S,K,Y),None,'two'),          # 24 the children laugh
 ('yard_b',(S,K,Y),None,'wide'),       # 25 they play until evening
 ('yard',(G,),None,'close'),           # 26 granny: courage is looking
 ('yard',(S,),None,'close'),           # 27 salim: courage beats fear
 ('yard',(S,G),None,'two'),            # moral
]

def stage(cv,zone,seed):
 r=random.Random(seed)
 BG[BASE[zone]](cv,**KW[zone])
 if zone in ('yard_night','night_b'):
  tint(cv,'#FFB070',0.22)
  tint(cv,'#26305C',0.18)
