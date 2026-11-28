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
| `asas.employee.advance` | `asas_employee_advances` | New (proposed) | Salary / expense advance header & residual | **design** (not coded) |
| `asas.employee.advance.line` | `asas_employee_advances` | New (proposed, optional) | Settlement lines (payment, expense, payroll, repayment) | **design** (not coded) |
| `asas.asset.category` | `asas_asset_management` | New (proposed) | PPE category defaults (accounts, life, method) | **design** (not coded) |
| `asas.asset` | `asas_asset_management` | New (proposed) | Fixed asset register header / NBV | **design** (not coded) |
| `asas.asset.depreciation.line` | `asas_asset_management` | New (proposed) | Depreciation schedule lines ↔ moves | **design** (not coded) |
| `asas.asset.event` | `asas_asset_management` | New (proposed, optional) | Transfer / maintenance / disposal log | **design** (not coded) |
| `asas.asset.location` | `asas_asset_management` | New (proposed, optional) | Physical locations | **design** (not coded) |
| `asas.project.wip.move` | `asas_project_costing` | New (proposed, optional) | WIP capitalize/release helper (C-REV-1 only) | **design** (not coded; deferred) |
| `asas.payroll.period` | `asas_payroll_accounting` | New (proposed) | Payroll date range | **design** (not coded) |
| `asas.payroll.run` | `asas_payroll_accounting` | New (proposed) | Payroll batch / approval / move link | **design** (not coded) |
| `asas.payroll.run.line` | `asas_payroll_accounting` | New (proposed) | Per-employee earnings/deductions/net/allocation | **design** (not coded) |
| `asas.payroll.structure` (+ lines) | `asas_payroll_accounting` | New (proposed) | ASAS management salary components (not Enterprise rules) | **design** (not coded) |
| `asas.budget` | `asas_budget_management` | New (proposed) | Budget header (scope, period, state, original/current) | **design** (not coded) |
| `asas.budget.line` | `asas_budget_management` | New (proposed) | Budget lines + computed A/C/R/V/Avail | **design** (not coded) |
| `asas.budget.revision` (+ lines) | `asas_budget_management` | New (proposed) | Revision packs / audit | **design** (not coded) |
| `asas.budget.category` | `asas_budget_management` | New (proposed) | Opex/capex categories ↔ GL domain | **design** (not coded) |
| `asas.budget.exception` | `asas_budget_management` | New (proposed) | Over-budget exception approvals | **design** (not coded) |
| `asas.budget.reservation` | `asas_budget_management` | New (proposed, optional) | Soft reserved amounts \(V\) | **design** (not coded) |
| `asas.financial.report` | `asas_account_reports` | New (proposed) | Statement definition header (BS/P&L/TB/…) | **design** (not coded) |
| `asas.financial.report.line` | `asas_account_reports` | New (proposed) | Hierarchical report lines / formulas | **design** (not coded) |
| `asas.financial.report.line.map` | `asas_account_reports` | New (proposed) | Account / type / domain mappings | **design** (not coded) |
| `asas.financial.report.run` | `asas_account_reports` | New (proposed, optional) | Run snapshot / export audit | **design** (not coded) |
| `asas.approval.matrix` (+ lines) | `asas_security_access` | New (proposed) | Configurable approval thresholds by document type | **design** (not coded) |
| `asas.audit.event` | `asas_security_access` | New (proposed, optional) | Structured security/audit events if chatter insufficient | **design** (not coded; SEC-EVT-1) |
| `asas.grant.role.pack.wizard` | `asas_security_access` | New (proposed, transient) | Grant ASAS role packs without Settings for clerks | **design** (not coded) |
| `asas.lock.date.wizard` | `asas_security_access` | New (proposed, transient) | Controller lock-date UI (SEC-LOCK-UI-1) | **design** (not coded) |
| `asas.grant.accounting.access.wizard` | `asas_account_base` | New (transient) | Historical only | **deprecated** (module deleted) |

## Inherited / Extended Models

| Model | Module | Key fields / methods added | Status |
|-------|--------|----------------------------|--------|
| `res.company` / `res.config.settings` / `account.chart.template` | `asas_account_base` | Historical localization/currency markers & hooks | **deprecated** (do not restore) |
| `project.project` | Community `project` (+ planned thin `asas_analytic_accounting`) | Native `account_id` (Project Plan) + native `x_plan{id}_id` for Departments once that plan exists; custom inherit only if auto-create / validation / UX needed | **native capable**; custom **design** optional (KI-012) |
| `hr.expense` | planned thin inherit in `asas_employee_advances` | Optional `asas_advance_id` link for expense-advance settlement | **design** |
| `hr.employee` / `hr.version` | planned thin inherit in `asas_payroll_accounting` | Optional default structure link; **reuse** native `wage` (no duplicate) | **design** |
| `account.move` | planned thin inherit in `asas_payroll_accounting` | `asas_payroll_run_id` traceability | **design** |
| `purchase.order` / POL / `account.move` / optional `hr.expense` / `project.project` | planned thin inherit in `asas_budget_management` | Confirm/post budget checks; project smart button | **design** |

## Relationship Map

```text
project.project ──account_id──► account.analytic.account (Project Plan)
project.project ──x_plan{N}_id (native, after Departments plan)──► account.analytic.account (Departments Plan)

account.move.line ──analytic_distribution──► account.analytic.line
      (on post)              ├── account_id (project plan column)
                             └── x_plan{N}_id (departments plan column)

hr.employee ──work_contact_id──► res.partner
asas.employee.advance (design) ──► hr.employee / account.payment / hr.expense / asas.payroll.run.line
asas.payroll.run (design) ──► asas.payroll.run.line ──► account.move / hr.employee / hr.version
sale/purchase down payments (native) ──► account.move (212000 / 112000)

asas.asset.category (design) ──► account.account (gross / accum / expense)
asas.asset (design) ──► asas.asset.category / hr.employee / account.move
asas.asset.depreciation.line (design) ──► asas.asset / account.move

asas.budget (design) ──► asas.budget.line / revision / exception
asas.budget.line (design) ──reads──► account.analytic.line / purchase.order.line / account.move.line
  (no account.move created on budget approve/activate)

asas.financial.report (design) ──► asas.financial.report.line ──► line.map
asas.financial.report.* (design) ──reads──► account.move.line (posted) / analytic / POL / budget APIs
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
