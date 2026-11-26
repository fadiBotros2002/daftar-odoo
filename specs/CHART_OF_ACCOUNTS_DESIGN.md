# Chart of Accounts Design — ASAS Ventures

**Status**: `design` proposal — **NOT finance-approved**  
**Date**: 2026-11-26  
**Scope**: Documentation only. No database changes, no modules, no migrations, no restore of `asas_account_base`.  
**Company**: ASAS Ventures (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community `account` + `analytic`  
**Related**: [BUSINESS_WORKFLOWS.md](BUSINESS_WORKFLOWS.md), [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md), [DECISIONS.md](DECISIONS.md) (ADR-003, ADR-008, ADR-009, ADR-010, ADR-011), [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md)

---

## 1. Design principles

1. **One GL chart for the company**; **departments and projects are analytic dimensions**, not separate GL accounts (ADR-009).
2. **Reuse / reshape** the existing `generic_coa` load on `odoo_20` rather than inventing a parallel account model. Zero `account.move` records make renumber/rename/archive safe **after** finance approval.
3. **Do not treat `generic_coa` as Syrian statutory compliance** (ADR-003). This design is an **ASAS management CoA** ready for a qualified Syrian accountant to adapt for legal filing.
4. Prefer **native** Odoo `account.account` configuration (codes, types, reconcile flags, company defaults, journals). Custom modules only for packaging/localization data later — **not** via restoring `asas_account_base` (ADR-010).
5. Split revenue and direct costs by **business line / cost nature** enough for P&L clarity; use analytics for dept/project detail.
6. Keep **liquidity journals** explicit for USD bank, SYP bank, and SYP cash (multi-currency — ADR-008).
7. Arabic names are **proposed UI labels** for bilingual finance users; legal Arabic statutory captions remain for accountant confirmation.
8. Account codes must remain **unique**; proposed codes avoid colliding with kept existing codes where those codes are retained.

### Native vs custom

| Capability | Path |
|------------|------|
| Create / rename / archive accounts; set `account_type`, reconcile | **Native** config |
| Company default income/expense/receivable/payable/FX/transfer accounts | **Native** (`res.company` fields) |
| Bank/cash journals and payment method outstanding accounts | **Native** |
| Analytic mandatory rules | **Native** applicability (design ADR-009) |
| Syrian tax groups/rates/fiscal positions | **Finance-defined data**; packaging module TBD (not `asas_account_base`) |
| Fixed-asset depreciation automation | **Custom** later (`asas_asset_management`) — GL accounts still designed now |
| Employee advances workflow | **Custom** later (`asas_employee_advances`) — GL accounts designed now |
| Legal BS/P&L presentation | **Custom** later (`asas_account_reports`) |

---

## 2. Existing Chart of Accounts — inventory & classification

### 2.1 Provenance (not invented)

| Fact | Source |
|------|--------|
| `odoo_20` has **50** GL accounts | Project-confirmed decision for this task |
| **No** `account.move` records | Project-confirmed |
| Chart origin | Odoo 20 Community **Generic (Minimal) Chart of Accounts** (`generic_coa`) |
| Template accounts | `addons/account/data/template/account.account-generic_coa.csv` (**45** rows) |
| Company liquidity prefixes | `template_generic_coa.py`: bank `1014`, cash `1015`, transfer `1017` |
| Auto-created utility accounts | `chart_template._setup_utility_bank_accounts` + bank journal default account |

**Reconstruction of the 50 accounts** (template codes normalized to 6 digits via Community `code_digits=6` left-zero-pad rule, e.g. `1210` → `121000`):

| # | Group | Count |
|---|-------|-------|
| A | CSV template accounts | 45 |
| B | Auto: Bank Suspense, Outstanding Receipts, Outstanding Payments, Funds in Transit, Bank journal liquidity | 5 |
| | **Total** | **50** |

Liquidity/utility codes below follow Community generation (`prefix.ljust(digits-1,'0')+'1'` then next free): expected `101401`–`101404`, `101701`. **Confirm on a read-only export before any future migration** if the DB was manually altered. This task did **not** mutate the database.

### 2.2 Classification legend

| Label | Meaning |
|-------|---------|
| KEEP | Suitable to keep (possibly under same code after mapping decision) |
| REVIEW | Needs Syrian accountant / finance clarification |
| RENAME | Keep account; improve English/Arabic name |
| RECLASSIFY | `account_type` and/or cash-flow tag intent may be wrong for ASAS |
| ARCHIVE | Candidate to deactivate after impact analysis (safe only with zero moves + no default/journal links) |

### 2.3 Existing account mapping table

| Code (expected) | English name (as loaded) | `account_type` | Classification | Proposed ASAS fate | Notes |
|-----------------|--------------------------|----------------|----------------|--------------------|-------|
| 101000 | Current Assets | `asset_current` | ARCHIVE | Archive after go-live mapping | Generic placeholder; ASAS uses specific asset accounts |
| 101401 | Bank Suspense Account | `asset_current` | KEEP | Map → 101900 Bank Suspense | Needed for bank statement flow |
| 101402 | Outstanding Receipts | `asset_current` | KEEP | Map → 101910 | Payment clearing |
| 101403 | Outstanding Payments | `asset_current` | KEEP | Map → 101920 | Payment clearing |
| 101404 | Bank | `asset_cash` | RENAME | Split → 101100 Bank USD + 101200 Bank SYP | One generic bank insufficient for USD/SYP |
| 101701 | Funds in Transit | `asset_current` | KEEP / RENAME | Map → 101800 Liquidity Transfer | Company `transfer_account_id` |
| 110100 | Inventory Valuation | `asset_current` | REVIEW | Map → 113000 if inventory used | Construction/IT may need stock later |
| 110200 | Inventory Variation | `asset_current` | REVIEW | Map → 113100 or archive | Depends on inventory decision |
| 110400 | Cost of Production | `asset_current` | REVIEW | Map → 114100 or archive | Manufacturing-oriented |
| 110500 | Work in Progress | `asset_current` | KEEP / RENAME | Map → 114000 Project WIP | Useful for construction/contracts |
| 121000 | Accounts Receivable | `asset_receivable` | KEEP / RENAME | Map → 111000 Trade Receivables | Core AR (WF-ACC-002) |
| 121200 | Accrued Income | `asset_current` | KEEP | Map → 111200 Accrued Revenue | Cut-off |
| 122000 | Owner's Current Account | `asset_receivable` | REVIEW | Map → 111900 or archive | Related-party policy needed |
| 131000 | Tax Paid | `asset_current` | REVIEW | Map → 115000 Input Tax / recoverable | Syrian tax names TBD — **no rates invented** |
| 132000 | Tax Receivable | `asset_receivable` | REVIEW | Map → 115100 Tax Receivable | Statutory confirmation |
| 141000 | Prepaid Expenses | `asset_prepayments` | KEEP | Map → 116000 Prepaid Expenses | |
| 151000 | Fixed Assets | `asset_fixed` | RENAME / split | Expand → 151xxx asset classes + 152xxx accum. dep. | Single bucket too coarse |
| 191000 | Non-current assets | `asset_non_current` | KEEP | Map → 159000 Other Non-current Assets | |
| 201000 | Current Liabilities | `liability_current` | ARCHIVE | Archive | Placeholder |
| 201100 | Credit Card | `liability_credit_card` | REVIEW | Map → 101300 or 211500 | Keep if company cards used (WF-ACC-014) |
| 211000 | Accounts Payable | `liability_payable` | KEEP / RENAME | Map → 211000 Trade Payables | Core AP (WF-ACC-001) |
| 211100 | Accrued Expenses | `liability_current` | KEEP | Map → 211200 Accrued Expenses | |
| 212000 | Deferred Revenue | `liability_current` | KEEP / RENAME | Map → 213000 Customer Prepayments / Deferred Revenue | WF customer advances |
| 230000 | Salary Payable | `liability_current` | KEEP | Map → 221000 Salaries Payable | Payroll GL later |
| 230100 | Employee Payroll Taxes | `liability_current` | REVIEW | Map → 222000 | Syrian social/tax labels TBD |
| 230200 | Employer Payroll Taxes | `liability_current` | REVIEW | Map → 222100 | Syrian employer contributions TBD |
| 251000 | Tax Received | `liability_current` | REVIEW | Map → 231000 Output Tax / collected | Statutory |
| 252000 | Tax Payable | `liability_payable` | REVIEW | Map → 231100 Taxes Payable | Statutory |
| 291000 | Non-current Liabilities | `liability_non_current` | KEEP | Map → 291000 Long-term Liabilities | |
| 301000 | Capital | `equity` | KEEP / RENAME | Map → 301000 Share Capital | Legal capital confirmation |
| 302000 | Dividends | `equity` | KEEP | Map → 303000 Dividends | |
| 400000 | Product Sales | `income` | RENAME / split | Replace with 41xxxx line revenues | Too generic for ASAS lines |
| 441000 | Foreign Exchange Gain | `income` | KEEP | Map → 710000 FX Gain | WF-ACC-016; company default |
| 442000 | Cash Difference Gain | `income` | KEEP | Map → 711000 Cash Difference Gain | |
| 443000 | Cash Discount Gain | `income` | KEEP | Map → 712000 Early Payment Discount Gain | |
| 450000 | Other Income | `income_other` | KEEP | Map → 790000 Other Income | |
| 500000 | Cost of Goods Sold | `expense_direct_cost` | RENAME / split | Replace with 51xxxx direct costs | Materials/labor/subcon |
| 600000 | Expenses | `expense` | RENAME / split | Replace with 61xxxx opex | Too coarse |
| 611000 | Purchase of Equipments | `expense` | RECLASSIFY | Prefer capitalize to 151xxx; keep 618000 only for expensed tools | Capex vs expense policy |
| 612000 | Rent | `expense` | KEEP / RENAME | Map → 611000 Rent & Occupancy | Tag “investing” in generic is misleading for ASAS P&L |
| 620000 | Bank Fees | `expense` | KEEP | Map → 617000 Bank Charges | WF-ACC-015 |
| 630000 | Salary Expenses | `expense` | KEEP / split | Map → 612000 Salaries & Wages (+ optional 612100 benefits) | Analytic for dept |
| 641000 | Foreign Exchange Loss | `expense` | KEEP | Map → 720000 FX Loss | Company default |
| 642000 | Cash Difference Loss | `expense` | KEEP | Map → 721000 Cash Difference Loss | |
| 643000 | Cash Discount Loss | `expense` | KEEP | Map → 722000 Early Payment Discount Loss | |
| 961000 | RD Expenses | `expense` | REVIEW | Map → 616000 R&D / Innovation or archive | May not apply |
| 962000 | Sales Expenses | `expense` | KEEP / RENAME | Map → 615000 Selling & Business Development | |
| 101300 | Accounts Receivable (PoS) | `asset_receivable` | ARCHIVE | Archive | No PoS in scope |
| 999998 | Accumulated Retained Earnings | `equity_retained` | KEEP | Map → 302000 Retained Earnings | System closing |
| 999999 | Profit or Loss Appropriation | `equity_unaffected` | KEEP | Map → 309999 Current Year Earnings | Odoo year-end |

### 2.4 Classification summary

| Classification | Count (approx.) | Action before first posting |
|----------------|-----------------|-----------------------------|
| KEEP (incl. rename/map) | ~28 | Retain concept; apply ASAS code/name |
| REVIEW | ~12 | Accountant sign-off (tax, payroll, inventory, owner account, R&D) |
| RENAME / split | ~8 | Covered in proposed chart |
| RECLASSIFY | ~1–2 | Capex vs expense; rent cash-flow tag |
| ARCHIVE candidates | ~3–5 | Current Assets placeholder, Current Liabilities placeholder, PoS AR, unused production accounts |

---

## 3. Suggested account numbering convention

```text
1xxxxx  Assets
  101xxx  Cash, banks, clearing, transfers
  111xxx  Receivables, employee receivables
  112xxx  Advances to suppliers
  113xxx  Inventory
  114xxx  Project WIP / contract assets
  115xxx  Tax assets
  116xxx  Prepayments
  151xxx  Gross fixed assets
  152xxx  Accumulated depreciation (contra)
  159xxx  Other non-current assets

2xxxxx  Liabilities
  211xxx  Trade & other payables
  212xxx  Employee payables / settlements
  213xxx  Customer prepayments / deferred revenue
  221xxx  Payroll liabilities
  231xxx  Tax liabilities
  291xxx  Non-current liabilities

3xxxxx  Equity
  301xxx  Capital
  302xxx  Retained earnings
  303xxx  Dividends / distributions
  309999  Current year earnings (system)

4xxxxx  Operating revenue (by line)
  411xxx  Engineering & architecture
  412xxx  Construction contracts
  413xxx  IT & software services
  419xxx  Other operating revenue

5xxxxx  Direct costs / cost of revenue
  511xxx  Direct materials
  512xxx  Direct labor
  513xxx  Subcontractors
  514xxx  Other direct project costs
  519xxx  WIP / COGS clearing (if needed)

6xxxxx  Operating expenses (overhead & admin)
  611–619  Facilities, payroll opex, professional, selling, bank, etc.

7xxxxx  Financial & other results
  71xxxx  Gains (FX, cash diff, discounts)
  72xxxx  Losses (FX, cash diff, discounts)
  79xxxx  Other income / other expense
```

- Codes are **6 digits** to match Community `generic_coa` normalization and avoid collisions during transition.
- **Do not** encode department or project in the GL code.
- Leave gaps (e.g. `101110`, `101120`) for additional bank accounts without renumbering.

---

## 4. Proposed Chart of Accounts (full)

**Legend — Existing vs proposed**

| Status | Meaning |
|--------|---------|
| EXISTING-MAP | Concept exists on `generic_coa`; remap code/name |
| NEW | Required for ASAS; not in current chart |
| SYSTEM | Required by Odoo closing / defaults |

**Analytic**: `Yes` = normally require Project and/or Department distribution on posting (see applicability D4). `No` = usually blank. `Optional` = case-by-case.

### 4.1 Cash & bank

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 101100 | Bank — USD Operating | بنك — دولار تشغيلي | `asset_cash` | Main USD bank journal | NEW (split from Bank) | WF-ACC-015, 004 | No | Actual bank name/IBAN at config |
| 101200 | Bank — SYP Operating | بنك — ليرة سورية تشغيلي | `asset_cash` | SYP bank journal | NEW | WF-ACC-015, 016 | No | |
| 101300 | Cash — SYP Petty Cash | صندوق نقدي — ل.س | `asset_cash` | Petty cash | NEW | WF-ACC-015 | No | Custodian policy |
| 101800 | Liquidity Transfer | تحويلات سيولة قيد التنفيذ | `asset_current` | Internal transfers (`transfer_account_id`) | EXISTING-MAP (101701) | WF-ACC-015 | No | Reconcile = True |
| 101900 | Bank Suspense | حساب وسيط بنكي | `asset_current` | Statement suspense | EXISTING-MAP (101401) | WF-ACC-006 | No | |
| 101910 | Outstanding Receipts | مقبوضات معلّقة | `asset_current` | Inbound payment clearing | EXISTING-MAP (101402) | WF-ACC-004 | No | Reconcile = True |
| 101920 | Outstanding Payments | مدفوعات معلّقة | `asset_current` | Outbound payment clearing | EXISTING-MAP (101403) | WF-ACC-004 | No | Reconcile = True |

### 4.2 Receivables, advances, prepayments (assets)

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 111000 | Trade Receivables | ذمم العملاء | `asset_receivable` | Customer AR | EXISTING-MAP (121000) | WF-ACC-002 | No | Partner receivable default |
| 111200 | Accrued Revenue | إيرادات مستحقة | `asset_current` | Revenue earned not invoiced | EXISTING-MAP (121200) | WF-ACC-017 | Optional | Cut-off policy |
| 111500 | Employee Advances | سلف الموظفين | `asset_receivable` | Cash advances to employees | NEW | WF-ACC-009 | Optional | Custom module later; GL ready |
| 111600 | Employee Receivables — Other | ذمم موظفين أخرى | `asset_receivable` | Other employee dues | NEW | WF-ACC-008 | No | |
| 111900 | Related Party Receivables | ذمم أطراف ذات علاقة | `asset_receivable` | Owners/affiliates | EXISTING-MAP (122000) REVIEW | — | No | Policy approval |
| 112000 | Advances to Suppliers | دفعات مقدمة للموردين | `asset_prepayments` | Vendor prepayments | NEW | WF-ACC-001/013 | Optional | |
| 113000 | Inventory | المخزون | `asset_current` | Stock valuation | EXISTING-MAP (110100) REVIEW | WF-INV-* | Optional | Only if inventory app used |
| 113100 | Inventory Variation | تغيّر المخزون | `asset_current` | Contra/variation | EXISTING-MAP (110200) REVIEW | | No | |
| 114000 | Project Work in Progress | أعمال تحت التنفيذ — مشاريع | `asset_current` | Contract/project WIP | EXISTING-MAP (110500) | WF-PROJ-004 | Yes (project) | Recognition method TBD |
| 114100 | Production / WIP Overhead Clearing | تكاليف إنتاج وسيطة | `asset_current` | Optional manufacturing clearing | EXISTING-MAP (110400) REVIEW | | Optional | Archive if unused |
| 115000 | Recoverable Input Tax | ضريبة قابلة للاسترداد | `asset_current` | Input/recoverable tax | EXISTING-MAP (131000) REVIEW | Tax setup | No | **Syrian accountant** |
| 115100 | Tax Receivable | ضرائب مستحقة على الغير | `asset_receivable` | Tax receivable | EXISTING-MAP (132000) REVIEW | | No | **Syrian accountant** |
| 116000 | Prepaid Expenses | مصاريف مدفوعة مقدماً | `asset_prepayments` | Rent/insurance prepaid | EXISTING-MAP (141000) | WF-ANA-005 | Optional | |

### 4.3 Fixed assets

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 151100 | Furniture & Fixtures | أثاث وتجهيزات | `asset_fixed` | Office furniture | NEW (split 151000) | WF-ACC-010 | Optional | Useful lives TBD |
| 151200 | Office Equipment & Computers | أجهزة مكتبية وحواسيب | `asset_fixed` | IT hardware | NEW | WF-ACC-010 | Optional | |
| 151300 | Vehicles | وسائل نقل | `asset_fixed` | Company vehicles | NEW | WF-ACC-010 | Optional | |
| 151400 | Tools & Site Equipment | معدات وأدوات موقع | `asset_fixed` | Construction tools | NEW | WF-ACC-010 | Optional | |
| 151900 | Other Fixed Assets | أصول ثابتة أخرى | `asset_fixed` | Catch-all | EXISTING-MAP residual | | Optional | |
| 152100 | Accum. Dep. — Furniture | مجمع اهتلاك — أثاث | `asset_fixed` | Contra | NEW | WF-ACC-010 | No | Negative asset presentation |
| 152200 | Accum. Dep. — Equipment | مجمع اهتلاك — أجهزة | `asset_fixed` | Contra | NEW | WF-ACC-010 | No | |
| 152300 | Accum. Dep. — Vehicles | مجمع اهتلاك — مركبات | `asset_fixed` | Contra | NEW | WF-ACC-010 | No | |
| 152400 | Accum. Dep. — Tools & Site | مجمع اهتلاك — معدات موقع | `asset_fixed` | Contra | NEW | WF-ACC-010 | No | |
| 159000 | Other Non-current Assets | أصول غير متداولة أخرى | `asset_non_current` | Deposits, long-term | EXISTING-MAP (191000) | | No | |

*Depreciation posting automation = custom `asas_asset_management`; accounts are native.*

### 4.4 Payables, payroll, taxes, equity

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 211000 | Trade Payables | ذمم الموردين | `liability_payable` | Vendor AP | EXISTING-MAP (211000) | WF-ACC-001 | No | Partner payable default |
| 211200 | Accrued Expenses | مصاريف مستحقة | `liability_current` | Accruals | EXISTING-MAP (211100) | WF-ACC-017 | Optional | |
| 211500 | Credit Cards Payable | بطاقات ائتمان مستحقة | `liability_credit_card` | Company cards | EXISTING-MAP (201100) REVIEW | WF-ACC-014 | No | |
| 212000 | Employee Payables — Expenses | مستحقات موظفين — نفقات | `liability_payable` | Expense reimbursements | NEW | WF-ACC-008 | No | |
| 212100 | Employee Payables — Settlements | مستحقات موظفين — تسويات | `liability_payable` | Final settlements | NEW | WF-ACC-009 | No | |
| 213000 | Customer Prepayments / Deferred Revenue | دفعات مقدمة من العملاء / إيراد مؤجل | `liability_current` | Advances & deferrals | EXISTING-MAP (212000) | WF-ACC-002 | Optional | Recognition policy |
| 221000 | Salaries Payable | رواتب مستحقة الدفع | `liability_current` | Net pay | EXISTING-MAP (230000) | WF-ACC-011 | No | |
| 222000 | Employee Statutory Deductions Payable | اقتطاعات موظفين مستحقة | `liability_current` | Employee-side statutory | EXISTING-MAP (230100) REVIEW | WF-ACC-011 | No | **Syrian labels/rates TBD** |
| 222100 | Employer Statutory Contributions Payable | مساهمات صاحب العمل مستحقة | `liability_current` | Employer-side statutory | EXISTING-MAP (230200) REVIEW | WF-ACC-011 | No | **Syrian accountant** |
| 231000 | Output / Collected Tax | ضريبة محصّلة | `liability_current` | Tax on sales | EXISTING-MAP (251000) REVIEW | Invoicing | No | **Do not invent rates** |
| 231100 | Taxes Payable | ضرائب مستحقة الدفع | `liability_payable` | Tax authority payable | EXISTING-MAP (252000) REVIEW | | No | |
| 291000 | Long-term Liabilities | التزامات طويلة الأجل | `liability_non_current` | Loans etc. | EXISTING-MAP (291000) | | No | |
| 301000 | Share Capital | رأس المال | `equity` | Capital | EXISTING-MAP (301000) | | No | Legal capital amount |
| 302000 | Retained Earnings | أرباح محتجزة | `equity_retained` | Prior years | EXISTING-MAP (999998) | Closing | No | |
| 303000 | Dividends | توزيعات أرباح | `equity` | Distributions | EXISTING-MAP (302000) | | No | |
| 309999 | Current Year Earnings | نتيجة السنة الجارية | `equity_unaffected` | Odoo P&L close | EXISTING-MAP (999999) SYSTEM | | No | Do not post manually |

### 4.5 Revenue

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 411000 | Engineering & Architecture Revenue | إيرادات الهندسة والعمارة | `income` | Design/AE fees | NEW (split 400000) | WF-ACC-002, ANA-003 | **Yes** | Line definition approval |
| 412000 | Construction Contract Revenue | إيرادات عقود المقاولات | `income` | Construction billing | NEW | WF-ACC-002 | **Yes** | % of completion vs invoice — **open** |
| 413000 | IT & Software Services Revenue | إيرادات خدمات تكنولوجيا المعلومات | `income` | IT/software | NEW | WF-ACC-002 | **Yes** | |
| 419000 | Other Operating Revenue | إيرادات تشغيلية أخرى | `income` | Misc operating | NEW | | Optional | |
| 790000 | Other Income | إيرادات أخرى | `income_other` | Non-operating | EXISTING-MAP (450000) | | No | |

### 4.6 Direct project costs

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 511000 | Direct Project Materials | مواد مباشرة للمشاريع | `expense_direct_cost` | Materials to jobs | NEW (split 500000) | WF-ACC-001, 014 | **Yes** | |
| 512000 | Direct Project Labor | أجور مباشرة للمشاريع | `expense_direct_cost` | Labor charged to jobs | NEW | WF-ACC-011/014 | **Yes** | Allocation basis TBD |
| 513000 | Subcontractor Costs | تكاليف مقاولين من الباطن | `expense_direct_cost` | Subcontracts | NEW | WF-ACC-001 | **Yes** | |
| 514000 | Other Direct Project Costs | تكاليف مباشرة أخرى | `expense_direct_cost` | Travel, permits, etc. on jobs | NEW | WF-ACC-008, 014 | **Yes** | |
| 519000 | WIP / Cost of Revenue Clearing | وسيط تكاليف / تكلفة الإيراد | `expense_direct_cost` | Optional recognition clearing | NEW / REVIEW | Construction | Yes | Only if % completion used |

### 4.7 Operating expenses (shared / admin)

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 611000 | Rent & Occupancy | إيجارات وإشغال | `expense` | Rent, utilities occupancy | EXISTING-MAP (612000) | WF-ANA-005 | **Yes** (dept) | Overhead Pattern A/B |
| 611100 | Utilities | خدمات (كهرباء/ماء/اتصالات) | `expense` | Utilities/comms | NEW | WF-ANA-005 | **Yes** (dept) | |
| 612000 | Salaries & Wages — Operating | رواتب وأجور — تشغيلية | `expense` | Admin/ops payroll expense | EXISTING-MAP (630000) | WF-ACC-011 | **Yes** (dept) | vs 512000 direct labor |
| 612100 | Employee Benefits | مزايا موظفين | `expense` | Benefits/allowances | NEW | | **Yes** (dept) | |
| 613000 | Professional Fees | أتعاب مهنية | `expense` | Legal, audit, consulting | NEW | | Optional | |
| 614000 | Office & Administrative | مصاريف مكتبية وإدارية | `expense` | Office supplies, admin | NEW (from 600000) | | **Yes** (dept) | |
| 615000 | Selling & Business Development | مصاريف بيع وتطوير أعمال | `expense` | Sales costs | EXISTING-MAP (962000) | | Optional | |
| 616000 | Research & Innovation | بحث وابتكار | `expense` | R&D | EXISTING-MAP (961000) REVIEW | | Optional | Archive if unused |
| 617000 | Bank Charges | عمولات مصرفية | `expense` | Bank fees | EXISTING-MAP (620000) | WF-ACC-015 | Optional | W-FX-1 style: rarely project |
| 618000 | Tools & Minor Equipment Expensed | أدوات ومعدات صغيرة مصروفة | `expense` | Below capitalization threshold | EXISTING-MAP (611000) RECLASSIFY | | Optional | Threshold TBD |
| 619000 | Depreciation Expense | مصروف الاهتلاك | `expense_depreciation` | Periodic depreciation | NEW | WF-ACC-010 | Optional | |
| 619500 | Shared Overhead Clearing | وسيط تكاليف مشتركة | `expense` | Optional Pattern B clearing | NEW / W-OH-1 | WF-ANA-005 | **Yes** | Prefer same expense + analytic if W-OH-1 accepts simpler path |

### 4.8 Foreign exchange & cash differences

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 710000 | Foreign Exchange Gain | أرباح فروقات صرف | `income` | FX gain | EXISTING-MAP (441000) | WF-ACC-016 | No (or Admin) | Company `income_currency_exchange_account_id` |
| 711000 | Cash Difference Gain | أرباح فروقات صندوق | `income` | Cash count gain | EXISTING-MAP (442000) | WF-ACC-015 | No | |
| 712000 | Early Payment Discount Gain | أرباح خصم تعجيل دفع | `income` | Payment discount gain | EXISTING-MAP (443000) | WF-ACC-004 | No | |
| 720000 | Foreign Exchange Loss | خسائر فروقات صرف | `expense` | FX loss | EXISTING-MAP (641000) | WF-ACC-016 | No (or Admin) | Company `expense_currency_exchange_account_id` |
| 721000 | Cash Difference Loss | خسائر فروقات صندوق | `expense` | Cash count loss | EXISTING-MAP (642000) | | No | |
| 722000 | Early Payment Discount Loss | خسائر خصم تعجيل دفع | `expense` | Payment discount loss | EXISTING-MAP (643000) | | No | |

### 4.9 Account count (proposed)

| Section | Approx. accounts |
|---------|------------------|
| Liquidity & clearing | 7 |
| Receivables / advances / inventory / WIP / tax / prepaid | 14 |
| Fixed assets + accum. dep. | 11 |
| Liabilities + equity | 16 |
| Revenue | 5 |
| Direct costs | 5 |
| Opex | 11 |
| FX & differences | 6 |
| **Proposed operating set** | **~75** |

Plus any ARCHIVE retained inactive during transition. Final count depends on REVIEW outcomes (inventory, tax split, R&D, owner account).

---

## 5. Required default-account configuration (native)

After finance approval, configure on `res.company` / journals (**native**; no custom code):

| Company / journal field | Proposed account |
|-------------------------|------------------|
| `receivable_account_id` | 111000 Trade Receivables |
| `payable_account_id` | 211000 Trade Payables |
| `income_account_id` | 419000 Other Operating Revenue *(or force users to pick 411–413 on products)* |
| `expense_account_id` | 614000 Office & Administrative |
| `income_currency_exchange_account_id` | 710000 |
| `expense_currency_exchange_account_id` | 720000 |
| `transfer_account_id` | 101800 |
| `default_cash_difference_income_account_id` | 711000 |
| `default_cash_difference_expense_account_id` | 721000 |
| Early payment discount gain/loss | 712000 / 722000 |
| Deferred expense (prepayments) | 116000 |
| Bank journal USD `default_account_id` | 101100 |
| Bank journal SYP `default_account_id` | 101200 |
| Cash journal SYP `default_account_id` | 101300 |
| Suspense / outstanding on bank journals | 101900 / 101910 / 101920 |
| Product income accounts | 411000 / 412000 / 413000 by product category |
| Expense products (`hr_expense`) | 514000 or 614000 by policy |

Fiscal country on company is currently generic/`base.us` from `generic_coa` — **must be reviewed** for Syria (open decision C-TAX-1). Do not load Lebanese/Jordanian charts as “Syrian” without approval (ADR-003).

---

## 6. Multi-currency considerations (ADR-008)

| Topic | Design |
|-------|--------|
| Company currency | USD — all balances and analytic amounts in USD |
| Transaction currencies | SYP (and others) on invoices, bills, expenses, payments |
| Bank accounts | Separate `asset_cash` accounts + journals per currency (101100 / 101200) |
| FX differences | Post to 710000 / 720000 via standard reconcile/payment (WF-ACC-016) |
| Rates | Manual `res.currency.rate` until a feed is approved |
| Analytic | Never duplicate FX into per-project GL accounts; analytic optional only on Admin |

---

## 7. Analytic accounting considerations (ADR-009)

| GL nature | Analytic expectation |
|-----------|----------------------|
| Revenue 411–413 | Project ± Department **Yes** |
| Direct costs 511–514 | Project ± Department **Yes** |
| Overhead 611–616 | Department **Yes**; project usually No |
| Bank, AR, AP, taxes, FX, capital | **No** |
| WIP 114000 | Project **Yes** |
| Employee advances 111500 | Optional employee/dept; not a substitute for project costing |

**Forbidden pattern:** creating GL accounts named “Architecture”, “Construction”, “IT”, or per-project codes — that belongs on the Departments / Project analytic plans.

---

## 8. Examples of account usage

### 8.1 Customer invoice — Architecture project (USD)

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 111000 Trade Receivables | 10,000 | | — |
| 411000 Engineering & Architecture Revenue | | 10,000 | Project + Architecture dept |

### 8.2 Vendor bill — construction materials (SYP → USD books)

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 511000 Direct Project Materials | 500 | | Project + Construction |
| 211000 Trade Payables | | 500 | — |

### 8.3 Employee reimbursement

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 514000 Other Direct Project Costs | 80 | | Project + IT |
| 212000 Employee Payables — Expenses | | 80 | — |
| Then pay: Dr 212000 / Cr 101300 Cash SYP | | | |

### 8.4 Shared rent allocation (Pattern A)

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 611000 Rent & Occupancy | 3,000 | | Arch 40% / Constr 35% / IT 25% |
| 211000 Trade Payables | | 3,000 | — |

### 8.5 FX loss on SYP receivable collection (illustrative)

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 101200 Bank SYP | 980 | | — |
| 720000 FX Loss | 20 | | — |
| 111000 Trade Receivables | | 1,000 | — |

*(Exact exchange move shape follows Odoo reconcile; amounts illustrative.)*

---

## 9. Migration & deployment considerations

**This section is planning only — do not execute in this task.**

| Step | Action | Risk |
|------|--------|------|
| 0 | Finance approves this design (ADR-012 / open decisions) | Without approval, do not change DB |
| 1 | Read-only export of current 50 accounts + company defaults + journals | Confirm liquidity codes |
| 2 | Because **zero moves**, preferred path: rename/recode/archive in place **or** rebuild chart on a disposable DB and replace | Recode in place is feasible only with no moves and careful default remaps |
| 3 | Create NEW accounts; map EXISTING; set `active=False` on ARCHIVE | Never delete accounts referenced by journals/defaults |
| 4 | Repoint company defaults, journals, products, taxes | Broken defaults block posting |
| 5 | Activate USD/SYP rates; create SYP bank/cash journals | KI-010 |
| 6 | Configure analytic plans/applicability | ADR-009 |
| 7 | Package approved CoA as data in a **new** localization/data module later (name TBD) | **Do not restore** `asas_account_base` |

**Safe because:** no `account.move` on `odoo_20`.  
**Unsafe if:** any moves, payments, or statements are created before migration — freeze posting until CoA cutover.

---

## 10. Tax, statutory, depreciation & payroll assumptions — require Syrian accountant

| ID | Topic | What is designed | What is **not** claimed |
|----|-------|------------------|-------------------------|
| C-TAX-1 | Tax regime | Placeholder accounts 115000/115100/231000/231100 | No VAT/rate/law invented |
| C-TAX-2 | Fiscal country / positions | Must replace US generic assumption | No neighbor `l10n_*` adopted blindly |
| C-PAY-1 | Payroll statutory accounts | 222000 / 222100 exist as liabilities | Contribution bases/rates undefined |
| C-FA-1 | Depreciation | Asset + accum. dep. + 619000 | Methods/lives/residual undefined |
| C-REV-1 | Construction revenue recognition | 412000 + optional 114000/519000 | IFRS/local % completion vs invoice TBD |
| C-INV-1 | Inventory | 113xxx optional | Whether ASAS needs stock valuation TBD |
| C-LEGAL-1 | Statutory CoA vs management CoA | This doc = **management/internal** proposal | Legal chart mapping for Syrian filings TBD |
| C-AR-1 | Arabic statutory captions | Proposed Arabic UI names | Official Arabic account titles for filings TBD |

---

## 11. Open decisions requiring finance approval

| ID | Decision | Options | Recommendation |
|----|----------|---------|----------------|
| **ADR-012** | Adopt this CoA design as working baseline | Accept / accept with edits / reject | Accept as **management** baseline pending Syrian accountant review |
| C-NUM-1 | Renumber to ASAS 1xxxxx scheme vs keep generic codes | Renumber (zero moves) / keep codes add-only | **Renumber** now while empty |
| C-TAX-1..2 | Tax accounts & fiscal country | Accountant-defined | Mandatory before go-live |
| C-REV-1 | Construction recognition | Invoice-based only vs WIP/% completion | Invoice-based for pilot; WIP accounts reserved |
| C-INV-1 | Inventory accounts active? | Keep / archive | Archive until inventory process starts |
| C-FA-1 | Asset categories & lives | As proposed / simplify to fewer classes | Keep four classes |
| C-EMP-1 | Employee advance GL now | Create 111500 now / wait for module | **Create now** (workflow-ready) |
| C-OH-1 | Shared overhead clearing 619500 | Use / skip (W-OH-1) | Skip for pilot; analytic split on 611000 |
| C-OWN-1 | Owner's current account | Keep 111900 / archive | Review with management |
| C-POS-1 | PoS receivable | Archive | **Archive** |
| C-PACK-1 | Future data module name for CoA | New module vs manual config | Manual/config first; package later — never `asas_account_base` |

**Not finance-approved:** this entire document remains a design proposal until explicitly accepted.

---

## 12. Alignment checklist

| Requirement | Covered |
|-------------|---------|
| Cash & bank | 101100–101920 |
| AR / AP | 111000 / 211000 |
| Employee advances & settlements | 111500 / 212000–212100 |
| Supplier advances & customer prepayments | 112000 / 213000 |
| Inventory, WIP, project assets | 113xxx / 114xxx |
| Fixed assets & accum. dep. | 151xxx / 152xxx / 619000 |
| Taxes & statutory liabilities | 115xxx / 231xxx / 222xxx (REVIEW) |
| Payroll liabilities | 221000–222100 |
| Capital & RE | 301000–309999 |
| AE / Construction / IT revenue | 411000–413000 |
| Direct materials, labor, subcontractors | 511000–513000 |
| Admin & operating expenses | 611000–618000 |
| FX gains & losses | 710000 / 720000 |
| No per-dept/project GL | Enforced in principles §1 / §7 |
| Workflows link | Columns + §8 |
| `asas_account_base` | Not used / not restored |

---

## 13. Document history

| Date | Change |
|------|--------|
| 2026-11-26 | Initial CoA design from `generic_coa` reconstruction (50 accounts), ASAS proposed chart, mapping, open finance decisions. Documentation only; not finance-approved. |
