# F04-UI-5 — تحسين قائمة فواتير العملاء (مراجعة كود فقط)

**Status:** code ready / **not DB-upgraded**  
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
   - إضافة `quick_create="0"` في kanban view لتعطيل الإضافة السريعة المربكة.
   - الإبقاء على `create="1"` للحفاظ على زر **جديد**.

6. **Keep List + Kanban**
   - لم يتغير `view_mode=kanban,list,form`.
   - لا تعديل على منطق المحاسبة أو محرك الفواتير.

## الملفات المتأثرة

- `asas_accounting_ui/views/account_move_views.xml`
- `asas_accounting_ui/static/src/scss/asas_invoice_form.scss`
- `asas_accounting_ui/__manifest__.py` (version: `20.0.1.7.0`)

## ملاحظات أمان التنفيذ

- لا يوجد تحديث قاعدة بيانات (`-u`) في هذه الخطوة.
- لا توجد فواتير جديدة منشأة.
- أي تفعيل على `odoo_20` يحتاج: backup ثم موافقة المالك.
