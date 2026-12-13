"""stage_ep20 - backgrounds for the rebuilt ep20 «النَّظافَةُ عادَة».

Zones: village (the lane, the mulberry tree, the grocer's corner),
courtyard (where the palm baskets are woven).
"""
import random
from scene_engine import BG

S,G,K,Y,V='salim','granny','karim','yusuf','vendor'
KW={'lane':dict(sun_x=980,sun_y=380,stage=2,tree_x=250,tree_h=430),
    'yard':dict(sun_x=150,sun_y=380,stage=1,tree_x=880,tree_h=400)}
# close and two-shots zoom the sky until the distant birds read as chevrons, so they only
# fly in the wide shots
KW['lane_nb']=dict(KW['lane'],birds=False)
KW['yard_nb']=dict(KW['yard'],birds=False)

# (zone, cast, holder, distance)
SHOTS=[ ('lane_nb',(S,G),None,'two'),
 ('lane_nb',(S,),None,'close'),
 ('lane_nb',(S,),None,'close'),
 ('lane_nb',(G,),None,'close'),
 ('lane_nb',(S,),None,'close'),
 ('lane_nb',(V,),None,'close'),
 ('lane_nb',(V,S),None,'two'),
 ('lane_nb',(V,),None,'close'),
 ('lane_nb',(S,),None,'close'),
 ('lane_nb',(K,),None,'close'),
 ('lane_nb',(K,),None,'close'),
 ('lane_nb',(S,G),None,'two'),
 ('lane_nb',(G,),None,'close'),
 ('lane_nb',(S,),None,'close'),
 ('lane',(S,K,Y),None,'wide'),
 ('lane_nb',(Y,),None,'close'),
 ('lane_nb',(S,),None,'close'),
 ('yard',(S,K,Y),None,'wide'),
 ('yard_nb',(S,G),None,'two'),
 ('lane_nb',(S,K),None,'two'),
 ('lane_nb',(K,),None,'close'),
 ('lane',(S,K,Y),None,'wide'),
 ('lane_nb',(S,Y),None,'two'),
 ('lane',(S,K,Y),None,'wide'),
 ('lane',(S,K,Y),None,'wide'),
 ('lane_nb',(V,S),None,'two'),
 ('lane_nb',(G,),None,'close'),
 ('lane_nb',(S,),None,'close'),
 ('lane_nb',(S,G),None,'two')]

def stage(cv,zone,seed):
 r=random.Random(seed)
 BG['courtyard'](cv,**KW[zone])
