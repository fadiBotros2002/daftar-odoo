# asas_payroll_accounting

## A. Module Overview

- **Technical name**: `asas_payroll_accounting`
- **Display name**: ASAS Payroll Accounting
- **Business purpose**: Manage ASAS payroll **runs** (calculation or import), approval, and **GL posting** of salary expenses, deductions, employer liabilities, net pay, and advance recoveries — without a second ledger and without Enterprise `hr_payroll`.
- **Current status**: `design` (documented; **no** installable module folder)
- **Version**: n/a (not scaffolded)
- **Dependencies** (`depends` proposed): `account`, `analytic`, `hr` (+ optional `hr_timesheet` for allocation keys; integration with `asas_employee_advances` when present)
- **Related modules**: `asas_employee_advances` (recoveries); thin `asas_project_costing` (labor reconcile views later); native `hr_expense` for reimbursements (not payroll)
- **Do not depend on / restore**: `asas_account_base` (ADR-010); do **not** depend on Enterprise `hr_payroll*`

Full design: [../PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) (ADR-016).

## B. Business Scenarios

### Scenario: Monthly payroll post & pay (WF-ACC-011)
- **Actors / roles**: Payroll officer, HR approver, Finance approver, Treasury, Controller
- **Business requirements**: Collect inputs → calculate/import → approve → post balanced moves → pay net → reconcile register to GL
- **Preconditions**: CoA payroll accounts approved/loaded; `hr` installed; wage versions maintained; SoD policy
- **Steps**: See design §3.C
- **Expected results**: Expenses on **630000**/**512000**/**612100**; liabilities **230000**/**230100**/**230200**; payments clear net; audit link run→move
- **Exceptions**: Missing timesheets; statutory rates unknown; negative net; FX on SYP pay

### Scenario: Salary advance recovery
- **Actors / roles**: Payroll + Advances
- **Business requirements**: Authorized deduction clears **111500** and reduces net
- **Preconditions**: `asas_employee_advances`; ADV-LEGAL-1 reviewed
- **Expected results**: No double expense; receivable reduced

### Scenario: Project labor split
- **Actors / roles**: Payroll finance, PM (read analytic)
- **Business requirements**: Pay-Split or Pay-Reclass without duplicating expense vs timesheet analytic
- **Expected results**: Total GL expense = payroll cost; analytic timesheets remain estimates unless policy says otherwise

## C. Technical Architecture

- **New models (proposed)**: `asas.payroll.period`, `asas.payroll.run`, `asas.payroll.run.line`, `asas.payroll.structure`(+ lines), optional inputs/allocation, payment wizard
- **Inherited**: thin links on `account.move`, optional `hr.employee`/`hr.version`; consume advances
- **Layering**: calculation/import **separate** from GL posting service
- **GL**: **630000**, **512000**, **612100**, **230000**, **230100**, **230200**, **111500**, liquidity, FX
- **Security**: custom payroll groups + native HR manager for wage; SoD
- **No Enterprise payroll**

## D. Implemented Features

| Feature | Status |
|---------|--------|
| Design documentation | `design` (2026-11-26) |
| Installable code | **not started** |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-11-26 | Module spec created at `design`; points to payroll design doc | Phase 1 foundation; registry requires per-module spec | `modules/asas_payroll_accounting.md`, `PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md` |
