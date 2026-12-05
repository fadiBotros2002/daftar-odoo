# Advances & Prepayments Design — Daftar

**Status**: `design` proposal — **NOT finance/legal-approved**  
**Date**: 2026-11-26  
**Scope**: Documentation only. No modules, no database changes, no restore of `daftar_account_base`.  
**Company**: Daftar (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community `account` + `analytic` (+ `hr`, `hr_expense`, `sale`, `purchase` where native)  
**Related**: [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md), [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md), [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md), [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md), [DECISIONS.md](../02-decisions/DECISIONS.md) (ADR-008/009/010/011/012/013)

### Principles (preserved)

1. Do **not** classify advances as income or expense at issuance.
2. Employee **expense advances** ≠ **expense reimbursements** (`hr_expense`) ≠ **accrued expenses** (211100) ≠ **salary advances**.
3. Customer advances are **liabilities** until revenue recognition conditions are met (IFRS 15 concepts; local confirmation open).
4. Supplier advances are **assets** (prepayments), distinct from Trade Payables (211000).
5. Working CoA numbering = **Preserve + Add** (ADR-012); codes below are the working proposal — **not finance-approved**.
6. Departments/projects stay on **analytic** dimensions (ADR-009); do not encode them in GL.
7. Prefer **native** Community for commercial prepayments; custom `daftar_employee_advances` only for employee advance lifecycle gaps.
8. No Enterprise payroll / Approvals app assumed.

---

## 1. Scope & category map

| ID | Category | Nature at issuance | Working GL | Primary workflow | Path |
|----|----------|--------------------|------------|------------------|------|
| ADV-A | Salary advances | Employee receivable | **111500** | WF-ACC-009-A | **Custom** `daftar_employee_advances` (+ later payroll bridge) |
| ADV-B | Employee expense advances | Employee receivable | **111500** | WF-ACC-009-B | **Custom** `daftar_employee_advances` (settle vs `hr_expense`) |
| ADV-C | Supplier advances | Prepaid asset | **112000** | WF-ACC-018 | **Native** config (+ SOP); thin custom only if UX insufficient |
| ADV-D | Customer advances | Unearned liability | **212000** | WF-ACC-019 | **Native** `sale` down payment + company DP account |

Supporting payables (not advances):

| Code | Use | Do not confuse with |
|------|-----|---------------------|
| **214000** | Employee payables — expense reimbursements / overspend | Customer deferred revenue **212000** |
| **214100** | Employee payables — final settlements | — |
| **230000** | Salaries payable | Advance receivable **111500** |
| **211000** | Trade payables | Supplier prepayment **112000** |
| **211100** | Accrued expenses (services received, not yet billed) | Expense advances |
| **141000** | Prepaid expenses (rent/insurance periods) | Supplier advances **112000** / employee advances |

---

## 2. Account mapping (proposed CoA — not finance-approved)

| Code | English | `account_type` | Category | Status in CoA |
|------|---------|----------------|----------|---------------|
| **111500** | Employee Advances | `asset_receivable` | ADV-A, ADV-B | NEW (free) — C-EMP-1 |
| **111600** | Employee Receivables — Other | `asset_receivable` | Non-advance dues | NEW (free) |
| **112000** | Advances to Suppliers | `asset_prepayments` | ADV-C | NEW (free) |
| **212000** | Customer Prepayments / Deferred Revenue | `liability_current` | ADV-D | EXISTING-RENAME |
| **214000** | Employee Payables — Expenses | `liability_payable` | Overspend / reimbursement | NEW (free) |
| **214100** | Employee Payables — Settlements | `liability_payable` | Final settle | NEW (free) |
| **230000** | Salaries Payable | `liability_current` | Payroll net | EXISTING |
| **101401** | Bank — USD | `asset_cash` | Disbursement / recovery | EXISTING-RENAME |
| **101200** | Bank — SYP | `asset_cash` | SYP disbursement | NEW |
| **101510** | Cash — SYP Petty | `asset_cash` | Small cash issues | NEW (**not** 101300) |
| **441000** / **641000** | FX Gain / Loss | income / expense | Multi-currency settle | EXISTING |
| **514000** / **614000** | Direct / Admin expense | expense | Expense advance settlement classification | NEW / policy |

**Forbidden remaps** (already resolved collisions): do not use **101300** for cash; do not use **212000** for employee payables; do not book employee advances as vendor bills on **211000**.

---

## 3. Category A — Salary advances

### 3.1 Business process

| Step | Actor | Action |
|------|-------|--------|
| 1. Request | Employee / HR | Create salary advance request (amount, currency, reason, proposed recovery plan) |
| 2. Approve | Configured Approver (manager / HR / finance per policy) | Approve or refuse; set max amount / recovery schedule |
| 3. Pay | Treasury / Accountant (≠ Approver) | Outbound payment; post receivable |
| 4. Recognize | Accountant | Balance sits on **111500** (asset), partner = employee `work_contact_id` |
| 5. Settle | HR / Payroll / Accountant | Authorized payroll deduction and/or cash/bank repayment |
| 6. Close | Accountant | Reconcile receivable lines; mark advance settled / partially settled |

### 3.2 Accounting treatment

**Issuance (USD $500):**

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 111500 Employee Advances | 500 | | Optional (dept only; **not** a project cost substitute) |
| 101401 Bank — USD | | 500 | — |

**Partial cash repayment ($200):**

| Account | Dr | Cr |
|---------|----|----|
| 101401 Bank — USD | 200 | |
| 111500 Employee Advances | | 200 |

**Payroll deduction ($300) — illustrative when payroll GL bridge exists:**

| Account | Dr | Cr |
|---------|----|----|
| 230000 Salaries Payable *(or payroll clearing)* | 300 | |
| 111500 Employee Advances | | 300 |

Exact payroll clearing shape depends on future `daftar_payroll_accounting` / payroll product (open C-PAY-1 / ADV-PAY-1). Until then, use approved misc journal with dual control.

**SYP issuance (e.g. SYP 1,000,000 → USD books at rate):** enter payment in SYP; company amount in USD on the move; outstanding balance tracked in company currency. Settlement in different currency may generate FX on **441000/641000** (WF-ACC-016).

### 3.3 Settlement & open balances

- Partial repayments allowed; residual remains open on 111500.
- Outstanding = sum of unreconciled receivable lines for the employee partner on 111500 (filtered by advance document).
- Do **not** expense salary advances at issue.
- Supporting docs: signed request, approval record, payment proof, recovery schedule, payroll deduction authorization.

### 3.4 Local legal flags (professional verification required)

| Topic | Design stance |
|-------|---------------|
| Max % of net pay deductible | **Open** — ADV-LEGAL-1; do not invent Syrian labour limits |
| Written employee consent | Recommended control; legal form TBD |
| Interest on advances | Default **no interest** unless finance policy says otherwise (ADV-INT-1) |
| Taxable benefit treatment | **Open** — ADV-TAX-1 |

---

## 4. Category B — Employee expense advances

### 4.1 Business process

| Step | Actor | Action |
|------|-------|--------|
| 1. Request | Employee | Request funds for business trip/site spend; optional project + department |
| 2. Approve | Manager / Approver | Approve amount, currency, purpose, analytic hint |
| 3. Issue | Treasury / Accountant | Pay employee; post **111500** |
| 4. Spend & claim | Employee | Submit receipts via **`hr.expense`** (reimbursement app — after-the-fact classification) |
| 5. Approve expenses | Manager | Approve expense lines / refuse |
| 6. Settle advance | Accountant | Apply approved expenses against advance; return unused cash **or** reimburse overspend via **214000** |
| 7. Monitor | Controller | Overdue advances without claims |

### 4.2 Distinction rules

| Item | Treat as |
|------|----------|
| Cash given **before** spend | ADV-B expense advance → **111500** |
| Employee paid personally, claims later | WF-ACC-008 reimbursement → expense + **214000** |
| Services received, bill not yet received | Accrued expense → **211100** (not an advance) |
| Salary advance | ADV-A (same GL, different `advance_type` / recovery path) |

### 4.3 Accounting examples (USD)

**Issue $300 expense advance (optional project analytic on issuance — usually blank or dept):**

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 111500 Employee Advances | 300 | | Optional dept |
| 101510 Cash SYP / 101401 Bank | | 300 | — |

**Classify approved expenses $250 (project Alpha / Construction) — settle against advance:**

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 514000 Other Direct Project Costs *(or product account)* | 250 | | Project + Dept **Yes** |
| 111500 Employee Advances | | 250 | — |

**Return unused $50:**

| Account | Dr | Cr |
|---------|----|----|
| 101510 / 101401 | 50 | |
| 111500 Employee Advances | | 50 |

**Overspend example — advance $300, approved expenses $360:**

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 514000 … | 360 | | Project + Dept |
| 111500 Employee Advances | | 300 | — |
| 214000 Employee Payables — Expenses | | 60 | — |

Then pay overspend: Dr 214000 / Cr Bank.

**SYP receipts / SYP advance:** expense and advance currencies may differ from company USD; convert per move rates; FX differences on residual clearings follow WF-ACC-016.

### 4.4 Analytic treatment

| Event | Analytic |
|-------|----------|
| Advance issuance | Optional department; project usually **No** (cash float is not project cost) |
| Expense classification | Project ± Department **Yes** (same as WF-ACC-008/014) |
| Cash return / overspend payable | **No** |

### 4.5 Supporting documentation

Request + approval; payment proof; receipts/invoices; expense records; settlement worksheet (advance vs expenses vs return/overspend); overdue follow-up notes.

---

## 5. Category C — Supplier advances (commercial prepayments)

### 5.1 Business process

| Step | Actor | Action |
|------|-------|--------|
| 1. Request / PO | Purchase / PM | Agree advance % or amount with supplier (contract/PO) |
| 2. Approve | Purchase Manager / Finance (threshold) | Authorize prepayment |
| 3. Pay | Accountant / Treasury | Outbound payment to supplier; post **112000** (preferred) |
| 4. Deliver / bill | Purchase / Accountant | Receive goods/services; vendor bill |
| 5. Apply | Accountant | Clear 112000 against bill / expense / asset |
| 6. Refund / residual | Accountant | Supplier refund or leave open prepaid balance |

### 5.2 Accounting treatment

**Preferred Daftar pattern — prepaid asset (USD $2,000):**

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 112000 Advances to Suppliers | 2,000 | | Optional (project if known) |
| 101401 Bank — USD | | 2,000 | — |

**Apply when vendor bill $5,000 for project materials arrives:**

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 511000 Direct Project Materials | 5,000 | | Project + Dept |
| 112000 Advances to Suppliers | | 2,000 | — |
| 211000 Trade Payables | | 3,000 | — |

**Alternate native Odoo pattern (payment to payable):** outbound `account.payment` to supplier payable creates an open debit on AP; later bill reconciles via Outstanding debits. **Daftar preference:** use **112000** so advances are not mixed with ordinary AP aging — configure payment `destination_account_id` / dedicated journal SOP accordingly.

**PO-linked down payments (Community):** create advance bill → `bill.to.po.wizard` “Add Down Payment” → later bills deduct `is_downpayment` lines. Compatible with Daftar if the advance bill lines hit **112000** (or clear to 112000), not income.

**Refund of unused advance:**

| Account | Dr | Cr |
|---------|----|----|
| 101401 Bank | 500 | |
| 112000 Advances to Suppliers | | 500 |

### 5.3 Controls & docs

Contract/PO clause; advance invoice or payment request; bank proof; GRN / service acceptance; application worksheet; supplier statement reconciliation at month-end.

---

## 6. Category D — Customer advances (commercial prepayments)

### 6.1 Business process

| Step | Actor | Action |
|------|-------|--------|
| 1. Agree | Sales / PM | Contract requires prepayment / milestone deposit |
| 2. Invoice down payment | Accountant / Sales | Native `sale.advance.payment.inv` (%, fixed) |
| 3. Receive | Treasury / Accountant | Inbound payment; reconcile DP invoice |
| 4. Recognize liability | System | Credit **212000** (company `downpayment_account_id`) — **not** revenue |
| 5. Deliver / final invoice | Sales / Accountant | Final invoice with `deduct_down_payments` |
| 6. Refund / residual | Accountant | Credit note / refund payment; clear leftover liability |

### 6.2 Accounting treatment

**Configure:** `res.company.downpayment_account_id` = **212000** (`liability_current`).  
Without this, Community may default down payments to **income** — unacceptable for Daftar working policy.

**Down payment invoice $10,000 (USD):**

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 121000 Trade Receivables | 10,000 | | — |
| 212000 Customer Prepayments / Deferred Revenue | | 10,000 | Optional project |

**Receipt:**

| Account | Dr | Cr |
|---------|----|----|
| 101401 Bank — USD | 10,000 | |
| 121000 Trade Receivables | | 10,000 |

**Final invoice $40,000 with DP deduction $10,000 (net AR $30,000) — illustrative shape:**

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 121000 Trade Receivables | 30,000 | | — |
| 212000 Customer Prepayments … | 10,000 | | — |
| 411000–413000 Revenue | | 40,000 | Project + Dept **Yes** |

*(Exact line composition follows Odoo DP negative lines / tax setup; amounts illustrative.)*

**Partial application / multi-invoice:** residual credit remains on 212000 until applied or refunded.

**Refund:**

| Account | Dr | Cr |
|---------|----|----|
| 212000 … | 1,000 | |
| 121000 / Bank | | 1,000 |

**SYP customer advance:** document currency SYP; books USD; FX on open AR/liability clearings per WF-ACC-016. Do not treat FX as revenue from the advance itself.

### 6.3 Revenue recognition note

Liability remains until performance obligations are met (IFRS 15 concepts). Construction % of completion vs invoice-based recognition remains open (**C-REV-1**). This design does **not** auto-amortize deferred revenue (Enterprise deferred-revenue engines are **not** assumed).

### 6.4 Supporting docs

Contract; DP invoice; payment proof; delivery / milestone acceptance; final invoice with DP deduction; refund approval.

---

## 7. Internal controls

### 7.1 Roles (configurable — not statutory invention)

| Role | Responsibility | Typical groups (Community) |
|------|----------------|----------------------------|
| **Requester** | Creates advance / prepayment request | Employee / Purchase / Sales user |
| **Approver** | Approves amount & purpose; ≠ payer | Manager / Purchase Manager / Finance designee |
| **Payer (Treasury)** | Executes bank/cash payment | Invoice/payment rights |
| **Accountant** | Posts, applies, reconciles, FX | `group_account_invoice` (+ `group_account_user` for misc) |
| **Controller** | Month-end review, overdue, policy exceptions | Readonly + management |
| **HR (salary advances)** | Recovery schedule / payroll deduction auth | HR officer |

### 7.2 Segregation of duties

| Control | Rule |
|---------|------|
| SoD-1 | Approver must not be the same user as Payer for the same advance (policy; enforce in custom where possible) |
| SoD-2 | Accountant posting settlement should not sole-approve own advance |
| SoD-3 | Supplier/customer advance thresholds require dual approval above configurable amount |
| SoD-4 | Payroll deduction changes require HR + employee acknowledgment (legal review) |

### 7.3 Safeguards

| Control | Mechanism |
|---------|-----------|
| Supporting documents | Mandatory attachment before payment (SOP; custom required checkbox for employee advances) |
| Outstanding advances report | Open 111500 / 112000 / 212000 by partner + aging |
| Overdue monitoring | Due date / expected settlement date; activity reminders |
| Duplicate-payment | Block second payment on same approved request (custom for ADV-A/B); native chatter/payment matching for commercial |
| Month-end reconciliation | Subledger (advance docs) ↔ GL 111500/112000/212000; explain residuals |
| Audit trail | mail followers/chatter, payment refs, reconcile history, access rights |
| Access | Record rules: employees see own advances; accountants see all; managers see team (policy) |

### 7.4 Payroll deduction restrictions

Community has **no** payslip engine. Any deduction from salary requires:

1. Documented employee authorization.
2. Verification that deduction limits comply with Syrian labour rules (**ADV-LEGAL-1** — professional advice).
3. Clear audit link from payslip/payroll entry → advance settlement.
4. Until payroll product exists: manual approved JE only under Controller oversight.

---

## 8. Proposed data model (design — not implemented)

### 8.1 Custom — `daftar_employee_advances` (ADV-A / ADV-B)

| Model | Kind | Purpose |
|-------|------|---------|
| `daftar.employee.advance` | New | Header: employee, type (`salary` / `expense`), currency, amount, state, dates, analytic optional, residual |
| `daftar.employee.advance.line` | New (optional) | Settlement lines: payment, expense link, payroll ref, repayment, FX |
| `hr.expense` | Inherit (thin) | Optional link `daftar_advance_id` for settlement |
| `account.move` / `account.payment` | Link | Standard posting; do not fork payment engine |

**Suggested states:** `draft` → `submitted` → `approved` → `paid` → `partially_settled` → `settled` / `cancelled` / `overdue`.

**Key fields (design):** `employee_id`, `partner_id` (related work contact), `advance_type`, `currency_id`, `amount`, `amount_company_currency`, `amount_residual`, `date_request`, `date_payment`, `date_due`, `analytic_distribution` (optional), `payment_ids`, `expense_ids`, `move_ids`, `company_id`.

### 8.2 Native — commercial (ADV-C / ADV-D)

| Need | Native model |
|------|--------------|
| Supplier payment / bill / reconcile | `account.payment`, `account.move`, `account.partial.reconcile` |
| PO down payment link | `purchase.order.line.is_downpayment`, `bill.to.po.wizard` |
| Customer DP invoices | `sale.advance.payment.inv`, `sale.order.line.is_downpayment` |
| DP liability account | `res.company.downpayment_account_id` → **212000** |
| Multi-currency | payment/move currency fields + FX accounts |

No custom commercial advance document is required for pilot if SOPs + CoA + DP account are configured. Optional later UX wrapper only if finance demands a single “Advances” menu for suppliers.

### 8.3 Relationship sketch

```text
hr.employee ──work_contact_id──► res.partner
daftar.employee.advance ──employee_id──► hr.employee
daftar.employee.advance ──► account.payment / account.move (111500)
daftar.employee.advance ──► hr.expense (settlement, expense type)
sale.order ──down payment invoice──► account.move (212000)
purchase / vendor payment ──► account.move lines (112000)
```

---

## 9. Native vs custom feature matrix

| Capability | Native Community | Custom required? | Module / config |
|------------|------------------|------------------|-----------------|
| Salary advance request/approval/settlement | **No** | **Yes** | `daftar_employee_advances` |
| Expense cash advance issue & settle vs expenses | **No** (`hr_expense` is after-the-fact only) | **Yes** | `daftar_employee_advances` (+ link `hr.expense`) |
| Expense reimbursement (no prior advance) | **Yes** | No (optional thin policy) | `hr_expense` / optional `daftar_expenses` |
| Payslip deduction automation | **No** (no `hr_payroll` in Community) | Later | `daftar_payroll_accounting` + product decision |
| Supplier prepayment via payment + prepaid account | **Yes** (config/SOP) | Only if UX insufficient | `account` |
| PO down payment bill link | **Yes** | No | `purchase` |
| Customer down payment invoices | **Yes** | No | `sale` |
| Force DP to liability (not income) | **Yes** (company DP account) | Config mandatory | `downpayment_account_id` = 212000 |
| Multi-currency advances | **Yes** | No | `account` + rates |
| Analytic on expense settlement | **Yes** | No | `analytic` / `hr_expense` |
| Enterprise Approvals app | ENT — absent | Use states + activities + SoD | — |
| Outstanding / overdue advance reports | Partial (partner ledger) | **Yes** for ADV-A/B UX; commercial via aged prepaid/liability views later | advances module + later reports |

---

## 10. Exception scenarios

| Scenario | Handling |
|----------|----------|
| Partial repayment | Keep residual on 111500/112000/212000; state `partially_settled` |
| Overdue expense advance, no receipts | Escalate; optional block new advances; do not auto-expense |
| Lost receipts | Policy write-off / employee billing to 111600 — Controller approval |
| Advance paid twice | Custom uniqueness on paid request; reverse duplicate payment |
| Supplier advance > final bill | Refund or leave credit; do not silently income |
| Customer cancels after DP | Refund or credit note clearing 212000 |
| FX move between issue and settle | Post difference to 441000/641000; do not hide in expense |
| Employee left company with open advance | Recover via final settlement **214100** / legal collection — ADV-TERM-1 |
| Mistaken booking of advance as expense | Reverse; reclassify to 111500/112000 |

---

## 11. Reporting requirements

| Report | Content | Path |
|--------|---------|------|
| Employee advances outstanding | By employee, type, currency, residual USD, due date, aging | Custom (`daftar_employee_advances`) |
| Overdue employee advances | Residual where `date_due` passed / no settlement activity | Custom |
| Supplier advances (112000) | By vendor, residual, linked PO/bill | Native partner ledger / trial balance + SOP; later reports pack |
| Customer advances (212000) | By customer, residual, linked SO | Native + SO DP links |
| Month-end reconciliation | Subledger vs GL for 111500, 112000, 212000 | Controller checklist |
| Settlement history | Issue → expenses/payroll/payments → close | Custom chatter + lines |

Aged AR/AP legal packs remain separate (`daftar_account_reports`, KI-003).

---

## 12. Workflow index (new / extended)

| ID | Title | Status |
|----|-------|--------|
| **WF-ACC-009-A** | Salary advance issue & recovery | design (custom) |
| **WF-ACC-009-B** | Expense advance issue, claim settlement, return/overspend | design (custom) |
| **WF-ACC-018** | Supplier advance payment & application | design (native-first) |
| **WF-ACC-019** | Customer advance (down payment) & application | design (native-first) |
| WF-ACC-008 | Reimbursement without prior advance | unchanged (native) |
| WF-ACC-011 | Payroll GL (deduction bridge) | planned custom — dependency |

Detail for WF-ACC-009 / 018 / 019 is also mirrored in [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md).

---

## 13. Open decisions (finance / legal / HR)

| ID | Topic | Options | Recommendation |
|----|-------|---------|----------------|
| **ADR-013** | Adopt this advances/prepayments design | Accept / edit / reject | Accept as working design; **not** final policy approval |
| **C-EMP-1** | Create GL 111500 before module | Create now / wait | **Create when CoA approved** (workflow-ready) |
| **ADV-GL-1** | Share 111500 for salary + expense advances vs split accounts | Shared + `advance_type` / two GL codes | **Shared 111500** + type (simpler) |
| **ADV-TYPE-111500** | `asset_receivable` vs `asset_current` for 111500 | receivable / current | Keep receivable; confirm with accountant |
| **ADV-SUP-1** | Supplier advances via 112000 vs AP debit only | Prepaid asset / AP outstanding | **112000** preferred |
| **ADV-CUST-1** | Confirm `downpayment_account_id` = 212000 | Yes / other liability | **Yes** |
| **ADV-PAY-1** | Payroll deduction automation timing | After payroll product / manual JE only | Manual JE until `daftar_payroll_accounting` implemented ([PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), ADR-016); then automate recovery |
| **ADV-LEGAL-1** | Syrian payroll deduction limits & consent | Lawyer/HR review | **Mandatory before go-live** |
| **ADV-TAX-1** | Taxable benefit / withholding on advances | Accountant review | Open — do not invent |
| **ADV-INT-1** | Interest on employee advances | None / charge | **None** for pilot |
| **ADV-APPR-1** | Approval matrix thresholds | Chatter+SOP / custom multi-level | Align with W-APPR-1; custom states in advances module |
| **ADV-TERM-1** | Leaver with open advance | Final settle / legal | Policy with HR |
| **C-REV-1** | When customer advances become revenue | Invoice-based / % completion | Unchanged open CoA decision |
| CoA / ADR-012 | Overall chart approval | — | Still **NOT finance-approved** |

**This document does not mark accounting policies as finally approved.**

---

## 14. Implementation readiness (later — not this task)

1. Finance approves CoA accounts 111500 / 112000 / 212000 naming & types.
2. Configure company DP account, journals, FX rates (USD/SYP).
3. Pilot ADV-C/D on native flows with SOP.
4. Implement `daftar_employee_advances` (Phase 5 roadmap) for ADV-A/B.
5. Bridge to payroll when product chosen.
6. Never restore `daftar_account_base`.

---

## 15. Document history

| Date | Change |
|------|--------|
| 2026-11-26 | Initial design: salary advances, expense advances, supplier advances, customer advances; native vs custom matrix; controls; open finance/legal decisions. Documentation only; **not** finance/legal-approved. |
