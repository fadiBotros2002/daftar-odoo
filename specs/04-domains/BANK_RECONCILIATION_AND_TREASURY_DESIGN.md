# Bank Reconciliation & Treasury Management Design — Daftar

**Status**: `design` proposal — **NOT finance/legal-approved**  
**Date**: 2026-11-28  
**Scope**: Documentation only — no modules, installs, DB/config changes, or restoration of `daftar_account_base`  
**Related**: [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md), [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md) WF-ACC-004/006/015/016, [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md), [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md), [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md), [ADVANCES_AND_PREPAYMENTS_DESIGN.md](ADVANCES_AND_PREPAYMENTS_DESIGN.md), ADR-022  

---

## 0. Design principles

1. Prefer **native** Odoo 20 Community banking, payments, statements, and reconcile APIs.  
2. Do **not** assume Enterprise bank sync, reconciliation widget, QIF/OFX/CAMT import, batch payment, or `account_accountant`.  
3. Respect the **live-verified** CoA inventory (§1). Do not invent Syrian banking legal restrictions or FX rates.  
4. Never treat **101404 Outstanding Payments** (or **101402** Suspense / **101403** OR) as the operating bank. Operating USD bank liquidity is **101401**.  
5. CoA, cash custody, and banking policies remain **unapproved**; this design does not approve them.  
6. Never restore `daftar_account_base` (ADR-010).  
7. Thin custom (`daftar_cash_bank`) only after P4 Community UX trial fails (KI-006 / TREAS-UX-1).

---

## 1. Live liquidity inventory (authoritative)

### 1.0 Fresh read-only evidence — 2026-11-28

**Method**: PostgreSQL read-only against DB `odoo_20` (user `odoo20`, `SELECT` only). No writes, installs, or Odoo ORM posts.  
**UTC timestamp**: `2026-11-28 08:08:07` (session) / queries completed same day.  
**Company**: Daftar (`res_company.id = 1`).  
**Counts**: `account.account` = **50**; `account_move` = **0**; `account_move_line` = **0**; bank statements = **0**.

| id | code | name (en_US) | account_type | reconcile | create_date | write_date |
|----|------|--------------|--------------|-----------|-------------|------------|
| 46 | **101401** | Bank | `asset_cash` | false | 2026-11-23 10:18:18 | 2026-11-23 10:18:18 |
| 47 | **101402** | Bank Suspense Account | `asset_current` | false | 2026-11-23 10:18:18 | 2026-11-23 10:18:18 |
| 49 | **101403** | Outstanding Receipts | `asset_current` | true | 2026-11-23 10:18:18 | 2026-11-23 10:18:18 |
| 50 | **101404** | Outstanding Payments | `asset_current` | true | 2026-11-23 10:18:18 | 2026-11-23 10:18:18 |
| 48 | **101701** | Funds in Transit | `asset_current` | true | 2026-11-23 10:18:18 | 2026-11-23 10:18:18 |

**Bank journal configuration** (`account_journal` id=6, name=Bank, code=BNK1, type=`bank`):

| Journal role | account_id | code | name | account_type |
|--------------|------------|------|------|--------------|
| `default_account_id` (liquidity) | 46 | **101401** | Bank | `asset_cash` |
| `suspense_account_id` | 47 | **101402** | Bank Suspense Account | `asset_current` |

**Payment method lines** on Bank journal: inbound/outbound Manual — `payment_account_id` currently **NULL** (falls back at payment time to chart xmlids below).

**Company / xmlid utility roles** (distinguish **name** from **role**):

| Role | xmlid / field | account_id | code | name |
|------|---------------|------------|------|------|
| Company suspense default | `account_journal_suspense_account_id` | 47 | 101402 | Bank Suspense Account |
| Outstanding receipts (inbound) | `1_account_journal_payment_debit_account_id` | 49 | 101403 | Outstanding Receipts |
| Outstanding payments (outbound) | `1_account_journal_payment_credit_account_id` | 50 | 101404 | Outstanding Payments |
| Funds in transit | `transfer_account_id` / `1_transfer_account_id` | 48 | 101701 | Funds in Transit |
| Bank journal liquidity | `1_bank_journal_default_account_46` | 46 | 101401 | Bank |
| FX gain / loss | company fields | — | 441000 / 641000 | Foreign Exchange Gain / Loss |
| Cash difference gain / loss | company fields | — | 442000 / 642000 | Cash Difference Gain / Loss |

