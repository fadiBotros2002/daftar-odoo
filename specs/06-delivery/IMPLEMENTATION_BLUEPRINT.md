# Implementation Blueprint — Daftar Accounting (Design Only)

**Status**: design roadmap — **NOT executed**  
**Date**: 2026-11-26; **design closure 2026-11-28**  
**Constraint**: Documentation only in this task. Do **not** implement, install, configure DB, or restore `daftar_account_base`.  
**Authority**: Execution order for future work. Module-centric history remains in [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md). Open items: [DECISION_AND_BLOCKER_REGISTER.md](../02-decisions/DECISION_AND_BLOCKER_REGISTER.md). Audit: [FINAL_SPEC_AUDIT.md](FINAL_SPEC_AUDIT.md). Closure: [DESIGN_CLOSURE_REPORT.md](DESIGN_CLOSURE_REPORT.md) — **DESIGN COMPLETE**; implementation still gated.  
**Feature IDs**: Stable **F00–F12** map 1:1 to P0–P12/P12a — see [FEATURE_INDEX.md](../FEATURE_INDEX.md) and owner board [`../PROJECT_CONTROL.md`](../../PROJECT_CONTROL.md).

---

## 0. Principles

1. Native Community engines first (`account`, `analytic`, stock/purchase/project/HR when approved).  
2. Custom modules only for verified gaps.  
3. No Enterprise dependencies.  
4. Never mark `implemented` without code under `custom_addons/`.  
5. Each phase has **prerequisites**, **work**, **module deps**, and a **completion gate**.  
6. Finance/legal approvals are hard gates — technical work may prepare configs but must not invent rates/policies.  
7. Odoo 20 requires **Python ≥3.12** (INFRA-PY-1) on UAT/PROD.  
8. Separate DEV / UAT / PROD databases and filestores (ADR-024).  
9. Pre-change **paired DB + filestore** backup and tested rollback (DOC-BK-1).

---

## Phase map (ordered)

| Phase | Feature ID | Name | Nature |
|-------|------------|------|--------|
| P0 | **F00** | Infrastructure & environment (DEV/UAT/PROD; backup & DR — DOC-BK-1 / ADR-024) | Config / verify |
| P1 | **F01** | CoA, journals, USD/SYP | Config + finance approval |
| P2 | **F02** | Security & accounting access | Config ± thin custom |
| P3 | **F03** | Analytic departments & projects | Config ± thin custom + native installs |
| P4 | **F04** | Core invoices / payments / bank | Native pilot |
| P5 | **F05** | Advances & prepayments | Config + custom employee advances |
| P6 | **F06** | Fixed assets | Custom |
| P7 | **F07** | Inventory & project costing | Native install/pilot ± thin custom |
| P8 | **F08** | Payroll accounting | Native HR + custom |
| P9 | **F09** | Budget management | Custom |
| P10 | **F10** | Financial reports | Custom |
| P11 | **F11** | Dashboards | Custom late |
| P12 | **F12** | Testing, migration, go-live readiness | Cross-cutting |
| P12a | **F12** | Opening balances & data migration (design → execute at GO) | Cutover (see [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](../04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md)) |

Phases may overlap slightly after gates (e.g. P10 design scaffolding while P4 pilot runs) but **must not** skip hard finance gates for posting production data. **Production opening-balance load is forbidden** before P1 CoA/currency gates and signed MIG-* decisions.

---

## P0 — Infrastructure and environment preparation

### Prerequisites
- Access to Odoo 20 Community source install and PostgreSQL  
- Local `odoo20.conf` with `custom_addons` on `addons_path` (KI-001)  
- Secrets kept out of git (KI-002)  
- Designs: [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](../05-infrastructure/INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md), [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](../05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md) (ADR-024)

