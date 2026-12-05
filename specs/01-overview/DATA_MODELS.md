# Data Models

Canonical reference for **custom** models, inherited models, important fields, and relationships.

Standard Odoo models appear only when customized or central to a documented workflow.

## Legend

| Marker | Meaning |
|--------|---------|
| New | Model defined in a custom module (`_name`) |
| Inherit | Extension of a standard/custom model (`_inherit`) |
| Status | `planned` / `design` / `in_progress` / `implemented` / `deprecated` |

## Custom Models

| Model (`_name`) | Module | Kind | Purpose | Status |
|-----------------|--------|------|---------|--------|
| *(none in tree)* | — | — | No custom models implemented | — |
| `daftar.employee.advance` | `daftar_employee_advances` | New (proposed) | Salary / expense advance header & residual | **design** (not coded) |
| `daftar.employee.advance.line` | `daftar_employee_advances` | New (proposed, optional) | Settlement lines (payment, expense, payroll, repayment) | **design** (not coded) |
| `daftar.asset.category` | `daftar_asset_management` | New (proposed) | PPE category defaults (accounts, life, method) | **design** (not coded) |
| `daftar.asset` | `daftar_asset_management` | New (proposed) | Fixed asset register header / NBV | **design** (not coded) |
| `daftar.asset.depreciation.line` | `daftar_asset_management` | New (proposed) | Depreciation schedule lines ↔ moves | **design** (not coded) |
| `daftar.asset.event` | `daftar_asset_management` | New (proposed, optional) | Transfer / maintenance / disposal log | **design** (not coded) |
| `daftar.asset.location` | `daftar_asset_management` | New (proposed, optional) | Physical locations | **design** (not coded) |
| `daftar.project.wip.move` | `daftar_project_costing` | New (proposed, optional) | WIP capitalize/release helper (C-REV-1 only) | **design** (not coded; deferred) |
| `daftar.payroll.period` | `daftar_payroll_accounting` | New (proposed) | Payroll date range | **design** (not coded) |
| `daftar.payroll.run` | `daftar_payroll_accounting` | New (proposed) | Payroll batch / approval / move link | **design** (not coded) |
| `daftar.payroll.run.line` | `daftar_payroll_accounting` | New (proposed) | Per-employee earnings/deductions/net/allocation | **design** (not coded) |
| `daftar.payroll.structure` (+ lines) | `daftar_payroll_accounting` | New (proposed) | Daftar management salary components (not Enterprise rules) | **design** (not coded) |
| `daftar.budget` | `daftar_budget_management` | New (proposed) | Budget header (scope, period, state, original/current) | **design** (not coded) |
| `daftar.budget.line` | `daftar_budget_management` | New (proposed) | Budget lines + computed A/C/R/V/Avail | **design** (not coded) |
| `daftar.budget.revision` (+ lines) | `daftar_budget_management` | New (proposed) | Revision packs / audit | **design** (not coded) |
| `daftar.budget.category` | `daftar_budget_management` | New (proposed) | Opex/capex categories ↔ GL domain | **design** (not coded) |
| `daftar.budget.exception` | `daftar_budget_management` | New (proposed) | Over-budget exception approvals | **design** (not coded) |
| `daftar.budget.reservation` | `daftar_budget_management` | New (proposed, optional) | Soft reserved amounts \(V\) | **design** (not coded) |
| `daftar.financial.report` | `daftar_account_reports` | New (proposed) | Statement definition header (BS/P&L/TB/…) | **design** (not coded) |
| `daftar.financial.report.line` | `daftar_account_reports` | New (proposed) | Hierarchical report lines / formulas | **design** (not coded) |
| `daftar.financial.report.line.map` | `daftar_account_reports` | New (proposed) | Account / type / domain mappings | **design** (not coded) |
| `daftar.financial.report.run` | `daftar_account_reports` | New (proposed, optional) | Run snapshot / export audit | **design** (not coded) |
| `daftar.approval.matrix` | `daftar_security_access` | New | Configurable approval thresholds by document type | **implemented** (skeleton; SEC-THRESH-1 amounts unset) |
| `daftar.audit.event` | `daftar_security_access` | New (optional) | Structured security/audit events if chatter insufficient | **design** (not coded; SEC-EVT-1) |
| `daftar.role.grant.wizard` | `daftar_security_access` | Transient | Grant Daftar role packs without Settings for clerks | **implemented** |
| `daftar.lock.date.wizard` | `daftar_security_access` | Transient | Controller lock-date UI (SEC-LOCK-UI-1) | **implemented** |
| `daftar.grant.accounting.access.wizard` | `daftar_account_base` | New (transient) | Historical only | **deprecated** (module deleted) |

## Inherited / Extended Models

