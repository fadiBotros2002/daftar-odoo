# Business Workflows

Cross-module business processes for the custom ERP.

Document end-to-end flows here. Module-specific detail belongs in `modules/<module_name>.md`. Analytic allocation patterns: [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md). Community baseline: [ACCOUNTING_FEATURE_MATRIX.md](../03-accounting/ACCOUNTING_FEATURE_MATRIX.md), [ACCOUNTING_CORE_AUDIT.md](../03-accounting/ACCOUNTING_CORE_AUDIT.md).

## Status

No custom workflows are implemented yet. Accounting workflows below reflect **Community capabilities** (source-verified 2026-11-23 / 2026-11-25) plus **planned** Daftar customizations. Core accounting workflow design completed **2026-11-26** (documentation only). Runtime end-to-end tests: **UNVERIFIED**.

**Preserved decisions:** ADR-005 (Community engine), ADR-008 (USD company / SYP txns), ADR-009 (flexible analytic depts/projects), ADR-010 (do not restore `daftar_account_base`).

### Document conventions

| Label | Meaning |
|-------|---------|
| **Native** | Available in Odoo 20 Community with configuration only |
| **Custom** | Requires a planned Daftar module (not implemented) |
| **ENT** | Enterprise-only — do not assume available |
| Illustrative amounts | Example journal lines for training; not live postings |

### Shared actor glossary (Accounting)

| Actor | Typical Odoo groups / role | Notes |
|-------|----------------------------|-------|
| Requestor / Employee | Employee portal or backend user | Creates expenses, requests reimbursements |
| Team Approver / Manager | Expense approver / project manager | Approves employee spends; not always a GL poster |
| Accountant | `group_account_invoice` (+ ideally `group_account_user`) | Drafts/posts invoices, bills, payments; reconciles |
| Accounting Admin | `group_account_manager` | CoA, journals, taxes, currencies, analytic plans |
| Finance Controller | Management + readonly accounting | Reviews period close, analytic pivots, exceptions |
| Cashier / Treasury | Invoice or basic accounting | Cash/bank payments and receipts (company policy) |
| PM | Project user | Maintains projects / optional responsible department |
| AP / AR Clerk | `group_account_invoice` (often **without** `group_account_user`) | Operational billing; hide misc JE when possible |
| HR Manager | `hr.group_hr_manager` | Wages; HR payroll approve |
| Internal Auditor | `group_account_readonly` (+ custom read) | No post/pay/approve |
| System Administrator | `base.group_system` | Technical only — **not** day-to-day finance |

Accountant menu visibility for full journal entries depends on `group_account_user` / `group_account_readonly` (KI-005, ADR-007). Full role–permission / SoD matrices: [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) (ADR-019).

### Illustrative CoA shorthand (design proposal — **not finance-approved**)

Full design: [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md) (ADR-012). Shorthand used in workflow examples:

| Code | Name | Typical type | Use in examples |
|------|------|--------------|-----------------|
| 121000 | Trade Receivables | Receivable | Customer invoices (preserve existing code) |
| 101401 | Bank — USD Operating | Bank | USD bank journal (rename of existing Bank) |
| 101200 | Bank — SYP Operating | Bank | SYP bank journal (NEW free code) |
| 101500 | Cash — USD Petty Cash | Cash | USD petty cash journal **CSH1** (live 2026-12-05) |
| 101510 | Cash — SYP Petty Cash | Cash | Petty cash (**not** 101300 PoS AR); journal **CSHS** |
| 101701 | Liquidity Transfer | Current asset | Internal transfer suspense |
| 211000 | Trade Payables | Payable | Vendor bills |
| 214000 | Employee Payables — Expenses | Payable | Expense reimbursement / overspend (**not** 212000 deferred revenue) |
| 212000 | Customer Prepayments / Deferred Revenue | Current liability | Customer advances (ADV-D) |
| 111500 | Employee Advances | Receivable | Salary + expense advances (ADV-A/B) |
| 112000 | Advances to Suppliers | Prepayments | Supplier advances (ADV-C) |
| 411000–413000 | Line revenues (AE / Construction / IT) | Income | Customer invoices |
| 511000–514000 | Direct project costs | Cost of revenue | Materials, labor, subcon, other |
| 612000 | Rent & Occupancy | Expense | Shared overhead (preserve rent code) |
| 441000 | FX Gain | Income | Exchange difference |
| 641000 | FX Loss | Expense | Exchange difference |
| 151100–151400 | Fixed asset gross (by class) | Fixed asset | Capitalization (WF-ACC-010) |
| 152100–152400 | Accumulated depreciation | Fixed asset (contra) | Depreciation |
| 619000 | Depreciation Expense | Depreciation | Periodic dep. |
| 451000 | Gain on Disposal of Fixed Assets | Other income | Asset sale gain |
| 619100 | Loss on Disposal / Write-off | Expense | Asset disposal/write-off |
| 619200 | Impairment Loss — Fixed Assets | Expense | Impairment |
| 611000 | Tools & Minor Equipment Expensed | Expense | Below capitalization threshold |
| 110100 | Inventory Valuation | Current asset | Stock BS (WF-INV-*) |
| 110200 | Inventory Variation | Current asset | Periodic closing |
| 110500 | Project WIP | Current asset | Optional C-REV-1 |
| 511000 | Direct Project Materials | Cost of revenue | Materials to jobs |
| 511500 | Inventory Adjustments & Scrap | Cost of revenue | Shrinkage (NEW proposed) |
| 512000–514000 | Labor / Subcon / Other direct | Cost of revenue | Project costs |
| 519000 | WIP / COR Clearing | Cost of revenue | Optional |

Codes are a **management CoA proposal** pending finance/Syrian accountant approval. Examples use USD books; SYP document amounts convert at the rate on the move date.

---

## Domain: Project Delivery (Design / Construction / IT)

| ID | Workflow | Actors | Status | Owning modules |
|----|----------|--------|--------|----------------|
| WF-PROJ-001 | Create engagement/project and analytic structure (optional responsible department) | PM, Finance | planned | `project` (+ optional seed/`daftar_analytic_accounting`; department via native plan column) |
| WF-PROJ-002 | Plan tasks/phases and assign resources | PM, Team leads | planned | `project` |
| WF-PROJ-003 | Timesheet / progress capture | Employees, PM | design (native `hr_timesheet` when installed) | `hr_timesheet`, `project` |
| WF-PROJ-004 | Project costing vs budget / margin — see detail below | PM, Finance | design (mixed) | analytic + optional `daftar_project_costing` + `daftar_budget_management` (ADR-017) |
| WF-BUD-001 | Create & activate company/dept/project budget | Owner, Controller | design (**custom**) | `daftar_budget_management` |
| WF-BUD-002 | Budget revision (original / current approved) | Owner, Controller | design (**custom**) | `daftar_budget_management` |
| WF-BUD-003 | Controlled spend (PO / bill / expense checks) | Purchase, Accounting, PM | design (**custom**) | `daftar_budget_management` + native docs |
| WF-BUD-004 | Period-end budget reconciliation & close | Controller, Accounting | design (**custom**) | `daftar_budget_management` |
| WF-BUD-005 | Over-budget exception approval | Requestor, Owner, Controller | design (**custom**) | `daftar_budget_management` |
| WF-PROJ-005 | WIP capitalize & release (optional; C-REV-1) | Controller, Accounting | design (policy-gated) | native JE ± thin `daftar_project_costing` |

## Domain: Purchasing & Inventory

Detail: [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md) (ADR-015). Runtime: stock/purchase/project **uninstalled** on `odoo_20` (source present).

| ID | Workflow | Actors | Status | Owning modules |
|----|----------|--------|--------|----------------|
| WF-PUR-001 | Project-linked purchase request → RFQ → PO — see detail below | Requestor, Purchase, PM | design (native) | `purchase`, `project_purchase` |
| WF-INV-001 | Receive materials to stock — see detail below | Warehouse, Purchase | design (native) | `stock`, `purchase_stock`, `stock_account` |
| WF-INV-002 | Issue materials to project / job — see detail below | Warehouse, Site, PM | design (native + config) | `stock`, `project_stock`, `project_stock_account` |
| WF-INV-003 | Returns, adjustments, scrap | Warehouse, Controller | design (native) | `stock`, `stock_account` |
| WF-INV-004 | Period inventory valuation close & GL reconcile | Accounting Manager | design (native) | `stock_account`, `account` |

---

## Domain: Accounting

Community engine: `account` (+ `analytic`, `hr_expense`). Custom modules: see [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md).  
Lifecycle control points for all posting flows: **WF-ACC-017**.

