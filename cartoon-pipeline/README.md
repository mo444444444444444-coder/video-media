# cartoon-pipeline — خط إنتاج «الكرتون زمان»

كل حاجة هنا مولّدة بالكود: اللوحات رسم برمجي (paper-cutout)، التحريك ffmpeg، الصوت edge-tts.
مفيش أصل بصري مسحوب من النت. الخطوط: Noto Kufi / Noto Naskh (رخصة SIL OFL).

## اللي في الفولدر
- `scripts/` — المصنع كله:
  - `paperart.py`, `figures.py`, `props.py`, `scene_kit.py`, `decor_lib.py` — أساس الرسم (لوحات 1080×1920).
  - `scenes_ep44.py` … `scenes_ep73.py`, `scenes_short_d1.py` — مشاهد كل حلقة/شورت.
  - `new_episode.py`, `render_episode.py`, `assemble_long.py`, `tts_episode.py`, `qa_check.py`, `deliver.py` — خط الحلقات الطويلة (موقوف حاليًا، القناة شورتس بس).
  - `shorts15.py`, `make_shorts.py`, `lang_gate.py`, `redo.py` — خط الشورتات ١٥ ثانية.
- `stories/` — سيناريوهات الحلقات (٢٧ سطر لكل حلقة).
- `episodes/ep*/spec.json` — مواصفة كل حلقة (اللوحات + التعليق + التوقيتات).
- `shorts/shorts15.json` — بيانات الشورتات (٥ لوحات + ٤ أسطر + المثل لكل شورت).
- `shorts/plates/d1/` — لوحات شورت «الزهرة اللي في الشارع» (نسخة R=1.0؛ للجودة الكاملة شغّل `--R 2.0`).

## تشغيل شورت جديد من الصفر
```bash
pip install pillow edge-tts            # + ffmpeg و libass على الجهاز
cd scripts
python3 scenes_short_d1.py --R 2.0     # يرسم ٥ لوحات في shorts/plates/d1
python3 shorts15.py --only d1          # ١٥٫٠٠ ثانية، 1080×1920، كابشن بلا حركات + بوابة لغة
```
أي كلمة في الكابشن مش في قاموس `lang_gate.py` (قاموس عربي + نص الحلقات المعتمد) → الرندر بيقف ويقول الكلمة.

لإضافة قصة جديدة: ضيف عنصر في `shorts/shorts15.json` (id, title, moral, plates[5], lines[4]) ولوحاتها، وبعدين `python3 shorts15.py --only <id>`.

للرفع على ريل `kids-shorts` في `video-media`: `scripts/redo.py <id>` (محتاج توكن GitHub في `/home/sandbox/.vault/.../password`).
