# F00 — تمرين نسخ/استعادة (قاعدة تجريبية فقط)

**Feature:** F00 / DOC-BK-1 (جزئي)  
**Date:** 2026-11-28  
**Owner permission:** «موافق — تمرين نسخ على قاعدة تجريبية فقط»  
**Result:** **PASS** (قاعدة بيانات + filestore لاحقاً في نفس المجلد — اكتمل 2026-11-28)  

---

## ماذا حدث بالضبط؟ (بلغة واضحة)

| خطوة | ماذا عملنا | على أي قاعدة |
|------|------------|--------------|
| 1 | أنشأنا مجلد نسخ محلي | `custom_addons/backups/f00_drill/20261128_161903/` |
| 2 | أنشأنا قاعدتين تجريبيتين فارغتين بنفس collation | `odoo_f00_drill` و `odoo_f00_drill_b` |
| 3 | أخذنا نسخة قراءة فقط من البيانات الحية | **قراءة** `odoo_20` → ملف `odoo_20_source.dump` |
| 4 | استعدنا النسخة إلى قاعدة تجريبية | **كتابة** `odoo_f00_drill` فقط |
| 5 | أخذنا نسخة من التجريبية (مجموعة مترابطة) | `odoo_f00_drill_paired.dump` |
| 6 | استعدنا النسخة المترابطة إلى تجريبية ثانية | **كتابة** `odoo_f00_drill_b` فقط |
| 7 | قارنّا عدد الموديولات | الثلاثة = **684** |

**لم نعدّل `odoo_20`.** لم نحدّث بياناتها ولم نكتب عليها.

---

## نتائج التحقق

| فحص | نتيجة |
|-----|--------|
| `pg_dump` لـ `odoo_20` | exit 0 (~0.7s، ~4.6 MB) |
| `pg_restore --list` | TOC ~8019 سطر |
| استعادة → `odoo_f00_drill` | exit 0 (~3.7s) |
| استعادة → `odoo_f00_drill_b` | exit 0 (~3.8s) |
| `ir_module_module` count | `odoo_20` = `odoo_f00_drill` = `odoo_f00_drill_b` = **684** |
| Filestore نسخة كاملة | **PASS** — 147→147 ملف؛ عيّنات `store_fname` 5/5 موجودة في النسخة |
| سكربت نسخ مقترن | `scripts/backup-odoo.bat` — تشغيل ناجح |

Filestore المصدر: `data_dir/filestore/odoo_20` → نسخة داخل مجلد التمرين `filestore_odoo_20/` + `PAIR_MANIFEST.txt`.

---

## ما الذي ما زال مفتوحاً؟ (إنتاج فقط)

| بند | ملاحظة |
|-----|--------|
| تشفير النسخ / نسخة offsite | INFRA-OFFSITE-1 |
| RPO / RTO / استضافة إنتاج | قرارات إدارة — انظر `F00_COMPLETION.md` |
| تنظيف القواعد التجريبية | اختياري: حذف `odoo_f00_drill*` |

---

## Evidence paths

- هذا الملف  
- `custom_addons/backups/f00_drill/20261128_161903/` (محلي؛ مُستثنى من Git عبر `backups/`)  
- `PROJECT_CONTROL.md` / `FEATURE_PROGRESS.md`

## كيفية حذف القواعد التجريبية لاحقاً (اختياري)

```sql
DROP DATABASE IF EXISTS odoo_f00_drill;
DROP DATABASE IF EXISTS odoo_f00_drill_b;
```
