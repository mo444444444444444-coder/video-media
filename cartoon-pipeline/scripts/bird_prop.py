from PIL import Image, ImageDraw
BODY='#B07A4E'; BODY_D='#96603B'; WING='#8B5638'; BELLY='#E0C09A'; BEAK='#E8A93F'; EYE='#2E2320'; LEG='#8A6A46'

def bird(d,x,y,s,pose='perch'):
    """x,y = feet point. s=1 -> body ~28px wide."""
    if pose=='perch':
        d.ellipse((x-15*s,y-34*s,x+13*s,y-6*s),fill=BODY)                      # body
        d.ellipse((x-4*s,y-28*s,x+13*s,y-8*s),fill=BELLY)                      # breast
        d.ellipse((x-15*s,y-30*s,x-1*s,y-12*s),fill=WING)                      # folded wing
        d.line((x-11*s,y-20*s,x-2*s,y-24*s),fill=BODY_D,width=max(1,round(2*s)))
        d.polygon([(x-13*s,y-22*s),(x-32*s,y-12*s),(x-30*s,y-28*s)],fill=WING) # tail
        d.ellipse((x+6*s,y-44*s,x+26*s,y-24*s),fill=BODY)                      # head
        d.ellipse((x+8*s,y-42*s,x+24*s,y-26*s),fill=BODY)
        d.polygon([(x+24*s,y-37*s),(x+37*s,y-33*s),(x+24*s,y-29*s)],fill=BEAK)
        d.ellipse((x+16*s,y-39*s,x+22*s,y-33*s),fill=EYE)
        for lx in (x-3*s,x+5*s):
            d.line((lx,y-6*s,lx,y+3*s),fill=LEG,width=max(1,round(2*s)))
            d.line((lx-4*s,y+3*s,lx+4*s,y+3*s),fill=LEG,width=max(1,round(2*s)))
    elif pose=='fly':
        # same body and tail as the perch, one wing open: the cream belly stays visible
        d.ellipse((x-15*s,y-30*s,x+13*s,y-2*s),fill=BODY)
        d.ellipse((x-4*s,y-24*s,x+13*s,y-4*s),fill=BELLY)
        d.polygon([(x-13*s,y-24*s),(x-25*s,y-16*s),(x-24*s,y-27*s)],fill=WING)
        d.polygon([(x-4*s,y-18*s),(x-18*s,y+14*s),(x-26*s,y+4*s),(x-12*s,y-14*s)],fill=BODY_D)
        d.ellipse((x-28*s,y,x-20*s,y+10*s),fill=BODY_D)
        d.polygon([(x-2*s,y-20*s),(x+4*s,y-46*s),(x-8*s,y-46*s),(x-14*s,y-24*s)],fill=WING)
        d.ellipse((x-9*s,y-52*s,x+5*s,y-40*s),fill=WING)
        d.ellipse((x+6*s,y-40*s,x+26*s,y-20*s),fill=BODY)
        d.polygon([(x+24*s,y-33*s),(x+37*s,y-29*s),(x+24*s,y-25*s)],fill=BEAK)
        d.ellipse((x+16*s,y-35*s,x+22*s,y-29*s),fill=EYE)
    else:  # basket - same body and tail, legs hidden, head/eye/beak above the rim
        d.ellipse((x-15*s,y-30*s,x+13*s,y-2*s),fill=BODY)
        d.ellipse((x-4*s,y-24*s,x+13*s,y-4*s),fill=BELLY)
        d.ellipse((x-15*s,y-26*s,x-1*s,y-8*s),fill=WING)
        d.polygon([(x-13*s,y-22*s),(x-32*s,y-12*s),(x-30*s,y-28*s)],fill=WING)
        d.ellipse((x+6*s,y-40*s,x+26*s,y-20*s),fill=BODY)
        d.polygon([(x+24*s,y-33*s),(x+37*s,y-29*s),(x+24*s,y-25*s)],fill=BEAK)
        d.ellipse((x+16*s,y-35*s,x+22*s,y-29*s),fill=EYE)

def basket(d,x,y,w=300,h=100,front=True):
    d.rounded_rectangle((x-w/2,y-h,x+w/2,y),16,fill='#BA7F5E',outline='#7B4C45',width=4)
    for q in range(-3,4):
        d.line((x+q*w/9,y-h+10,x+q*w/11,y-8),fill='#D79C70',width=3)
    for q in (12,32,52):
        d.line((x-w/2+14,y-h+q,x+w/2-14,y-h+q),fill='#9F664F',width=2)

def sheet(path):
    W,H=1080,1350
    im=Image.new('RGB',(W,H),'#332A47'); d=ImageDraw.Draw(im)
    d.text((40,30),'ep33 - the bird: one shape, three poses',fill='#F1E2C0')
    d.line((60,430,520,360),fill='#6B4A34',width=18)
    d.line((300,400,250,330),fill='#6B4A34',width=9)
    for bx,by in ((180,392),(430,372)):
        d.ellipse((bx-34,by-16,bx+34,by+16),fill='#5E7C4A')
    bird(d,300,352,2.0,'perch')
    d.text((60,470),'1. perched on the branch',fill='#F1E2C0')
    bird(d,760,560,2.0,'fly')
    d.text((640,600),'2. flying (after it slips away)',fill='#F1E2C0')
    basket(d,830,1000)
    bird(d,830,1000,1.5,'basket')
    d.text((640,1030),'3. sitting in the basket',fill='#F1E2C0')
    d.rectangle((150,1120,230,1290),fill='#486D8D'); d.ellipse((160,1060,220,1130),fill='#E8C8A0')
    bird(d,330,1280,2.0,'perch')
    d.text((60,1300),'scale: bird vs. an adult figure',fill='#F1E2C0')
    im.save(path,quality=94)

if __name__=='__main__':
    sheet('/downloads/ep33-bird-design.jpg'); print('ok')
