# Custom ERP Specs — Source of Truth

This directory is the **official project knowledge base** for the Odoo 20 Community custom ERP for **Daftar** (Syria).

It documents business scenarios, architecture, modules, data models, workflows, decisions, and change history for architecture/engineering, construction/contracting, IT/software, and shared back-office functions (accounting, purchasing, inventory, HR, project management).

## How Agents and Developers Must Use This

1. **Feature work**: read [`../PROJECT_CONTROL.md`](../PROJECT_CONTROL.md) → [FEATURE_INDEX.md](FEATURE_INDEX.md) for the Feature ID → only that feature’s primary/supporting specs. See [NAVIGATION.md](NAVIGATION.md) and workspace `AGENTS.md`.
2. **Before development**: read this README, then `01-overview/PROJECT_OVERVIEW.md`, `01-overview/ARCHITECTURE.md`, `01-overview/MODULE_REGISTRY.md`, and the relevant `modules/<module_name>.md`.
3. **For accounting work**: use FEATURE_INDEX (not the whole library). Folder map: [NAVIGATION.md](NAVIGATION.md).
4. **Before implementation**: read `06-delivery/DESIGN_CLOSURE_REPORT.md`, `06-delivery/FINAL_SPEC_AUDIT.md`, `02-decisions/DECISION_AND_BLOCKER_REGISTER.md`, `06-delivery/IMPLEMENTATION_BLUEPRINT.md`, and `06-delivery/END_TO_END_TEST_PLAN.md`.
5. **Verify against code**: treat current code under `custom_addons/` as the authority if docs and code disagree; fix the docs.
6. **After every code change**: update the affected specs, `FEATURE_PROGRESS.md`, and `PROJECT_CONTROL.md` — do not wait for a documentation request.

## Folder layout

```text
specs/
├── README.md / NAVIGATION.md / FEATURE_INDEX.md / FEATURE_PROGRESS.md
├── 01-overview/          # company, architecture, workflows, registry
├── 02-decisions/         # ADRs, blockers, known issues, changelog
├── 03-accounting/        # CoA, analytic, tax, audits, roadmap
├── 04-domains/           # advances, assets, inventory, payroll, budgets, reports, security, treasury, docs, migration
├── 05-infrastructure/    # environments, backup/DR
├── 06-delivery/          # blueprint, E2E tests, audit, design closure
└── modules/              # daftar_* module stubs
```

## Document Index

