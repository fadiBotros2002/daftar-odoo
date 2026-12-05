# F04-UI-3 — مراجعة كود تحسين UX (قبل التحديث على DB)

**Status:** كود جاهز — **لم يُحدَّث** على `odoo_20` بعد.  
**Version:** `20.0.1.1.0` → **`20.0.1.2.0`**  
**Stack:** XML + SCSS فقط (بدون OWL/JS)

## لماذا بدون JS؟

زر الحفظ يستخدم آلية Odoo الأصلية `special="save"` (نفس مسار الحفظ القياسي، مع تحقق النموذج).

## الملفات

| ملف | التعديل |
|-----|---------|
| `views/account_move_views.xml` | زر **حفظ كمسودة** في الهيدر؛ رسالة أقصر؛ placeholders أوضح؛ statusbar draft |
| `static/src/scss/daftar_invoice_form.scss` | تقليل ارتفاع جدول البنود؛ إبراز حقول الإدخال؛ تناسق RTL/`text-align: start` |
| `__manifest__.py` | إصدار 20.0.1.2.0 |

## يغطي backlog

1. زر واضح «حفظ كمسودة» ✓  
2. تقليل ارتفاع جدول البنود الفارغ ✓ (CSS)  
3. وضوح حقول New ✓  
4. اختصار رسالة المسودة ✓  
5. تناسق عربي/RTL ✓ (logical CSS + start align)

## بعد موافقتك فقط

1. `scripts\backup-odoo.bat`  
2. `-u daftar_accounting_ui` على `odoo_20`  
3. اختبارك اليدوي  

لا تُعلَّم **TESTED** قبل تجربتك.