### 1.1 Account names vs journal configuration roles

| Concept | Means | Live binding |
|---------|-------|--------------|
| Account **name** “Bank” | Label on `account.account` | Code **101401** |
| Journal **default / liquidity** account | Where bank balance lives | **101401** on journal BNK1 |
| Account **name** “Bank Suspense Account” | Label only | Code **101402** |
| Journal / company **suspense** role | Unmatched statement counterpart | **101402** |
| Account **name** “Outstanding Receipts/Payments” | Labels | **101403** / **101404** |
| Payment **outstanding** roles | Clearing until statement match | xmlids → **101403** / **101404** (method lines unset) |

Do **not** infer role from code order alone; always confirm journal `default_account_id`, `suspense_account_id`, payment method / xmlid outstanding accounts, and company `transfer_account_id`.

### 1.2 Documentation discrepancy analysis (resolved 2026-11-28)

| Source | Claimed mapping | Verdict vs 2026-11-28 DB |
|--------|-----------------|--------------------------|
| Prior Odoo Shell / user capture | 101401=Bank, 101402=Suspense, 101403=OR, 101404=OP | **MATCHES live DB** |
| CoA design §2.3 (2026-11-26) + treasury design first draft (2026-11-28 morning) | 101401=Suspense, 101402=OR, 101403=OP, 101404=Bank | **WRONG** — inverted bank vs utilities |
| This QA re-query | See §1.0 | **Authoritative** |

**Did records change?** No. All five liquidity rows have identical `create_date` = `write_date` = `2026-11-23 10:18:18.363333`. Zero moves/AML/statements. The CoA/treasury docs reconstructed generation order incorrectly (assumed suspense before bank liquidity); they did **not** reflect a DB rename. Specs corrected to live evidence on **2026-11-28**.

**Working rule:** Bank USD liquidity = **101401**. Never treat **101404** as the main bank account.

### 1.3 Inventory summary (for examples)

| Code | Live English name | `account_type` | Treasury role | Fate (working CoA) |
|------|-------------------|----------------|---------------|--------------------|
| **101401** | Bank | `asset_cash` | **Main USD bank liquidity** (`default_account_id`) | EXISTING-RENAME → Bank — USD Operating |
| **101402** | Bank Suspense Account | `asset_current` | Statement suspense | EXISTING — preserve |
| **101403** | Outstanding Receipts | `asset_current` | Inbound payment clearing (`reconcile=True`) | EXISTING — preserve |
| **101404** | Outstanding Payments | `asset_current` | Outbound payment clearing (`reconcile=True`) | EXISTING — preserve |
| **101701** | Funds in Transit | `asset_current` | Company `transfer_account_id` (`reconcile=True`) | EXISTING — preserve |
| **441000** / **641000** | FX Gain / Loss | income / expense | Company FX defaults | EXISTING — preserve |
| **442000** / **642000** | Cash Difference Gain / Loss | income / expense | Cash count | EXISTING — preserve |
| **620000** | Bank Fees | `expense` | Bank charges | EXISTING-RENAME → Bank Charges |

### 1.4 Proposed NEW liquidity accounts (not yet in DB)

| Code | Name | Type | Status | Use |
|------|------|------|--------|-----|
| **101200** | Bank — SYP Operating | `asset_cash` | NEW (free) | SYP bank journal |
| **101510** | Cash — SYP Petty Cash | `asset_cash` | NEW (free) | Cash journal (**not** 101300 PoS AR) |
| **101100** | Bank — USD (additional) | `asset_cash` | NEW optional | Second USD bank only if needed beyond **101401** |
| **101511+** | Additional cashboxes | `asset_cash` | NEW optional | Per cashbox (TREAS-CASH-1) |

---

## 2. Community capabilities (source-verified)

### 2.1 Present in Community `account` (source)

