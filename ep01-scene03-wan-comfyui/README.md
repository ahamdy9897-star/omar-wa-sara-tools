# المشهد 3 «الشارع / مكتب الطباعة» — Workflow Wan 2.2 + ComfyUI

جاهز للتنفيذ فور توفر GPU (محلي أو مستأجر). بيئتنا الحالية CPU فقط، فلم يُولَّد شيء بعد.

## لماذا 14 لقطة × 5 ثوانٍ؟
Wan 2.2 TI2V-5B يولد ~121 فريم عند 24fps = ~5 ثوانٍ للقطة، وبدون حوار ناطق.
لذلك قسمنا المشهد (72 ثانية) إلى 14 لقطة في `shots.json`، كل لقطة بجملة حوار واحدة كحد أقصى،
ثم نضيف الصوت والليب سينك بعدها. هذا أدق لثبات الشخصيات من 3 أجزاء × 24 ثانية.

## خطوات التنفيذ

### 1) تثبيت ComfyUI والنماذج (~17GB)
- ComfyUI محدث (قالب Wan 2.2 5B الرسمي: `video_wan2_2_5B_ti2v`).
- `models/diffusion_models/wan2.2_ti2v_5B_fp16.safetensors`
- `models/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors`
- `models/vae/wan2.2_vae.safetensors` (انتبه: VAE الـ5B مختلف عن VAE الـ14B)
- المصدر: مستودع Comfy-Org/Wan_2.2_ComfyUI_Repackaged على Hugging Face.
- يعمل من 8GB VRAM مع offloading، والأريح 16–24GB.

### 2) Keyframes ثابتة (قبل أي تحريك)
لكل لقطة في `shots.json` اصنع صورة بداية 1280×704 باسم `keyframes/<id>.png`:
- الخيار الأول: Qwen-Image-Edit بمراجع `omar-reference.webp` و`karim-reference.webp` و`print-shop.webp`
  من مجلد refs في مشروع الفيديو، مع وصف `keyframe` + `style` من shots.json.
- راجع الصور الـ14 كلها قبل التحريك: نفس الشعر والملابس والوجوه. إصلاح صورة أرخص من إصلاح فيديو.

### 3) التحريك
- `python3 build_workflows.py` يبني `workflows/<id>.api.json` لكل لقطة
  (UNETLoader + CLIPLoader type=wan + VAELoader + LoadImage + Wan22ImageToVideoLatent
  + ModelSamplingSD3 shift=8 + KSampler 20 خطوة cfg=5 uni_pc/simple + VAEDecode + CreateVideo/SaveVideo).
- ارفع الـkeyframes إلى `ComfyUI/input/`، وشغّل لقطة `s03-03` أولًا كاختبار ثبات عمر وكريم،
  واعرضها على صاحب المشروع قبل توليد الباقي.
- الإعدادات: 1280×704، 121 فريم، 24fps. الناتج يُقص/يُحشى إلى 1280×720 عند التجميع.
- إما من واجهة ComfyUI (اسحب JSON) أو API: `POST /prompt` بجسم `{"prompt": <workflow>}`.

### 4) الصوت والليب سينك
- سجّل/ولّد حوار كل لقطة من `dialogue` في shots.json (Chatterbox Multilingual للعربي،
  صوت ثابت لعمر وآخر لكريم)، واحفظه `audio/<id>.wav`.
- لقطات الحوار: MuseTalk على الكليب + الصوت لمزامنة الشفاه، أو InfiniteTalk إن توفر GPU أقوى.
- لقطات بلا حوار (s03-01/02/12/14): أصوات شارع/طابعة فقط.
- ادمج الصوت في كل كليب: `ffmpeg -i clip.mp4 -i audio/<id>.wav -c:v copy -c:a aac -shortest clips/<id>.mp4`

### 5) التجميع
- انسخ `music-scene3.mp3` من مشروع الفيديو إلى `audio/`.
- `./assemble.sh` يدمج اللقطات بالترتيب، يضبط 1280×720، ويضع الموسيقى منخفضة تحت الحوار،
  وينتج `ep01-scene03-print-shop.mp4`.
- فحص جودة: فريمات من كل لقطة + تفريغ faster-whisper للتأكد من الحوار، ثم العرض على صاحب المشروع.
  لا نشر قبل موافقته على النسخة النهائية.

## ملفات الحزمة
- `shots.json` — 14 لقطة: keyframe prompt + motion prompt + حوار + متكلم + إعدادات.
- `build_workflows.py` — يبني workflows ComfyUI بصيغة API.
- `assemble.sh` — تجميع نهائي بـFFmpeg.
- `keyframes/ clips/ audio/` — مجلدات العمل.
