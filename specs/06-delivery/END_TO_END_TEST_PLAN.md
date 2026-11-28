# End-to-End Test Plan — ASAS Ventures Accounting

**Status**: design test plan — **not executed** in this documentation task  
**Date**: 2026-11-26  
**Related**: [IMPLEMENTATION_BLUEPRINT.md](IMPLEMENTATION_BLUEPRINT.md), [FINAL_SPEC_AUDIT.md](FINAL_SPEC_AUDIT.md), [DESIGN_CLOSURE_REPORT.md](DESIGN_CLOSURE_REPORT.md), [DECISION_AND_BLOCKER_REGISTER.md](../02-decisions/DECISION_AND_BLOCKER_REGISTER.md), domain designs  

**Rules**: Do not invent tax rates. Skip or watermark tests that require unapproved statutory policies. Evidence required for GO.

---

## 1. Test types

| Type | Code | Purpose |
|------|------|---------|
| Unit | U | Model methods, constraints, compute, formula helpers |
| Integration | I | Multi-model posting (move ↔ payment ↔ analytic ↔ stock) |
| Security / access | S | Groups, record rules, SoD, confidentiality |
| Multi-currency | FX | USD books + SYP documents + gain/loss |
| Accounting reconciliation | R | Control accounts, TB, NBV, inventory, payroll register, budgets |
| Negative / exception | N | Forbidden actions, double-count, over-limit |
| End-to-end UAT | E | Business lifecycle with actors |
| Acceptance evidence | A | Signed screenshots/exports/TB packs |

---

## 2. Cross-module testing matrix

### 2.1 Foundation & CoA

| ID | Type | Scenario | Acceptance criteria | Evidence |
|----|------|----------|---------------------|----------|
| T-COA-01 | R | TB after CoA load, zero moves | All accounts listed; types match approved map; D=C | TB export |
| T-COA-02 | N | Attempt create colliding code | Blocked or unique constraint | Error log |
| T-COA-03 | I | Company defaults post invoice/bill | Correct AR/AP/income/expense | Posted move |
| T-CUR-01 | FX | Company currency = USD | `res.company.currency_id` = USD | Settings screenshot |
| T-CUR-02 | FX | SYP invoice converts | `amount_currency` SYP; balance USD; rate on move | Move + rate |
| T-CUR-03 | FX | Payment clears FX residual | Gain/loss 441000/641000 as designed; AR residual 0 | Reconcile + P&L |

### 2.2 Security

| ID | Type | Scenario | Acceptance criteria | Evidence |
|----|------|----------|---------------------|----------|
| T-SEC-01 | S | Accountant without Settings | Can post journals; cannot install apps | ACL check |
| T-SEC-02 | S | Invoicing-only user | Cannot open full accounting if denied | Menu check |
| T-SEC-03 | S | Manager ≠ account_user imply | ADR-007 still true after grants | Group XML/runtime |
| T-SEC-04 | S | Controller lock / Accountant blocked | Posting in locked period denied | Error |
| T-SEC-05 | S | Approver ≠ payer on advances | State machine/ACL enforces | Attempt log |
| T-SEC-06 | S | Wage confidentiality | Non-HR cannot read wage | Access error |
| T-SEC-07 | S | Own advance only (employee) | Cannot read peers | Record rule |
| T-SEC-* | S | Full pack T-SEC-01..16 from security design | Pass or waive with reason | Checklist |
| T-DOC-01..12 | mixed | Attachment/archive suite | Per [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) §9 | Checklist |
| T-INFRA-01..10 | Ops | Env isolation, TLS, secrets, Python/PG mins, rollback dry-run | Per [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](../05-infrastructure/INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md) §7 | Checklist |
| T-BDR-01..12 | Ops | Paired DB+filestore backup/restore, alerts, RTO measure | Per [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](../05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md) §6 | Checklist |

### 2.3 Core AR/AP/bank / treasury

See also T-TREAS-* in [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) §10 (ADR-022).

