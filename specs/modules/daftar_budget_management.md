# daftar_budget_management

## A. Module Overview

- **Technical name**: `daftar_budget_management`
- **Display name**: Daftar Budget Management
- **Business purpose**: Provide monetary budgeting and financial controls for Daftar on Odoo 20 Community — company/department/project operating and capital budgets, revisions, commitment/actual/available calculations, warn/block spend controls, and over-budget exceptions — **without** posting budget approvals to the GL. Consumes native analytic actuals, purchase open quantities, and (when installed) stock/project bridges.
- **Current status**: `design` (documented; **no** installable module folder)
- **Version**: n/a (not scaffolded)
- **Dependencies** (`depends` proposed): `account`, `analytic`, `mail`; soft/optional: `purchase`, `project`, `hr_expense`, `stock`, `daftar_analytic_accounting`, `daftar_asset_management`, `daftar_payroll_accounting`
- **Related modules**: Analytic seed/design; inventory/project costing (commitments / Path 1–2); payroll & assets for labor/capex actuals; later `daftar_account_reports` / `daftar_financial_dashboard`
- **Do not depend on / restore**: `daftar_account_base` (ADR-010); Enterprise `account_budget` / Approvals (absent from Community)

Full design: [../BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md) (ADR-017).

## B. Business Scenarios

### Scenario: Activate project operating budget (WF-BUD-001)
- **Actors / roles**: PM (owner), Controller
- **Business requirements**: Define period lines by category (materials/labor/subcon/OH); approve and activate; no journal entry
- **Preconditions**: Analytic project account exists; CoA category maps agreed; purchase/project installed for live controls
- **Steps**: Draft → submit → approve (sets original) → activate
- **Expected results**: Current approved \(B\) controls spend; reports show \(A/C/R/V/Avail\)
- **Exceptions**: Missing analytic on PO/bill → gap in \(A\)/\(C\) (reconciliation flags)

### Scenario: Controlled PO with hard block + exception (WF-BUD-003 / 005)
- **Actors / roles**: Purchaser, Budget owner, Controller
- **Business requirements**: Block confirm when \(Avail <\) incremental commitment; allow exception with SoD
- **Preconditions**: Active budget line; control mode = block for PO
- **Steps**: Confirm PO → block → exception approve → re-confirm
- **Expected results**: PO confirmed; exception audit; \(C\) increased; still no budget GL
- **Exceptions**: Split analytic distribution across two budgets; SYP PO converted via company-currency amounts

### Scenario: Path 1 materials vs budget (anti double-count)
- **Actors / roles**: Warehouse, Accounting, PM
- **Business requirements**: Inventory bill must not consume project opex budget; issue/analytic must
- **Preconditions**: ADR-015 Path 1; `project_stock_account` + `analytic_costs`
- **Steps**: PO → receive → bill to inventory → issue to project
- **Expected results**: \(C\)/\(R\) unwind correctly; \(A\) rises on issue only
- **Exceptions**: Misconfigured analytic_costs → understated \(A\) (period reconciliation)

### Scenario: Budget revision & period close (WF-BUD-002 / 004)
- **Actors / roles**: Owner, Controller
- **Business requirements**: Increase/reclass with audit; close with variance/FAC snapshot
- **Preconditions**: Active budget
- **Steps**: Revision pack → approve → later reconcile → close
- **Expected results**: Original preserved; current updated; closed read-only
- **Exceptions**: Revision during open exceptions — policy BUD-REV-CTRL-1

**Out of scope for pilot:** cash-flow forecasting engine; statutory appropriation; Enterprise Budget UI; hard dependency on OCA `account_budget_oca` (BUD-OCA-1).

## C. Technical Architecture

- **New models (proposed)**: `daftar.budget`, `daftar.budget.line`, `daftar.budget.revision` (+ lines), `daftar.budget.category` (or type), optional `daftar.budget.reservation`, `daftar.budget.exception`, control config on company/settings
- **Inherited (thin)**: `purchase.order` / POL (confirm checks), `account.move` (post checks), optional `hr.expense`, `project.project` smart button
- **Computed measures**: Actual \(A\), Commitment \(C\), Received-not-billed \(R\), Reserved \(V\), Available, Variance, FAC — from native sources per design §4
- **GL**: **None** on budget lifecycle; native moves remain SoT for balances
- **Security**: budget user / manager / controller groups; record rules by owner/dept/project; SoD on exceptions
- **Menus/reports**: Accounting → Budgets; vs Actual; commitments; revisions; exceptions; period reconciliation
- **No Enterprise**: no `account_budget`

## D. Implemented Features

| Feature | Status |
|---------|--------|
| Design documentation | `design` (2026-11-26) |
| Installable code | **not started** |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-11-26 | Module spec created at `design`; points to budget management design doc | Phase 1 foundation; registry requires per-module spec | `modules/daftar_budget_management.md`, `BUDGET_MANAGEMENT_DESIGN.md` |
