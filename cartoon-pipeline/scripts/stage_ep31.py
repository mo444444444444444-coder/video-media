"""stage_ep31 - backgrounds for the rebuilt ep31 «الخَيرُ يَعود» (الحَلَقَة الأَخيرَة).

Zones: yard (the courtyard where Ahmed arrives and where the story ends at night),
village (the lane and the water corner), market (the grocer's market).
Sky birds are retired for good, so no zone draws them.
"""
import random
from scene_engine import BG as _BG, tint

BG=dict(_BG)
BASE={'yard':'courtyard','yard_b':'courtyard','yard_night':'courtyard',
      'village':'village','village_b':'village','market':'market','market_b':'market',
      'market_bag':'market','yard_seat':'courtyard'}

S,G,K,Y,V,MM='salim','granny','karim','yusuf','vendor','maryam'

KW={
 'yard':dict(sun_x=820,sun_y=430,stage=2,tree_x=250,tree_h=430),
 'yard_b':dict(sun_x=880,sun_y=460,stage=3,tree_x=880,tree_h=400),
 'yard_night':dict(sun_x=820,sun_y=430,stage=2,tree_x=250,tree_h=430,night=True),
 'village':dict(sun_x=320,sun_y=950),
 'village_b':dict(sun_x=350,sun_y=965),
 'market':dict(sun_x=830,sun_y=435,tone='day',crowd=0,hills=False),
 'market_b':dict(sun_x=860,sun_y=450,tone='day',crowd=0,hills=False),
 'market_bag':dict(sun_x=830,sun_y=435,tone='day',crowd=0,hills=False),
 'yard_seat':dict(sun_x=820,sun_y=430,stage=2,tree_x=250,tree_h=430,night=True),
}

# (zone, cast, holder, distance)
SHOTS=[
 ('yard',(S,G,K),None,'wide'),        # title
 ('yard',(K,S),None,'two'),           # 01
 ('yard',(K,),None,'close'),          # 02
 ('yard',(S,K),None,'two'),           # 03
 ('yard',(K,),None,'close'),          # 04
 ('yard',(S,K),None,'two'),           # 05
 ('village',(K,S),None,'two'),        # 06
 ('village',(S,),None,'close'),       # 07
 ('village',(S,K),None,'two'),        # 08
 ('market_bag',(K,S),None,'two'),     # 09
 ('market',(S,K),None,'two'),         # 10
 ('market_b',(V,S),None,'two'),       # 11
 ('market_b',(V,K),None,'two'),       # 12
 ('market',(K,),None,'close'),        # 13
 ('market',(S,),None,'close'),        # 14
 ('village_b',(S,K),None,'two'),      # 15
 ('village_b',(K,),None,'close'),     # 16
 ('village',(S,K),None,'two'),        # 17
 ('yard_b',(S,K),None,'two'),         # 18
 ('yard_b',(S,),None,'close'),        # 19
 ('yard_b',(K,S),None,'two'),         # 20
 ('yard_b',(S,),None,'close'),        # 21
 ('village',(K,),None,'close'),       # 22
 ('village_b',(K,MM),None,'two'),     # 23
 ('village_b',(MM,K),None,'two'),     # 24
 ('yard_night',(S,G),None,'two'),     # 25
 ('yard_night',(G,S),None,'two'),     # 26
 ('yard_night',(S,G),None,'two'),     # 27
 ('yard',(S,G),None,'two'),           # moral
]

def stage(cv,zone,seed):
 r=random.Random(seed)
 BG[BASE[zone]](cv,**KW[zone])
 if zone in ('yard_night','yard_seat'):
  tint(cv,'#FFB070',0.22)
  tint(cv,'#26305C',0.18)
