# Final Cross-Specification Audit — Daftar Accounting

**Audit date**: 2026-11-26 (initial); **closure re-audit 2026-11-28**  
**Scope**: Documentation quality audit of all specs under `custom_addons/specs/`  
**Constraint**: Documentation only — no code, installs, DB changes, or commits  
**Company**: Daftar (Syria); Odoo 20 Community; DB `odoo_20`; company currency policy USD + SYP txns  
**Non-claims**: System is **not** production-ready; CoA/policies are **not** finance/legal-approved; `daftar_account_base` must **not** be restored  
**Design closure**: see [DESIGN_CLOSURE_REPORT.md](DESIGN_CLOSURE_REPORT.md) — **DESIGN COMPLETE** (documentation package); approvals and production remain open

**Companion deliverables**:
- [DECISION_AND_BLOCKER_REGISTER.md](../02-decisions/DECISION_AND_BLOCKER_REGISTER.md)
- [IMPLEMENTATION_BLUEPRINT.md](IMPLEMENTATION_BLUEPRINT.md)
- [END_TO_END_TEST_PLAN.md](END_TO_END_TEST_PLAN.md)
- [DESIGN_CLOSURE_REPORT.md](DESIGN_CLOSURE_REPORT.md)

---

## 1. Executive verdict

| Dimension | Assessment |
|-----------|------------|
| **Functional design completeness** | **Complete** — Phase 1 domain designs present (incl. treasury, tax architecture, migration, documents, infra/BDR) |
| **Technical architecture completeness** | **Complete** — Community-first stack, module graph, DEV/UAT/PROD + backup/DR designed |
| **Accounting policy approval** | **Not approved** |
| **Legal / tax approval** | **Not approved** — GATE-TAX-LEGAL-1 open; no rates activated |
| **Implementation readiness** | **Low** — zero installable custom modules; Project/stock/HR **uninstalled**; runtime USD UNVERIFIED; Python 3.10 on DEV vs Odoo min 3.12 |
| **Production / financial approval** | **Not approved** — KI-004, KI-015, statutory/tax, domain policies, DOC-BK-1 drills |

**Design-phase recommendation:** **DESIGN COMPLETE** (see closure report). Implementation may begin only behind blueprint gates (P0+); do not invent finance/legal approvals.

---

## 2. Specification inventory

**Specs reviewed (2026-11-28 closure)**: **41** Markdown files under `custom_addons/specs/` (30 root + 11 `modules/`).

### 2.1 Root specifications

