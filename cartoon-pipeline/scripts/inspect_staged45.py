import io,subprocess as s
from pathlib import Path
from collections import Counter
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
from animate_ep45 import BUILD
m=sorted(BUILD.glob('.m45-*.ok')); stats=Counter(p.read_text() for p in m); assert list(stats.values())==[29],stats
out=Path('/downloads/ep45-qa')
def take(i):
 b=s.check_output(['ffmpeg','-v','error','-ss','2.2','-i',str(BUILD/f'clip{i:02}.mp4'),'-frames:v','1','-vf','scale=432:768','-c:v','png','-threads','1','-f','image2pipe','-']);return Image.open(io.BytesIO(b)).convert('RGB')
with ThreadPoolExecutor(max_workers=4) as x: frames=list(x.map(take,range(29)))
for j in range(5):
 sh=Image.new('RGB',(1296,1520),'#423348');d=ImageDraw.Draw(sh)
 for k,f in enumerate(frames[j*6:j*6+6]):
  x=k%3*432;y=k//3*760;sh.paste(f.crop((0,20,432,730)),(x,y+25));d.text((x+15,y+7),f'Scene {j*6+k:02d}',fill='white')
 sh.save(out/f'pre-export-{j}.jpg',quality=94)
