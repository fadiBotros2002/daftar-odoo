# F04 — Apps category upgrade: ASAS Custom Modules

**Date:** 2026-11-29  
**DB:** `odoo_20` only  
**Command:** `odoo-bin -c odoo20.conf -d odoo_20 -u asas_accounting_ui --stop-after-init`  
**Agent-created invoices:** none  
**Accounting data mutated:** no

---

## 1) Manifest check (before upgrade)

| بند | قيمة |
|-----|------|
| `category` | **ASAS Custom Modules** |
| `application` | **True** (قائمة ASAS Accounting) |
| `version` | **20.0.1.3.0** |

---

## 2) Backup قبل التحديث

| بند | قيمة |
|-----|------|
| backup_id | **20261129_153558** |
| path | `custom_addons/backups/dev/20261129_153558/` |
| dump_bytes | 4 896 841 |
| filestore_files | 145 |
| Verify | **PASS** |

---

## 3) نتيجة `-u`

| بند | نتيجة |
|-----|--------|
| exit code | **0** |
| ERROR / Traceback (Odoo) | **لا** (تحذير `markdown2` غير حرج فقط) |
| module loaded | `asas_accounting_ui` views reloaded |

Logs: `upgrade_asas_accounting_ui.log`, `post_upgrade_verify.txt` تحت مجلد النسخة.

---

## 4) تحقق التصنيف بعد التحديث

| بند | نتيجة |
|-----|--------|
| `ir.module.category` name | **ASAS Custom Modules** (id=**87**) |
| `asas_accounting_ui.category_id` | **87** |
| modules in category | **1** (`asas_accounting_ui`) |
| `application` | **true** |
| `latest_version` | **20.0.1.3.0** |
| UI-3 `special=save` in view | **yes** |

---

## 5) بيانات محاسبية (قبل = بعد)

| مقياس | بعد |
|--------|-----|
| `account_move` | **1** (draft `out_invoice` 500.00, id=1) |
| `account_payment` | **0** |
| `account_account` | **50** |

---

## 6) كيف تشاهد التصنيف في Apps

1. شغّل Odoo على `http://localhost:8069`.
2. Apps → أزل فلتر **Apps** إن لزم أو افتح قائمة التطبيقات.
3. في لوحة التصنيفات الجانبية اختر **ASAS Custom Modules**.
4. يظهر **ASAS Accounting UI**.

حالة الاختبار التقني: **PASS** — تجربة المالك البصرية في Apps: بانتظار تأكيد المالك.