| File | Purpose |
|------|---------|
| [../PROJECT_CONTROL.md](../PROJECT_CONTROL.md) | Arabic owner board (Feature IDs F00–F12) |
| [FEATURE_INDEX.md](FEATURE_INDEX.md) | Feature ID → specs / deps / tests |
| [FEATURE_PROGRESS.md](FEATURE_PROGRESS.md) | Per-feature progress ledger |
| [CHATGPT_PROJECT_BRIEF.md](CHATGPT_PROJECT_BRIEF.md) | Compact handoff brief for external AIs (ChatGPT, etc.) |
| [NAVIGATION.md](NAVIGATION.md) | Spec library navigation by role |
| [PROJECT_OVERVIEW.md](01-overview/PROJECT_OVERVIEW.md) | Company domains, ERP goals, scope |
| [ARCHITECTURE.md](01-overview/ARCHITECTURE.md) | Technical architecture and module layering |
| [MODULE_REGISTRY.md](01-overview/MODULE_REGISTRY.md) | Inventory of all custom modules |
| [BUSINESS_WORKFLOWS.md](01-overview/BUSINESS_WORKFLOWS.md) | Cross-module business processes |
| [DATA_MODELS.md](01-overview/DATA_MODELS.md) | Models, fields, and relationships |
| [CHANGELOG.md](02-decisions/CHANGELOG.md) | Chronological project-level changes |
| [DECISIONS.md](02-decisions/DECISIONS.md) | Architecture and product decisions (ADR-style) |
| [KNOWN_ISSUES.md](02-decisions/KNOWN_ISSUES.md) | Bugs, limitations, and risks |
| [ACCOUNTING_CORE_AUDIT.md](03-accounting/ACCOUNTING_CORE_AUDIT.md) | Source audit of Community accounting |
| [ACCOUNTING_FEATURE_MATRIX.md](03-accounting/ACCOUNTING_FEATURE_MATRIX.md) | Feature-by-feature Community vs custom matrix |
| [ACCOUNTING_ROADMAP.md](03-accounting/ACCOUNTING_ROADMAP.md) | Custom accounting module plan and order |
| [ux-redesign/README.md](03-accounting/ux-redesign/README.md) | F04 UX Redesign Phase 1 (design only; owner review) |
| [ANALYTIC_ACCOUNTING_DESIGN.md](03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md) | Departments & project analytic design (flexible plans) |
| [CHART_OF_ACCOUNTS_DESIGN.md](03-accounting/CHART_OF_ACCOUNTS_DESIGN.md) | Proposed Daftar management CoA (not finance-approved) |
| [ADVANCES_AND_PREPAYMENTS_DESIGN.md](04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md) | Employee advances + commercial prepayments (not finance/legal-approved) |
| [ASSET_MANAGEMENT_DESIGN.md](04-domains/ASSET_MANAGEMENT_DESIGN.md) | Fixed assets register & depreciation (not finance/legal-approved) |
| [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md) | Inventory valuation & project cost accounting (not finance/legal-approved) |
| [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) | Payroll GL, settlements & project labor (not finance/legal/HR-approved) |
| [BUDGET_MANAGEMENT_DESIGN.md](04-domains/BUDGET_MANAGEMENT_DESIGN.md) | Budgets & financial controls (not finance/legal-approved) |
| [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md) | Financial statements & dashboards (not finance/legal-approved) |
| [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) | Roles, SoD, approvals, audit controls (not finance/legal/HR/IT-security-approved) |
| [DESIGN_CLOSURE_REPORT.md](06-delivery/DESIGN_CLOSURE_REPORT.md) | Phase 1 design closure verdict (**DESIGN COMPLETE**; not production approval) |
| [FINAL_SPEC_AUDIT.md](06-delivery/FINAL_SPEC_AUDIT.md) | Cross-specification quality audit (2026-11-26; closure 2026-11-28); not production approval |
| [DECISION_AND_BLOCKER_REGISTER.md](02-decisions/DECISION_AND_BLOCKER_REGISTER.md) | Consolidated open decisions & blockers |
| [IMPLEMENTATION_BLUEPRINT.md](06-delivery/IMPLEMENTATION_BLUEPRINT.md) | Phased implementation roadmap (design only — not executed) |
| [END_TO_END_TEST_PLAN.md](06-delivery/END_TO_END_TEST_PLAN.md) | Cross-module test matrix & sample lifecycle UAT |
| [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md) | Cutover, opening TB, subledgers, recon (not finance-approved) |
| [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md) | Syrian tax & statutory architecture (not finance/legal-approved; no rates activated) |
| [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) | Bank recon & treasury (not finance/legal-approved; Community native-first) |
| [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) | Attachments & accounting archive (not finance/legal-approved; native `ir.attachment` first) |
| [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](05-infrastructure/INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md) | DEV/UAT/PROD environments & release (not IT/production-approved; not production-ready) |
| [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md) | Paired DB+filestore backup & DR (not IT/production-approved; drills open) |
| [modules/](modules/) | Per-module specifications |

## Status Legend

| Status | Meaning |
|--------|---------|
| `planned` | Agreed intent; not implemented in code |
| `design` | Design documented; no installable module folder |
| `in_progress` | Partial implementation exists |
| `implemented` | Present and reflected in code |
| `deprecated` | Removed or must not be extended/restored |

## Current Snapshot