### Work
1. Confirm `addons_path` on all environments.  
2. Confirm DB `odoo_20` (or promote path: copy → UAT → prod later) with **separate** filestores per env.  
3. Document collation practice for new DBs (KI-008).  
4. Verify installed modules vs source availability (do not install in this doc task).  
5. Establish backup procedure before any future CoA mutation — **paired PostgreSQL + filestore** (DOC-BK-1; BDR design).  
6. Raise runtime Python to ≥3.12 on UAT/PROD (and prefer DEV) — INFRA-PY-1 / KI-028.  
7. Decide PROD host model (INFRA-HOST-1) and data residency (INFRA-RESIDE-1).  
8. Set management RPO/RTO (INFRA-RPO-1 / INFRA-RTO-1); schedule first restore drill.

### Module dependencies
- None custom.

### Completion gate
- [ ] `addons_path` verified on target env  
- [ ] Backup/restore drill **executed** and signed (DB + filestore pair; DOC-BK-1)  
- [ ] Runtime inventory of installed modules recorded  
- [ ] Python/PG versions meet Odoo 20 mins on UAT/PROD targets  
- [ ] KI-010 currency verification scheduled for P1  
- [ ] INFRA-HOST-1 / INFRA-RPO-1 / INFRA-RTO-1 decided or explicitly deferred with risk acceptance  
- [ ] Explicit: infrastructure **not** production-ready until gates above pass

---

## P1 — CoA and journal configuration + USD/SYP

### Prerequisites
- P0 gate  
- Finance review of [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md)  
- Syrian adviser engagement for C-TAX-* / C-LEGAL-1 / **GATE-TAX-LEGAL-1** (may run parallel; **rates not invented**)
- Tax architecture baseline: [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](../03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md) (ADR-021)

### Work
1. **Approve** ADR-012 working CoA (Preserve + Add) or record edits — **owner: Finance**.  
2. Decide C-NUM-1 (default: Preserve + Add).  
3. Rename KEEP accounts; archive C-POS-1 (101300) after impact check.  
4. Create NEW free accounts used by designs: e.g. 101200, 101510, 111500, 112000, 214000/214100, 1511xx/152xxx (as approved), 411–413, 511xxx/511500/512000/612100, 451000/619100/619200, etc.  
5. Configure company defaults (receivable/payable/income/expense/FX/transfer).  
6. Create/adjust sale, purchase, bank USD, bank SYP, cash SYP, general journals.  
7. Configure payment methods; outstanding receipt/payment accounts 101403/101404; transfer 101701.  
8. Activate **USD** company currency; activate **SYP**; load rate SOP (ADR-008) — verify KI-010.  
9. Set `downpayment_account_id` → **212000** (ADV-CUST-1).  
10. Tax accounts/fiscal country: only after C-TAX-1/2 **and** GATE-TAX-LEGAL-1 — placeholders allowed for non-production pilot with watermark; follow ADR-021 (native `account.tax` only; **no** speculative localization module).  
11. Execute CV-01..15 checklist items that are prerequisites for any pilot tax masters (document “N/A” where adviser excludes a tax).

### Module dependencies
- Native `account`, `analytic`  
- CoA packaging: manual first (C-PACK-1); later new data module — **never** `daftar_account_base`  
- Tax: native engine only until TAX-MOD-1 reopened

### Completion gate
- [ ] Written finance acceptance of management CoA (or signed delta list)  
- [ ] KI-010 verified: company currency USD  
- [ ] SYP active; sample FX rate entered  
- [ ] Journals & outstanding accounts configured  
- [ ] DP account = 212000  
- [ ] Zero unintended moves before cutover freeze policy agreed  
- [ ] Tax: **GATE-TAX-LEGAL-1 passed** **or** explicit “management-only pilot — not statutory” watermark  
- [ ] CV-* checklist status recorded (pass / N/A / deferred)  

**Hard block for production**: C-TAX-1/2, C-LEGAL-1, or GATE-TAX-LEGAL-1 unresolved → GO blocked even if P1 pilot proceeds as management-only.