| Filename | Purpose | Related workflows | Proposed modules | Maturity | Open decisions | Dependencies | Missing / gaps | Testing coverage in doc |
|----------|---------|-------------------|------------------|----------|----------------|--------------|----------------|-------------------------|
| README.md | Specs index & agent rules | — | — | maintained | — | all specs | Must index new audit deliverables | — |
| PROJECT_OVERVIEW.md | Company domains, scope, phase | All | All planned | design-phase | CoA/tax/app installs | ADR-005..024 | Infra/BDR designed (ADR-024); still not production-ready | — |
| ARCHITECTURE.md | Layering, accounting stack | All | Full stack | design | Localization packaging | Community apps | Multi-company TBD | — |
| MODULE_REGISTRY.md | Custom module inventory | — | All | accurate (design) | — | native list | Missing `daftar_analytic_accounting.md` pointer file (corrected this audit) | — |
| BUSINESS_WORKFLOWS.md | End-to-end process catalog | WF-ACC/ANA/PUR/INV/PROJ/BUD/SEC/HR | Mixed native/custom | design | W-*/D*/ADV*/PAY* | CoA, access, installs | Some HR workflows thin | Illustrative JE; UAT in domain docs |
| DATA_MODELS.md | Proposed custom models | Cross | All design modules | design | — | domain designs | No coded models | — |
| CHANGELOG.md | Chronological changes | — | — | maintained | — | — | — | — |
| DECISIONS.md | ADR-001..024 | Cross | Cross | ADR set | ADR-011..024 proposed (010 accepted deprecate) | — | — | — |
| KNOWN_ISSUES.md | KI-001..028 | Cross | Cross | maintained | Many open KI | — | — | — |
| **DESIGN_CLOSURE_REPORT.md** | Design-phase closure verdict | Cross | Cross | **new** 2026-11-28 | A/B/C/D classes | All specs | — | Points to register §9 |
| ACCOUNTING_CORE_AUDIT.md | Community source audit | Engine | — | done 2026-11-23 | — | `account`/`analytic` | Runtime UI UNVERIFIED items remain | Source evidence |
| ACCOUNTING_FEATURE_MATRIX.md | Feature vs Community/custom | All features | Mapping table | updated 2026-11-26 | — | audit | Stale UNVERIFIED § corrected this audit | Matrix notes |
| ACCOUNTING_ROADMAP.md | Module order & phases | All | Roadmap modules | design | §5 opens | ADR set | Align with blueprint phases | Success criteria later |
| ANALYTIC_ACCOUNTING_DESIGN.md | Dept/project analytic | WF-ANA-*, WF-PROJ-001 | `daftar_analytic_accounting` | design accepted | D4/D5/D7–D9 | `analytic`, `project` | Module stub file was missing | Design scenarios |
| CHART_OF_ACCOUNTS_DESIGN.md | Management CoA | All posting WFs | Data packaging TBD | design **not approved** | C-*, FA-GL-NEW | `generic_coa` 50 accts | Statutory map open; tax pack → ADR-021 design; §12 migrate vs preserve wording corrected | Mapping QA |
| **SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md** | Syrian tax & statutory architecture | WF-ACC invoices/bills; payroll; filings | Native tax ± deferred localization | **design** (2026-11-26) | ADR-021, C-TAX-*, TAX-*, GATE-TAX-LEGAL-1 | `account` tax engine; CoA placeholders | Rates/applicability unapproved; e-invoice mandate UNVERIFIED for Daftar | T-TAX-*; CV-* |
| ADVANCES_AND_PREPAYMENTS_DESIGN.md | ADV-A..D | WF-ACC-009/018/019 | `daftar_employee_advances` | design | ADV-* | CoA, hr, sale, purchase | Legal deduction limits | Exception scenarios |
| ASSET_MANAGEMENT_DESIGN.md | PPE lifecycle | WF-ACC-010 | `daftar_asset_management` | design | FA-* | CoA, account | Tax lives | UAT list §13 |
| INVENTORY_AND_PROJECT_COSTING_DESIGN.md | Stock + project costs | WF-PUR/INV/PROJ | thin `daftar_project_costing` | design | INV-*, C-REV-1, PC-* | stock/purchase/project | Apps uninstalled | §13 tests |
| PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md | Payroll GL & labor | WF-ACC-011, HR-PAY | `daftar_payroll_accounting` | design | PAY-* | hr*, advances | No hr_payroll; statutory | §12 UAT |
| BUDGET_MANAGEMENT_DESIGN.md | Budgets & controls | WF-BUD-*, WF-PROJ-004 | `daftar_budget_management` | design | BUD-* | analytic, purchase | No account_budget | Formulas + controls |
| FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md | BS/P&L/TB/GL/Aged/CFS | WF-ACC-007/017 | `daftar_account_reports`, dashboard late | design | RPT-* | AML, CoA maps | ENT reports absent | UAT-RPT-* |
| SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md | Roles, SoD, audit | WF-SEC-*, W-LOCK | `daftar_security_access` | design | SEC-* | account security | Thresholds unset | T-SEC-01..16 |
| **FINAL_SPEC_AUDIT.md** | This audit | Cross | Cross | **new** | See register | All specs | — | Points to test plan |
| **IMPLEMENTATION_BLUEPRINT.md** | Phased build plan | Cross | Cross | **new** | Gates | Register | Design only | Phase gates |
| **DECISION_AND_BLOCKER_REGISTER.md** | All open decisions | Cross | Cross | **new** | Full register | ADRs/KI | — | — |
| **END_TO_END_TEST_PLAN.md** | Cross-module test matrix | Sample lifecycle | Cross | **new** | — | Blueprint | Evidence templates | Full matrix |
| **OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md** | Cutover, opening TB, subledgers, recon | WF-MIG-001..010 | Native + scripts (no module by default) | **design** (2026-11-26) | ADR-020, MIG-* | CoA, currency, domain policies | Was audit gap §6 — now designed; **not** approved | A-MIG-*; T-MIG-* |
| **BANK_RECONCILIATION_AND_TREASURY_DESIGN.md** | Bank recon & treasury | WF-ACC-004/006/015; WF-TREAS-* | Native; `daftar_cash_bank` conditional | **design** (2026-11-28) | ADR-022, TREAS-*, KI-006/026 | `account` banking; live **101401–404/701** | Not finance-approved; ENT widget/import absent | T-TREAS-*; T-BNK-* |
| **DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md** | Attachments & archive | WF-DOC-*; BR-SEC-08 | Native `ir.attachment`; optional `daftar_document_archive` | **design** (2026-11-28) | ADR-023, DOC-*, KI-027 | `ir.attachment`, `mail`; Law 33/2007 Art.19; Labor 17/2010 Art.91 | Not finance/legal-approved; ENT Documents absent; e-archive UNVERIFIED | T-DOC-* |
| **INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md** | DEV/UAT/PROD, hosting, release | Blueprint P0 | Ops / config | **design** (2026-11-28) | ADR-024, INFRA-*, KI-028 | Odoo Community; Linux PROD preferred | Not IT/production-approved; Python 3.10 below 3.12 on DEV | T-INFRA-* |
| **BACKUP_AND_DISASTER_RECOVERY_DESIGN.md** | Backup, DR, RPO/RTO | DOC-BK-1; GO | Ops | **design** (2026-11-28) | ADR-024, INFRA-RPO/RTO, DOC-BK-1 | Paired PG + filestore | Drills not executed; not production-ready | T-BDR-* |

