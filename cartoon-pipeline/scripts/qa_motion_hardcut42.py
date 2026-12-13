import json,subprocess as S,sys
from pathlib import Path
from PIL import Image,ImageDraw
from io import BytesIO
from concurrent.futures import ThreadPoolExecutor
import numpy as np
B=Path('/downloads/ep42-hardcut-qa'); B.mkdir(exist_ok=True)
m=json.loads(Path('../episodes/ep42/build-hardcut/timing.json').read_text());src=sys.argv[1]

def frame(t):
 data=S.check_output(['ffmpeg','-v','error','-threads','1','-ss',str(t),'-i',src,'-frames:v','1','-vf','scale=360:640','-threads','1','-f','image2pipe','-vcodec','png','-']); return Image.open(BytesIO(data)).convert('RGB')
def check(item):
 i,s=item; pairs=[frame(s['start']+x) for x in (1.05,s['sec']/2,s['sec']-.9)]; arr=[np.asarray(x).astype('float') for x in pairs]; mo=[np.abs(arr[k][:495]-arr[k+1][:495]).mean() for k in (0,1)]; assert min(mo)>1.1,(i,mo)
 if s['kind']=='scene':
  for a in arr:
   crop=a[508:607,39:322]; white=(crop[:,:,0]>224)&(crop[:,:,1]>219)&(crop[:,:,2]>206); y,x=np.where(white); assert len(y)>140 and y.min()>1 and y.max()<97 and x.min()>7 and x.max()<275,(i,len(y),y.min(),y.max(),x.min(),x.max()); assert white[:48].sum()>65 and white[48:].sum()>65,(i,'caption must have two lines')
 return i,pairs,mo
with ThreadPoolExecutor(max_workers=4) as pool: res=list(pool.map(check,enumerate(m['scenes'])))
for part in range(5):
 g=res[part*6:part*6+6]; sh=Image.new('RGB',(1080,1320),'#1b262e');d=ImageDraw.Draw(sh)
 for j,(i,ims,mo) in enumerate(g):
  x=j%3*360;y=j//3*660;sh.paste(ims[1],(x,y));d.text((x+8,y+642),f'{i:02d} | {min(mo):.1f}',fill='white')
 sh.save(B/f'sheet-{part}.jpg',quality=94)
for i in (7,16,23,27):
 _,ims,_=res[i]; sh=Image.new('RGB',(1080,640));
 for j,x in enumerate(ims):sh.paste(x,(j*360,0))
 sh.save(B/f'motion-{i:02}.jpg',quality=94)
print('29 clips, three mobile-sized frames each; all 27 captions inside card with two detected lines; minimum consecutive sample change',min(min(mo) for _,_,mo in res))
