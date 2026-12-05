# ASAS Accounting — UX Redesign (Phase 1 Design)

**Status:** DESIGN PROPOSAL — awaiting owner review  
**Date:** 2026-12-05  
**Feature IDs:** **F04** (primary UI shell), supporting **F02** (roles), **F10** (reports menus), MVP subsets **F05/F08** (menu placement only)  
**Scope:** Design documentation only — **no code**, **no DB changes**, **no new business features**  
**Module target (implementation later):** primarily `asas_accounting_ui` (+ light menu/group wiring in related `asas_*`)

## Documents in this package

| # | File | Content |
|---|------|---------|
| 1 | [01_UX_AUDIT.md](01_UX_AUDIT.md) | Current-state audit findings |
| 2 | [02_INFORMATION_ARCHITECTURE.md](02_INFORMATION_ARCHITECTURE.md) | Proposed IA & app entry strategy |
| 3 | [03_ROLE_NAVIGATION.md](03_ROLE_NAVIGATION.md) | Role-based navigation maps |
| 4 | [04_DESIGN_SYSTEM.md](04_DESIGN_SYSTEM.md) | ASAS Design System (Arabic-first) |
| 5 | [05_WIREFRAMES.md](05_WIREFRAMES.md) | Dashboard + daily-ops form wireframes |
| 6 | [06_SCREEN_MAPPING.md](06_SCREEN_MAPPING.md) | Screens ↔ Odoo models/actions |
| 7 | [07_IMPLEMENTATION_ROADMAP.md](07_IMPLEMENTATION_ROADMAP.md) | Prioritized build phases |
| 8 | [08_ACCEPTANCE_CRITERIA.md](08_ACCEPTANCE_CRITERIA.md) | UX acceptance criteria |

## Constraints (locked)

- Odoo 20 Community only · no Enterprise · no core patches · never restore `asas_account_base`
- Preserve accounting logic, ACLs, record rules, audit trails
- Do not invent tax/legal policies
- Do not expose sensitive financial aggregates beyond existing operational counts (task queues)
- Do not pull deferred F06/F07/F09/F11/F12 into this redesign
- Usability references: **Linear, Stripe, Ramp, Notion** (patterns only — not visual clones)

## Owner decision needed

Approve / request changes on this design package before any `-u` or UI implementation work.
