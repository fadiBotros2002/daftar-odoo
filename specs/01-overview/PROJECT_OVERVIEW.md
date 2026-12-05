# Project Overview

## Company Context

Custom ERP for **Daftar**, a Syrian company spanning:

| Domain | Typical ERP needs |
|--------|-------------------|
| Architecture & engineering design | Projects, tasks, documents, timesheets, deliverables |
| Construction & contracting | Job costing, BOQ/estimates, site progress, subcontractors, materials |
| IT services & software development | Service projects, tickets/tasks, billing, retainers |
| Administration / shared operations | Accounting, purchasing, inventory, HR, project management |

**Company currency**: **USD**. **SYP** (and other currencies) used on transactions. Both `base.USD` and `base.SYP` exist in Odoo base data and are inactive until activated/configured (ADR-008).

## Product Goals

1. Run core Odoo 20 Community finance, inventory, purchase, HR, and project processes.
2. Build a **complete internal accounting system** on Community without Enterprise or paid Accounting subscription.
3. Extend Community with **custom modules only** under `custom_addons/` for industry-specific and Syria/Daftar-specific behavior.
4. Keep a living specification set so agents and developers share the same project memory.

## Scope Boundaries

### In scope

- Custom Odoo modules under `custom_addons/`
- Extensions of standard Odoo models (inherit/extend)
- Security, workflows, reports, and integrations required by the domains above
- Specs under `custom_addons/specs/`
- Community accounting engine reuse (`account`, `analytic`, `hr_expense`, etc.)

### Out of scope (unless explicitly decided)

- Odoo Enterprise features / modules
- Paid Odoo Accounting subscription
- Modifications inside core `odoo/` or standard `addons/` trees
- Undocumented one-off database hacks
- Third-party accounting addons (unless later approved in `DECISIONS.md`)

## Current phase

**Phase 1 — Accounting Foundation Design** — **DESIGN COMPLETE** (documentation package closed 2026-11-28; see [DESIGN_CLOSURE_REPORT.md](../06-delivery/DESIGN_CLOSURE_REPORT.md)). No custom accounting modules are implemented. Policies are **not** finance/legal-approved; system is **not** production-ready. `daftar_account_base` is **deprecated** and must **not** be restored (ADR-010).

## Runtime Baseline (as of 2026-11-26)

| Item | Value |
|------|-------|
| Odoo | 20 Community |
| Database name (local conf) | `odoo_20` |
| Standard addons paths | `odoo/addons`, `addons` |
| Custom addons path | `custom_addons` (included in `odoo20.conf` addons_path as of 2026-11-23) |
| Custom modules | **None** installable under `custom_addons/` |
| Accounting audit | Source audit complete (2026-11-23) |
| Analytic design | Flexible departments/projects design documented 2026-11-25 (preserve) |
| Core accounting workflows | Designed 2026-11-26 in [BUSINESS_WORKFLOWS.md](BUSINESS_WORKFLOWS.md) |
| Chart of Accounts | Design proposal 2026-11-26 in [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md); **not finance-approved** |
| Advances & prepayments | Design proposal 2026-11-26; **not finance/legal-approved** |
| Fixed assets & depreciation | Design proposal 2026-11-26 in [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md); **not finance/legal-approved** |
| Inventory & project costing | Design proposal 2026-11-26 in [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md); stock/project apps **uninstalled** on `odoo_20`; **not finance/legal-approved** |
| Payroll & employee accounting | Design proposal 2026-11-26 in [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md); no `hr_payroll*`; HR apps **uninstalled**; **not finance/legal/HR-approved** |
| Budget management & controls | Design proposal 2026-11-26 in [BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md); Enterprise `account_budget` **absent**; **not finance/legal-approved** |
| Financial reports & dashboards | Design proposal 2026-11-26 in [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md); Enterprise `account_reports` **absent**; **not finance/legal-approved** |
| Security, permissions & audit | Design proposal 2026-11-26 in [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md); thin `daftar_security_access`; **not finance/legal/HR/IT-security-approved** |

