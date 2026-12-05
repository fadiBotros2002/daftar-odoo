# Daftar Accounting — UX Redesign (Phase 1 Design)

**Status:** IN IMPLEMENTATION on `odoo_20` — Persistent App Shell live (`daftar_accounting_ui` 20.0.6.1.0)  
**Date:** 2026-12-05  
**Feature IDs:** **F04** (primary UI shell), supporting **F02** (roles), **F10** (reports menus), MVP subsets **F05/F08** (menu placement only)  
**Module:** `daftar_accounting_ui`

## Documents in this package

| # | File | Content |
|---|------|---------|
| 1 | [01_UX_AUDIT.md](01_UX_AUDIT.md) | Current-state audit findings |
| 2 | [02_INFORMATION_ARCHITECTURE.md](02_INFORMATION_ARCHITECTURE.md) | Proposed IA & app entry strategy |
| 3 | [03_ROLE_NAVIGATION.md](03_ROLE_NAVIGATION.md) | Role-based navigation maps |
| 4 | [04_DESIGN_SYSTEM.md](04_DESIGN_SYSTEM.md) | Daftar Design System (Arabic-first) |
| 5 | [05_WIREFRAMES.md](05_WIREFRAMES.md) | Dashboard + daily-ops form wireframes |
| 6 | [06_SCREEN_MAPPING.md](06_SCREEN_MAPPING.md) | Screens ↔ Odoo models/actions |
| 7 | [07_IMPLEMENTATION_ROADMAP.md](07_IMPLEMENTATION_ROADMAP.md) | Prioritized build phases |
| 8 | [08_ACCEPTANCE_CRITERIA.md](08_ACCEPTANCE_CRITERIA.md) | UX acceptance criteria |
| 9 | [09_IMPLEMENTATION_EVIDENCE_2026-12-05.md](09_IMPLEMENTATION_EVIDENCE_2026-12-05.md) | Homepage shell evidence |
| 10 | [10_PERSISTENT_SHELL_EVIDENCE_2026-12-05.md](10_PERSISTENT_SHELL_EVIDENCE_2026-12-05.md) | Persistent navigation evidence |

## Constraints (locked)

- Odoo 20 Community only · no Enterprise · no core patches · never restore `daftar_account_base`
- Preserve accounting logic, ACLs, record rules, audit trails
- Do not invent tax/legal policies
- Do not expose sensitive financial aggregates beyond existing operational counts (task queues)
- Do not pull deferred F06/F07/F09/F11/F12 into this redesign
- Usability references: **Linear, Stripe, Ramp, Notion** (patterns only — not visual clones)

## Owner decision needed

Approve / request changes on this design package before any `-u` or UI implementation work.
