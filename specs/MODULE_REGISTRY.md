# Module Registry

Inventory of all **custom** Odoo modules under `custom_addons/`.

Standard Odoo modules are not listed here unless customized via a dedicated custom module.

## Registry

| Technical name | Display name | Status | Version | Depends on | Spec |
|----------------|--------------|--------|---------|------------|------|
| `asas_account_base` | ASAS Accounting Base | in_progress (Phase 1A) | 1.0.0 | `account` | [modules/asas_account_base.md](modules/asas_account_base.md) |
| `asas_analytic_accounting` | ASAS Analytic Accounting | planned | — | `asas_account_base`, `analytic`, `project` (proposed) | roadmap |
| `asas_account_reports` | ASAS Accounting Reports | planned | — | `asas_account_base` (proposed) | roadmap |
| `asas_cash_bank` | ASAS Cash & Bank | planned (conditional) | — | `asas_account_base` | roadmap — defer until UX trial |
| `asas_expenses` | ASAS Expenses | planned (optional/thin) | — | `hr_expense`, `asas_account_base` | roadmap |
| `asas_employee_advances` | ASAS Employee Advances | planned | — | `asas_account_base`, `hr` | roadmap |
| `asas_payroll_accounting` | ASAS Payroll Accounting | planned | — | `asas_account_base` + future payroll | roadmap |
| `asas_asset_management` | ASAS Asset Management | planned | — | `asas_account_base` | roadmap |
| `asas_budget_management` | ASAS Budget Management | planned | — | `asas_analytic_accounting` | roadmap |
| `asas_financial_dashboard` | ASAS Financial Dashboard | planned | — | reports + analytic | roadmap |

`asas_account_base` is installable under `custom_addons/asas_account_base/` (Phase 1A). Other rows remain **planned**.

## Standard Community Modules Relied On (not custom)

| Technical name | Role for ASAS accounting |
|----------------|--------------------------|
| `account` | Double-entry engine, invoices, bills, payments, journals, taxes |
| `analytic` | Analytic plans/accounts/lines |
| `account_payment` | Portal / provider payments bridge |
| `contacts` | Partner directory UI |
| `hr` | Employees, departments |
| `hr_expense` | Employee expenses → accounting |
| `project` / `project_account` | Project ↔ analytic / profitability hooks |

## How to Register a Module

When a custom module is created or significantly changed:

1. Add/update a row in the table above (status → `in_progress` / `implemented`).
2. Create or update `modules/<technical_name>.md`.
3. Update `CHANGELOG.md`.
4. Update `DATA_MODELS.md` / `BUSINESS_WORKFLOWS.md` if applicable.
5. Ensure `__manifest__.py` name/version/depends match the registry.

## Status Values

- `planned` — module folder or design exists; not installable/complete
- `in_progress` — installable but incomplete
- `implemented` — production-intended feature set present in code
- `deprecated` — do not use for new work
