# Module Specifications

One file per custom module: `<technical_module_name>.md`.

Module specs:

- [daftar_account_base.md](daftar_account_base.md) — **deprecated**; intentionally deleted; **do not restore**

Design docs (no module folder yet):

- [daftar_analytic_accounting.md](daftar_analytic_accounting.md) — status **design**; full design [../ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md)
- [../ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md) — advances/prepayments; module [daftar_employee_advances.md](daftar_employee_advances.md) status **design**
- [../ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md) — fixed assets & depreciation; module [daftar_asset_management.md](daftar_asset_management.md) status **design**
- [../INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md) — inventory & project costing; module [daftar_project_costing.md](daftar_project_costing.md) status **design** (thin; after native pilot)
- [../PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) — payroll & employee accounting; module [daftar_payroll_accounting.md](daftar_payroll_accounting.md) status **design**
- [../BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md) — budgets & financial controls; module [daftar_budget_management.md](daftar_budget_management.md) status **design**
- [../FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md) — financial statements & dashboards; module [daftar_account_reports.md](daftar_account_reports.md) status **design**
- [../SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) — roles, SoD, audit; module [daftar_security_access.md](daftar_security_access.md) status **design**

Other modules: [../MODULE_REGISTRY.md](../01-overview/MODULE_REGISTRY.md), [../ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md).

Phase: **Phase 1 — Accounting Foundation Design**. No custom modules are `implemented`.

Use this template when creating a new module spec.

---

```markdown
# <technical_module_name>

## A. Module Overview

- **Technical name**:
- **Display name**:
- **Business purpose**:
- **Current status**: planned | design | in_progress | implemented | deprecated
- **Version**:
- **Dependencies** (`depends`):
- **Related modules**:

## B. Business Scenarios

### Scenario: <name>
- **Actors / roles**:
- **Business requirements**:
- **Preconditions**:
- **Steps**:
- **Expected results**:
- **Exceptions / edge cases**:

## C. Technical Architecture

- **Odoo models used**:
- **Inherited models**:
- **New models**:
- **Fields and relationships**:
- **Computed fields**:
- **Constraints**:
- **Security rules** (groups, ACLs, record rules):
- **XML views**:
- **Menus and actions**:
- **Scheduled actions**:
- **External integrations**:

## D. Implemented Features

### Feature: <name>
- **Business scenario**:
- **Implementation details**:
- **Important methods and fields**:
- **Related file paths**:
- **Dependencies**:
- **Status**: planned | design | in_progress | implemented | deprecated

## E. Change History

### YYYY-MM-DD — <title>
- **What changed**:
- **Why**:
- **Affected files**:
- **Affected workflows**:
- **Compatibility**:
```