| ID | Workflow | Actors | Status | Owning modules |
|----|----------|--------|--------|----------------|
| WF-ACC-001 | Vendor bill (PO / project cost) — see detail below | Accounting, Purchase | planned (Community) | `account`, later purchase links |
| WF-ACC-002 | Customer invoice — see detail below | Accounting, Sales/PM | planned (Community) | `account` |
| WF-ACC-003 | Analytic distribution for multi-domain jobs (dept ± project) | Accounting, PM | planned | `analytic`, `daftar_analytic_accounting` |
| WF-ACC-004 | Register customer/vendor payment and reconcile | Accounting | design (Community) | `account` (`account.payment`, `account.payment.register`) — see treasury design |
| WF-ACC-005 | Miscellaneous journal entry | Accounting | planned (group-gated) | `account` (accountant group assignment open — KI-005) |
| WF-ACC-006 | Bank/cash statement matching | Accounting | design (partial Community; widget ENT) | `account`, optional `daftar_cash_bank` — [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) |
| WF-ACC-007 | Period financial statements (BS/P&L/TB/GL/Aged/CFS) — see detail below | Finance management | design (**custom**) | `daftar_account_reports` |
| WF-ACC-008 | Employee expense reimbursement — see detail below | Employee, Manager, Accounting | planned (Community `hr_expense`) | `hr_expense`, optional `daftar_expenses` |
| WF-ACC-009 | Employee advance issue & recovery (salary + expense) — see detail below | HR, Employee, Manager, Accounting | design (**custom**) | `daftar_employee_advances` |
| WF-ACC-010 | Asset capitalization & depreciation (A–F) — see detail below | Accounting, Controller | design (**custom**) | `daftar_asset_management` |
| WF-ACC-011 | Payroll calculation, GL posting, payment & reconcile — see detail below | HR, Payroll, Accounting, Treasury | design (**custom**) | `daftar_payroll_accounting` |
| WF-ACC-012 | Customer credit notes & receipts (paired with WF-ACC-002) | Accounting | planned (Community) | `account` |
| WF-ACC-013 | Vendor refunds & payments (paired with WF-ACC-001) | Accounting | planned (Community) | `account` |
| WF-ACC-014 | Direct project expenses (vendor + company-paid) | Accounting, PM, Employee | planned (Community) | `account`, `hr_expense`, `analytic` |
| WF-ACC-015 | Cash/bank receipts, payments & internal transfers | Accounting, Treasury | design (Community) | `account` — treasury design |
| WF-ACC-016 | USD/SYP multi-currency & exchange differences | Accounting Admin, Accountant | planned (Community config) | `account`, `base` |
| WF-ACC-017 | Draft → review → post → reconcile → report | All finance actors | planned (mixed) | `account` + planned reports |
| WF-ACC-018 | Supplier advances (prepayments) & application — see detail below | Purchase, Accounting, Treasury | design (native-first) | `account`, `purchase` |
| WF-ACC-019 | Customer advances (down payments) & application — see detail below | Sales, Accounting, Treasury | design (native-first) | `account`, `sale` |
| WF-TREAS-001 | Month-end bank reconciliation pack | Treasurer, Accountant, Controller | design (native + reports) | `account`, later `daftar_account_reports` |
| WF-TREAS-002 | Petty cash count & replenishment | Cashier, Controller | design (native) | `account` |
| WF-TREAS-003 | Liquidity transfer (incl. FX conversion) | Treasury, Accountant | design (native) | `account` — via **101701** |
| WF-DOC-INV..MIG | Supporting document attach / retain / missing-docs — see [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) | All finance/HR actors | design (native attachments; optional `daftar_document_archive`) | `ir.attachment`, `mail` |
| WF-SEC-001 | Role pack grant & access verification | System Admin, Controller | implemented (DEV) | `daftar_security_access` |
| WF-SEC-002 | Period lock / unlock & lock exceptions | Finance Controller | implemented (DEV lock UI; native engine) | `account` + `daftar_security_access` |
| WF-SEC-003 | SoD exception & detective review | Controller, Internal Auditor | design (pilot SOP published; detective reports later) | reports + domain modules |
| WF-MIG-001..010 | Opening balances & cutover migration — see detail below | Finance, Accountant, IT, Treasurer, Warehouse, HR | design (native-first) | `account`, `base_import`, domain apps as scoped |

---

### WF-MIG-001..010 — Opening balances & data migration cutover

- **Status**: design (documentation only; **not** finance-approved; **not** executed)
- **Business intent**: Load company opening trial balance and open subledgers at cutover without dual-counting AR/AP/inventory/assets or incorrectly reposting historical P&L.
- **Actors**: Finance Controller (policy/sign-off), Accountant (templates/import), IT (backup/dry-run), Treasurer (bank), Warehouse (counts), HR (payroll liabilities as scoped).
- **Preconditions**: Approved/watermarked CoA; KI-010 currency verified; MIG-* decisions for scope; freeze window; UAT dry-runs.
- **Workflow IDs**: WF-MIG-001 freeze → 002 masters → 003 AR/AP/advances → 004 inventory → 005 assets → 006 payroll/WIP → 007 opening move → 008 bank statements → 009 recon sign-off → 010 rollback.
- **Native vs custom**: Opening move / CoA & invoice & AML import / bank opening statements / stock quants = **Native**. Asset/advance/payroll registers = domain custom when in scope. **No** default `daftar_data_migration` module (MIG-TOOL-1).
- **Spec links**: [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](../04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md); ADR-020; blueprint P12; T-MIG-*; A-MIG-*

---

### WF-ACC-002 / WF-ACC-012 — Customer invoices, credit notes, and receipts

- **Status**: planned (native Community; company CoA/config pending)
- **Business intent**: Bill customers for design, construction, or IT work; reverse or reduce with credit notes; record cash/bank receipts and clear AR.
- **Actors & approvals**:
  | Step | Actor | Approval |
  |------|-------|--------|
  | Draft invoice / credit note | Accountant (or Sales with invoice rights) | Create `account.move` |
  | Commercial review (optional Daftar policy) | PM / Sales lead | Confirm amounts, project, currency |
  | Post | Accountant | `action_post` |
  | Receipt / payment | Accountant or Treasury | `account.payment.register` or inbound payment |
  | Exception / write-off | Accounting Admin | Partial reconcile write-off account |
- **Native models / capabilities**:
  - `account.move` with `move_type` = `out_invoice`, `out_refund`, optional `out_receipt`
  - Sale journal; partner receivable; product/income accounts; taxes if configured
  - `account.payment` / `account.payment.register`; `account.partial.reconcile` / `account.full.reconcile`
  - `analytic_distribution` on invoice lines → `account.analytic.line` on post
  - Invoice PDF, Invoice Analysis pivot (not statutory P&L)
- **Required GL & analytic**:
  - GL: AR (1100), Revenue (4000), optional tax payable/receivable; Bank/Cash on receipt
  - Analytic: Project Plan ± Departments on **income lines** (Pattern per [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md) §4.1). AR/liquidity lines normally have **no** analytic.
- **Illustrative journal entries** (company currency USD; invoice in USD):

  | # | Event | Debit | Credit | Analytic |
  |---|-------|-------|--------|----------|
  | 1 | Post invoice $10,000 for Project Alpha / Architecture | AR 10,000 | Revenue 10,000 | Revenue: `{PROJ_Alpha,DEPT_Arch}: 100` |
  | 2 | Receive $10,000 on Bank USD | Bank USD 10,000 | AR 10,000 | — |
  | 3 | Credit note $1,000 (defect / scope cut) | Revenue 1,000 | AR 1,000 | Same distribution as original (user copies) |
  | 4 | SYP invoice 15,000,000 SYP @ 15,000 SYP/USD → $1,000 books | AR 1,000 | Revenue 1,000 | Project ± Dept on revenue; analytic **USD** |

- **Exception cases & controls**:
  - Partial payments / multiple receipts against one invoice — native reconcile
  - Overpayment → residual on AR/credit; refund or leave open credit
  - Wrong analytic after post → reverse/credit note or misc correction (locked posted lines)
  - Draft invoices must not appear in Analytic Items until posted
  - Credit note without matching original distribution → management P&L distortion (process control)
- **Custom required**:
  - Statutory aged AR, partner ledger presentation → `daftar_account_reports`
  - Mandatory multi-step commercial approval matrix beyond Community chatter → optional later policy module
  - Auto-copy analytic from project on manual invoices without SO → thin helper / distribution model (or train users)