| ID | Type | Scenario | Acceptance criteria | Evidence |
|----|------|----------|---------------------|----------|
| T-AR-01 | E | Customer invoice + analytic | Posted; AR 121000; income 411–413; analytic lines | Move + AAL |
| T-AR-02 | I | Credit note | Reverses residual correctly | Reconcile |
| T-AR-03 | I | Receipt via outstanding then bank | 101403 clears; bank **101401** (not OP) | Statement |
| T-AP-01 | E | Vendor bill + analytic | AP 211000; expense/asset correct | Move |
| T-AP-02 | I | Vendor payment | **101404** → **101401**; AP clear | Payment |
| T-BNK-01 | I | Internal transfer USD↔SYP | **101701** clears; FX to 441000/641000 | Two journals |
| T-BNK-02 | R | Bank statement match | Outstanding cleared; no duplicate | Statement lines |
| T-BNK-03 | I | Bank fee via statement | **620000** + bank↓ | Statement + P&L |
| T-BNK-04 | I | Cash shortage/overage | **642000**/**442000**; cash GL = count | Count sheet |
| T-BNK-05 | R | Month-end recon pack | GL cash = statement ± explained uncleared OR/OP/suspense/transit | WF-TREAS-001 pack |
| T-BNK-06 | S | Invoice-only user cannot CRUD statements | Needs `group_account_basic` | ACL |
| T-BNK-07 | N | Treat **101404** OP as bank (or bank **101401** as outstanding) | Config/SOP catch; liquidity wrong | Review |
| T-TREAS-01..16 | mixed | Full treasury suite | Per treasury design §10 | Checklist |
| T-EXP-01 | I | `hr_expense` reimbursement | Expense → payable 214000 path per design; not 111500 | Moves |

### 2.4 Advances

| ID | Type | Scenario | Acceptance criteria | Evidence |
|----|------|----------|---------------------|----------|
| T-ADV-01 | E | Salary advance issue | Dr 111500 / Cr bank; **no** expense | Move |
| T-ADV-02 | I | Partial repayment | Residual decreases | Payment |
| T-ADV-03 | I | Expense advance settle vs `hr_expense` | Clear 111500; project cost analytic | Linked docs |
| T-ADV-04 | N | Overspend creates 214000 | Not silently absorbed | Move |
| T-ADV-05 | I | Supplier prepayment 112000 then bill apply | Asset then clear; expense at recognition | Moves |
| T-ADV-06 | I | Customer DP to 212000 | **Not** income until recognition | DP invoice |
| T-ADV-07 | N | Book DP to income account | Fail config test / SOP violation caught | Review |
| T-ADV-08 | R | Month-end 111500 listing | Matches open advances | Report |

### 2.5 Assets

| ID | Type | Scenario | Acceptance criteria | Evidence |
|----|------|----------|---------------------|----------|
| T-FA-01 | E | Capitalize bill to 151xxx | AP/bank counterpart; asset state | Asset + move |
| T-FA-02 | U | SL schedule generation | Lines = life policy | Schedule |
| T-FA-03 | I | Post depreciation | Dr 619000 / Cr 152xxx; NBV updates | Move |
| T-FA-04 | N | Double-post same period | Blocked | Error |
| T-FA-05 | I | Impairment | Dr 619200 / Cr accum; NBV down | Move |
| T-FA-06 | E | Disposal gain/loss | 451000 or 619100; gross/accum cleared | Move |
| T-FA-07 | R | Register NBV = GL | 151−152 = register | Recon sheet |
| T-FA-08 | N | Below threshold → 611000 | Not capitalized | Bill |

### 2.6 Inventory & project costing

| ID | Type | Scenario | Acceptance criteria | Evidence |
|----|------|----------|---------------------|----------|
| T-INV-01 | E | PO → receipt (Path 1) | Qty + value per INV-VAL-1 | Picking + move |
| T-INV-02 | I | Issue to project with analytic_costs | AAL on project; GL per valuation mode | AAL + AML |
| T-INV-03 | N | Path 1 + Path 2 same goods | Detect double project cost | Cost sheet |
| T-INV-04 | I | Return / scrap | 511500 (if approved) / inventory | Moves |
| T-INV-05 | R | Period valuation vs 110100 | Difference investigated = 0 or explained | Close report |
| T-PROJ-01 | E | Subcon bill Path 2 | 513000 + project analytic; no stock | Bill |
| T-PROJ-02 | I | Timesheet analytic labor | Hours×hourly_cost AAL; **no** payroll GL yet | AAL |
| T-PROJ-03 | N | WIP post without C-REV-1 | Blocked / not configured | Config |

### 2.7 Payroll

| ID | Type | Scenario | Acceptance criteria | Evidence |
|----|------|----------|---------------------|----------|
| T-PAY-01 | E | Monthly run post | Balanced; 630000/512000/230xxx | Run + move |
| T-PAY-02 | I | Pay-Split | Total expense = payroll cost; analytic on 512000 | AML+AAL |
| T-PAY-03 | N | Timesheet money also posted as second GL expense | Must not occur | Recon |
| T-PAY-04 | I | Advance recovery | Cr 111500 in payroll shape | Run line |
| T-PAY-05 | R | Register = GL | Control totals match | Export |
| T-PAY-06 | S | Payslip confidentiality | Restricted | ACL |
| T-PAY-07 | N | Negative net | Blocked (PAY-NET-1) | Error |
| T-PAY-08 | FX | SYP wage / USD books (if PAY-CUR-1) | Conversion per policy | Move |

### 2.8 Budgets

| ID | Type | Scenario | Acceptance criteria | Evidence |
|----|------|----------|---------------------|----------|
| T-BUD-01 | U | Avail = B−A−C−R−V | Formula unit tests | Test results |
| T-BUD-02 | I | PO confirm commitment | C increases; no GL | Budget line |
| T-BUD-03 | I | Bill releases C → A | No double count | Line history |
| T-BUD-04 | N | Payment alone changes A | Must not | Payment |
| T-BUD-05 | N | Over-budget without exception | Warn/block per BUD-CTRL-1 | UI |
| T-BUD-06 | I | Exception approval then proceed | Audit trail | Exception |
| T-BUD-07 | N | Budget approve posts GL | Must not create move | DB check |
| T-BUD-08 | I | Path 1 actual source per BUD-ACT-STK-1 | Single count | Sample |

### 2.9 Reports & close

| ID | Type | Scenario | Acceptance criteria | Evidence |
|----|------|----------|---------------------|----------|
| T-RPT-01 | R | Trial Balance | D=C; includes 999998/999999 rules | TB |
| T-RPT-02 | R | BS ↔ TB | Assets=Liab+Equity incl CY earnings rule | Pack |
| T-RPT-03 | R | P&L ↔ TB | Income/expense totals | Pack |
| T-RPT-04 | R | Aged AR/AP ↔ control | Sum residuals = 121000/211000 (scoped) | Aged |
| T-RPT-05 | R | Partner ledger | Matches move lines | Export |
| T-RPT-06 | I | CFS indirect | Net income → cash reconciling; maps explicit | CFS + worksheet |
| T-RPT-07 | N | Draft moves excluded | Not in statements | Draft sample |
| T-RPT-08 | R | UAT-RPT-10 equity | No double-count profit | BS note |
| T-RPT-09 | S | Report role access | Readonly vs manager | ACL |
| T-CLOSE-01 | E | Period lock after close | Further posts blocked | Lock |

### 2.10 Opening balances & data migration

| ID | Type | Scenario | Acceptance criteria | Evidence |
|----|------|----------|---------------------|----------|
| T-MIG-01 | R | Opening TB after load | ΣD = ΣC; matches signed source TB (in-scope) | TB export |
| T-MIG-02 | N | Dual-load AR: open invoices **and** summary 121000 opening | Detected / blocked by recon (INT-03) | Recon exception |
| T-MIG-03 | R | Aged AR ↔ 121000; Aged AP ↔ 211000 | Residuals equal controls | Aged + TB |
| T-MIG-04 | I | Open SYP invoice residual | `amount_currency` + USD balance; rate on evidence table | Move + T-FX |
| T-MIG-05 | R | Bank/cash opening vs statement “Opening balance” | Liquidity GL matches statement per journal/currency | Statement + GL |
| T-MIG-06 | R | Inventory valuation ↔ 110100 (if stock in scope) | Difference 0 or Controller-explained | Valuation report |
| T-MIG-07 | R | Asset register NBV ↔ 151xxx−152xxx (if assets in scope) | Match per FA-OPEN-1 | Register + TB |
| T-MIG-08 | R | Advances 111500 / 112000 / 212000 listings | Match open docs | Partner/advance listing |
| T-MIG-09 | R | Payroll liabilities 230xxx (if in scope) | Register = GL | Export |
| T-MIG-10 | N | Full historical P&L repost when MIG-HIST-1 = BS mode | Must not occur | P&L period check |
| T-MIG-11 | I | `account_opening_date` = \(D\); opening move date = \(D-1\); posted | Native fields correct | Company + move |
| T-MIG-12 | A | Two clean UAT dry-runs (MIG-DRY-1) | A-MIG-01..15 pack signed | Sign-off |
| T-MIG-13 | N | Import opening_balance after opening move posted | Community blocks until draft reset | Error |
| T-MIG-14 | E | Rollback restore drill on UAT | Pre-import backup restores cleanly | Ops log |

**Spec links:** [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](../04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md); ADR-020; A-MIG-01..15; INT-01..14.

---

## 3. Sample end-to-end lifecycle (UAT master scenario)

**Goal**: One realistic construction/IT hybrid job from procurement through period close.  
**Assumptions for scenario**: CoA approved for management pilot; USD books; Project+stock+purchase installed; INV-VAL-1 chosen; C-REV-1 = invoice-based (no WIP); payroll optional extension marked (*).

### Actors
PM, Purchaser, Warehouse, Accountant, Controller, Treasurer, Sales/PM billing, (optional) Payroll officer.

### Story — Project “Damascus Fit-Out — Phase A”

| Step | Action | Modules | Expected accounting | Test IDs |
|------|--------|---------|---------------------|----------|
| 1 | Create project + dept analytic | project, analytic | Project Plan + Departments columns | T-ANA via P3 |
| 2 | Activate project budget materials+subcon | budget | B set; Avail=B | T-BUD-01 |
| 3 | RFQ→PO materials $10,000 USD | purchase | Commitment C=+10,000; **no JE** | T-BUD-02 |
| 4 | Receive materials to stock | stock | Qty on hand; value per INV-VAL-1 | T-INV-01 |
| 5 | Vendor bill for stock | account | Perpetual: Dr 110100 / Cr 211000 (or periodic variant) | T-AP-01 |
| 6 | Pay vendor (part $6,000) | payment | Clear AP partial; bank/outstanding | T-AP-02 |
| 7 | Issue $2,000 materials to project | stock+analytic | Analytic cost; GL consumption if perpetual | T-INV-02 |
| 8 | Subcontractor bill $4,000 Path 2 | account | Dr 513000 / Cr 211000 + project analytic | T-PROJ-01 |
| 9 | Budget lines update | budget | Materials A/C per rules; subcon A=+4,000 | T-BUD-03 |
| 10 | Log timesheets 40h | hr_timesheet | Analytic labor only | T-PROJ-02 |
| 11* | Payroll run with Pay-Split | payroll | 512000 project + 630000 admin; recover advance if any | T-PAY-02/04 |
| 12 | Customer down payment $5,000 | sale+account | Cr 212000 (not income); receipt clears AR | T-ADV-06 |
| 13 | Progress invoice $12,000 | account | Dr AR; Cr revenue 412000; clear DP portion | T-AR-01 |
| 14 | Customer pays remainder (SYP allowed) | payment+FX | FX gain/loss if SYP; AR=0 | T-CUR-02/03 |
| 15 | Capitalize site tool $1,200 | assets | 151xxx; not 611000 | T-FA-01 |
| 16 | Run monthly depreciation | assets | 619000 / 152xxx | T-FA-03 |
| 17 | Reconcile bank | account | Outstanding clear | T-BNK-02 |
| 18 | Inventory valuation close | stock_account | 110100 recon | T-INV-05 |
| 19 | Run TB / BS / P&L / Aged / CFS | reports | Tie-outs | T-RPT-01..08 |
| 20 | Controller locks period | account/security | Further posts blocked | T-CLOSE-01 / T-SEC-04 |

### Acceptance for master scenario
- All steps posted/balanced where JE expected.  
- Project cost sheet (native Analytic Items ± custom) shows materials + subcon (+ labor GL if *).  
- Budget Avail consistent; payments did not inflate Actuals.  
- No double-count Path 1/2; no DP income leak; no timesheet+payroll double GL.  
- TB balanced; BS equity rule holds.  
- Evidence pack archived (moves PDF/XLSX, TB, bank, inventory, budget snapshot).

---

## 4. Negative / exception catalog (must run)

| ID | Attempt | Expected |
|----|---------|----------|
| N-01 | Post in locked period | Denied |
| N-02 | Employee books own advance approval as payer | Denied |
| N-03 | Customer DP account = income | Config test fail |
| N-04 | Bill Path 2 + stock issue analytic for same delivery without policy | Flagged double cost |
| N-05 | Budget approve creates `account.move` | Fail |
| N-06 | Include draft invoice in P&L | Fail |
| N-07 | Count payment as budget Actual | Fail |
| N-08 | Post payroll timesheet amount again as misc JE “labor” | Fail recon |
| N-09 | Dispose asset without attachment (FA-DOC-1) | Blocked |
| N-10 | Clerk uses Settings / install apps | Denied |
| N-11 | Dual-load AR/AP opening + open invoices | Fail recon INT-03 |
| N-12 | Repost closed-year revenue as live P&L at cutover (BS mode) | Fail MIG-HIST-1 |
| N-13 | Leave unexplained 101403/101404 at GO | Fail INT-13 |

---

## 5. Evidence standard (GO)

For each critical test: date, environment/DB, build/module versions, actor user, screenshots or exports, move IDs, pass/fail, defects link.  
Store under a UAT evidence folder (outside or inside repo per KI-002 — **no secrets**).

---

## 6. Entry / exit criteria

### Entry (start UAT)
- Blueprint phases for scope under test completed on UAT DB  
- CoA loaded per approved (or watermarked management) chart  
- Named test users with role packs  
- Master data: partners, products, journals, analytic plans, one warehouse/project  
- For migration UAT: signed templates + frozen FX table + MIG-* decisions for scope  

### Exit (scope complete)
- All Priority-1 tests pass  
- Open P1 defects waived only with Controller sign-off  
- Reconciliation pack attached (including T-MIG-* / A-MIG-* when cutover in scope)  
- Known policy opens listed as watermarks (tax, statutory payroll, etc.)  

### Production approval (separate)
- Finance + Legal + HR + IT sign [DECISION_AND_BLOCKER_REGISTER.md](../02-decisions/DECISION_AND_BLOCKER_REGISTER.md) critical blockers  
- Migration recon pack Controller-signed if go-live includes opening balances  
- Until then: **not production-ready**

---

## 7. Document history

| Date | Change |
|------|--------|
| 2026-11-28 | Design closure: tests remain the acceptance backbone for blueprint P0–P12; linked DESIGN_CLOSURE_REPORT. Still not executed; not production-ready. |
| 2026-11-28 | Added T-INFRA-01..10 and T-BDR-01..12 pointers (ADR-024). Not executed; not production-ready. |
| 2026-11-26 | Added §2.10 migration tests T-MIG-01..14, negative N-11..13, entry/exit links to ADR-020. Not executed. |
| 2026-11-26 | Initial cross-module E2E test plan and sample lifecycle. Not executed. |