| Capability | Models / hooks | Notes |
|------------|----------------|-------|
| Bank / cash / credit journals | `account.journal` `type` in `bank`, `cash`, `credit` | `default_account_id`, `suspense_account_id`, payment method lines |
| Payments | `account.payment`, `account.payment.register` | States include draft / paid / reconciled / canceled / rejected |
| Outstanding clearing | Payment method `payment_account_id`; company outstanding xmlids | Inbound → 101403; outbound → 101404 (typical) |
| Bank statements | `account.bank.statement`, `account.bank.statement.line` | Lines create linked `account.move`; suspense then match |
| Reconcile API | `account.move.line.reconcile()`, partial/full reconcile | Works without Enterprise widget |
| Reconcile models | `account.reconcile.model` | Includes Internal Transfers + Bank Fees templates |
| Undo recon | `action_undo_reconciliation` on statement lines | Native |
| Multi-currency | Currency on journals/payments/moves; company FX accounts | Realized FX on payment/reconcile |
| Opening bank lines | `account.move._create_opening_balance_bank_statements` | “Opening balance” lines when opening move posts |
| Cash difference accounts | Company `default_cash_difference_*` | Map to **442000** / **642000** |
| Transfer account | Company `transfer_account_id` | **101701** |
| Duplicate payment hint | Payment duplicate SQL / warning fields | Soft detection — SEC-DUP / TREAS-DUP-1 |
| Security | `group_account_invoice` payments; `group_account_basic` statement CRUD; `group_validate_bank_account` | Manager does **not** imply user/basic (KI-005) |
| Cashflow Analysis | Pivot on statement lines | **Not** a statutory CFS |
| Statement PDF | QWeb bank statement report | Native |

### 2.2 Explicitly Enterprise / absent (do not depend)

| Feature | Evidence |
|---------|----------|
| Bank reconciliation **widget** UI | Test comment: reconcile without widget — widget is Enterprise (`test_account_payment.py`) |
| Online bank sync | `bank_statements_source` Community selection = only `undefined` |
| QIF / OFX / CAMT file import modules | Settings `upgrade_boolean` (e.g. `module_account_bank_statement_import_qif`); **no** import addon folders in this Community tree |
| Bank statement OCR/extract | `module_account_bank_statement_extract` / extract upsell |
| `account_accountant` | Upsell; rewires groups; absent |
| Batch payment / SEPA / ISO20022 as product packs | Upsell flags in settings |
| Live FX feed | `module_currency_rate_live` upgrade flag |

### 2.3 Internal transfer nuance (Community Odoo 20)

| Observation | Implication |
|-------------|-------------|
| Action `action_account_payments_transfer` exists | UI entry point for “Internal Transfers” |
| Field `paired_internal_transfer_payment_id` exists | Cross-link for paired payments |
| Fields `is_internal_transfer` / `destination_journal_id` **not** on `account.payment` in this tree | Classic paired auto-create may be incomplete vs older docs |
| Dashboard still passes `default_is_internal_transfer` | Residual context — **runtime UX UNVERIFIED** (TREAS-XFER-1) |
| Company `transfer_account_id` + reco model “Internal Transfers” | Supported clearing pattern |

**Working Daftar pattern (native):** two-legged liquidity movement via **101701** (outbound leg + inbound leg), then reconcile 101701; or misc JE when policy prefers. Confirm pairing UX in P4 pilot before building custom transfer wizards.

### 2.4 Source vs runtime

| Layer | Status |
|-------|--------|
| Source models/views/ACLs | Verified in `addons/account/` |
| Runtime journals, payment method accounts, company FX/transfer links on `odoo_20` | **UNVERIFIED** until P1/P4 config (KI-010, KI-014) |
| Practical Community statement matching UX | **UNVERIFIED** (KI-006) |

---

## 3. Treasury architecture

### 3.A Bank and cash accounts

#### Journals (proposed configuration — not applied)

| Journal | Type | Currency | `default_account_id` | Suspense | Inbound outstanding | Outbound outstanding |
|---------|------|----------|----------------------|----------|---------------------|----------------------|
| Bank USD Operating | bank | USD (company) | **101401** | **101402** | **101403** | **101404** |
| Bank SYP Operating | bank | SYP | **101200** (NEW) | Prefer dedicated or shared suspense (TREAS-SUSP-1) | OR / OP (shared or journal-specific) | same |
| Cash SYP Petty | cash | SYP | **101510** (NEW) | Optional | May post direct to cash (`asset_cash`) for petty | same |
| Bank USD #2 (optional) | bank | USD | **101100** (NEW) | Same pattern | Same or dedicated | Same |

