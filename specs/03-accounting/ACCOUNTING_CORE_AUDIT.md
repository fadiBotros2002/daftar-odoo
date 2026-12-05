# Accounting Core Audit — Odoo 20 Community

**Audit date**: 2026-11-23  
**Scope**: Source-code inspection of local Odoo 20 Community (`addons/`), no runtime install, no journal posting, no database mutation.  
**Company context (audit-time wording)**: Daftar (Syria); audit text originally assumed SYP company currency and four fixed departments.  
**Superseding policy (2026-11-25)**: company currency **USD** with **SYP** transactions (ADR-008); departments/projects are **flexible** analytic dimensions ([ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md), ADR-009). Recommendations below that say “configure SYP as company currency” or “four departments in code” are **historical audit notes** — follow current ADRs.  
**`daftar_account_base`**: mentioned in audit recommendations as a proposed first module; later briefly coded then **intentionally deleted** — **do not restore** (ADR-010).  
**Method**: Manifests, models, views, security, reports, and cross-module references. Items not executed against a live UI/DB are marked **UNVERIFIED**.

---

## 1. Executive Summary

Odoo 20 Community ships a full **accounting engine** inside the `account` module (display name **Invoicing**), with analytic support in `analytic`. The engine supports chart of accounts, journal entries, invoices/bills, payments, reconciliation APIs, taxes, multi-currency, cash/bank journals, and bank statement models.

What Community **does not** ship (confirmed absent from this tree):

| Missing area | Expected Enterprise / absent module | Evidence |
|--------------|--------------------------------------|----------|
| Full accounting app UI unlock | `account_accountant` | Not present under `addons/` |
| Legal financial statements UI (P&L, BS, GL, Trial Balance, Aged) | `account_reports` | Referenced from Community but module absent; Community only loads Generic Tax Report data |
| Bank reconciliation widget | Enterprise bank recon UI | Explicit test comment in `account/tests/test_account_payment.py` |
| Fixed assets | `account_asset` (typical Enterprise) | No `account_asset*` under `addons/` |
| Budgets | `account_budget` | Settings uses `upgrade_boolean`; module absent |
| Payroll | `hr_payroll` | No `hr_payroll*` under `addons/` |
| Syria localization | `l10n_sy*` | No Syrian CoA/tax localization; nearest regional charts include `l10n_lb_account`, `l10n_jo`, `l10n_iq`, etc. |

**Critical Community nuance**: Full journal-entry menus and many accountant actions require `account.group_account_user` / `account.group_account_readonly`. With only `account` installed, Settings privileges expose **Invoicing** and **Administrator**; `group_account_user` (“Show Full Accounting Features”) exists in code but is not the default Community privilege path. Custom base module should deliberately grant accountant groups. Runtime visibility: **UNVERIFIED**.

---

## 2. Modules Inspected

### 2.1 `account` — Invoicing / Accounting Engine

| Item | Value |
|------|-------|
| Path | `addons/account/` |
| Manifest | `addons/account/__manifest__.py` |
| Display name | Invoicing |
| Depends | `base_setup`, `onboarding`, `product`, `analytic`, `portal`, `digest` |
| Application | Yes |
| License | LGPL-3 |

**Role**: Core double-entry engine, invoices/bills, payments, journals, taxes, bank statements, reconcile models, chart template loader, generic tax report definitions, invoice/payment PDF reports, invoice analysis / cashflow pivot reports.

### 2.2 `analytic` — Analytic Accounting

| Item | Value |
|------|-------|
| Path | `addons/analytic/` |
| Depends | `base`, `mail`, `uom` |
| Models | `account.analytic.plan`, `account.analytic.account`, `account.analytic.line`, `account.analytic.distribution.model`, `account.analytic.applicability` |
| Group | `analytic.group_analytic_accounting` |

Enabled via Settings boolean `group_analytic_accounting` (`addons/analytic/models/res_config_settings.py`).

### 2.3 `contacts`

| Item | Value |
|------|-------|
| Path | `addons/contacts/` |
| Depends | `base_address_extended`, `mail`, `web_hierarchy` |
| Role | Address-book UI over `res.partner`; accounting partner receivable/payable fields come from `account` inheritance on partners |

### 2.4 `hr`

| Item | Value |
|------|-------|
| Path | `addons/hr/` |
| Models of interest | `hr.employee`, `hr.department` |
| Role | Employees and departments; no payroll accounting |

### 2.5 `hr_expense`

