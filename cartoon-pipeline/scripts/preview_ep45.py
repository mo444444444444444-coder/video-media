import subprocess as s,io
from PIL import Image
from animate_ep45 import captions_overlay,CAPTIONS
for i,t in [(6,2.2),(12,3),(24,3)]:
 f=f'../episodes/ep45/build/clip{i:02}.mp4'; b=s.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-frames:v','1','-vf','scale=576:1024','-c:v','png','-threads','1','-f','image2pipe','-']); img=Image.open(io.BytesIO(b)).convert('RGBA'); o,_=captions_overlay(CAPTIONS[f'{i:02}'],'scene');img.alpha_composite(o);img.convert('RGB').save(f'/downloads/ep45-qa/ep45-preview-{i}.jpg',quality=95)
