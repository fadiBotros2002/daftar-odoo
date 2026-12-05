# Financial Reports & Management Dashboards Design — Daftar

**Status**: `design` proposal — **NOT finance/legal-approved**  
**Date**: 2026-11-26  
**Scope**: Documentation only. No modules, no database changes, no restore of `daftar_account_base`.  
**Company**: Daftar (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community `account` + `analytic` (+ purchase / stock / project / HR / budget / assets designs when approved)  
**Related**: [ACCOUNTING_CORE_AUDIT.md](../03-accounting/ACCOUNTING_CORE_AUDIT.md), [ACCOUNTING_FEATURE_MATRIX.md](../03-accounting/ACCOUNTING_FEATURE_MATRIX.md), [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md), [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md), [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](INVENTORY_AND_PROJECT_COSTING_DESIGN.md), [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), [BUDGET_MANAGEMENT_DESIGN.md](BUDGET_MANAGEMENT_DESIGN.md), [ASSET_MANAGEMENT_DESIGN.md](ASSET_MANAGEMENT_DESIGN.md), [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](../03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md), [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md), [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md), [DECISIONS.md](../02-decisions/DECISIONS.md) (ADR-005/008/009/010/011/012/015/017/018/021)

### Principles (preserved)

1. Prefer **native** Community data (`account.move`, `account.move.line`, `account.account`, analytic lines, bank statement lines, PO lines) as sources of truth. Do **not** recreate the general ledger or duplicate accounting balances.
2. Do **not** assume Enterprise `account_reports` — **absent** from this Odoo 20 Community tree (source-verified 2026-11-26).
3. Working CoA is **Preserve + Add** (ADR-012) — **not finance-approved**. Report line maps target proposed account codes/types when approved.
4. Never restore `daftar_account_base` (ADR-010). No Enterprise Accounting subscription dependency.
5. Distinguish **posted GL results**, **analytic estimates**, **commitments**, and **forecast** values. Do not mix them into one accounting total without explicit reconciliation rules.
6. Distinguish **management reporting** from **Syrian statutory / tax reporting** — do not invent legal formats or tax rates (ADR-003).
7. Cash-flow classification must **not** be inferred solely from GL account prefixes or unverified generic CoA tags.

---

## 1. Business requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| BR-RPT-01 | Company Balance Sheet in USD as of date | Must |
| BR-RPT-02 | Profit & Loss for period (and YTD) in USD | Must |
| BR-RPT-03 | Trial Balance with opening / period / closing | Must |
| BR-RPT-04 | General Ledger by account with drill-down to moves | Must |
| BR-RPT-05 | Journal report / journal items by journal | Must |
| BR-RPT-06 | Partner Ledger (AR/AP) with residual | Must |
| BR-RPT-07 | Aged Receivables and Aged Payables | Must |
| BR-RPT-08 | Cash Flow Statement (method TBD — RPT-CF-1) | Must |
| BR-RPT-09 | Bank & cash position / movement reports | Must |
| BR-RPT-10 | Tax report presentation subject to Syrian legal review | Should |
| BR-RPT-11 | Comparative periods (prior year / prior period) | Must |
| BR-RPT-12 | PDF and XLSX export | Must |
| BR-RPT-13 | Management: project / department profitability | Must |
| BR-RPT-14 | Management: budget vs actual vs commitments | Must |
| BR-RPT-15 | Management: WIP, advances, assets, inventory, FX | Should |
| BR-RPT-16 | Role-specific dashboards with KPI → source drill-down | Should |
| BR-RPT-17 | Statement totals reconcile to posted AML / TB | Must |
| BR-RPT-18 | Posted-only for statutory/financial statement totals | Must |

**Out of scope for pilot reports module:** Enterprise OWL Accounting report runner clone; full statutory Syrian filing pack without legal review; multi-company consolidation; cash-flow forecasting engine; restoring `daftar_account_base`.

---

## 2. Odoo 20 Community reporting capability analysis (source-verified)

**Verification date**: 2026-11-26  
**Tree**: `addons/` under this workspace.  
**Install note**: Distinguish **SOURCE PRESENT** from **currently installed** on `odoo_20`.

### 2.1 Enterprise vs Community

| Check | Result | Evidence |
|-------|--------|----------|
| Module `account_reports` | **Absent** (Enterprise) | No addon directory in this tree |
| Journal dashboard P&L / Aged links | Soft refs only | `account_journal_dashboard.py` uses `raise_if_not_found=False` on `account_reports.*` XML IDs |
| Interactive BS / P&L / TB / GL / Aged UI | **Missing** | Confirmed by audit + matrix #11 (KI-003) |

### 2.2 What Community *does* provide

| Capability | SOURCE | UI / action | Notes |
|------------|--------|-------------|-------|
| `account.report` / `.line` / `.expression` / `.column` models | Yes | Definition store | Engines: `domain`, `tax_tags`, `aggregation`, `account_codes`, `external`, `custom`, `text`, `reference` — **`addons/account/models/account_report.py`** |
| Report **handler / OWL runner / line computation service** | **No** in Community | — | No `AccountReportHandler` / `_compute_expression` runner in Community `account`; evaluation UI is Enterprise |
| Generic Tax Report **data** | Yes | Data only | `addons/account/data/account_reports_data.xml` — interactive runner still ENT/custom |
| Invoice Analysis | Yes | Pivot/graph | `account.invoice.report` |
| Cashflow Analysis | Yes | Pivot/graph on **bank statement lines** | `action_account_cashflow_analysis` — **not** a statutory Cash Flow Statement |
| Analytic Items / Analytic Report | Yes | Pivot | Requires `group_analytic_accounting` |
| Partner Ledger (operational) | Yes | Journal items grouped by partner | `action_account_moves_ledger_partner` — list/pivot, not formal statement with aging columns |
| Journal Items / Entries | Yes | List/pivot | `action_account_moves_all`, journal-specific actions |
| Invoice / payment / bank statement PDFs | Yes | QWeb | `views/account_report.xml` |
| Audit Trail | Yes | Messages | `action_account_audit_trail_report` |
| Inventory valuation report helper | Yes (when stock_account) | Partial | `account/report/account_stock_valuation_report*` — stock apps **uninstalled** on `odoo_20` (KI-012) |
| Cash-flow **account tags** (direct + indirect) | Yes | Config | `account_tag_operating` / `_investing` / `_financing` + adjustment/wcap tags in `account/data/account_data.xml` |
| Opening / unaffected earnings helpers | Yes | Company API | `get_unaffected_earnings_account()`; type `equity_unaffected` (999999 on Daftar CoA) |

### 2.3 Native vs custom summary

| Report / capability | Path |
|---------------------|------|
| Invoice / payment / statement PDFs; Invoice Analysis; Analytic pivot; Journal Items; Partner Ledger list | **Native** (use as interim / drill-down) |
| Cashflow Analysis (bank lines) | **Native** treasury analytics — **not** CFS |
| Balance Sheet, P&L, TB, GL statement, Aged AR/AP, formal Partner Ledger, Journal Report pack, Cash Flow Statement | **Custom** `daftar_account_reports` |
| Tax report interactive closing | **Custom** (or limited native data + custom runner) — subject to Syrian legal review |
| Management profitability / budget vs actual boards | **Custom** reports (+ later `daftar_financial_dashboard`) reading native + designed modules |
| Enterprise `account_reports` | **Do not depend** |

**Conclusion:** Community gives a strong **data engine** and limited **operational/management pivots**, plus an incomplete `account.report` **definition** layer used mainly for tax tags. It does **not** ship legal financial statements. Feature matrix row #11 remains CUSTOM for the statement pack.

### 2.4 Capability classification (requested)

| Class | Items |
|-------|-------|
| **Native Community reports (usable)** | Invoice Analysis; Cashflow Analysis; Analytic Items; Journal Items / Entries; Partner Ledger list; document PDFs; Audit Trail |
| **Present in source but not a complete product** | `account.report*` models + Generic Tax Report data; cash-flow tags; stock valuation report files (need stock installed) |
| **Enterprise-only** | `account_reports` pack (BS/P&L/TB/GL/Aged interactive UI, report menus referenced from dashboard) |
| **Missing → custom** | Statutory/management statement pack, aged statements, CFS, structured dept/project P&L, role dashboards, PDF/XLSX statement exports with reconciliation tests |

---

## 3. Statutory and financial reports design

All financial statement totals use **posted** `account.move.line` only (`parent_state = 'posted'`), company currency **USD** (`balance` / `debit` / `credit`), unless a report explicitly shows transaction currency columns.

### 3.1 Common filters & behaviors

| Control | Spec |
|---------|------|
| Company | Current company (multi-company later — RPT-MC-1) |
| Date / period | As-of date (BS, Aged, TB closing); date from–to (P&L, GL, Journal, Partner movements) |
| Journals | Optional include/exclude |
| Posted only | Default **on** for legal/financial; draft optional only on diagnostic views |
| Analytic | Optional filter on management variants; **not** required for company legal BS/P&L |
| Currency | Company USD primary; optional show `amount_currency` / currency for multi-currency lines |
| Comparative | Prior period and/or prior year columns (RPT-COMP-1 layout) |
| Grouping | By account, account group/type, partner, journal, analytic (report-specific) |
| Drill-down | Report line → AML list → `account.move` form |
| Opening / closing | TB & GL: opening = cumulative before period start; period activity; closing = opening + period |
| Export | PDF (print layout) + XLSX (tabular) |
| Access | See §8.4 |

### 3.2 Balance Sheet (BS)

| Item | Spec |
|------|------|
| Purpose | Assets, liabilities, equity as of date |
| Structure | Hierarchy by `account_type` bands → account lines (map from approved CoA) |
| Amounts | Closing balances in USD; assets normal debit; liabilities/equity normal credit (presentation sign RPT-SIGN-1) |
| Current-year profit | See §5.7 (`999998` / `999999`) |
| Comparative | Prior year-end and/or prior month-end |
| Drill-down | Line → AMLs with date ≤ as-of |
| Acceptance | Assets = Liabilities + Equity; ties to TB closing for BS accounts + CY earnings treatment |

### 3.3 Profit & Loss (P&L)

| Item | Spec |
|------|------|
| Purpose | Income and expenses for period (and YTD variant) |
| Structure | Revenue → COGS/direct costs → gross profit → opex → operating result → other income/expense / FX → net profit |
| Accounts | Income / expense / `expense_direct_cost` / `expense_depreciation` types (and approved CoA codes) |
| Signs | Income shown positive credit-nature; expenses positive debit-nature in presentation (RPT-SIGN-1) |
| Comparative | Prior period / prior year same length |
| Analytic variants | Dept / project / dept×project — management (§4); legal company P&L ignores missing analytic |
| Acceptance | Net profit = sum of period P&L AML balances; equals BS current-year earnings contribution |

### 3.4 Trial Balance (TB)

| Item | Spec |
|------|------|
| Columns | Account code/name; Opening D/C; Period D/C; Closing D/C (or Opening / Debit / Credit / Closing balance) |
| Scope | All accounts with non-zero opening or activity (option: show zero) |
| Includes | `999998`, `999999`, suspense, FX, inventory, tax |
| Acceptance | Σ Opening balanced; Σ Period D = Σ Period C; Σ Closing balanced |

### 3.5 General Ledger (GL)

| Item | Spec |
|------|------|
| Content | Per account: opening, chronologic AMLs (date, journal, move, partner, label, debit, credit, balance), closing |
| Filters | Accounts, journals, partners, date range |
| Drill-down | Row → move |
| Acceptance | Per-account closing = TB closing; sum of line balances = account closing |

### 3.6 Journal Report

| Item | Spec |
|------|------|
| Content | Moves/lines by journal and date; optional sequence |
| Use | Period audit / binder |
| Native interim | Journal Entries + Journal Items actions |
| Custom | Printable period pack with totals per journal |

### 3.7 Partner Ledger

| Item | Spec |
|------|------|
| Content | Per partner: opening, movements, payments, residual on receivable/payable (and optionally 112000/212000/111500) |
| Native interim | `action_account_moves_ledger_partner` |
| Custom | Formal statement + PDF/XLSX + residual aging link |
| Acceptance | Partner residuals reconcile to Aged and to AR/AP control accounts |

### 3.8 Aged Receivables / Aged Payables

| Item | Spec |
|------|------|
| Buckets | Default 0–30 / 31–60 / 61–90 / 90+ (RPT-AGE-1) based on invoice due date or maturity |
| Basis | Unreconciled residual on posted receivable/payable lines |
| Currency | USD residual; optional currency residual column |
| Acceptance | Total aged = Partner Ledger open residual for same partners/accounts/as-of |

### 3.9 Cash Flow Statement (CFS)

See §6 (full design). Summary: **custom**; not Cashflow Analysis; classification policy required (RPT-CF-1).

### 3.10 Bank and cash reports

Full treasury report pack: [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) §8 (ADR-022). Every report must tie to posted GL.

| Report | Source | Notes |
|--------|--------|-------|
| Cash/bank position by journal & currency | AML on `asset_cash` / journal defaults (**101401**, **101200**, **101510**) | Ties to BS cash |
| Bank reconciliation statement | Statement `balance_end_real` + uncleared OR/OP/suspense | Month-end WF-TREAS-001 |
| Outstanding receipts/payments | Unreconciled AML **101403** / **101404** | Not the bank account |
| Statement activity | `account.bank.statement(.line)` + related moves | Native Cashflow Analysis for trends |
| Unreconciled statement lines / suspense | Lines still on **101402** | Controls (KI-006 UX) |
| Transfer in transit | Balance **101701** | Period close checklist |
| Cash count difference | **442000** / **642000** | WF-TREAS-002 |
| Bank fee & FX | **620000**, **441000**, **641000** | P&L extracts |
| Treasury liquidity summary | Cash/bank GL + **101701** | Dashboard KPI candidate |

### 3.11 Tax reports

| Item | Spec |
|------|------|
| Native | Generic Tax Report **definitions** + tax tags on repartition — **not** a Syrian statutory filing pack |
| Custom | Management tax transaction ledger, period summary, payable/receivable recon (REC-TAX-*) via `daftar_account_reports` extracts or AML pivots; interactive Enterprise tax closing **absent** |
| Policy | Full regime design: [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](../03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md) (ADR-021). **Syrian legal review required** (ADR-003). Do not invent VAT returns. Do not claim Generic Tax Report satisfies Syrian law. Status: RPT-TAX-1 open; GATE-TAX-LEGAL-1 before production claims |
| Until approved | Management tax extract from tax tags / tax lines only as draft / watermarked |

---

## 4. Management reports design

Layer legend used on every management report header:

| Layer | Code | Source | May enter legal BS/P&L? |
|-------|------|--------|-------------------------|
| Posted GL | GL | Posted AML (`balance`) | Yes |
| Analytic actual | AN | `account.analytic.line` linked to posted AML (or policy-approved stock issue analytic) | Only if also in GL |
| Commitment | CM | Open PO \(C\) / RNB \(R\) / reservations \(V\) per [BUDGET_MANAGEMENT_DESIGN.md](BUDGET_MANAGEMENT_DESIGN.md) | **No** |
| Forecast | FC | FAC / ETC / pipeline | **No** |
| Timesheet estimate | TS | Hours × cost on timesheet AAL | **No** as second GL expense (ADR-016 / BUD-ACT-TS-1) |

### 4.1 Project profitability

| Column | Layer | Rule |
|--------|-------|------|
| Revenue | GL/AN | Posted income AML with project analytic |
| Direct costs | GL/AN | Posted expense/COR with project; Path 1 issue vs Path 2 bill per ADR-015 — **one** path only |
| Labor (GL) | GL | Payroll Pay-Split **512000** / posted labor — not timesheet money twice |
| Labor (analytic hrs) | TS | Optional separate column — labeled estimate |
| Gross / contribution margin | computed | Revenue − direct costs (GL/AN only) |
| Commitments | CM | \(C+R+V\) for project — separate section |
| WIP / billings | GL + policy | Per C-REV-1 (**unresolved** — do not assume % completion) |

### 4.2 Department profitability / costs

Same pattern on Departments plan analytic. Shared overhead only after WF-ANA-005 allocation posted (or shown as unallocated pool — never silent).

### 4.3 Budget vs actual vs commitments

Reuse budget design formula:

\[
Avail = B - A - C - R - V
\]

| Symbol | Report column | Layer |
|--------|---------------|-------|
| \(B\) | Approved budget | Budget module (not GL) |
| \(A\) | Actual | AN/GL per BUD §4 — **not** payments |
| \(C\) | Open commitments | CM (ordered not received) |
| \(R\) | Received not billed | CM |
| \(V\) | Reservations | CM (optional) |
| \(Avail\) | Available | computed |

See §9 for anti double-count QA.

### 4.4 Revenue by business activity

Group posted income by analytic (project type / department) and/or product category / income accounts (Architecture / Construction / IT) once CoA income splits approved. Until CoA approval, use analytic + product as management proxy — label as **management**.

### 4.5 Project WIP and outstanding commitments

| Metric | Source | Status |
|--------|--------|--------|
| Outstanding \(C\), \(R\) | POL | Requires purchase installed |
| Inventory on hand for project | Stock quant / valuation | Requires stock; INV-* open |
| Construction WIP GL | Policy C-REV-1 | **Unresolved** — report placeholder only |
| Unbilled receivables (mgmt) | Optional | Not statutory AR |

### 4.6 Employee advances and liabilities

| Balance | Account (proposed CoA) | Module |
|---------|------------------------|--------|
| Employee advances | **111500** | `daftar_employee_advances` |
| Employee overspend / payable | **214000** / **214100** | advances / payroll |
| Net wages / deductions payable | **230000** / **230100** / **230200** | payroll design |

Report = partner/employee residual on those accounts; reconcile to TB.

### 4.7 Fixed asset register / depreciation

Consume `daftar_asset_management` register: cost, accum dep, NBV, period depreciation. Reconcile NBV to GL **151xxx − 152xxx**; period dep to **619000** (and impairment/disposal accounts when approved). Legal BS notes later via statement engine.

### 4.8 Inventory valuation and reconciliation

| Report | Source |
|--------|--------|
| Inventory value by location/category | Native stock valuation (when installed) |
| GL inventory accounts | **110100** / **110200** / **110500** (proposed) |
| Reconciliation | Stock value ↔ AML closing; variances investigated |

Depends on INV-VAL-1 / INV-COST-1 (**unresolved**). Odoo 20 has **no** `stock.valuation.layer`.

### 4.9 Multi-currency balances and FX results

| Report | Content |
|--------|---------|
| Open items in currency | AR/AP/`amount_currency` vs USD residual |
| FX realized / unrealized | AML on FX gain/loss accounts (CoA) |
| Cash by currency | Bank/cash journals |

Company total remains USD. Do not revalue historical AML with today’s rate for statutory P&L.

---

## 5. Financial statement engine

### 5.1 Recommended approach

Build **`daftar_account_reports`** with:

1. **Daftar report definitions** (lines, hierarchy, account mappings, formulas).  
2. A **computation service** that aggregates posted AML (and, for management reports, AAL / POL / budget APIs).  
3. **UI wizards / client actions** for filters, on-screen results, drill-down, PDF/XLSX.  
4. **Reconciliation harness** comparing report outputs to TB/AML.

**Do not** depend on Enterprise `account_reports`.

**Optional reuse of Community `account.report`:** definitions/tax tags may be reused or mirrored. Do **not** assume Community ships a runnable statement UI — it does not. Prefer Daftar-owned definition models for BS/P&L clarity and upgrade isolation (RPT-ENGINE-1).

### 5.2 Report definitions and line hierarchy

Proposed models (design):

| Model | Role |
|-------|------|
| `daftar.financial.report` | Report header (BS, P&L, TB, …); default filters; company |
| `daftar.financial.report.line` | Hierarchical lines (`parent_id`, sequence, code, name) |
| `daftar.financial.report.line.map` | Account domain / account_type / code prefixes / explicit account_ids |
| `daftar.financial.report.run` (optional transient or stored) | Snapshot of parameters + computed lines for audit/export |

Line types: `account_sum`, `aggregation` (children/formula), `current_year_earnings`, `blank`/`title`.

### 5.3 Account mappings and account types

Primary mapping keys (prefer stable over prefixes):

1. `account.account_type` bands (asset_*, liability_*, equity_*, income*, expense*).  
2. Explicit account lists for exceptions (suspense, dividends **302000**, RE **999998**, CYE **999999**).  
3. Optional code prefixes **only after** CoA approval — never sole cash-flow classifier.

Until CoA is finance-approved, ship **draft** maps labeled unapproved; do not mark statutory-ready.

### 5.4 Period and date filters

| Report | Date logic |
|--------|------------|
| BS / Aged / cash position | `date <= as_of` |
| P&L | `date_from <= date <= date_to` |
| TB / GL | Opening `< date_from`; period in range; closing ≤ `date_to` |
| YTD P&L | Fiscal year start → `date_to` |

Fiscal year from company/fiscal calendar. Opening entry date respected (`account_opening_date`).

### 5.5 Company currency and comparative periods

- All statement columns in **USD** (`aml.balance`).  
- Comparative: copy computation with shifted dates; show variance absolute/% optional.  
- SYP columns only as informational on transactional sub-reports.

### 5.6 Debit/credit and income/expense signs

| Context | Rule |
|---------|------|
| TB / GL | Natural debit/credit columns |
| BS | Display positive in normal section; contra-assets (accum dep) as deduction |
| P&L | Present income and expenses as positive figures in their sections; net = income − expenses |
| Engine storage | Keep signed `balance` (debit positive) internally; apply presentation in view/export |

### 5.7 Retained earnings and current-year profit — accounts `999998` / `999999`

| Code | Name (working CoA) | `account_type` | Fate |
|------|--------------------|----------------|------|
| **999998** | Accumulated Retained Earnings | `equity_retained` | **KEEP / PRESERVE** — prior years’ earnings. Do **not** move to **302000** (Dividends occupies 302000) |
| **999999** | Current Year Earnings / P&L Appropriation | `equity_unaffected` | **KEEP / PRESERVE** — Odoo unaffected earnings. **Do not post manually** |

**Balance Sheet equity presentation (required):**

1. **Dividends / other equity** — explicit accounts (e.g. 301000 Capital, 302000 Dividends).  
2. **Retained earnings (prior)** — balance of **999998** as of date (and other RE accounts if added later).  
3. **Current-year profit/(loss)** — computed as:
   - **If** year-end close has transferred P&L into unaffected/RE per company procedure: use **999999** balance (and/or closed portion in 999998) consistently with TB;  
   - **Else (normal mid-year)**: compute from posted income & expense account balances from fiscal year start through as-of date (**do not** double-count by also adding full P&L on top of a non-zero 999999 that already reflects the same result).

**Engine rule (anti double-count):**

```text
CY_Earnings_BS = P&L_accounts_YTD_balance_signed
If 999999 has balance reflecting the same closed YTD result:
    present 999999 (or RE after close) OR computed P&L — never both for the same profit
Unclosed year (typical): BS shows computed CY earnings; 999999 often zero or system-only
```

**Trial Balance:** Always list **999998** and **999999** when non-zero or when “show zero system accounts” is on.

**P&L:** Does not include 999998/999999 as income/expense lines.

**Closing workflow:** Year-end close policy remains finance-owned (RPT-CLOSE-1). Engine must support both pre-close and post-close BS without breaking Assets = L+E.

**CoA note:** Optional migration 999999 → 309999 only if C-NUM-1; until then preserve codes (CHART_OF_ACCOUNTS_DESIGN §2.3 / §5).

### 5.8 Opening balances

- Prefer cumulative AML before period (includes opening move).  
- Do not invent parallel balance tables.  
- Opening move must be posted to affect reports.

### 5.9 Journal entry drill-down

Every monetary cell that is an `account_sum` must open an `ir.actions.act_window` on `account.move.line` with the exact domain used for the cell (dates, accounts, journals, partners, analytic). From AML → `move_id`.

### 5.10 Export PDF / XLSX

| Format | Content |
|--------|---------|
| PDF | Company header, report title, filters, hierarchy, comparatives, generation timestamp, user |
| XLSX | One sheet parameters; one sheet lines with codes/amounts; optional AML dump sheet for audit runs |

### 5.11 Reconciliation against native AML

Mandatory checks (automated tests + Controller UAT):

| ID | Check |
|----|-------|
| REC-01 | TB period debits = period credits |
| REC-02 | TB closing balanced |
| REC-03 | BS Assets = Liabilities + Equity (with CY earnings rule) |
| REC-04 | P&L net = sum of P&L-type AML in period |
| REC-05 | BS CY earnings ↔ P&L YTD (pre-close case) |
| REC-06 | Control account TB ↔ sum of Partner Ledger residuals (AR/AP) |
| REC-07 | Aged totals ↔ Partner open residuals |
| REC-08 | Report line drill-down domain sum = displayed amount |
| REC-09 | Draft moves excluded from statutory totals |

---

## 6. Cash Flow Statement design

### 6.1 Direct vs indirect

| Method | Pros | Cons for Daftar |
|--------|------|----------------|
| **Indirect** | Ties to net profit + BS changes; common management presentation | Needs correct WC and non-cash classification |
| **Direct** | Clear receipts/payments | Needs reliable cash tagging of every cash move; generic CoA tags are **wrong** for several expenses (e.g. rent tagged investing in `generic_coa`) |

**Recommendation (proposed, not approved — RPT-CF-1):**

1. Pilot **indirect** Cash Flow Statement for management.  
2. Keep native **Cashflow Analysis** for bank-line trends.  
3. Direct method only after cash-flow tag remediation + finance approval.  
4. Never classify CFS lines solely by account code prefix.

### 6.2 Source of truth

| Element | Source |
|---------|--------|
| Net profit starting point (indirect) | P&L engine (posted AML) |
| Non-cash adjustments | Depreciation (**619000** / asset moves), impairments, unrealized FX — via **explicit maps** + optional account tags after cleanup |
| Working capital changes | Δ AR, Δ AP, Δ inventory, Δ advances, Δ deferred revenue from BS period movement |
| Investing / financing | Capex (asset additions), loans, dividends (**302000**), capital — explicit account/journal maps |
| Net change in cash | Must equal Δ cash & bank BS accounts for the period |

### 6.3 Why tags alone are insufficient today

Community ships operating/investing/financing tags and indirect adjustment tags, but `generic_coa` assigns **investing** to rent, sales expenses, RD, cash difference, etc. ([CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md) RECLASSIFY notes). Until finance retags accounts (RPT-CF-TAG-1), CFS must use **Daftar classification maps**, not raw tag sums.

### 6.4 Missing metadata / custom requirements

| Need | Approach |
|------|----------|
| Capex vs opex on misc/bills | Asset module / account map (151xxx vs expense) |
| Loan principal vs interest | Separate accounts/journals (policy) |
| Internal transfers | Exclude from operating; net inside cash |
| SYP cash movements | Convert at posted rate (AML balance already USD) |
| Statutory CFS format | Syrian adviser (RPT-CF-LEGAL-1) |

### 6.5 Reconciliation

| Check | Rule |
|-------|------|
| CFS-REC-01 | Ending cash (CFS) = BS cash as-of `date_to` |
| CFS-REC-02 | Beginning cash = BS cash as-of day before `date_from` |
| CFS-REC-03 | Net CFS change = Ending − Beginning |
| CFS-REC-04 | Indirect: Net profit ties to P&L |

---

## 7. Management dashboards

### 7.1 Module split

| Module | Role | Timing |
|--------|------|--------|
| `daftar_account_reports` | Statement engine + statutory/management **reports** + exports | Roadmap Phase 3 |
| `daftar_financial_dashboard` | Role **KPI boards**, tiles, lightweight graphs | Phase 9 — after reports + data exist |

Dashboards must call the same aggregation services / domains as reports (or shared query helpers). No second balance store.

### 7.2 Role views

#### Company management

| KPI | Source layer | Drill-down |
|-----|--------------|------------|
| Revenue MTD/YTD | GL P&L | P&L / Invoice Analysis |
| Net profit MTD/YTD | GL P&L | P&L |
| Cash position | GL cash | Bank/cash report |
| AR / AP outstanding | GL residuals | Aged |
| Project margin (top N) | AN/GL | Project profitability |
| Budget available (company) | Budget \(Avail\) | Budget vs actual |

#### Finance Controller

| KPI | Source |
|-----|--------|
| Unposted moves count | `account.move` draft |
| Suspense / transfer balances | GL |
| FX result MTD | GL |
| BS equation status / last REC run | Report harness |
| Budget exceptions open | Budget module |
| Bank unreconciled lines | Statements (KI-006) |

#### Accountant

| KPI | Source |
|-----|--------|
| Draft invoices/bills | Moves |
| Payments to reconcile | Payments / residuals |
| Tax lines pending review | Tax AML (when configured) |
| Period close checklist links | WF-ACC-017 |

#### Project Manager

| KPI | Source |
|-----|--------|
| Project actual cost / revenue | AN/GL |
| Commitments \(C+R\) | POL |
| Available budget | Budget |
| Timesheet hours (label estimate) | TS |
| Record rule | Own projects only |

#### Department Manager

| KPI | Source |
|-----|--------|
| Dept costs / revenue | AN/GL |
| Dept budget \(Avail\) | Budget |
| Record rule | Own department analytic |

### 7.3 Filters, permissions, refresh

| Topic | Spec |
|-------|------|
| Filters | Company, date range, department, project, currency display |
| Permissions | Groups in §8.4; record rules for PM/Dept |
| Refresh | On open + manual refresh; no cached ledger balances. Optional stored KPI snapshot only if timestamped and non-authoritative (RPT-DASH-CACHE-1) |
| Financial KPI rule | Every money KPI traces to AML/AAL/POL/budget record domains |

---

## 8. Proposed custom architecture

### 8.1 Modules

| Module | Status after this design | Depends (proposed) |
|--------|--------------------------|--------------------|
| `daftar_account_reports` | **design** | `account`, `analytic`; soft: `purchase`, `project`, `stock_account`, budget/asset/payroll/advances when present |
| `daftar_financial_dashboard` | planned (unchanged timing) | `daftar_account_reports` (+ analytic) |

Never depend on / restore `daftar_account_base`.

### 8.2 Data flow

```text
account.move.line (posted) ──► statement engine ──► BS / P&L / TB / GL / Aged / Partner
account.analytic.line      ──► management P&L / budget actuals (AN)
purchase.order.line        ──► commitments C / R
daftar.budget* (design)      ──► B / V / Avail
daftar.asset* (design)       ──► FA register reports
daftar.employee.advance      ──► advance residuals
        │
        ▼
PDF / XLSX / Dashboard KPIs (read-only consumers)
```

### 8.3 UI

- Accounting → Reporting → Daftar Statements (BS, P&L, TB, GL, Journal, Partner, Aged, CFS).  
- Management → Project/Dept profitability; Budget vs actual (or open budget module actions).  
- Wizards for date/comparative/export.  
- Reuse native list views for drill-down targets.

### 8.4 Permissions

| Group (proposed) | Access |
|------------------|--------|
| `group_daftar_report_user` | Run company financial reports; export |
| `group_daftar_report_manager` | Configure report definitions/maps |
| `group_daftar_report_management` | Management profitability reports |
| Dashboard roles | Align with Controllers / Accountants / PM / Dept managers |

Respect `group_account_readonly` / invoice groups where overlapping. SoD: report config ≠ sole posting authority ( Controllers configure; accountants run).

### 8.5 Reconciliation safeguards

- Posted-only default.  
- Automated REC-* tests in module `tests/`.  
- Controller period-close checklist includes REC-03/04/05 and CFS-REC-*.  
- Management reports watermark layers (GL/AN/CM/FC/TS).

### 8.6 Performance

- Aggregate in SQL/ORM `read_group` / `_read_group` on AML; avoid loading all lines into Python for TB/BS.  
- Limit GL print ranges; “load more” for large accounts.  
- Index reliance: standard `account_move_line` date/account/partner indexes.  
- Dashboard KPIs: scoped domains; defer heavy project ranking.

### 8.7 Implementation tests (design acceptance)

| ID | Test |
|----|------|
| UAT-RPT-01 | Post balanced misc entry → TB/GL/BS move correctly |
| UAT-RPT-02 | Invoice + payment → Aged & Partner residual clear |
| UAT-RPT-03 | SYP invoice → USD balance on reports; currency column optional |
| UAT-RPT-04 | Pre-close BS: CY earnings = YTD P&L; equation holds |
| UAT-RPT-05 | Draft invoice excluded from P&L/AR aged |
| UAT-RPT-06 | Analytic project P&L matches sum of project AALs for posted costs/revenue |
| UAT-RPT-07 | Budget report \(Avail\) matches BUD formula on sample Path 1/2 data |
| UAT-RPT-08 | CFS net change = Δ cash BS (indirect pilot) |
| UAT-RPT-09 | Export PDF/XLSX contains same totals as screen |
| UAT-RPT-10 | 999998/999999 treatment: no double-count of profit on BS |

---

## 9. Cross-module consistency QA (budget & costing)

### 9.1 Available formula (authoritative)

From [BUDGET_MANAGEMENT_DESIGN.md](BUDGET_MANAGEMENT_DESIGN.md):

\[
Avail = B - A - C - R - V
\]

Equivalent wording: **Available = Approved Budget − Actual − Open Commitments − Received Not Billed − Reservations.**

Do **not** subtract full open PO total as an extra layer (that would double-count \(C+R\) vs billed \(A\)).

### 9.2 PO → receipt → stock → bill → analytic transitions

| Event | \(C\) | \(R\) | \(A\) | Payment | Report impact |
|-------|-------|-------|-------|---------|---------------|
| PO confirm | ↑ | — | — | — | Commitment only |
| Receipt (Path 1) | ↓ | ↑ | — | — | Inventory BS; not project opex yet |
| Vendor bill inventory (Path 1) | — | ↓ | — (inventory/AP) | — | No project \(A\) |
| Project issue (Path 1) | — | — | ↑ | — | Project actual / AN |
| Path 2 expense bill | — | ↓ | ↑ | — | Project actual on bill |
| Vendor payment | — | — | — | BS only | Never \(A\) |
| Timesheet save | — | — | no $ | — | TS column only |
| Budget approve | — | — | — | — | No GL |

### 9.3 AML vs AAL — no double-count

| Rule | Detail |
|------|--------|
| Legal BS/P&L/TB | **AML only** |
| Management actual \(A\) | Prefer AAL linked to posted AML **or** one chosen Path 1 source (BUD-ACT-STK-1) — never AML + AAL for the same cost |
| Timesheets | Analytic hours/cost ≠ second payroll GL expense (ADR-016) |
| Budgets | Never post GL on activate (ADR-017) |

### 9.4 Unresolved upstream decisions (do not treat as approved)

Cross-reference — still open:

| ID | Topic |
|----|-------|
| ADR-012 / KI-004 / KI-015 | CoA not finance-approved |
| INV-VAL-1, INV-COST-1, C-REV-1, KI-018 | Inventory valuation & WIP recognition |
| KI-012 | Project/stock/purchase uninstalled |
| BUD-ACT-STK-1, BUD-ACT-TS-1, KI-020 | Path 1 actual source; timesheet money in actuals |
| PC-LAB-1 / PAY-* / KI-019 | Labor GL vs timesheet |
| FA-* / KI-017 | Asset lives & NEW accounts |
| RPT-* in §10 | Report policy opens |

---

## 10. Open decisions & blockers

| ID | Decision | Options | Status |
|----|----------|---------|--------|
| RPT-ENGINE-1 | Definition store | Daftar models vs extend Community `account.report` | **proposed**: Daftar models + AML engine |
| RPT-CF-1 | CFS method | Indirect pilot vs Direct vs both | **proposed**: Indirect pilot |
| RPT-CF-TAG-1 | Remediate generic cash-flow tags | Retag with CoA approval vs ignore tags | open |
| RPT-CF-LEGAL-1 | Statutory CFS | Required format by Syrian adviser | open |
| RPT-TAX-1 | Tax report pack | Management extracts / defer statutory forms | open (legal) — see ADR-021; GATE-TAX-LEGAL-1 |
| RPT-SIGN-1 | Presentation signs | Confirm BS/P&L display conventions | open (finance) |
| RPT-COMP-1 | Default comparatives | Prior year / prior period / both | open |
| RPT-AGE-1 | Aging buckets | 30/60/90+ vs other | open |
| RPT-CLOSE-1 | Year-end close → 999998/999999 | Procedure & timing | open |
| RPT-MC-1 | Multi-company | Single company first | **proposed** single |
| RPT-DASH-CACHE-1 | Dashboard caching | Live only vs snapshot | **proposed** live |
| RPT-LOCALE-1 | AR/EN report labels | Dual language prints | open |

**Technical blockers:** KI-003 (gap itself); KI-004/015 CoA; KI-005 accountant access; KI-010 currency runtime; KI-012 apps for management reports; no custom code yet.

---

## 11. Acceptance criteria (design → later implementation)

1. Company can produce BS, P&L, TB, GL, Partner Ledger, Aged AR/AP, Journal report, bank/cash position, and pilot CFS **without** Enterprise.  
2. All statutory totals reconcile per REC-01..09.  
3. Management reports label GL/AN/CM/FC/TS layers; budget \(Avail\) matches §9.  
4. `999998`/`999999` treated per §5.7 with UAT-RPT-10.  
5. PDF/XLSX exports match on-screen totals.  
6. Dashboards (when built) drill to the same domains.  
7. CoA/tax/CFS legal policies remain explicitly **unapproved** until finance/legal sign-off.  
8. `daftar_account_base` not restored; no core patches; no Enterprise dependency.

---

## 12. Document history

| Date | Change |
|------|--------|
| 2026-11-26 | Tax reports §3.11 cross-link to [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](../03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md) (ADR-021); clarify Generic Tax Report ≠ Syrian law; GATE-TAX-LEGAL-1. Still **not** finance/legal-approved. |
| 2026-11-26 | Initial design: Community reporting source verification; statutory + management reports; statement engine; CFS; dashboards; `daftar_account_reports` architecture; budget/costing QA; ADR-018. **Not finance/legal-approved.** |