- **Native vs custom**: Invoice/credit/receipt/payment/reconcile = **Native**. Legal aged AR & structured P&L = **Custom**. Enterprise Accounting dashboard aged widgets = **ENT** (absent).
- **Preconditions**: CoA loaded; sale journal; partners; products/accounts; currencies (ADR-008); analytic plans if costing required.
- **Spec links**: Matrix #3–#6, #8, #10, #16; WF-ANA-003; WF-ACC-016; WF-ACC-017

---

### WF-ACC-001 / WF-ACC-013 — Vendor bills, refunds, and payments

- **Status**: planned (native Community; PO link when purchase apps adopted)
- **Business intent**: Record supplier costs (materials, subcontractors, services); handle vendor credit notes/refunds; pay and clear AP.
- **Actors & approvals**:
  | Step | Actor | Action |
  |------|-------|--------|
  | Draft bill | Accountant / Purchase | `in_invoice` |
  | 3-way / commercial check (policy) | Purchase / PM | Match PO/receipt or project cost acceptance |
  | Post | Accountant | `action_post` |
  | Payment | Accountant / Treasury | Outbound `account.payment` |
  | Vendor refund | Accountant | `in_refund` and/or inbound payment from vendor |
- **Native models / capabilities**:
  - `account.move` `in_invoice` / `in_refund` / optional `in_receipt`
  - Purchase journal; partner payable; expense/asset accounts
  - Payments + reconcile; optional `account_debit_note` for debit notes
  - Analytic on bill expense lines; distribution models by vendor/category
- **Required GL & analytic**:
  - GL: AP (2100), expense/asset (5000/…), Bank/Cash on payment, taxes if any
  - Analytic: Project ± Department on **cost lines** (WF-ANA-004). AP/bank usually without analytic.
- **Illustrative journal entries**:

  | # | Event | Debit | Credit | Analytic |
  |---|-------|-------|--------|----------|
  | 1 | Bill $2,500 materials Project Alpha / Construction | Direct Cost 2,500 | AP 2,500 | Cost: `{PROJ_Alpha,DEPT_Constr}: 100` |
  | 2 | Pay $2,500 from Bank USD | AP 2,500 | Bank USD 2,500 | — |
  | 3 | Vendor credit $200 | AP 200 | Direct Cost 200 | Reverse same analytic |
  | 4 | SYP bill 7,500,000 SYP @ 15,000 → $500 books | Direct Cost 500 | AP 500 | Project ± Dept; analytic USD |

- **Exception cases & controls**:
  - Bill without project when applicability mandatory → blocked until distribution set
  - Duplicate vendor reference → use bill reference uniqueness / process check
  - Partial payment / payment difference → write-off or leave residual
  - Refund before credit note → temporary vendor debit; clear with `in_refund` or payment matching
  - Capital vs expense misclassification → assets module later (WF-ACC-010); until then manual GL choice
- **Custom required**:
  - Aged AP / statutory payables reporting → `daftar_account_reports`
  - Strict PO 3-way match enforcement UI → depends on purchase process modules (not yet scoped)
  - Employee advances mistaken as vendor bills → separate `daftar_employee_advances` (do not abuse AP)
- **Native vs custom**: Bills/refunds/payments = **Native**. Aged AP pack = **Custom**.
- **Spec links**: Matrix #4–#6; WF-ANA-004; WF-ACC-016; WF-ACC-017

---

### WF-ACC-008 / WF-ACC-014 — Direct project expenses and reimbursements

- **Status**: planned (native `hr_expense` + vendor bills; advances = custom)
- **Business intent**: Capture project-direct costs paid by company (vendor/company card) or by employee (reimbursement), tagged to project and/or department.
- **Actors & approvals**:
  | Step | Actor | Action |
  |------|-------|--------|
  | Create expense | Employee | `hr.expense` draft |
  | Submit | Employee | Submit |
  | Approve | Team Approver / Manager | Approve or refuse |
  | Post accounting | Accountant | `_create_move` / post |
  | Reimburse (own_account) | Accountant / Treasury | Pay employee payable |
  | Company card (`company_account`) | Accountant | Expense posts against company journal; no employee payable |
  | Vendor-direct project cost | Accountant | Prefer WF-ACC-001 bill with analytic |
- **Native models / capabilities**:
  - `hr.expense` with `payment_mode`: `own_account` (employee) vs `company_account` (company card)
  - Expense products → expense accounts; `analytic.mixin` / distribution widget
  - Posted `account.move`; payment/reconcile for employee reimbursements
  - Vendor bills for supplier-invoiced project costs (preferred when vendor invoice exists)
- **Required GL & analytic**:
  - GL: Expense (5000), Employee Payable (2150) or Bank/Cash (company card), later clear payable on reimbursement
  - Analytic: Project ± Department on expense lines (mandatory after pilot if D4 accepted)
- **Illustrative journal entries**:

  | # | Event | Debit | Credit | Analytic |
  |---|-------|-------|--------|----------|
  | 1 | Employee paid $80 taxi for Project Alpha / IT (own_account) — post | Direct Cost 80 | Employee Payable 80 | `{PROJ_Alpha,DEPT_IT}: 100` |
  | 2 | Reimburse employee from Cash SYP (converted) | Employee Payable 80 | Cash/Bank 80 | — |
  | 3 | Company card $120 software for Project Beta / IT | Direct Cost 120 | Bank/Card journal 120 | `{PROJ_Beta,DEPT_IT}: 100` |
  | 4 | Vendor bill for site materials (prefer bill workflow) | see WF-ACC-001 | | Project + Construction |

- **Exception cases & controls**:
  - Expense without analytic when policy requires project → refuse or block (applicability / future validation)
  - Mixed personal + company spend on one receipt → split lines or refuse
  - Duplicate claim vs vendor bill → process control (no native hard stop across models)
  - Advances / cash floats → **not** covered by `hr_expense`; use planned WF-ACC-009
  - SYP receipt with USD books → enter expense currency + rate; analytic amount in USD
- **Custom required**:
  - Daftar approval matrix / project-mandatory rules beyond stock → optional `daftar_expenses`
  - Employee advances & recovery → `daftar_employee_advances` (**required** for that scenario)
  - Structured project expense report → later reports / dashboard
- **Native vs custom**: Reimbursable & company-card expenses = **Native**. Advances = **Custom**. Parallel expense engine = **Do not build**.
- **Spec links**: Matrix #14–#16; design §4.2; WF-ANA-004; WF-ACC-009; [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md)

---

### WF-ACC-009 — Employee advances (salary & expense)

- **Status**: design (**custom** `daftar_employee_advances`; not implemented)
- **Business intent**: Issue and recover **salary advances** (ADV-A) and **expense advances** (ADV-B) as employee receivables on **111500**, without booking income/expense at issuance and without using vendor AP.
- **Actors & approvals**:
  | Step | Actor | Action |
  |------|-------|--------|
  | Request | Employee / HR | Create advance (type, amount, currency, due/recovery plan) |
  | Approve | Manager / HR / Finance (configurable) | Approve or refuse (**≠** payer) |
  | Pay | Treasury / Accountant | Outbound payment → Dr **111500** / Cr bank/cash |
  | Claim (expense type) | Employee | Submit receipts via `hr.expense` |
  | Settle | Accountant | Apply repayment, expense settlement, or authorized payroll deduction; return unused / pay overspend (**214000**) |
  | Monitor | Controller | Outstanding / overdue report |
- **Native models / capabilities**:
  - Payments/moves/reconcile = **Native** building blocks
  - `hr.expense` = classification of **actual** spend (not the advance document)
  - **No** Community salary-advance model; **no** Community payroll/payslip
- **Required GL & analytic**:
  - GL: **111500** (advance), liquidity **101401/101200/101510**, overspend **214000**, payroll clear **230000** (when bridge exists), FX **441000/641000**
  - Analytic: optional on issuance; **Yes** on expense settlement lines (project ± dept)
- **Illustrative journal entries** (USD):

  | # | Event | Debit | Credit | Analytic |
  |---|-------|-------|--------|----------|
  | 1 | Salary advance $500 paid Bank USD | 111500 500 | 101401 500 | Optional dept |
  | 2 | Partial repayment $200 | 101401 200 | 111500 200 | — |
  | 3 | Expense advance $300 issued | 111500 300 | 101510 300 | Optional |
  | 4 | Approved expenses $250 on project | 514000 250 | 111500 250 | Project + Dept |
  | 5 | Return unused $50 | 101510 50 | 111500 50 | — |
  | 6 | Overspend $60 after $300 advance | 514000 360 | 111500 300 + 214000 60 | Project + Dept |

