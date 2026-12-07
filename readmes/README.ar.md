# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

اصنع مؤثرات صوتية لألعابك وموسيقى خلفية على جهازك، بمجرد أن تطلب ذلك من مساعد البرمجة. هذه مهارة لـ **Claude Code** و**OpenAI Codex** تشغّل نماذج **Stable Audio 3** مفتوحة الأوزان من Stability AI محليًا. تتولى تثبيت النماذج وصياغة وصف الصوت وتوليد عدة نسخ وتجهيز الملفات.

> هذه مهارة غير رسمية. لم تطوّرها Stability AI، وهي غير تابعة لها ولا تحظى بتأييدها. لا تتضمن المهارة أوزان النماذج، وعليك تنزيلها بنفسك والموافقة على ترخيص Stability AI.

## عينات صُنعت بهذه المهارة

أُنشئت أثناء اختبار هذه المهارة، كما حفظتها دون تعديل (شغّل الصوت).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · معالج رسومات Intel

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · معالج رسومات Intel

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · موسيقى معركة الزعيم، 30 ثانية · معالج رسومات Intel

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## تجارب عملية وعينات صوتية

هل تريد سماع النتيجة قبل التثبيت؟ في كلتا المقالتين نتائج الاختبارات وعينات صوتية يمكنك تشغيلها داخل المقالة مباشرة.

