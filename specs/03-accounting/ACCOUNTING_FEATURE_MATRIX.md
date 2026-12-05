# Accounting Feature Matrix — Odoo 20 Community

**Date**: 2026-11-23 (updated 2026-11-26: advances, assets, inventory/project costing, payroll, budget, financial reports/dashboards, **security/permissions/audit** designs)  
**Workflow design**: [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md). Advances: [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md). Assets: [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md). Inventory/project costing: [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md). Payroll: [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md). Budgets: [BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md). Reports: [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md). Security: [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md).  
**Legend**:

| Label | Meaning |
|-------|---------|
| SOURCE | Implemented in Community source code |
| UI | Accessible through Community menus/views (when groups + config allow) |
| CONFIG | Requires company/settings/data configuration |
| CUSTOM | Requires custom module development |
| ENT | Relies on Enterprise module not present in this tree |
| UNVERIFIED | Not confirmed at runtime against a live database/UI |

---

## Matrix (20 features)

| # | Feature | SOURCE | UI | CONFIG | CUSTOM | Module(s) | Key models / methods | Permissions | Reports | Gap / notes |
|---|---------|--------|----|--------|--------|-----------|----------------------|-------------|---------|-------------|
| 1 | Chart of Accounts | Yes | Yes (config menus) | Yes (load template) | **Yes** for Syria/Daftar CoA packaging later | `account` | `account.account`, `account.chart.template.try_loading` | Manager CRUD; user read | None legal | No `l10n_sy*`; `odoo_20` on `generic_coa` (50 accts); Daftar management CoA **designed** 2026-11-26 — not finance-approved ([CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md)) |
| 2 | General Journal Entries | Yes | Yes if `group_account_readonly` | Journals + groups | Unlock groups in base | `account` | `account.move` (`move_type=entry`), `action_post` | Readonly/user for menus; invoice ACL has move CRUD | Journal entry list | Default Community privilege path hides accountant menus |
| 3 | Customer Invoices | Yes | Yes | CoA, journals, taxes, products | Optional Daftar fields | `account` | `account.move` `out_invoice`/`out_refund` | `group_account_invoice` | Invoice PDF; Invoice Analysis | Solid Community coverage |
| 4 | Vendor Bills | Yes | Yes | Same | Optional | `account` | `in_invoice`/`in_refund` | `group_account_invoice` | Invoice PDF; Invoice Analysis | Debit notes via optional `account_debit_note` |
| 5 | Customer & Vendor Payments | Yes | Yes | Journals, payment methods | Optional | `account`, `account_payment` | `account.payment`, `account.payment.register` | `group_account_invoice` | Payment receipt PDF | Online portal payments via `account_payment` |
| 6 | Receivables & Payables | Yes | Partial | Partner accounts | Aged reports custom | `account` | Receivable/payable account types; `reconcile()` | Invoice + user groups | Aged AR/AP **ENT** | Engine yes; aged statement UI missing |
| 7 | Cash & Bank Journals | Yes | Yes | Create journals/accounts | Optional cash UX | `account` | `account.journal` types `cash`/`bank`/`credit` | Basic/user/manager | Bank statement PDF; Cashflow Analysis | Credit card journal type present |
| 8 | Multi-Currency | Yes | Yes | Activate USD company + SYP (txns) + rates | Optional rate feed | `base`, `account` | `res.currency`, move/line currency fields, FX accounts | `group_multi_currency` auto | None specific | USD/SYP exist inactive; company currency = USD (ADR-008); live rates = ENT upgrade flag |
| 9 | Taxes | Yes | Yes | Tax setup / fiscal country | Syria tax rules custom | `account` | `account.tax`, repartition, fiscal positions | Manager configure | Generic Tax Report data | Full tax closing UX may need CUSTOM |
| 10 | Analytic Accounting | Yes | Yes if group enabled | Enable analytic + plans | Daftar plans/rules | `analytic`, `account` | `account.analytic.*`, `analytic_distribution` | `group_analytic_accounting` | Analytic Report | Project `account_id` links analytic |
| 11 | Financial Reporting | Partial | Partial | Report activation | **Yes** for legal/management pack | `account` (engine + limited reports); `account_reports` **ENT**; `daftar_account_reports` (**design**) | `account.report` defs (no Community runner); AML pivots; proposed Daftar statement engine | Readonly/invoice + custom report groups | Native: Invoice Analysis, Cashflow Analysis, Analytic, Partner Ledger **list**; **Custom**: BS/P&L/TB/GL/Aged/CFS | Largest Community gap; ADR-018; KI-003 |
| 12 | Bank Reconciliation | Partial | Limited | Suspense, reconcile models | Widget/UX if needed (`daftar_cash_bank` conditional) | `account` | `account.bank.statement(.line)`, reconcile models, `reconcile()` | Basic for statements | Statement PDF; treasury pack design | Widget is ENT (source test comment); full design [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) ADR-022 |
| 13 | Fixed Assets | No (types only) | No | CoA **151xxx/152xxx/619000** (+ proposed **451000/619100/619200**) when approved | **Yes** | `daftar_asset_management` (**design**) | Proposed `daftar.asset*` + native `account.move`; types `asset_fixed` / `expense_depreciation` exist | Custom asset groups + SoD | Register / schedule / NBV (custom); legal BS later reports | **No** `account_asset*` in Community (verified 2026-11-26); see ADR-014 |
| 14 | Employee Advances | No | No | CoA **111500** when approved | **Yes** | `daftar_employee_advances` (design) | Proposed `daftar.employee.advance`; settle vs `hr.expense` / repayment / payroll | Custom groups + SoD | Outstanding/overdue | Salary + expense advances; distinct from reimbursements; see ADR-013 |
| 15 | Payroll Accounting | No payslip/GL | No | CoA **230000/230100/230200/630000** (+ **512000/612100**) when approved; install `hr` | **Yes** | `daftar_payroll_accounting` (**design**); no `hr_payroll*` in tree; `hr_contract` not a separate module (`hr.version`) | Proposed `daftar.payroll.*` + native `account.move`; timesheet analytic ≠ GL | Custom payroll groups + HR manager for wage | Register / labor reconcile (custom) | ADR-016; HR apps **uninstalled** on `odoo_20`; statutory rates **not invented** |
| 16 | Dept & Project Costing | Partial | Partial | Analytic plans + projects; native project→dept plan column | Thin custom (seed ± auto-create/validation; structured P&L later) | `analytic`, `project`, `project_account`, `hr_expense` (+ planned `daftar_analytic_accounting`) | Departments plan accounts; `project.account_id` + `x_plan{id}_id`; distribution | Analytic + project groups | Analytic Items pivot; later structured P&L | Flexible depts via analytic accounts (ADR-009); project dept link native via mixin; not `hr.department` |
| 17 | Inventory / WMS Valuation | Yes | Yes (when installed) | Warehouses, categories, cost method, periodic/perpetual | Thin SOP + optional landed costs; **not** a custom valuation engine | `stock`, `stock_account` (+ `purchase_stock`) | `stock.move` values / `product.value`; no `stock.valuation.layer` in Odoo 20 | Stock groups | Inventory value; GL reconcile to **110100** | **Source yes; uninstalled** on `odoo_20` (2026-11-26). ADR-015 |
| 18 | Project Material & Cost Sheet | Partial | Partial | Install project+stock bridges; `analytic_costs` on issue types | **Yes** thin margin/WIP helpers after pilot | `project_purchase`, `project_stock`, `project_stock_account`, `hr_timesheet` (+ `daftar_project_costing`) | Picking `project_id`; AAL from move value; PO analytic | Project + stock groups | Cost sheet / margin **custom**; Analytic Items native | Material analytic **not** automatic without `analytic_costs`. KI-013 profitability gap. ADR-015 |
| 19 | Budget Management & Controls | No (upsell hook only) | No (Enterprise upgrade dialog) | Analytic plans + purchase/project for live controls | **Yes** | `daftar_budget_management` (**design**); Enterprise `account_budget` **absent** | Proposed `daftar.budget*` + reads POL/AML/AAL; no GL on approve | Custom budget groups + SoD | Budget vs actual / commitment / exceptions (custom) | ADR-017; commitments ≠ encumbrance GL; payments excluded from actuals |
| 20 | Security, Permissions & Audit | Partial | Partial | Groups, company rules, lock dates, restrictive audit, hash | **Yes** thin layer + domain SoD | Native `account`/`hr`/… security; `daftar_security_access` (**design**); domain module groups | `res.groups`, `ir.access`, lock fields, `mail.thread`, review_state; proposed role packs + approval matrix | Native groups + Daftar packs; never `group_system` for clerks | Audit trail menu; exception reports (custom detective) | ADR-019; KI-005/KI-022; no Enterprise Approvals/Studio; audit trail **not** claimed legally tamper-proof |

