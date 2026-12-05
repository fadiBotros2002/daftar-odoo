# Chart of Accounts Design — Daftar

**Status**: `design` proposal — **NOT finance-approved**  
**Date**: 2026-11-26 (QA / conflict resolution); liquidity codes **re-verified 2026-11-28**  
**Scope**: Documentation only. No database changes, no modules, no migrations, no restore of `daftar_account_base`.  
**Company**: Daftar (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community `account` + `analytic`  
**Related**: [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md), [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md), [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md), [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md), [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md), [DECISIONS.md](../02-decisions/DECISIONS.md) (ADR-003, ADR-008, ADR-009, ADR-010, ADR-011, ADR-012, ADR-014, ADR-015, ADR-016, ADR-021), [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md)

### Validation note (important)

**Live inventory verification:** `odoo_20` re-checked **2026-11-28** (read-only SQL) and previously **2026-11-26**. `account.account` = **exactly 50** records; **0** moves. Liquidity codes/names/types/roles in §2.3a supersede any draft that labeled **101404** as Bank.

Sample codes confirmed present: `101300` (Accounts Receivable PoS), `101401` (Bank), `101402` (Bank Suspense Account), `101403` (Outstanding Receipts), `101404` (Outstanding Payments), `212000` (Deferred Revenue), `302000` (Dividends), `611000` (Purchase of Equipments), `612000` (Rent), `630000` (Salary Expenses), `999998` (Accumulated Retained Earnings).

**Working numbering recommendation (pending formal approval):** **Preserve + Add** — keep existing codes; add NEW accounts only on free codes. Ideal renumbering remains **C-NUM-1** and is not the working design.

**Still NOT finance-approved.** Verification of the current 50-account inventory does **not** approve the proposed CoA, NEW accounts, archives, or any migration.

---

## 1. Design principles

1. **One GL chart for the company**; **departments and projects are analytic dimensions**, not separate GL accounts (ADR-009).
2. **Preserve existing account codes** unless a future renumbering migration is **explicitly approved** (C-NUM-1). Zero moves make migration *possible*, not *automatic*.
3. **NEW accounts must use free codes** that do not collide with any code in the documented inventory.
4. **Do not treat `generic_coa` as Syrian statutory compliance** (ADR-003). This design is an **Daftar management CoA** ready for a qualified Syrian accountant to adapt for legal filing.
5. Prefer **native** Odoo `account.account` configuration. Custom packaging later must **not** restore `daftar_account_base` (ADR-010).
6. Split revenue and direct costs by **business line / cost nature**; use analytics for dept/project detail.
7. Keep **liquidity journals** explicit for USD bank, SYP bank, and SYP cash (ADR-008).
8. Arabic names are **proposed UI labels**; legal Arabic statutory captions need accountant confirmation.
9. Distinguish **exact code collision** (illegal if both active) from **optional renumber target** (migration-only).

### Native vs custom

| Capability | Path |
|------------|------|
| Create / rename / archive accounts; set `account_type`, reconcile | **Native** config |
| Company default income/expense/receivable/payable/FX/transfer accounts | **Native** (`res.company` fields) |
| Bank/cash journals and payment method outstanding accounts | **Native** |
| Analytic mandatory rules | **Native** applicability (design ADR-009) |
| Syrian tax groups/rates/fiscal positions | **Finance-defined data**; packaging module TBD (not `daftar_account_base`) |
| Fixed-asset depreciation automation | **Custom** later (`daftar_asset_management`) — GL accounts still designed now |
| Employee advances workflow | **Custom** later (`daftar_employee_advances`) — GL accounts designed now |
| Legal BS/P&L presentation | **Custom** later (`daftar_account_reports`) |

---

## 2. Existing Chart of Accounts — inventory & classification

### 2.1 Provenance (not invented)

| Fact | Source |
|------|--------|
| `odoo_20` has **50** GL accounts | **Re-verified live 2026-11-28** (read-only SQL): count = 50; liquidity ids/codes/names/types in §2.3a |
| **No** `account.move` records | **Re-verified 2026-11-28**: move/AML/statement counts = 0 |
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

Liquidity/utility codes (live 2026-11-28): **101401** Bank (`asset_cash`), **101402** Suspense, **101403** Outstanding Receipts, **101404** Outstanding Payments, **101701** Funds in Transit. Earlier CoA drafts that put Bank on 101404 were **documentation errors** (DB rows unchanged since 2026-11-23). This documentation task did **not** mutate the database.

### 2.3a Liquidity evidence snapshot (2026-11-28)

| id | code | name | account_type | journal / company role |
|----|------|------|--------------|------------------------|
| 46 | 101401 | Bank | `asset_cash` | Bank journal `default_account_id` |
| 47 | 101402 | Bank Suspense Account | `asset_current` | Journal + company suspense |
| 49 | 101403 | Outstanding Receipts | `asset_current` | xmlid payment debit (OR) |
| 50 | 101404 | Outstanding Payments | `asset_current` | xmlid payment credit (OP) |
| 48 | 101701 | Funds in Transit | `asset_current` | company `transfer_account_id` |

Full treasury QA: [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) §1.0–1.2.

### 2.2 Classification legend

| Label | Meaning |
|-------|---------|
| KEEP | Suitable to keep (possibly under same code after mapping decision) |
| REVIEW | Needs Syrian accountant / finance clarification |
| RENAME | Keep account; improve English/Arabic name |
| RECLASSIFY | `account_type` and/or cash-flow tag intent may be wrong for Daftar |
| ARCHIVE | Candidate to deactivate after impact analysis (safe only with zero moves + no default/journal links) |

### 2.3 Existing account mapping table

| Code (expected) | English name (as loaded) | `account_type` | Classification | Proposed Daftar fate | Notes |
|-----------------|--------------------------|----------------|----------------|--------------------|-------|
| 101000 | Current Assets | `asset_current` | ARCHIVE | Archive after go-live mapping | Generic placeholder; Daftar uses specific asset accounts |
| 101401 | Bank | `asset_cash` | RENAME | **Preserve 101401** as Bank USD; **ADD** 101200 Bank SYP | Live id=46; journal default — **not** outstanding |
| 101402 | Bank Suspense Account | `asset_current` | KEEP / RENAME | **Preserve 101402** | Live id=47; MIGRATE-ONLY → 101900 |
| 101403 | Outstanding Receipts | `asset_current` | KEEP / RENAME | **Preserve 101403** | Live id=49; MIGRATE-ONLY → 101910 |
| 101404 | Outstanding Payments | `asset_current` | KEEP / RENAME | **Preserve 101404** | Live id=50; **not** the bank account; MIGRATE-ONLY → 101920 |
| 101701 | Funds in Transit | `asset_current` | KEEP / RENAME | **Preserve 101701** | Live id=48; MIGRATE-ONLY → 101800 |
| 110100 | Inventory Valuation | `asset_current` | REVIEW | Map → 113000 if inventory used | Construction/IT may need stock later |
| 110200 | Inventory Variation | `asset_current` | REVIEW | Map → 113100 or archive | Depends on inventory decision |
| 110400 | Cost of Production | `asset_current` | REVIEW | Map → 114100 or archive | Manufacturing-oriented |
| 110500 | Work in Progress | `asset_current` | KEEP / RENAME | Map → 114000 Project WIP | Useful for construction/contracts |
| 121000 | Accounts Receivable | `asset_receivable` | KEEP / RENAME | **Preserve**; rename Trade Receivables | MIGRATE-ONLY → 111000 |
| 121200 | Accrued Income | `asset_current` | KEEP / RENAME | **Preserve**; rename Accrued Revenue | MIGRATE-ONLY → 111200 |
| 122000 | Owner's Current Account | `asset_receivable` | REVIEW | **Preserve** or archive; rename Related Party Receivables | Related-party policy |
| 131000 | Tax Paid | `asset_current` | REVIEW | **Preserve**; rename Recoverable Input Tax | Syrian tax names TBD — **no rates invented** |
| 132000 | Tax Receivable | `asset_receivable` | REVIEW | **Preserve** | Statutory confirmation |
| 141000 | Prepaid Expenses | `asset_prepayments` | KEEP / RENAME | **Preserve** | MIGRATE-ONLY → 116000 |
| 151000 | Fixed Assets | `asset_fixed` | RENAME / split | Keep residual; **ADD** 1511xx / 152xxx on free codes | Single bucket too coarse |
| 191000 | Non-current assets | `asset_non_current` | KEEP / RENAME | **Preserve** | MIGRATE-ONLY → 159000 |
| 201000 | Current Liabilities | `liability_current` | ARCHIVE | Archive | Placeholder |
| 201100 | Credit Card | `liability_credit_card` | REVIEW | **Preserve code**; rename Credit Cards Payable | Do **not** map to 101300 (PoS AR). Optional migration → 211500 only if C-NUM-1 |
| 211000 | Accounts Payable | `liability_payable` | KEEP / RENAME | **Preserve 211000**; rename Trade Payables | Core AP (WF-ACC-001) |
| 211100 | Accrued Expenses | `liability_current` | KEEP / RENAME | **Preserve 211100** | Optional migration → 211200 only if C-NUM-1 |
| 212000 | Deferred Revenue | `liability_current` | KEEP / RENAME | **Preserve 212000**; rename Customer Prepayments / Deferred Revenue | Must **not** reuse for employee payables |
| 230000 | Salary Payable | `liability_current` | KEEP / RENAME | **Preserve**; rename Salaries Payable | MIGRATE-ONLY → 221000 |
| 230100 | Employee Payroll Taxes | `liability_current` | REVIEW | **Preserve** | Syrian social/tax labels TBD |
| 230200 | Employer Payroll Taxes | `liability_current` | REVIEW | **Preserve** | Syrian employer contributions TBD |
| 251000 | Tax Received | `liability_current` | REVIEW | **Preserve**; rename Output / Collected Tax | Statutory |
| 252000 | Tax Payable | `liability_payable` | REVIEW | **Preserve** | Type REVIEW |
| 291000 | Non-current Liabilities | `liability_non_current` | KEEP / RENAME | **Preserve** | |
| 301000 | Capital | `equity` | KEEP / RENAME | **Preserve**; rename Share Capital | Legal capital confirmation |
| 302000 | Dividends | `equity` | KEEP / RENAME | **Preserve** | Do not overwrite with Retained Earnings |
| 400000 | Product Sales | `income` | RENAME / split | Replace with 41xxxx line revenues | Too generic for Daftar lines |
| 441000 | Foreign Exchange Gain | `income` | KEEP / RENAME | **Preserve** | WF-ACC-016; MIGRATE-ONLY → 710000 |
| 442000 | Cash Difference Gain | `income` | KEEP / RENAME | **Preserve** | |
| 443000 | Cash Discount Gain | `income` | KEEP / RENAME | **Preserve** | |
| 450000 | Other Income | `income_other` | KEEP / RENAME | **Preserve** | MIGRATE-ONLY → 790000 |
| 500000 | Cost of Goods Sold | `expense_direct_cost` | RENAME / split | Replace with 51xxxx direct costs | Materials/labor/subcon |
| 600000 | Expenses | `expense` | RENAME / split | Replace with 61xxxx opex | Too coarse |
| 611000 | Purchase of Equipments | `expense` | RECLASSIFY | Prefer capitalize to 151xxx; keep 618000 only for expensed tools | Capex vs expense policy |
| 612000 | Rent | `expense` | KEEP / RENAME | **Preserve**; rename Rent & Occupancy | Do not map onto 611000 |
| 620000 | Bank Fees | `expense` | KEEP / RENAME | **Preserve**; rename Bank Charges | MIGRATE-ONLY → 617000 |
| 630000 | Salary Expenses | `expense` | KEEP / split | **Preserve**; rename Salaries & Wages; ADD 612100 benefits | Do not map onto 612000 |
| 641000 | Foreign Exchange Loss | `expense` | KEEP / RENAME | **Preserve** | MIGRATE-ONLY → 720000 |
| 642000 | Cash Difference Loss | `expense` | KEEP / RENAME | **Preserve** | |
| 643000 | Cash Discount Loss | `expense` | KEEP / RENAME | **Preserve** | |
| 961000 | RD Expenses | `expense` | REVIEW | **Preserve** or archive | May not apply |
| 962000 | Sales Expenses | `expense` | KEEP / RENAME | **Preserve**; rename Selling & BD | MIGRATE-ONLY → 615000 |
| 101300 | Accounts Receivable (PoS) | `asset_receivable` | ARCHIVE | **Preserve code until archived**; do not reuse for cash | No PoS in scope |
| 999998 | Accumulated Retained Earnings | `equity_retained` | KEEP | **Preserve 999998** | Do **not** move to 302000 while Dividends occupies 302000 |
| 999999 | Profit or Loss Appropriation | `equity_unaffected` | KEEP | **Preserve 999999** | Optional migration → 309999 only if C-NUM-1 |

### 2.4 Classification summary

| Classification | Count (approx.) | Action before first posting |
|----------------|-----------------|-----------------------------|
| KEEP (incl. in-place rename) | ~28 | Retain **existing codes**; improve names |
| REVIEW | ~12 | Accountant sign-off (tax, payroll, inventory, owner account, R&D) |
| RENAME / split | ~8 | Rename in place; add NEW sibling accounts on free codes |
| RECLASSIFY | ~1–2 | Capex vs expense; rent cash-flow tag |
| ARCHIVE candidates | ~3–5 | Current Assets placeholder, Current Liabilities placeholder, PoS AR, unused production accounts |

### 2.5 QA — conflicts found and resolutions (2026-11-26)

Inventory basis: **§2.3 list**, subsequently **re-verified live** on `odoo_20` (2026-11-26, read-only; 50 accounts; codes/names/types match).

#### A. Exact code collisions (proposed NEW/repurpose vs existing different purpose)

| Existing code | Existing purpose | Conflicting proposal | Resolution (working design) |
|---------------|------------------|----------------------|-------------------------------|
| **101300** | Accounts Receivable (PoS) `asset_receivable` | Cash — SYP Petty Cash `asset_cash` | **Cash → 101510** (free; aligns with cash prefix `1015`). Keep 101300 as PoS AR until ARCHIVE approved |
| **212000** | Deferred Revenue `liability_current` | Employee Payables — Expenses `liability_payable` | **Employee payables → 214000 / 214100**. Keep **212000** as customer prepayments / deferred revenue (rename in place) |
| **302000** | Dividends `equity` | Retained Earnings target from 999998 | **Do not** place RE on 302000 while Dividends exists. Keep RE **999998**, Dividends **302000** until C-NUM-1 |
| **611000** | Purchase of Equipments `expense` | Rent & Occupancy (via map from 612000) | **Rent stays 612000** (rename in place). Do not move rent onto 611000 |
| **612000** | Rent `expense` | Salaries & Wages (via map from 630000) | **Salaries stay 630000** (rename in place). Do not move salaries onto 612000 |

#### B. Overlapping reserved ranges / convention bugs

| Range / rule | Problem | Resolution |
|--------------|---------|------------|
| Convention `212xxx` = employee payables | Conflicts with live **212000** deferred revenue | Convention revised: **212xxx** = deferred revenue / customer prepayments; **214xxx** = employee payables |
| Convention `101xxx` cash at 101300 | Collides with PoS AR | Cash uses **10151x**; avoid 101300 until archived and code freed |
| Credit Card “map → 101300” note | Would collide with PoS AR and wrong type | Removed; preserve **201100** |

#### C. Duplicate account purposes (same intent, two codes)

| Purpose | Conflict | Resolution |
|---------|----------|------------|
| Deferred revenue / customer prepayments | Existing 212000 + proposed 213000 | Use **212000 only** until migration; 213000 reserved as *optional* C-NUM-1 target, not a second live account |
| Bank USD | Existing 101401 + proposed 101100 | **Preserve 101401** as Bank — USD (rename). 101100 optional *additional* USD bank only if needed (free code) |
| Liquidity clearing | Existing 101402/403/404/701 + proposed 101900/910/920/800 | **Preserve existing codes**; renumber targets are migration-only |
| FX gain/loss | Existing 441000/641000 + proposed 710000/720000 | **Preserve 441000/641000** as company defaults until C-NUM-1 |

#### D. Questionable `account_type` / tags (policy — not code collisions)

| Code | Issue | Flag |
|------|-------|------|
| 101300 | Receivable dedicated to PoS while Daftar has no PoS | ARCHIVE candidate; type itself is valid |
| 141000 | Prepaid Expenses uses tag `account_tag_wcap_deferred_revenue` in template | Tag intent questionable — finance REVIEW |
| 612000 / 611000 / 961000 / 962000 | Generic “investing” cash-flow tags on operating expenses | RECLASSIFY tags after finance review |
| 152xxx Accum. Dep. | Proposed as `asset_fixed` (contra) — Community has no separate contra type | Acceptable Odoo pattern; confirm presentation with accountant |
| 252000 Tax Payable | `liability_payable` vs `liability_current` | Statutory REVIEW (C-TAX-1) |
| 111500 Employee Advances | `asset_receivable` | Acceptable; confirm vs `asset_current` with finance |
| 114000 WIP | `asset_current` | OK if used; recognition method C-REV-1 |

#### E. What is *not* a collision

| Item | Why |
|------|-----|
| Rename 211000 → “Trade Payables” | Same code, same AP purpose |
| NEW 411000–413000, 511000–514000, 111500, 112000, 1511xx, 1521xx, 214000 | Codes free vs documented inventory |
| Optional C-NUM-1 map 121000→111000 | Future renumbering **requires approval**; not applied in working design |

---

## 3. Suggested account numbering convention

```text
1xxxxx  Assets
  101xxx  Cash, banks, clearing, transfers
            — avoid 101300 while PoS AR exists
            — prefer 10151x for cash (company cash prefix 1015)
  111xxx  Receivables, employee receivables   [optional migration targets]
  112xxx  Advances to suppliers
  113–116 Inventory / WIP / tax / prepayments [optional migration]
  151xxx  Gross fixed assets (NEW splits)
  152xxx  Accumulated depreciation (NEW)
  159xxx  Other non-current assets

2xxxxx  Liabilities
  211xxx  Trade & other payables (211000/211100 preserved)
  212xxx  Customer prepayments / deferred revenue  ← matches existing 212000
  214xxx  Employee payables / settlements         ← NEW (was wrongly 212xxx)
  221xxx / 230xxx  Payroll (preserve 230xxx until migration)
  231xxx / 25xxxx  Tax liabilities (preserve until migration)
  291xxx  Non-current liabilities

3xxxxx  Equity — preserve 301000 / 302000 / 999998 / 999999 until C-NUM-1

4xxxxx  Operating revenue (NEW line accounts; keep 400000 until products remapped)
5xxxxx  Direct costs (NEW; keep 500000 until remapped)
6xxxxx  Operating expenses — preserve 611000/612000/620000/630000 meanings;
        add free codes for new opex (611100, 612100, 613000, 614000, 618000, 619000…)
7xxxxx  Optional FX renumber band (migration-only); working FX stays 441000/641000
```

- Codes are **6 digits**.
- **Do not** encode department or project in the GL code.
- **Working numbering recommendation (pending formal approval):** **Preserve + Add** — preserve existing codes; add free NEW codes only. **Ideal Daftar band** (111000, 710000, …) = C-NUM-1 only (not applied until explicitly approved).

---

## 4. Proposed Chart of Accounts (full)

**Working rule:** codes below are the **conflict-free working design** (preserve existing + free NEW codes). Ideal renumber targets (e.g. 111000, 710000) appear only in §4.10 / C-NUM-1.

**Legend — Existing vs proposed**

| Status | Meaning |
|--------|---------|
| EXISTING-RENAME | Keep **same code**; improve English/Arabic name only |
| NEW | Add account on a **free** code (no collision with §2.3) |
| SYSTEM | Required by Odoo closing / defaults — preserve code |
| MIGRATE-ONLY | Desired future code after approved renumbering — **not** created while old code live |

**Analytic**: `Yes` = normally require Project and/or Department distribution on posting (see applicability D4). `No` = usually blank. `Optional` = case-by-case.

### 4.1 Cash & bank

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 101401 | Bank — USD Operating | بنك — دولار تشغيلي | `asset_cash` | Main USD bank journal | EXISTING-RENAME (was Bank) | WF-ACC-015, 004 | No | Preserve code; confirm IBAN |
| 101200 | Bank — SYP Operating | بنك — ليرة سورية تشغيلي | `asset_cash` | SYP bank journal | NEW (free) | WF-ACC-015, 016 | No | |
| 101500 | Cash — USD Petty Cash | صندوق نقدي — دولار | `asset_cash` | USD petty cash journal | **LIVE on odoo_20** (2026-12-05) | WF-ACC-015 | No | Journal **CSH1**; separate from 101510 |
| 101510 | Cash — SYP Petty Cash | صندوق نقدي — ل.س | `asset_cash` | Petty cash | NEW (free) | WF-ACC-015 | No | **Not 101300** (PoS AR); journal **CSHS** |
| 101701 | Liquidity Transfer / Funds in Transit | تحويلات سيولة قيد التنفيذ | `asset_current` | Internal transfers | EXISTING-RENAME | WF-ACC-015 | No | Reconcile = True; company `transfer_account_id` |
| 101402 | Bank Suspense | حساب وسيط بنكي | `asset_current` | Statement suspense | EXISTING-RENAME | WF-ACC-006 | No | |
| 101403 | Outstanding Receipts | مقبوضات معلّقة | `asset_current` | Inbound payment clearing | EXISTING-RENAME | WF-ACC-004 | No | Reconcile = True |
| 101404 | Outstanding Payments | مدفوعات معلّقة | `asset_current` | Outbound payment clearing | EXISTING-RENAME | WF-ACC-004 | No | Reconcile = True |
| 101300 | Accounts Receivable (PoS) | ذمم نقاط البيع | `asset_receivable` | Legacy PoS AR | ARCHIVE candidate | — | No | Do not reuse for cash |
| 101100 | Bank — USD (additional) | بنك دولار إضافي | `asset_cash` | Optional second USD bank | NEW optional (free) | WF-ACC-015 | No | Only if needed beyond 101401 |

### 4.2 Receivables, advances, prepayments (assets)

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 121000 | Trade Receivables | ذمم العملاء | `asset_receivable` | Customer AR | EXISTING-RENAME | WF-ACC-002 | No | Partner receivable default; MIGRATE-ONLY → 111000 |
| 121200 | Accrued Revenue | إيرادات مستحقة | `asset_current` | Revenue earned not invoiced | EXISTING-RENAME | WF-ACC-017 | Optional | MIGRATE-ONLY → 111200 |
| 111500 | Employee Advances | سلف الموظفين | `asset_receivable` | Cash advances to employees | NEW (free) | WF-ACC-009 | Optional | Custom module later; GL ready |
| 111600 | Employee Receivables — Other | ذمم موظفين أخرى | `asset_receivable` | Other employee dues | NEW (free) | WF-ACC-008 | No | |
| 122000 | Related Party Receivables | ذمم أطراف ذات علاقة | `asset_receivable` | Owners/affiliates | EXISTING-RENAME REVIEW | — | No | Was Owner's Current Account |
| 112000 | Advances to Suppliers | دفعات مقدمة للموردين | `asset_prepayments` | Vendor prepayments | NEW (free) | WF-ACC-001/013 | Optional | |
| 110100 | Inventory | المخزون | `asset_current` | Stock valuation | EXISTING-RENAME REVIEW | WF-INV-* | Optional | Keep when C-INV-1/ADR-015 stock go-live; MIGRATE-ONLY → 113000 |
| 110200 | Inventory Variation | تغيّر المخزون | `asset_current` | Periodic closing / variation | EXISTING-RENAME REVIEW | WF-INV-004 | No | Odoo 20 periodic valuation |
| 110500 | Project Work in Progress | أعمال تحت التنفيذ — مشاريع | `asset_current` | Contract/project WIP | EXISTING-RENAME | WF-PROJ-005 | Yes (project) | Only if C-REV-1 adopts WIP; else idle |
| 110400 | Production / WIP Overhead Clearing | تكاليف إنتاج وسيطة | `asset_current` | Optional manufacturing clearing | EXISTING-RENAME REVIEW | | Optional | Archive if unused |
| 131000 | Recoverable Input Tax | ضريبة قابلة للاسترداد | `asset_current` | Input/recoverable tax | EXISTING-RENAME REVIEW | Tax setup | No | **Syrian accountant** |
| 132000 | Tax Receivable | ضرائب مدينة / مستحقة على الغير | `asset_receivable` | Tax receivable | EXISTING-RENAME REVIEW | | No | **Syrian accountant** |
| 141000 | Prepaid Expenses | مصاريف مدفوعة مقدماً | `asset_prepayments` | Rent/insurance prepaid | EXISTING-RENAME | WF-ANA-005 | Optional | Tag REVIEW |

### 4.3 Fixed assets

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 151100 | Furniture & Fixtures | أثاث وتجهيزات | `asset_fixed` | Office furniture | NEW (split 151000) | WF-ACC-010 | Optional | Useful lives TBD |
| 151200 | Office Equipment & Computers | أجهزة مكتبية وحواسيب | `asset_fixed` | IT hardware | NEW | WF-ACC-010 | Optional | |
| 151300 | Vehicles | وسائل نقل | `asset_fixed` | Company vehicles | NEW | WF-ACC-010 | Optional | |
| 151400 | Tools & Site Equipment | معدات وأدوات موقع | `asset_fixed` | Construction tools | NEW | WF-ACC-010 | Optional | |
| 151000 | Other / Unclassified Fixed Assets | أصول ثابتة أخرى / غير مصنّفة | `asset_fixed` | Residual / catch-all until split complete | EXISTING-RENAME | | Optional | Prefer NEW 1511xx classes |
| 152100 | Accum. Dep. — Furniture | مجمع اهتلاك — أثاث | `asset_fixed` | Contra | NEW (free) | WF-ACC-010 | No | Type REVIEW |
| 152200 | Accum. Dep. — Equipment | مجمع اهتلاك — أجهزة | `asset_fixed` | Contra | NEW (free) | WF-ACC-010 | No | |
| 152300 | Accum. Dep. — Vehicles | مجمع اهتلاك — مركبات | `asset_fixed` | Contra | NEW (free) | WF-ACC-010 | No | |
| 152400 | Accum. Dep. — Tools & Site | مجمع اهتلاك — معدات موقع | `asset_fixed` | Contra | NEW (free) | WF-ACC-010 | No | |
| 191000 | Other Non-current Assets | أصول غير متداولة أخرى | `asset_non_current` | Deposits, long-term | EXISTING-RENAME | | No | MIGRATE-ONLY → 159000 |

*Depreciation posting automation = custom `daftar_asset_management`; accounts are native.*

### 4.4 Payables, payroll, taxes, equity

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 211000 | Trade Payables | ذمم الموردين | `liability_payable` | Vendor AP | EXISTING-RENAME | WF-ACC-001 | No | Partner payable default |
| 211100 | Accrued Expenses | مصاريف مستحقة | `liability_current` | Accruals | EXISTING-RENAME | WF-ACC-017 | Optional | MIGRATE-ONLY → 211200 |
| 201100 | Credit Cards Payable | بطاقات ائتمان مستحقة | `liability_credit_card` | Company cards | EXISTING-RENAME REVIEW | WF-ACC-014 | No | Not 101300 |
| 214000 | Employee Payables — Expenses | مستحقات موظفين — نفقات | `liability_payable` | Expense reimbursements | NEW (free) | WF-ACC-008 | No | **Was wrongly 212000** |
| 214100 | Employee Payables — Settlements | مستحقات موظفين — تسويات | `liability_payable` | Final settlements | NEW (free) | WF-ACC-009 | No | **Was wrongly 212100** |
| 212000 | Customer Prepayments / Deferred Revenue | دفعات مقدمة من العملاء / إيراد مؤجل | `liability_current` | Advances & deferrals | EXISTING-RENAME | WF-ACC-002 | Optional | Preserve; MIGRATE-ONLY → 213000 |
| 230000 | Salaries Payable | رواتب مستحقة الدفع | `liability_current` | Net pay | EXISTING-RENAME | WF-ACC-011 | No | MIGRATE-ONLY → 221000; [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) |
| 230100 | Employee Statutory Deductions Payable | اقتطاعات موظفين مستحقة | `liability_current` | Employee-side statutory | EXISTING-RENAME REVIEW | WF-ACC-011 | No | **Syrian labels/rates TBD** — do not invent |
| 230200 | Employer Statutory Contributions Payable | مساهمات صاحب العمل مستحقة | `liability_current` | Employer-side statutory | EXISTING-RENAME REVIEW | WF-ACC-011 | No | **Syrian accountant** — ADR-016 |
| 251000 | Output / Collected Tax | ضريبة محصّلة | `liability_current` | Tax on sales | EXISTING-RENAME REVIEW | Invoicing | No | **Do not invent rates** |
| 252000 | Taxes Payable | ضرائب مستحقة الدفع | `liability_payable` | Tax authority payable | EXISTING-RENAME REVIEW | | No | Type REVIEW |
| 291000 | Long-term Liabilities | التزامات طويلة الأجل | `liability_non_current` | Loans etc. | EXISTING-RENAME | | No | |
| 301000 | Share Capital | رأس المال | `equity` | Capital | EXISTING-RENAME | | No | Legal capital amount |
| 999998 | Retained Earnings | أرباح محتجزة | `equity_retained` | Prior years | SYSTEM / EXISTING-RENAME | Closing | No | Do **not** use 302000 |
| 302000 | Dividends | توزيعات أرباح | `equity` | Distributions | EXISTING-RENAME | | No | |
| 999999 | Current Year Earnings | نتيجة السنة الجارية | `equity_unaffected` | Odoo P&L close | SYSTEM | | No | Do not post manually |

### 4.5 Revenue

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 411000 | Engineering & Architecture Revenue | إيرادات الهندسة والعمارة | `income` | Design/AE fees | NEW (split 400000) | WF-ACC-002, ANA-003 | **Yes** | Line definition approval |
| 412000 | Construction Contract Revenue | إيرادات عقود المقاولات | `income` | Construction billing | NEW | WF-ACC-002 | **Yes** | % of completion vs invoice — **open** |
| 413000 | IT & Software Services Revenue | إيرادات خدمات تكنولوجيا المعلومات | `income` | IT/software | NEW | WF-ACC-002 | **Yes** | |
| 419000 | Other Operating Revenue | إيرادات تشغيلية أخرى | `income` | Misc operating | NEW | | Optional | |
| 450000 | Other Income | إيرادات أخرى | `income_other` | Non-operating | EXISTING-RENAME | | No | MIGRATE-ONLY → 790000 |
| 451000 | Gain on Disposal of Fixed Assets | أرباح التخلص من أصول ثابتة | `income_other` | PPE sale gain | NEW (free) | WF-ACC-010-F | Optional | [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md); FA-GL-NEW |

### 4.6 Direct project costs

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 511000 | Direct Project Materials | مواد مباشرة للمشاريع | `expense_direct_cost` | Materials to jobs | NEW (split 500000) | WF-ACC-001, 014, WF-INV-002 | **Yes** | Stock issue or direct bill — [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md) |
| 511500 | Inventory Adjustments & Scrap | تسويات وأتلاف مخزون | `expense_direct_cost` | Shrinkage/scrap/adjust | NEW (free) | WF-INV-003 | Optional | INV-SCRAP-1 |
| 512000 | Direct Project Labor | أجور مباشرة للمشاريع | `expense_direct_cost` | Labor charged to jobs | NEW | WF-ACC-011/014 | **Yes** | Pay-Split from payroll (ADR-016); timesheet analytic may precede GL — not a second expense |
| 513000 | Subcontractor Costs | تكاليف مقاولين من الباطن | `expense_direct_cost` | Subcontracts | NEW | WF-ACC-001 | **Yes** | |
| 514000 | Other Direct Project Costs | تكاليف مباشرة أخرى | `expense_direct_cost` | Travel, rentals, permits, etc. on jobs | NEW | WF-ACC-008, 014 | **Yes** | |
| 519000 | WIP / Cost of Revenue Clearing | وسيط تكاليف / تكلفة الإيراد | `expense_direct_cost` | Optional recognition clearing | NEW / REVIEW | Construction | Yes | Only if C-REV-1 uses WIP/% completion |

### 4.7 Operating expenses (shared / admin)

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 612000 | Rent & Occupancy | إيجارات وإشغال | `expense` | Rent, utilities occupancy | EXISTING-RENAME | WF-ANA-005 | **Yes** (dept) | Do **not** move to 611000 |
| 611100 | Utilities | خدمات (كهرباء/ماء/اتصالات) | `expense` | Utilities/comms | NEW (free) | WF-ANA-005 | **Yes** (dept) | |
| 630000 | Salaries & Wages — Operating | رواتب وأجور — تشغيلية | `expense` | Admin/ops payroll expense | EXISTING-RENAME | WF-ACC-011 | **Yes** (dept) | Do **not** move to 612000; payroll design ADR-016 |
| 612100 | Employee Benefits | مزايا موظفين | `expense` | Benefits/allowances | NEW (free) | WF-ACC-011 | **Yes** (dept) | PAY-ALL-1 — split vs fold into 630000 |
| 613000 | Professional Fees | أتعاب مهنية | `expense` | Legal, audit, consulting | NEW (free) | | Optional | |
| 614000 | Office & Administrative | مصاريف مكتبية وإدارية | `expense` | Office supplies, admin | NEW (free; complements 600000) | | **Yes** (dept) | Keep or archive generic 600000 after remap |
| 962000 | Selling & Business Development | مصاريف بيع وتطوير أعمال | `expense` | Sales costs | EXISTING-RENAME | | Optional | MIGRATE-ONLY → 615000 |
| 961000 | Research & Innovation | بحث وابتكار | `expense` | R&D | EXISTING-RENAME REVIEW | | Optional | Archive if unused |
| 620000 | Bank Charges | عمولات مصرفية | `expense` | Bank fees | EXISTING-RENAME | WF-ACC-015 | Optional | MIGRATE-ONLY → 617000 |
| 611000 | Tools & Minor Equipment Expensed | أدوات ومعدات صغيرة مصروفة | `expense` | Below capitalization threshold | EXISTING-RENAME RECLASSIFY | | Optional | Was Purchase of Equipments |
| 618000 | Tools Expensed (alternate NEW) | أدوات مصروفة (بديل) | `expense` | Use only if 611000 kept for capex policy | NEW optional | | Optional | Prefer reclassify 611000 |
| 619000 | Depreciation Expense | مصروف الاهتلاك | `expense_depreciation` | Periodic depreciation | NEW (free) | WF-ACC-010 | Optional | Lives/methods = C-FA-1 / FA-LIFE-1 — **not invented** |
| 619100 | Loss on Disposal / Write-off of Fixed Assets | خسائر التخلص / شطب أصول ثابتة | `expense` | PPE disposal/write-off loss | NEW (free) | WF-ACC-010-F | Optional | [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md); FA-GL-NEW |
| 619200 | Impairment Loss — Fixed Assets | خسائر تدني قيمة أصول ثابتة | `expense` | IAS 36-style impairment | NEW (free) | WF-ACC-010-E | Optional | Local deductibility open (FA-IMP-1 / FA-TAX-1) |
| 619500 | Shared Overhead Clearing | وسيط تكاليف مشتركة | `expense` | Optional Pattern B clearing | NEW (free) / W-OH-1 | WF-ANA-005 | **Yes** | Prefer same expense + analytic |

### 4.8 Foreign exchange & cash differences

| Code | English | Arabic | Type | Purpose | Status | Workflows | Analytic | Assumptions |
|------|---------|--------|------|---------|--------|-----------|----------|-------------|
| 441000 | Foreign Exchange Gain | أرباح فروقات صرف | `income` | FX gain | EXISTING-RENAME | WF-ACC-016 | No (or Admin) | Company default; MIGRATE-ONLY → 710000 |
| 442000 | Cash Difference Gain | أرباح فروقات صندوق | `income` | Cash count gain | EXISTING-RENAME | WF-ACC-015 | No | |
| 443000 | Early Payment Discount Gain | أرباح خصم تعجيل دفع | `income` | Payment discount gain | EXISTING-RENAME | WF-ACC-004 | No | |
| 641000 | Foreign Exchange Loss | خسائر فروقات صرف | `expense` | FX loss | EXISTING-RENAME | WF-ACC-016 | No (or Admin) | Company default; MIGRATE-ONLY → 720000 |
| 642000 | Cash Difference Loss | خسائر فروقات صندوق | `expense` | Cash count loss | EXISTING-RENAME | | No | |
| 643000 | Early Payment Discount Loss | خسائر خصم تعجيل دفع | `expense` | Payment discount loss | EXISTING-RENAME | | No | |

### 4.9 Account count (proposed)

| Section | Approx. accounts |
|---------|------------------|
| Liquidity & clearing | 7 |
| Receivables / advances / inventory / WIP / tax / prepaid | 14 |
| Fixed assets + accum. dep. | 11 |
| Liabilities + equity | 16 |
| Revenue | 5 |
| Direct costs | 5 |
| Opex (incl. dep / disposal / impairment) | 13 |
| Other income (incl. disposal gain) | +1 (**451000**) |
| FX & differences | 6 |
| **Proposed operating set** | **~78** |

Plus ARCHIVE candidates retained inactive. Final count depends on REVIEW outcomes.

### 4.10 Optional renumber map (C-NUM-1 only — not working design)

| Keep (today) | Ideal Daftar code after approved migration | Notes |
|--------------|------------------------------------------|-------|
| 121000 | 111000 | Trade receivables |
| 121200 | 111200 | Accrued revenue |
| 212000 | 213000 | Deferred revenue (only after 214xxx already holds employee payables) |
| 101701 | 101800 | Liquidity transfer |
| 101402–101404 | 101900–101920 | Suspense / outstanding |
| 441000 / 641000 | 710000 / 720000 | FX gain / loss |
| 999998 / 999999 | 302000 / 309999 | **Blocked** until Dividends leaves 302000 (e.g. Dividends → 303000 first) |
| 630000 / 612000 / 620000 | 612000 / 611000 / 617000 | **Blocked** as previously drafted — requires careful staged remap to avoid the collisions in §2.5 |

Do **not** create ideal codes while old codes remain active for a different purpose.

---

## 5. Required default-account configuration (native)

After finance approval, configure on `res.company` / journals (**native**; no custom code). Defaults use **working (preserved) codes**:

| Company / journal field | Working account (conflict-free) |
|-------------------------|----------------------------------|
| `receivable_account_id` | **121000** Trade Receivables |
| `payable_account_id` | **211000** Trade Payables |
| `income_account_id` | **419000** Other Operating Revenue *(or force 411–413 on products)* |
| `expense_account_id` | **614000** Office & Administrative *(or keep 600000 until products remapped)* |
| `income_currency_exchange_account_id` | **441000** |
| `expense_currency_exchange_account_id` | **641000** |
| `transfer_account_id` | **101701** |
| `default_cash_difference_income_account_id` | **442000** |
| `default_cash_difference_expense_account_id` | **642000** |
| Early payment discount gain/loss | **443000** / **643000** |
| Deferred expense (prepayments) | **141000** |
| Bank journal USD `default_account_id` | **101401** |
| Bank journal SYP `default_account_id` | **101200** (NEW) |
| Cash journal SYP `default_account_id` | **101510** (NEW) |
| Suspense / outstanding on bank journals | **101402** / **101403** / **101404** |
| Product income accounts | **411000** / **412000** / **413000** by product category |
| Expense products (`hr_expense`) | **514000** or **614000** by policy |
| Employee expense payable (policy) | **214000** |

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
| 121000 Trade Receivables | 10,000 | | — |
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
| 214000 Employee Payables — Expenses | | 80 | — |
| Then pay: Dr 214000 / Cr 101510 Cash SYP | | | |

### 8.4 Shared rent allocation (Pattern A)

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 612000 Rent & Occupancy | 3,000 | | Arch 40% / Constr 35% / IT 25% |
| 211000 Trade Payables | | 3,000 | — |

### 8.5 FX loss on SYP receivable collection (illustrative)

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 101200 Bank SYP | 980 | | — |
| 641000 FX Loss | 20 | | — |
| 121000 Trade Receivables | | 1,000 | — |

*(Exact exchange move shape follows Odoo reconcile; amounts illustrative. Working FX codes = 441000/641000.)*

---

## 9. Migration & deployment considerations

**This section is planning only — do not execute in this task.**

| Step | Action | Risk |
|------|--------|------|
| 0 | Finance approves this design (ADR-012 / open decisions) | Without approval, do not change DB — inventory verification alone is not approval |
| 1 | Read-only re-check of current 50 accounts + company defaults + journals before cutover | **Account inventory verified 2026-11-26**; still re-check defaults/journals immediately before any future migration |
| 2 | Because **zero moves**, preferred path: rename/recode/archive in place **or** rebuild chart on a disposable DB and replace | Recode in place is feasible only with no moves and careful default remaps |
| 3 | Create NEW accounts; map EXISTING; set `active=False` on ARCHIVE | Never delete accounts referenced by journals/defaults |
| 4 | Repoint company defaults, journals, products, taxes | Broken defaults block posting |
| 5 | Activate USD/SYP rates; create SYP bank/cash journals | KI-010 |
| 6 | Configure analytic plans/applicability | ADR-009 |
| 7 | Package approved CoA as data in a **new** localization/data module later (name TBD) | **Do not restore** `daftar_account_base` |

**Safe because:** no `account.move` on `odoo_20`.  
**Unsafe if:** any moves, payments, or statements are created before migration — freeze posting until CoA cutover.

---

## 10. Tax, statutory, depreciation & payroll assumptions — require Syrian accountant

| ID | Topic | What is designed | What is **not** claimed |
|----|-------|------------------|-------------------------|
| C-TAX-1 | Tax regime | Working placeholders **131000/132000/251000/252000** (ideal 115xxx/231xxx = C-NUM-1 only); full regime design in [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md) (ADR-021) | No VAT/rate/law invented; GATE-TAX-LEGAL-1 before activation |
| C-TAX-2 | Fiscal country / positions | Must replace US generic assumption | No neighbor `l10n_*` adopted blindly |
| C-PAY-1 | Payroll statutory accounts | 222000 / 222100 exist as liabilities | Contribution bases/rates undefined |
| C-FA-1 | Depreciation | Asset + accum. dep. + 619000 | Methods/lives/residual undefined |
| C-REV-1 | Construction revenue recognition | 412000 + optional 114000/519000 | IFRS/local % completion vs invoice TBD |
| C-INV-1 | Inventory | Working codes **110100/110200** (preserve); ideal 113xxx = C-NUM-1 only | Keep & configure when stock go-live approved (ADR-015); not “archive by default” |
| C-LEGAL-1 | Statutory CoA vs management CoA | This doc = **management/internal** proposal | Legal chart mapping for Syrian filings TBD |
| C-AR-1 | Arabic statutory captions | Proposed Arabic UI names | Official Arabic account titles for filings TBD |

---

## 11. Open decisions requiring finance approval

| ID | Decision | Options | Recommendation |
|----|----------|---------|----------------|
| **ADR-012** | Adopt this CoA design as working baseline | Accept / accept with edits / reject | Accept as **management** baseline pending Syrian accountant review — **still not finance-approved** (inventory verified ≠ design approved) |
| C-NUM-1 | Full renumber to ideal Daftar bands vs preserve codes + add-only | Preserve+add (working) / staged renumber / full renumber | **Preserve + Add** as the **working recommendation**, pending formal approval; §4.10 is optional migration-only |
| C-TAX-1..2 | Tax accounts & fiscal country | Accountant-defined per [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md) | Mandatory before go-live (GATE-TAX-LEGAL-1); do not invent rates |
| C-REV-1 | Construction recognition | Invoice-based only vs WIP/% completion | Invoice-based for pilot; WIP accounts reserved |
| C-INV-1 | Inventory accounts active? | Keep / archive | **Keep & configure** when stock go-live approved ([INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md), ADR-015); was “archive until process starts” |
| INV-SCRAP-1 | Scrap/adjustment expense account | NEW **511500** / reuse 514000 | Prefer NEW free **511500** Inventory Adjustments & Scrap |
| C-FA-1 | Asset categories & lives | As proposed / simplify to fewer classes | Keep four classes; detailed lives = FA-LIFE-1 in [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md) |
| FA-GL-NEW | Approve NEW PPE P&L accounts **451000** / **619100** / **619200** | Accept / alternate free codes | Accept when CoA approved; required for disposal/impairment examples |
| C-EMP-1 | Employee advance GL now | Create 111500 now / wait for module | **Create when CoA approved** (workflow-ready); lifecycle = `daftar_employee_advances` ([ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md), ADR-013) |
| C-OH-1 | Shared overhead clearing 619500 | Use / skip (W-OH-1) | Skip for pilot; analytic split on 611000 |
| C-OWN-1 | Owner's current account | Keep 111900 / archive | Review with management |
| C-POS-1 | PoS receivable | Archive | **Archive** |
| C-PACK-1 | Future data module name for CoA | New module vs manual config | Manual/config first; package later — never `daftar_account_base` |

**Not finance-approved:** this entire document remains a design proposal until explicitly accepted.

---

## 12. Alignment checklist

**Working design = Preserve + Add** (existing codes + NEW free codes). Ideal renumber bands appear only under **C-NUM-1** (migration-only) and must not be treated as the live working chart.

| Requirement | Working coverage (Preserve + Add) | Migrate-only ideal (C-NUM-1) |
|-------------|-----------------------------------|------------------------------|
| Cash & bank | **101401** USD, **101200** SYP bank, **101510** cash; clearing **101402–404/701** | Optional liquidity renumber map in §4.10 |
| AR / AP | **121000** / **211000** | Optional → 111000 / keep AP |
| Employee advances & settlements | **111500** / **214000–214100** | — |
| Supplier advances & customer prepayments | **112000** / **212000** | — |
| Inventory, WIP | **110100** / **110200** / **110500** | Ideal 113xxx / 114xxx only if C-NUM-1 |
| Fixed assets & accum. dep. | **151xxx** / **152xxx** / **619000** (+ NEW **451000/619100/619200**) | — |
| Taxes & statutory liabilities | Existing 131/132/251/252 + proposed REVIEW accounts | Ideal 115xxx / 231xxx if C-NUM-1 |
| Payroll liabilities | **230000** / **230100** / **230200** (preserve) | Ideal 221xxx only if C-NUM-1 |
| Capital & RE | **301000** / **302000** / **999998** / **999999** | Do not move RE onto 302000 |
| AE / Construction / IT revenue | NEW **411000–413000** | — |
| Direct materials, labor, subcontractors | NEW **511000–513000** (+ **512000** Pay-Split) | — |
| Admin & operating expenses | Preserve **611000** / **612000** / **630000** + NEW as needed | Do not swap rent/salary onto wrong codes |
| FX gains & losses | Preserve **441000** / **641000** | Ideal 710000 / 720000 only if C-NUM-1 |
| No per-dept/project GL | Enforced in principles §1 / §7 | — |
| Workflows link | Columns + §8; shorthand in BUSINESS_WORKFLOWS | — |
| `daftar_account_base` | Not used / not restored | — |

---

## 13. Document history

| Date | Change |
|------|--------|
| 2026-11-26 | Initial CoA design from `generic_coa` reconstruction (50 accounts), Daftar proposed chart, mapping, open finance decisions. Documentation only; not finance-approved. |
| 2026-11-26 | **QA / conflict resolution**: documented exact collisions (101300 cash vs PoS AR; 212000 employee payables vs deferred revenue; 302000 RE vs dividends; 611000/612000 rent/salary swaps); revised working design to preserve existing codes + free NEW codes; separated C-NUM-1 migration map; still **not finance-approved**. |
| 2026-11-26 | **Live inventory verification (read-only):** `odoo_20` `account.account` = 50; codes/names/types match §2.3 (incl. 101300, 101402, 212000, 302000, 611000, 612000, 630000, 999998). Working numbering recommendation remains **Preserve + Add**, pending formal approval. Still **NOT finance-approved**. |
| 2026-11-26 | Asset design cross-link: proposed NEW free PPE P&L accounts **451000** (disposal gain), **619100** (disposal/write-off loss), **619200** (impairment loss); open FA-GL-NEW. Still **NOT finance-approved**. See [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md). |
| 2026-11-26 | Inventory/project costing design cross-link: C-INV-1 lean → keep **110100/110200** on stock go-live; NEW **511500** scrap/adjustment; WIP **110500/519000** gated on C-REV-1. Still **NOT finance-approved**. See [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md), ADR-015. |
| 2026-11-26 | Payroll design cross-link: preserve **230000/230100/230200/630000**; use NEW **512000/612100** for Pay-Split / benefits; statutory REVIEW unchanged — rates not invented. Still **NOT finance-approved**. See [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), ADR-016. |
| 2026-11-26 | **Final spec audit correction**: §10 C-INV-1 wording aligned with §11/ADR-015 (keep inventory accounts on stock go-live). §12 alignment checklist split into **working Preserve+Add** vs **C-NUM-1 migrate-only** columns (avoid treating 113xxx/221xxx/710000 as live working codes). Still **NOT finance-approved**. |
| 2026-11-26 | Tax design cross-link: C-TAX-1/2 point to [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md) (ADR-021); working tax placeholders remain **131/132/251/252**; GATE-TAX-LEGAL-1 before activation. Still **NOT finance/legal-approved**. |
| 2026-11-28 | **Liquidity QA:** fresh read-only SQL on `odoo_20` proved **101401**=Bank, **101402**=Suspense, **101403**=OR, **101404**=OP, **101701**=Transit (ids 46/47/49/50/48; unchanged since 2026-11-23). Corrected prior doc error that had swapped Bank↔utilities. §2.3a evidence added. Still **NOT finance-approved**. |
