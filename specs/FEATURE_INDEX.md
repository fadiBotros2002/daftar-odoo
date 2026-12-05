# Feature Index — Daftar Accounting

**Status**: stable feature catalog for execution routing  
**Date locked**: 2026-11-28  
**Owner control (Arabic)**: [`../PROJECT_CONTROL.md`](../PROJECT_CONTROL.md)  
**Progress log**: [FEATURE_PROGRESS.md](FEATURE_PROGRESS.md)  
**Blueprint authority**: [IMPLEMENTATION_BLUEPRINT.md](06-delivery/IMPLEMENTATION_BLUEPRINT.md)  

**Stability rule:** Feature IDs **F00–F12** are permanent. Do **not** renumber. Add new work as F13+ only if a new blueprint phase is formally added.

**Readiness legend:** `DESIGNED` | `BLOCKED` | `READY` | `IN_PROGRESS` | `IMPLEMENTED` | `TESTED` | `APPROVED`  
Never mark `IMPLEMENTED` without code/config evidence and tests.

---

## Quick map (Blueprint phase → Feature ID)

| Feature ID | Blueprint | Name |
|------------|-----------|------|
| F00 | P0 | Infrastructure, environments, backup & DR |
| F01 | P1 | CoA, journals, USD/SYP (+ tax architecture gates) |
| F02 | P2 | Security, permissions & audit access |
| F03 | P3 | Analytic departments & projects |
| F04 | P4 | Core AR/AP, payments, bank/treasury (+ document SOP) |
| F05 | P5 | Advances & prepayments |
| F06 | P6 | Fixed assets & depreciation |
| F07 | P7 | Inventory & project costing |
| F08 | P8 | Payroll & employee accounting |
| F09 | P9 | Budget management & controls |
| F10 | P10 | Financial reports |
| F11 | P11 | Management dashboards |
| F12 | P12 + P12a | E2E testing, opening balances, migration, GO readiness |

---

## F00 — Infrastructure, environments, backup & DR

| Field | Value |
|-------|-------|
| **Phase** | P0 |
| **Scope** | DEV/UAT/PROD isolation; Python ≥3.12; addons_path; paired DB+filestore backup; restore drills; release hygiene |
| **Primary spec** | [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](05-infrastructure/INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md) |
| **Supporting** | [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md), [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) (DOC-BK-1), [ARCHITECTURE.md](01-overview/ARCHITECTURE.md) |
| **Modules** | None custom; OS/Odoo/PostgreSQL ops |
| **Dependencies** | None (first executable feature) |
| **Open decisions** | INFRA-HOST-1, INFRA-RESIDE-1, INFRA-PY-1, INFRA-RPO-1, INFRA-RTO-1, INFRA-OFFSITE-1, DOC-BK-1, KI-001, KI-002, KI-008, KI-028 |
| **Tests** | T-INFRA-01..10; T-BDR-01..12 ([END_TO_END_TEST_PLAN.md](06-delivery/END_TO_END_TEST_PLAN.md)) |
| **Readiness** | **TESTED** (local DEV: launch + paired backup/restore + scripts); PROD hardening still **open** (INFRA-HOST/RPO/RTO/offsite) |
| **ADR** | ADR-024 |

---

## F01 — CoA, journals, USD/SYP & tax architecture

| Field | Value |
|-------|-------|
| **Phase** | P1 |
| **Scope** | Management CoA Preserve+Add; journals; company currency USD + SYP txns; tax engine placeholders; **no invented rates** |
| **Primary spec** | [CHART_OF_ACCOUNTS_DESIGN.md](03-accounting/CHART_OF_ACCOUNTS_DESIGN.md) |
| **Supporting** | [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md), [BUSINESS_WORKFLOWS.md](01-overview/BUSINESS_WORKFLOWS.md), [ACCOUNTING_CORE_AUDIT.md](03-accounting/ACCOUNTING_CORE_AUDIT.md), [ACCOUNTING_FEATURE_MATRIX.md](03-accounting/ACCOUNTING_FEATURE_MATRIX.md) |
| **Modules** | Native `account`; packaging per C-PACK-1 (**never** `daftar_account_base`) |
| **Dependencies** | F00 recommended first |
| **Open decisions** | ADR-012, C-*, KI-015, GATE-TAX-LEGAL-1, C-TAX-*, TAX-*, KI-004, KI-025 (**KI-010 verified 2026-11-29** — company currency USD) |
| **Tests** | Currency verify (**PASS**); CoA mapping QA; T-TAX-* when rates approved |
| **Readiness** | **IMPLEMENTED** (DEV management scope) — `F01_CLOSE_DEV.md`; USD cash gap closed 2026-12-05 (`F01_ADD_101500.md`); GATE-TAX-LEGAL-1 remains for GO only |
| **ADR** | ADR-012, ADR-021, ADR-008 |