| Item | Value |
|------|-------|
| Path | `addons/hr_expense/` |
| Depends | `account`, `web_tour`, `hr` |
| Model | `hr.expense` |
| Role | Employee expense submit → approve → create `account.move` / payment flow; uses `analytic.mixin` |

### 2.6 Related Community accounting addons present (not deep-audited)

| Module | Path | Notes |
|--------|------|-------|
| `account_payment` | `addons/account_payment/` | Portal/online payment bridge; auto_install with `account` |
| `account_debit_note` | `addons/account_debit_note/` | Debit notes |
| `account_check_printing` | `addons/account_check_printing/` | Check printing |
| `account_edi*` | `addons/account_edi*` | EDI / UBL / Peppol client pieces |
| `project_account` | `addons/project_account/` | Auto-install bridge: Analytic Items action on project + partner search context. Manifest mentions profitability sections, but **Community code does not implement** a profitability pack (verified 2026-11-25). |

### 2.7 Confirmed absent from this Community tree

- `account_accountant`
- `account_reports`
- `account_asset*`
- `account_budget*`
- `hr_payroll*`
- `l10n_sy*`

---

## 3. Core Model Verification (Odoo 20)

All of the following `_name` definitions exist in this source tree.

| Model | File | Status |
|-------|------|--------|
| `account.account` | `addons/account/models/account_account.py` | Implemented in source |
| `account.move` | `addons/account/models/account_move.py` | Implemented in source |
| `account.move.line` | `addons/account/models/account_move_line.py` | Implemented in source |
| `account.journal` | `addons/account/models/account_journal.py` | Implemented in source |
| `account.payment` | `addons/account/models/account_payment.py` | Implemented in source |
| `account.payment.register` | `addons/account/wizard/account_payment_register.py` | Implemented in source (TransientModel) |
| `account.partial.reconcile` | `addons/account/models/account_partial_reconcile.py` | Implemented in source |
| `account.full.reconcile` | `addons/account/models/account_full_reconcile.py` | Implemented in source |
| `account.tax` | `addons/account/models/account_tax.py` | Implemented in source |
| `account.analytic.account` | `addons/analytic/models/analytic_account.py` | Implemented in source |
| `account.analytic.line` | `addons/analytic/models/analytic_line.py` | Implemented in source |

### 3.1 Notable related models also present

| Model | File |
|-------|------|
| `account.bank.statement` | `addons/account/models/account_bank_statement.py` |
| `account.bank.statement.line` | `addons/account/models/account_bank_statement_line.py` |
| `account.reconcile.model` | `addons/account/models/account_reconcile_model.py` |
| `account.report` / line / column | `addons/account/models/account_report.py` |
| `account.chart.template` | `addons/account/models/chart_template.py` |
| `account.payment.term` | `addons/account/models/account_payment_term.py` |
| `account.payment.method` / `.line` | `addons/account/models/account_payment_method.py` |
| `account.invoice.report` | `addons/account/report/account_invoice_report.py` |

### 3.2 Key methods (source-verified)

| Model | Methods / behavior | Evidence |
|-------|-------------------|----------|
| `account.move` | `move_type` includes `entry`, `out_invoice`, `out_refund`, `in_invoice`, `in_refund`, `out_receipt`, `in_receipt`; `action_post`, `_post`, `action_register_payment`, `button_draft`, `js_assign_outstanding_line` | `account_move.py` |
| `account.move.line` | `reconcile()`, `remove_move_reconcile()`, `_reconcile_plan()`, `analytic_distribution` | `account_move_line.py` |
| `account.payment` | states `draft/paid/reconciled/canceled/rejected`; `action_post`, `action_validate`, `_generate_journal_entry`, `_synchronize_to_moves` | `account_payment.py` |
| `account.payment.register` | Payment registration wizard from invoices/bills | `wizard/account_payment_register.py` |
| `account.journal` | types `sale`, `purchase`, `cash`, `bank`, `credit`, `general` | `account_journal.py` |
| `account.chart.template` | `try_loading()`, `_load()`, generic CoA template `generic_coa` | `chart_template.py`, `template_generic_coa.py` |
| `account.bank.statement.line` | Creates linked `account.move`; reconciliation helpers; `action_undo_reconciliation` | `account_bank_statement_line.py` |
| `hr.expense` | `action_submit/approve/refuse/pay`; `_create_move()` posts accounting | `hr_expense/models/hr_expense.py` |

---

## 4. Security Groups (`account`)

Source: `addons/account/security/account_security.xml`

