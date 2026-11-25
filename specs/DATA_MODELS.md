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
| `asas.grant.accounting.access.wizard` | `asas_account_base` | New (transient) | Historical only | **deprecated** (module deleted) |

## Inherited / Extended Models

| Model | Module | Key fields / methods added | Status |
|-------|--------|----------------------------|--------|
| `res.company` / `res.config.settings` / `account.chart.template` | `asas_account_base` | Historical localization/currency markers & hooks | **deprecated** (do not restore) |
| `project.project` | Community `project` (+ planned thin `asas_analytic_accounting`) | Native `account_id` (Project Plan) + native `x_plan{id}_id` for Departments once that plan exists; custom inherit only if auto-create / validation / UX needed | **native capable**; custom **design** optional (KI-012) |

## Relationship Map

```text
project.project ──account_id──► account.analytic.account (Project Plan)
project.project ──x_plan{N}_id (native, after Departments plan)──► account.analytic.account (Departments Plan)

account.move.line ──analytic_distribution──► account.analytic.line
      (on post)              ├── account_id (project plan column)
                             └── x_plan{N}_id (departments plan column)
```

No custom relationships implemented in code yet. Design: [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md).

When models exist, document:

- Many2one / One2many / Many2many links that matter for business flows
- Analytic / company / project foreign keys used for costing and security
- Constraints (`@api.constrains`, SQL constraints) that enforce business rules

## Community Accounting Models (reference — not custom)

Source-verified 2026-11-23. Full detail: [ACCOUNTING_CORE_AUDIT.md](ACCOUNTING_CORE_AUDIT.md).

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
| `hr.expense` | `hr_expense` | Employee expenses → moves (`analytic.mixin`) |
| `hr.department` / `hr.employee` | `hr` | HR org only — **not** the analytic department master |
| `project.project` (`account_id` + other plan columns via mixin) | `project` | Project ↔ Project Plan analytic; optional Departments column when plan exists |
| `project_account` helpers | `project_account` | Analytic Items action on project (Community; not a P&L pack) |

## Update Rule

Any model, field, computed field, related field, or constraint change in custom code must update this file and the owning `modules/<module_name>.md` in the same task.
