# F01 — BNK1 outstanding fallback + عميل تجريبي (Build + Learn)

**Feature:** F01  
**Date:** 2026-11-29  
**DB:** `odoo_daftar_learn` فقط  
**`odoo_20`:** لم تُلمس (تحقق: 0 شريك بهذا الاسم على الحي)  
**Raw:** `custom_addons/backups/f01_learn_bnk1/20261129/`

---

## 1) ماذا فحصنا في Odoo 20؟

على دفتر **BNK1** أسطر الدفع Manual كانت `payment_account_id = NULL`.

هل هذا خطأ؟ **لا — على Community.**

من كود Odoo:

1. الحقل المحسوب `outstanding_account_id` يأخذ أولاً من `payment_method_line.payment_account_id`.
2. عند **إنشاء دفعة** في Community (`_get_invoice_in_payment_state() == 'paid'` وليس `in_payment`)، إذا كان الحقل فارغاً يستدعي `_get_outstanding_account()`:
   - وارد (inbound) → xmlid `account_journal_payment_debit_account_id` → عندنا **101403 Outstanding Receipts**
   - صادر (outbound) → xmlid `account_journal_payment_credit_account_id` → عندنا **101404 Outstanding Payments**
3. إن لم يوجد xmlid، احتياطي أخير: `company.transfer_account_id` (101701).

تحققنا على الملعب:

| فحص | نتيجة |
|-----|--------|
| موديول `account` | installed |
| `account_accountant` | **غير موجود** (Community) |
| `_get_invoice_in_payment_state()` | **`paid`** |
| xmlid وارد | id=49 → **101403** |
| xmlid صادر | id=50 → **101404** |

**القرار:** الربط الصريح على أسطر BNK1 **غير مطلوب** الآن. تركنا `payment_account_id` فارغاً عمداً (الـ fallback الأصلي يشتغل).

---

## 2) قبل / بعد — BNK1

| بند | قبل | بعد |
|-----|-----|-----|
| default account | 101401 Bank | 101401 Bank (بدون تغيير) |
| suspense | 101402 | 101402 (بدون تغيير) |
| Manual inbound `payment_account_id` | NULL | NULL (متعمد) |
| Manual outbound `payment_account_id` | NULL | NULL (متعمد) |
| حسابات جديدة | — | **لا** |

---

## 3) العميل التجريبي

| بند | قيمة |
|-----|------|
| الاسم | **Daftar Test Customer** |
| id | 6 |
| `is_company` | True |
| `customer_rank` | 1 |
| ذمم مدينة | **121000** (ORM) — خاصية الشريك فارغة في DB فوراث من افتراضي الشركة `ir_default` → نفس 121000 |
| ذمم دائنة | **211000** بنفس آلية الافتراضي |
| قيود / دفعات أُنشئت؟ | **0 / 0** |

---

## 4) نتيجة الاختبار

| اختبار | حكم |
|--------|-----|
| Community fallback → 101403/101404 عبر xmlid | PASS |
| عدم كتابة PML لأن الربط غير لازم | PASS |
| إنشاء العميل على `odoo_daftar_learn` فقط | PASS |
| receivable = 121000 | PASS |
| لا فواتير/قيود/دفعات/ضرائب | PASS |
| `odoo_20` بلا شريك Daftar Test Customer | PASS |

---

## 5) ماذا تتعلم من هالخطوة؟

- **NULL على outstanding في الواجهة ≠ عطل** على Community؛ Odoo يكمّل من xmlids وقت إنشاء الدفعة.
- لو ثبتّ لاحقاً Enterprise Accounting (`in_payment`)، وقتها **يصير** الربط الصريح على 101403/101404 مطلوباً لسلوك القيود المتوقع.
- العميل يحتاج حساب ذمم (`121000`) حتى الفاتورة تعرف «على أي درج» تسجّل دينه.

---

## 6) التالي (عندما توافق)

أول دورة تجريبية: فاتورة USD **بدون ضريبة** للعميل التجريبي — ما زلنا لم ننفّذها.
