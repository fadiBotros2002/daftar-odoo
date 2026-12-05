# Accounting Roadmap — Daftar (Odoo 20 Community)

**Current phase**: **DESIGN COMPLETE** (2026-11-28); implementation not started. Owner Feature IDs **F00–F12** → [FEATURE_INDEX.md](../FEATURE_INDEX.md) / [`../PROJECT_CONTROL.md`](../../PROJECT_CONTROL.md). Not finance/legal/production-approved.  
**Design complete**: Community accounting audit (2026-11-23); flexible departments/projects analytic design (2026-11-25); **core accounting workflows** (2026-11-26); **CoA design proposal** (2026-11-26, not finance-approved); **advances & prepayments** (2026-11-26); **fixed assets & depreciation** (2026-11-26); **inventory & project costing** (2026-11-26); **payroll & employee accounting** (2026-11-26, not finance/legal/HR-approved); **budget management & financial controls** (2026-11-26, not finance/legal-approved); **financial reports & management dashboards** (2026-11-26, not finance/legal-approved); **security, permissions & audit controls** (2026-11-26, not finance/legal/HR/IT-security-approved); **final cross-spec audit & blueprint** (2026-11-26, not production approval); **opening balances & data migration** (2026-11-26, not finance-approved); **Syrian tax & statutory** (2026-11-26, not finance/legal-approved); **bank reconciliation & treasury** (2026-11-28, not finance/legal-approved); **document management & archiving** (2026-11-28, not finance/legal-approved); **infrastructure, environments, backup & DR** (2026-11-28, not IT/production-approved; not production-ready); **design closure report** (2026-11-28)  
**Constraint**: Community only; no Enterprise; no paid Accounting subscription; no core patches.  
**Deprecated**: `daftar_account_base` — intentionally deleted; **do not restore** (ADR-010).

---

## 1. Principles

1. Reuse the Community `account` / `analytic` engines.
2. Avoid duplicate modules that reimplement invoices, payments, or double-entry.
3. Prefer extending `hr_expense` over a parallel expense engine.
4. Document every module under `custom_addons/specs/modules/` when code exists (design docs may live at specs root until scaffolded).
5. Mark features `planned` / `design` until code exists; never mark `implemented` without code under `custom_addons/`.
6. Do not depend on deprecated `daftar_account_base`.

---

## 2. Recommended Custom Modules

### Keep (recommended)

| Module | Status | Purpose | Why needed |
|--------|--------|---------|------------|
| `daftar_analytic_accounting` | **design** | Seed Departments plan + starter accounts; optional project→department field; thin defaults/validation | Departments must stay user-editable; [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md) |
| `daftar_account_reports` | **design** | BS, P&L, TB, GL, Journal, Partner Ledger, Aged AR/AP, CFS pilot, management profitability; PDF/XLSX | Enterprise `account_reports` absent — [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md), ADR-018 |
| `daftar_employee_advances` | design | Employee salary + expense advances / recoveries with GL | Not in Community — [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md), ADR-013 |
| `daftar_asset_management` | **design** | Fixed assets register, SL depreciation, disposal/impairment | No `account_asset` — [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md), ADR-014 |
| `daftar_project_costing` | **design** (thin; after native pilot) | Project cost sheet / margin; optional WIP helpers; analytic_costs defaults | Native stock/project bridges first — [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md), ADR-015 |
| `daftar_budget_management` | **design** | Company/dept/project opex+capex budgets, commitments, controls | Enterprise `account_budget` absent — [BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md), ADR-017 |
| `daftar_payroll_accounting` | **design** | Payroll run calc/import + GL posting (separate layers); Pay-Split labor; advance recovery bridge | No Community/`hr_payroll*` — [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), ADR-016 |
| `daftar_financial_dashboard` | planned | Management KPIs over posted moves | After data + reports exist |
| `daftar_security_access` | **design** | Role packs, grant UX, approval matrix, optional lock UI / audit events | Native-first; thin layer — [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md), ADR-019 |

