# أدوات GitHub المجانية لتوليد فيديو «عمر وسارة»

آخر بحث: 2026-12-21. الهدف: خط إنتاج كرتون 3D ناعم، شخصيات ثابتة، حوار عربي مصري، حلقات 10 دقائق، نشر تجاري محتمل على يوتيوب.

## الخلاصة العملية

- بيئتنا الحالية CPU فقط، فلا توجد أداة توليد فيديو ثقيلة ستعمل عندنا بسرعة إنتاجية. الأدوات المجانية هنا تعني الكود والأوزان مجانًا، لكن التشغيل يحتاج GPU محلي أو مستأجر أو خدمة سحابية.
- أفضل نواة مجانية للمشروع عند توفر GPU: **ComfyUI + Wan 2.2 + Qwen-Image-Edit + ai-toolkit LoRA + InfiniteTalk/MuseTalk + Chatterbox + ACE-Step + SeedVR2/RIFE + FFmpeg/WhisperX**.
- أهم اكتشاف لثبات الشخصيات: تدريب LoRA لعمر وسارة، بدل الاعتماد على صورة مرجعية فقط في كل مرة.
- أهم تحذير: رخصة الكود قد تكون MIT بينما أوزان النموذج غير تجارية. لذلك استبعدنا من خط النشر: Wav2Lip وF5-TTS وXTTS-v2 وMusicGen، رغم شهرتها.

## 1) محرك التشغيل والتحكم

| الأداة | وظيفتها عندنا | الترخيص/المتطلبات | الحكم |
|---|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI?ref=aididai.cn) | تجميع كل النماذج في Workflow واحد: صورة مرجعية، تحريك، ليب سينك، أبسكيل | GPL-3.0، GPU عمليًا | **أساسي** |
| ComfyUI-WanVideoWrapper (`kijai/ComfyUI-WanVideoWrapper`) | عقد Wan وInfiniteTalk وFramePack بميزات أسرع من الدعم الرسمي أحيانًا | Apache-2.0 | أساسي مع Wan |
| ComfyUI-VideoHelperSuite | تحميل/دمج الفريمات والفيديو داخل ComfyUI | راجع رخصة الإصدار | أساسي |
| ComfyUI-Manager | تثبيت العقد والنماذج الناقصة | GPL-3.0 غالبًا | مفيد جدًا |
| Wan2GP (`deepbeepmeep/Wan2GP`) | واجهة أسهل لتشغيل Wan/LTX/Qwen/Flux على GPU متواضع | راجع الرخصة | بديل أسهل من ComfyUI |
| Diffusers (`huggingface/diffusers`) | تشغيل النماذج برمجيًا وبناء Pipeline خاص بنا | Apache-2.0 | للمطور/الأتمتة |

## 2) توليد الفيديو من نص أو صورة

