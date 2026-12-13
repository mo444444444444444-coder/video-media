import asyncio,json
from pathlib import Path
from tts_episode import synth,duration
P=Path('../episodes/ep39'); D=json.loads((P/'spec.json').read_text())
speakers={2:'salim',4:'salim',6:'salim',8:'granny',9:'salim',10:'granny',14:'salim',15:'granny',20:'granny',22:'salim',24:'teacher',26:'granny',27:'salim'}
V={'teacher':('ar-EG-ShakirNeural','-10%','-14Hz'),'salim':('ar-EG-ShakirNeural','+7%','+30Hz'),'granny':('ar-EG-SalmaNeural','-13%','-18Hz'),'yusuf':('ar-EG-ShakirNeural','+3%','+17Hz'),'narrator':('ar-EG-SalmaNeural','+0%','+0Hz')}
async def main():
 sem=asyncio.Semaphore(5)
 async def clip(sc):
  i=sc['n']; f=P/f'audio/ep39_s{i:02}.mp3'; who=speakers.get(i,'narrator'); text=sc['narration'].split(': ',1)[-1] if who!='narrator' else sc['narration']
  async with sem:
   for k in range(3):
    try:
     if not f.exists() or duration(f)<1: await synth(text,*V[who],f)
     assert 1<duration(f)<8.5; break
    except Exception:
     if k==2: raise
     await asyncio.sleep(1+k)
  print(i,who,flush=True)
 await asyncio.gather(*(clip(x) for x in D['scenes']))
if __name__=='__main__':asyncio.run(main())