| XML ID | Name | Implies | Community privilege UI |
|--------|------|---------|------------------------|
| `group_account_invoice` | Invoicing | `base.group_user` | Yes (Accounting privilege) |
| `group_account_basic` | Basic | `group_account_invoice` | Hidden / technical (comment: visible via server action / Enterprise paths) |
| `group_account_readonly` | Show Accounting Features - Readonly | `base.group_user` | Technical |
| `group_account_user` | Show Full Accounting Features | `group_account_basic` + `group_account_readonly` | Technical; required for many accountant buttons |
| `group_account_manager` | Administrator | `group_account_invoice` only | Yes |

**Implication for Daftar**: Assigning only Administrator (`group_account_manager`) does **not** imply `group_account_user` / `group_account_readonly`. Journal Entry menu (`menu_finance_entries`) requires `group_account_readonly`. Accountant access must be configured deliberately (ADR-007). Former proposal to do this via `daftar_account_base` is obsolete — that module is **deprecated / do not restore** (ADR-010); approach remains an open foundation topic (KI-005).

ACLs: `addons/account/security/ir.access.csv` — invoicing users get CRUD on `account.move` / payments; chart/tax/journal config CRUD mostly on manager; bank statement CRUD on `group_account_basic`.

---

## 5. Menus & Community UI Surface

Source: `addons/account/views/account_menuitem.xml`

| Menu area | Group gate | Notes |
|-----------|------------|-------|
| Invoicing root | `group_account_readonly` or `group_account_invoice` | Customers / Vendors invoices & payments |
| Dashboard | `group_account_basic` | Journal kanban |
| Accounting → Journal Entries | `group_account_readonly` | Misc / general entries |
| Review → Journal Items | `group_account_readonly` | |
| Reporting | invoice + readonly | Partner / Taxes / Management / Statement folders; many child actions empty without Enterprise |
| Configuration | `group_account_manager` | CoA, taxes, journals, currencies, analytics |

**Community report actions that exist in source**:

- Invoice Analysis (`account.invoice.report`)
- Cashflow Analysis (`action_account_cashflow_analysis` on bank statement lines)
- Analytic Report (`action_analytic_reporting`)
- Invoice / payment receipt / bank statement PDF reports (`views/account_report.xml`)
- Generic Tax Report **data** (`data/account_reports_data.xml`) — interactive report runner UI for legal statements is Enterprise (`account_reports`)

Dashboard references to P&L / Aged Receivable / Aged Payable use `raise_if_not_found=False` on `account_reports.*` XML IDs (`account_journal_dashboard.py`) — absent gracefully when Enterprise not installed.

---

## 6. Currency & Localization

| Topic | Finding | Evidence |
|-------|---------|----------|
| SYP currency | Defined as `base.SYP`, inactive by default | `odoo/addons/base/data/res_currency_data.xml` |
| Multi-currency | Auto-enabled when >1 active currency (`base.group_multi_currency`) | `odoo/addons/base/models/res_currency.py` |
| Live FX rates | Enterprise upgrade flag `module_currency_rate_live` | Settings view |
| Syria CoA | **Not present** | No `l10n_sy*` |
| Generic CoA | Available (`generic_coa`); fiscal country defaults to US in template company data | `template_generic_coa.py` |
| Regional neighbor | Lebanon chart `l10n_lb_account` exists (not Syrian law) | `addons/l10n_lb_account/` |

---

## 7. Feature-by-Feature Findings

See also [ACCOUNTING_FEATURE_MATRIX.md](ACCOUNTING_FEATURE_MATRIX.md) for the compact matrix.

### 7.1 Chart of Accounts — Engine yes; Syria CoA no

- Models: `account.account`, `account.chart.template`
- UI: Configuration → Chart of Accounts (`action_account_form`)
- Requires: chart template load + accountant/manager groups for useful access
- Custom needed: Syrian (or Daftar-specific) CoA/taxes template under custom module

### 7.2 General Journal Entries — Yes (group-gated)

- `account.move` with `move_type='entry'`
- Menu under Accounting for `group_account_readonly`
- Custom: unlock groups + company journals/defaults

### 7.3–7.5 Invoices, Bills, Payments — Yes

- Customer: `out_invoice` / `out_refund`; Vendor: `in_invoice` / `in_refund`
- Payments: `account.payment` + `account.payment.register`
- Menus under Customers / Vendors for `group_account_invoice`
- PDF reports present

### 7.6 Receivables & Payables — Yes

