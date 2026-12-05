# F04-UI-2 — تحديث `daftar_accounting_ui` على `odoo_20`

**Date:** 2026-11-29  
**DB:** `odoo_20` only  
**Command:** `odoo-bin -c odoo20.conf -d odoo_20 -u daftar_accounting_ui --stop-after-init`  
**Agent-created invoices:** none

---

## 1) Backup قبل التحديث

| بند | قيمة |
|-----|------|
| backup_id | **20261129_151259** |
| path | `custom_addons/backups/dev/20261129_151259/` |
| dump_bytes | 4 891 649 |
| filestore_files | 139 |
| Verify | **PASS** |

---

## 2) قبل / بعد (بيانات موجودة)

| مقياس | قبل | بعد |
|--------|-----|-----|
| `daftar_accounting_ui` version | 20.0.1.0.0 | **20.0.1.1.0** |
| `account_move` count | 1 | **1** |
| existing move | draft `out_invoice` 500.00 | **نفسه** (id=1, draft, 500.00) |
| `account_payment` | 0 | **0** |
| `account_account` | 50 | **50** |

---

## 3) نتيجة التحديث

| بند | نتيجة |
|-----|--------|
| exit code | **0** |
| ERROR / Traceback | **لا** |
| WARNING غير حرج | `markdown2` غير مثبت |
| View يحتوي `o_daftar_draft_banner` | **نعم** (1 view) |
| SCSS في manifest → `web.assets_backend` | **نعم** |
| ملف SCSS موجود على القرص | **نعم** (`file_path` OK) |
| صفوف `ir_asset` للموديول | 0 (طبيعي في Odoo 20: أصول الـ manifest تُحمَّل من التعريف لا من جدول إلزامي) |

Logs/evidence: `upgrade_daftar_accounting_ui.log`, `post_upgrade_verify.txt` تحت مجلد النسخة.

---

## 4) حالة الاختبار

- التحديث التقني: **PASS**
- تجربة ظهور التصميم يدوياً من المالك (2026-11-29): **PASS**
  - شريط المسودة الأزرق ظاهر
  - توزيع الحقول الجديد ظاهر
  - البنود ظاهرة مباشرة
  - الإجماليات واضحة
  - فاتورة 500 USD السابقة ما زالت موجودة
- ترحيل/دفع من واجهة Daftar: **غير مختبَرين**
- F04-UI-3: **لم يبدأ** — backlog موثّق في `FEATURE_PROGRESS.md` (زر حفظ كمسودة، ارتفاع جدول البنود، وضوح New، اختصار الرسالة، RTL)

لا تُعلَّم دورة فواتير Daftar كاملة **TESTED** (ترحيل/دفع) من هذا الاختبار البصري وحده.