**Controls:**

- One liquidity GL account ↔ one primary journal (avoid shared `default_account_id` across journals).  
- Payment methods: Manual inbound/outbound with outstanding accounts for bank journals; petty cash may use liquidity account directly (payment then “reconciled” without statement suspense — document SOP).  
- Opening balances: liquidity on opening move + native “Opening balance” statement lines (WF-MIG-008). Prefer **zero** 101402/403/404/701 at cutover.  
- Bank master data (`res.partner.bank`) changes require `group_validate_bank_account` / Approver (SoD-BANK-1).

#### Cash and bank controls (policy — open)

| Control | Working recommendation | Decision ID |
|---------|------------------------|-------------|
| Cashbox float / max | Finance sets per box | TREAS-LIMIT-1 |
| Dual custody | Count ≠ custodian when material | TREAS-COUNT-1 |
| Surprise counts | Controller schedule | TREAS-COUNT-1 |
| Negative cash forbidden | Native cash statement hash constraint when enabled | Use with care |

### 3.B Customer receipts

```text
Invoice (AR 121000)
    → Register payment (inbound) → Dr 101403 Outstanding Receipts / Cr AR
    → Bank statement line → Dr 101401 Bank / Cr 101402 Suspense (then match)
    → Reconcile 101403 ↔ statement counterpart → clear outstanding
```

| Scenario | Treatment |
|----------|-----------|
| Full receipt | Pay full residual; clear AR; clear OR on statement match |
| Partial receipt | Leave invoice residual; OR for paid slice only |
| Overpayment | Residual credit on AR / open payment; refund outbound or leave credit (SOP) |
| Customer advance (DP) | ADV-D → **212000**; receipt same outstanding path |
| Direct-to-bank method | If payment method liquidity = 101401, payment hits bank immediately; statement still needed for bank feed truth |

### 3.C Supplier and employee payments

```text
Bill (AP 211000) or employee payable / advance
    → Outbound payment → Dr AP (or 111500/214000) / Cr 101404 Outstanding Payments
    → Statement debit → clear 101404 against bank 101401
```

| Scenario | Treatment |
|----------|-----------|
| Vendor bill payment | Native register payment + statement match |
| Partial / multi-payment | Native residual |
| Reversal / cancel | Cancel draft or reverse posted per lock rules; undo statement recon if needed |
| Employee reimbursement | Clear **214000** (not 111500) — advances design |
| Employee advance issue | Cr bank/outstanding; Dr **111500** — WF-ACC-009 |
| Payroll net pay | Clear **230000** when payroll module live — WF-ACC-011 |

### 3.D Internal transfers

| Pattern | Debit | Credit | Clear |
|---------|-------|--------|-------|
| Bank USD → Bank SYP (USD books) | 101701 | 101401 (via OP or direct) | Inbound SYP journal: Dr 101200 / Cr 101701; FX if rates differ |
| Cash → Bank | 101701 | 101510 | Dr 101401 / Cr 101701 |
| Bank → Cash | 101701 | 101401 | Dr 101510 / Cr 101701 |
| Bank A USD → Bank B USD | 101701 | 101401-A | Dr 101100-B / Cr 101701 |

**In-transit rule:** 101701 must trend to zero after both legs post and reconcile. Aged 101701 = missing second leg or FX/timing issue.

**USD→SYP conversion:** do not invent rates; use approved `res.currency.rate` (or documented override under TREAS-FX-1). Realized difference → **441000** / **641000**.

### 3.E Bank reconciliation

| Step | Community mechanism |
|------|---------------------|
| Manual statement entry | Create `account.bank.statement` + lines (requires `group_account_basic`) |
| File import | **Not** in Community tree — manual entry or future controlled CSV import (TREAS-IMP-1); no Enterprise QIF dependency |
| Matching | Reconcile statement move lines (suspense/outstanding) with payment/ counterpart AML via `reconcile()` / reconcile models |
| Unmatched | Remain on 101402 suspense and/or open OR/OP; month-end report |
| Bank fees | Statement line + reco model “Bank Fees” → **620000**; or write-off line |
| Interest income | Counterpart income account (policy); not invented statutory treatment |
| Duplicates | Same date/amount/ref SOP + payment duplicate warning; optional custom later |
| Corrections | `action_undo_reconciliation`; reverse/correct moves under locks |
| Month-end | Checklist: GL bank = statement end; OR/OP/suspense/transit aged; fees/FX reviewed |