### Deprecated (do not build / do not restore)

| Module | Status | Notes |
|--------|--------|-------|
| `daftar_account_base` | **deprecated** | Intentionally deleted. Gaps it targeted (accountant group UX, CoA/tax packaging) remain **open design topics** for a future differently named approach if needed — not a restore of this module. |

### Conditional

| Module | Recommendation |
|--------|----------------|
| `daftar_cash_bank` | **Defer** until P4 Community statement/payment UX trial (TREAS-UX-1 / KI-006). Build only if recon UX is insufficient without Enterprise widget. Design baseline: [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md), ADR-022. |
| `daftar_document_archive` | **Defer** until native attachment + SOP pilot (DOC-MOD-1). Thin checklist/retention/missing-docs only — no parallel filestore. [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md), ADR-023. |
| `daftar_expenses` | **Thin**. Prefer configure/extend `hr_expense`; create only for Daftar-specific policies (approval matrix, project rules, advance integration). |

### Do not create (duplicate)

| Temptation | Prefer instead |
|------------|----------------|
| Custom invoice/bill engine | `account.move` |
| Custom payment register | `account.payment` / `account.payment.register` |
| Custom analytic models | Extend `account.analytic.*` |
| Parallel CoA outside `account.account` | Chart template on `account.account` |

---

## 3. Technical Dependency Map

```text
account + analytic + base (USD company, SYP txns)
        │
        ├──► daftar_security_access        [design]  (role packs / matrix / lock UI)
        │         │
        │         ▼ (consumed by domain modules)
        ├──► daftar_analytic_accounting   [design]
        │         │
        │         ├──► daftar_account_reports      [design]
        │         ├──► daftar_cash_bank            [planned, optional]
        │         └──► daftar_budget_management    [design]
        │
hr + hr_expense ──► daftar_expenses (optional) / daftar_employee_advances
        │
account ──────────► daftar_asset_management
        │
hr + account (+ optional hr_timesheet) ──► daftar_payroll_accounting (design; after HR install + statutory policy)
        │
stock + purchase + project bridges (native install) ──► daftar_project_costing (thin, after pilot)
        │
reports + analytic ──► daftar_financial_dashboard (late)
```

`project` + `project_account` are **source-verified compatible** Community dependencies for project analytic masters (native Project Plan link + Departments plan column on `project.project`; Analytic Items via `project_account`). Still **verify** Daftar will use the Project app and runtime install on `odoo_20` (KI-012) before implementing `daftar_analytic_accounting`.

**Inventory/project costing stack (source yes; runtime uninstalled 2026-11-26):** `stock`, `stock_account`, `purchase`, `purchase_stock`, `project_purchase`, `project_stock`, `project_stock_account`, optional `hr_timesheet` / `stock_landed_costs`.

### Standard Community dependencies (install/configure, not develop)

| Module | Role |
|--------|------|
| `account` | Engine |
| `analytic` | Analytic core |
| `account_payment` | Portal payments (auto with account) |
| `account_debit_note` | Optional debit notes |
| `hr` | Employees / versions (wage) / HR org departments (**source yes; uninstalled** on `odoo_20`) |
| `hr_expense` | Expenses (**uninstalled**) |
| `hr_attendance` / `hr_holidays` / `hr_work_entry` | Payroll input layer (**uninstalled**; no payslip engine) |
| `hr_timesheet` | Analytic labor estimates (**uninstalled**; no payroll GL) |
| `project` + `project_account` | Project ↔ Project Plan analytic + native other-plan columns; Analytic Items (**process/runtime verify — KI-012**) |
| `contacts` | Partner UI |

---

## 4. Development Order

