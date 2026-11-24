# Data Models

Canonical reference for **custom** models, inherited models, important fields, and relationships.

Standard Odoo models appear only when customized or central to a documented workflow.

## Legend

| Marker | Meaning |
|--------|---------|
| New | Model defined in a custom module (`_name`) |
| Inherit | Extension of a standard/custom model (`_inherit`) |
| Status | `planned` / `in_progress` / `implemented` |

## Custom Models

| Model (`_name`) | Module | Kind | Purpose | Status |
|-----------------|--------|------|---------|--------|
| `asas.grant.accounting.access.wizard` | `asas_account_base` | New (transient) | Grant ASAS accountant groups to users | implemented |

## Inherited / Extended Models

| Model | Module | Key fields / methods added | Status |
|-------|--------|----------------------------|--------|
| `res.company` | `asas_account_base` | `asas_localization_state`, `asas_accounting_notes`, `asas_target_currency_code`, `asas_is_syp_company_currency` | implemented |
| `res.config.settings` | `asas_account_base` | related ASAS fields; `asas_localization_ready`; `action_asas_open_grant_accounting_access` | implemented |
| `account.chart.template` | `asas_account_base` | `_asas_localization_ready()`, `_asas_get_pending_localization_code()` | implemented |

## Relationship Map

No custom relationships yet.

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
| `account.analytic.account` / `.line` / `.plan` | `analytic` | Analytic costing |
| `hr.expense` | `hr_expense` | Employee expenses → moves |
| `hr.department` / `hr.employee` | `hr` | Org structure |
| `project.project` (`account_id`) | `project` | Project ↔ analytic |

## Update Rule

Any model, field, computed field, related field, or constraint change in custom code must update this file and the owning `modules/<module_name>.md` in the same task.
