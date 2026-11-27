<div dir="rtl">

<h1 align="center">Click’n’Translate لأندرويد — النسخة العربية للألعاب وGodot</h1>

<p align="center">
  <strong>ترجمة فورية للشاشة والنصوص والصور داخل تطبيق واحد مع دعم كامل للعربية وRTL</strong>
</p>

<p align="center">
  <a href="https://github.com/Reda6Dev/clickntranslate/releases/tag/v1.8.2-ar3">
    <img src="https://img.shields.io/github/v/release/Reda6Dev/clickntranslate?style=flat&amp;label=%D8%A7%D9%84%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1&amp;color=73529a" alt="أحدث إصدار">
  </a>
  &nbsp;&nbsp;
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/%D8%A7%D9%84%D8%B1%D8%AE%D8%B5%D8%A9-GPLv3-blue" alt="رخصة GNU GPLv3">
  </a>
</p>

<p align="center">
  <strong><a href="https://github.com/Reda6Dev/clickntranslate/releases/download/v1.8.2-ar3/ClicknTranslate-1.8.2-ar2-android-arm64.apk">تحميل ملف APK (ARM64)</a></strong>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://github.com/Reda6Dev/clickntranslate/tree/main">نسخة ويندوز (فرع main)</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#features">المميزات</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#build">البناء من المصدر</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#credits">الحقوق والترخيص</a>
</p>

---

## <a name="features"></a>المميزات الرئيسية (Android 1.8.2)

- **أربعة أقسام متكاملة:** **الشاشة**، **النص**، **السجل**، و**الإعدادات**.
- **تعريب كامل ودعم RTL:** واجهة عربية شاملة (`values-ar`) مع خيار **العربية** في معالج الإعداد الأول وإعدادات لغة التطبيق، وتفعيل `supportsRtl="true"`.
- **قاموس الألعاب وGodot المدمج (`assets/glossary_ar.json`):** تحسين ترجمة مصطلحات الألعاب ومحرك **Godot Engine** (مثل `Node`, `Scene`, `Signal`, `GDScript`, `HUD`, `FPS`) مع مفتاح تشغيل/إيقاف مستقل داخل شاشة **أنماط القاموس (Glossary Modes)**.
- **ترجمة الشاشة والزر العائم:** التقاط المنطقة المحددة أو الشاشة كاملة، الترجمة التلقائية المستمرة أثناء اللعب أو القراءة، وإمكانية تثبيت بطاقة الترجمة أو إخفائها بعد القراءة.
- **ترجمة النصوص والصور والمشاركة:** ترجمة النصوص مباشرة مع سجل محلي حتى 50 عملية، وترجمة الصور من المعرض أو عبر قائمة «مشاركة» من تطبيقات المحادثة والمتصفح دون الحاجة لصلاحية التقاط الشاشة.
- **مرونة محركات الترجمة وOCR:** يدعم Google وLingva وMyMemory وLibreTranslate ومفاتيح API مخصصة ونماذج محلية دون إنترنت، إلى جانب PP-OCR وML Kit، مع 7 سمات بصرية و5 شخصيات للزر العائم.

---

## <a name="requirements"></a>التحميل والمتطلبات

- تحميل الحزمة الجاهزة من [صفحة الإصدار `v1.8.2-ar3`](https://github.com/Reda6Dev/clickntranslate/releases/tag/v1.8.2-ar3):
  [`ClicknTranslate-1.8.2-ar2-android-arm64.apk`](https://github.com/Reda6Dev/clickntranslate/releases/download/v1.8.2-ar3/ClicknTranslate-1.8.2-ar2-android-arm64.apk)
- **المتطلبات:** جهاز أندرويد يعمل بنظام **Android 8.0 (API 26)** أو أحدث وبمعمارية **64-bit (`arm64-v8a`)** (لا يعمل على الأجهزة 32-بت `armeabi-v7a`). تشغيل نماذج LLM المحلية يتطلب **Android 13+**.

---

## <a name="build"></a>البناء من الكود المصدري

يتطلب JDK 17 وAndroid SDK 35 وBuild Tools `35.0.0` وNDK `26.1.10909125` وCMake `3.22.1` (حدد `sdk.dir` داخل `local.properties`):

```bash
git clone --branch android https://github.com/Reda6Dev/clickntranslate.git
cd clickntranslate
git submodule update --init --recursive
./gradlew :app:assembleDebug :app:lintDebug :app:testDebugUnitTest
```

على نظام Windows استخدم `gradlew.bat` (مع وجود أدوات C++ عند تفعيل `GGML_VULKAN`). فرع `android` مخصّص لنسخة أندرويد، بينما تتوفر نسخة الحاسوب المكتبية في فرع [`main`](https://github.com/Reda6Dev/clickntranslate/tree/main).

---

## <a name="credits"></a>الحقوق والترخيص

- المشروع الأصلي: [jabrailkhalil/clickntranslate](https://github.com/jabrailkhalil/clickntranslate) للمطور **jabrailkhalil**.
- تعريب واجهة أندرويد وإضافة قاموس الألعاب وGodot: **Reda6Dev (2026)**.
- هذا المشروع مرخّص بموجب رخصة البرمجيات الحرة **GNU General Public License v3.0 (GPLv3)** — راجع ملف [LICENSE](LICENSE) للتفاصيل الكاملة.

</div>
