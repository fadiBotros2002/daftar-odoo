# F04-UI-5 — تحسين قائمة فواتير العملاء + إصلاح تركيبة العرض

**Status:** upgraded on `odoo_20` (hotfix applied)  
**Target:** `action_asas_customer_invoice` (`account.move` out invoices)  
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

- `asas_accounting_ui/views/account_move_views.xml`
- `asas_accounting_ui/static/src/scss/asas_invoice_form.scss`
- `asas_accounting_ui/__manifest__.py` (version: `20.0.1.7.1`)

## Hotfix بعد اختبار الواجهة

- السبب المرجح لخطأ الشكل: تركيبة Kanban كانت تحتوي تعبيرًا ديناميكيًا غير ضروري في البطاقة (`t-att-title`) مع تهيئة `quick_create` غير بوليانية.
- الإصلاح المنفذ:
  - إزالة `t-att-title="record.partner_id.value"` من سطر اسم العميل.
  - اعتماد `quick_create="false"` بدل القيمة الرقمية.
- نتيجة التحديث:
  - ترقية الموديول إلى `20.0.1.7.1` على `odoo_20`.
  - سجل التحديث بدون `ERROR` أو `Traceback`.
  - ثبات البيانات: فاتورتا 500 و30 USD كما هما، وعدادات القيود/الدفعات/الحسابات بلا تغيير.

## ملاحظات أمان التنفيذ

- تم أخذ backup جديد قبل التحديث: `20261129_163759`.
- لا توجد فواتير جديدة منشأة.
- لا بدء لأي UI لاحق تلقائيًا.
