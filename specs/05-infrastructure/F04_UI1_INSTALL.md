# F04-UI-1 — تثبيت `daftar_accounting_ui` على `odoo_20`

**Date:** 2026-11-29  
**DB:** `odoo_20` only  
**`odoo_daftar_learn`:** unused  
**Owner invoices created by agent:** **no**

---

## 1) Backup قبل التثبيت

| بند | قيمة |
|-----|------|
| backup_id | **20261129_122543** |
| path | `custom_addons/backups/dev/20261129_122543/` |
| dump | `odoo_20.dump` (~4.9 MB) |
| filestore files | **149** |
| PAIR_MANIFEST | موجود |
| Verify | **PASS** |

---

## 2) مراجعة قبل التثبيت (مختصرة)

| بند | حكم |
|-----|-----|
| depends | `account` فقط |
| domain | `[('move_type','=','out_invoice')]` — فواتير عملاء فقط |
| context | `default_move_type=out_invoice` — سجل جديد = فاتورة عميل؛ الحالة الافتراضية في Odoo = **draft** |
| صلاحيات قائمة | `account.group_account_invoice` (لا نموذج جديد → ACL أصلي) |
| زر ترحيل/دفع في نموذج Daftar | غير موجود |
| تعديل Core | لا |

---

## 3) نتيجة التثبيت

| بند | نتيجة |
|-----|--------|
| أمر | `odoo-bin -c odoo20.conf -d odoo_20 -i daftar_accounting_ui --stop-after-init` |
| exit | **0** |
| `ir_module_module.state` | **installed** / `20.0.1.0.0` |
| قوائم | `Daftar Accounting` (id=324) → `فواتير العملاء` (id=325) |
| Action | `account.move` + domain out_invoice |
| Views Daftar | 2 |
| `account_move` count بعد التثبيت | **0** (لم نُنشئ فاتورة) |
| `account_payment` count | **0** |
| ERROR/Traceback في سجل التثبيت | **لا** |
| WARNING غير حرج | `markdown2` غير مثبت؛ لا ترجمة `ar_SY` للموديول بعد |

Log: `backups/dev/20261129_122543/install_daftar_accounting_ui.log`  
SQL verify: `post_install_verify.txt`

---

## 4) ماذا يختبر المالك الآن؟

1. شغّل Odoo: `scripts\start-odoo.bat`  
2. افتح http://127.0.0.1:8069 على **`odoo_20`**  
3. قائمة **Daftar Accounting** → **فواتير العملاء**  
4. أنشئ مسودة بنفسك وتحقق أنها `account.move` / `out_invoice` / `draft`

### تحديث المالك (2026-11-29)

- فتح يدوياً: **Daftar Accounting → فواتير العملاء → جديد** — **PASS**.
- إنشاء/حفظ مسودة — **PASS**: Customer **Test Company**, Currency **USD**, Amount **500**, Tax **0**, State **draft**.
- ترحيل / دفع من الواجهة المخصصة Daftar: **غير مختبَرين** (خارج نطاق هذا الاختبار).
- ملاحظة UX: الواجهة ما زالت قريبة من تصميم Odoo الأصلي → نحتاج تبسيط تدريجي.
- لا تُعلَّم دورة فواتير Daftar كاملة **TESTED** (ترحيل/دفع) قبل اختبارات منفصلة لاحقة.
