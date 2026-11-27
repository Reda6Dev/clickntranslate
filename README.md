<div dir="rtl">

<p align="center">
  <img src="src/icons/icon.png" alt="Click'n'Translate Arabic Gaming Edition" width="76" height="76">
</p>

<h1 align="center">Click’n’Translate — النسخة العربية للألعاب ومحرك Godot</h1>

<p align="center">
  <strong>شاشتك بلغتك — ترجمة فورية لنصوص الألعاب والشاشة دون الحاجة لإعادة الكتابة</strong>
</p>

<p align="center">
  <a href="https://github.com/Reda6Dev/clickntranslate/releases/latest">
    <img src="https://img.shields.io/github/v/release/Reda6Dev/clickntranslate?style=flat&amp;label=%D8%A7%D9%84%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1&amp;color=73529a" alt="أحدث إصدار">
  </a>
  &nbsp;&nbsp;
  <a href="https://github.com/Reda6Dev/clickntranslate/releases">
    <img src="https://img.shields.io/github/downloads/Reda6Dev/clickntranslate/total?style=flat&amp;label=%D8%A7%D9%84%D8%AA%D8%AD%D9%85%D9%8A%D9%84%D8%A7%D8%AA&amp;color=73529a" alt="عدد التحميلات">
  </a>
  &nbsp;&nbsp;
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/%D8%A7%D9%84%D8%B1%D8%AE%D8%B5%D8%A9-GPLv3-blue" alt="رخصة GNU GPLv3">
  </a>
</p>

<p align="center">
  <strong><a href="#download">التحميل (Windows &amp; Android)</a></strong>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#features">المميزات</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://github.com/Reda6Dev/clickntranslate/tree/android">نسخة أندرويد (فرع android)</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#shortcuts">الاختصارات</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#build">البناء من المصدر</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#credits">الحقوق والترخيص</a>
</p>

---

## <a name="features"></a>ماذا تضيف هذه النسخة؟

هذه نسخة مطوّرة ومخصّصة من أداة **Click’n’Translate** موجّهة للاعبين ومطوّري الألعاب باللغة العربية على **Windows** و**Android**، ومبنية على المشروع الأصلي للمطور **jabrailkhalil**:

- **تعريب كامل للواجهة + دعم اتجاه RTL التلقائي:** عند اختيار **العربية** من قائمة اللغات، تتحوّل القوائم والإعدادات والتنبيهات بالكامل إلى العربية مع تفعيل اتجاه `Right-to-Left` تلقائياً، والعودة لـ `Left-to-Right` عند اختيار أي لغة أخرى (كما تُضبط اللغة العربية تلقائياً عند التشغيل الأول لنسخة ويندوز مع خلفية داكنة واضحة لتلميحات الماوس).
- **قاموس الألعاب ومحرك Godot المدمج (`glossary_ar.json`):** تحسين تلقائي لترجمة مصطلحات الألعاب الشائعة (مثل `HP`, `MP`, `FPS`, `Boss`, `Quest`, `Checkpoint`, `Inventory`, `Cooldown`) ومصطلحات محرك Godot (مثل `Node`, `Scene`, `Signal`, `GDScript`, `Shader`, `RigidBody`, `CollisionShape`, `TileMap`, `Viewport`) إلى صياغة عربية طبيعية على كلٍّ من ويندوز وأندرويد.
- **زر واختصار إعادة ترجمة آخر منطقة (`Ctrl+Shift+R`) على ويندوز:** يحفظ التطبيق إحداثيات آخر منطقة حددتها على الشاشة (حتى بعد إغلاق التطبيق وفتحه مجدداً)، ويمكنك إعادة التقاطها وترجمتها بضغطة واحدة من الزر أسفل النافذة أو بالاختصار العام `Ctrl+Shift+R` دون إعادة رسم مربع التحديد في كل حوار داخل اللعبة.
- **نسخة أندرويد المعرّبة الكاملة (فرع `android`):** زر عائم للترجمة فوق الألعاب والتطبيقات، ترجمة النصوص والصور ومشاركة الرسائل من التطبيقات الأخرى، 7 سمات بصرية، دعم محركات الترجمة السحابية والمحلية، ومفتاح تفعيل مستقل لقاموس الألعاب وGodot.
- **دعم جميع مزايا المشروع الأصلي:** التقاط نص الشاشة، الترجمة الحية الديناميكية فوق الألعاب، ترجمة النص المحدد والمستندات، والعمل دون إنترنت أو عبر مفاتيح API خاصة بك.

