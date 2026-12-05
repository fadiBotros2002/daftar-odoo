# Payroll & Employee Accounting Design — Daftar

**Status**: `design` proposal — **NOT finance/legal/HR-policy-approved**  
**Date**: 2026-11-26  
**Scope**: Documentation only. No modules, no database changes, no restore of `daftar_account_base`.  
**Company**: Daftar (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community `account` + `analytic` (+ Community HR apps when installed)  
**Related**: [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md), [ADVANCES_AND_PREPAYMENTS_DESIGN.md](ADVANCES_AND_PREPAYMENTS_DESIGN.md), [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](INVENTORY_AND_PROJECT_COSTING_DESIGN.md), [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md), [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md), [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md), [DECISIONS.md](../02-decisions/DECISIONS.md) (ADR-008/009/010/011/012/013/015 + ADR-016)

### Principles (preserved)

1. Prefer **native** Community HR masters, attendance, leave, timesheets, and expenses; custom only for payroll **calculation**, **GL posting**, and advance lifecycle gaps.
2. **Do not assume Enterprise** payroll, payslips, salary rules, or payroll accounting (`hr_payroll*` **absent** from this Community tree).
3. Keep **payroll calculation** separate from **GL posting** and from **analytic labor-cost estimates**.
4. One GL ledger only — never a second payroll books layer; post via native `account.move`.
5. Departments/projects stay on **analytic** dimensions (ADR-009); do not encode them in GL wage accounts beyond nature splits already in CoA (**512000** vs **630000**).
6. Working CoA numbering = **Preserve + Add** (ADR-012); codes below are the working proposal — **not finance-approved**.
7. Do **not** invent Syrian employment-law requirements, tax rates, social-insurance rates, mandatory benefits, or payroll deduction limits.
8. Do **not** restore `daftar_account_base` (ADR-010).

---

## 1. Scope

| In scope | Out of scope (this design) |
|----------|----------------------------|
| Employee master & confidential salary data model | Statutory Syrian payroll law text / rates |
| Salary structure components (business model) | Enterprise `hr_payroll` dependency |
| Monthly payroll cycle → GL | Parallel ledger / off-system books as system of record |
| Employee advances / reimbursements / final settlement accounting | Supplier/customer commercial advances (ADR-013 native) |
| Project labor: analytic vs GL reconciliation | Full HRIS / recruitment / skills product design |
| Proposed custom modules & security | Implementation code |

---

## 2. Native Community HR capability verification (2026-11-26)

### 2.1 Source availability vs runtime (`odoo_20`)

Read-only probe via `odoo-bin shell` (no installs, no config changes).

| Module | In Community source tree? | `ir.module.module` state on `odoo_20` | Notes |
|--------|---------------------------|--------------------------------------|-------|
| `hr` | **Yes** | **uninstalled** | Employees, departments, jobs, versions/contracts |
| `hr_contract` | **No** (not a separate module) | **NOT_IN_DB** | Contract data merged into Community `hr` via **`hr.version`** |
| `hr_work_entry` | **Yes** | **uninstalled** | Work entries / time rules (input layer) |
| `hr_attendance` | **Yes** | **uninstalled** | Depends on `hr`, `hr_work_entry` |
| `hr_holidays` | **Yes** | **uninstalled** | Time Off; depends on `hr_work_entry` |
| `hr_timesheet` | **Yes** | **uninstalled** | Task logs → `account.analytic.line` (labor **analytic**, not payroll GL) |
| `hr_timesheet_attendance` | **Yes** | **uninstalled** | Attendance ↔ timesheet bridge |
| `hr_expense` | **Yes** | **uninstalled** | Reimbursements → accounting |
| `hr_payroll` / `hr_payroll_*` | **No** | **NOT_IN_DB** | **No Enterprise/Community payroll package in this tree** |
| `project` / `project_account` | **Yes** | **uninstalled** | Required for timesheet project costing (KI-012) |
| `account` | **Yes** | **installed** | GL engine |
| `analytic` | **Yes** | **installed** | Analytic engine |

**Models when HR uninstalled:** `hr.employee`, `hr.version`, `hr.attendance`, `hr.leave`, `hr.expense`, `hr.work.entry`, `hr.payslip` → **absent** at runtime. `account.analytic.line` → **present** (analytic installed).

### 2.2 What Community HR provides (source-verified)

| Capability | Native model / field | Accounting effect |
|------------|----------------------|-------------------|
| Employee master | `hr.employee` | Partner via `work_contact_id` |
| Org department / job / manager | `hr.department`, `hr.job`, `parent_id` | **Not** analytic costing masters (ADR-009 D2) |
| Employment / contract versions | `hr.version` (`contract_date_start/end`, `wage`, calendar) | Master data only — **no auto GL** |
| Monthly gross wage | `hr.version.wage` (`groups="hr.group_hr_manager"`) | Confidential; no payslip engine |
| Structure **type** stub | `hr.payroll.structure.type` (name + calendar + country) | **Not** salary rules / payslips |
| Bank accounts | `hr.employee.bank_account_ids` | Payment method reference |
| Hourly cost for timesheets | `hr.employee.hourly_cost` | Analytic amount = `-(hours × hourly_cost)` |
| Attendance / leave / work entries | `hr.attendance`, `hr.leave`, `hr.work.entry` | Inputs only |
| Timesheet labor estimate | `account.analytic.line` via `hr_timesheet` | **Analytic only** — confirmed `_timesheet_postprocess_values` |
| Expense reimbursement | `hr.expense` → `account.move` | GL expense + employee payable (WF-ACC-008) |

### 2.3 What Community does **not** provide

| Gap | Implication |
|-----|-------------|
| Payslips / salary structures / salary rules / payroll batches | Custom calculation or external payroll file |
| Payroll journal automation | Custom `daftar_payroll_accounting` posting service |
| Employer/employee statutory computation | Policy + rates from Syrian professionals (**not invented here**) |
| Payroll ↔ advance deduction automation | Bridge after `daftar_employee_advances` + payroll product |
| Enterprise Approvals app | Use document states + activities + SoD |

### 2.4 Native vs custom matrix (summary)

| Function | Path |
|----------|------|
| Employee / dept / job / manager / bank / wage master | **Native** `hr` (+ versions) |
| Attendance, leave, work entries | **Native** (inputs) |
| Timesheet analytic labor estimates | **Native** `hr_timesheet` |
| Expense reimbursements | **Native** `hr_expense` |
| Salary / expense advances lifecycle | **Custom** `daftar_employee_advances` (ADR-013) |
| Payslip / payroll run calculation | **Custom** (inside or feeding `daftar_payroll_accounting`) **or** external import |
| GL payroll accrual, liabilities, payment, accrual/reversal | **Custom** `daftar_payroll_accounting` posting to native `account.move` |
| Project cost sheet / margin | Thin `daftar_project_costing` after pilot (ADR-015) — not a second payroll ledger |

---

## 3. Functional requirements

### 3.A Employee master data

| Requirement | Design |
|-------------|--------|
| Identifiers | Native employee name, badge/ID fields, `work_contact_id`, company |
| Employment status | Active/archived; contract dates on `hr.version`; departure via native departure flows |
| Department / job / manager | Native `department_id`, `job_id`, `parent_id` |
| Contract & salary | `hr.version`: dates, working calendar, **`wage` (monthly gross)** — HR Manager group |
| Currency | Company currency related on version (`currency_id`); SYP payment currencies on payment journals (ADR-008) |
| Payment method | Bank accounts on employee; cash/bank journal chosen at payment |
| Confidentiality | Wage/structure type restricted to `hr.group_hr_manager`; private PII to `hr.group_hr_user`; payroll run amounts to custom payroll confidentiality groups (see §9) |

**Policy open:** Whether Daftar stores only USD wage, only SYP wage, or dual contractual amounts (PAY-CUR-1). Books remain USD.

### 3.B Salary structure (business components — not statutory rates)

Illustrative **components** for a payroll run line (custom). Labels are management categories; Syrian statutory mapping is **open**.

| Component | Nature | Typical GL on recognition | Liability / clearing |
|-----------|--------|---------------------------|----------------------|
| Basic salary | Earnings | **630000** (admin/ops) and/or **512000** (direct project labor portion) | Feeds net → **230000** |
| Fixed allowances | Earnings | **630000** or **612100** Employee Benefits (PAY-ALL-1) | → **230000** |
| Variable allowances | Earnings | Same | → **230000** |
| Overtime | Earnings | **630000** / **512000** per allocation | → **230000** |
| Bonuses / commissions | Earnings | **630000** / **612100** / project portion per policy | → **230000** |
| Authorized deductions (non-statutory) | Deduction | Reduces net; may clear **111500** (advance) or other | Contra net |
| Employee statutory deductions | Deduction | Reduces net | **230100** (EXISTING-REVIEW) |
| Employer contributions | Employer cost | Expense **630000** or **612100** (PAY-ER-1) | **230200** (EXISTING-REVIEW) |
| Net salary payable | Liability | — | **230000** |

**Status labels for accounts:** EXISTING / EXISTING-RENAME / EXISTING-REVIEW / NEW (free) per CoA design — **none finance-approved**.

### 3.C Payroll cycle (WF-ACC-011)

| Step | Actor | Action |
|------|-------|--------|
| 1. Open period | HR / Payroll officer | Create payroll period (e.g. calendar month) |
| 2. Collect inputs | HR / Managers | Attendance, leave, overtime approvals, bonuses, variable inputs, advance balances, timesheets (for allocation) |
| 3. Validate | HR | Completeness: active employees in contract, missing bank data, open leavers |
| 4. Calculate | Payroll officer | Compute earnings/deductions/employer costs per structure (custom or import) |
| 5. Review | HR Manager | Soft lock draft run; variance vs prior month |
| 6. Approve | Finance Controller (≠ calculator) | Approve for posting |
| 7. Post accounting | Accountant | Generate balanced `account.move` (accrual) — **posting service only** |
| 8. Pay employees | Treasury | `account.payment` / batch payment clearing **230000** |
| 9. Remit liabilities | Treasury / Accountant | Pay statutory payables **230100/230200** when due (rates TBD) |
| 10. Reconcile | Controller | Payroll register = GL expense/liability; timesheet analytic vs labor GL (see §6) |
| 11. Corrections | Accountant | Reverse move / corrective entry with audit reason — never silent edit of posted moves |

### 3.D Employee settlements

| Scenario | Workflow | GL focus |
|----------|----------|----------|
| Salary advance | WF-ACC-009-A / ADV-A | Issue **111500**; recover via payroll deduction or repayment |
| Expense advance | WF-ACC-009-B / ADV-B | Issue **111500**; settle vs `hr.expense`; return/overspend **214000** |
| Reimbursement (no advance) | WF-ACC-008 | Expense + **214000** → pay |
| Outstanding employee balances | Month-end | Reconcile **111500**, **214000**, **214100**, **230000** |
| Termination / final settlement | WF-HR-PAY-TERM | Accrue unpaid wages/leave (**policy open** PAY-TERM-1); clear advances; pay via **214100** / **230000** |
| Period-end accrual (run not paid) | WF-ACC-011-ACC | Expense + **230000** (and statutory) in period; reverse or settle next period |

### 3.E Project labor costing

| Layer | What it is | Posts GL? |
|-------|------------|-----------|
| Timesheet analytic | `-(hours × hourly_cost)` on project analytic | **No** |
| Payroll GL | Posted salaries/benefits/employer cost | **Yes** |
| Project cost report | Mix of analytic estimates + allocated GL | Report logic |

**Anti-duplicate rules (aligned with ADR-015 §5.7 / PC-LAB-1):**

1. Timesheet **never** alone creates payroll expense in GL.
2. Do **not** post full payroll to **630000** **and** separately expense the same wages again to **512000** without a reclass/split that keeps total expense = payroll gross (+ employer).
3. Prefer **Pattern Pay-Split (recommended working design):** at payroll posting, split employee cost between **512000** (timesheet-weighted project share) and **630000** (remainder / admin). Employer cost follows same split or admin-only (PAY-ER-ALLOC-1).
4. Alternative **Pattern Pay-Reclass:** post all to **630000** (dept analytic), then month-end reclass Dr **512000** / Cr **630000** using timesheet weights — same total expense.
5. `hourly_cost` may differ from contractual wage/hours; treat timesheet amounts as **management estimates** unless finance adopts them as allocation keys only (PAY-TS-1).

---

## 4. Accounting treatment

All examples are **illustrative USD**, balanced, and use working CoA codes.  
**Status legend:** EXISTING | EXISTING-RENAME | EXISTING-REVIEW | NEW (proposed free code).  
**Not finance-approved. Statutory amounts are placeholders — replace after professional approval.**

### Account map used here

| Code | Name | Status | Role |
|------|------|--------|------|
| **630000** | Salaries & Wages — Operating | EXISTING-RENAME | Admin/ops salary expense |
| **512000** | Direct Project Labor | NEW | Project-charged labor expense |
| **612100** | Employee Benefits | NEW | Allowances/benefits (if split — PAY-ALL-1) |
| **230000** | Salaries Payable | EXISTING-RENAME | Net pay liability |
| **230100** | Employee Statutory Deductions Payable | EXISTING-REVIEW | Employee-side withholdings |
| **230200** | Employer Statutory Contributions Payable | EXISTING-REVIEW | Employer-side contributions |
| **111500** | Employee Advances | NEW | Advance receivable |
| **214000** | Employee Payables — Expenses | NEW | Reimbursements / overspend |
| **214100** | Employee Payables — Settlements | NEW | Final settlement payable |
| **211100** | Accrued Expenses | EXISTING-RENAME | Optional if accrual before payroll approve (PAY-ACCR-1) |
| **101401** | Bank — USD | EXISTING-RENAME | Payment |
| **101200** | Bank — SYP | NEW | SYP payment |
| **441000** / **641000** | FX Gain / Loss | EXISTING | Multi-currency settle |

Optional NEW (only if finance wants explicit other deductions): **230300** Other Employee Deductions Payable — **proposed free code; not created; open PAY-DED-GL-1**.

### Example 1 — Monthly gross salary accrual (admin employee)

Facts: Basic $2,000; no project split.

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 630000 Salaries & Wages — Operating | 2,000 | | Department **Yes** |
| 230000 Salaries Payable | | 2,000 | — |

### Example 2 — Allowances and bonuses

Facts: Fixed allowance $200 + bonus $300 booked to benefits (if PAY-ALL-1 = split); else fold into 630000.

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 612100 Employee Benefits *(or 630000)* | 500 | | Department **Yes** |
| 230000 Salaries Payable | | 500 | — |

### Example 3 — Employee deductions and liabilities

Facts: Gross earnings $2,500; employee statutory deduction **placeholder** $100; authorized advance recovery $200; net $2,200.

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 630000 / 612100 *(earnings already accrued — or combined entry)* | 2,500 | | Dept |
| 230100 Employee Statutory Deductions Payable | | 100 | — |
| 111500 Employee Advances | | 200 | — |
| 230000 Salaries Payable | | 2,200 | — |

*(If earnings were accrued earlier at gross to 230000, deduction entry instead reduces 230000 and credits 230100/111500 — same end balances. Prefer **one combined payroll move per employee or batch** for audit clarity — PAY-JE-1.)*

### Example 4 — Employer contributions (placeholder)

Facts: Employer contribution **placeholder** $150.

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 630000 or 612100 *(employer cost)* | 150 | | Department **Yes** |
| 230200 Employer Statutory Contributions Payable | | 150 | — |

**Rates/accounts labels require Syrian accountant (EXISTING-REVIEW).**

### Example 5 — Salary advance recovery

*(Issuance already on 111500 per ADR-013. Recovery inside payroll:)*

| Account | Dr | Cr |
|---------|----|----|
| 230000 Salaries Payable | 200 | |
| 111500 Employee Advances | | 200 |

Or included in combined Example 3. Requires authorized deduction (ADV-LEGAL-1).

### Example 6 — Net salary payment

| Account | Dr | Cr |
|---------|----|----|
| 230000 Salaries Payable | 2,200 | |
| 101401 Bank — USD *(or 101200 SYP)* | | 2,200 |

SYP payment: enter payment currency SYP; company USD amount per rate; residual FX → 441000/641000 (WF-ACC-016).

### Example 7 — Employee reimbursement (no prior advance)

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 514000 / 614000 *(nature)* | 80 | | Project ± Dept as applicable |
| 214000 Employee Payables — Expenses | | 80 | — |

Payment: Dr 214000 / Cr Bank.

### Example 8 — Project labor allocation (Pay-Split at posting)

Facts: Employee gross (excl. employer) $3,000; timesheet keys allocate 40% to Project Alpha / Construction dept, 60% admin.

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 512000 Direct Project Labor | 1,200 | | Project Alpha + Construction |
| 630000 Salaries & Wages — Operating | 1,800 | | Admin dept |
| 230000 Salaries Payable *(± statutory splits in same batch)* | | 3,000 | — |

**Do not** also leave an unaudited timesheet analytic as if it were additional GL expense. Analytic timesheet lines remain management estimates unless PAY-TS-1 says otherwise.

### Example 9 — End-of-period payroll accrual

Facts: Period ends before payment; run approved.

Same as Examples 1–4 in the period of earning. Payment in next period clears **230000** (Example 6).  
If run **not** yet approved at lock: either (a) block period close until payroll posted, or (b) Controller misc accrual Dr expense / Cr **211100** then reverse when payroll posts (PAY-ACCR-1) — **must not double** with later payroll move.

### Example 10 — Corrections and reversals

**Posted wrong bonus $300:**

1. Reverse original move (native reverse) or credit note–style reverse entry referencing payroll run.  
2. Post corrected payroll lines.  
3. Keep both moves linked to run + reason in chatter.

| Account | Dr | Cr |
|---------|----|----|
| 230000 Salaries Payable | 300 | |
| 612100 / 630000 | | 300 |

*(Reversal of Example 2 bonus portion.)*

Never delete posted `account.move` rows; never edit amounts in place after post.

---

## 5. Proposed data models (custom)

### 5.1 Module split

| Module | Status | Responsibility |
|--------|--------|----------------|
| **`daftar_payroll_accounting`** | **design** (this doc) | Payroll period/run/lines (**calculation layer**), approval, **GL posting service**, payment helpers, registers, confidentiality |
| **`daftar_employee_advances`** | design (ADR-013) | Advance documents; recovery lines consumed by payroll |
| Optional thin HR helpers | deferred | Only if native wage/version UX insufficient — **do not** fork `hr.employee` into a second master |

**Hard rule:** Calculation methods must not post moves; a dedicated posting method/service creates `account.move` after approval. Analytic allocation helpers must not create a second ledger.

### 5.2 Proposed models

| Model | Kind | Purpose |
|-------|------|---------|
| `daftar.payroll.period` | New | Date range, company, state (`open`/`closed`) |
| `daftar.payroll.run` | New | Batch for a period; state machine; totals; move link |
| `daftar.payroll.run.line` | New | One employee per run: earnings, deductions, employer, net, allocation |
| `daftar.payroll.structure` | New | Named set of components (Daftar management structure — **not** Enterprise salary rules) |
| `daftar.payroll.structure.line` | New | Component code, type (earn/deduct/employer), default account, sequence |
| `daftar.payroll.input` | New (optional) | Overtime hours, bonus amounts, one-off deductions |
| `daftar.payroll.allocation` | New (optional) | Per line split to project/dept analytic + GL nature |
| `daftar.payroll.payment.wizard` | Transient | Batch pay net from run |

**Inherit (thin):**

| Model | Extension |
|-------|-----------|
| `hr.employee` / `hr.version` | Optional link to default structure; **no duplicate wage field** |
| `daftar.employee.advance` | Recovery amount consumed by run line |
| `account.move` | `daftar_payroll_run_id` for traceability |

### 5.3 Key fields (run line — illustrative)

- `employee_id`, `version_id`, `currency_id`, amounts in company currency + payment currency  
- Component totals: `basic`, `allowances`, `overtime`, `bonus`, `gross`, `deduct_statutory`, `deduct_advance`, `deduct_other`, `employer_cost`, `net`  
- `analytic_distribution` / allocation lines  
- `move_id`, `payment_ids`, `state`  
- Constraints: balanced posting; net ≥ 0 unless policy allows; advance recovery ≤ open 111500; unique employee per run

### 5.4 State machine (`daftar.payroll.run`)

`draft` → `calculated` → `hr_approved` → `finance_approved` → `posted` → `paid` / `partially_paid`  
From `posted`: `cancelled` only via reverse moves.  
SoD: calculator ≠ finance approver ≠ payer (where enforceable).

---

## 6. Project & department allocation

| Source | Department | Project |
|--------|------------|---------|
| Admin salary | Departments plan analytic on **630000** | Usually none |
| Direct labor split | From employee home dept or timesheet dept | Project Plan from timesheet / project |
| Employer cost | Same as wage split or admin (PAY-ER-ALLOC-1) | Same |
| Timesheet AAL | Via project plans / native columns | Yes — **estimate only** |

**Reconciliation report (required):**

| Check | Method |
|-------|--------|
| Payroll register gross (+ employer) | = sum Dr payroll expense accounts for run moves |
| Net + deductions | = Cr 230000 + 230100 + 111500 recoveries + other |
| Timesheet analytic labor (period) | Compare to **512000** posted (and/or allocated portion); explain variance (rate ≠ wage/hours, missing timesheets, admin time) |
| Advances recovered | = decrease in 111500 tied to run |

---

## 7. Proposed user interfaces

| UI | Users | Content |
|----|-------|---------|
| Payroll Periods | HR / Payroll | List/form; open/close |
| Payroll Runs | HR, Finance | Header, lines, totals, approve, post, pay |
| Structures | HR Manager | Components & default accounts |
| Inputs wizard | HR | Import overtime/bonus CSV (optional) |
| Employee salary tab | HR Manager | Native wage on version + structure link |
| Payroll register report | HR Manager, Controller | Period earnings/deductions/net |
| GL payroll journal | Accountant | Native journal entries filtered by run |
| Labor reconciliation | Controller / PM finance | Timesheet analytic vs 512000 |
| Menus | Under Accounting → Employees / Payroll (custom) **and/or** HR | Avoid duplicating payment UI — reuse payment register |

Confidential menus/actions restricted by groups (§9).

---

## 8. Workflow index

| ID | Title | Status | Owner |
|----|-------|--------|-------|
| **WF-ACC-011** | Payroll calculation → approval → GL post → pay → reconcile | **design** | `daftar_payroll_accounting` |
| **WF-ACC-011-ACC** | Period-end payroll accrual / reverse | design | same |
| **WF-ACC-011-REV** | Payroll corrections & reversals | design | same |
| **WF-ACC-009-A/B** | Salary / expense advances | design | `daftar_employee_advances` |
| **WF-ACC-008** | Expense reimbursement | planned native | `hr_expense` |
| **WF-HR-PAY-TERM** | Termination final settlement | design | HR + payroll + advances |
| **WF-PROJ-003** | Timesheet capture | design native | `hr_timesheet` |
| **WF-PROJ-LAB** | Labor analytic vs GL reconcile | design | payroll + project costing |

Detail for WF-ACC-011 is mirrored in [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md).

---

## 9. Security & confidentiality

| Group (proposed) | Access |
|------------------|--------|
| `daftar.group_payroll_officer` | Create/calculate runs; see non-sensitive HR inputs |
| `daftar.group_payroll_hr_approver` | HR approve; read wage-derived run lines |
| `daftar.group_payroll_finance` | Finance approve; post; see GL links |
| `daftar.group_payroll_treasury` | Pay nets / remittances (no structure edit) |
| `daftar.group_payroll_manager` | Structures, full registers, confidential reports |
| Native `hr.group_hr_manager` | Wage on `hr.version` |
| Native accounting groups | Post/pay per KI-005 / ADR-007 constraints |

**Controls:**

- Record rules: employees see **own** payslip/run line summary only if portal/self-service enabled later (default **off** for pilot).  
- Hide wage/net from project managers and generic accountants without payroll finance group.  
- Audit: mail chatter + `mail.tracking` on run state; immutable link to `account.move`.  
- Export of registers restricted to payroll manager / controller.

---

## 10. Reports & reconciliations

| Report | Purpose |
|--------|---------|
| Payroll register | By employee/component/period |
| Payroll journal | Posted moves by run |
| Net pay list / bank file | Payment preparation (format TBD — PAY-BANK-1) |
| Statutory liability listing | 230100/230200 balances by period (**labels TBD**) |
| Employee balance sheet extract | 111500, 214000, 214100, 230000 by partner |
| Labor reconciliation | Timesheet analytic vs 512000 / allocated payroll |
| Variance vs prior month | Exception review |

Legal BS/P&L remain `daftar_account_reports` (KI-003).

---

## 11. Exception handling

| Exception | Handling |
|-----------|----------|
| Missing bank / partner | Block pay; allow post accrual |
| Negative net | Block unless PAY-NET-1 allows |
| Advance recovery > open 111500 | Cap / error |
| Timesheets incomplete | Post admin-only or block split (PAY-TS-2) |
| Mid-period leaver | Prorate per policy (PAY-TERM-1 — **not invented**) |
| FX on SYP net pay | WF-ACC-016 |
| Double post same run | Unique posted move; button invisible when posted |
| Statutory rate unknown | Post earnings/net only; hold employer/employee statutory until rates approved — **explicit** |

---

## 12. Test scenarios & UAT criteria

### Technical / design tests (later implementation)

1. Combined payroll move balances; analytic present on expense lines only.  
2. Advance recovery reduces 111500 and net.  
3. Pay-Split: 512000 + 630000 = gross (excl. employer); employer per policy.  
4. Reverse posted run restores liabilities/expenses; run state `cancelled`.  
5. Confidential: officer without manager group cannot read `hr.version.wage`.  
6. Timesheet creates AAL amount without GL; payroll creates GL without requiring AAL.  
7. Reimbursement path does not touch 230000.

### UAT

| ID | Criterion |
|----|-----------|
| U1 | HR can complete a monthly draft run from native wage + inputs |
| U2 | Finance can approve/post; Treasury pays net; 230000 clears |
| U3 | Controller reconciles register to GL within tolerance 0 |
| U4 | PM sees project labor analytic; Finance explains variance vs 512000 |
| U5 | Salary advance recovery appears on payslip/run and clears receivable |
| U6 | No user without payroll/HR manager rights can export salary register |

---

## 13. Implementation dependencies & blockers

| Dependency | Status |
|------------|--------|
| CoA approval (630000/230000/230100/230200 + NEW 512000/612100/111500/214xxx) | **Not finance-approved** (KI-015) |
| Install `hr` (+ versions) on `odoo_20` | **uninstalled** |
| Install `hr_expense` for reimbursements / expense advances | **uninstalled** |
| Install `hr_attendance` / `hr_holidays` / `hr_work_entry` if used as inputs | **uninstalled** |
| Install `project` + `hr_timesheet` for labor allocation keys | **uninstalled** (KI-012) |
| `daftar_employee_advances` | design; needed for automated recovery |
| Syrian statutory rates / deduction limits | **open** — legal/HR |
| Payroll product choice: full custom calc vs external import | **open** PAY-PROD-1 |
| Accountant access path (KI-005) | open |
| USD/SYP runtime (KI-010) | unverified |
| Never restore `daftar_account_base` | ADR-010 |

**Roadmap phase:** after advances (Phase 5) and preferably after analytic/project install decisions — roadmap Phase 8 refined to **design → implement when approved**.

---

## 14. Open financial, legal & policy decisions

| ID | Topic | Options | Recommendation |
|----|-------|---------|----------------|
| **ADR-016** | Adopt this payroll & employee accounting design | Accept / edit / reject | Accept as **working design**; not final approval |
| **PAY-PROD-1** | Payroll calculation product | Full custom in `daftar_payroll_accounting` / external file import + GL-only / hybrid | **Hybrid**: custom run model; allow import; no Enterprise |
| **PAY-CUR-1** | Contract wage currency | USD only / SYP only / dual | Finance+HR |
| **PAY-ALL-1** | Allowances on 612100 vs 630000 | Split / all 630000 | Split benefits to 612100 when material |
| **PAY-ER-1** | Employer cost expense account | 630000 / 612100 | Accountant |
| **PAY-ER-ALLOC-1** | Employer cost project split | Follow wage split / admin only | Admin only for pilot |
| **PAY-TS-1** | Role of `hourly_cost` | Allocation key only / management cost = GL | **Allocation key only** until rates aligned |
| **PAY-TS-2** | Missing timesheets at payroll | Block split / default admin | Default admin + exception list |
| **PAY-JE-1** | One move per run vs per employee | Batch / per employee | Batch with analytic lines per employee |
| **PAY-ACCR-1** | Unapproved payroll at period lock | Force post / misc 211100 / delay lock | Force post preferred |
| **PAY-DED-GL-1** | Other deductions account | Use 230000 net only / NEW 230300 | Prefer recoveries to 111500; statutory 230100 |
| **PAY-NET-1** | Allow negative net | No / yes with approval | **No** for pilot |
| **PAY-TERM-1** | Final settlement / leave accrual rules | Lawyer+HR+accountant | **Mandatory before go-live** — do not invent |
| **PAY-BANK-1** | Bank payment file format | Manual payments / local bank CSV | Decide with Treasury |
| **ADV-PAY-1** | Advance deduction automation | After this module / manual | Automate when both modules exist |
| **ADV-LEGAL-1** | Deduction limits & consent | Legal review | Unchanged — mandatory |
| **PC-LAB-1** | Labor GL timing | Confirmed: analytic until bridge; then Pay-Split | Align with this design |
| CoA / taxes | ADR-012 / ADR-003 | — | Still open |

**This document does not mark payroll, tax, or employment policies as approved.**

---

## 15. Items requiring local legal & professional accounting approval

Explicit checklist (non-exhaustive):

1. Syrian personal income tax / withholding on salaries (existence, base, rates, filing).  
2. Social insurance / employer–employee contribution schemes applicable to Daftar.  
3. Mandatory allowances, overtime multipliers, leave encashment, end-of-service.  
4. Maximum lawful salary-advance recovery per payroll.  
5. Written consent / payslip delivery obligations.  
6. Whether **230100/230200** names/types match statutory payees.  
7. FX treatment when contractual wage is SYP but books are USD.  
8. Deductibility of employer contributions and benefits.  
9. Data-protection / confidentiality of wage registers.  
10. Alignment of management CoA payroll lines with any future statutory chart.

---

## 16. Document history

| Date | Change |
|------|--------|
| 2026-11-26 | Initial design: Community HR verification (source vs `odoo_20` uninstalled; no `hr_payroll` / no separate `hr_contract`); employee master; salary structure; payroll cycle; settlements; project labor dual-layer rules; 10 illustrative USD journals; models for `daftar_payroll_accounting`; security; UAT; open PAY-* decisions. Documentation only; **not** finance/legal/HR-approved. |
