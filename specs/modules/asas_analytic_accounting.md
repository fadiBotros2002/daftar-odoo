# asas_analytic_accounting

## A. Module Overview

- **Technical name**: `asas_analytic_accounting`
- **Display name**: ASAS Analytic Accounting
- **Business purpose**: Thin seed/validation/UX for ASAS **Departments** analytic plan and starter department accounts; optional helpers for project analytic completeness. Does **not** replace native `analytic` / `project` engines or invent a parallel department master. Project↔department uses native `analytic.plan.fields.mixin` column when the Departments plan exists (ADR-009).
- **Current status**: `design`
- **Version**: —
- **Dependencies** (`depends`): `analytic`, `account`, `project` (proposed)
- **Related modules**: Consumed by reports, budgets, project costing, payroll analytic; does **not** depend on deprecated `asas_account_base`
- **Design doc**: [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md) (ADR-009 accepted design)

## B. Business Scenarios

### Scenario: Seed Departments plan
- **Actors / roles**: Finance / Accounting Admin
- **Business requirements**: Create root Departments plan + starter analytic accounts editable in UI without code changes for new departments
- **Preconditions**: Analytic Accounting enabled; Project Plan intact
- **Steps**: Install/configure module or run seed data → rename/archive departments as needed
- **Expected results**: Departments appear as plan column on `project.project` and on analytic distribution
- **Exceptions / edge cases**: Project app not installed (D8) → analytic-only projects under Project Plan

### Scenario: Optional project analytic validation
- **Actors / roles**: PM, Finance
- **Business requirements**: Ensure projects used for costing have Project Plan `account_id` when required
- **Preconditions**: D8/D9 decisions
- **Steps**: Create project → analytic auto or manual → optional dept column
- **Expected results**: Postings can distribute to project ± department
- **Exceptions / edge cases**: Timesheet-driven auto-create vs thin custom (D9)

## C. Technical Architecture

- **Odoo models used**: `account.analytic.plan`, `account.analytic.account`, `account.analytic.distribution.model`, `project.project`
- **Inherited models**: Thin inherit on `project.project` only if validation/UX exceeds native mixin
- **New models**: None required for seed-only scope
- **Security rules**: Native analytic + project groups
- **XML views**: Optional seed menus; no parallel department app
- **Menus and actions**: Under Accounting → Configuration / Analytic
- **Scheduled actions**: None
- **External integrations**: None

## D. Implemented Features

| Feature | Status | Notes |
|---------|--------|-------|
| Departments plan seed | design | Not coded |
| Starter department accounts | design | Not coded |
| Native project dept column | native capable | No custom M2O by default |
| Custom auto-create analytic | design optional | Gated on D9 |

## E. Change History

### 2026-11-26 — Module stub created
- **What changed**: Added `modules/asas_analytic_accounting.md` pointing to existing design (registry completeness for final spec audit).
- **Why**: Every custom module requires a module spec file; design lived only at specs root.
- **Affected files**: `modules/asas_analytic_accounting.md`, `modules/README.md`
- **Affected workflows**: WF-ANA-001/002
- **Compatibility**: documentation-only; no module folder
