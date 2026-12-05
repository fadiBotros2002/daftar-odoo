# Module Registry

Inventory of all **custom** Odoo modules under `custom_addons/`.

Standard Odoo modules are not listed here unless customized via a dedicated custom module.

## Current reality (2026-12-02)

- Installable on **`odoo_20`**: security, analytic, accounting UI, reports, **`asas_office_expenses`**, **`asas_employee_advances`**, **`asas_payroll_accounting`** (+ `hr`).
- Feature IDs: [FEATURE_INDEX.md](../FEATURE_INDEX.md). DEV DB: **`odoo_20`**.
- `asas_account_base` was **intentionally deleted** and **must not be restored**.
- Other domain modules remain design-only unless listed below as in_progress/implemented.

## Registry

| Technical name | Display name | Status | Version | Depends on | Spec |
|----------------|--------------|--------|---------|------------|------|
| `asas_accounting_ui` | محاسبة أساس | **in_progress** (MVP V1 → 20.0.3.0.0) | 20.0.3.0.0 | `account`, `asas_account_reports` | [modules/asas_accounting_ui.md](../modules/asas_accounting_ui.md), [MVP_V1_SCOPE.md](../03-accounting/MVP_V1_SCOPE.md) |
| `asas_account_base` | ASAS Accounting Base | **deprecated** (intentionally deleted; do not restore) | — | — | [modules/asas_account_base.md](../modules/asas_account_base.md) |
| `asas_security_access` | ASAS Security Access | **implemented** (DEV on `odoo_20`) | 20.0.1.1.0 | `account`, `mail` | [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md), [modules/asas_security_access.md](../modules/asas_security_access.md), [F02_DEV_PACKAGE.md](../04-domains/F02_DEV_PACKAGE.md), ADR-019 |
| `asas_analytic_accounting` | ASAS Analytic Accounting | **implemented** (DEV seed on `odoo_20`) | 20.0.1.0.0 | `analytic`, `account`, `project` | [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md), [modules/asas_analytic_accounting.md](../modules/asas_analytic_accounting.md), [F03_STEP2_DEPARTMENTS_SEED.md](../03-accounting/F03_STEP2_DEPARTMENTS_SEED.md) |
| `asas_account_reports` | تقارير أساس | **in_progress** (V1: TB/PnL/BS/Partner) | 20.0.1.0.0 | `account` | [modules/asas_account_reports.md](../modules/asas_account_reports.md), ADR-018; full design later |
| `asas_cash_bank` | ASAS Cash & Bank | planned (conditional) | — | `account` | [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md), ADR-022 — defer until P4 UX trial (TREAS-UX-1) |
| `asas_document_archive` | ASAS Document Archive | planned (conditional) | — | `base`, `mail`, `account` (proposed) | [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md), ADR-023 — native attachments first; thin checklist/retention only if DOC-MOD-1 |
| `asas_office_expenses` | مصاريف المكتب — أساس | **implemented** (DEV MVP) | 20.0.1.0.0 | `account`, `mail`, `asas_accounting_ui` | [modules/asas_office_expenses.md](../modules/asas_office_expenses.md), [MVP_V1_EXT_EXPENSES_PAYROLL_ADVANCES.md](../03-accounting/MVP_V1_EXT_EXPENSES_PAYROLL_ADVANCES.md) |
| `asas_expenses` | ASAS Expenses | planned (optional/thin; office covered by `asas_office_expenses`) | — | `hr_expense`, `account` | roadmap |
| `asas_employee_advances` | سلف الموظفين — أساس | **implemented** (DEV MVP subset F05) | 20.0.1.0.0 | `account`, `hr`, `mail`, `asas_accounting_ui` | [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md), [modules/asas_employee_advances.md](../modules/asas_employee_advances.md), ADR-013 |
| `asas_payroll_accounting` | الرواتب المبسطة — أساس | **implemented** (DEV MVP subset F08) | 20.0.1.0.0 | `account`, `hr`, `mail`, `asas_accounting_ui`, `asas_employee_advances` | [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), [modules/asas_payroll_accounting.md](../modules/asas_payroll_accounting.md), ADR-016 |
| `asas_asset_management` | ASAS Asset Management | **design** | — | `account`, `analytic`, `mail` (+ optional `hr`) | [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md), [modules/asas_asset_management.md](../modules/asas_asset_management.md), ADR-014 |
| `asas_project_costing` | ASAS Project Costing | **design** (thin; after native pilot) | — | `account`, `analytic`, `project` (+ optional stock/purchase bridges) | [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md), [modules/asas_project_costing.md](../modules/asas_project_costing.md), ADR-015 |
| `asas_budget_management` | ASAS Budget Management | **design** | — | `account`, `analytic`, `mail` (+ soft purchase/project/expense; analytic seed recommended) | [BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md), [modules/asas_budget_management.md](../modules/asas_budget_management.md), ADR-017 |
| `asas_financial_dashboard` | ASAS Financial Dashboard | planned | — | reports + analytic | roadmap |

Do **not** list `asas_account_base` as a dependency of new modules.

## Standard Community Modules Relied On (not custom)

| Technical name | Role for ASAS accounting |
|----------------|--------------------------|
| `account` | Double-entry engine, invoices, bills, payments, journals, taxes |
| `analytic` | Analytic plans/accounts/lines |
| `account_payment` | Portal / provider payments bridge |
| `contacts` | Partner directory UI |
| `hr` | Employees, `hr.version` wage/contracts (no separate `hr_contract`), HR departments (org only; not analytic costing masters) | **source OK; uninstalled** |
| `hr_expense` | Employee expenses → accounting | **source OK; uninstalled** |
| `hr_attendance` / `hr_holidays` / `hr_work_entry` | Attendance / leave / work-entry inputs for payroll | **source OK; uninstalled**; **no** payslip engine |
| *(no `hr_payroll*`)* | Enterprise/Community payroll package | **absent** from this tree |
| `project` / `project_account` | Project masters ↔ Project Plan analytic; Departments plan column native on project; Analytic Items bridge (**source OK; uninstalled on `odoo_20` — KI-012**) |
| `stock` / `stock_account` | Warehouse ops + Odoo 20 valuation (periodic/perpetual; AVCO/FIFO/standard; move values — no SVL) | **source OK; uninstalled** |
| `purchase` / `purchase_stock` | PO, receipts, bills for stock | **source OK; uninstalled** |
| `project_purchase` / `project_stock` / `project_stock_account` | PO/picking ↔ project; analytic costs on picking types | **source OK; uninstalled** |
| `hr_timesheet` | Labor analytic (no payroll GL) | **source OK; uninstalled** |

## How to Register a Module

When a custom module is created or significantly changed:

1. Add/update a row in the table above (`planned` → `design` → `in_progress` → `implemented`, or `deprecated`).
2. Create or update `modules/<technical_name>.md` (except pure design docs may live at specs root until scaffolded).
3. Update `CHANGELOG.md`.
4. Update `DATA_MODELS.md` / `BUSINESS_WORKFLOWS.md` if applicable.
5. Ensure `__manifest__.py` name/version/depends match the registry.

## Status Values

| Status | Meaning |
|--------|---------|
| `planned` | Agreed intent; not implemented in code |
| `design` | Architecture/workflows documented; **no** installable module folder |
| `in_progress` | Installable but incomplete |
| `implemented` | Production-intended feature set present in code |
| `deprecated` | Removed or must not be extended/restored |
