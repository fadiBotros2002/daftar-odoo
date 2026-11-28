# Specs Navigation — ASAS Ventures

**Purpose**: Find documents by role without moving files (preserves relative links).  
**Owner control**: [`../PROJECT_CONTROL.md`](../PROJECT_CONTROL.md)  
**Feature catalog**: [FEATURE_INDEX.md](FEATURE_INDEX.md)

---

## 1. Owner-facing

| Document | Role |
|----------|------|
| [`../PROJECT_CONTROL.md`](../PROJECT_CONTROL.md) | Arabic progress board & Feature IDs |
| [FEATURE_INDEX.md](FEATURE_INDEX.md) | Technical Feature ID → specs map |
| [FEATURE_PROGRESS.md](FEATURE_PROGRESS.md) | Per-feature progress ledger |
| [DESIGN_CLOSURE_REPORT.md](DESIGN_CLOSURE_REPORT.md) | Design-phase closure verdict |

---

## 2. Feature catalog & execution plans

| Document | Role |
|----------|------|
| [IMPLEMENTATION_BLUEPRINT.md](IMPLEMENTATION_BLUEPRINT.md) | P0–P12 execution order (authority) |
| [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md) | Module-centric roadmap |
| [END_TO_END_TEST_PLAN.md](END_TO_END_TEST_PLAN.md) | Cross-module tests |
| [DECISION_AND_BLOCKER_REGISTER.md](DECISION_AND_BLOCKER_REGISTER.md) | Open decisions A/B/C/D |
| [FINAL_SPEC_AUDIT.md](FINAL_SPEC_AUDIT.md) | Cross-spec audit |

---

## 3. Architecture & decisions

| Document | Role |
|----------|------|
| [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) | Company scope |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Layering |
| [MODULE_REGISTRY.md](MODULE_REGISTRY.md) | Custom modules inventory |
| [DECISIONS.md](DECISIONS.md) | ADRs |
| [KNOWN_ISSUES.md](KNOWN_ISSUES.md) | KI-* |
| [DATA_MODELS.md](DATA_MODELS.md) | Proposed models |
| [CHANGELOG.md](CHANGELOG.md) | Chronological changes |
| [BUSINESS_WORKFLOWS.md](BUSINESS_WORKFLOWS.md) | WF-* catalog |

---

## 4. Domain design specs (by Feature ID)

| Feature | Primary design |
|---------|----------------|
| F00 | [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md), [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](BACKUP_AND_DISASTER_RECOVERY_DESIGN.md) |
| F01 | [CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md), [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md) |
| F02 | [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) |
| F03 | [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md) |
| F04 | [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](BANK_RECONCILIATION_AND_TREASURY_DESIGN.md), [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) |
| F05 | [ADVANCES_AND_PREPAYMENTS_DESIGN.md](ADVANCES_AND_PREPAYMENTS_DESIGN.md) |
| F06 | [ASSET_MANAGEMENT_DESIGN.md](ASSET_MANAGEMENT_DESIGN.md) |
| F07 | [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](INVENTORY_AND_PROJECT_COSTING_DESIGN.md) |
| F08 | [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) |
| F09 | [BUDGET_MANAGEMENT_DESIGN.md](BUDGET_MANAGEMENT_DESIGN.md) |
| F10–F11 | [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md) |
| F12 | [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md) |

**Audits / matrices:** [ACCOUNTING_CORE_AUDIT.md](ACCOUNTING_CORE_AUDIT.md), [ACCOUNTING_FEATURE_MATRIX.md](ACCOUNTING_FEATURE_MATRIX.md)

---

## 5. Module specifications

| Path | Role |
|------|------|
| [modules/](modules/) | Per-module stubs (`asas_*`) |
| [modules/asas_account_base.md](modules/asas_account_base.md) | **Deprecated — do not restore** |

---

## 6. Ops / infra

| Document | Role |
|----------|------|
| [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md) | Environments & release |
| [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](BACKUP_AND_DISASTER_RECOVERY_DESIGN.md) | Backup & DR |

---

Files stay in place under `specs/` (and `PROJECT_CONTROL.md` at `custom_addons/`). Indexes only — no physical moves.
