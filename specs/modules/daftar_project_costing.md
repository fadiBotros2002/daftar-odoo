# daftar_project_costing

## A. Module Overview

- **Technical name**: `daftar_project_costing`
- **Display name**: Daftar Project Costing
- **Business purpose**: Thin layer over native Community stock/purchase/project/analytic for **project cost sheets**, **margin views**, optional **WIP capitalize/release helpers**, and configuration defaults (e.g. analytic costs on project-issue picking types). Does **not** replace `stock.move`, valuation, or `account.analytic.*`.
- **Current status**: `design` (documented; **no** installable module folder; **defer coding until native pilot** — PC-MOD-1)
- **Version**: n/a (not scaffolded)
- **Dependencies** (`depends` proposed): `account`, `analytic`, `project`, `project_account`; optional `stock_account`, `project_stock_account`, `purchase`
- **Related modules**: `daftar_analytic_accounting` (dept plan seed); `daftar_budget_management` (budgets); `daftar_account_reports` (legal statements); native stock/purchase stack
- **Do not depend on / restore**: `daftar_account_base` (ADR-010); Enterprise profitability / `account_budget`

Full design: [../INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md) (ADR-015).

## B. Business Scenarios

### Scenario: Project cost sheet / margin (WF-PROJ-004)
- **Actors**: PM, Finance Controller
- **Requirements**: Aggregate materials, labor (timesheet analytic), subcontractors, expenses, allocated OH vs revenue analytic
- **Preconditions**: Project app + analytic lines flowing from bills/issues/timesheets
- **Expected results**: Margin view without Enterprise project update profitability
- **Exceptions**: Double-counted materials if Path 1+2 mixed — SOP / optional warning

### Scenario: WIP helper (WF-PROJ-005) — optional
- **Actors**: Controller
- **Requirements**: Capitalize/release **110500** only if C-REV-1 adopts WIP
- **Preconditions**: Finance policy approved — **not** default pilot
- **Expected results**: Balanced JEs linked to project

## C. Technical Architecture

- **New models (proposed)**: cost report transient/SQL; optional `daftar.project.wip.move`
- **Reuse**: `account.analytic.line`, `stock.move`, `account.move`, `project.project`
- **Security**: publish margin / post WIP = Controller
- **No** custom valuation engine

## D. Implemented Features

| Feature | Status |
|---------|--------|
| Design documentation | `design` (2026-11-26) |
| Installable code | **not started** (intentionally deferred) |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-11-26 | Module spec created at `design`; points to inventory/project costing design | Phase 1 foundation; justify thin custom only after native pilot | `modules/daftar_project_costing.md`, `INVENTORY_AND_PROJECT_COSTING_DESIGN.md` |