---

## P2 — Security and accounting access

### Prerequisites
- P1 journals usable  
- ADR-019 design accepted as working (SEC-MOD-1)

### Work
1. Manual grant path: assign `group_account_user` / readonly as needed (**do not** change global manager imply — ADR-007).  
2. Implement thin `daftar_security_access` when SEC-MOD-1 approved: role packs, grant wizard, approval matrix skeleton, optional lock UI.  
3. Finance sets SEC-THRESH-1 numbers.  
4. Confirm W-LOCK-1: Controller owns lock dates.  
5. Document SoD matrix operational SOP for core AR/AP until domain modules exist.  
6. Restrict `base.group_system` to named admins (SEC-ADMIN-1).  
7. Adopt attachment SOP from [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) (ADR-023): checklists, no public payroll files, DOC-DEL-1; defer `daftar_document_archive` until DOC-MOD-1.

### Module dependencies
- `daftar_security_access` (design → implement) depends on `base`, `account`  
- Consumed by later domain modules  
- Document archive remains native+SOP unless DOC-MOD-1

### Completion gate
- [ ] Accountant can open full journal UI (KI-005 mitigated)  
- [ ] Role packs or equivalent grants documented per named user  
- [ ] Lock ownership assigned  
- [ ] Thresholds filled or explicit interim SOP  
- [ ] Attachment/confidentiality SOP published  
- [ ] T-SEC smoke tests from security design pass on UAT  

---

## P3 — Analytic projects and departments

### Prerequisites
- P1 CoA for expense/income accounts  
- **D8 decision**: use Project app? (required for P7 bridges)  
- Analytic Accounting group enabled

### Work
1. Ensure native Project Plan intact.  
2. Create Departments plan + starter analytic accounts (UI or `daftar_analytic_accounting` seed).  
3. If D8 = yes: install `project`, `project_account` on target DB.  
4. Link projects via native Departments plan column (D3).  
5. Configure applicability (D4: optional pilot → mandatory later).  
6. Distribution models for recurring patterns (optional).  
7. Decide D9 auto-create with timesheet strategy.

### Module dependencies
- Native `analytic`, optional `project`/`project_account`  
- `daftar_analytic_accounting` (thin)

### Completion gate
- [ ] Departments plan exists with ≥ starter depts  
- [ ] Sample project has Project Plan analytic (+ dept column if used)  
- [ ] D8 recorded  
- [ ] KI-012 updated if Project installed  

---

## P4 — Core invoices, payments, bank flows

### Prerequisites
- P1, P2, P3 (analytic optional on first invoice if D4 optional)  
- ADR-011 working acceptance  
- ADR-022 treasury design accepted as working baseline (not necessarily finance-approved)  
- Journals: Bank USD **101401**, outstanding **101403/101404**, suspense **101402**, transfer **101701**; SYP bank/cash when CoA allows  
- Optional: install `sale` if customer DP in pilot; `hr_expense` if reimbursements

### Work
1. Pilot WF-ACC-002/012 customer invoice + credit + receipt.  
2. Pilot WF-ACC-001/013 vendor bill + refund + payment.  
3. Pilot WF-ACC-004/015/006 + WF-TREAS-001..003 per [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md): payments via OR/OP, internal transfer via **101701**, manual statement matching (Community forms).  
4. Pilot WF-ACC-016 SYP document with FX to USD (**441000/641000**).  
5. Pilot cash count difference (**442000/642000**) and bank fee (**620000**).  
6. Pilot WF-ACC-008 expense reimbursement if `hr_expense` installed.  
7. Pilot WF-ACC-017 draft→review→post→reconcile (chatter/SOP per W-APPR-1).  
8. Trial bank recon UX → decide `daftar_cash_bank` (KI-006 / TREAS-UX-1); confirm TREAS-XFER-1 / TREAS-IMP-1.  
9. Commercial advances native pilot: WF-ACC-018/019 (needs 112000 + DP 212000).  
10. Run T-TREAS-01..16 sample set (design tests; not executed in docs phase).