### 2.2 Module specifications (`modules/`)

| Filename | Purpose | Status | Related design |
|----------|---------|--------|----------------|
| daftar_account_base.md | Deprecated base | **deprecated** | ADR-010 |
| daftar_analytic_accounting.md | Thin analytic seed/validation | **design** (created this audit as registry stub) | ANALYTIC_ACCOUNTING_DESIGN.md |
| daftar_employee_advances.md | Employee advances | design | ADVANCES… |
| daftar_asset_management.md | Fixed assets | design | ASSET… |
| daftar_project_costing.md | Thin cost sheet/WIP | design (deferred) | INVENTORY… |
| daftar_payroll_accounting.md | Payroll calc/post | design | PAYROLL… |
| daftar_budget_management.md | Budgets | design | BUDGET… |
| daftar_account_reports.md | Statements | design | FINANCIAL_REPORTS… |
| daftar_security_access.md | Role packs / matrix / lock UI | design | SECURITY… |
| README.md | Module template index | maintained | — |

**Missing module stubs (planned only — not created this audit)**: `daftar_cash_bank`, `daftar_expenses`, `daftar_financial_dashboard` — remain roadmap `planned` without dedicated module files (acceptable until design starts).

---

## 3. Cross-document consistency audit

### 3.1 Findings corrected this audit

| ID | Finding | Severity | Correction |
|----|---------|----------|------------|
| AUD-01 | `ACCOUNTING_FEATURE_MATRIX.md` UNVERIFIED claimed unknown whether `account`/chart loaded — contradicts KI-015 / CoA live verify (50 accounts) | Medium (docs) | Updated UNVERIFIED section to reflect verified `account`+50 CoA; remaining UNVERIFIED items listed honestly |
| AUD-02 | `CHART_OF_ACCOUNTS_DESIGN.md` §12 alignment checklist mixed **ideal renumber** codes (113xxx, 114xxx, 710000/720000, 221000) with **working Preserve+Add** codes used everywhere else | Medium (docs) | Clarified working vs migrate-only columns in §12 |
| AUD-03 | CoA §10 still said C-INV-1 “whether Daftar needs stock TBD” while §11 / ADR-015 recommend keep on go-live | Low | Aligned §10 wording with §11 recommendation (still not approved) |
| AUD-04 | No `modules/daftar_analytic_accounting.md` despite registry entry and ADR-009 | Low | Added thin module stub pointing to design doc |
| AUD-05 | README / overview did not index final audit deliverables | Low | Index updated |