| Model | Module | Key fields / methods added | Status |
|-------|--------|----------------------------|--------|
| `res.company` / `res.config.settings` / `account.chart.template` | `daftar_account_base` | Historical localization/currency markers & hooks | **deprecated** (do not restore) |
| `project.project` | Community `project` (+ planned thin `daftar_analytic_accounting`) | Native `account_id` (Project Plan) + native `x_plan{id}_id` for Departments once that plan exists; custom inherit only if auto-create / validation / UX needed | **native capable**; custom **design** optional (KI-012) |
| `hr.expense` | planned thin inherit in `daftar_employee_advances` | Optional `daftar_advance_id` link for expense-advance settlement | **design** |
| `hr.employee` / `hr.version` | planned thin inherit in `daftar_payroll_accounting` | Optional default structure link; **reuse** native `wage` (no duplicate) | **design** |
| `account.move` | planned thin inherit in `daftar_payroll_accounting` | `daftar_payroll_run_id` traceability | **design** |
| `purchase.order` / POL / `account.move` / optional `hr.expense` / `project.project` | planned thin inherit in `daftar_budget_management` | Confirm/post budget checks; project smart button | **design** |

## Relationship Map

```text
project.project ──account_id──► account.analytic.account (Project Plan)
project.project ──x_plan{N}_id (native, after Departments plan)──► account.analytic.account (Departments Plan)

account.move.line ──analytic_distribution──► account.analytic.line
      (on post)              ├── account_id (project plan column)
                             └── x_plan{N}_id (departments plan column)

hr.employee ──work_contact_id──► res.partner
daftar.employee.advance (design) ──► hr.employee / account.payment / hr.expense / daftar.payroll.run.line
daftar.payroll.run (design) ──► daftar.payroll.run.line ──► account.move / hr.employee / hr.version
sale/purchase down payments (native) ──► account.move (212000 / 112000)

daftar.asset.category (design) ──► account.account (gross / accum / expense)
daftar.asset (design) ──► daftar.asset.category / hr.employee / account.move
daftar.asset.depreciation.line (design) ──► daftar.asset / account.move

daftar.budget (design) ──► daftar.budget.line / revision / exception
daftar.budget.line (design) ──reads──► account.analytic.line / purchase.order.line / account.move.line
  (no account.move created on budget approve/activate)

daftar.financial.report (design) ──► daftar.financial.report.line ──► line.map
daftar.financial.report.* (design) ──reads──► account.move.line (posted) / analytic / POL / budget APIs
  (no duplicate GL balances; no account.move created by reports)

purchase.order (native) ──project_id──► project.project
stock.picking (native) ──project_id──► project.project
stock.move (native) ──analytic_account_line_ids──► account.analytic.line  (when analytic_costs)
```

No custom relationships implemented in code yet. Designs: [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md), [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md), [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md), [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md), [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), [BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md), [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md).

When models exist, document:

- Many2one / One2many / Many2many links that matter for business flows
- Analytic / company / project foreign keys used for costing and security
- Constraints (`@api.constrains`, SQL constraints) that enforce business rules

## Community Accounting Models (reference — not custom)

Source-verified 2026-11-23. Full detail: [ACCOUNTING_CORE_AUDIT.md](../03-accounting/ACCOUNTING_CORE_AUDIT.md).

| Model | Module | Role |
|-------|--------|------|
| `account.account` | `account` | Chart of accounts |
| `account.move` / `account.move.line` | `account` | Journal entries, invoices, bills |
| `account.journal` | `account` | Sale/purchase/cash/bank/credit/general |
| `account.payment` / `account.payment.register` | `account` | Payments |
| `account.partial.reconcile` / `account.full.reconcile` | `account` | Reconciliation |
| `account.tax` | `account` | Taxes |
| `account.bank.statement` / `.line` | `account` | Bank/cash transactions |
| `account.analytic.plan` | `analytic` | Costing dimensions (Project Plan + planned Departments plan) |
| `account.analytic.account` | `analytic` | Department and project cost centers (`active` = archive) |
| `account.analytic.line` | `analytic` | Posted analytic items (company currency = USD) |
| `account.analytic.distribution.model` | `analytic` (+ `account` criteria) | Prefill distribution rules |
| `hr.expense` | `hr_expense` | Employee expenses → moves (`analytic.mixin`); **not** cash-advance issuance |
| `hr.department` / `hr.employee` | `hr` | HR org only — **not** the analytic department master; employee partner via `work_contact_id` for advances |
| `sale.advance.payment.inv` | `sale` | Customer down payment invoices (set company DP account → **212000**) |
| `bill.to.po.wizard` / PO `is_downpayment` | `purchase` | Link vendor bill lines as PO down payments |
| `project.project` (`account_id` + other plan columns via mixin) | `project` | Project ↔ Project Plan analytic; optional Departments column when plan exists |
| `project_account` helpers | `project_account` | Analytic Items action on project (Community; not a P&L pack) |
| `stock.*` / `stock_account` | Inventory | Warehouses, moves, Odoo 20 move valuation (no SVL) |
| `purchase.*` / `purchase_stock` | Procurement | PO, receipts, bills |
| `project_purchase` / `project_stock` / `project_stock_account` | Bridges | PO/picking ↔ project; analytic costs flag |
| `hr_timesheet` (analytic lines) | Labor | Analytic cost from hourly cost; no payroll GL |

## Update Rule

Any model, field, computed field, related field, or constraint change in custom code must update this file and the owning `modules/<module_name>.md` in the same task.
