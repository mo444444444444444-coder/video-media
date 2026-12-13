"""A paper-kite story with an ochre market, an open teal meadow and an orchard."""
import math
from scene_engine import A, Q, PROPS, BG
from paperart import hx, shade
import props as P
import decor_lib as D


def meadow(cv,sun_x=860,sun_y=535,seed=11):
    cv.fill_grad([(0,hx('#6A999F')),(.42,hx('#A6C7BB')),(.66,hx('#F2E2AA')),(1,hx('#A8B283'))])
    P.sun(cv,sun_x,sun_y,78,hx('#F3C981'),glow=.5)
    P.birds(cv,[(300,280),(380,240),(460,296)],.8)
    P.hills(cv,(-30,950,1110,1135),hx('#93B5A9'),amp=34,seed=seed)
    P.hills(cv,(-30,1060,1110,1210),hx('#7CA38D'),amp=27,seed=seed+2)
    P.ground(cv,1160,hx('#9FB78A'),amp=16,seed=seed)
    P.ground(cv,1495,hx('#7EAA78'),amp=24,seed=seed+1)
    for x,y,h in [(45,1600,125),(984,1665,175),(130,1810,190),(902,1830,215)]:
        P.reeds(cv,x,y,h,hx('#628F6C'),seed=seed+x)

BG['meadow40']=meadow


def paper_kite(cv,x,y,s=1.0,angle=0,tail=False,red=False):
    body=hx('#C7494B' if red else '#307CAF')
    bright=hx('#F2D7AF' if red else '#76C9D1')
    a=math.radians(angle)
    def t(u,v):
        return (x+s*(u*math.cos(a)-v*math.sin(a)),y+s*(u*math.sin(a)+v*math.cos(a)))
    lay=cv.layer((x-310*s,y-290*s,x+310*s,y+360*s))
    if tail:
        points=[t(0,76),t(-19,102),t(-35,127),t(-21,151),t(9,175),t(21,200),t(-4,222),t(-26,240)]
        lay.line(points,14*s,hx('#CE5E4B'))
        for u,v in [(-35,127),(9,175),(-26,240)]:
            lay.poly([t(u,v),t(u-16,v-10),t(u-14,v+11),t(u,v),t(u+14,v-10),t(u+16,v+11)],hx('#E1A254'))
    lay.poly([t(0,-74),t(66,0),t(0,76),t(-66,0)],shade(body,.7))
    lay.poly([t(0,-65),t(58,0),t(0,68),t(-58,0)],body)
    lay.poly([t(0,-65),t(58,0),t(0,68)],bright)
    lay.line([t(0,-65),t(0,68)],3*s,shade(body,.71))
    lay.line([t(-58,0),t(58,0)],3*s,shade(body,.71))
    cv.paste(lay,shadow=dict(dx=3,dy=7,blur=8,alpha=24))


def ribbon(cv,x,y,s=1):
    lay=cv.layer((x-25,y-95*s,x+300*s,y+90*s))
    pts=[(x,y),(x+57*s,y-30*s),(x+125*s,y-40*s),(x+186*s,y-27*s),(x+249*s,y-42*s)]
    lay.line(pts,19*s,hx('#CF5949'))
    lay.line([(u,v-5*s) for u,v in pts],3*s,hx('#F6A27D'))
    cv.paste(lay)

PROPS.update(kite40=paper_kite,ribbon40=ribbon)
M=lambda seed:('market',dict(tone='sunset',sun_x=280,sun_y=585,seed=seed,crowd=0))
F=lambda seed:('meadow40',dict(sun_x=860,sun_y=535,seed=seed))
O=lambda seed:('forest',dict(sun_x=315,sun_y=440,pool=False,seed=seed))
K=lambda x,y,s=1,angle=0,tail=False,red=False:Q('kite40',x=x,y=y,s=s,angle=angle,tail=tail,red=red)
S=lambda x,y,x1,y1:Q('string_line',x0=x,y0=y,x1=x1,y1=y1)
B=lambda x=800:Q('basket',x=x,y_base=1690,w=260,h=125,bread=hx('#D18267'))
R=lambda x=705,y=1235,s=.85:Q('ribbon40',x=x,y=y,s=s)
Z=lambda x,h=1450,s=1.95,e='calm',a=110,b=90:A('salim',x,h,s,e,a,b)
Y=lambda x,h=1440,s=1.95,e='happy',a=92,b=100:A('maryam',x,h,s,e,a,b,flip=True)
G=lambda x,h=1470,s=2.1,e='happy':A('granny',x,h,s,e,73,98,flip=True)
H=lambda x:A('hagg',x,1500,1.95,'happy',70,105,flip=True)


def shot(bg,cast,props,seed,close=False):
    kind=bg[0]
    if kind=='market':
        glow=(280,575); fg=[Q('tufts',n=4,colour='#584338',alpha=195,seed=seed)]; fog='#F8CF97'; ridge='#A76D69'
    elif kind=='forest':
        glow=(315,460); fg=[Q('tufts',n=7,colour='#143C32',alpha=215,seed=seed)]; fog='#BFDDBB'; ridge='#527C70'
    else:
        glow=(860,535); fg=[Q('tufts',n=7,colour='#254838',alpha=218,seed=seed)]; fog='#E5EBC0'; ridge='#89AD9A'
    x,y=glow
    return dict(bg=bg,cast=cast,props=props,depth=[] if close else [Q('ridge',y=1110,colour=ridge,alpha=56,seed=seed,amp=36)],
                fog=[Q('haze',y=1180,colour=fog,alpha=30)],fg=fg,
                atmos=[Q('sun_haze',x=x,y=y,r=390,alpha=35),Q('motes',n=13,alpha=56,seed=seed)],grain=.52,vig=.17)