### 3.2 Remaining contradictions / tensions (not silently resolved)

| ID | Topic | Documents | Disposition |
|----|-------|-----------|-------------|
| AUD-10 | Ideal CoA bands vs preserved live codes | CoA §4.10 vs workflows | By design: Preserve+Add working; renumber = C-NUM-1 only — **open** |
| AUD-11 | WIP account 110500 vs migrate target 114000 | CoA / inventory / reports | Working **110500**; 114000 migrate-only — **open C-NUM-1** |
| AUD-12 | FX accounts 441000/641000 vs ideal 710000/720000 | CoA alignment vs workflows | Working preserve 441000/641000 |
| AUD-13 | Payroll liabilities 230xxx vs ideal 221xxx | CoA / payroll | Working preserve 230000/230100/230200 |
| AUD-14 | C-OH-1 vs W-OH-1 wording (619500 vs “same expense”) | CoA / workflows | Aligned recommendation: skip clearing; analytic on expense — still **proposed** |
| AUD-15 | Feature matrix #8 “live rates = ENT upgrade flag” vs ADR-008 manual rates | Matrix / ADR-008 | Manual rates Community-capable; automated feed optional — **not** ENT-required for pilot |
| AUD-16 | Roadmap Phase numbers vs Blueprint phase IDs | ACCOUNTING_ROADMAP vs IMPLEMENTATION_BLUEPRINT | Blueprint is authoritative for execution order; roadmap retained as module-centric view |

### 3.3 Domain consistency checks (summary)

| Domain | Consistent? | Notes |
|--------|-------------|-------|
| CoA codes across designs | **Mostly yes** after prior QA | 111500, 112000, 212000, 214000, 151xxx/152xxx, 511xxx, 512000, 619000, 451000/619100/619200, 999998/999999 aligned |
| Customer/vendor invoicing | Yes | Native `account.move`; analytic distribution; DP→212000 |
| Payments / bank | Yes | Outstanding 101403/101404; transfer 101701; recon widget ENT gap KI-006 |
| Multi-currency | Yes | ADR-008; FX 441000/641000; W-FX-1 open |
| Analytic projects/depts | Yes | ADR-009; native mixin; D8 install open |
| Advances | Yes | Employee custom; commercial native; not income/expense at issue |
| Assets | Yes | No Community `account_asset`; custom register; impairment ≠ ordinary dep |
| Inventory / project cost | Yes | Path 1/2 anti double-count; no SVL in Odoo 20 |
| Payroll | Yes | No `hr_payroll*`; Pay-Split vs timesheet; wage on `hr.version` |
| Budgets | Yes | No GL on approve; Avail = B−A−C−R−V; payments excluded |
| Reports | Yes | AML source; 999998/999999 anti double-count; CFS indirect pilot |
| Security | Yes | Native-first; no Settings for clerks; ADR-007 preserved |

### 3.4 Incorrect native assumptions (source-verified)

None material found beyond already-documented gaps. Re-verification 2026-11-26 confirmed:

- Enterprise absences: `account_reports`, `account_budget`, `account_asset`, `hr_payroll*`, bank recon widget
- Odoo 20 valuation: move/`product.value` (not SVL)
- HR wage: `hr.version` (no `hr_contract` module)
- Manager group does not imply accountant
- Cash-flow **tags** exist but are **not** trusted for Daftar CFS without remapping (RPT-CF-TAG-1)

### 3.5 Duplicate requirements / modules

| Temptation | Status |
|------------|--------|
| Parallel invoice/payment engines | Explicitly forbidden |
| Restore `daftar_account_base` | Forbidden (ADR-010) |
| Custom stock valuation engine | Forbidden (ADR-015) |
| Enterprise budget/reports/assets/payroll | Forbidden |
| `daftar_expenses` vs `hr_expense` | Conditional thin only |
| `daftar_cash_bank` | Deferred until UX trial |
| Full `daftar_project_costing` before native pilot | Deferred (PC-MOD-1) |

### 3.6 Missing integration paths (documented gaps)

