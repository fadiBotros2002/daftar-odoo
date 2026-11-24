# Project Overview

## Company Context

Custom ERP for **ASAS Ventures**, a Syrian company spanning:

| Domain | Typical ERP needs |
|--------|-------------------|
| Architecture & engineering design | Projects, tasks, documents, timesheets, deliverables |
| Construction & contracting | Job costing, BOQ/estimates, site progress, subcontractors, materials |
| IT services & software development | Service projects, tickets/tasks, billing, retainers |
| Administration / shared operations | Accounting, purchasing, inventory, HR, project management |

**Target company currency**: SYP (Syrian pound). Currency master exists in Odoo base data (`base.SYP`) but is inactive by default until configured.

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

## Runtime Baseline (as of 2026-11-23)

| Item | Value |
|------|-------|
| Odoo | 20 Community |
| Database name (local conf) | `odoo_20` |
| Standard addons paths | `odoo/addons`, `addons` |
| Custom addons path | `custom_addons` (included in `odoo20.conf` addons_path as of 2026-11-23) |
| Custom modules | `asas_account_base` Phase 1A (installable); not installed on company DB `odoo_20` by this task |
| Accounting audit | Source audit complete; Phase 1A tested on disposable DB `asas_account_base_test` |

## Accounting Snapshot (from audit)

| Area | Community status |
|------|------------------|
| Double-entry engine, invoices, bills, payments | Present in `account` |
| Analytic accounting | Present in `analytic` |
| Legal financial statements (BS/P&L/GL/TB/Aged) | Not present (Enterprise `account_reports` absent) |
| Bank recon widget | Not present (engine/models yes) |
| Syria CoA localization | Not present |
| Fixed assets / budgets / payroll | Not present |

Details: [ACCOUNTING_CORE_AUDIT.md](ACCOUNTING_CORE_AUDIT.md), [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md).

## High-Level Roadmap

1. ~~Bootstrap specs knowledge base~~ (done 2026-11-16).
2. ~~Accounting core source audit~~ (done 2026-11-23).
3. ~~`asas_account_base` Phase 1A~~ (done 2026-11-23).
4. **Awaiting approval**: Phase 1B CoA/taxes for `asas_account_base`.
5. Analytic costing for four departments + projects.
6. Community financial reports pack.
7. Advances, assets, budgets, payroll accounting, dashboard (ordered in accounting roadmap).
8. Purchase/inventory adaptations for site and project material flows.
9. HR processes tied to project delivery and timesheets.

Update this section when roadmap items move to `implemented` status with real modules.
