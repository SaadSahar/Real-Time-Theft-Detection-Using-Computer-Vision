# Real-Time Theft Detection Using Computer Vision

نظام ذكي لكشف السرقة من محلات الذهب باستخدام الرؤية الحاسوبية والذكاء الاصطناعي، مع إرسال تنبيهات فورية عبر التليغرام.

## المميزات | Features

- **كشف السرقة بالوقت الفعلي**: تحليل فيديو الكاميرا لاكتشاف السلوك المشبوه
- **تحديد منطقة الدرج**: رسم منطقة مراقبة مخصصة للدرج/الخزنة
- **تنبيهات التليغرام**: إرسال تنبيهات فورية عند اكتشاف سرقة
- **تسجيل الحوادث**: تسجيل فيديو للحظات السرقة
- **تحليل الوضع البشري**: تحديد ما إذا كان البائع ملتفتاً أو غائباً

## المتطلبات | Requirements

- Python 3.8+
- OpenCV
- Ultralytics YOLO
- Telegram Bot Token

## التثبيت | Installation

```bash
# استنساخ المستودع
git clone https://github.com/SaadSahar/Real-Time-Theft-Detection-Using-Computer-Vision.git
cd Real-Time-Theft-Detection-Using-Computer-Vision

# إنشاء بيئة افتراضية
python -m venv .venv

# تفعيل البيئة
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

# تثبيت المتطلبات
pip install -r requirements.txt
```

## الإعداد | Configuration

### 1. إنشاء بوت التليغرام

1. افتح @BotFather في التليغرام
2. أرسل `/newbot` وأنشئ بوت جديد
3. احفظ التوكن المُعطى

### 2. الحصول على Chat ID

```bash
# تشغيل سكريبت الحصول على Chat ID
python telegram_bot.py
```
أرسل أي رسالة للبوت وستحصل على Chat ID.

### 3. إعداد ملف .env

```bash
# نسخ ملف المثال
cp .env.example .env

# تعديل الملف
# BOT_TOKEN=your_bot_token_here
# CHAT_ID=your_chat_id_here
```

## الاستخدام | Usage

```bash
# تشغيل النظام
python main.py
```

### خطوات التشغيل:

1. **ابدأ النظام**: اضغط على "ابدأ النظام"
2. **اختر الفيديو**: حدد ملف فيديو المراقبة
3. **ارسم المنطقة**: حدد منطقة الدرج/الخزنة بالنقر على 3 نقاط أو أكثر
4. **ابدأ المراقبة**: اضغط "بدء التحليل"

## هيكل المشروع | Project Structure

```
Real-Time-Theft-Detection-Using-Computer-Vision/
├── main.py              # نقطة الدخول الرئيسية
├── gui.py               # واجهة المستخدم
├── detection.py         # وحدة الكشف والتحليل
├── telegram_bot.py      # وحدة التنبيهات
├── video_utils.py       # أدوات الفيديو
├── config.py            # الإعدادات
├── requirements.txt     # المتطلبات
├── .env.example         # مثال للإعدادات
└── README.md
```

## آلية الكشف | Detection Logic

1. **تحديد البائع**: الشخص على الجانب الأيمن من الشاشة
2. **تحديد الزبون**: الشخص على الجانب الأيسر
3. **كشف الاتجاه**: تحديد ما إذا كان البائع ملتفتاً
4. **مراقبة الدرج**: اكتشاف دخول يد الزبون في منطقة الدرج
5. **إطلاق التنبيه**: عندما:
   - يد الزبون في منطقة الدرج
   - **و** البائع ملتفت أو غائب

## التحكم | Controls

- **ESC**: إيقاف النظام
- **الفأرة**: رسم منطقة الدرج

## ملاحظات | Notes

- يحتاج النموذج YOLO pose للتحميل عند أول تشغيل
- التأكد من إضاءة جيدة للحصول على نتائج أفضل
- يمكن تعديل عتبة الثقة في `config.py`

## الترخيص | License

MIT License