### Module dependencies
- Native `account` (+ `sale`/`purchase`/`hr_expense` as scoped)  
- No custom AR/AP / payment / recon engine  
- `daftar_cash_bank` only if TREAS-UX-1 fails

### Completion gate
- [ ] Balanced sample AR/AP/FX/transfer posted  
- [ ] AR/AP residuals reconcile  
- [ ] Outstanding receipt/payment (**101403/101404**) clear to **101401** correctly  
- [ ] **101701** clears after two-leg transfers  
- [ ] Month-end recon pack evidence (GL vs statement)  
- [ ] Bank UX decision recorded (build / defer `daftar_cash_bank`)  
- [ ] ADV-CUST-1 verified (DP not income)  
- [ ] KI-014 pilot blockers cleared for core scope  

---

## P5 — Custom advances (employee) + commercial hardening

### Prerequisites
- P1 accounts 111500/112000/212000/214000  
- P4 commercial pilot OK  
- ADV-LEGAL-1 engagement started (hard for GO)  
- `hr` installed if employee advances in scope

### Work
1. Implement `daftar_employee_advances` (ADV-A/B lifecycle).  
2. SoD: requestor ≠ approver ≠ payer.  
3. Settlement vs repayment / `hr_expense` / manual payroll recovery.  
4. Month-end 111500 reconciliation procedure.  
5. Harden supplier/customer advance SOPs.

### Module dependencies
- `daftar_employee_advances` → `account`, `hr` (+ `hr_expense`)  
- Later bridge to `daftar_payroll_accounting` (ADV-PAY-1)

### Completion gate
- [ ] Issue/settle/overspend examples match design JEs  
- [ ] No income/expense at advance issuance  
- [ ] Access tests for own-advance visibility  
- [ ] Legal review status logged (may remain open → not production)  

---

## P6 — Asset management

### Prerequisites
- P1 FA accounts + FA-GL-NEW  
- FA-CAP-1, FA-LIFE-1 at least draft policy (lives required before GO)  
- P2 accountant/Controller access  
- P3 if FA-ANA-1 requires dept

### Work
1. Implement `daftar_asset_management` register, categories, SL schedule, cron/wizards.  
2. Capitalize from bill / opening.  
3. Depreciation draft-then-review (FA-AUTO-1).  
4. Transfer, improvement, impairment, disposal.  
5. Reconcile NBV to 151xxx−152xxx.

### Module dependencies
- `daftar_asset_management` → `account`, `analytic`, `mail` (+ optional `hr`)

### Completion gate
- [ ] Cap/dep/dispose UAT examples posted  
- [ ] No duplicate capitalization  
- [ ] Impairment distinct from ordinary dep  
- [ ] FA-LIFE-1 signed or “management estimate only” watermark  

---

## P7 — Inventory and project costing

### Prerequisites
- D8 = use Project; KI-012 install  
- INV-VAL-1, INV-COST-1 decided  
- C-INV-1 keep accounts  
- C-REV-1 (invoice pilot recommended)  
- Install: `stock`, `stock_account`, `purchase`, `purchase_stock`, `project_purchase`, `project_stock`, `project_stock_account`  
- Optional `hr_timesheet`

### Work
1. Warehouses, locations, product categories, cost method, valuation mode.  
2. Enable `analytic_costs` on project issue picking types.  
3. SOP Path 1 vs Path 2 (anti double-count).  
4. Pilot WF-PUR-001 → WF-INV-001/002/003/004.  
5. Project cost visibility via Analytic Items; margin sheet only if gap → `daftar_project_costing` (PC-MOD-1).  
6. WIP automation only if C-REV-1 approves (else WF-PROJ-005 off).

### Module dependencies
- Native stack above  
- Optional thin `daftar_project_costing` after pilot