| Gap | Impact |
|-----|--------|
| Advances ↔ payroll recovery automation | ADV-PAY-1 until both modules exist |
| Timesheet analytic ↔ payroll Pay-Split | PC-LAB-1 / PAY-TS-* |
| Budget Path 1 actual source (AAL vs COR AML) | BUD-ACT-STK-1 |
| Asset capitalization from vendor bill → register | Design exists; code not |
| Customer DP account config → 212000 | ADV-CUST-1 config gate |
| Reports CFS classification maps ↔ CoA tags | RPT-CF-TAG-1 |
| Security role packs ↔ domain module groups | SEC-MOD-1 |
| CoA packaging module name | C-PACK-1 |

### 3.7 Potential double-counting risks (design-aware)

| Risk | Mitigation in specs | Residual |
|------|----------------------|----------|
| Path 1 stock issue + Path 2 bill same materials | SOP Path rules ADR-015 | Training / BUD-ACT-STK-1 |
| Timesheet analytic money + payroll GL | Pay-Split; BUD-ACT-TS-1 exclude timesheet from A | PAY-TS-1 |
| Budget Actual + Commitment after bill | Formula releases C when invoiced | Implementation tests |
| Payments counted as budget actuals | Explicitly excluded | — |
| Customer DP booked to income | Force `downpayment_account_id`=212000 | ADV-CUST-1 |
| BS profit double-count 999998/999999 | Reports §5.7 | RPT-CLOSE-1 |
| Impairment + ordinary dep same NBV wrongly | Separate 619200; credit accum | FA-IMP-* |
| Asset capitalize bill + expense same amount | Capex vs 611000 threshold | FA-CAP-1 |

### 3.8 Incomplete journal examples / edge cases

| Area | Coverage | Gap |
|------|----------|-----|
| AR/AP/FX/liquidity | Strong illustrative JEs | Partial payments multi-currency edge cases thin |
| Advances | USD + SYP notes | Legal max deduction amounts unknown |
| Assets | Cap/dep/impair/dispose | Tax book absent by design |
| Inventory | Periodic & perpetual options | INV-VAL-1 undecided → examples are conditional |
| Payroll | Ten illustrative journals | Statutory lines placeholders only |
| Budgets | Formula examples | Threshold matrix empty |
| CFS | Indirect method design | Tag remapping incomplete |
| Period close | Lifecycle WF-ACC-017 | Year-end close procedure open (RPT-CLOSE-1) |

---

## 4. Accounting integrity review

| Topic | Spec treatment | Integrity status |
|-------|----------------|------------------|
| Debits = credits | All illustrative JEs balanced in USD | OK for examples; runtime untested |
| Existing vs proposed CoA | 50 EXISTING preserved; NEW on free codes | Design OK; **not loaded/approved** |
| AR/AP reconciliation | Native residual + planned Aged reports | Engine OK; Aged custom |
| Bank vs outstanding receipt/payment | **101401** Bank vs **101403/101404** OR/OP | Confirmed SQL 2026-11-28 (not 101404 as bank) |
| Employee advances vs payroll clearing | 111500 vs 230000; recovery bridge | Design OK; legal open |
| Customer/supplier prepayments | 212000 liability / 112000 asset | Correct classification |
| Asset capitalization without duplicate | Register posts once via `account.move` | Design OK |
| Impairment vs accum dep | 619200 expense; credit 152xxx | Design OK; local rules open |
| Inventory receipt/bill/consume/return | Conditional on INV-VAL-1 | **Policy-gated** |
| Project WIP & revenue | Invoice pilot; WIP gated C-REV-1 | **Policy-gated** |
| Timesheet vs payroll GL | Dual-layer; Pay-Split | Design OK |
| Budget actuals vs commitments | Explicit formula; no GL on budget | Design OK |
| GL vs analytic | Analytic distribution; no parallel GL depts | ADR-009 OK |
| Retained earnings / CYE | 999998 / 999999 preserved | Presentation rules designed |
| Indirect CFS | Explicit maps; not prefix-only | Maps unapproved |
| USD/SYP FX | Native conversion; gain/loss accounts | Rate SOP open; runtime currency UNVERIFIED |
| Opening TB / cutover | Native opening move + subledger-first; INT-* / A-MIG-* | Design complete; MIG-* unapproved; no real balances |

