# asas_office_expenses

## A. Module Overview

- **Technical name**: `asas_office_expenses`
- **Display name**: مصاريف المكتب — أساس
- **Business purpose**: تسجيل واعتماد ودفع مصاريف المكتب بواجهات عربية فوق محرك `account` الأصلي.
- **Current status**: `implemented` (DEV MVP extension 2026-12-02)
- **Version**: 20.0.1.0.0
- **Dependencies**: `account`, `mail`, `asas_accounting_ui`
- **Related**: `asas_employee_advances` (منفصل)، تقارير V1
- **Do not**: Enterprise؛ `asas_account_base`

## B. Business Scenarios

### مصروف مكتب
- **Actors**: موظف فواتير / محاسب
- **Steps**: مسودة → اعتماد (قيد استحقاق) → دفع (`account.payment`)
- **Expected**: مصروف مرة واحدة فقط؛ قائمة/فلاتر/ملخص مبالغ
- **Exceptions**: منع اعتماد/دفع مزدوج

## C. Technical Architecture

- **Models**: `asas.office.expense.type`, `asas.office.expense`
- **GL**: حساب النوع (افتراضي **614000**) + دائنون الشريك → دفع بنك/صندوق
- **Security**: مجموعات `account.group_account_invoice` / `user` / `manager`
- **Menus**: تحت محاسبة أساس → مصاريف المكتب

## D. Implemented Features

| Feature | Status |
|---------|--------|
| أنواع مصاريف قابلة للإعداد | `implemented` |
| مسودة/معتمد/مدفوع + منع ازدواج | `implemented` |
| USD/SYP via currency convert | `implemented` |
| اختبارات وحدة | `implemented` (suite PASS) |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-12-02 | Scaffold + install on `odoo_20` | توسيع MVP بطلب المالك | `asas_office_expenses/**` |
