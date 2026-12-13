import json,re,sys
from pathlib import Path
for ep0 in sys.argv[1:]:
 n=int(ep0); assert n in {41,42,43}; ep=f'ep{n}'; root=Path(f'../episodes/{ep}'); build=root/'build-hardcut'; build.mkdir(exist_ok=True)
 orig=Path(f'animate_{ep}.py').read_text(); now=orig.replace("BUILD=EP/'build'","BUILD=EP/'build-hardcut'").replace(f'animate_{ep}.py',f'hardcut_{ep}.py').replace(f'../episodes/{ep}/build/manifest.json',f'../episodes/{ep}/build-hardcut/manifest.json'); now=re.sub(r' overlay,bbox=captions_overlay\(lines,kind\); overlay=overlay.crop\(bbox\)\n','',now);now=now.replace('frame.alpha_composite(overlay,bbox[:2]);frame=frame.convert','frame=frame.convert'); now=re.sub(r'; d.rounded_rectangle\(\(40,825,48,978\),4,fill=\x27[^\x27]+\x27\);','',now); now=now.replace('40,825,536,978','40,810,536,979').replace('830+j*71','820+j*73').replace("fill='#FFF5DB'","fill='#FFFFFF'"); dest=Path(f'hardcut_{ep}.py'); dest.write_text(now)
 d=json.loads((root/'build/manifest.json').read_text());
 for i,c in enumerate(d['clips']):c['file']=str((build/f'clip{i:02}.mp4').resolve());
 (build/'manifest.json').write_text(json.dumps(d,ensure_ascii=False,indent=1))
 src=Path('assemble_motion44.py').read_text().replace('ep44',ep).replace(f'from animate_{ep}',f'from hardcut_{ep}').replace("B=EP/'build'","B=EP/'build-hardcut'").replace(f'{ep}_hasah_wazill_1080x1920.mp4',f'{ep}_hardcut_1080x1920.mp4').replace("'.m43-output.mp4'","'.hardcut-output.mp4'");Path(f'assemble_hardcut{n}.py').write_text(src)
 for stem in ('qa_cuts','qa_motion'):
  src=Path(stem+'44.py').read_text().replace('ep44',ep).replace(f'episodes/{ep}/build',f'episodes/{ep}/build-hardcut').replace(f'/downloads/{ep}-qa',f'/downloads/{ep}-hardcut-qa');Path(f'{stem}_hardcut{n}.py').write_text(src)