### 3.F Cash management

| Process | Design |
|---------|--------|
| Receipts / disbursements | Cash journal payments or statement lines |
| Petty cash replenishment | Bank → Cash transfer via 101701; or replenish expense payments from cash |
| Physical count | Enter statement `balance_end_real` = counted cash; difference → **442000** / **642000** |
| Shortage / overage | Require Controller note + optional dept analytic on difference |
| Employee custody | Assign custodian partner/user per cash journal (SOP); TREAS-CUST-1 |

---

## 4. Accounting treatment (balanced USD examples)

Amounts are **illustrative** for double-entry shape only. Rates are placeholders — **not** Daftar official rates. Company currency = **USD**.

### Example 1 — Customer invoice receipt and bank settlement

Invoice $1,000 already posted (Dr 121000 / Cr revenue).

| # | Event | Account | Debit | Credit |
|---|-------|---------|------:|-------:|
| 1a | Register inbound payment | 101403 Outstanding Receipts | 1,000 | |
| 1b | | 121000 Accounts Receivable | | 1,000 |
| 2a | Bank statement credit $1,000 | 101401 Bank — USD | 1,000 | |
| 2b | | 101402 Bank Suspense | | 1,000 |
| 3 | Reconcile suspense/OR lines | 101402 ↔ 101403 clear | — | — |

Net liquidity: Dr **101401** 1,000; AR cleared.

### Example 2 — Vendor payment and bank settlement

Bill $400 posted (Dr expense / Cr 211000).

| # | Event | Account | Debit | Credit |
|---|-------|---------|------:|-------:|
| 1a | Outbound payment | 211000 Accounts Payable | 400 | |
| 1b | | 101404 Outstanding Payments | | 400 |
| 2a | Bank statement debit | 101402 Bank Suspense | 400 | |
| 2b | | 101401 Bank — USD | | 400 |
| 3 | Reconcile OP ↔ statement | clear 101404 / 101402 | — | — |

### Example 3 — Partial payment and advance payment

**Partial vendor pay $250 of $400 bill:**

| Account | Debit | Credit |
|---------|------:|-------:|
| 211000 AP | 250 | |
| 101404 Outstanding Payments | | 250 |

Residual AP $150 remains. Later bank settlement clears only $250 OP.

**Supplier advance $800 (ADV-C) then apply:**

| # | Event | Debit | Credit |
|---|-------|------:|-------:|
| 1 | Pay advance | 112000 Advances to Suppliers 800 | 101404 (then bank) 800 |
| 2 | Bill $800 recognized | Expense/Asset 800 | 211000 800 |
| 3 | Apply prepayment | 211000 800 | 112000 800 |

(Customer DP uses **212000** — not income — per advances design.)

### Example 4 — Internal bank transfer (USD bank A → USD bank B)

Assume B uses **101100** (proposed).

| # | Leg | Debit | Credit |
|---|-----|------:|-------:|
| 1 | Out from A | 101701 Funds in Transit 5,000 | 101401 (via OP or liquidity) 5,000 |
| 2 | In to B | 101100 Bank USD #2 5,000 | 101701 5,000 |
| 3 | Reconcile | 101701 → 0 | |

### Example 5 — Cash-to-bank deposit

| # | Leg | Debit | Credit |
|---|-----|------:|-------:|
| 1 | Remove from petty | 101701 200 | 101510 Cash SYP 200* |
| 2 | Bank deposit | 101401 200 | 101701 200 |

\*Books in USD; if cash journal is SYP, `amount_currency` holds SYP; USD balance from rate — WF-ACC-016.

### Example 6 — USD→SYP currency exchange (illustrative)

Convert USD 100 from Bank USD to Bank SYP. Placeholder rate: books show SYP leg worth USD 98 after bank deal (illustrative loss $2) — **not** a real rate.

| # | Leg | Debit | Credit |
|---|-----|------:|-------:|
| 1 | Out USD | 101701 100 | 101401 100 |
| 2 | In SYP bank (USD balance 98) | 101200 98 | 101701 98 |
| 3 | FX loss | 641000 2 | 101701 2 |

