import json,subprocess as S,sys
from pathlib import Path
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
import numpy as np
base=Path('../episodes/ep32/build-motion'); data=json.loads((base/'manifest.json').read_text()); src=sys.argv[1]; cuts=[round(t*24) for t in data['starts']]
def pick(file,ns):
 f='+'.join(f'eq(n\\,{n})' for n in ns)
 a=S.check_output(['ffmpeg','-v','error','-threads','2','-i',str(file),'-frames:v',str(len(ns)),'-vf',f'select={f},scale=144:256','-f','rawvideo','-pix_fmt','rgb24','-fps_mode','passthrough','-threads','1','-']); return dict(zip(ns,np.frombuffer(a,dtype=np.uint8).reshape(-1,256,144,3).astype(np.int16),strict=True))
nf=int(S.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',str(src)]))
all_final=pick(src,[n+j for n in cuts[1:] for j in (-1,0,1) if 0<=n+j<nf])
asks={i:([0,1] if i else [])+([cuts[i+1]-n-1] if i+1<len(cuts) else []) for i,n in enumerate(cuts)}
with ThreadPoolExecutor(max_workers=6) as ex: plates=list(ex.map(lambda i:pick(base/f'clip{i:02d}.mp4',asks[i]),range(len(cuts))))
def check(i):
 results=[]
 for j in (-1,0,1):
  idx=i-1 if j==-1 else i; n=cuts[i]+j; shot=n-cuts[idx]; final=all_final[n]; plate=plates[idx][shot]
  cap=Image.open(base/f'cap{idx:02d}.png').convert('RGBA').resize((144,256),Image.Resampling.BILINEAR); ov=np.asarray(cap).astype(float); mix=plate*(1-ov[:,:,3:]/255)+ov[:,:,:3]*(ov[:,:,3:]/255)
  e=np.abs(final-mix); assert e[:198].mean()<8 and e[204:244,13:131].mean()<13,(i,j,e[:198].mean(),e[204:244,13:131].mean()); results.append(e.mean())
 return results
with ThreadPoolExecutor(max_workers=5) as ex: r=list(ex.map(check,range(1,len(cuts))))
print(f'{len(r)} cuts, {len(r)*3} frames match one unmixed source shot and its matching post-edit caption')