- **Exception cases & controls**: partial balances; overdue without claims; duplicate payment block; SoD approver≠payer; month-end 111500 reconciliation; payroll deduction legal limits (**ADV-LEGAL-1** — professional verification)
- **Custom required**: full lifecycle document, approvals/states, settlement vs expenses, outstanding/overdue reports → **`daftar_employee_advances`**. Payroll automation → later `daftar_payroll_accounting`.
- **Native vs custom**: Payment/expense engines = **Native**. Advance request/settlement UX & controls = **Custom**.
- **Spec links**: [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md); ADR-013; Matrix #14; WF-ACC-008; WF-ACC-011

---

### WF-ACC-011 — Payroll calculation, GL posting, payment & reconcile

- **Status**: design (**custom** `daftar_payroll_accounting`; not implemented). Community has **no** `hr_payroll*` / payslips (source + runtime verified 2026-11-26). Separate `hr_contract` module **absent** — wage lives on Community `hr.version`.
- **Business intent**: Run monthly payroll from employee wage/inputs (or import); approve; post balanced expense and liability moves; pay net; recover advances; allocate project vs admin labor without double-counting timesheet analytic.
- **Actors & approvals**:
  | Step | Actor | Action |
  |------|-------|--------|
  | Open period / collect inputs | HR / Payroll officer | Attendance, leave, OT, bonuses, advances, timesheets |
  | Calculate / import | Payroll officer | Build run lines (custom calc or file) — **no GL yet** |
  | HR approve | HR Manager | Soft-lock figures |
  | Finance approve | Controller (≠ calculator) | Authorize posting |
  | Post | Accountant | Native `account.move` via posting service |
  | Pay | Treasury | Clear **230000**; remit **230100/230200** when due |
  | Reconcile | Controller | Register = GL; labor analytic vs **512000** |
- **Native models / capabilities**:
  - `hr.employee` / `hr.version.wage` / bank accounts = masters (**hr currently uninstalled** on `odoo_20`)
  - `hr_timesheet` → analytic labor estimate only
  - `hr_expense` / advances module = settlements outside or feeding payroll
  - Payments/moves = **Native**
- **Required GL & analytic** (working CoA — not finance-approved):
  - Expense: **630000**, **512000**, **612100**; Liabilities: **230000**, **230100**, **230200**; Advances: **111500**; Liquidity/FX as needed
  - Analytic: department on admin salaries; project ± dept on **512000**
- **Illustrative journal entries** (USD placeholders — statutory rates **not invented**):

  | # | Event | Debit | Credit | Analytic |
  |---|-------|-------|--------|----------|
  | 1 | Admin gross accrual | 630000 | 230000 | Dept |
  | 2 | Allowances/benefits | 612100 *(or 630000)* | 230000 | Dept |
  | 3 | Statutory + advance recovery (combined shape) | earnings accounts | 230100 + 111500 + 230000 (net) | Dept / — |
  | 4 | Employer contribution (placeholder) | 630000/612100 | 230200 | Dept |
  | 5 | Net pay bank | 230000 | 101401/101200 | — |
  | 6 | Pay-Split project labor | 512000 + 630000 | 230000 | Project+Dept / Admin |

- **Exception cases & controls**: SoD; no silent edit of posted moves (reverse); block pay if missing bank; Cap advance recovery; period accrual rules (PAY-ACCR-1); confidentiality of wage/register
- **Custom required**: payroll run/structure/posting/payment helpers → **`daftar_payroll_accounting`**. Advance docs → `daftar_employee_advances`.
- **Native vs custom**: HR masters/timesheets/expenses/payments = **Native**. Payslip engine + payroll GL automation = **Custom**. No Enterprise payroll.
- **Spec links**: [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md); ADR-016; Matrix #15; WF-ACC-009; WF-PROJ-003; PC-LAB-1

---

### WF-ACC-010 — Fixed asset capitalization, depreciation & disposal

- **Status**: design (**custom** `daftar_asset_management`; not implemented). Community has **no** `account_asset` module (source-verified 2026-11-26).
- **Business intent**: Maintain a PPE register; capitalize eligible acquisitions; run straight-line depreciation; assign/transfer; improve; impair; dispose with gain/loss — all posting through native `account.move` into proposed CoA **151xxx / 152xxx / 619000 / 451000 / 619100 / 619200**.
- **Subflows**: **010-A** register/capitalize; **010-B** periodic depreciation; **010-C** assignment/transfer; **010-D** improvements; **010-E** impairment; **010-F** disposal/sale/write-off.
- **Actors & approvals**:
  | Step | Actor | Action |
  |------|-------|--------|
  | Draft asset / link bill | Accountant / Procurement | Create `daftar.asset` (future) from bill or opening |
  | Approve capitalization | Controller / Accounting Manager (≠ preparer above threshold) | Confirm capex vs **611000** opex |
  | Run depreciation | Accountant | Preview → post dep moves (FA-AUTO-1: draft-then-review for pilot) |
  | Transfer / assign | Admin / Accountant | Location, employee, analytic — usually **no GL** |
  | Approve impairment / disposal | Controller | Mandatory attachments (FA-DOC-1) |
- **Native models / capabilities**:
  - GL types `asset_fixed`, `expense_depreciation`; vendor bills / misc JE = **Native**
  - Analytic distribution on expense lines = **Native**
  - **No** asset register, schedules, cron, disposal wizards in Community
- **Required GL & analytic**:
  - Gross **1511xx**, accum **1521xx**, dep expense **619000**, disposal gain **451000**, disposal/write-off loss **619100**, impairment **619200**, below-threshold **611000**, AP/bank as counterpart
  - Analytic: optional/recommended **Department** on **619000** (FA-ANA-1); usually none on BS gross
- **Illustrative journal entries** (USD):

  | # | Event | Debit | Credit | Analytic |
  |---|-------|-------|--------|----------|
  | 1 | Capitalize equipment bill $1,200 | 151200 1,200 | 211000 1,200 | — |
  | 2 | Monthly SL depreciation $333.33 | 619000 333.33 | 152200 333.33 | Dept optional |
  | 3 | Improvement $2,000 | 151300 2,000 | 211000 2,000 | — |
  | 4 | Impairment $1,500 | 619200 1,500 | 152200 1,500 | Optional |
  | 5 | Sale: NBV $3,000 proceeds $3,500 | Bank 3,500 + Accum 7,000 | Gross 10,000 + Gain 451000 500 | — |
  | 6 | Write-off NBV $3,000 | Accum 7,000 + 619100 3,000 | Gross 10,000 | — |

- **Exception cases & controls**: capex misclassified as opex (reverse/reclass); estimate changes prospective only; no double-post same period; period locks (W-LOCK-1); SYP acquisition stores rate but books cost in USD; do **not** invent tax lives (FA-LIFE-1).
- **Custom required**: full register, categories, schedules, wizards, reports → **`daftar_asset_management`**. Legal BS notes → later `daftar_account_reports`.
- **Native vs custom**: Posting engine = **Native**. Asset lifecycle UX & automation = **Custom**. Enterprise Assets = **ENT absent**.
- **Spec links**: [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md); ADR-014; Matrix #13; CoA §4.3; C-FA-1

---

### WF-ACC-018 — Supplier advances (prepayments)

- **Status**: design (native-first; CoA **112000** not yet loaded/approved)
- **Business intent**: Pay suppliers before delivery; hold **prepaid asset** distinct from Trade Payables; apply to later bills; handle refunds/residuals.
- **Actors & approvals**: Purchase requestor → Purchase/Finance approver (threshold) → Treasury payer → Accountant applies to bill.
- **Native models / capabilities**: `account.payment` (outbound; destination **112000** preferred), vendor bills, reconcile, `purchase` bill↔PO down payment (`is_downpayment`, `bill.to.po.wizard`).
- **Required GL & analytic**: Dr **112000** / Cr bank on pay; on bill apply Cr **112000** + Cr **211000** for remainder; analytic on expense/asset lines when goods/services recognized — **not** at pure prepayment if unknown.
- **Illustrative**: Dr 112000 2,000 / Cr 101401 2,000; later Dr 511000 5,000 / Cr 112000 2,000 / Cr 211000 3,000.
- **Exceptions**: advance > final bill → refund or residual prepaid; do not income silently; SYP payments → WF-ACC-016.
- **Native vs custom**: **Native** + SOP. Custom only if a dedicated supplier-advance UI is later justified.
- **Spec links**: Advances design §5; CoA §4.2; WF-ACC-001/013

---

### WF-ACC-019 — Customer advances (down payments)

