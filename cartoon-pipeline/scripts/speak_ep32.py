import asyncio,json
from pathlib import Path
from tts_episode import synth,duration
P=Path('../episodes/ep32'); D=json.loads((P/'spec.json').read_text())
speakers={2:'teacher',6:'salim',7:'yusuf',8:'teacher',10:'salim',12:'teacher',14:'karim',15:'maryam',16:'teacher',19:'yusuf',20:'salim',23:'teacher',27:'salim'}
V={'teacher':('ar-EG-ShakirNeural','-10%','-14Hz'),'salim':('ar-EG-ShakirNeural','+6%','+28Hz'),'yusuf':('ar-EG-ShakirNeural','+3%','+17Hz'),'karim':('ar-EG-ShakirNeural','+1%','+9Hz'),'maryam':('ar-EG-SalmaNeural','+4%','+18Hz'),'narrator':('ar-EG-SalmaNeural','+0%','+0Hz')}
async def main():
 sem=asyncio.Semaphore(5)
 async def clip(sc):
  i=sc['n']; f=P/f'audio/ep32_s{i:02}.mp3'; who=speakers.get(i,'narrator'); text=sc['narration'].split(': ',1)[-1] if who!='narrator' else sc['narration']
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