(Exact Odoo exchange-move shape follows native reconcile; working FX accounts = **441000** / **641000**.)

### Example 7 — Bank fee

| Account | Debit | Credit |
|---------|------:|-------:|
| 620000 Bank Charges | 15 | |
| 101401 Bank — USD | | 15 |

(Via statement line + reco model, or direct liquidity counterpart.)

### Example 8 — Outstanding receipt/payment clearing (standalone)

After payment posted to OR/OP, statement match:

| Clear | Mechanism |
|-------|-----------|
| 101403 | Reconcile OR AML with bank statement counterpart |
| 101404 | Reconcile OP AML with bank statement counterpart |

Uncleared OR/OP = “payments in transit” — must appear on outstanding report.

### Example 9 — Cash shortage / overage

Counted cash USD 480 vs book 500:

| Account | Debit | Credit |
|---------|------:|-------:|
| 642000 Cash Difference Loss | 20 | |
| 101510 Cash | | 20 |

Overage $20: Dr 101510 / Cr **442000**.

### Example 10 — FX gain/loss on settlement

AR invoiced USD 1,000 when rate implied SYP invoice; customer pays SYP later worth USD 1,020:

| Account | Debit | Credit |
|---------|------:|-------:|
| 101403 or 101401 | 1,020 | |
| 121000 AR | | 1,000 |
| 441000 FX Gain | | 20 |

(Loss mirrors to **641000**. Exact lines follow Odoo payment/reconcile exchange move.)

### Example 11 — Bank statement opening balances and reconciliation

Opening move includes Dr **101401** 10,000 (and other BS). On post, Community creates statement “Opening Balance” with line payment_ref “Opening balance”.

| Check | Rule |
|-------|------|
| Statement opening amount | Equals liquidity opening in journal currency |
| After go-live activity | `balance_end_real` tracks bank/cash truth |
| Month-end | GL 101401 (and SYP/cash accounts) = statement ending + uncleared timing items explained |

Prefer cutover with **zero** 101402/403/404/701 (OPENING design).

---

## 5. Company & journal default mapping

| Setting | Working account |
|---------|-----------------|
| `transfer_account_id` | **101701** |
| `income_currency_exchange_account_id` | **441000** |
| `expense_currency_exchange_account_id` | **641000** |
| `default_cash_difference_income_account_id` | **442000** |
| `default_cash_difference_expense_account_id` | **642000** |
| Bank USD `default_account_id` | **101401** |
| Bank USD `suspense_account_id` | **101402** |
| Inbound payment account | **101403** |
| Outbound payment account | **101404** |
| Bank fee expense | **620000** |
| Bank SYP / Cash SYP | **101200** / **101510** when approved |

---

## 6. Treasury security controls

Aligns with [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md); treasury-specific SoD:

| Control | Working design | Native / custom |
|---------|----------------|-----------------|
| Cashier vs payment approver | R6 prepares/registers; above threshold needs second actor (Controller/Accountant) | SOP + optional states (`daftar_security_access`) |
| Create ≠ approve ≠ reconcile | Payment prepare (invoice/treasury) ≠ approve ≠ statement match owner where staffing allows | Partial native ACL; SoD-PAY-1 / SoD-BANK-1 |
| Bank account change | `group_validate_bank_account`; chatter on `res.partner.bank` | Native + SOP |
| Cash counting | Custodian counts with witness; Controller reviews difference JE | SOP (TREAS-COUNT-1) |
| Cashbox limits | Soft warning / hard block policy | Custom only if required after SOP |
| Duplicate payments | Native warning + month-end listing | Native first (TREAS-DUP-1) |
| Statement import | If CSV helper built: import role ≠ sole approver; file archived | Custom gated TREAS-IMP-1 |
| FX rate override | Restrict rate create/write; log who/when | Native groups + SEC-APPR; no live feed |
| Period locks | Controller `fiscalyear_lock_date` / tax lock; no Closing Lock UI in Community | Native + optional lock UX |
| Audit evidence | Payment + statement chatter; attachments (bank PDF, count sheet); restrictive audit optional | Native (not legal non-repudiation — SEC-AUDIT-1) |

**Forbidden:** Treasury users with `base.group_system`; sole actor for pay+approve+recon on material amounts without detective review.