- **Status**: design (native-first; configure DP liability **212000**)
- **Business intent**: Collect customer prepayments; recognize **liability** until revenue conditions met; apply to invoices; refunds/partials/FX.
- **Actors & approvals**: Sales/PM agree → Accountant creates DP invoice (`sale.advance.payment.inv`) → Treasury receives → final invoice deducts DPs.
- **Native models / capabilities**: `sale.advance.payment.inv`; `sale.order.line.is_downpayment`; `res.company.downpayment_account_id` **must** be **212000** (avoid default-to-income).
- **Required GL & analytic**: Dr AR / Cr **212000** on DP invoice; receipt clears AR; final invoice recognizes revenue **411–413** and clears **212000**; analytic **Yes** on revenue lines.
- **Illustrative**: DP $10,000 liability; final $40,000 revenue with $10,000 DP applied → net AR $30,000.
- **Exceptions**: cancellation/refund; multi-currency FX on open items; construction recognition method still **C-REV-1**.
- **Native vs custom**: **Native**. No Enterprise deferred-revenue amortization assumed.
- **Spec links**: Advances design §6; CoA §4.4; WF-ACC-002/012/016

---

### WF-ACC-004 / WF-ACC-006 / WF-ACC-015 — Cash and bank payments, receipts, and internal transfers

- **Status**: design (native journals/payments/statements; recon widget = ENT) — detailed in [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) (ADR-022)
- **Business intent**: Move liquidity for customer receipts, vendor/employee payments, and transfers between cash/bank journals (USD ↔ SYP or bank ↔ cash); clear outstanding via bank statements.
- **Actors & approvals**:
  | Step | Actor | Action |
  |------|-------|--------|
  | Configure journals & outstanding accounts | Accounting Admin | Bank/cash journals, payment methods, `transfer_account_id` → **101701** |
  | Customer receipt / vendor payment | Accountant / Treasury | Payment linked to invoice/bill or standalone (SoD-PAY-1) |
  | Internal transfer | Accountant / Treasury | Two-leg movement via **101701** (TREAS-XFER-1); WF-TREAS-003 |
  | Statement encode & match | Accountant (`group_account_basic`) | `account.bank.statement` / lines; manual `reconcile()` |
  | Period review | Finance Controller | WF-TREAS-001: unreconciled **101402/403/404/701** |
- **Native models / capabilities**:
  - `account.journal` types `bank`, `cash`, `credit`
  - `account.payment` / `account.payment.register` (inbound → **101403**; outbound → **101404**)
  - Company `transfer_account_id` = **101701**; FX **441000/641000**; cash difference **442000/642000**
  - `account.bank.statement` / `.line`; `account.reconcile.model` (Internal Transfers, Bank Fees)
  - `account.move.line.reconcile()` API; `action_undo_reconciliation`
  - **Not native**: Enterprise recon widget; online sync; QIF/OFX import (Community `bank_statements_source` = `undefined` only)
  - Internal-transfer UX: action exists; classic `is_internal_transfer` field **absent** in this Community tree — confirm at P4 (TREAS-XFER-1)
- **Required GL & analytic** (live codes):
  - **101401** Bank USD (`BNK1`); **101200** Bank SYP (`BNKS`); **101500** Cash USD (`CSH1`); **101510** Cash SYP (`CSHS`); clearing **101402/403/404/701**
  - Fees **620000**; never treat **101404** or **101402** as operating bank; **101401** is the USD bank liquidity account
  - Analytic: usually **none** on pure liquidity; optional admin dept on fees/cash differences
- **Illustrative journal entries** (USD books; see treasury design §4 for full set):

  | # | Event | Debit | Credit | Notes |
  |---|-------|-------|--------|-------|
  | 1 | Customer receipt via outstanding | **101403** 5,000 | AR 5,000 | Then statement clears OR → **101401** |
  | 2 | Vendor payment via outstanding | AP 1,200 | **101404** 1,200 | Then statement clears OP → **101401** |
  | 3 | Internal transfer outbound | **101701** 500 | **101401** 500 | Outbound leg |
  | 4 | Receive leg Cash SYP | **101510** 500 | **101701** 500 | Clear transit; FX → WF-ACC-016 |
  | 5 | Bank fee $15 | **620000** 15 | **101401** 15 | Optional dept analytic |

- **Exception cases & controls**:
  - Transfer stuck on **101701** → second leg missing (WF-TREAS-003)
  - Duplicate payment → native warning + TREAS-DUP-1; undo recon if needed
  - Cash shortage / overage → **642000** / **442000** with count evidence (WF-TREAS-002)
  - Wrong currency journal → FX noise; correct journal + rate (TREAS-FX-1)
  - Community statement UX may be insufficient → P4 trial before `daftar_cash_bank` (TREAS-UX-1 / KI-006)
- **Custom required**:
  - Bank recon assisted UX → `daftar_cash_bank` **only if** TREAS-UX-1 fails
  - Treasury report pack → `daftar_account_reports` (outstanding, liquidity, fees/FX, in-transit)
  - Optional CSV statement import → TREAS-IMP-1 (still posts native statement lines)
- **Native vs custom**: Payments, statements, manual reconcile, FX = **Native**. Enterprise widget/sync/import = **ENT absent**. Custom cash UX = **Conditional**.
- **Spec links**: [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md); ADR-022; Matrix #5, #7, #12; KI-006; WF-TREAS-001..003; WF-ACC-016; WF-ACC-017

---

### WF-ACC-003 / WF-ANA-003 / WF-ANA-004 — Allocation of revenue and direct costs to projects and departments

- **Status**: planned (native analytic distribution; seed/validation optional custom)
- **Business intent**: Every material revenue and direct cost lands on flexible Project and/or Department analytic accounts so management can review performance without changing code when org/projects change.
- **Actors & approvals**:
  | Step | Actor | Action |
  |------|-------|--------|
  | Maintain departments / projects | Finance / PM | WF-ANA-001, WF-ANA-002 |
  | Set distribution on documents | Accountant (or defaults from SO/PO/project) | `analytic_distribution` |
  | Enforce completeness | Accounting Admin | Plan applicability optional → mandatory after pilot (D4) |
  | Review | Finance Controller / PM | Analytic Items pivot |
- **Native models / capabilities**:
  - `account.analytic.plan` / `account.analytic.account` / `account.analytic.line`
  - `analytic_distribution` on move lines, expenses; `_create_analytic_lines()` on post
  - `account.analytic.distribution.model`; `account.analytic.applicability`
  - `project.project` `account_id` + native Departments column `x_plan{id}_id`
  - SO/PO defaults via `sale_project` / `project_purchase` `_get_analytic_distribution()` when those apps used
- **Required GL & analytic**:
  - GL unchanged (revenue/expense accounts as usual)
  - Analytic keys: Project Plan column `account_id`; Departments `x_plan{N}_id`
  - Typical direct job: `{PROJ_ID,DEPT_ID}: 100`
  - Split revenue 60/40 depts, no project: `{DEPT_A: 60, DEPT_B: 40}`
- **Illustrative journal entries** (GL same as invoice/bill; analytic shown):

  | # | Event | GL | Analytic slices |
  |---|-------|----|-----------------|
  | 1 | Invoice $10,000 Project Alpha / Architecture | Dr AR / Cr Revenue 10,000 | Revenue line `{Alpha,Arch}: 100` |
  | 2 | Bill $2,500 Project Alpha / Construction | Dr Cost / Cr AP 2,500 | Cost `{Alpha,Constr}: 100` |
  | 3 | Retainer $6,000 split Arch 60 / IT 40 | Dr AR / Cr Revenue 6,000 | `{Arch}: 60`, `{IT}: 40` |
  | 4 | Cost split one project two depts | Dr Cost 1,000 / Cr AP | `{P,Arch}: 50`, `{P,IT}: 50` |

- **Exception cases & controls**:
  - Posted without analytic → missing from dept/project pivots; use credit note / reverse & repost or misc reclass
  - Project without `account_id` → cannot tag Project Plan until analytic created (manual / timesheets / future thin custom — D9)
  - `project` app not used → analytic-only “projects” under Project Plan (KI-012 / D8)
  - Department renamed/archived → archive (`active=False`); do not delete accounts with history
- **Custom required**:
  - Seed Departments plan + starter accounts → `daftar_analytic_accounting` (convenience)
  - Auto-create project analytic without timesheets → optional thin custom (D9)
  - Structured management P&L by dept/project → `daftar_account_reports` (KI-011)
  - “If project set, department required” beyond stock applicability → optional validation
- **Native vs custom**: Allocation engine = **Native**. Seed/UX/validation = **Thin custom**. Management P&L = **Custom reports**.
- **Spec links**: ANALYTIC_ACCOUNTING_DESIGN.md §3–§5; ADR-009; WF-ANA-001..004