| Phase | Work | Status | Deliverable |
|-------|------|--------|-------------|
| 1 / 0 | Specs knowledge base | **done** (2026-11-16) | `specs/` |
| 1 / 0a | Accounting core audit | **done** (2026-11-23) | Audit + matrix + early roadmap |
| 1 / 0b | Analytic departments & projects design | **done** (2026-11-25) | [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md) |
| 1 / 0c | Core accounting workflows design | **done** (2026-11-26) | [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md) WF-ACC-001..017 detail |
| 1 / 0d | Chart of Accounts design | **done (proposal)** (2026-11-26) | [CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md) — **awaiting finance approval** |
| 1 / 0e | Advances & prepayments design | **done (proposal)** (2026-11-26) | [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md) — ADR-013; **not** finance/legal-approved |
| 1 / 0f | Fixed asset management & depreciation design | **done (proposal)** (2026-11-26) | [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md) — ADR-014; **not** finance/legal-approved |
| 1 / 0g | Inventory & project costing design | **done (proposal)** (2026-11-26) | [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md) — ADR-015; **not** finance/legal-approved |
| 1 / 0h | Payroll & employee accounting design | **done (proposal)** (2026-11-26) | [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) — ADR-016; **not** finance/legal/HR-approved |
| 1 / 0i | Budget management & financial controls design | **done (proposal)** (2026-11-26) | [BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md) — ADR-017; **not** finance/legal-approved |
| 1 / 0j | Financial reports & management dashboards design | **done (proposal)** (2026-11-26) | [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md) — ADR-018; **not** finance/legal-approved |
| 1 / 0k | Security, permissions & audit controls design | **done (proposal)** (2026-11-26) | [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) — ADR-019; **not** finance/legal/HR/IT-security-approved |
| 1 / 0L | Final cross-spec audit & blueprint | **done (docs)** (2026-11-26) | [FINAL_SPEC_AUDIT.md](../06-delivery/FINAL_SPEC_AUDIT.md), [DECISION_AND_BLOCKER_REGISTER.md](../02-decisions/DECISION_AND_BLOCKER_REGISTER.md), [IMPLEMENTATION_BLUEPRINT.md](../06-delivery/IMPLEMENTATION_BLUEPRINT.md), [END_TO_END_TEST_PLAN.md](../06-delivery/END_TO_END_TEST_PLAN.md) — **not** production approval |
| 1 / 0M | Opening balances & accounting data migration design | **done (proposal)** (2026-11-26) | [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](../04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md) — ADR-020; **not** finance-approved; execute at blueprint P12 |
| 1 / 0N | Syrian tax & statutory accounting design | **done (proposal)** (2026-11-26) | [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md) — ADR-021; GATE-TAX-LEGAL-1; **not** finance/legal-approved; **no rates activated** |
| 1 / 0O | Bank reconciliation & treasury design | **done (proposal)** (2026-11-28) | [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) — ADR-022; live **101401–404/701**; **not** finance/legal-approved; `daftar_cash_bank` conditional |
| 1 / 0P | Document management & archiving design | **done (proposal)** (2026-11-28) | [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) — ADR-023; native `ir.attachment` first; `daftar_document_archive` conditional; **not** finance/legal-approved |
| 1 / 0Q | Infrastructure, environments, backup & DR design | **done (proposal)** (2026-11-28) | [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](../05-infrastructure/INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md), [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](../05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md) — ADR-024; **not** IT/production-approved; **not** production-ready; drills open (DOC-BK-1) |
| 1 | Accounting Foundation Design (overall) | **design complete (docs)** 2026-11-28 | Package closed per [DESIGN_CLOSURE_REPORT.md](../06-delivery/DESIGN_CLOSURE_REPORT.md). Remaining are Class B/C/D: CoA/tax **approval**, domain policy sign-offs, SEC-* / TREAS-* / DOC-* / INFRA-* , access path, app installs, runtime config, MIG-* — **no custom module code**; execution → blueprint P0+ |
| — | `daftar_account_base` | **deprecated** | Do not restore; historical only |
| 1b | `daftar_security_access` (thin) | design → early when approved | Role packs / grant UX / approval matrix / optional lock UI — before or with first domain module |
| 2 | `daftar_analytic_accounting` | design → implementation when approved | Seed Departments plan; optional auto-create/validation/UX; prefer native project→dept column |
| 3 | `daftar_account_reports` | design → implementation when approved | Legal & management statements (incl. dept/project P&L, CFS pilot) |
| 4 | Runtime UX decision (treasury) | planned (design done) | Trial Community bank recon (ADR-022) → decide `daftar_cash_bank` (TREAS-UX-1) |
| 5 | `daftar_expenses` (if needed) + `daftar_employee_advances` | design → implementation when approved | Expense policy + employee advances cycle (commercial advances = native config) |
| 6 | `daftar_asset_management` | design → implementation when approved | Assets + depreciation moves ([ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md)) |
| 6b | Native stock/purchase/project install + SOP pilot | planned (config) | Prerequisite for materials costing (ADR-015); no custom code required for core flows |
| 7 | `daftar_project_costing` (thin) | design → after native pilot if gap remains | Cost sheet/margin/WIP helpers only |
| 7b | `daftar_budget_management` | design → after analytic seed + purchase/project install | Budgets, commitments, controls ([BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md)) |
| 8 | `daftar_payroll_accounting` | design → implementation when approved | After HR install + PAY-PROD-1 + statutory/legal sign-off ([PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md)) |
| 9 | `daftar_financial_dashboard` | planned | Executive views |

