#!/usr/bin/env python3
"""verb_poses.py - الفعل في الكابشن بيفرض الوضع على الريج.

القاعدة (الأب، 2026-12-13): لو الكابشن فيه فعل وضعي (جَلَسَ / قامَ / وَقَفَ /
رَكَعَ / نَامَ / حَمَلَ / أَخَذَ / أَعطى ...) فالريج لازم يتحوّل للوضع ده **قبل**
ما الكابشن يظهر بمدة `lead` ثانية، ويفضل عليه لحد ما الجملة تخلص.

الاستخدام في scenes_epNN.py:

    from verb_poses import required_pose
    pose, lead = required_pose(caption)
    if pose:
        figures.set_pose(pose)          # يتنفّذ قبل الكابشن بـ lead
    scene.caption(caption)              # يظهر بعد ما الوضع اتظبط

المفتاح في الجدول هو الفعل المجرّد (بدون تشكيل). الدالة بتشيل التشكيل تلقائيًا.
"""

import re

# وضع -> (اسم الوضع، ثواني التجهيز قبل ظهور الكابشن)
SIT = ("sit", 0.8)
STAND = ("stand", 0.6)
STAND_UP = ("stand", 1.0)          # يبدأ قاعد ويقوم قبل الكابشن
KNEEL = ("kneel", 1.0)
BOW = ("bow", 0.8)
LIE = ("lie", 1.0)
HOLD = ("hold_object", 0.4)        # الشيء في الإيد، مش على الأرض ولا مدفون في القماش
GRIP = ("grip_object", 0.4)
GIVE = ("hand_over", 0.6)          # الإيد ممدودة للطرف التاني
TAKE = ("take_object", 0.4)
PUT = ("place_object", 0.6)
LIFT = ("raise_object", 0.6)
OPEN = ("open_object", 0.5)
POUR = ("pour", 0.6)
WALK = ("walk", 0.0)
RUN = ("run", 0.0)
POINT = ("point", 0.3)
KNOCK = ("hand_on_door", 0.5)
LAUGH = ("smile", 0.2)
CRY = ("sad_face", 0.2)
SLEEP = ("lie", 1.0)
WAKE = ("sit_up", 0.8)

VERB_POSE = {
    # قعود وقيام
    "جلس": SIT, "جلسة": SIT,
    "قعد": SIT,
    "قام": STAND_UP, "قامت": STAND_UP, "استيقظ": WAKE,
    "وقف": STAND, "وقفت": STAND, "انتصب": STAND,
    # ركوع وسجود ونوم
    "ركع": BOW, "ركعت": BOW, "سجد": BOW, "انحنى": BOW,
    "نام": SLEEP, "نامت": SLEEP, "استلقى": LIE, "رقد": LIE,
    # إمساك وحمل
    "حمل": HOLD, "حملت": HOLD, "شال": HOLD, "أمسك": GRIP, "أمسكت": GRIP,
    "مسك": GRIP, "قبض": GRIP,
    # إعطاء وأخذ
    "أعطى": GIVE, "أعطت": GIVE, "ناوله": GIVE, "ناولته": GIVE, "قدم": GIVE,
    "أخذ": TAKE, "أخذت": TAKE, "التقط": TAKE,
    # وضع ورفع
    "وضع": PUT, "وضعت": PUT, "حط": PUT, "أنزل": PUT,
    "رفع": LIFT, "رفعت": LIFT, "شال": LIFT,
    # فتح وسكب
    "فتح": OPEN, "فتحت": OPEN, "غلق": OPEN, "أغلق": OPEN,
    "صب": POUR, "سكب": POUR, "سقى": POUR,
    # حركة
    "مشى": WALK, "مشت": WALK, "سار": WALK, "ذهب": WALK, "رجع": WALK,
    "جرى": RUN, "جرت": RUN, "أسرع": RUN,
    "أشار": POINT, "أشارت": POINT,
    "طرق": KNOCK, "دق": KNOCK,
    # وجوه
    "ضحك": LAUGH, "ضحكت": LAUGH, "ابتسم": LAUGH, "فرح": LAUGH,
    "بكى": CRY, "بكت": CRY, "حزن": CRY, "خاف": CRY,
}

_TASHKEEL = re.compile(r"[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed]")
_PREFIX = ("ف", "و", "ب", "ل", "ك", "ال", "فال", "وال", "بال", "لل")
_SUFFIX = ("", "ت", "تم", "تما", "تن", "تها", "ته", "ه", "ها", "هم", "هما", "نا", "وا", "و", "ين", "ون", "ان", "ا", "ي")


def _strip(s):
    return _TASHKEEL.sub("", s or "")


def _stems(word):
    w = re.sub(r"[^\w\u0600-\u06ff]", "", _strip(word))
    out = {w}
    for p in _PREFIX:
        if w.startswith(p) and len(w) - len(p) >= 2:
            out.add(w[len(p):])
    for base in list(out):
        for s in _SUFFIX:
            if s and base.endswith(s) and len(base) - len(s) >= 3:
                out.add(base[: len(base) - len(s)])
    return out


def required_pose(caption):
    """أول فعل وضعي في الكابشن -> (pose, lead) أو (None, 0)."""
    for word in _strip(caption).split():
        for stem in _stems(word):
            if stem in VERB_POSE:
                return VERB_POSE[stem]
    return None, 0.0


def check(caption, actual_pose):
    """يرجّع None لو الوضع مطابق، أو رسالة العيب لو مش مطابق."""
    need, lead = required_pose(caption)
    if need and actual_pose != need:
        return "caption verb needs pose %r (lead %.1fs) but scene shows %r" % (need, lead, actual_pose)
    return None


if __name__ == "__main__":
    import sys
    for cap in sys.argv[1:]:
        print(cap, "->", required_pose(cap))
