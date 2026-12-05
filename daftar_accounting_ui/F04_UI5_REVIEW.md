# F04-UI-5 — تحسين قائمة فواتير العملاء + إصلاحات العرض

**Status:** upgraded on `odoo_20` (**20.0.1.7.2** — SCSS compile fix)  
**Target:** `action_daftar_customer_invoice` (`account.move` out invoices)  
**Approach:** XML + SCSS only (no OWL/JS, no core changes)

## المطلوب وما نُفّذ

1. **RTL cards order**
   - فرض اتجاه RTL على شبكة Kanban renderer.
   - تحسين ترتيب محتوى البطاقة ليظهر من اليمين لليسار بشكل ثابت.

2. **Responsive distribution**
   - الحفاظ على `auto-fill` مع `minmax` لملء عرض الشاشة.
   - ضبط تجاوب إضافي للشاشات الأصغر.

3. **Customer / amount / date / state clarity**
   - إبراز اسم العميل بخط أوضح مع `ellipsis` للأسماء الطويلة.
   - تكبير مظهر المبلغ النهائي في البطاقة.
   - الإبقاء على التاريخ والحالة كبينات سريعة واضحة.

4. **Search bar and action buttons**
   - تحسين إطار شريط البحث وحجمه وارتفاع الإدخال.
   - تحسين شكل أزرار الإجراءات/التبديل/جديد ضمن control panel.

5. **Disable confusing Kanban quick add**
   - إضافة `quick_create="false"` في kanban view لتعطيل الإضافة السريعة المربكة.
   - الإبقاء على `create="1"` للحفاظ على زر **جديد**.

6. **Keep List + Kanban**
   - لم يتغير `view_mode=kanban,list,form`.
   - لا تعديل على منطق المحاسبة أو محرك الفواتير.

## الملفات المتأثرة

- `daftar_accounting_ui/views/account_move_views.xml`
- `daftar_accounting_ui/static/src/scss/daftar_invoice_form.scss`
- `daftar_accounting_ui/__manifest__.py` (version: `20.0.1.7.2`)

## Hotfix Kanban (20.0.1.7.1)

- السبب المرجح الأولي لخطأ الشكل: تركيبة Kanban كانت تحتوي تعبيرًا ديناميكيًا غير ضروري في البطاقة (`t-att-title`) مع تهيئة `quick_create` غير بوليانية.
- الإصلاح المنفذ:
  - إزالة `t-att-title="record.partner_id.value"` من سطر اسم العميل.
  - اعتماد `quick_create="false"` بدل القيمة الرقمية.
- نتيجة التحديث: ترقية إلى `20.0.1.7.1` بعد backup `20261129_163759`؛ البيانات ثابتة.

## إصلاح SCSS (20.0.1.7.2) — السبب المؤكد لـ «خطأ في الشكل»

- الرسالة العربية «خطأ في الشكل / لقد فشلت تركيبة الشكل المطلوبة» = ترجمة **Style error / The style compilation failed** من `scss_error_dialog.js`، وليست فشل تركيبة `ir.ui.view`.
- الجذر: في `daftar_invoice_form.scss` السطر الخاص بشريط البحث:
  - قبل: `min-inline-size: min(100%, 28rem);`
  - libsass **0.22.0** يعامل `min()` كدالة Sass ويرفض خلط `%` مع `rem` → `Internal Error: Incompatible units: 'rem' and '%'.`
  - الخطأ حُفظ داخل مرفقات `web.assets_web` / RTL.
- الإصلاح (سطر واحد فقط):
  - بعد: `min-inline-size: #{"min(100%, 28rem)"};`
- مراجعة دوال مشابهة في نفس الملف:
  - `clamp(...)` — يمر مع libsass.
  - `minmax(...)` داخل `grid-template-columns` — يمر مع libsass.
- اختبار تجميع مسبق (ملف كامل، libsass 0.22.0): **PASS**؛ الناتج يحتوي CSS `min(100%, 28rem)` بدون خطأ.
- تحديث DB بعد backup **`20261130_112456`**: `-u daftar_accounting_ui` → version **`20.0.1.7.2`**, exit 0.
- إعادة بناء الأصول: `web.assets_web` LTR + RTL (+ print) بدون `css_error_message` / بدون `Incompatible units`؛ قواعد `o_daftar_invoice_kanban` موجودة.
- ثبات البيانات: فاتورتا 500 و30 USD، `account_move=2`, `account_payment=0`, `account_account=50`.
- لا تعديل XML/Views/محاسبة؛ لا بدء F04-UI-6.

## ملاحظات أمان التنفيذ

- backup قبل الترقية: `20261130_112456`.
- لا توجد فواتير جديدة منشأة.
- **اختبار بصري 2026-11-30 (وكيل + واجهة حيّة):** `action-589` Kanban + List + Form `/1` — **PASS**؛ لا «خطأ في الشكل»؛ لا بدء UI-6.
