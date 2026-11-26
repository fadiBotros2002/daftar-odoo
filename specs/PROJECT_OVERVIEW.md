# Project Overview

## Company Context

Custom ERP for **ASAS Ventures**, a Syrian company spanning:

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
3. Extend Community with **custom modules only** under `custom_addons/` for industry-specific and Syria/ASAS-specific behavior.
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

**Phase 1 — Accounting Foundation Design** (documentation only). No custom accounting modules are implemented. `asas_account_base` is **deprecated** and must **not** be restored (ADR-010).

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
| Chart of Accounts | Design proposal 2026-11-26 in [CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md); **not finance-approved** |
| Advances & prepayments | Design proposal 2026-11-26; **not finance/legal-approved** |
| Fixed assets & depreciation | Design proposal 2026-11-26 in [ASSET_MANAGEMENT_DESIGN.md](ASSET_MANAGEMENT_DESIGN.md); **not finance/legal-approved** |

## Accounting Snapshot (from audit)

| Area | Community status |
|------|------------------|
| Double-entry engine, invoices, bills, payments | Present in `account` |
| Analytic accounting | Present in `analytic` |
| Legal financial statements (BS/P&L/GL/TB/Aged) | Not present (Enterprise `account_reports` absent) |
| Bank recon widget | Not present (engine/models yes) |
| Syria CoA localization | Not present |
| Fixed assets / budgets / payroll | Not present in Community; assets & advances **designed** (not coded) |

Details: [ACCOUNTING_CORE_AUDIT.md](ACCOUNTING_CORE_AUDIT.md), [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md), [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md), [BUSINESS_WORKFLOWS.md](BUSINESS_WORKFLOWS.md), [CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md), [ADVANCES_AND_PREPAYMENTS_DESIGN.md](ADVANCES_AND_PREPAYMENTS_DESIGN.md), [ASSET_MANAGEMENT_DESIGN.md](ASSET_MANAGEMENT_DESIGN.md).

## High-Level Roadmap

1. ~~Bootstrap specs knowledge base~~ (done 2026-11-16).
2. ~~Accounting core source audit~~ (done 2026-11-23).
3. ~~Flexible departments & project analytic design~~ (done 2026-11-25).
4. ~~Core accounting workflows design~~ (done 2026-11-26).
5. ~~Chart of Accounts design proposal~~ (done 2026-11-26; **awaiting finance approval**).
6. ~~Advances & prepayments design~~ (done 2026-11-26; awaiting finance/legal approval).
7. ~~Fixed assets & depreciation design~~ (done 2026-11-26; awaiting finance/legal approval).
8. **Phase 1 (current)**: CoA/tax approval, advances/assets policy sign-off, `project` app fit, accountant access approach, workflow sign-offs W-APPR-1 / W-FX-1 / W-OH-1 / W-LOCK-1.
9. **Later (not started)**: implement `asas_analytic_accounting` from the preserved design when approved.
10. Community financial reports pack.
11. Implement advances, assets, budgets, payroll accounting, dashboard (ordered in accounting roadmap).
12. Purchase/inventory adaptations for site and project material flows.
13. HR processes tied to project delivery and timesheets.

`asas_account_base` is **out of roadmap** (deprecated / do not restore).

Update this section when roadmap items move to `implemented` status with real modules.