### Completion gate
- [ ] Stock value reconciles to 110100/(110200)  
- [ ] Path 1/2 double-count test fails if violated (negative test)  
- [ ] Project material analytic present when configured  
- [ ] C-REV-1 recorded; WIP off unless approved  

---

## P8 — Payroll accounting

### Prerequisites
- Install `hr` (+ attendance/leave/work_entry/timesheet as needed) — KI-019  
- PAY-PROD-1, PAY-CUR-1  
- Statutory/legal checklist started (PAY-TERM-1, ADV-LEGAL-1)  
- CoA 230xxx / 630000 / 512000 / 612100  
- Advances module if recovery automated

### Work
1. Implement `daftar_payroll_accounting` (calc/import separate from posting).  
2. Monthly cycle: inputs → calc → approve → post → pay → reconcile.  
3. Pay-Split labor (512000 vs 630000) — no double expense with timesheets.  
4. Settlements / termination accounting per approved policy only.  
5. Confidentiality ACLs for wage.

### Module dependencies
- `daftar_payroll_accounting` → `account`, `analytic`, `hr` (+ optional timesheet, advances)

### Completion gate
- [ ] Register = GL  
- [ ] Pay-Split + timesheet dual-layer test  
- [ ] Advance recovery test  
- [ ] Statutory: approved **or** explicit non-statutory management payroll watermark  

---

## P9 — Budget management

### Prerequisites
- Analytic seed (P3)  
- Purchase/project installed for live commitments (BUD-INSTALL-1)  
- BUD-CTRL-1 / BUD-APPR-1 / BUD-ACT-STK-1 decided  
- BUD-OCA-1 = Daftar-native (proposed)

### Work
1. Implement `daftar_budget_management` headers/lines/revisions/exceptions/reservations.  
2. Wire Actual from AML/AAL; Commitment from POL; never payments; never GL on approve.  
3. Warn/block on PO/bill/expense per matrix.  
4. Align Path 1/2 with inventory design.

### Module dependencies
- `daftar_budget_management` → `account`, `analytic`, `mail` (+ soft purchase/project)

### Completion gate
- [ ] Avail formula verified on sample  
- [ ] Over-budget block/warn behaves per matrix  
- [ ] No GL created by budget approve  
- [ ] Anti double-count Path 1/2 tests pass  

---

## P10 — Financial reports

### Prerequisites
- Sufficient posted data from P4+  
- RPT-ENGINE-1 / RPT-CF-1 accepted as working  
- CoA line maps drafted  
- RPT-CLOSE-1 procedure drafted  

### Work
1. Implement `daftar_account_reports` statement engine on posted AML.  
2. BS, P&L, TB, GL, Journal, Partner Ledger, Aged AR/AP.  
3. CFS indirect pilot with explicit classification maps (not raw tags alone).  
4. 999998/999999 anti double-count.  
5. Management profitability views (GL vs analytic layers).  
6. Watermark management-only until legal sign-off.

### Module dependencies
- `daftar_account_reports` → `account`, `analytic` (+ soft links)

### Completion gate
- [ ] TB ties to BS/P&L  
- [ ] Aged ties to AR/AP control accounts  
- [ ] UAT-RPT-10 (equity) pass  
- [ ] CFS reconciling items documented  
- [ ] Legal pack status logged  

---

## P11 — Dashboards

### Prerequisites
- P10 report services  
- Role packs from P2  

### Work
1. Implement late `daftar_financial_dashboard` consuming report APIs.  
2. Role-based tiles (Controller, Accountant, PM, Management).  
3. No duplicate GL balances.

### Module dependencies
- `daftar_financial_dashboard` → reports + analytic

### Completion gate
- [ ] KPI numbers match underlying reports for sample period  
- [ ] Access restricted per role  

---

## P12 — Testing, migration, go-live readiness

