# Opening Balances & Accounting Data Migration Design — Daftar

**Status**: `design` proposal — **NOT finance/legal-approved**  
**Date**: 2026-11-26  
**Scope**: Documentation only. No modules, imports, DB mutations, installs, commits, or restore of `daftar_account_base`.  
**Company**: Daftar (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community `account` + `analytic` (+ stock/purchase/project/HR when approved for go-live scope)  
**Related**: [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md), [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md), [ASSET_MANAGEMENT_DESIGN.md](ASSET_MANAGEMENT_DESIGN.md), [ADVANCES_AND_PREPAYMENTS_DESIGN.md](ADVANCES_AND_PREPAYMENTS_DESIGN.md), [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](INVENTORY_AND_PROJECT_COSTING_DESIGN.md), [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md), [IMPLEMENTATION_BLUEPRINT.md](../06-delivery/IMPLEMENTATION_BLUEPRINT.md), [DECISION_AND_BLOCKER_REGISTER.md](../02-decisions/DECISION_AND_BLOCKER_REGISTER.md), [END_TO_END_TEST_PLAN.md](../06-delivery/END_TO_END_TEST_PLAN.md), [FINAL_SPEC_AUDIT.md](../06-delivery/FINAL_SPEC_AUDIT.md)

### Non-claims (important)

- This design does **not** invent or assume real Daftar opening balances, rates, or partner residuals.  
- CoA, tax, valuation, asset lives, payroll statutory, and revenue/WIP policies remain **unapproved**.  
- System is **not** production-ready until GO gates clear.  
- **Never** restore `daftar_account_base` (ADR-010).  
- No new custom migration module is proposed unless a demonstrated Community gap remains after native import + controlled scripts (MIG-TOOL-1).

---

## 1. Design principles

1. Prefer **native** Odoo 20 Community opening-move, CoA import, invoice/bill import, AML import, bank-statement opening lines, and stock quant inventory adjustment.  
2. Prefer **controlled scripts** (one-shot, audited, reversible on UAT) only when bulk validation or domain-register seeding exceeds UI import capacity — **not** a permanent parallel GL.  
3. **Subledger-first for AR/AP**: open invoices and bills create control-account balances; do **not** also load the same AR/AP totals as summary opening lines.  
4. Cutover is a **Balance Sheet event** by default; do not repost historical revenue/expense periods unless MIG-HIST-1 explicitly chooses a history mode.  
5. All amounts in company currency **USD**; foreign-currency residuals keep `amount_currency` + rate evidence (ADR-008).  
6. Opening entries respect `account_opening_date`, fiscal year ends, and period locks (W-LOCK-1).  
7. Live transactions after go-live must not recount opening amounts (freeze + dual-run stop rules).  
8. Migration acceptance is evidence-based: TB, aged, inventory, NBV, payroll liabilities, and bank cash all reconcile before unlock.

---

## 2. Cutover model

### 2.1 Definitions

| Term | Meaning |
|------|---------|
| **Cutover date \(D\)** | First calendar day on which Daftar posts **live** operational transactions in Odoo (`res.company.account_opening_date`). **Finance-owned** (MIG-DATE-1). |
| **Opening entry date** | Native opening move date = \(D - 1\) (Community `_get_default_opening_move_values` / fiscal-year wizard). |
| **Freeze window** | Source-system write freeze for accounting-relevant documents from freeze start through cutover sign-off. |
| **Dual-run** | Optional parallel posting in legacy + Odoo for a short window; must end with a single system of record (MIG-DUAL-1). |
| **Dry-run** | Full import + reconciliation on a disposable UAT copy; no production effect. |

### 2.2 Working recommendation (proposed — not approved)

| Decision ID | Topic | Working recommendation |
|-------------|-------|------------------------|
| **MIG-DATE-1** | Cutover date | Finance picks \(D\); typically first day of a month after CoA/tax/access gates. **Open** until Finance sets date. |
| **MIG-MODE-1** | Balance sheet vs full history | **BS cutover + open subledgers** (no full historical P&L repost). |
| **MIG-ARAP-1** | AR/AP load pattern | **Open invoices/bills** (posted, residual = open amount); AR/AP **excluded** from summary opening-move lines. |
| **MIG-HIST-1** | Historical revenue/expense | **Do not** import closed-period P&L detail. YTD P&L either (a) rolled into equity/unaffected at cutover, or (b) loaded as **summary** P&L opening lines for reporting continuity — Finance chooses; never both with full detail. |
| **MIG-FX-1** | Multi-currency open items | Preserve original currency + cutover rate table; residual USD = company balance; do not revalue historical cost with go-live rate. |
| **MIG-TOOL-1** | Tooling | Native UI/`base_import` first; audited scripts only for validation or register seed; **no** new migration module unless gap proven. |

**Illustrative timeline (not a real Daftar schedule):**

```text
T-30..T-14  Source extract + cleansing + template fill
T-14..T-7   UAT dry-run #1 → recon pack → defects
T-7..T-3    UAT dry-run #2 (final shapes)
T-2..T-1    Production freeze; final extracts; rate table freeze
D-1         Opening move date (native); post opening after subledgers reconcile
D           account_opening_date; live posting unlocked under Controller
D+7..D+30   Hypercare recon; dual-run stop if used
```

---

## 3. Opening balance workflows

### WF-MIG-001 — Define cutover & freeze

| Step | Actor | Action |
|------|-------|--------|
| 1 | Finance Controller | Approve MIG-DATE-1 / MIG-MODE-1 / MIG-HIST-1 |
| 2 | IT + Controller | Backup production / promote UAT clone |
| 3 | Controller | Announce freeze; stop legacy accounting writes that affect cutover balances |
| 4 | Accountant | Capture FX rate table used for open SYP items (MIG-FX-1) |

### WF-MIG-002 — Master data readiness

Partners, banks, products, warehouses, employees, analytic plans/accounts, journals, taxes (if approved), payment methods — **before** transactional opening loads. See §8 import order.

### WF-MIG-003 — Subledger open items (AR/AP/advances)

Import/create posted open customer invoices, vendor bills, employee advance residuals, supplier/customer prepayments as documents or AML with partners — **not** duplicated on summary TB lines for the same control accounts.

### WF-MIG-004 — Inventory opening

After stock apps installed and INV-VAL-1 decided: set opening quantities via `stock.quant` inventory adjustment; ensure valuation vs GL **110100** (and **110200** if periodic close) reconciles per ADR-015.

### WF-MIG-005 — Fixed asset opening

When `daftar_asset_management` exists (or interim register spreadsheet accepted): per-asset cost, accum. dep., remaining life, NBV (FA-OPEN-1); GL **151xxx** / **152xxx** match register; capitalization JE or opening lines once only.

### WF-MIG-006 — Payroll & project WIP openings

Load unpaid payroll liabilities (**230xxx**) and optional WIP (**110500**) only if policies C-REV-1 / payroll go-live scope require them; never invent statutory rates.

### WF-MIG-007 — Trial balance / opening move

Load non-subledger BS (and optional summary P&L per MIG-HIST-1) via native `opening_debit` / `opening_credit` / `opening_balance` on `account.account`, producing `res.company.account_opening_move_id`. Validate ΣD = ΣC including automatic **999999** balancing line. Post via `action_validate_opening_move`.

### WF-MIG-008 — Bank & cash continuity

Confirm liquidity opening lines; Community posts opening bank statement lines (“Opening balance”) for bank/cash journals when the opening move is posted. Reconcile statement opening to GL **101401** / SYP bank / cash accounts.

### WF-MIG-009 — Reconciliation & sign-off

Run control pack (§6). Controller + Accountant sign acceptance. Unlock live posting at \(D\). Archive audit evidence.

### WF-MIG-010 — Rollback / recovery

If critical recon fails after production import: restore from pre-import backup; do not “patch” by posting correcting live ops until root cause cleared. See §9.8.

---

## 4. Scope of balances to migrate

All figures below are **template categories**. No real Daftar amounts are assumed.

### 4.1 Opening trial balance (company USD)

| Group | Typical accounts (working CoA) | Load method |
|-------|--------------------------------|-------------|
| Cash & banks | 101401 Bank USD; NEW 101200 Bank SYP; cash journals | Opening move **or** bank statement opening after liquidity lines; currency residual on SYP journals |
| Outstanding receipts/payments | 101403 / 101404 | Prefer **zero** at cutover; clear in legacy first. If residual, open AML + matching plan |
| Suspense / transit | 101402 / 101701 | Prefer **zero**; investigate before GO |
| Inventory | 110100 (± 110200) | Stock quants + valuation path (INV-VAL-1); GL must match |
| WIP | 110500 | Only if C-REV-1 uses WIP; else zero |
| Trade AR | 121000 | **Open invoices** (MIG-ARAP-1) |
| Employee advances | 111500 | Open advance docs / receivable AML by employee partner |
| Supplier prepayments | 112000 | Open prepaid AML / advance bills |
| Other current assets | 121200, 131000, 141000, … | Opening move or open docs as applicable |
| Fixed assets gross | 151xxx | Opening move **and** asset register (FA-OPEN-1) |
| Accum. depreciation | 152xxx | Opening move credit; register accum |
| Trade AP | 211000 | **Open bills** |
| Customer prepayments | 212000 | Open DP invoices / liability AML |
| Employee payables | 214000 | Open residual reimbursements if any |
| Payroll liabilities | 230000 / 230100 / 230200 | Opening move or misc entry; register = GL |
| Equity / RE | 999998; owner equity accounts | Opening move; RPT-CLOSE-1 aware |
| Unaffected CYE | 999999 | Native auto-balance of opening move; do not manually fight the balancer without understanding open_balance |
| P&L (optional) | Income/expense types | Only per MIG-HIST-1 summary mode |

### 4.2 Customer receivables (by invoice & partner)

| Field (template) | Notes |
|------------------|-------|
| Partner external ID / VAT / name | Must match `res.partner` |
| Legacy invoice number | Store in `ref` / narration; Odoo sequence may differ |
| Invoice date | ≤ \(D-1\) |
| Due date | For aging |
| Currency + amount_currency | SYP or USD |
| Untaxed / tax / total (USD) | Tax only if tax pack approved; else management watermark |
| Analytic (project/dept) | Optional on open AR if D4 requires |
| Residual open amount | Must equal amount to collect |

**Integrity:** Σ open invoice residuals (receivable lines on 121000) = TB 121000. No summary 121000 opening line if invoices loaded.

### 4.3 Supplier payables (by bill & partner)

Mirror of §4.2 on **211000** with `in_invoice` / refunds. Path 2 project bills may carry analytic; do not invent stock receipts for historical Path 1 goods already consumed outside Odoo unless inventory opening includes them.

### 4.4 Bank & cash by currency

| Journal | Account | Opening |
|---------|---------|---------|
| Bank USD | 101401 | USD balance |
| Bank SYP | 101200 (NEW when approved) | SYP `amount_currency` + USD balance at frozen rate |
| Cash SYP | cash journal default | Same pattern |

Native behavior: posting the company opening move creates/replaces **Opening Balance** bank statement lines for liquidity journals whose default accounts appear on the opening move (`account.move._create_opening_balance_bank_statements`).

### 4.5 Outstanding payments & receipts

Prefer clearing 101403/101404 in legacy before cutover. If unavoidable, import unmatched outstanding with a documented clearing plan in week 1 — do not leave unexplained suspense into period lock.

### 4.6 Employee advances & liabilities

| Balance | Account | Method |
|---------|---------|--------|
| Open salary/expense advances | 111500 | Per employee partner residual; link to `daftar_employee_advances` when module live, else AML + spreadsheet register |
| Open expense reimbursements | 214000 | Open payable AML / expense sheets if `hr_expense` in scope |
| Net pay / statutory unpaid | 230xxx | Opening liabilities; no invented rates |

### 4.7 Customer & supplier prepayments

| Type | Account | Method |
|------|---------|--------|
| Supplier advances | 112000 | Open asset AML or advance bills (ADV-C) |
| Customer DP / deferred | 212000 | Open DP invoices with `downpayment_account_id` = 212000 (ADV-CUST-1) — **not** income |

### 4.8 Inventory quantities & valuation

| Element | Method |
|---------|--------|
| Qty by product/location/(lot) | `stock.quant` inventory adjustment (`inventory_quantity` / apply) |
| Unit cost / value | Per INV-COST-1 / INV-VAL-1; company currency USD |
| GL | **110100** must equal valued on-hand (perpetual) or after periodic closing procedure |

**Do not** also put a conflicting inventory amount on the opening move without netting the stock valuation entries that inventory adjustment will create (INV-VAL-1 dependent). Document the chosen single source of inventory GL for cutover (MIG-INV-1).

### 4.9 Fixed assets

Per FA-OPEN-1 (**per-asset** working recommendation):

| Field | Required |
|-------|----------|
| Asset ID / name / category / custodian | Yes |
| Acquisition date | Yes |
| Gross cost (USD) | Yes |
| Accumulated depreciation (USD) | Yes |
| Impairment if tracked | If policy |
| Residual value | Per FA-LIFE-1 |
| Useful life & **remaining** life | Yes |
| NBV | Gross − accum (− impairment) |
| Analytic dept | Per FA-ANA-1 |

GL: Dr 151xxx gross, Cr 152xxx accum (and equity/AP/cash counterpart only if not already in TB elsewhere — typically net equity already holds historical capitalization). **One** capitalization path only.

### 4.10 Payroll liabilities

Unpaid net pay, employee liabilities, employer liabilities as of \(D-1\) on **230000/230100/230200** (labels TBD — C-PAY-1). Register total = GL. No payslip history required for BS cutover unless PAY-PROD-1 demands it.

### 4.11 Retained earnings & current-year profit

| Account | Role at cutover |
|---------|-----------------|
| **999998** | Accumulated retained earnings (prior years) |
| **999999** | Profit and Loss Appropriation / unaffected earnings — Community opening balancer |

**Rules:**

- Do not double-count current-year profit on both P&L opening summary **and** 999999/RE.  
- Align with reports design §5.7 and RPT-CLOSE-1 (still open).  
- If MIG-HIST-1 = roll-forward only: push YTD net into equity/unaffected and leave P&L accounts at zero from \(D\).

### 4.12 Unfinished projects, WIP, related advances

| Item | Treatment |
|------|-----------|
| Open project masters | Create `project.project` + analytic (if D8 = yes) |
| Material/WIP on hand | Inventory and/or **110500** only if C-REV-1 approved |
| Customer advances on open jobs | **212000** open DP |
| Supplier advances on open POs | **112000** |
| Historical project P&L detail | Analytic optional import; **not** required for BS integrity |

### 4.13 Multi-currency residuals & rates

| Artifact | Requirement |
|----------|-------------|
| Rate table | Frozen CSV: date, USD/SYP rate, source, approver (SEC-FX-1) |
| Open AR/AP in SYP | `currency_id=SYP`, `amount_currency`, USD `balance`/`amount_residual` |
| Bank SYP | Journal currency SYP; opening amount_currency |
| Traceability | Each FX conversion used at cutover cited to rate row ID |

Do not rewrite historical capitalized asset USD cost for payment-date FX (ADR-014).

---

## 5. Accounting integrity rules

| ID | Rule |
|----|------|
| **INT-01** | Opening trial balance: Σ debits = Σ credits in USD (including native 999999 balancing line). |
| **INT-02** | Control account = subledger: 121000 ↔ Σ open AR; 211000 ↔ Σ open AP; 111500 ↔ open advances; 112000 ↔ supplier prepaid; 212000 ↔ customer prepaid. |
| **INT-03** | **No dual load**: if open invoices/bills exist for a control account, that account’s balance must **not** also be loaded as a summary opening_debit/credit for the same residual. |
| **INT-04** | Inventory valuation report / product values ↔ GL 110100 (± 110200) within tolerance 0 (or Controller-approved explanation). |
| **INT-05** | Asset register: Σ gross = 151xxx; Σ accum = 152xxx; Σ NBV = gross − accum (− impairment); impairment account per FA-IMP-2. |
| **INT-06** | Every SYP opening amount has documented rate and USD equivalent. |
| **INT-07** | Closed historical P&L periods are **not** reposted line-by-line unless MIG-HIST-1 = full history (discouraged). |
| **INT-08** | Opening move date = \(D-1\); live moves date ≥ \(D\); lock pre-\(D\) after sign-off except Controller exception. |
| **INT-09** | After go-live, do not re-import opening templates; corrections via explicit reversing/adjusting entries with audit trail. |
| **INT-10** | Draft moves excluded from recon pack (same as REC-09 in reports design). |
| **INT-11** | Bank statement “Opening balance” lines reconcile to liquidity GL; no second manual bank opening JE for the same amount. |
| **INT-12** | Payroll liability register = 230xxx GL. |
| **INT-13** | Outstanding 101403/101404 unexplained ≠ GO. |
| **INT-14** | Equity presentation respects 999998/999999 anti double-count (reports §5.7). |

---

## 6. Native Odoo 20 Community capabilities vs gaps

Source-verified in this tree (2026-11-26 documentation pass):

### 6.1 Native — use these

| Capability | Location / mechanism | Daftar use |
|------------|----------------------|----------|
| Opening date & opening move | `res.company.account_opening_date`, `account_opening_move_id` | Cutover \(D\) / move \(D-1\) |
| Opening debit/credit/balance on accounts | `account.account` fields + inverse → `_update_opening_move` | CoA CSV/XLSX import of opening balances |
| Batch opening import | Precommit `import_account_opening_balance` → `_load_precommit_update_opening_move` | Performance-safe CoA opening import |
| Post opening move | `account.account.action_validate_opening_move` | After recon |
| Fiscal year onboarding wizard | `account.financial.year.op` | Set FY end + opening date |
| Unaffected earnings balancer | `get_unaffected_earnings_account()` → typically **999999** | Auto-balance opening move |
| Opening bank statements | `_create_opening_balance_bank_statements` on post | Liquidity continuity |
| CoA import template | `account.account.get_import_templates` → `coa_import_template.xlsx` | Account master ± opening_balance column |
| Invoice/bill/credit import templates | `account.move.get_import_templates` | Open AR/AP documents |
| Journal items import template | `account.move.line.get_import_templates` → `aml_import_template.xlsx` | Partnered opening AML when document import unfit |
| Misc operations import | move_type `entry` template | Selective BS lines / corrections |
| Generic CSV/XLSX import | `base_import` | Partners, products, employees, etc. |
| Multi-currency AML | `amount_currency`, `currency_id`, company `balance` | SYP residuals |
| Partner receivables/payables | `account.move` out/in invoices; reconcile residual | Subledgers |
| Bank statement lines | `account.bank.statement` / `.line` | Opening + ongoing recon |
| Stock opening qty | `stock.quant` inventory mode | After stock install |
| Inventory valuation accounting | `stock_account` (no SVL in Odoo 20) | INV-VAL-1 |

### 6.2 Missing / not native — do **not** invent Enterprise

| Gap | Mitigation |
|-----|------------|
| Enterprise migration cockpit / accounting import apps | Native import + checklists + optional scripts |
| Fixed asset register/depreciation | Custom `daftar_asset_management` when built; interim spreadsheet + GL opening |
| Employee advance lifecycle | Custom `daftar_employee_advances`; interim AML + register |
| Payroll engine | Custom `daftar_payroll_accounting`; interim liability opening only |
| Legal TB/BS/Aged UI | Custom `daftar_account_reports` or interim AML pivots/exports for recon |
| Validated cross-subledger recon wizard | **Process** + spreadsheet pack; optional thin validation script (not a module by default) |
| Syrian localization import pack | Finance data; never `daftar_account_base` |

### 6.3 Custom module policy for migration

| Proposal | Verdict |
|----------|---------|
| New `daftar_data_migration` module | **Not proposed** unless MIG-TOOL-1 proves native+scripts insufficient |
| One-shot audited scripts under ops control | Allowed for validation, ID mapping, register seed |
| Restore `daftar_account_base` | **Forbidden** |

---

## 7. Migration architecture

### 7.1 Source data templates (logical)

| Template ID | Content | Target |
|-------------|---------|--------|
| T-PARTNER | Customers/suppliers/employees contacts | `res.partner` |
| T-BANK | Bank accounts | `res.partner.bank` + journals |
| T-PRODUCT | Products/categories/costs | `product.template` / category accounts |
| T-ANALYTIC | Depts/projects | `account.analytic.account` / `project.project` |
| T-COA-OPEN | Account code, opening_debit, opening_credit (non-subledger) | `account.account` opening fields |
| T-AR | Open customer invoices | `account.move` out_invoice |
| T-AP | Open vendor bills | `account.move` in_invoice |
| T-ADV-EMP | Employee advance residuals | Advances module or AML |
| T-PREPAY | 112000 / 212000 open items | Moves / DP invoices |
| T-BANK-BAL | Bank/cash per currency | Opening move liquidity + statement check |
| T-INV | Qty/location/cost | `stock.quant` + cost fields |
| T-FA | Asset register opening | `daftar.asset` (future) + GL |
| T-PAY-LIAB | Payroll liabilities | Opening AML |
| T-WIP | Project WIP / advances linkage | 110500 / 212000 / 112000 |
| T-FX | Rate table | `res.currency.rate` |
| T-TB | Authoritative source TB | Reconciliation control (not always loaded raw) |

### 7.2 Field mapping principles

- External IDs (`xml_id` / `id`) stable across dry-runs.  
- Account codes = **approved working CoA** (Preserve + Add until C-NUM-1).  
- Partners matched by agreed key (tax ID / legacy code) before amount load.  
- Dates: document date ≤ \(D-1\); accounting date consistent with opening policy.  
- Taxes: omit or placeholder only with management watermark until C-TAX-*.  
- Analytic: optional at cutover; mandatory only if D4 already enforced.

### 7.3 Data cleansing & validation (pre-import)

| Check | Fail action |
|-------|-------------|
| TB source ΣD ≠ ΣC | Stop — fix source |
| Orphan partner on AR/AP line | Map or exclude with Controller sign-off |
| Negative residual without credit note | Normalize |
| Duplicate legacy invoice numbers | Deduplicate |
| Inventory qty without product/UoM | Fix master data |
| Asset NBV ≠ cost − accum | Fix register |
| SYP without rate | Block FX rows |
| AR/AP total vs TB control | Must match before load |
| Open income booked as DP | Reclass to 212000 |

### 7.4 Import order (mandatory sequence)

```text
1. Backup + restore point
2. Company currency USD verified (KI-010); SYP + rates (T-FX)
3. CoA approved accounts created/renamed (no daftar_account_base)
4. Journals, payment methods, outstanding accounts, DP account → 212000
5. Security role grants (accountant can import/post)
6. Partners / banks / products / employees / analytic / projects
7. Open AR invoices (posted)
8. Open AP bills (posted)
9. Employee advances / prepayments / payroll liability docs or AML
10. Inventory quants + valuation (if in scope) — watch GL interaction (MIG-INV-1)
11. Fixed asset register + FA GL alignment
12. Project WIP openings (only if C-REV-1)
13. Summary opening balances for remaining BS (± summary P&L per MIG-HIST-1)
    — EXCLUDE controls already represented by steps 7–12
14. Validate opening move balanced; review 999999 balancer
15. Post opening move → verify bank opening statements
16. Full reconciliation pack (INT-*)
17. Lock dates / freeze legacy; unlock live at D
```

### 7.5 Dry-run process

1. Clone DB to UAT.  
2. Run full order with anonymized or real extracts as approved.  
3. Produce recon pack PDF/XLSX.  
4. Defect log → fix templates.  
5. Reset UAT from backup; repeat until two consecutive clean dry-runs (MIG-DRY-1).  
6. Only then schedule production cutover.

### 7.6 Approval checkpoints

| Gate | Owner | Required |
|------|-------|----------|
| G0 Policies | Finance/Legal/HR as applicable | CoA, MIG-*, INV-VAL-1, FA-OPEN/LIFE, C-REV-1 as in scope |
| G1 Templates signed | Accountant + Controller | Column maps + sample rows |
| G2 Dry-run #1 | Controller | Recon pack |
| G3 Dry-run #2 | Controller + IT | Clean |
| G4 Production import | Controller | Backup confirmed |
| G5 Posting opening move | Controller | INT-01..14 |
| G6 Go-live unlock | Finance + IT | Production approval still separate from management pilot |

### 7.7 Error handling

| Class | Response |
|-------|----------|
| Import row error | Fix row; re-import failed set only; keep external IDs |
| Partial posting | Do not continue to next phase; reverse/draft-reset per ACL |
| Control mismatch | Halt; investigate dual-load / missing invoice |
| Opening move already posted | Community blocks opening_balance import until reset to draft — treat as controlled exception with audit |

### 7.8 Rollback & recovery

1. Prefer **restore pre-cutover backup** for catastrophic failure.  
2. If only draft opening move wrong: reset to draft, correct, repost (before live volume).  
3. If live transactions already posted: do **not** restore blindly; use compensating entries + new cutover mini-project.  
4. Document every rollback in CHANGELOG/ops log (no secrets).

### 7.9 Reconciliation reports (acceptance pack)

| Report | Pass criteria |
|--------|---------------|
| Trial Balance | Balanced; matches source TB for in-scope accounts |
| Aged AR/AP | = control accounts |
| Partner ledger sample | Matches invoices/bills |
| Bank GL vs statement opening | Match per journal/currency |
| Inventory valuation vs 110100 | Match |
| Asset NBV vs 151−152 | Match |
| Advances listings vs 111500/112000/212000 | Match |
| Payroll liabilities vs 230xxx | Match |
| FX rate evidence | Complete for SYP rows |
| 999998/999999 equity note | No double-counted CY profit |

### 7.10 Data ownership

| Data | Owner |
|------|-------|
| Source TB & equity split | Finance Controller |
| AR/AP open items | Accountant |
| Bank balances | Treasurer + Accountant |
| Inventory counts | Warehouse + Accountant |
| Asset register | Accountant / Asset custodian |
| Payroll liabilities | HR + Accountant |
| FX rates | Controller (SEC-FX-1) |
| Technical import execution | IT / implementer |
| Sign-off | Controller (+ Finance for GO) |

### 7.11 Audit evidence

Retain: source extracts, templates, rate table, import logs, move IDs, recon pack, approval emails/sign-offs, backup IDs. Store without secrets (KI-002). Do not claim legal tamper-proof without SEC-AUDIT-1.

### 7.12 Cutover checklist (summary)

- [ ] MIG-DATE-1 / MIG-MODE-1 / MIG-HIST-1 / MIG-ARAP-1 / MIG-INV-1 decided  
- [ ] CoA & journals ready; KI-010 verified  
- [ ] Freeze announced; backup taken  
- [ ] Masters loaded  
- [ ] Subledgers loaded without dual GL  
- [ ] Inventory/assets/payroll/WIP as scoped  
- [ ] Opening move balanced & posted  
- [ ] Bank opening statements OK  
- [ ] Recon pack signed  
- [ ] Locks set; live posting rules communicated  
- [ ] Hypercare owners named  

---

## 8. Acceptance criteria

| ID | Criterion |
|----|-----------|
| A-MIG-01 | Opening TB ΣD = ΣC in USD |
| A-MIG-02 | No dual-counted AR/AP/advance/prepay/inventory/asset balances |
| A-MIG-03 | Aged AR = 121000; Aged AP = 211000 (scoped) |
| A-MIG-04 | Bank/cash per currency ties to GL and opening statements |
| A-MIG-05 | Inventory valuation ties to GL (if stock in scope) |
| A-MIG-06 | Asset register NBV ties to 151xxx−152xxx (if assets in scope) |
| A-MIG-07 | Employee advances / commercial prepayments tie to 111500/112000/212000 |
| A-MIG-08 | Payroll liabilities tie to 230xxx (if payroll in scope) |
| A-MIG-09 | SYP residuals have rate evidence |
| A-MIG-10 | No historical P&L detail incorrectly reposted (MIG-HIST-1 honored) |
| A-MIG-11 | `account_opening_date` = \(D\); opening move date = \(D-1\); posted |
| A-MIG-12 | Two clean UAT dry-runs before production |
| A-MIG-13 | Rollback backup tested once on UAT |
| A-MIG-14 | `daftar_account_base` absent; no Enterprise dependency |
| A-MIG-15 | Controller written sign-off on recon pack |

---

## 9. Open decisions (migration-specific)

| Stable ID | Description | Options | Working recommendation | Owner | Class | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|--------|----------|
| **ADR-020** | Adopt this migration design | Accept / edit / reject | Accept as working design | Finance + IT | FINANCE | P12 / GO | proposed |
| **MIG-DATE-1** | Cutover date \(D\) | Finance calendar | Open | Finance | FINANCE | P12 / GO | open |
| **MIG-MODE-1** | BS+subledgers vs full history | BS / history | **BS + open subledgers** | Finance | FINANCE | P12 | proposed |
| **MIG-HIST-1** | YTD P&L treatment | Roll to equity / summary P&L lines / full detail | Roll to equity **or** summary — **not** full detail | Finance | FINANCE | P12 | open |
| **MIG-ARAP-1** | Open docs vs summary AR/AP | Docs / summary AML | **Open docs** | Finance | FINANCE | P12 | proposed |
| **MIG-INV-1** | Inventory GL source at cutover | Quant valuation only / opening move only / hybrid documented | Single documented source aligned INV-VAL-1 | Finance | FINANCE | P7 / P12 | open |
| **MIG-FX-1** | Cutover rate source | Central bank / bank / management | Finance sets; table frozen | Finance | FINANCE | P12 | open |
| **MIG-DUAL-1** | Dual-run length | None / 1–2 weeks | Optional short dual-run | Management | PRODUCT | GO | open |
| **MIG-DRY-1** | Required clean dry-runs | 1 / 2 / 3 | **2** | IT + Finance | TECH | P12 | proposed |
| **MIG-TOOL-1** | Custom migration module | None / scripts / module | **Native + scripts**; module only if gap proven | Technical | TECH | P12 | proposed |
| **MIG-TAX-1** | Open invoices with tax | Tax lines / gross-only watermark | Depends C-TAX-*; watermark if unapproved | Legal + Finance | LEGAL | P12 / GO | open |
| **FA-OPEN-1** | Per-asset vs aggregated | Per-asset / aggregated | **Per-asset** (existing) | Finance | FINANCE | P6 / P12 | proposed |
| **RPT-CLOSE-1** | Equity close vs opening RE | Procedure TBD | Open — must align MIG-HIST-1 | Finance | FINANCE | P10 / P12 | open |

**Financial approval dependencies (hard):** ADR-012 / KI-015 CoA; C-TAX-*; KI-010 currency; INV-VAL-1 if stock; FA-LIFE-1/FA-OPEN-1 if assets; C-REV-1 if WIP; ADV-* accounts created; payroll statutory if 230xxx labeled for compliance; RPT-CLOSE-1 for equity presentation; overall GO sign-off.

---

## 10. Relation to blueprint phases

| Blueprint | Migration relevance |
|-----------|---------------------|
| P0–P1 | Environment, CoA, journals, currency — **prerequisites** |
| P2–P4 | Access + core posting pilot **before** production cutover |
| P5–P8 | Domain registers (advances/assets/stock/payroll) ready if those balances are in go-live scope |
| P10 | Reports used for recon pack (or interim AML exports) |
| **P12** | **Primary execution phase** for dry-run, cutover, recon, GO |

Do not run production opening load before P1 CoA approval and KI-010 verification.

---

## 11. Illustrative (non-Daftar) journal shapes

**Example only — fictional amounts.**

**A. Open AR invoice (subledger):**  
Dr 121000 1,000 / Cr 412000 1,000 — **avoid** if MIG-HIST-1 forbids P&L; prefer Dr 121000 / Cr 999998 (or clearing equity) for pure BS open invoice migration when revenue must not hit current P&L. **Finance must choose counterpart for open AR/AP migration (MIG-ARAP-2).**

| Stable ID | Topic | Working recommendation |
|-----------|-------|------------------------|
| **MIG-ARAP-2** | Counterpart for open invoice/bill import | Prefer BS-neutral counterpart (equity/opening clearing) so cutover does not inflate current-period revenue/expense; alternatively date invoices in prior FY already closed in reports. **Open — Finance.** |

**B. Summary cash opening via opening move:**  
Dr 101401 5,000 / Cr 999999 (balancer as needed among other lines).

**C. Asset opening:**  
Dr 151100 10,000 / Cr 152100 4,000 / Cr equity-or-opening 6,000; register NBV 6,000.

---

## 12. Document history

| Date | Change |
|------|--------|
| 2026-11-26 | Initial opening balances & data migration design. Documentation only; no balances assumed; not finance-approved; `daftar_account_base` not restored. |
