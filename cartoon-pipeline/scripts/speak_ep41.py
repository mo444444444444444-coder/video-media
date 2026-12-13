import asyncio,json
from pathlib import Path
from tts_episode import synth,duration
P=Path('../episodes/ep41'); D=json.loads((P/'spec.json').read_text()); speakers={3:'granny',7:'salim',10:'granny',15:'maryam',22:'salim',24:'yusuf'}; V={'maryam':('ar-EG-SalmaNeural','+4%','+18Hz'),'salim':('ar-EG-ShakirNeural','+3%','+17Hz'),'yusuf':('ar-EG-ShakirNeural','+0%','+6Hz'),'granny':('ar-EG-SalmaNeural','-8%','-20Hz'),'narrator':('ar-EG-SalmaNeural','+0%','+0Hz')}
async def main():
 sem=asyncio.Semaphore(5)
 async def clip(sc):
  i=sc['n']; f=P/f'audio/ep41_s{i:02}.mp3'; who=speakers.get(i,'narrator'); text=sc['narration'].split(': ',1)[-1] if who!='narrator' else sc['narration'];
  async with sem:
   for k in range(3):
    try:
     if not f.exists() or duration(f)<1: await synth(text,*V[who],f)
     assert 1<duration(f)<8.5; break
    except Exception:
     if k==2:raise
     await asyncio.sleep(1+k)
  print(i,who,flush=True)
 await asyncio.gather(*(clip(x) for x in D['scenes']))
if __name__=='__main__':asyncio.run(main())