- Account types `asset_receivable` / `liability_payable` with forced reconcile
- Partner properties `property_account_receivable_id` / `property_account_payable_id`
- Line reconciliation APIs present
- Aged reports UI: **Enterprise / missing**

### 7.7 Cash & Bank Journals — Yes

- Journal types `cash`, `bank`, `credit` (+ `sale`, `purchase`, `general`)
- Bank statements & statement lines create moves
- Internal transfer / suspense accounts on company settings

### 7.8 Multi-Currency — Yes (config)

- Currency fields on moves/lines/payments; exchange difference accounts on company
- Activate SYP (+ foreign currencies as needed); rates manual unless custom/live module

### 7.9 Taxes — Yes

- `account.tax`, repartition lines, fiscal positions, cash basis option
- Generic tax report definitions in Community; rich tax return UX may need Enterprise or custom

### 7.10 Analytic Accounting — Yes

- Plans, accounts, lines, distribution models, mixin on move lines & expenses
- Project links via `project.project.account_id` → `account.analytic.account`
- Custom: Daftar department/project plan structure and mandatory distribution rules

### 7.11 Financial Reporting — Partial

| Available in Community source | Missing (Enterprise / custom) |
|-------------------------------|-------------------------------|
| Invoice PDF, payment receipt, bank statement PDF | Balance Sheet |
| Invoice Analysis pivot | Profit & Loss |
| Cashflow Analysis | General Ledger / Trial Balance |
| Analytic Report | Aged Receivable / Aged Payable |
| Generic Tax Report data + `account.report` engine | Partner Ledger / full statement pack UI |

Custom `daftar_account_reports` recommended to implement legal/management statements on Community data.

### 7.12 Bank Reconciliation — Partial

- **Implemented**: statement models, suspense posting, reconcile models, `account.move.line.reconcile()`, payment matching fields
- **Missing**: dedicated Enterprise reconciliation widget (explicitly noted in Community tests)
- Custom `daftar_cash_bank` only if UX/process beyond manual journal/statement workflows is required

### 7.13 Fixed Assets — Not available

- No asset module in Community tree → custom `daftar_asset_management` if required

### 7.14 Employee Advances — Not available as product feature

- `hr_expense` covers reimbursable expenses, not salary advances / employee loans
- Custom `daftar_employee_advances` required for advance issue, recovery, and accounting

### 7.15 Payroll Accounting — Not available

- No `hr_payroll` in Community → payroll engine + accounting bridge both custom (or third-party later; out of scope for this audit to select)

### 7.16 Department & Project Costing — Partial

- Departments: `hr.department`
- Projects + analytic accounts: `project` + `analytic` + `project_account`
- Missing: Daftar four-department costing standards, construction job costing depth, consolidated cost reports → extend via `daftar_analytic_accounting` (+ later project modules)

---

## 8. Runtime / UI Verification Status

| Check | Status |
|-------|--------|
| Models exist in source | Verified |
| Manifests / depends | Verified |
| Security XML / ACL CSV | Verified |
| Menus / report actions in XML | Verified |
| Modules installed on local DB `odoo_20` | **UNVERIFIED** (audit did not query DB) |
| Actual menu visibility for admin user | **UNVERIFIED** |
| Chart of accounts already loaded | **UNVERIFIED** |
| Posting / payment flows end-to-end | **UNVERIFIED** (intentionally not executed) |

---

## 9. Implications for Custom Development

1. Reuse Community `account` + `analytic` engines; do not reimplement double-entry.
2. ~~First custom module must configure company (SYP), unlock accountant groups, and provide Daftar CoA/tax baseline.~~ **Update (2026-11-25):** company currency is **USD** with **SYP** transactions (ADR-008); accountant unlock and CoA/tax remain open foundation topics; do **not** restore deprecated `daftar_account_base` (ADR-010). Current Phase 1 is design-only.
3. Financial statements and aged reports are the largest Community gap for a “complete internal accounting system.”
4. Assets, budgets, employee advances, and payroll accounting are greenfield custom modules.
5. Prefer extending `hr_expense` over inventing a parallel expense engine.
6. Never modify Odoo core; all work under `custom_addons/`.
7. Flexible department/project costing design: [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md) (preserve).

---

## 10. Related Spec Documents

- [ACCOUNTING_FEATURE_MATRIX.md](ACCOUNTING_FEATURE_MATRIX.md)
- [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md)
- [MODULE_REGISTRY.md](../01-overview/MODULE_REGISTRY.md)
- [DECISIONS.md](../02-decisions/DECISIONS.md)
- [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md)
