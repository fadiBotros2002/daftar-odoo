# daftar_payroll_accounting

## A. Module Overview

- **Technical name**: `daftar_payroll_accounting`
- **Display name**: الرواتب المبسطة — الدفتر
- **Business purpose**: مسير رواتب شهري مبسّط (استحقاق ثم دفع) عبر `account.move` بدون Enterprise `hr_payroll` وبدون معدلات قانونية مخترعة.
- **Current status**: `implemented` (DEV MVP subset of F08 — 2026-12-02)
- **Version**: 20.0.1.0.0
- **Dependencies**: `account`, `hr`, `mail`, `daftar_accounting_ui`, `daftar_employee_advances`
- **Related**: full F08 design for Pay-Split / statutory later
- **Do not**: `daftar_account_base`; Enterprise `hr_payroll*`

Full design: [../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) (ADR-016).

## B. Business Scenarios

### Monthly simple run
- **Actors**: مستخدم/مدير رواتب مبسطة
- **Steps**: موظفون بأجور Daftar → مسير → توليد → استحقاق → دفع
- **Expected**: 630000 / 230000؛ خصم سلفة يصفّر 111500 دون مصروف مزدوج
- **Exceptions**: تكرار شهر/موظف مرفوض؛ صافي سالب مرفوض

## C. Technical Architecture

- **Models**: `daftar.payroll.run`, `daftar.payroll.run.line`; fields on `hr.employee` (`daftar_basic_salary` …)
- **Groups**: `group_daftar_payroll_user`, `group_daftar_payroll_manager` (`res.groups.privilege`)
- **GL**: **630000**, **230000**, **111500** (recoveries)
- **Menus**: الدفتر → الرواتب المبسطة

## D. Implemented Features

| Feature | Status |
|---------|--------|
| Design documentation | `design` (2026-11-26) |
| Simple monthly run + ACL | **`implemented`** (2026-12-02) |
| Advance recovery bridge | **`implemented`** |
| Statutory / Pay-Split / timesheets | `planned` (خارج الحزمة) |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-11-26 | Spec at design | Phase 1 | design docs |
| 2026-12-02 | MVP installed; 16-test suite PASS with siblings | توسيع MVP | `daftar_payroll_accounting/**` |