---

## 7. Native vs custom

| Need | Verdict |
|------|---------|
| Payment posting, journals, outstanding, FX on reconcile | **Native only** — do not duplicate |
| Statement models + manual recon API | **Native** |
| Enterprise recon widget / bank sync / QIF | **Do not depend** |
| Cashbox limits, custody register, count worksheet | **SOP first**; thin custom if P4 proves gap |
| Treasury approval thresholds | Prefer `daftar_security_access` matrix (ADR-019), not a second payment engine |
| CSV statement import | **Conditional** custom parser only if volume justifies (TREAS-IMP-1); still posts native statement lines |
| Reconciliation usability | Trial Community forms in P4 → decide `daftar_cash_bank` (KI-006 / TREAS-UX-1) |
| Multi-currency transfer UX | Native two-leg + 101701; wizard only if TREAS-XFER-1 fails |
| Treasury reports pack | Prefer `daftar_account_reports` extracts (§8); native Cashflow Analysis for trends |

**Module posture:** keep `daftar_cash_bank` **conditional / deferred**. Never restore `daftar_account_base`.

---

## 8. Reports & dashboards (treasury)

Every report must reconcile to **posted** AML / TB.

| Report | Source | Reconciles to |
|--------|--------|---------------|
| Bank reconciliation statement | Statement `balance_end_real` + uncleared OR/OP/suspense + GL | GL `asset_cash` per journal |
| Outstanding receipts/payments | Unreconciled AML on **101403** / **101404** | TB those accounts |
| Cash balance by journal & currency | Journal default accounts + currency residual | BS cash lines |
| Cash count difference | Moves on **442000** / **642000** + count docs | P&L + cash GL |
| Transfer in transit | Unreconciled / balance **101701** | TB 101701 |
| Bank fee & FX | **620000**, **441000**, **641000** | P&L |
| Treasury liquidity summary | Sum cash/bank GL by currency + in-transit | BS + 101701 |

Native assist: Cashflow Analysis (statement lines); Partner Ledger / AML filters for OR/OP. Formal packs → `daftar_account_reports` (ADR-018).

---

## 9. Workflows (IDs)

| ID | Name | Status |
|----|------|--------|
| WF-ACC-004 | Register customer/vendor payment and reconcile | design (native) |
| WF-ACC-006 | Bank/cash statement matching | design (native; widget ENT) |
| WF-ACC-015 | Cash/bank receipts, payments & internal transfers | design (native) |
| WF-ACC-016 | USD/SYP FX | design (native) |
| WF-TREAS-001 | Month-end bank reconciliation pack | design (this doc) |
| WF-TREAS-002 | Petty cash count & replenishment | design (this doc) |
| WF-TREAS-003 | Liquidity transfer (incl. FX conversion) | design (this doc) |
| WF-MIG-008 | Bank & cash opening continuity | design (opening balances) |

### WF-TREAS-001 — Month-end bank reconciliation pack

1. Freeze statement entry for period.  
2. Match all possible statement lines.  
3. Export: GL vs statement; aged 101402/403/404/701; fees; FX.  
4. Controller sign-off; unresolved items listed with owners.  
5. Soft-close liquidity review before fiscal lock.

### WF-TREAS-002 — Petty cash count & replenishment

1. Custodian + witness count.  
2. Enter cash statement / difference JE to 442000/642000.  
3. Replenish via bank→cash transfer (101701).  
4. Attach count sheet.

### WF-TREAS-003 — Liquidity transfer

1. Approver confirms amount, journals, rate source.  
2. Post outbound leg; post inbound leg same day when possible.  
3. Clear 101701; book FX if any.  
4. Match both banks’ statements when feeds arrive.

---

## 10. Acceptance tests

