# F00 — Build + Learn: قاعدة التعلّم المنفصلة

**Feature:** F00  
**Date:** 2026-11-29  
**Style:** Build + Learn (خطوة واحدة)  
**Result:** **PASS**  
**Status since 2026-11-29:** **ARCHIVED lab** — do **not** use for new work; do **not** delete for now. Primary DEV DB is **`odoo_20`** (see `PROJECT_CONTROL.md`).

---

## شو يعني هالخطوة؟ (بلغة مبرمج)

Odoo يخزّن شغل الشركة داخل **قاعدة بيانات PostgreSQL**.  
إذا جرّبنا إعدادات على نفس قاعدة العمل، ممكن نفسد بيانات حقيقية.

لهيك عملنا قاعدة ثانية اسمها **`odoo_daftar_learn`** = ملعب تجارب.  
كل تجارب F01 فما بعد تصير هنا أولاً.

---

## موجود أصلاً vs اللي أضفناه

| موجود مسبقاً (ما لمسناه) | أضفناه اليوم |
|---------------------------|--------------|
| قاعدة العمل `odoo_20` | قاعدة تعلّم جديدة `odoo_daftar_learn` |
| أدوات F00 السابقة (`start-odoo`, `backup-odoo`, تمارين drill) | ملف نسخ قراءة فقط تحت `backups/f00_learn/…` |
| إعداد التشغيل اليومي `odoo20.conf` → `odoo_20` | إعداد محلي `odoo20_daftar_learn.conf` → `odoo_daftar_learn` |
| حسابات/شركة منسوخة كما هي في المصدر | لا حسابات جديدة؛ لا ضريبة؛ لا قيود |

**`odoo_20`:** قراءة فقط عبر `pg_dump`. **صفر كتابة.**

---

## خطوات التنفيذ

1. `pg_dump -Fc` من `odoo_20` → `odoo_20_readonly.source.dump` (~4.8 MB)  
2. `CREATE DATABASE odoo_daftar_learn` (نفس collation الجهاز)  
3. `pg_restore` إلى `odoo_daftar_learn`  
4. مقارنة أعداد الموديولات/الحسابات/العملة  
5. كتابة `odoo20_daftar_learn.conf` محلياً (أسرار؛ لا تُرفع لـ Git)

---

## نتيجة الاختبار

| فحص | `odoo_20` | `odoo_daftar_learn` | حكم |
|-----|-----------|-------------------|-----|
| `ir_module_module` | 684 | 684 | PASS |
| `account_account` | 50 | 50 | PASS |
| `account_move` | (0 سابقاً) | 0 | PASS |
| شركة / عملة | Daftar \| USD | Daftar \| USD | PASS |
| تعديل `odoo_20` | — | — | **لا** |

دليل الملف: `custom_addons/backups/f00_learn/20261129_learn/LEARN_MANIFEST.txt`

---

## كيف تشغّل قاعدة التعلّم؟

من جذر المشروع (بعد ما يكون `venv` جاهز):

```text
venv\Scripts\python.exe odoo-bin -c odoo20_daftar_learn.conf
```

أو عدّل مؤقتاً سكربت التشغيل ليشير لهذا الملف — **لا تغيّر `odoo20.conf` الافتراضي** إلا إذا قصدت فتح العمل الحي.

---

## كيف تتراجع؟

```sql
DROP DATABASE IF EXISTS odoo_daftar_learn;
```

واحذف إن رغبت: `odoo20_daftar_learn.conf` ومجلد `backups/f00_learn/…`.

---

## ماذا لم نفعل (عمداً)

- لا F01 (حسابات جديدة / يوميات / ضريبة)  
- لا حذف قواعد drill القديمة  
- لا قرارات إنتاج (استضافة / RPO)  
- لا نسخ filestore كامل لهذه الخطوة (الخطوة كانت DB فقط)

---

## الخطوة التالية (عندما تقول كمل)

إما تنظيف قواعد `odoo_f00_drill*` القديمة، أو بدء F01 على **`odoo_daftar_learn` فقط**.  
لن ننتقل تلقائياً.
