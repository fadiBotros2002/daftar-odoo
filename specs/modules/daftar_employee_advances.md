# daftar_employee_advances

## A. Module Overview

- **Technical name**: `daftar_employee_advances`
- **Display name**: سلف الموظفين — الدفتر
- **Business purpose**: إدارة سلف الراتب/المصروف المبسطة: طلب → اعتماد → صرف على **111500** → تسوية نقدية أو خصم راتب — دون اعتبار الصرف مصروف رواتب.
- **Current status**: `implemented` (DEV MVP subset of F05 — 2026-12-02)
- **Version**: 20.0.1.0.0
- **Dependencies**: `account`, `hr`, `mail`, `daftar_accounting_ui`
- **Related**: `daftar_payroll_accounting` (خصم عند الاستحقاق)
- **Do not depend on / restore**: `daftar_account_base` (ADR-010)

Full design: [../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md) (ADR-013).  
**Out of this MVP:** supplier/customer commercial advances; full `hr_expense` settlement path; ADV-LEGAL-1 caps.

## B. Business Scenarios

### Scenario: Salary advance (ADV-A simplified)
- **Actors**: محاسب / خزينة
- **Steps**: مسودة → اعتماد → صرف (Dr 111500 / Cr سيولة) → تسوية نقدية أو عبر مسير الرواتب
- **Expected**: ذمة مفتوحة حتى التسوية؛ لا مصروف عند الصرف
- **Exceptions**: منع صرف/تسوية مزدوجة؛ لا تجاوز المتبقي

## C. Technical Architecture

- **Models**: `daftar.employee.advance`, `daftar.employee.advance.settlement`, wizard `daftar.employee.advance.settle.wizard`
- **GL**: **111500**; liquidity from payment journal; settlements create/reconcile moves
- **Security**: `account.group_account_invoice` + `hr.group_hr_user` (قراءة/كتابة تشغيلية)
- **Menus**: الدفتر → سلف الموظفين

## D. Implemented Features

| Feature | Status |
|---------|--------|
| Design documentation | `design` (2026-11-26) |
| Installable MVP lifecycle | **`implemented`** (2026-12-02) |
| Payroll deduction bridge | **`implemented`** عبر `daftar_payroll_accounting` |
| Full expense-advance ↔ `hr_expense` | `planned` (خارج الحزمة) |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-11-26 | Module spec created at `design` | Phase 1 foundation | design docs |
| 2026-12-02 | MVP code installed on `odoo_20`; tests PASS | توسيع MVP | `daftar_employee_advances/**` |
