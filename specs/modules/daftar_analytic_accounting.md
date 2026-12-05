# daftar_analytic_accounting

## A. Module Overview

- **Technical name**: `daftar_analytic_accounting`
- **Display name**: Daftar Analytic Accounting
- **Business purpose**: Thin seed for Daftar **Departments** analytic plan and starter department accounts. Does **not** replace native `analytic` / `project` engines.
- **Current status**: `implemented` (DEV seed on `odoo_20`)
- **Version**: `20.0.1.0.0`
- **Dependencies**: `analytic`, `account`, `project`
- **Design doc**: [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md) (ADR-009)
- **Evidence**: [F03_STEP2_DEPARTMENTS_SEED.md](../03-accounting/F03_STEP2_DEPARTMENTS_SEED.md)

## B. Business Scenarios

### Scenario: Seed Departments plan
- **Status**: `implemented`
- **Steps**: Install module → Departments plan + 4 starter accounts appear
- **Expected**: Native `x_plan{id}_id` on projects/analytic lines; applicability optional

## C. Technical Architecture

- **New models**: none
- **Data**: `data/daftar_analytic_departments_data.xml` (`noupdate=1`)
- **XML IDs**: `analytic_plan_departments`, `analytic_dept_architecture|construction|it|admin`

## D. Implemented Features

| Feature | Status | Notes |
|---------|--------|-------|
| Departments plan seed | `implemented` | optional applicability |
| Starter department accounts | `implemented` | 4 accounts |
| Native project dept column | `native` | `x_plan2_id` after seed |
| Custom auto-create analytic | `design` | gated on D9 |

## E. Change History

| Date | What | Why | Files |
|------|------|-----|-------|
| 2026-11-26 | Spec stub (design) | Registry completeness | this file |
| 2026-11-30 | Module + seed installed on `odoo_20` | F03-2 | `daftar_analytic_accounting/**`; F03_STEP2… |
