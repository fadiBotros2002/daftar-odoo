# asas_employee_advances

## A. Module Overview

- **Technical name**: `asas_employee_advances`
- **Display name**: ASAS Employee Advances
- **Business purpose**: Manage **salary advances** and **employee expense advances** (request → approve → pay → settle → close) with correct GL on employee receivables, without misusing vendor bills or treating advances as expenses/income at issuance.
- **Current status**: `design` (documented; **no** installable module folder)
- **Version**: n/a (not scaffolded)
- **Dependencies** (`depends` proposed): `account`, `hr` (and integration with `hr_expense` for expense-advance settlement)
- **Related modules**: optional thin `asas_expenses`; `asas_payroll_accounting` (**design**, ADR-016) for automated salary-advance recoveries; commercial supplier/customer advances remain **native** (see design doc)
- **Do not depend on / restore**: `asas_account_base` (ADR-010)

Full design: [../ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md) (ADR-013).

## B. Business Scenarios

### Scenario: Salary advance (ADV-A / WF-ACC-009-A)
- **Actors / roles**: Employee/HR requester, Approver, Payer, Accountant, Controller
- **Business requirements**: Issue cash/bank to employee; recognize **111500**; recover via authorized payroll deduction and/or repayment; support partial balances
- **Preconditions**: CoA accounts approved/loaded; employee `work_contact_id`; SoD policy
- **Steps**: Request → approve → pay → residual tracking → settle → reconcile
- **Expected results**: Open receivable until settled; no expense at issuance
- **Exceptions**: Overdue; leaver with balance; duplicate payment; legal deduction limits (ADV-LEGAL-1)

### Scenario: Expense advance (ADV-B / WF-ACC-009-B)
- **Actors / roles**: Employee, Manager, Payer, Accountant
- **Business requirements**: Issue float; employee submits `hr.expense` claims; settle expenses against advance; return unused or pay overspend via **214000**
- **Preconditions**: `hr_expense` available; analytic policy for expense lines
- **Steps**: Request → approve → pay → expenses → settle/return/overspend → close
- **Expected results**: Expenses recognized only when classified; advance cleared; analytics on expense lines
- **Exceptions**: Missing receipts; overdue; FX differences

**Out of scope for this module:** supplier advances (112000), customer advances (212000) — native Community + SOP.

## C. Technical Architecture

- **New models (proposed)**: `asas.employee.advance` (+ optional settlement lines)
- **Inherited**: thin `hr.expense` link field; no fork of `account.payment` / `account.move`
- **GL**: **111500** (shared for salary/expense types — ADV-GL-1); overspend **214000**; liquidity 101401/101200/101510; FX 441000/641000
- **Security**: employee own records; accountant all; approver team policy; SoD checks where enforceable
- **No Enterprise**: no `hr_payroll`, no Approvals app

## D. Implemented Features

| Feature | Status |
|---------|--------|
| Design documentation | `design` (2026-11-26) |
| Installable code | **not started** |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-11-26 | Module spec created at `design`; points to advances design doc | Phase 1 foundation; registry requires per-module spec | `modules/asas_employee_advances.md`, `ADVANCES_AND_PREPAYMENTS_DESIGN.md` |