- **Phase**: **Phase 1 — Accounting Foundation Design** — **DESIGN COMPLETE** 2026-11-28 ([DESIGN_CLOSURE_REPORT.md](06-delivery/DESIGN_CLOSURE_REPORT.md)); documentation only; no custom modules implemented — **not** finance/legal-approved; **not** production-ready; implementation readiness **low**.
- **Odoo version**: 20 Community
- **Company**: Daftar (Syria); company currency **USD**; **SYP** for transactions (ADR-008)
- **Custom modules**: none installable; `daftar_account_base` **deprecated / intentionally deleted — do not restore**; designs only: `daftar_security_access`, `daftar_analytic_accounting`, `daftar_employee_advances`, `daftar_asset_management`, `daftar_project_costing` (thin/deferred), `daftar_payroll_accounting`, `daftar_budget_management`, `daftar_account_reports`
- **Addons root**: `custom_addons/` (on `addons_path`)
- **Accounting audit**: completed 2026-11-23
- **Analytic design**: completed 2026-11-25 ([ANALYTIC_ACCOUNTING_DESIGN.md](03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md)); `project`/`project_account` source verification amended same day (native dept column; thinner custom scope)
- **Core accounting workflows**: designed 2026-11-26 ([BUSINESS_WORKFLOWS.md](01-overview/BUSINESS_WORKFLOWS.md) WF-ACC-001..017); ADR-011 proposed; advances WF-ACC-009/018/019; assets WF-ACC-010; inventory/project WF-PUR/INV/PROJ same day
- **Chart of Accounts**: design proposal 2026-11-26 ([CHART_OF_ACCOUNTS_DESIGN.md](03-accounting/CHART_OF_ACCOUNTS_DESIGN.md)); ADR-012 proposed; **not finance-approved**
- **Advances & prepayments**: design proposal 2026-11-26; ADR-013; **not finance/legal-approved**
- **Fixed assets & depreciation**: design proposal 2026-11-26; ADR-014; **not finance/legal-approved**
- **Inventory & project costing**: design proposal 2026-11-26 ([INVENTORY_AND_PROJECT_COSTING_DESIGN.md](04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md)); ADR-015; stock/purchase/project **uninstalled** on `odoo_20`; **not finance/legal-approved**
- **Payroll & employee accounting**: design proposal 2026-11-26 ([PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md)); ADR-016; no `hr_payroll*`; HR apps **uninstalled** on `odoo_20`; **not finance/legal/HR-approved**
- **Budget management & financial controls**: design proposal 2026-11-26 ([BUDGET_MANAGEMENT_DESIGN.md](04-domains/BUDGET_MANAGEMENT_DESIGN.md)); ADR-017; Enterprise `account_budget` **absent**; **not finance/legal-approved**
- **Financial reports & management dashboards**: design proposal 2026-11-26 ([FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md)); ADR-018; Enterprise `account_reports` **absent**; **not finance/legal-approved**
- **Security, permissions & audit**: design proposal 2026-11-26 ([SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md)); ADR-019; thin `daftar_security_access`; **not finance/legal/HR/IT-security-approved**
- **Final cross-spec audit & blueprint**: 2026-11-26 — [FINAL_SPEC_AUDIT.md](06-delivery/FINAL_SPEC_AUDIT.md), [DECISION_AND_BLOCKER_REGISTER.md](02-decisions/DECISION_AND_BLOCKER_REGISTER.md), [IMPLEMENTATION_BLUEPRINT.md](06-delivery/IMPLEMENTATION_BLUEPRINT.md), [END_TO_END_TEST_PLAN.md](06-delivery/END_TO_END_TEST_PLAN.md)
- **Opening balances & data migration**: design proposal 2026-11-26 ([OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md)); ADR-020; **not** finance-approved; execute at blueprint P12
- **Syrian tax & statutory accounting**: design proposal 2026-11-26 ([SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md)); ADR-021; GATE-TAX-LEGAL-1; **not** finance/legal-approved; **no rates activated**
- **Bank reconciliation & treasury**: design proposal 2026-11-28 ([BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md)); ADR-022; live liquidity **101401–101404/101701**; **not** finance/legal-approved; `daftar_cash_bank` still conditional
- **Document management & archiving**: design proposal 2026-11-28 ([DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md)); ADR-023; native attachments first; optional `daftar_document_archive`; **not** finance/legal-approved
- **Infrastructure, environments, backup & DR**: design proposal 2026-11-28 ([INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](05-infrastructure/INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md), [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md)); ADR-024; **not** IT/production-approved; **not** production-ready; DOC-BK-1 drills open
- **Design closure**: 2026-11-28 — [DESIGN_CLOSURE_REPORT.md](06-delivery/DESIGN_CLOSURE_REPORT.md); Class A blockers none; Class B/C/D remain
- **Feature execution system**: 2026-11-28 — [`../PROJECT_CONTROL.md`](../PROJECT_CONTROL.md), [FEATURE_INDEX.md](FEATURE_INDEX.md) (F00–F12); next recommended **F00**
- **Specs initialized**: 2026-11-16