**No silent finance policy selections were made during this audit.**

---

## 5. Native versus custom dependency matrix

| Native Community module | Source | Runtime on `odoo_20` (docs) | Provides | Missing / gap | Proposed Daftar custom | Integration responsibility | CE/ENT |
|-------------------------|--------|-----------------------------|---------|---------------|----------------------|---------------------------|--------|
| `account` | Yes | **Installed** (50 CoA) | Moves, invoices, bills, payments, taxes, journals, locks | Legal statements, assets, budgets, advances lifecycle | Reports, assets, advances, payroll GL, budgets, security packs | All GL posting | CE |
| `analytic` | Yes | **Installed** | Plans, accounts, distribution, lines | Dept seed/validation UX; mgmt P&L | `daftar_analytic_accounting` (thin); reports | Costing dimensions | CE |
| `account_payment` | Yes | With account | Portal/provider bridge | — | — | Optional portal | CE |
| `sale` | Yes | UNVERIFIED install | Customer DP wizard | Wrong DP account if misconfigured | Config SOP (212000) | ADV-D | CE |
| `purchase` / `purchase_stock` | Yes | **Uninstalled** | PO, receipts, bills, DP bill link | — | Budget checks later | ADV-C, INV, BUD | CE |
| `stock` / `stock_account` | Yes | **Uninstalled** | WMS + valuation (no SVL) | — | SOP; not custom engine | INV | CE |
| `project` / `project_account` | Yes | **Uninstalled** | Project masters, Analytic Items | Profitability pack (KI-013) | Thin costing after pilot | Analytic, INV | CE |
| `project_purchase` / `project_stock` / `project_stock_account` | Yes | **Uninstalled** | PO/picking↔project; analytic_costs | — | Config defaults | INV/PROJ | CE |
| `hr` | Yes | **Uninstalled** | Employees, `hr.version` wage | Payslip engine | Payroll module | PAY | CE |
| `hr_expense` | Yes | **Uninstalled** | Reimbursements | Not cash advances | Thin `daftar_expenses` optional; advances settle | ADV-B, WF-ACC-008 | CE |
| `hr_timesheet` | Yes | **Uninstalled** | Analytic labor hours×cost | No payroll GL | Pay-Split bridge | PC-LAB-1 | CE |
| `hr_attendance` / `hr_holidays` / `hr_work_entry` | Yes | **Uninstalled** | Inputs | No payslips | Feed payroll calc | PAY | CE |
| `account_reports` | **No** | N/A | — | Full statement UI | `daftar_account_reports` | Reporting | **ENT absent** |
| `account_budget` | **No** (upsell) | N/A | — | Budgets/controls | `daftar_budget_management` | Budgets | **ENT absent** |
| `account_asset` | **No** | N/A | Types only | Register/depreciation | `daftar_asset_management` | Assets | **ENT absent** |
| `hr_payroll*` | **No** | N/A | — | Payslips | `daftar_payroll_accounting` | Payroll | **ENT absent** |
| `l10n_sy*` | **No** | N/A | — | Syrian CoA/tax | Future data module ≠ `daftar_account_base` | Localization | Absent |

**Custom modules (all design-only; none installable):**  
`daftar_security_access`, `daftar_analytic_accounting`, `daftar_account_reports`, `daftar_employee_advances`, `daftar_asset_management`, `daftar_project_costing` (thin/deferred), `daftar_payroll_accounting`, `daftar_budget_management`, `daftar_financial_dashboard` (planned late), conditional `daftar_cash_bank` / `daftar_expenses`.  
**Deprecated:** `daftar_account_base` — do not restore.

---

## 6. Missing design areas