- المؤثرات الصوتية — [تجربة عملية مع Stable Audio 3 Small SFX](https://terryl.in/ar/blog/stable-audio-3-small-sfx)
- الموسيقى والغناء وكلمات الأغاني وتسريع التوليد بمعالج رسوميات Intel — [تجربة توليد الموسيقى باستخدام Stable Audio 3](https://terryl.in/ar/blog/stable-audio-3-music)

## ما الذي تتيحه المهارة؟

- توليد مؤثرات صوتية باستخدام Small SFX وموسيقى باستخدام Small، أو Medium للمقاطع الأطول والأغنى.
- صِف الصوت بأي لغة، وسيصوغ المساعد الوصف بالإنجليزية ويعرضه عليك.
- تولّد المهارة 3 نسخ لكل طلب افتراضيًا وتسجّل البذرة العشوائية لكل نسخة حتى تتمكن من إعادة توليدها.
- تزيل الصمت من المؤثرات الصوتية وتضيف تلاشيًا قصيرًا في نهايتها، وتضبط جهارة الموسيقى عند ‎-16 LUFS. تحفظ الصوت بصيغتي WAV وMP3 (وبصيغة OGG عند الطلب) وتحتفظ أيضًا بالمخرجات الأصلية للنموذج.
- يحتوي كل مجلد مخرجات على ملف `index.html` صغير يتيح لك الاستماع إلى جميع النسخ ومقارنتها.
- قبل إجراء أي تغيير، تعرض المهارة ما ستنزّله وحجمه ومكان حفظه وتطلب موافقتك. يجري توليد الصوت دون اتصال بالإنترنت.

## التثبيت

في Claude Code
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

في Codex
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

أو اطلب من مساعدك تثبيت المهارة مباشرة
```
ثبّت هذه المهارة: https://github.com/terrylinooo/stable-audio-skill
```

إذا أردت استخدام المهارة في مشروع واحد فقط، فاستنسخ المستودع داخل المشروع إلى `.claude/skills/stable-audio` لـ Claude Code أو `.agents/skills/stable-audio` لـ Codex. إذا لم تظهر المهارة، فأعد تشغيل المساعد.

تحتاج إلى Linux x86-64 أو جهاز Mac مزوّد بشريحة Apple Silicon (على Windows عبر WSL2) وPython 3.9 أو أحدث و`git` و[`uv`](https://docs.astral.sh/uv/)، وإلى `ffmpeg` لإخراج ملفات MP3 وOGG ومعالجة الصوت بعد توليده.

## الاستخدام

عند الاستخدام الأول، يفحص المساعد جهازك ويعرض عليك التثبيت. لن يثبّت أي شيء دون موافقتك.

في Claude Code
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx صوت باب ينزلق ليفتح في مشهد خيال علمي
/stable-audio sfx صوت وقع حذاء ثقيل على أرضية معدنية، 5 نسخ
/stable-audio music موسيقى هادئة للقائمة الرئيسية، 60 ثانية
/stable-audio music موسيقى ملحمية لمواجهة زعيم، بصيغة ogg لمحرك Godot
```

في Codex، اكتب `$` بدلًا من `/`، أو اختر المهارة من خلال `/skills`.
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx صوت باب ينزلق ليفتح في مشهد خيال علمي
$stable-audio music موسيقى هادئة للقائمة الرئيسية، 60 ثانية
```

### أو اطلب ذلك بكلماتك فقط

لا حاجة إلى أمر. صِف الصوت بكلماتك، وسيختار كل من Claude Code وCodex هذه المهارة تلقائيًا.
```
اصنع لي مؤثر صوت لطلقة مسدس ليزر للعبتي
أحتاج إلى 60 ثانية من موسيقى هادئة للقائمة الرئيسية
أعطني 5 نسخ من صوت التقاط عملة، بصيغة ogg لـ Godot
```

| الأمر الفرعي | وظيفته |
|---|---|
| `doctor` | يفحص العتاد والقرص والأدوات والمكونات المثبّتة دون إجراء تغييرات |
| `setup` | يعرض خطة التثبيت ثم ينفّذها بعد موافقتك |
| `sfx` | يولّد مؤثرات صوتية (افتراضيًا 3 ثوانٍ و3 نسخ) |
| `music` | يولّد موسيقى (افتراضيًا 30 ثانية و3 نسخ، مع استخدام Medium عند الطلب) |

تُحفظ المخرجات في `./stable-audio-output/<time>-<name>/` داخل مشروعك.

## العتاد

| واجهة التشغيل | الحالة | توليد 30 ثانية من الموسيقى باستخدام Small |
|---|---|---|
| CPU (إصدار LiteRT الرسمي) | اختُبر على Linux | نحو 20 ثانية |
| معالج رسوميات Intel ‏(PyTorch XPU، ‏fp16) | تجريبي، اختُبر على حاسوب محمول واحد بمعالج Intel Core Ultra 5 | نحو ثانيتين |
| جهاز Mac بشريحة Apple Silicon (إصدار MLX الرسمي) | تجريبي، لم يُختبر بعد مع هذه المهارة | — |
| Windows (WSL2 + CPU) | لم يُختبر | — |
| NVIDIA | غير مدعوم بعد | — |

تقيس هذه الأوقات مدة التوليد فقط على حاسوب محمول واحد. يتطلب التشغيل على معالج رسوميات Intel تنزيل ملفات أكبر والحصول على إذن للوصول إلى أوزان PyTorch المقيّدة على Hugging Face. راجع [references/hardware.md](../references/hardware.md) (بالإنجليزية) للتفاصيل.

### Mac

على أجهزة Mac المزوّدة بشريحة Apple Silicon (من M1 فما أحدث)، يختار الأمر `setup` الواجهة الخلفية `mlx`، التي تشغّل إصدار MLX الرسمي من Stability AI على معالج الرسوميات في الجهاز. ثبّت `git` و`uv` أولًا (مثلًا بالأمر `brew install git uv ffmpeg`). لم تُختبر الواجهة الخلفية `mlx` بعد مع هذه المهارة. إذا تعذّر تشغيلها، فاستخدم الواجهة الخلفية CPU:
```
/stable-audio setup --backend cpu
```
يمكنك تجربة الواجهة الخلفية CPU على أجهزة Mac بمعالجات Intel (لم تُختبر).

### Windows

لا يمكن تشغيل المهارة مباشرةً على Windows. استخدم WSL2 (لم يُختبر):
1. شغّل الأمر `wsl --install` في PowerShell، ثم أعد تشغيل الجهاز. يثبّت هذا الأمر Ubuntu.
2. ثبّت الأدوات ووكيلك (Claude Code أو Codex) داخل Ubuntu:
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. من داخل Ubuntu، ثبّت هذه المهارة باستخدام أمر `git clone` المبيّن أعلاه لنظام Linux. ثم شغّل الوكيل داخل Ubuntu واستخدم الواجهة الخلفية CPU.

### استخدام وحدة معالجة الرسوميات من Intel في Codex

تمنع بيئة العزل في Codex الوصول إلى وحدة معالجة الرسوميات، لذا لا تعمل الواجهة الخلفية الخاصة بوحدات Intel داخلها بالإعدادات الافتراضية. يمكنك الموافقة على تشغيل الأمر خارج بيئة العزل عندما يطلب Codex الإذن، أو السماح بتشغيله دائمًا عبر قاعدة في Codex تنطبق على هذا السكربت وحده. لعرض القاعدة، شغّل الأمر التالي:
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
احفظ المخرجات في `~/.codex/rules/stable-audio.rules` ثم أعد تشغيل Codex. لا يحتاج Claude Code إلى هذا الإعداد.

## ما الذي تعجز عنه المهارة؟

- غناء الكلمات التي تعطيها للنموذج. تبدو الأصوات البشرية الناتجة كأصوات بلا كلمات مفهومة، ولا ينجح استخدام كلمات الأغاني بالصينية.
- فهم أوصاف الصوت بغير الإنجليزية جيدًا. تستخدم وثائق النماذج أوصافًا بالإنجليزية، لذلك يصوغها المساعد بالإنجليزية نيابةً عنك.
- توليد موسيقى تتجاوز دقيقتين باستخدام Small (يصل الحد الأقصى في Medium إلى 6 دقائق و20 ثانية).
- ضمان تكرار المقطع بسلاسة. تحقّق من نقطة التقاء النهاية بالبداية قبل النشر.

## الترخيص

- هذه المهارة مرخّصة بموجب [MIT](../LICENSE).
- تخضع نماذج Stable Audio 3 لترخيص Stability AI Community License. استخدامها مجاني للأبحاث وللأغراض غير التجارية، وكذلك للاستخدام التجاري إذا كان إجمالي إيراداتك السنوية وإيرادات الجهات التابعة لك أقل من مليون دولار أمريكي. يجب على المستخدمين التجاريين التسجيل على <https://stability.ai/community-license>. في العلاقة بينك وبين Stability AI، تملك أنت المخرجات بقدر ما يسمح به القانون. راجع الملخّص في [references/license.md](../references/license.md) (بالإنجليزية). هذا الشرح لا يُعدّ مشورة قانونية.

## مقالات أخرى للمؤلف

مقالات عن أدوات الذكاء الاصطناعي لتطوير الألعاب بـ15 لغة متاحة على <https://terryl.in/ar/blog>.
