import copy,json
from pathlib import Path
P=Path('../episodes/ep45'); ref=Path('../episodes/ep44');
for s in ('audio','out','build'): (P/s).mkdir(parents=True,exist_ok=True)
D=json.loads((ref/'spec.json').read_text()); D['episode'].update(id='ep45',slug='khayt_ala_alnawl',title='خَيْطٌ عَلَى النَّوْلِ',subtitle='حِكَايَةٌ عَنِ التَّمَهُّلِ',moral='بِالتَّمَهُّلِ يُتْقَنُ الْعَمَلُ');D['look']='plum_and_saffron_weaving_room'
C={'00':['خَيْطٌ عَلَى النَّوْلِ','حِكَايَاتُ الْقَرْيَةِ','حِكَايَةٌ عَنِ التَّمَهُّلِ'],'28':['عِبْرَةُ الْحِكَايَةِ','بِالتَّمَهُّلِ','يُتْقَنُ الْعَمَلُ'],'badge':['الْكَرْتُونُ زَمَانْ']}
text=Path('../stories/ep45-ar.txt').read_text().splitlines(); assert len(text)==27
# Copyedit: distinguish the cross thread from the warp; avoid ambiguous case and dialogue tags in captions.
text[5]='مَرَّرَتِ الْخَيْطَ|بَيْنَ خُيُوطِ النَّوْلِ'; text[17]='وَضَعَهُ قُرْبَ|يَدِ مَرْيَمَ';text[26]='تَمَهَّلْتُ|فَاسْتَقَامَ الطَّرَفُ'
VO={1:'جَلَسَتِ الْجَدَّةُ أَمَامَ نَوْلِهَا الْخَشَبِيِّ.',3:'يَا جَدَّتِي، هَلْ أُجَرِّبُ النَّسْجَ مَعَكِ؟',4:'نَعَمْ، تَعَالَيْ وَاجْلِسِي هُنَا بِجَانِبِي.',8:'عِنْدَمَا شَدَّتِ الْخَيْطَ، انْحَنَى طَرَفُ الْقُمَاشِ.',10:'لِمَاذَا انْحَنَى هَذَا الطَّرَفُ يَا جَدَّتِي؟',11:'خَفِّفِي الشَّدَّ، وَاتْرُكِي لِلْخَيْطِ قَلِيلًا مِنَ الْمَجَالِ.',12:'مَرَّرَتِ الْجَدَّةُ الْمَكُّوكَ بِهُدُوءٍ لِتُرِيَ مَرْيَمَ.',16:'كَانَ فِي السَّلَّةِ خُيُوطٌ بِأَلْوَانٍ كَثِيرَةٍ.',27:'عِنْدَمَا تَمَهَّلْتُ، اسْتَقَامَ الطَّرَفُ!'}
for i,(sc,cap) in enumerate(zip(D['scenes'],text,strict=True),1):
 l=cap.split('|'); C[f'{i:02}']=l; sc.update(caption='\\N'.join(l),narration=VO.get(i,' '.join(l)),transition='cut',sec=9)
D['audio']['scene_files']=[f'audio/ep45_s{i:02}.mp3' for i in range(1,28)]
for filename,data in [('spec.json',D),('captions.json',C)]: (P/filename).write_text(json.dumps(data,ensure_ascii=False,indent=2))
# Preserve the approved episode cadence while replacing all scene identities and transitions.
M=json.loads((ref/'build/manifest.json').read_text())
for i,cl in enumerate(M['clips']):
 cl['file']=str((P/f'build/clip{i:02}.mp4').resolve());
 if 1<=i<=27: cl.update(sc=D['scenes'][i-1],transition='cut')
(P/'build/manifest.json').write_text(json.dumps(M,ensure_ascii=False,indent=2));
s=Path('speak_ep44.py').read_text().replace('ep44','ep45').replace("{6:'maryam',12:'karim',15:'maryam',23:'karim',27:'karim'}", "{3:'maryam',4:'granny',10:'maryam',11:'granny',27:'maryam'}"); Path('speak_ep45.py').write_text(s)
