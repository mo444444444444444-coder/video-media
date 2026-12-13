import asyncio, sys
from pathlib import Path
from tts_episode import synth

out=Path('/downloads/cartoon-motion-tests'); out.mkdir(exist_ok=True)
LINES=[('يا سَليمُ! لِنَصنَعْ طائِرَةً وَرَقِيَّةً.', 'ar-EG-SalmaNeural','+4%','+18Hz'), ('هَلْ لِطائِرَتِكُما ذَيلٌ طَويلٌ؟', 'ar-EG-SalmaNeural','-8%','-20Hz'), ('ها هِيَ تَطيرُ! الذَّيلُ يُساعِدُها عَلى الثَّباتِ.', 'ar-EG-ShakirNeural','+3%','+17Hz')]
async def main():
 await asyncio.gather(*(synth(line, v, r, p, out/f'voice-{i}.mp3') for i,(line,v,r,p) in enumerate(LINES,1) if not (out/f'voice-{i}.mp3').exists()))
if __name__=='__main__': asyncio.run(main())