---

### WF-ANA-005 — Shared overhead allocation across departments

- **Status**: planned (native Patterns A–C first; driver engine later / approval D5)
- **Business intent**: Spread rent, utilities, admin salaries, shared software, etc. across departments (rarely projects) without hardcoding department lists.
- **Actors & approvals**:
  | Step | Actor | Action |
  |------|-------|--------|
  | Choose allocation key for the period | Finance Controller | e.g. 40/35/25 headcount or fixed % |
  | Book original cost | Accountant | Bill or misc to Shared/Admin or split immediately |
  | Allocate (if not split at entry) | Accountant | Misc journal reclass (Pattern B) |
  | Review | Finance Controller | Analytic pivot by department; memo of key used |
- **Native patterns** (prefer in order):

  | Pattern | Mechanism | When |
  |---------|-----------|------|
  | **A. Split at entry** | Bill/misc line distribution % across department analytics | Split known at booking |
  | **B. Shared then reclass** | Post to Administration/Shared dept; month-end misc redistributes | Keys arrive later |
  | **C. Distribution model** | Prefill by vendor/category/account prefix | Repeatable defaults (e.g. ISP → IT 100%) |
  | **D. Applicability** | Mandatory department on bill/general | Forces capture; does not compute keys |

- **Required GL & analytic**:
  - GL: Overhead expense (5100) — often **same** expense account before/after analytic reclass; or clearing account if finance prefers explicit reclass accounts (open CoA choice)
  - Analytic: source Shared/Admin; targets Architecture, Construction, IT, …
  - Projects usually **omitted** on pure overhead unless a project-specific shared charge
- **Illustrative journal entries** (Pattern B — rent $3,000):

  | # | Event | Debit | Credit | Analytic |
  |---|-------|-------|--------|----------|
  | 1 | Post landlord bill | Overhead 3,000 | AP 3,000 | `{DEPT_Shared}: 100` |
  | 2 | Month-end allocate 40/35/25 Arch/Constr/IT | Overhead 3,000 | Overhead 3,000 | Cr reverse Shared 100%; Dr `{Arch}:40,{Constr}:35,{IT}:25` *(via balanced misc lines / distribution)* |

  Pattern A alternative: single bill line distributions `{Arch:40, Constr:35, IT:25}` — no second entry.

- **Exception cases & controls**:
  - Percentages ≠ 100% on mandatory plan → Odoo validation error
  - Changing keys mid-year without documentation → audit risk; store key in entry memo/attachment
  - Allocating onto projects by accident → pollutes job margin; prefer department-only for corporate overhead
  - Closed period → cannot post; use next open period with clear dating policy (open decision)
- **Custom required**:
  - Automatic headcount/revenue/m² drivers, scheduled cascading allocation → custom engine (**only if** D5 approves after 1–2 close cycles)
  - Allocation worksheet UI → custom (not in Community)
- **Native vs custom**: Patterns A–C = **Native**. Driver-based allocation wizard = **Custom / later**.
- **Spec links**: ANALYTIC_ACCOUNTING_DESIGN.md §4.3; D5; WF-ANA-006

---

### WF-ACC-016 — USD / SYP multi-currency handling and exchange differences

- **Status**: planned (native multi-currency; rate feed optional later; runtime company currency UNVERIFIED — KI-010)
- **Business intent**: Keep statutory/management books in **USD** (ADR-008) while allowing invoices, bills, expenses, and cash in **SYP** (and other currencies); recognize FX gains/losses on payment/reconcile when rates move.
- **Actors & approvals**:
  | Step | Actor | Action |
  |------|-------|--------|
  | Set company currency USD; activate SYP | Accounting Admin | `res.company.currency_id`, activate `base.SYP` |
  | Maintain FX rates | Accounting Admin | Manual `res.currency.rate` (live feed = ENT flag / future custom) |
  | Post multi-currency documents | Accountant | Document currency + rate date |
  | Pay / reconcile | Accountant | System creates exchange difference moves when USD balances diverge |
  | Review FX accounts | Finance Controller | FX gain/loss for period |
- **Native models / capabilities**:
  - `res.currency`, `res.currency.rate`; `group_multi_currency` when >1 active currency
  - Move/line `currency_id`, `amount_currency`, company `balance`
  - Company `income_currency_exchange_account_id` / `expense_currency_exchange_account_id`
  - Exchange difference moves on reconcile / payment register when rates differ
  - Analytic amounts always in **company currency (USD)**
  - Live automatic rates: Enterprise upgrade flag — **not** assumed
- **Required GL & analytic**:
  - GL: AR/AP/Bank in multicurrency; FX Gain (6100); FX Loss (6200); correctly configured bank journals per currency
  - Analytic: generally **do not** put FX gain/loss on projects unless policy says otherwise (recommend Admin/Shared or blank — **open decision W-FX-1**)
- **Illustrative journal entries**:

  | # | Event | Debit | Credit | Notes |
  |---|-------|-------|--------|-------|
  | 1 | Invoice 15,000,000 SYP @ 15,000 = $1,000 | AR 1,000 | Revenue 1,000 | `amount_currency` 15,000,000 SYP; analytic USD on revenue |
  | 2 | Later receipt when rate 15,300 SYP/USD (same 15,000,000 SYP ≈ $980.39) | Bank 980.39 | AR 980.39 | Partial story simplified |
  | 3 | FX loss on reconcile (illustrative $19.61) | FX Loss 19.61 | AR 19.61 | Exact split follows Odoo exchange move; amounts illustrative |
  | 4 | Opposite rate move | AR / Bank as generated | FX Gain | Income exchange account |

  *Note:* Real Odoo exchange difference entries follow reconcile algorithms (see Community tests); train accountants on system-generated exchange moves rather than hand-posting FX when using standard payment register.

- **Exception cases & controls**:
  - Missing FX gain/loss accounts → payment/reconcile may fail or mis-post
  - Stale rates → silent misstatement; require periodic rate update SOP
  - Mixing company-currency payment against foreign invoice incorrectly → unexpected residuals
  - Internal transfer USD bank ↔ SYP cash → transfer account + possible FX on legs
  - Changing company currency after go-live → **forbidden** without migration project
- **Custom required**:
  - Automated official FX feed → future custom or external import (not Community live rates)
  - SYP presentation of analytic/management P&L → optional later (design §7.2 low priority)
  - CoA packaging for FX accounts in Daftar chart → open with ADR-003
- **Native vs custom**: Multi-currency documents + exchange on reconcile = **Native**. Live rate service = **ENT / custom**. SYP management presentation = **Optional custom**.
- **Spec links**: ADR-008; Matrix #8; KI-010; analytic design §3.4

---

### WF-ACC-007 — Period financial statements (BS / P&L / TB / GL / Aged / CFS)

- **Status**: design (**custom** `daftar_account_reports`; ADR-018; **not** finance/legal-approved)
- **Business intent**: Produce company financial statements and aged partner reports in **USD** without Enterprise `account_reports`; support management profitability and budget vs actual as separate layered reports.
- **Actors & approvals**: Accountant runs; Controller reviews REC checklist; report map config = report manager (SoD from sole posting authority).
- **Native models / capabilities (interim)**:
  - Journal Items / Entries, Partner Ledger **list**, Invoice Analysis, Analytic Items, Cashflow Analysis (bank lines), document PDFs
  - Community `account.report` **definitions** + Generic Tax Report data — **no** Community statement runner UI
  - Soft dashboard links to Enterprise P&L/Aged → absent (do not treat as available)
- **Custom required**: Statement engine + BS/P&L/TB/GL/Journal/Partner/Aged/CFS pilot + PDF/XLSX + management layers — **`daftar_account_reports`**. Role KPI boards → later `daftar_financial_dashboard`.
- **Required data rules**:
  - Statutory totals = **posted** AML only; company currency `balance`
  - Preserve **999998** (RE) / **999999** (unaffected CYE); BS CY earnings anti double-count per reports design §5.7
  - Management: separate GL / AN / CM / FC / TS; budget \(Avail = B - A - C - R - V\)
  - CFS: **indirect pilot** with explicit maps — not account-prefix-only; generic cash-flow tags unreliable until RPT-CF-TAG-1
- **Exception cases & controls**: Draft exclusion; REC-01..09; CFS-REC-*; CoA maps unapproved → watermark management-only; tax pack blocked on RPT-TAX-1 / Syrian review
- **Native vs custom**: Operational pivots/PDFs = **Native**. Legal/management statement pack = **Custom**. Enterprise reports = **ENT absent**.
- **Spec links**: [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md); ADR-018; KI-003/KI-011/KI-021; Matrix #11; WF-ACC-017