### Prerequisites
- Phases in scope for go-live completed  
- [END_TO_END_TEST_PLAN.md](END_TO_END_TEST_PLAN.md) executed on UAT  
- [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](../04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md) accepted as working design (ADR-020); MIG-DATE-1 / MIG-MODE-1 / MIG-HIST-1 / MIG-ARAP-1 decided for the go-live scope  

### Work
1. Full regression + E2E lifecycle.  
2. Opening balances / cutover rehearsal per migration design (WF-MIG-001..010): masters → subledgers → inventory/assets/payroll/WIP (as scoped) → summary opening move excluding dual-loaded controls → post → bank opening statements → recon pack.  
3. Two clean UAT dry-runs (MIG-DRY-1) before production import.  
4. Period lock drill.  
5. Security SoD audit.  
6. Backup + rollback plan (restore drill on UAT).  
7. Training & SOP pack.  
8. Production approval checklist (finance, legal, HR, IT).

### Completion gate (GO)
- [ ] All critical tests green with evidence  
- [ ] Migration acceptance A-MIG-01..15 (or scoped waivers with Controller sign-off)  
- [ ] Opening TB balanced; AR/AP/advances/bank/inventory/NBV/payroll controls reconcile (in-scope)  
- [ ] No dual-counted subledger vs opening move  
- [ ] CoA/tax/legal approvals signed  
- [ ] **GATE-TAX-LEGAL-1** signed (or scoped waiver that production posts carry **no** statutory tax claim)  
- [ ] Currency, access, locks verified  
- [ ] No Enterprise dependency  
- [ ] `daftar_account_base` absent  
- [ ] Explicit **production approval** sign-off — until then system is **not** production-ready  

---

## Suggested parallel tracks (after P1)

```text
P2 Security ─────────────────────────────► consumed by all
P3 Analytic ─► P4 Core ─► P5 Advances
                │
                ├─► P6 Assets
                ├─► P7 Inventory/Project ─► P9 Budgets
                └─► P8 Payroll (needs HR)
P4 data volume ─► P10 Reports ─► P11 Dashboards
P12 wraps go-live
```

---

## Mapping to ACCOUNTING_ROADMAP phases

| Roadmap | Blueprint |
|---------|-----------|
| Phase 1 foundation design | Done (docs); remaining approvals → P1/P2 |
| 1b `daftar_security_access` | P2 |
| 2 `daftar_analytic_accounting` | P3 |
| 3 `daftar_account_reports` | P10 |
| 4 bank UX decision (ADR-022 / TREAS-UX-1) | P4 |
| 5 advances (+ optional expenses) | P5 |
| 6 assets | P6 |
| 6b native stock/project | P7 |
| 7 thin project costing | P7 late |
| 7b budgets | P9 |
| 8 payroll | P8 |
| 9 dashboard | P11 |

---

## Document history

| Date | Change |
|------|--------|
| 2026-11-28 | Mapped phases to stable Feature IDs F00–F12; linked FEATURE_INDEX / PROJECT_CONTROL. Docs only. |
| 2026-11-28 | Design closure: linked DESIGN_CLOSURE_REPORT; principles 7–9 (Python ≥3.12, env isolation, paired backup/rollback). Design package complete; phases still not executed; not production-ready. |
| 2026-11-28 | Linked P0 to infrastructure & BDR designs (ADR-024): DEV/UAT/PROD isolation, paired backups, RPO/RTO opens, Python ≥3.12, DOC-BK-1 drill gate. Not executed; not production-ready. |
| 2026-11-26 | Linked P1/GO to Syrian tax design (ADR-021): GATE-TAX-LEGAL-1, CV-* checklist, native-only tax until TAX-MOD-1. Not executed; no rates activated. |
| 2026-11-26 | Linked P12 to opening-balances migration design (ADR-020); added dry-run/recon/A-MIG gates. Not executed. |
| 2026-11-26 | Initial design-only implementation blueprint from final spec audit. Not executed. |