**Design package closed.** Do not treat implementation Phase 2+ as started until an implementation task is approved and blueprint gates clear. Analytic design may be implemented later **without** restoring `daftar_account_base`.

---

## 5. Open foundation topics (no deleted-module restore)

Former `daftar_account_base` scope that remains **unsolved as design/config**:

| Topic | Status |
|-------|--------|
| Deliberate accountant group assignment (`group_account_user`) without changing global manager implications (ADR-007) | **Design proposed** via `daftar_security_access` role packs (ADR-019); still open for implementation / SEC-MOD-1; not mitigated by deleted module |
| Syrian / Daftar CoA + taxes | CoA **design proposed** 2026-11-26 ([CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md), ADR-012); tax/statutory architecture **designed** 2026-11-26 ([SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md), ADR-021); **not finance/legal-approved**; rates/applicability open (ADR-003, KI-004, KI-025) |
| USD company currency + SYP activation on the live DB | Policy accepted (ADR-008); **runtime UNVERIFIED** |
| Localization readiness markers / chart hooks | Not present (module deprecated) |

### Open decisions

| Decision | Options | Status |
|----------|---------|--------|
| CoA design | Full Syrian statutory chart vs Daftar management chart vs start from `generic_coa` and customize | **proposed**: Daftar management chart mapped from `generic_coa` (ADR-012); statutory mapping still open |
| Tax regime | Syrian applicable taxes as of go-live (not assumed VAT) | **design proposed** (ADR-021); rates/applicability **open** — GATE-TAX-LEGAL-1 |
| Analytic plans ownership | Dedicated `daftar_analytic_accounting` | **accepted** (ADR-009) |
| Multi-company | Single company first | proposed |
| Company currency | USD books vs SYP books | **accepted** USD + SYP txns (ADR-008) |
| Analytic open decisions D4/D5/D7–D9 (D1/D2/D3/D6 settled) | See design §10 | pending where not yet confirmed |
| Use of Odoo `project` app for costing masters | Use `project.project` vs analytic-only projects | **must verify** before Phase 2 implementation (`project`/`project_account` not currently on `odoo_20`) |
| Workflow approvals / FX analytic / overhead GL (W-APPR-1, W-FX-1, W-OH-1, W-LOCK-1) | See [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md) + ADR-011 | **proposed** |
| Advances & prepayments (ADV-*, ADR-013) | Custom employee advances vs native commercial DP/prepaid; legal deduction limits | **proposed** design; not finance/legal-approved |
| Fixed assets & depreciation (FA-*, ADR-014) | Custom register vs spreadsheet; lives/threshold/methods; NEW 451000/619100/619200 | **proposed** design; not finance/legal-approved |
| Inventory & project costing (INV-*, ADR-015) | Periodic vs perpetual; AVCO; Project+stock install; thin `daftar_project_costing`; C-REV-1 WIP | **proposed** design; not finance/legal-approved |
| Payroll & employee accounting (PAY-*, ADR-016) | Custom run+GL vs external import; wage currency; statutory rates; Pay-Split; deduction limits | **proposed** design; not finance/legal/HR-approved |
| Budget management & controls (BUD-*, ADR-017) | Daftar-native module vs OCA; warn/block matrix; commitment FX; Path 1 actual source; timesheet money in actuals | **proposed** design; not finance/legal-approved |
| Financial reports & dashboards (RPT-*, ADR-018) | Daftar statement engine vs extend Community `account.report`; CFS indirect vs direct; tax pack; 999998/999999 close procedure | **proposed** design; not finance/legal-approved |
| Security, permissions & audit (SEC-*, ADR-019) | Thin `daftar_security_access` vs SOP-only; dual-control before post; thresholds; lock UI; audit legal weight | **proposed** design; not finance/legal/HR/IT-security-approved |
| Opening balances & migration (MIG-*, ADR-020) | Cutover date; BS vs history; AR/AP counterpart; inventory GL source; dry-runs; native vs scripts | **proposed** design; not finance-approved |
| Bank recon & treasury (TREAS-*, ADR-022) | Native outstanding/statement path; cashboxes; import; `daftar_cash_bank` gate | **proposed** design; not finance/legal-approved |
| Document management & archive (DOC-*, ADR-023) | Native attachments vs thin `daftar_document_archive`; retention/legal e-archive | **proposed** design; not finance/legal-approved |
| Infrastructure / backup / DR (INFRA-*, ADR-024) | DEV/UAT/PROD; paired DB+filestore; RPO/RTO; host model | **proposed** design; not IT/production-approved; not production-ready |