| الأداة | الاستخدام | VRAM تقريبي | الترخيص | الحكم للمشروع |
|---|---|---:|---|---|
| [Wan 2.2](https://github.com/Wan-Video/Wan2.2) | Text-to-Video وImage-to-Video، حركة وشخصيات، نسخ S2V وAnimate | TI2V-5B من 8–24GB حسب التكميم/offload؛ A14B أكبر | Apache-2.0 | **الاختيار الأول** |
| Wan 2.1 | منظومة أنضج وLoRA وعقد أكثر، First/Last Frame وVACE | 1.3B أخف؛ 14B ثقيل | Apache-2.0 | بديل مستقر |
| [LTX-2 / LTX-Video](https://github.com/Lightricks/ComfyUI-LTXVideo) | فيديو وصوت متزامن وسرعة عالية، نسخ حديثة بدقة عالية | يبدأ عمليًا من 16GB+ للنسخ الحديثة | Community License؛ مجاني تجاريًا تحت حد إيرادات مرتفع | ممتاز للحوار إن توفر GPU قوي |
| [HunyuanVideo-1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) | جودة حركة عالية T2V/I2V وأبسكيل داخلي | 14GB+ مع offload | Tencent Community، قيود إقليمية | جودة عالية لكن رخصته أقل نظافة |
| [CogVideoX](https://github.com/zai-org/CogVideo) | T2V/I2V أخف وأقدم | 2B/5B، من نحو 7–16GB حسب النسخة | يختلف حسب الحجم؛ تحقق قبل النشر | للتجربة على GPU صغير |
| [FramePack](https://github.com/lllyasviel/FramePack) | تحويل صورة لفيديو طويل بذاكرة قليلة | 6GB كحد أدنى معلن | Apache-2.0 | **مهم جدًا للميزانية** |
| [Mochi 1](https://github.com/genmoai/mochi) | T2V واقعي 480p | ثقيل، نحو 20–60GB | Apache-2.0 | ليس أولوية للكرتون |
| Open-Sora | T2V مفتوح | ثقيل جدًا | Apache-2.0 | بحثي، ليس إنتاجيًا لنا |
| SkyReels-V2 | T2V/I2V ونسخ متعددة | 1.3B نحو 14.7GB عند 540p | Skywork License | احتياطي بعد مراجعة الرخصة |
| Pyramid Flow | T2V حتى 768p/10 ثوانٍ | غير واضح | Stability Community | احتياطي |
| Allegro | T2V أخف نسبيًا | نحو 9.3GB مع offload في بعض التقارير | Apache-2.0 | يستحق اختبارًا |
| LongCat-Video | فيديو طويل/متعدد المشاهد | ثقيل | MIT | متابعة مستقبلية |
| Step-Video-T2V | جودة T2V عالية | نحو 72–79GB | MIT | غير عملي إلا سحابيًا |
| MAGI-1 | T2V متقدم | متعدد GPU | Apache-2.0 | غير عملي حاليًا |

## 3) ثبات عمر وسارة والصور المرجعية

| الأداة | وظيفتها | ملاحظة |
|---|---|---|
| Qwen-Image | توليد Keyframes ومشاهد ثابتة الأسلوب ونصوص داخل الصورة | Apache-2.0؛ مرشح رئيسي |
| Qwen-Image-Edit | تعديل صورة الشخصية لوضع/ملابس/خلفية جديدة مع الحفاظ على الهوية | Apache-2.0؛ **مهم جدًا** |
| FLUX.2 Klein 4B | صور وتعديل بمراجع، أخف | Apache-2.0 للنسخة 4B؛ انتبه أن نسخ FLUX الأخرى قد تكون غير تجارية |
| ai-toolkit (`ostris/ai-toolkit`) | تدريب LoRA لعمر وسارة وأسلوب المسلسل على صور وفيديو | MIT للأداة؛ رخصة النموذج الأساسي تظل حاكمة؛ غالبًا 24GB للتدريب المريح |
| Kohya sd-scripts | تدريب LoRA تقليدي لـSD/SDXL/Flux | بديل ناضج |
| IP-Adapter / IPAdapter Plus | حقن هوية/أسلوب من صورة مرجعية | مفيد، لكن LoRA أقوى للمسلسل |
| InstantID / PuLID / InfiniteYou | الحفاظ على وجه/هوية | مصممة للوجوه البشرية أكثر من الكرتون؛ اختبار فقط |
| ControlNet + DWPose/OpenPose | التحكم في الوضعية والعمق والحواف | مهم للمشاهد المتكررة وحركة الجسم |
| AnimateDiff Evolved | تحريك SD1.5/SDXL بأسلوب كرتوني وLoRA حركة | أخف وأقدم؛ جودة أقل من Wan |
| SAM / BiRefNet / rembg | فصل الشخصية والخلفية والماسكات | للتركيب والثمبنيل وتعديل الخلفية |

## 4) نقل الحركة وتمثيل الشخصية

| الأداة | وظيفتها | الحكم |
|---|---|---|
| Wan2.2-Animate | صورة عمر/سارة + فيديو مرجعي، فتقلد الحركة والتعبير، أو استبدال شخص داخل فيديو | **الأهم**، Apache-2.0 لكنه ثقيل |
| Wan VACE | تعديل فيديو: استبدال ممثل، تغيير خلفية، إعادة رسم منطقة | مهم للإصلاحات |
| SCAIL-2 | تحريك بالوضعية واستبدال شخصية بمراجع متعددة | واعد، Apache/MIT حسب الجزء |
| MimicMotion | صورة + فيديو حركة | الكود Apache، لكن نموذج SVD الأساسي قد يقيّد التجاري |
| MusePose | إعادة تنفيذ Animate Anyone بالوضعية | احتياطي أقدم |
| LivePortrait | تحريك وجه/رأس صورة من فيديو قيادة | مفيد للقطات قريبة، راجع رخص المكونات |
| Champ / MagicAnimate / Animate Anyone | نقل حركة جسم كامل | بدائل بحثية أقدم من Wan Animate |

## 5) الكلام وحركة الشفاه

| الأداة | المدخل | الترخيص/المتطلبات | الحكم |
|---|---|---|---|
| [InfiniteTalk](https://github.com/MeiGen-AI/InfiniteTalk) | صورة أو فيديو + صوت، كلام طويل وحركة رأس/جسم | Apache-2.0، GPU قوي | **الاختيار الأول للحوار الطويل** |
| [MuseTalk 1.5](https://github.com/TMElyralab/MuseTalk) | فيديو موجود + صوت جديد، تعديل الفم فقط | MIT، يعمل بذاكرة أقل نسبيًا | **الأفضل لإصلاح/دبلجة مشهد جاهز** |
| LatentSync 1.5/1.6 | فيديو + صوت، فم أدق | Apache-2.0 للكود؛ 8GB أو 18GB | بديل عالي الجودة |
| SadTalker | صورة + صوت، رأس متكلم | Apache-2.0 مع مكونات خارجية | لقطات ثابتة فقط |
| Hallo2 / Duix Avatar | أفاتار متكلم متكامل | رخص/شروط خاصة | احتياطي |
| Wav2Lip | فيديو + صوت | **غير تجاري** | مستبعد من النشر |

## 6) أصوات الشخصيات بالعربي

| الأداة | العربية/الاستنساخ | الترخيص | الحكم |
|---|---|---|---|
| Chatterbox Multilingual | عربي ضمن لغات متعددة، استنساخ من عينة، تحكم انفعالي | MIT، علامة مائية غير مسموعة | **أول اختبار لصوت سارة وعمر** |
| Piper | عربي محلي خفيف، صوت ذكري معروف عندنا | GPL، رخصة كل صوت منفصلة | مسودة وتوقيت، لا صوت نهائي وحده |
| Qwen3-TTS | استنساخ وتصميم صوت ممتاز | Apache-2.0، لكن لغاته المعلنة لا تشمل العربية | لا يعتمد عليه للعربي حاليًا |
| CosyVoice | متعدد اللغات واستنساخ وبث | Apache-2.0 | اختبار عربي احتياطي |
| GPT-SoVITS | استنساخ وتدريب صوت شخصية | MIT غالبًا | تدريب صوت ثابت إن توفرت عينات مرخصة |
| Kokoro | خفيف وسريع CPU | Apache-2.0 | لا يغطي العربية كخيار رئيسي |
| Fish Speech | جودة واستنساخ متعدد | قيود تجارية/إيرادات | لا نبدأ به |
| F5-TTS / XTTS-v2 / Spark-TTS | استنساخ عربي/متعدد جيد | أوزان غير تجارية | تجربة داخلية فقط، لا نشر |

## 7) الموسيقى والمؤثرات وتنظيف الصوت

| الأداة | الاستخدام | الحكم |
|---|---|---|
| ACE-Step | موسيقى وتتر وأغنية كاملة | Apache-2.0؛ **الاختيار الأول** |
| Stable Audio Open | لوبات ومؤثرات وTextures حتى 47 ثانية | Community License وحد إيرادات |
| YuE | أغنية بكلمات | Apache-2.0 في تقارير حديثة، GPU قوي |
| Demucs | فصل الصوت عن الموسيقى | MIT، يعمل CPU |
| resemble-enhance | تنظيف/تحسين كلام | راجع رخصة النموذج |
| DeepFilterNet | إزالة ضوضاء فورية | مفيد للتسجيلات |
| AudioCraft/MusicGen | موسيقى ومؤثرات | الأوزان غير تجارية؛ مستبعد للنشر |

## 8) تحسين الجودة بعد التوليد

| الأداة | وظيفتها | الحكم |
|---|---|---|
| SeedVR2 | ترميم وأبسكيل فيديو Diffusion بثبات زمني | Apache-2.0؛ **الأفضل للنهائي**، GPU |
| FlashVSR | أبسكيل فيديو سريع Streaming | Apache-2.0؛ واعد |
| Real-ESRGAN | أبسكيل صورة/فريمات، نسخة Anime | BSD-3؛ أخف وأسرع |
| Real-CUGAN / waifu2x / Anime4K | أبسكيل كرتون/أنمي | MIT غالبًا |
| Practical-RIFE | توليد فريمات بينية ورفع FPS | MIT؛ **أساسي** |
| Video2X | واجهة تجمع Real-ESRGAN وRIFE وReal-CUGAN | AGPL-3.0 |
| GFPGAN / CodeFormer | إصلاح وجوه | راجع رخص الأوزان؛ قد يغيّر ملامح الكرتون |
| Robust Video Matting | إزالة خلفية فيديو بثبات | راجع الرخصة |

## 9) المونتاج والكابشن والأتمتة على CPU

| الأداة | وظيفتها | الحكم |
|---|---|---|
| FFmpeg | قص، دمج، مزامنة، كابشن، تصدير، ريلز عمودية | أساسي عندنا الآن |
| faster-whisper / whisper.cpp | تفريغ عربي وتوقيت كلمات | MIT؛ أساسي للكابشن والتحقق من الحوار |
| WhisperX | توقيت كلمات أدق ومحاذاة | BSD؛ أثقل |
| auto-editor | حذف الصمت | Unlicense |
| PySceneDetect | كشف حدود المشاهد | BSD |
| MoviePy / Editly | مونتاج برمجي وقوالب | MIT غالبًا |
| Remotion | عناوين وكابشن وقوالب فيديو بالكود | مجاني للأفراد/فرق صغيرة بشروط |
| OpenTimelineIO | تبادل Timeline بين أدوات المونتاج | Apache-2.0 |
| Kdenlive / Shotcut / Olive | مونتاج مرئي مجاني | بدائل GUI |
| Blender | تركيب، عناوين 3D، تعديل، وحتى تحريك شخصيات 3D حقيقية | GPL؛ خطة بديلة طويلة المدى |
| Natron | Compositing عقدي مثل Nuke | GPL |
| MoneyPrinterTurbo | ريلز جانبية سريعة من موضوع | محتوى جانبي فقط، ليس الحلقة |

## 10) خط الإنتاج المقترح

1. **Keyframe ثابت:** Qwen-Image-Edit بصور عمر وسارة المرجعية، أو LoRA مدربة بـai-toolkit.
2. **تحريك المشهد:** Wan 2.2 I2V للحركة العامة، وWan Animate عند الحاجة لتمثيل دقيق.
3. **الصوت:** Chatterbox للعربي والاستنساخ، مع Piper للمسودات.
4. **الشفاه:** InfiniteTalk للحوار من صورة/مشهد، أو MuseTalk لإصلاح فم فيديو جاهز.
5. **الموسيقى:** ACE-Step، وتنظيف/فصل بـDemucs.
6. **التحسين:** RIFE لرفع السلاسة، وSeedVR2 أو Real-ESRGAN Anime للأبسكيل.
7. **التجميع:** FFmpeg + faster-whisper/WhisperX للكابشن والتحقق، وRemotion للعناوين والقوالب.

## أولويات التجربة عند أول GPU متاح

1. Wan 2.2 TI2V-5B على مشهد 3 بلقطة واحدة لاختبار ثبات عمر وكريم.
2. FramePack على نفس الصورة لمعرفة إن كان يكفي بذاكرة قليلة.
3. Qwen-Image-Edit لإنتاج Keyframes لكل لقطات المشهد قبل التحريك.
4. Chatterbox بصوت عربي لعمر وسارة من عينات مرخصة/مصنوعة للمشروع.
5. MuseTalk على مشهد جاهز لاختبار مزامنة الشفاه دون إعادة توليد المشهد كله.
6. تدريب LoRA صغيرة لعمر وسارة بعد اعتماد أسلوب Keyframes.

## مصادر البحث

- مقارنة نماذج الفيديو المفتوحة وVRAM والرخص: https://reapi.ai/blog/best-open-source-ai-video-models-local-gpu-2026
- مقارنة LTX/Wan/Hunyuan/CogVideoX: https://blog.imagemagik.app/open-source-ai-video-generator/
- مقارنة الليب سينك: https://jutsustudio.com/blog/open-source-lip-sync/
- رخص TTS التجارية: https://voiceen.com/post/open-source-tts-commercial-licenses
- العربية وTTS: https://github.com/h9-tec/arabic-speech-handbook/blob/HEAD/README.md
- الأبسكيل وRIFE وSeedVR2: https://jutsustudio.com/blog/open-source-video-upscaler/
- بدائل Kling ونقل الحركة: https://jutsustudio.com/blog/kling-open-source-alternatives/
- رخص الموسيقى: https://www.clintjohnson.cloud/patchbay/ai-music/ai-music-model-licenses/
- أدوات المونتاج على CPU: https://dev.to/duong_vu_849ad2e23c665cff/10-open-source-ai-video-tools-installed-and-tested-41dl
