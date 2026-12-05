# مراجعة — تصنيف Apps: Daftar

**Status:** **مُحدَّث على `odoo_20`** (2026-11-29) — category id=87.  
**Version:** **20.0.1.3.0**  
**Module:** `daftar_accounting_ui`  
**Evidence:** `specs/05-infrastructure/F04_APPS_CATEGORY_UPGRADE.md`

---

## كيف يعمل التصنيف في Odoo 20؟

1. في `__manifest__.py` الحقل **`category`** نص مسار (مثال: `Accounting/Accounting` أو `Daftar`).
2. عند تثبيت/تحديث الموديول، Odoo يستدعي `_update_category` → يقسم النص على `/` → ينشئ/يربط سجلات **`ir.module.category`**.
3. شاشة **Apps** فيها search panel على `category_id`؛ الضغط على التصنيف يفلتر الموديولات تحته.

لا حاجة لتعديل Core ولا لملف XML وهمي للتصنيف: النص في الـ manifest يكفي، وOdoo ينشئ التصنيف تلقائياً عند `-u` / تحديث قائمة التطبيقات.

---

## التعديل المقترح (مُنفَّذ في الكود)

```python
'category': 'Daftar',
'application': True,  # بقي كما هو بعد التقييم
```

**إعادة الاستخدام:** أي موديول مستقبلي `daftar_*` يضع نفس السطر  
`'category': 'Daftar'`  
فيظهر في نفس فلتر Apps.

---

## الفرق: `category` vs `application`

| الحقل | المعنى | أثره |
|--------|--------|------|
| **`category`** | تصنيف في شاشة Apps / search panel | تجميع الموديولات تحت اسم مشترك (مثل Daftar) |
| **`application`** | هل الموديول «تطبيق» رئيسي؟ | يؤثر على عرض Apps كـ app؛ غالباً يترافق مع قائمة جذر في الواجهة |

### تقييم `application` لهذا الموديول

- الحالي كان **`True`** مسبقاً.
- مناسب الإبقاء عليه **True**: الموديول يعرض قائمة تطبيق مستقلة **Daftar Accounting** (واجهة رئيسية للمستخدم)، وليس مجرد مكتبة تقنية صامتة.
- **لم نُفعّل** `application=True` من حالة False؛ فقط وثّقنا أن الإبقاء صحيح.

---

## ما لم نفعله

- لا تعديل على موديولات Odoo الأصلية  
- لا موديولات وهمية  
- لا فواتير / بيانات محاسبية أثناء التحديث  

تم: backup `20261129_153558` + `-u daftar_accounting_ui` — التصنيف ظاهر في `ir.module.category`.