---

## 6. Success Criteria (later phases)

- Finance users can post misc entries, invoices, bills, payments in **USD and SYP** (company currency USD).
- Analytic distribution available on invoices, bills, expenses, misc entries for **dynamic** departments and projects.
- Management can run BS / P&L / TB / GL / Aged without Enterprise.
- Advances and assets post into the same CoA.
- Specs stay updated with each module.

---

## Related Documents

- [FINAL_SPEC_AUDIT.md](../06-delivery/FINAL_SPEC_AUDIT.md) / [IMPLEMENTATION_BLUEPRINT.md](../06-delivery/IMPLEMENTATION_BLUEPRINT.md) / [DECISION_AND_BLOCKER_REGISTER.md](../02-decisions/DECISION_AND_BLOCKER_REGISTER.md) / [END_TO_END_TEST_PLAN.md](../06-delivery/END_TO_END_TEST_PLAN.md)
- [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](../04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md)
- [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md)
- [ACCOUNTING_CORE_AUDIT.md](ACCOUNTING_CORE_AUDIT.md)
- [ACCOUNTING_FEATURE_MATRIX.md](ACCOUNTING_FEATURE_MATRIX.md)
- [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md)
- [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md) (core AR/AP/expense/liquidity/FX/lifecycle design)
- [CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md) (proposed management CoA)
- [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md)
- [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md) (PPE register & depreciation)
- [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md) (stock + project costs)
- [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) (payroll GL + employee settlements)
- [BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md) (budgets & financial controls)
- [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md) (statements & dashboards)
- [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) (roles, SoD, audit)
- [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) (attachments & archive)
- [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](../05-infrastructure/INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md) (DEV/UAT/PROD)
- [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](../05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md) (paired backups & DR)
- [DESIGN_CLOSURE_REPORT.md](../06-delivery/DESIGN_CLOSURE_REPORT.md) (Phase 1 design closure)
- [FEATURE_INDEX.md](../FEATURE_INDEX.md) / [`../PROJECT_CONTROL.md`](../../PROJECT_CONTROL.md) (F00–F12)
- [MODULE_REGISTRY.md](../01-overview/MODULE_REGISTRY.md)
- [DECISIONS.md](../02-decisions/DECISIONS.md)