---

### WF-ACC-017 — Draft, review, post, reconcile, and reporting

- **Status**: planned (native lifecycle for moves/payments; statutory reports = custom design ADR-018)
- **Business intent**: One control spine for all accounting workflows: nothing hits GL/analytic pivots until posted; nothing is “closed” until reconciled where applicable; period reporting uses Community pivots short-term and Daftar statements when built.
- **Actors & approvals** (generic gate model — detailed matrix open decision W-APPR-1):

  | Gate | Draft | Review | Post | Reconcile | Report |
  |------|-------|--------|------|-----------|--------|
  | Invoice / bill | Accountant | Optional PM/Purchase | Accountant | AR/AP via payment | Invoice Analysis; later Aged |
  | Payment | Treasury/Accountant | Dual control optional | Accountant | Match invoice/bill/statement | Payment receipt PDF |
  | Expense | Employee | Manager | Accountant | Pay employee if needed | Analytic / expense lists |
  | Misc / allocation | Accountant | Controller (overhead) | Accountant (`group_account_user`) | N/A or transfer clear | Analytic pivot |
  | Bank statement | Accountant | — | Statement lines → moves | Match payments/fees | Statement PDF; Cashflow Analysis |
  | Period close | — | Controller checklist | Lock dates (native) | Clear suspense/transfer | BS/P&L/TB/GL (**custom**) |

- **Native models / capabilities**:
  - Move states: draft → posted; reset to draft / cancel per ACL and period lock
  - `action_post`, payment register, `reconcile()`, bank statement flows
  - Lock dates / fiscal periods (company settings)
  - Community reports: Invoice Analysis, Analytic Items, Cashflow Analysis, PDFs
  - **Missing**: Balance Sheet, P&L, Trial Balance, General Ledger, Aged AR/AP, CFS as Enterprise pack (KI-003) — **design** ADR-018 / WF-ACC-007
- **Required GL & analytic**:
  - All workflows above; reporting reads posted `account.move.line` + `account.analytic.line`
  - Draft documents excluded from legal and analytic actuals
- **Illustrative period sequence** (amounts symbolic):

  | Day | Step | Example |
  |-----|------|---------|
  | 1–28 | Draft & post operational docs | Invoices, bills, expenses, payments |
  | 28 | Review unposted drafts | List draft moves / expenses |
  | 28 | Overhead allocation Pattern B | Misc $3,000 rent split |
  | 29 | Reconcile AR/AP/bank | Clear open items; FX moves auto |
  | 30 | Analytic review | Pivot by dept/project |
  | 30 | Statutory pack | **Blocked** until `daftar_account_reports` implemented — design ready (ADR-018); interim: export journal items / Community pivots |

- **Exception cases & controls**:
  - Posting without `group_account_user` where misc required → KI-005
  - Reconcile in closed period → blocked by lock dates
  - Reporting off draft data → invalid; enforce posted-only SOP
  - Enterprise dashboard links to Aged/P&L silently absent → do not treat as available
- **Custom required**:
  - `daftar_account_reports` for BS/P&L/TB/GL/Aged/CFS (+ management layers) — see WF-ACC-007
  - Accountant access grant via planned `daftar_security_access` role packs (ADR-019) — **not** restoring `daftar_account_base`
  - Optional approval workflow / matrix if dual control mandated beyond chatter (SEC-APPR-1 / W-APPR-1)
- **Native vs custom**: Draft/post/pay/reconcile/lock = **Native**. Legal & aged statement pack = **Custom** (designed). Enterprise report menus = **ENT**.
- **Spec links**: KI-003, KI-005, KI-006, KI-021, KI-022; WF-ACC-001..016, WF-ACC-007, WF-SEC-*; [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md); [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md); roadmap Phase 3 reports

---

### WF-SEC-001 / WF-SEC-002 / WF-SEC-003 — Security & period controls

- **Status**: WF-SEC-001/002 **implemented** (DEV on `odoo_20`, module `daftar_security_access` 20.0.1.1.0); WF-SEC-003 pilot SOP only
- **Business intent**: Consistent role grants without Settings privilege for clerks; Controller-owned period locks; detective SoD review.
- **Actors**: System Admin (packs), Finance Controller (locks/exceptions), Internal Auditor (read-only review).
- **Native**: `res.groups`, `ir.access`, company lock fields, `account.lock_exception`, audit trail menu, `review_state`.
- **Custom**: thin `daftar_security_access` (role packs, grant wizard, lock UI, approval matrix skeleton); domain module SoD for advances/payroll/budget/assets when those ship.
- **Evidence**: [F02_DEV_PACKAGE.md](../04-domains/F02_DEV_PACKAGE.md); `daftar_security_access/F02_SOD_PILOT_SOP.md`
- **Spec links**: [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md); W-APPR-1; W-LOCK-1; KI-005 mitigated in DEV; KI-022 / SEC-THRESH-1 open for GO

---

## Domain: Analytic Costing (Departments & Projects)

Design reference: [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md). Mostly **native** Community analytic; custom only where noted. Detailed posting examples for revenue, direct cost, and overhead are in WF-ACC-003 / WF-ANA-005 above.

| ID | Workflow | Actors | Status | Owning modules |
|----|----------|--------|--------|----------------|
| WF-ANA-001 | Maintain departments as analytic accounts (create/rename/archive) | Finance | implemented (DEV seed); ongoing native UI | `analytic` + `daftar_analytic_accounting` |
| WF-ANA-002 | Create project with optional responsible department | PM, Finance | implemented (DEV sample) | `project` + Departments column `x_plan2_id` |
| WF-ANA-003 | Post revenue with project/department distribution | Accounting | planned (native) | `account`, `analytic` |
| WF-ANA-004 | Post direct cost with analytics | Accounting | planned (native) | `account`, `hr_expense`, `analytic` |
| WF-ANA-005 | Allocate shared/overhead costs (split, reclass, or distribution model) | Accounting | planned (native first) | `account`, `analytic` |
| WF-ANA-006 | Review performance by department/project | Finance, management | planned | analytic pivot; later reports modules |

### WF-ANA-001 — Maintain departments (dynamic)

- **Status**: planned (native-capable; optional seed via custom data)
- **Actors**: Accounting Admin / Finance
- **Preconditions**: Analytic Accounting enabled; Departments root plan exists
- **Steps**: 1. Open Analytic Plans / Accounts. 2. Create department analytic under Departments plan. 3. Rename as needed. 4. Archive via `active=False` (do not delete if lines exist).
- **Expected results**: Org changes without module upgrade
- **Exceptions**: Delete with history → forbidden; use archive
- **Modules / models**: `account.analytic.plan`, `account.analytic.account`
- **Spec links**: ANALYTIC_ACCOUNTING_DESIGN.md §6; ADR-009

### WF-ANA-002 — Create project with optional department

- **Status**: planned (native once Departments plan exists; optional custom seed/auto-create)
- **Actors**: PM, Finance
- **Preconditions**: `project` installed (KI-012); Project Plan ICP intact
- **Steps**: 1. Create `project.project`. 2. Ensure Project Plan analytic (`account_id`) — manual, `hr_timesheet`, or future thin helper. 3. Optionally set Departments-plan field on project.
- **Expected results**: Costing dimension ready; SO/PO can default both plans when helpers installed
- **Exceptions**: Project app not used → analytic-only projects (D8)
- **Modules / models**: `project.project`, `account.analytic.account`
- **Spec links**: design §3.3; D8/D9; KI-012

### WF-ANA-003 / WF-ANA-004 / WF-ANA-005 / WF-ANA-006

See expanded accounting sections WF-ACC-003, WF-ANA-005, and design §6. WF-ANA-006 remains: Analytic Items pivot short-term; structured P&L via `daftar_account_reports` medium-term.

---

### WF-PUR-001 — Project-linked purchase → PO

- **Status**: design (**native** `purchase` + `project_purchase`; apps uninstalled on `odoo_20`)
- **Business intent**: Buy materials/services for a project with analytic defaults; distinguish warehouse replenishment vs direct project expense.
- **Actors**: Requestor → Purchase → PM (project confirm) → Approver (threshold) → Accountant (bill).
- **Native**: `purchase.order.project_id`; line `analytic_distribution` merged from project plans; bill posts analytic on expense/valuation lines.
- **GL**: Commitment = no JE; bill → **110100** (perpetual storable) or **511000/513000/514000** (direct) / Cr **211000**.
- **Spec links**: [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md) §3–4; ADR-015