---

## Evidence Paths (primary)

| Area | Paths |
|------|-------|
| Account engine | `addons/account/__manifest__.py`, `addons/account/models/*.py` |
| Security | `addons/account/security/account_security.xml`, `addons/account/security/ir.access.csv` |
| Menus | `addons/account/views/account_menuitem.xml` |
| Analytic | `addons/analytic/` |
| Expenses | `addons/hr_expense/` |
| HR dept/employee | `addons/hr/models/hr_department.py`, `hr_employee.py` |
| Project analytic | `addons/project/models/project_project.py` |
| USD / SYP | `odoo/addons/base/data/res_currency_data.xml` (`base.USD`, `base.SYP`) — company currency policy USD (ADR-008) |
| Bank recon ENT note | `addons/account/tests/test_account_payment.py` (~line 394) |
| Report ENT refs | `addons/account/models/account_journal_dashboard.py` |

---

## Custom Module Mapping (proposed)

| Feature # | Prefer existing | Proposed custom |
|-----------|-----------------|-----------------|
| 1–2, 8–9 config | `account` | *(open — former `daftar_account_base` deprecated; do not restore)* |
| 10, 16 | `analytic`, `project` | `daftar_analytic_accounting` |
| 6 reports, 11 | Native pivots + AML; Community `account.report` defs only | `daftar_account_reports` ([FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md)) |
| 7, 12 UX | `account` journals/statements | `daftar_cash_bank` (only if UX gap accepted) |
| Expenses polish | `hr_expense` | `daftar_expenses` (optional / thin) |
| 14 | — | `daftar_employee_advances` |
| 15 | Native `hr` masters + timesheet analytic only | `daftar_payroll_accounting` ([PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md)) |
| 13 | — | `daftar_asset_management` ([ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md)) |
| 17–18 | `stock*`, `purchase*`, `project_*` bridges | Thin `daftar_project_costing` after native pilot ([INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md)) |
| 19 Budgets | ENT `account_budget` absent; native actuals/PO amounts only | `daftar_budget_management` ([BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md)) |
| Exec KPIs | — | `daftar_financial_dashboard` (late) |
| 20 Security / SoD / audit | Native groups, locks, chatter, hash | Thin `daftar_security_access` + domain module groups ([SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md)) |

---

## UNVERIFIED Items

**Verified (do not restate as unknown):** `account` + `analytic` installed on `odoo_20` with **50** `account.account` rows from `generic_coa` (KI-015 / CoA live inventory 2026-11-26). Policy USD company currency remains **runtime UNVERIFIED** (KI-010).

Still UNVERIFIED at UI/runtime:

- Exact admin menu tree after first login without custom group grants (KI-005).
- Practical usability of Community bank statement forms without Enterprise widget (KI-006).
- Completeness of Generic Tax Report interactive UI without `account_reports`.
- Install state of `sale` on `odoo_20` (needed for native customer DP pilot).