## Accounting Snapshot (from audit)

| Area | Community status |
|------|------------------|
| Double-entry engine, invoices, bills, payments | Present in `account` |
| Analytic accounting | Present in `analytic` |
| Legal financial statements (BS/P&L/GL/TB/Aged/CFS) | Not present (Enterprise `account_reports` absent); **designed** ADR-018 / `daftar_account_reports` (not coded) |
| Bank recon widget | Not present (engine/models yes) |
| Syria CoA localization | Not present |
| Fixed assets / budgets / payroll | Not present in Community; assets, advances, payroll, budgets **designed** (not coded) |
| Inventory / project material costing | Community `stock*`/`purchase*`/`project_*` **in source**, **uninstalled** on `odoo_20`; design ADR-015 |
| Security / SoD / audit | Native groups/locks/chatter/hash; maker-checker & lock UI gaps; **designed** ADR-019 / `daftar_security_access` (not coded) |

Details: [ACCOUNTING_CORE_AUDIT.md](../03-accounting/ACCOUNTING_CORE_AUDIT.md), [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md), [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md), [BUSINESS_WORKFLOWS.md](BUSINESS_WORKFLOWS.md), [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md), [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md), [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md), [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md), [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), [BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md), [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md), [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md).

## High-Level Roadmap

1. ~~Bootstrap specs knowledge base~~ (done 2026-11-16).
2. ~~Accounting core source audit~~ (done 2026-11-23).
3. ~~Flexible departments & project analytic design~~ (done 2026-11-25).
4. ~~Core accounting workflows design~~ (done 2026-11-26).
5. ~~Chart of Accounts design proposal~~ (done 2026-11-26; **awaiting finance approval**).
6. ~~Advances & prepayments design~~ (done 2026-11-26; awaiting finance/legal approval).
7. ~~Fixed assets & depreciation design~~ (done 2026-11-26; awaiting finance/legal approval).
8. ~~Inventory & project costing design~~ (done 2026-11-26; awaiting finance approval + stock/project install).
9. ~~Payroll & employee accounting design~~ (done 2026-11-26; awaiting finance/legal/HR approval).
10. ~~Budget management & financial controls design~~ (done 2026-11-26; awaiting finance/legal approval).
11. ~~Financial reports & management dashboards design~~ (done 2026-11-26; awaiting finance/legal approval).
12. ~~Final cross-specification audit & implementation blueprint~~ (done 2026-11-26; docs only — **not** production approval).
13. ~~Treasury, document archive, infrastructure/BDR designs + design closure~~ (done 2026-11-28; **DESIGN COMPLETE** — not finance/legal/production approval).
14. **Next (approvals & F00/P0)**: Use owner board [`../PROJECT_CONTROL.md`](../../PROJECT_CONTROL.md) (`نفذ F00`); CoA/tax and domain policy sign-offs; Python ≥3.12, DEV/UAT/PROD, paired backup drills; app installs; accountant access — see [FEATURE_INDEX.md](../FEATURE_INDEX.md), [IMPLEMENTATION_BLUEPRINT.md](../06-delivery/IMPLEMENTATION_BLUEPRINT.md), [DECISION_AND_BLOCKER_REGISTER.md](../02-decisions/DECISION_AND_BLOCKER_REGISTER.md).
15. **Later (not started)**: implement `daftar_analytic_accounting` from the preserved design when approved.
16. Implement Community financial reports pack (`daftar_account_reports`) when approved.
17. Native stock/purchase/project pilot, then thin `daftar_project_costing` if needed; advances, assets, budgets, payroll, dashboard (blueprint P5–P11).
18. HR processes tied to project delivery and timesheets.

`daftar_account_base` is **out of roadmap** (deprecated / do not restore).

Update this section when roadmap items move to `implemented` status with real modules.
