#!/usr/bin/env python3
import asyncio,json,re
from pathlib import Path
from tts_episode import synth,duration
p=Path('../episodes/ep40/spec.json'); d=json.loads(p.read_text()); root=p.parent
DIALOGUE={2:('maryam','ما رَأيُكَ يا سَليمُ؟ لِنَصنَعْ طائِرَةً وَرَقِيَّةً.'),5:('salim','سَتَرتَفِعُ طائِرَتُنا فَوقَ الشَّجَرَةِ!'),12:('maryam','لَيسَتِ السُّرعَةُ هِيَ المُشكِلَةَ.'),15:('maryam','الشَّريطُ لا يَدورُ مِثلَ طائِرَتِنا.'),16:('granny','هَلْ لِطائِرَتِكُما ذَيلٌ؟'),18:('granny','قَدْ يُساعِدُها الذَّيلُ عَلى الثَّباتِ.'),22:('maryam','اِلآنَ يا سَليمُ!'),25:('salim','لَمْ نَحتَجْ إِلى طائِرَةٍ جَديدَةٍ!'),26:('maryam','غَيَّرْنا شَيئًا واحِدًا فَنَجَحْنا.')}
V={'maryam':('ar-EG-SalmaNeural','+4%','+18Hz'),'salim':('ar-EG-ShakirNeural','+3%','+17Hz'),'granny':('ar-EG-SalmaNeural','-8%','-20Hz'),'narrator':('ar-EG-SalmaNeural','+0%','+0Hz')}
async def main():
 sem=asyncio.Semaphore(4)
 async def one(sc):
  n=sc['n']; speaker,text=DIALOGUE.get(n,('narrator',sc['narration'])); file=f'audio/ep40_s{n:02d}.mp3'; dest=root/file
  async with sem:
   if not dest.exists() or duration(dest)<.2: await synth(text,*V[speaker],dest)
   assert duration(dest)>.2
  print(n,speaker,duration(dest),flush=True)
  return file
 files=await asyncio.gather(*(one(sc) for sc in d['scenes']))
 d['audio']['scene_files']=files
 p.write_text(json.dumps(d,ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__': asyncio.run(main())
