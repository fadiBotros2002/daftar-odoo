# Known Issues

Bugs, limitations, risks, and tech debt affecting the custom ERP.

| ID | Severity | Area | Description | Status | Related |
|----|----------|------|-------------|--------|---------|
| KI-001 | medium | runtime config | `odoo20.conf` `addons_path` now includes `custom_addons` (2026-11-23). Confirm other environments mirror this. | mitigated | ARCHITECTURE.md, odoo20.conf |
| KI-002 | low | repo hygiene | Local `odoo20.conf` / `odoo20_asas_test.conf` and `venv/` are untracked/local; do not commit secrets (`admin_passwd`, DB credentials). | open | — |
| KI-003 | high | accounting Community gap | Legal financial statements (BS, P&L, GL, Trial Balance, Aged AR/AP) are not shipped; Enterprise `account_reports` absent. | open | ACCOUNTING_CORE_AUDIT.md, asas_account_reports |
| KI-004 | high | localization | No `l10n_sy*` chart/tax pack. Management CoA **design proposed** 2026-11-26 ([CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md)) but **not finance-approved** and not loaded. Tax/statutory assumptions still open. Do not restore `asas_account_base`. | open | ADR-003, ADR-010, ADR-012 |
| KI-005 | medium | accounting access | Standard manager does not imply `group_account_user` (ADR-007). **No custom mitigation in tree** (grant wizard was part of deleted module). Runtime menu visibility UNVERIFIED. | open | ADR-007, ADR-010 |
| KI-006 | medium | bank recon UX | Bank reconciliation widget is Enterprise; Community has models/API only. Usability without custom UX UNVERIFIED. | open | ACCOUNTING_FEATURE_MATRIX.md #12 |
| KI-007 | medium | missing domains | Fixed assets, budgets, employee advances, payroll accounting absent from Community — require custom modules. Employee advances **designed** (ADR-013); fixed assets **designed** (ADR-014); payroll **designed** (ADR-016); budgets **designed** (ADR-017) but not coded; commercial supplier/customer advances are native-config. | open | ACCOUNTING_ROADMAP.md, ADVANCES_AND_PREPAYMENTS_DESIGN.md, ASSET_MANAGEMENT_DESIGN.md, PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md, BUDGET_MANAGEMENT_DESIGN.md |
| KI-008 | low | Windows/Postgres | Creating disposable DBs via Odoo can fail with mismatched LC_COLLATE/LC_CTYPE; create DB explicitly matching `odoo_20` collation first. | open | odoo20_asas_test.conf |
| KI-009 | high | custom_addons tree | `asas_account_base` intentionally deleted (`8c83f20`). Specs must not claim it is implemented. **Do not restore** (ADR-010). Consistency pass 2026-11-25. | mitigated (docs) | MODULE_REGISTRY.md, ADR-010 |
| KI-010 | medium | currency policy | Policy is USD company currency + SYP transactions (ADR-008). Runtime company currency on DB `odoo_20` still **UNVERIFIED**. | open | ADR-008 |
| KI-011 | medium | analytic UX | Community Analytic Items pivot is not a management P&L by department/project. Structured reports remain planned. | open | ANALYTIC_ACCOUNTING_DESIGN.md, asas_account_reports |
| KI-012 | medium | `project` dependency | Analytic + inventory/project-costing designs are **source-compatible** with Community `project` (+ stock/purchase bridges). Runtime **re-verified 2026-11-26**: `project`, `project_account`, `stock`, `purchase`, and related bridges are **uninstalled** on `odoo_20`. Installing Project app is **required** for ADR-015 native material costing bridges. | open | ANALYTIC_ACCOUNTING_DESIGN.md, INVENTORY_AND_PROJECT_COSTING_DESIGN.md |
| KI-013 | low | `project_account` docs drift | Community `project_account` manifest/description mentions profitability sections; implemented code only adds Analytic Items + partner context. Specs corrected 2026-11-25; ignore Enterprise-sounding marketing in that manifest. | mitigated (docs) | ACCOUNTING_CORE_AUDIT.md |
| KI-014 | medium | workflow pilot blockers | Core accounting workflows are designed (2026-11-26) but cannot be piloted end-to-end until CoA/tax (KI-004), USD/SYP runtime (KI-010), accountant access (KI-005), and project-app decision/install (KI-012) are resolved. Runtime posting still UNVERIFIED. | open | BUSINESS_WORKFLOWS.md, ADR-011 |
| KI-015 | medium | CoA design not finance-approved | **Inventory freshness resolved (2026-11-26):** read-only verification on `odoo_20` confirmed `account.account` = **50** records; codes/names/types match documented §2.3 (incl. 101300 PoS AR, 101401 Bank Suspense, 212000 Deferred Revenue, 302000 Dividends, 611000/612000/630000, 999998). Remaining risk: proposed CoA / NEW accounts / archives / migration are still **NOT finance-approved**; working numbering recommendation is **Preserve + Add** pending formal approval (C-NUM-1); paper collision resolutions not applied in DB. | open | CHART_OF_ACCOUNTS_DESIGN.md §2.1, §2.5, §11 |
| KI-016 | medium | Advances policy / legal | Advances & prepayments **designed** 2026-11-26 (ADR-013) but **not** finance/legal-approved. Open: Syrian payroll deduction limits (ADV-LEGAL-1), tax treatment (ADV-TAX-1), payroll product bridge (ADV-PAY-1), company DP account → 212000, create 111500/112000 with CoA approval. No module code yet. | open | ADVANCES_AND_PREPAYMENTS_DESIGN.md §13 |
| KI-017 | medium | Fixed assets policy / legal | Asset management & depreciation **designed** 2026-11-26 (ADR-014) but **not** finance/legal-approved. Open: useful lives/residuals (FA-LIFE-1), capitalization threshold (FA-CAP-1), NEW accounts 451000/619100/619200 (FA-GL-NEW), tax depreciation (FA-TAX-1), impairment local rules (FA-IMP-1). No `account_asset` in Community; no module code yet. | open | ASSET_MANAGEMENT_DESIGN.md §14 |
| KI-018 | medium | Inventory valuation & project costing policy | Inventory/project costing **designed** 2026-11-26 (ADR-015) but **not** finance-approved. Open: INV-VAL-1 (periodic vs perpetual), INV-COST-1 (AVCO/FIFO/standard), INV-AS-1, C-INV-1, C-REV-1 (WIP), scrap account 511500, Project+stock install (KI-012). Stock apps **uninstalled** on `odoo_20`. Odoo 20 has **no** `stock.valuation.layer`. | open | INVENTORY_AND_PROJECT_COSTING_DESIGN.md §14 |
| KI-019 | medium | Payroll / HR policy & runtime | Payroll & employee accounting **designed** 2026-11-26 (ADR-016) but **not** finance/legal/HR-approved. **No** `hr_payroll*` in Community tree; no separate `hr_contract` (wage on `hr.version`). Runtime: `hr`, `hr_expense`, `hr_attendance`, `hr_holidays`, `hr_timesheet`, `hr_work_entry` all **uninstalled** on `odoo_20`. Open: PAY-PROD-1, PAY-CUR-1, PAY-TERM-1, statutory rates, ADV-LEGAL-1, Pay-Split vs timesheet (PC-LAB-1). | open | PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md §14 |
| KI-020 | medium | Budget / financial controls policy | Budget management **designed** 2026-11-26 (ADR-017) but **not** finance/legal-approved. Enterprise `account_budget` **absent** (upsell only). Open: BUD-* (hierarchy, warn/block matrix, commitment FX, Path 1 actual source, reserved amounts, OCA vs ASAS-native). Live PO/project controls need purchase/project install (KI-012). No module code yet. | open | BUDGET_MANAGEMENT_DESIGN.md §9–10 |

## Severity Guide

| Level | Meaning |
|-------|---------|
| critical | Blocks production use or corrupts data |
| high | Major feature broken or serious workaround required |
| medium | Important limitation; workaround exists |
| low | Minor annoyance or documentation/process gap |

## Update Rule

Add or close issues when discovered or fixed during development. Link module specs and changelog entries when applicable.