**Liquidity authority:** 101401 Bank USD (`BNK1`) · 101200 Bank SYP (`BNKS`) · 101500 Cash USD (`CSH1`) · 101510 Cash SYP (`CSHS`) · 101402 Suspense · 101403 OR · 101404 OP · 101701 Transit.

---

## F02 — Security, permissions & audit

| Field | Value |
|-------|-------|
| **Phase** | P2 |
| **Scope** | Role packs, SoD, locks, audit visibility; thin `daftar_security_access` if SEC-MOD-1 |
| **Primary spec** | [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) |
| **Supporting** | [modules/daftar_security_access.md](modules/daftar_security_access.md), [BUSINESS_WORKFLOWS.md](01-overview/BUSINESS_WORKFLOWS.md) WF-SEC-* |
| **Modules** | Native groups; optional `daftar_security_access` |
| **Dependencies** | F00; F01 for meaningful accounting ACL pilot |
| **Open decisions** | SEC-THRESH-1, SEC-AUDIT-1, KI-022 (GO); SEC-MOD-1/KI-005 mitigated in DEV |
| **Tests** | Unit imply/ACL **13/13 PASS**; full T-SEC-01..16 multi-app still deferred |
| **Readiness** | **IMPLEMENTED** (DEV on `odoo_20` — `daftar_security_access` 20.0.1.1.0); not finance/legal GO |
| **ADR** | ADR-019 |
| **Evidence** | [F02_DEV_PACKAGE.md](04-domains/F02_DEV_PACKAGE.md) |

---

## F03 — Analytic departments & projects

| Field | Value |
|-------|-------|
| **Phase** | P3 |
| **Scope** | Flexible analytic plans; project↔department; seed/validation via thin custom |
| **Primary spec** | [ANALYTIC_ACCOUNTING_DESIGN.md](03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md) |
| **Supporting** | [modules/daftar_analytic_accounting.md](modules/daftar_analytic_accounting.md), [BUSINESS_WORKFLOWS.md](01-overview/BUSINESS_WORKFLOWS.md) WF-ANA-* |
| **Modules** | Native `analytic`, `project` / `project_account`; `daftar_analytic_accounting` |
| **Dependencies** | F01; KI-012 project install |
| **Open decisions** | D9 still open (pilot=manual helper); D4 optional DEV lean; D5/D7 later; D8 accepted DEV |
| **Tests** | Sample project distribution key verified; invoice/bill analytic posting deferred to F04 |
| **Readiness** | **IMPLEMENTED** (DEV on `odoo_20`); not finance GO |
| **ADR** | ADR-009 |
| **Evidence** | [F03_CLOSE_DEV.md](03-accounting/F03_CLOSE_DEV.md), [F03_STEP3_SAMPLE_PROJECT.md](03-accounting/F03_STEP3_SAMPLE_PROJECT.md) |

---

## F04 — Core AR/AP, payments, bank/treasury & document SOP

| Field | Value |
|-------|-------|
| **Phase** | P4 |
| **Scope** | Customer/vendor invoices; payments via OR/OP; bank statements; transfers via 101701; attachment SOP |
| **Primary spec** | [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) |
| **Supporting** | [BUSINESS_WORKFLOWS.md](01-overview/BUSINESS_WORKFLOWS.md) WF-ACC-001..017 / WF-TREAS-*, [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md), [CHART_OF_ACCOUNTS_DESIGN.md](03-accounting/CHART_OF_ACCOUNTS_DESIGN.md) |
| **Modules** | Native `account`; **`daftar_accounting_ui`** (F04-UI-1 draft invoice UI); conditional `daftar_cash_bank` (TREAS-UX-1); conditional `daftar_document_archive` (DOC-MOD-1) |
| **Dependencies** | F01, F02; F03 recommended for analytic on postings |
| **Open decisions** | TREAS-*, KI-006, KI-026, DOC-*, KI-027, W-APPR-1, W-FX-1 |
| **Tests** | T-AR-*, T-AP-*, T-BNK-*, T-TREAS-01..16, T-DOC-*; UI: see `daftar_accounting_ui/INSTALL_AND_UI_TEST.md` |
| **Readiness** | **IN_PROGRESS** (MVP V1 UI on DEV); **UX Redesign Phase 1 = DESIGN** (2026-12-05) awaiting owner approval before code |
| **ADR** | ADR-011, ADR-022, ADR-023 |
| **Evidence** | [F04_STEP1_BASELINE.md](04-domains/F04_STEP1_BASELINE.md) … [F04_STEP6_VENDOR_BILL_PAYMENT.md](04-domains/F04_STEP6_VENDOR_BILL_PAYMENT.md); [ux-redesign/README.md](03-accounting/ux-redesign/README.md) |
| **UI sub-track** | `daftar_accounting_ui` **20.0.3.0.0** MVP pack; redesign proposal: Arabic-first role workspaces — **no implementation yet** |