| Area | Status | Priority |
|------|--------|----------|
| Syrian tax rates, fiscal positions, filing calendar | **Architecture designed** 2026-11-26 ([SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](../03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md), ADR-021) with CV-* checklist & GATE-TAX-LEGAL-1; placeholder accounts only until sign-off; **no rates invented/activated** | **Critical** before GO |
| CoA packaging module naming & data load procedure | C-PACK-1 open | High |
| Opening balances / historical trial balance load | **Design proposed** 2026-11-26 ([OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](../04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md), ADR-020); MIG-* decisions & real balances still open; **not** finance-approved | High before GO (execution) |
| Bank recon UX acceptance (Community forms) | KI-006 UNVERIFIED | Medium |
| Detailed credit/debit note & multi-partial FX settlement cookbook | Partial | Medium |
| Document management / retention policy | **Designed** 2026-11-28 (ADR-023); legal/e-archive/TAX-RET still open | Medium for GO claims |
| Backup, DR, environment promotion (dev→uat→prod) | **Designed** 2026-11-28 (ADR-024); drills/RPO/RTO/host open; **not** production-ready | High before GO |
| Multi-company / intercompany | Explicitly single-company first | Deferred |
| Manufacturing / MRP | Out of pilot | Deferred |
| Landed costs | Deferred | Low |
| Statutory Arabic filing captions | C-AR-1 | Legal |
| External bank payment file formats | PAY-BANK-1 | Before payroll GO |
| Dashboard UX wireframes | Late phase | Low |

---

## 7. Testing coverage assessment (pre–test-plan)

| Domain | Unit | Integration | Security | Multi-currency | Reconciliation | Negative | UAT |
|--------|------|-------------|----------|----------------|----------------|----------|-----|
| Core AR/AP | Spec scenarios | Workflow JEs | SEC design | FX WF | Residual | Partial | Prerequisites listed |
| Advances | Design | Cross payroll | SoD | SYP notes | 111500 | Exceptions § | Listed |
| Assets | Design UAT | Cap from bill | SoD | SYP acq | NBV↔GL | Listed | §13 |
| Inventory | Design §13 | Path 1/2 | Adj thresholds | USD value | 110100 | Double-count | Listed |
| Payroll | Design §12 | Advances/timesheet | Confidentiality | PAY-CUR-1 | Register=GL | Negative net | Listed |
| Budgets | Formulas | PO/bill | SoD | BUD-FX-* | Avail | Over-budget | Listed |
| Reports | UAT-RPT | Close/CFS | Role access | FX | REC/CFS-REC | Draft exclude | Listed |
| Security | T-SEC-01..16 | Cross | Primary | — | — | SoD conflicts | Listed |

**Cross-module E2E sample lifecycle**: see [END_TO_END_TEST_PLAN.md](END_TO_END_TEST_PLAN.md).

---

## 8. Overall readiness

| Question | Answer |
|----------|--------|
| Are Phase 1 domain designs present? | **Yes** |
| Is the design phase closable? | **Yes — DESIGN COMPLETE** ([DESIGN_CLOSURE_REPORT.md](DESIGN_CLOSURE_REPORT.md)) |
| Are they finance/legal approved? | **No** |
| Can implementation start tomorrow? | **Only** behind blueprint Phase 0–1 gates (env, Python ≥3.12, currency verify, CoA approval, installs) — not full stack; no invented rates |
| Is the system production-ready? | **No** |
| Should `daftar_account_base` be restored? | **No** |
| Class A design blockers remaining? | **None** |

---

## 9. Document history

| Date | Change |
|------|--------|
| 2026-11-28 | Design closure re-audit: inventory 41 files; separate readiness statuses; link DESIGN_CLOSURE_REPORT; fix stale Ops/DR / ADR-KI ranges; verdict **DESIGN COMPLETE** (docs) / not approved / not production-ready. Documentation only. |
| 2026-11-28 | Closing prior gap: infrastructure & BDR designs (ADR-024); inventory rows + §6 backup/DR update; KI-028. Spec count increases; **not** production-ready; drills not executed. Documentation only. |
| 2026-11-26 | Closing prior gap: Syrian tax & statutory accounting design (ADR-021); inventory row + §6 tax gap update; KI-025. Spec count increases; **no** rates approved/activated. Documentation only. |
| 2026-11-26 | Closing prior gap: opening balances / migration design added (ADR-020); inventory row + §4/§6 updates. Spec count increases; policies still unapproved. Documentation only. |
| 2026-11-26 | Initial final cross-specification audit; inventory of 30 specs; consistency/accounting/native matrices; corrections AUD-01..05 applied in companion files. Documentation only. |