| ID | Type | Scenario | Acceptance |
|----|------|----------|------------|
| T-TREAS-01 | I | Receipt → OR → statement → clear | 101403=0; bank +AR correct |
| T-TREAS-02 | I | Vendor pay → OP → statement | 101404=0; AP clear |
| T-TREAS-03 | I | Partial pay | Residuals correct on invoice + OP |
| T-TREAS-04 | I | Internal transfer two legs | 101701=0 |
| T-TREAS-05 | I | Cash→bank deposit | Cash↓ bank↑; transit clear |
| T-TREAS-06 | FX | USD→SYP transfer | FX to 441000/641000; legs balance in USD |
| T-TREAS-07 | I | Bank fee via statement | 620000 + bank↓ |
| T-TREAS-08 | R | Month-end recon pack | GL = statement ± explained uncleared |
| T-TREAS-09 | I | Cash shortage | 642000; cash GL matches count |
| T-TREAS-10 | N | Treat 101404 as bank | Config test fails / SOP catch |
| T-TREAS-11 | S | Cashier cannot approve own > threshold | SoD |
| T-TREAS-12 | S | Invoice-only user cannot CRUD statements | ACL (`group_account_basic` required) |
| T-TREAS-13 | I | Opening balance statement | Matches opening liquidity |
| T-TREAS-14 | N | Duplicate payment same partner/amount/date | Warning or blocked per policy |
| T-TREAS-15 | R | Liquidity summary = BS cash + transit | Report REC |
| T-TREAS-16 | UAT | Full week treasury ops | Actors complete WF-TREAS-001..003 |

---

## 11. Open decisions & blockers

| ID | Topic | Options | Working recommendation | Blocks |
|----|-------|---------|------------------------|--------|
| TREAS-UX-1 | Community recon UX sufficient? | Defer custom / build `daftar_cash_bank` | **Trial in P4** then decide | P4 exit |
| TREAS-IMP-1 | Statement file import | Manual only / CSV helper / OCA | Manual first | Volume scale |
| TREAS-XFER-1 | Internal transfer UX completeness | Two-leg SOP / custom wizard | Confirm runtime; SOP first | P4 |
| TREAS-SUSP-1 | Shared vs per-journal suspense | Shared 101402 / per bank | Shared pilot; split if confusion | P1 |
| TREAS-OROP-1 | Shared vs per-journal OR/OP | Shared 101403/404 / split | Shared pilot | P1 |
| TREAS-CASH-1 | Number of cashboxes | One / many | Start one **101510** | P1 |
| TREAS-LIMIT-1 | Cashbox limits | Amounts | Finance | GO |
| TREAS-COUNT-1 | Count frequency / dual custody | Policy | Finance | GO |
| TREAS-CUST-1 | Custody assignment model | SOP / field | SOP first | GO |
| TREAS-FX-1 | Who may override FX rates | Admin only / Controller | Restrict + audit | P4 / GO |
| TREAS-DUP-1 | Duplicate payment enforcement | Warn / block | Warn pilot; tighten later | P4 |
| TREAS-FEE-1 | Fee analytic | None / admin dept | Optional admin | Low |
| PAY-BANK-1 | Payroll bank file | Manual / CSV | Open (payroll design) | P8 |
| KI-006 | Widget ENT | — | Linked to TREAS-UX-1 | P4 |
| C-NUM-1 / KI-015 | CoA approval | — | Liquidity NEW codes blocked until approved | P1 |
| KI-010 | Runtime USD currency | — | Verify before multi-currency pilot | P1 / P4 |

**Do not invent:** Central Bank cash rules, sanctioned banking constraints, or official USD/SYP rates.

---

## 12. Implementation notes (for later — not executed)

1. After CoA approval: rename 101401; create 101200/101510; wire journals and payment methods.  
2. Set company transfer + FX + cash difference accounts (§5).  
3. Grant Treasury `group_account_invoice` + `group_account_basic`; Accountant also `group_account_user` as needed (KI-005).  
4. Pilot T-TREAS-* in P4; record TREAS-UX-1.  
5. Reports: extend `daftar_account_reports` treasury pack in P10.  
6. Only then consider `daftar_cash_bank` or CSV import.

---

## 13. Change history

| Date | Change |
|------|--------|
| 2026-11-28 | Initial design (morning): Community banking source audit; treasury architecture; examples; TREAS-* — temporarily used **incorrect** liquidity code map from CoA draft. |
| 2026-11-28 | **QA correction (afternoon):** read-only SQL re-query of `odoo_20` established live map **101401**=Bank, **101402**=Suspense, **101403**=OR, **101404**=OP, **101701**=Transit; journal BNK1 default=101401, suspense=101402; xmlids for OR/OP; create=write 2026-11-23 (no DB change). Specs and examples corrected. **Not** finance/legal-approved. Documentation only. |