---

## F05 — Advances & prepayments

| Field | Value |
|-------|-------|
| **Phase** | P5 |
| **Scope** | Employee advances (custom); commercial DP/prepaid (native config) |
| **Primary spec** | [ADVANCES_AND_PREPAYMENTS_DESIGN.md](04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md) |
| **Supporting** | [modules/daftar_employee_advances.md](modules/daftar_employee_advances.md), [BUSINESS_WORKFLOWS.md](01-overview/BUSINESS_WORKFLOWS.md) WF-ACC-009/018/019 |
| **Modules** | `daftar_employee_advances`; native sale/purchase DP → 212000 / 112000 |
| **Dependencies** | F04; HR for employee advances; F08 bridge ADV-PAY-1 |
| **Open decisions** | ADV-*, KI-016, C-EMP-1 |
| **Tests** | T-ADV-* (MVP suite in `daftar_employee_advances/tests`) |
| **Readiness** | **IN_PROGRESS** (MVP salary-advance subset on `odoo_20` 2026-12-02 — not finance/legal GO) |
| **ADR** | ADR-013 |
| **Evidence** | [MVP_V1_EXT_EXPENSES_PAYROLL_ADVANCES.md](03-accounting/MVP_V1_EXT_EXPENSES_PAYROLL_ADVANCES.md) |

---

## F06 — Fixed assets & depreciation

| Field | Value |
|-------|-------|
| **Phase** | P6 |
| **Scope** | Asset register, depreciation moves, dispose/impair (no Community `account_asset`) |
| **Primary spec** | [ASSET_MANAGEMENT_DESIGN.md](04-domains/ASSET_MANAGEMENT_DESIGN.md) |
| **Supporting** | [modules/daftar_asset_management.md](modules/daftar_asset_management.md) |
| **Modules** | `daftar_asset_management` |
| **Dependencies** | F01 (NEW GL codes); F04 for bill capitalization path |
| **Open decisions** | FA-*, FA-GL-NEW, KI-017 |
| **Tests** | Asset UAT §13 design; NBV↔GL |
| **Readiness** | **BLOCKED** |
| **ADR** | ADR-014 |

---

## F07 — Inventory & project costing

| Field | Value |
|-------|-------|
| **Phase** | P7 |
| **Scope** | Stock valuation (no SVL in Odoo 20); project material cost; anti double-count Path 1/2 |
| **Primary spec** | [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md) |
| **Supporting** | [modules/daftar_project_costing.md](modules/daftar_project_costing.md), [ANALYTIC_ACCOUNTING_DESIGN.md](03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md) |
| **Modules** | Native `stock`/`purchase`/`project_*`; thin `daftar_project_costing` if PC-MOD-1 |
| **Dependencies** | F03; KI-012 installs; F01 inventory GL |
| **Open decisions** | INV-*, C-REV-1, PC-*, KI-018 |
| **Tests** | Design §13; Path double-count negatives |
| **Readiness** | **BLOCKED** |
| **ADR** | ADR-015 |

---

## F08 — Payroll & employee accounting

| Field | Value |
|-------|-------|
| **Phase** | P8 |
| **Scope** | Payroll run/GL (no `hr_payroll*` in Community); statutory placeholders until legal rates |
| **Primary spec** | [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) |
| **Supporting** | [modules/daftar_payroll_accounting.md](modules/daftar_payroll_accounting.md), [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md) |
| **Modules** | Native `hr*`; `daftar_payroll_accounting` |
| **Dependencies** | F02; F05 advances bridge; KI-019 HR install |
| **Open decisions** | PAY-*, ADV-LEGAL-1, KI-019, statutory tax |
| **Tests** | Design §12 UAT; MVP suite in `daftar_payroll_accounting/tests` |
| **Readiness** | **IN_PROGRESS** (MVP simple payroll on `odoo_20` 2026-12-02 — no statutory rates; not GO) |
| **ADR** | ADR-016 |
| **Evidence** | [MVP_V1_EXT_EXPENSES_PAYROLL_ADVANCES.md](03-accounting/MVP_V1_EXT_EXPENSES_PAYROLL_ADVANCES.md) |

---

## F09 — Budget management & controls