PLAN=dict(ep='ep40',tint=('#C6EFE8',.12),grain=.62,vig=.18,
 plates={
 'title':shot(F(10),[Y(720,1670,1.65),Z(380,1650,1.68,'happy')],[S(473,1450,974,1015),K(972,952,1.24,-21,True)],10),
 's01':shot(M(11),[Y(363,1540,2.18)],[K(788,1150,1.72,-10,True,True)],11),
 's02':shot(M(11),[Y(692,1560,1.88),Z(346,1580,1.85)],[K(857,1060,1.42,-15,True,True)],12),
 's03':shot(M(11),[H(737),Y(347,1490,1.95)],[Q('cloth_roll',x=561,y_base=1390,w=220,h=85,colour=hx('#78BED2'))],13),
 's04':shot(M(11),[Y(670,1490,1.96),Z(350,1530,1.75,'happy')],[K(510,1225,1.12,37),S(525,1285,670,1470)],14),
 's05':shot(M(11),[Z(332,1600,2.18,'grin')],[K(745,1250,1.45,-21)],15),
 's06':shot(F(16),[Z(334,1470,1.72,'happy'),Y(665,1430,1.64)],[K(776,1235,1.1,-22)],16),
 's07':shot(F(16),[Z(239,1580,1.82),Y(696,1575,1.99)],[S(355,1375,722,1175),K(735,1100,1.12,-8)],17),
 's08':shot(F(16),[Z(276,1520,1.78,'happy')],[S(392,1310,740,965),K(752,896,1.28,11)],18),
 's09':shot(F(16),[Y(695,1560,1.97,'shock')],[K(384,1570,1.38,81),S(424,1572,580,1615)],19),
 's10':shot(F(16),[Z(351,1510,2.09,'grin',88,124)],[S(482,1315,738,1120),K(790,1085,1.15,51)],20),
 's11':shot(F(16),[Z(690,1540,1.90,'shock')],[K(337,1565,1.49,-118),S(395,1530,540,1580)],21),
 's12':shot(F(16),[Y(346,1510,2.16,'worried'),Z(707,1600,1.68,'sorry')],[K(538,1630,1.14,84)],22),
 's13':shot(O(23),[Z(338,1470,1.8,'calm'),Y(652,1490,1.82,'calm')],[K(767,1390,1,-34),Q('fence',x0=790,x1=1040,y_base=1440,h=200)],23),
 's14':shot(O(23),[Y(305,1580,2.12,'shock')],[Q('fence',x0=580,x1=1050,y_base=1500,h=325),R(620,1195,1.3)],24,True),
 's15':shot(O(23),[Y(350,1540,2.12,'happy')],[Q('fence',x0=630,x1=1030,y_base=1510,h=265),R(654,1255),K(744,1490,1.09,-68)],25),
 's16':shot(O(23),[Y(345,1570,1.7,'worried'),G(710,1560,2.1)],[K(496,1480,1.44,52)],26),
 's17':shot(O(23),[Y(780,1575,1.93,'shock'),Z(280,1570,1.84,'shock')],[K(530,1450,2,33)],27,True),
 's18':shot(O(23),[G(655,1530,2.23)],[R(403,1260,1.16),K(306,1395,1.31,13)],28),
 's19':shot(O(23),[Y(398,1550,2.14)],[B(691),R(677,1560,.82)],29,True),
 's20':shot(O(23),[Y(330,1515,1.96),Z(767,1570,1.79,'happy')],[K(534,1385,1.65,28,True)],30),
 's21':shot(F(31),[Y(725,1490,1.76),Z(365,1480,1.84,'calm')],[K(778,1230,1.15,-16,True)],31),
 's22':shot(F(31),[Y(652,1640,2.07),Z(286,1560,1.81,'happy')],[S(390,1353,690,1089),K(693,1025,1.12,8,True)],32),
 's23':shot(F(31),[Z(333,1620,1.88,'grin'),Y(628,1625,1.85)],[S(447,1370,793,810),K(801,738,1.25,14,True)],33),
 's24':shot(F(31),[],[S(210,1600,648,1020),K(677,828,2.32,18,True)],34,True),
 's25':shot(F(31),[Z(326,1560,2.22,'grin')],[S(468,1360,790,890),K(810,820,1.15,17,True)],35),
 's26':shot(F(31),[Y(735,1530,2.21,'grin'),Z(342,1570,1.62,'happy')],[S(444,1390,283,868),K(276,792,1.18,-10,True)],36),
 's27':shot(F(31),[Z(338,1460,1.38,'happy'),Y(574,1480,1.42,'grin')],[S(425,1292,760,736),K(778,640,1.52,10,True)],37),
 },moral=dict(palette=['#E6F4EA','#CBE2DB','#9EBBB9'],props=[K(540,1520,1.12,12,True)]))