### WF-INV-001 / WF-INV-002 — Receive & issue to project

- **Status**: design (**native** stock + `project_stock_account` config)
- **Receive (001)**: PO → incoming picking; move **value** in USD; JE depends on INV-VAL-1 (periodic vs perpetual).
- **Issue (002)**: Picking with `project_id`; enable picking type **`analytic_costs`** → `account.analytic.line` from move value. GL consumption Dr **511000** / Cr **110100** when perpetual + location valuation account set.
- **Double-cost rule**: Do not expense on bill **and** issue analytic for the same goods (Path 1 vs Path 2).
- **Illustrative**: Issue $2,000 → analytic −2,000 on project; optional Dr 511000 / Cr 110100.
- **Spec links**: Inventory design §3.4, §5.2–5.4; KI-012

### WF-INV-003 / WF-INV-004 — Scrap/adjust & valuation close

- **003**: Scrap/adjust via inventory loss location; perpetual → Dr **511500** (proposed) / Cr **110100**.
- **004**: Period close `action_close_stock_valuation`; reconcile stock value to **110100/110200**; lock dates (W-LOCK-1).
- **Spec links**: Inventory design §3.3, §5.5; INV-VAL-1

### WF-PROJ-004 — Project costing vs budget / margin

- **Status**: design (analytic **native**; margin/budget **custom**)
- **Cost inputs**: Materials (issue AAL or bill), labor (timesheet AAL; GL later), subcon/expenses (bills), overhead (WF-ANA-005).
- **Commitments**: Open PO (no GL). **Actuals**: posted docs + analytic lines.
- **Reports**: Analytic Items native; structured cost sheet/margin → optional `daftar_project_costing`; budget → `daftar_budget_management`.
- **Spec links**: Inventory design §4, §9; KI-013; [BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md)

### WF-BUD-001 — Create & activate budget

- **Status**: design (**custom** `daftar_budget_management`)
- **Flow**: draft → submit → approve (sets **original**) → activate (**current approved** controls; **no** `account.move`).
- **Scopes**: company annual, department, project; operating and/or capital lines.
- **Spec links**: Budget design §3; ADR-017; KI-020

### WF-BUD-002 — Budget revision

- **Status**: design (**custom**)
- **Flow**: revision pack → approve → update current; keep original; full audit trail.
- **Spec links**: Budget design §3.4, §3.7

### WF-BUD-003 — Controlled spend

- **Status**: design (**custom** hooks on native PO/bill/expense)
- **Checks**: \(Avail = B - A - C - R - V\) in USD; warn or block per config.
- **Anti double-count**: Path 1 issue vs Path 2 bill; payments never in \(A\).
- **Spec links**: Budget design §4–5

### WF-BUD-004 — Period close & reconciliation

- **Status**: design (**custom**)
- **Flow**: freeze revisions → reconcile budget \(A\) vs qualifying AAL/AML → close + variance/FAC snapshot.
- **Spec links**: Budget design §3.7, §8

### WF-BUD-005 — Over-budget exception

- **Status**: design (**custom**)
- **Flow**: block → exception request → SoD approve → document may proceed within ceiling; immutable log.
- **Spec links**: Budget design §5

### WF-PROJ-005 — WIP capitalize & release (optional)

- **Status**: design (**policy-gated** on C-REV-1); default pilot = **no WIP** (invoice-based revenue).
- **If approved**: reclass costs to **110500**; release via **519000**/COR when revenue recognized — method **not invented**.
- **Spec links**: Inventory design §5.8; CoA C-REV-1

---

## Domain: HR

| ID | Workflow | Actors | Status | Owning modules |
|----|----------|--------|--------|----------------|
| WF-HR-001 | Employee on project assignment | HR, PM | planned | `hr`, `project` |
| WF-HR-002 | Attendance / leave affecting delivery capacity | HR, Employees | planned | `hr_attendance`, `hr_holidays`, `hr_work_entry` (inputs; **uninstalled**) |
| WF-HR-003 | HR org departments (separate from analytic costing departments) | HR | planned | `hr.department` (optional future sync to analytic — design decision D2) |
| WF-HR-PAY-TERM | Termination / final settlement accounting | HR, Payroll, Accounting | design | `daftar_payroll_accounting`, `daftar_employee_advances` — see [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) |

---

## Prerequisites checklist (before runtime pilot of these workflows)

| # | Prerequisite | Status |
|---|--------------|--------|
| P1 | Company currency **USD**; **SYP** activated; FX rates SOP | Policy accepted; runtime UNVERIFIED (KI-010) |
| P2 | CoA + taxes approved and loaded | Open (ADR-003, KI-004) |
| P3 | Sale/purchase/bank/cash/general journals; payment methods; transfer + FX accounts | Config pending |
| P4 | Analytic Accounting enabled; Project Plan intact; Departments plan + starter accounts | Design ready; not configured in this task |
| P5 | Accountant access path (`group_account_user`) without forbidden global imply | Open (KI-005, ADR-007/010); **design** via `daftar_security_access` (ADR-019) |
| P6 | Decide use of Odoo `project` (+ install `project` / `project_account` on `odoo_20`) | Open (KI-012); **uninstalled** (re-verified 2026-11-26) — **required** for inventory/project costing bridges (ADR-015) |
| P7 | Install/configure `hr_expense` if reimbursements in scope for pilot | Process decision |
| P8 | Dual-control / approval matrix policy (W-APPR-1 / SEC-APPR-1) | Open — see security design |
| P15 | Security role packs / thresholds / lock UI (SEC-*, ADR-019) | Open — design proposed; not security-approved |
| P9 | Shared-cost method for first close (A vs B) and whether driver engine needed (D5) | Recommended: native A/B first |
| P10 | Do **not** restore `daftar_account_base` | Accepted (ADR-010) |
| P11 | Inventory go-live: install `stock`/`stock_account`/`purchase`/`purchase_stock` + INV-VAL-1/INV-COST-1 | Open (ADR-015); all **uninstalled** on `odoo_20` (2026-11-26) |
| P12 | C-REV-1 before any WIP automation (WF-PROJ-005) | Open |
| P13 | Install `hr` (+ attendance/leave/timesheet as needed) before payroll pilot | Open (KI-019); all **uninstalled** on `odoo_20` (2026-11-26) |
| P14 | Payroll statutory/legal policy + PAY-PROD-1 before `daftar_payroll_accounting` build | Open (ADR-016) |

---

## Decisions requiring approval (workflow design)

| ID | Topic | Options | Recommendation |
|----|-------|---------|----------------|
| W-APPR-1 | Document approval matrix | Chatter-only vs formal multi-level approve before post | Start chatter + role SOP for core AR/AP; **mandatory** state/SoD for advances/payroll/budget/disposal — see SEC-APPR-1 |
| W-FX-1 | Analytic on FX gain/loss | Blank vs Admin/Shared department | Blank or Admin/Shared — **not** project |
| W-OH-1 | Overhead reclass GL | Same expense account + analytic only vs dedicated allocation clearing accounts | Same expense + analytic for pilot (simpler) |
| W-LOCK-1 | Period lock ownership | Accountant vs Controller-only lock dates | Controller owns lock; Accountant posts within open period |
| SEC-* | Roles, thresholds, lock UI, audit legal weight | See [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) §10 + ADR-019 | Working design proposed; **not** finally approved |
| D4 | Department applicability | Optional pilot vs mandatory day 1 | Pilot optional → then mandatory (from analytic design) |
| D5 | Shared-cost engine | Native A–C vs custom drivers | Native first (from analytic design) |
| D8 | Use `project` app | Install & use vs analytic-only projects | **Must decide** before Phase 2 (KI-012) |
| D9 | Project analytic auto-create | Manual / timesheets vs thin custom | Decide with D8 |
| ADV-* | Employee/commercial advance policy, legal deduction limits, tax, DP account | See [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md) §13 + ADR-013 | Working design proposed; **not** finally approved |
| PAY-* | Payroll product, wage currency, statutory rates, Pay-Split, termination | See [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) §14 + ADR-016 | Working design proposed; **not** finally approved |

Preserved accepted ADRs are **not** reopened: ADR-005, ADR-008, ADR-009, ADR-010.

---

## Template for New Workflow Entries

```markdown
### WF-XXX-000 — Title
- **Status**: planned | in_progress | implemented
- **Actors**: …
- **Preconditions**: …
- **Steps**: 1. … 2. …
- **Expected results**: …
- **Exceptions**: …
- **Modules / models**: …
- **Native vs custom**: …
- **Spec links**: …
```