| Field | Value |
|-------|-------|
| **Phase** | P9 |
| **Scope** | Budgets, commitments, Avail = B−A−C−R−V; no GL on budget approve |
| **Primary spec** | [BUDGET_MANAGEMENT_DESIGN.md](04-domains/BUDGET_MANAGEMENT_DESIGN.md) |
| **Supporting** | [modules/daftar_budget_management.md](modules/daftar_budget_management.md) |
| **Modules** | `daftar_budget_management` (no Enterprise `account_budget`) |
| **Dependencies** | F03; purchase/project for live controls |
| **Open decisions** | BUD-*, KI-020 |
| **Tests** | Formula/over-budget cases in design |
| **Readiness** | **BLOCKED** |
| **ADR** | ADR-017 |

---

## F10 — Financial reports

| Field | Value |
|-------|-------|
| **Phase** | P10 |
| **Scope** | BS, P&L, TB, GL, Partner Ledger, Aged AR/AP, CFS pilot; AML source; no Enterprise `account_reports` |
| **Primary spec** | [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md) |
| **Supporting** | [modules/daftar_account_reports.md](modules/daftar_account_reports.md), [CHART_OF_ACCOUNTS_DESIGN.md](03-accounting/CHART_OF_ACCOUNTS_DESIGN.md) (999998/999999) |
| **Modules** | `daftar_account_reports` |
| **Dependencies** | Posted pilot data from F04+; F01 CoA maps |
| **Open decisions** | RPT-*, KI-003, KI-021 |
| **Tests** | UAT-RPT-*; REC/CFS-REC |
| **Readiness** | **BLOCKED** |
| **ADR** | ADR-018 |

---

## F11 — Management dashboards

| Field | Value |
|-------|-------|
| **Phase** | P11 |
| **Scope** | Executive views consuming report services |
| **Primary spec** | [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md) (dashboard sections) |
| **Supporting** | [ACCOUNTING_ROADMAP.md](03-accounting/ACCOUNTING_ROADMAP.md) (`daftar_financial_dashboard`) |
| **Modules** | `daftar_financial_dashboard` (planned) |
| **Dependencies** | F10 |
| **Open decisions** | Dashboard UX (deferred wireframes) |
| **Tests** | Role-based dashboard smoke |
| **Readiness** | **BLOCKED** (late) |
| **ADR** | ADR-018 (consumer) |

---

## F12 — Testing, opening balances, migration & GO readiness

| Field | Value |
|-------|-------|
| **Phase** | P12 + P12a |
| **Scope** | Cross-module E2E; opening TB; cutover; GO checklist; paired restore evidence |
| **Primary spec** | [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md) |
| **Supporting** | [END_TO_END_TEST_PLAN.md](06-delivery/END_TO_END_TEST_PLAN.md), [IMPLEMENTATION_BLUEPRINT.md](06-delivery/IMPLEMENTATION_BLUEPRINT.md) P12, [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md), [DESIGN_CLOSURE_REPORT.md](06-delivery/DESIGN_CLOSURE_REPORT.md) |
| **Modules** | Native opening/import; scripts only if MIG-TOOL-1 |
| **Dependencies** | Prior features in scope for GO; F00 backup drills |
| **Open decisions** | MIG-*, KI-024, GATE-TAX-LEGAL-1, domain Class C IDs |
| **Tests** | T-MIG-*; full E2E lifecycle; A-MIG-* |
| **Readiness** | **BLOCKED** |
| **ADR** | ADR-020 |

---

## Deprecated / forbidden

| Item | Rule |
|------|------|
| `daftar_account_base` | **Do not restore** (ADR-010, KI-009) |
| Enterprise apps | Not dependencies (`account_reports`, Documents, bank recon widget, `account_budget`, `account_asset`, `hr_payroll*`) |
| Odoo core patches | Forbidden (ADR-002) |

---

## Cursor routing (summary)

1. Read [`../PROJECT_CONTROL.md`](../PROJECT_CONTROL.md).  
2. Open this file’s section for the requested Feature ID.  
3. Read **Primary spec** + only listed **Supporting** files as needed.  
4. Check **Open decisions** in [DECISION_AND_BLOCKER_REGISTER.md](02-decisions/DECISION_AND_BLOCKER_REGISTER.md).  
5. Enforce **Dependencies** before coding.  
6. Update [FEATURE_PROGRESS.md](FEATURE_PROGRESS.md) and `PROJECT_CONTROL.md` after verified work.

---

## Change history

| Date | Change |
|------|--------|
| 2026-11-28 | Initial stable F00–F12 catalog aligned to IMPLEMENTATION_BLUEPRINT P0–P12/P12a. Documentation only. |