---

## <a name="download"></a>التحميل والتشغيل (الإصدار `v1.8.2-ar3`)

1. افتح صفحة [الإصدارات (v1.8.2-ar3)](https://github.com/Reda6Dev/clickntranslate/releases/tag/v1.8.2-ar3).
2. اختر الحزمة المناسبة لجهازك:

| المنصة | الملف | طريقة التشغيل والمتطلبات |
| --- | --- | --- |
| **Windows (x64)** | [`ClicknTranslate-1.8.2-ar2-windows-portable-x64.zip`](https://github.com/Reda6Dev/clickntranslate/releases/download/v1.8.2-ar3/ClicknTranslate-1.8.2-ar2-windows-portable-x64.zip) | نسخة محمولة جاهزة مع نماذج ONNX OCR: فك الضغط وشغّل `ClicknTranslate.exe` مباشرة |
| **Android (ARM64)** | [`ClicknTranslate-1.8.2-ar2-android-arm64.apk`](https://github.com/Reda6Dev/clickntranslate/releases/download/v1.8.2-ar3/ClicknTranslate-1.8.2-ar2-android-arm64.apk) | يتطلب هاتفاً بمعمارية **64-bit (`arm64-v8a`)** ونظام **Android 8.0+** (نماذج LLM المحلية تتطلب **Android 13+**) |

---

## <a name="shortcuts"></a>أهم اختصارات لوحة المفاتيح (Windows)

| الإجراء | الاختصار الافتراضي |
| --- | --- |
| تحديد منطقة وترجمتها | `Ctrl+Alt+T` |
| **إعادة ترجمة آخر منطقة فوراً** | **`Ctrl+Shift+R`** |
| تحديد منطقة ونسخ نصها | `Ctrl+Alt+C` |
| ترجمة الشاشة بالكامل | `Ctrl+Alt+F` |
| الترجمة الديناميكية المستمرة للألعاب | `Ctrl+Alt+G` |
| ترجمة النص المحدد | `Ctrl+Alt+Q` |
| ترجمة واستبدال النص المحدد | `Ctrl+Shift+Q` |
| إظهار / إخفاء النافذة الرئيسية | `Ctrl+Shift+Space` |

---

## <a name="build"></a>التشغيل والبناء من الكود المصدري

يتطلب Python 3.12 على نظام ويندوز:

```powershell
git clone https://github.com/Reda6Dev/clickntranslate.git
cd clickntranslate
py -3.12 -m venv .venv
.venv\Scripts\pip install -r tools\requirements\windows.txt pyinstaller
.venv\Scripts\python src\main.py
```

لبناء النسخة المحمولة `.exe`:

```powershell
.venv\Scripts\pyinstaller tools\packaging\ClicknTranslate.spec --clean --noconfirm
```

---

## <a name="credits"></a>الحقوق والترخيص

- المشروع الأصلي: [jabrailkhalil/clickntranslate](https://github.com/jabrailkhalil/clickntranslate) للمطور **jabrailkhalil**.
- تطوير وتخصيص النسخة العربية للألعاب ومحرك Godot: **Reda6Dev (2026)**.
- هذا المشروع مرخّص بموجب رخصة البرمجيات الحرة **GNU General Public License v3.0 (GPLv3)** — راجع ملف [LICENSE](LICENSE) للتفاصيل الكاملة.

</div>
