import asyncio,json
from pathlib import Path
from tts_episode import synth,duration
P=Path('../episodes/ep33'); D=json.loads((P/'spec.json').read_text())
# who speaks each scene's line (narrator otherwise)
speakers={3:'salim',4:'salim',6:'granny',10:'granny',11:'salim',12:'salim',13:'granny',16:'salim',19:'granny',20:'salim',22:'karim',23:'salim',26:'granny',27:'salim'}
V={'vendor':('ar-EG-ShakirNeural','-6%','-10Hz'),
   'karim':('ar-EG-ShakirNeural','+1%','+9Hz'),
   'yusuf':('ar-EG-ShakirNeural','+3%','+17Hz'),
   'salim':('ar-EG-ShakirNeural','+7%','+30Hz'),
   'ahmed':('ar-EG-ShakirNeural','+5%','+24Hz'),
   'umm':('ar-EG-SalmaNeural','-2%','-2Hz'),
   'granny':('ar-EG-SalmaNeural','-13%','-18Hz'),
   'narrator':('ar-EG-SalmaNeural','+0%','+0Hz')}
async def main():
 sem=asyncio.Semaphore(5)
 async def clip(sc):
  i=sc['n']; f=P/f'audio/ep33_s{i:02}.mp3'; who=speakers.get(i,'narrator')
  text=sc['narration'].split(': ',1)[-1] if who!='narrator' else sc['narration']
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
