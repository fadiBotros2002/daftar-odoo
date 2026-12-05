# Fixed Asset Management & Depreciation Design — Daftar

**Status**: `design` proposal — **NOT finance/legal-approved**  
**Date**: 2026-11-26  
**Scope**: Documentation only. No modules, no database changes, no restore of `daftar_account_base`.  
**Company**: Daftar (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community `account` + `analytic` (+ `hr` for custodians)  
**Related**: [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md), [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md), [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md), [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md), [ACCOUNTING_FEATURE_MATRIX.md](../03-accounting/ACCOUNTING_FEATURE_MATRIX.md), [DECISIONS.md](../02-decisions/DECISIONS.md) (ADR-008/009/010/011/012/014)

### Principles (preserved)

1. Prefer **native** Community GL posting (`account.move`); build custom **only** for asset register, schedules, and lifecycle missing from Community.
2. Do **not** assume Enterprise `account_asset` / Assets app — **absent** from this Odoo 20 Community tree (source-verified 2026-11-26).
3. Working CoA numbering = **Preserve + Add** (ADR-012); asset gross **151xxx**, accum. dep. **152xxx**, depreciation expense **619000**; disposal/impairment codes below are **NEW free** proposals — **not finance-approved**.
4. Departments and projects stay on **analytic** dimensions (ADR-009); do not encode them in GL asset codes.
5. Distinguish **IAS 16 / IAS 36 management principles** from **Syrian statutory and tax depreciation** — do not invent legal rates, tax thresholds, or required useful lives.
6. Capex vs opex must be explicit; below-threshold purchases stay on expense (**611000** Tools & Minor Equipment Expensed) per policy when approved.
7. Never restore `daftar_account_base` (ADR-010).

---

## 1. Business requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| BR-FA-01 | Unique asset number and searchable register of company PPE | Must |
| BR-FA-02 | Categorize assets (furniture, IT/office equipment, vehicles, tools/site) with GL mapping | Must |
| BR-FA-03 | Capture acquisition cost, purchase date, currency/rate, serial, description, location, custodian | Must |
| BR-FA-04 | Capitalize eligible vendor bills / related acquisition costs; reject or reclassify opex | Must |
| BR-FA-05 | Straight-line depreciation with useful life, residual value, start date, periodic schedule | Must |
| BR-FA-06 | Post periodic depreciation JE (Dr expense / Cr accum. dep.) with NBV controls | Must |
| BR-FA-07 | Assign / transfer assets between employees, departments, locations | Must |
| BR-FA-08 | Track improvements (additional capitalized cost) and optional maintenance logs | Should |
| BR-FA-09 | Record impairment and disposal (sale, loss, write-off) with gain/loss | Must |
| BR-FA-10 | Asset register, depreciation schedule, NBV by category, assignment, reconciliation reports | Must |
| BR-FA-11 | Audit trail (who changed life/residual/status; linked moves; attachments) | Must |
| BR-FA-12 | Multi-currency acquisition support (transaction currency → USD books) | Must |
| BR-FA-13 | Analytic allocation on depreciation expense where policy requires | Should |

**Out of scope for pilot module (unless later approved):** full CMMS/maintenance work orders; lease accounting (IFRS 16); automated tax-depreciation dual books; barcode/RFID hardware; Enterprise Assets UI clone.

---

## 2. Odoo 20 Community capability analysis (source-verified)

**Verification date**: 2026-11-26  
**Tree**: `addons/` + `odoo/addons/` under this workspace.

| Check | Result | Evidence |
|-------|--------|----------|
| Module `account_asset` / `account_assets` | **Absent** | No matching addon directory; only unrelated `test_assetsbundle` (JS/CSS) |
| Models `account.asset*` | **Absent** | No Community asset register / depreciation engine |
| Account type `asset_fixed` | **Present** | `addons/account/models/account_account.py` Selection |
| Account type `expense_depreciation` | **Present** | Same Selection; journal domain includes it for purchase/general |
| Generic CoA “Fixed Assets” | **Present** | Template code `1510` → live **151000**; single coarse bucket |
| Comment references to Enterprise `account_assets` | **Present but non-functional** | e.g. `account_account.py` mentions `account_asset_id` / `account_depreciation_id` in Enterprise context only |
| Auto depreciation cron / asset board menus | **Absent** | No Community menus/actions for fixed-asset management |
| Manual capitalization via vendor bill / misc JE | **Present** | Native `account.move` (`in_invoice` / `entry`) can debit `asset_fixed` accounts |
| Analytic on expense lines | **Present** | `analytic_distribution` on move lines → analytic items on post |
| Attachments / chatter | **Present** | `ir.attachment`, `mail.thread` pattern reusable on custom models |
| Sequences | **Present** | `ir.sequence` for asset numbers |
| Employees | **Present** | `hr.employee` for custodian (if `hr` installed) |

### Native vs custom summary

| Capability | Path |
|------------|------|
| GL accounts for gross FA, accum. dep., depreciation expense | **Native** config (CoA design) |
| Debit fixed-asset account on vendor bill / misc entry | **Native** |
| Full asset register, categories, schedules, states | **Custom** `daftar_asset_management` |
| Automated periodic depreciation posting | **Custom** (cron + draft/post moves) |
| Assignment, transfer, disposal wizards, NBV reports | **Custom** |
| Aged BS/P&L presentation of FA | Later **`daftar_account_reports`** (KI-003) |
| Enterprise Assets app | **ENT — do not use** |

**Conclusion:** Community supports **account classification and manual double-entry** for PPE. It does **not** provide fixed-asset management or depreciation automation. Feature matrix row #13 remains CUSTOM.

---

## 3. Asset lifecycle

### 3.1 Status model (proposed)

```text
draft → to_approve → registered → in_use → fully_depreciated
                              ↓
                         under_improvement (optional)
                              ↓
                         impaired (optional flag/state)
                              ↓
                    disposed / sold / written_off / lost
                              ↓
                           cancelled (pre-post only)
```

| Status | Meaning |
|--------|---------|
| `draft` | Data entry; no capitalization JE required yet |
| `to_approve` | Awaiting capitalization / register approval |
| `registered` | Capitalized; may not yet be in physical use |
| `in_use` | Depreciating (if method/life set) |
| `fully_depreciated` | NBV ≈ residual; still on register until disposal |
| `disposed` / `sold` / `written_off` / `lost` | Terminal; no further depreciation |
| `cancelled` | Abandoned before posting |

### 3.2 A — Asset registration

| Field group | Content |
|-------------|---------|
| Identity | Unique **asset number** (`ir.sequence`, e.g. `FA/2026/0001`); name/description; serial / tag number |
| Classification | **Category** → default gross / accum. dep. / expense accounts; optional asset class code |
| Acquisition | Purchase / put-in-service date; acquisition cost (company currency USD); original currency & rate; vendor; source bill/move |
| Custody | Responsible **employee**; physical **location** (custom location master or free text + site); analytic dept/project links |
| Depreciation params | Method (default straight-line); useful life (months); residual value; depreciation start date; posting journal |
| Status & docs | Status; photos/invoices/title docs via attachments; notes |
| Controls | Company; currency; created by / approved by |

**Registration paths:**

1. **From vendor bill** (preferred): bill line posted to category gross account → create asset from bill line (wizard) with cost = capitalized amount.  
2. **Manual / opening**: create asset in draft → approve → post capitalization misc JE (opening balances / donations / transfers-in).  
3. **Below threshold**: do **not** create asset; expense on **611000** (or policy account) — FA-CAP-1.

### 3.3 B — Acquisition and capitalization

| Topic | Design |
|-------|--------|
| Eligibility | Tangible item controlled by Daftar, expected useful life > 1 year (or policy), cost ≥ capitalization threshold (**FA-CAP-1 — open; do not invent amount**) |
| Capex vs opex | Capex → **151xxx**; opex / minor tools → **611000** (or other opex). Misclassification corrected by reverse + reclass before depreciation starts |
| Initial measurement (IAS 16 concept) | Purchase price + directly attributable costs (delivery, installation, non-recoverable taxes if policy says capitalize) − discounts. Import duties/tax treatment = **FA-TAX-1 (open)** |
| Related costs | Same asset or separate asset if component accounting approved (**FA-COMP-1**) |
| Account mapping | Category defaults: gross **1511xx**, accum **1521xx**, expense **619000** |
| Approval | Draft → to_approve → registered; Approver ≠ preparer for amounts above threshold (align W-APPR-1) |
| Bill paid later | Capitalization is on **bill post** (or approved misc JE), not on payment; AP remains **211000** until paid |

### 3.4 C — Depreciation

| Topic | Design |
|-------|--------|
| Default method | **Straight-line** over useful life to residual value |
| Other methods | Declining balance / units-of-production **only if justified** (FA-METH-1); not required for pilot |
| Useful life & residual | Per category defaults; override per asset; **lives/rates not invented** — finance/tax adviser (C-FA-1 / FA-LIFE-1) |
| Start date | Put-in-service / depreciation start (may differ from purchase date) |
| Schedule | Generate lines: period date, amount, cumulative, NBV after, state `draft`/`posted`/`skipped` |
| Frequency | Monthly recommended (FA-FREQ-1); period-end batch |
| Journal entry | Dr **619000** Depreciation Expense / Cr **152xxx** Accum. Dep. |
| NBV | Gross − Accum. Dep. (− impairment if tracked separately) |
| Changes in estimates | Prospective only (IAS 8 concept): revise remaining life/residual; rebuild **future** schedule lines; do not silently rewrite posted periods without Controller-approved correction JE |
| Corrections | Reverse erroneous posted depreciation move; re-post; chatter reason mandatory |

**Stop depreciation** when status is disposed/sold/written_off/lost, or when NBV ≤ residual (mark fully_depreciated).

### 3.5 D — Asset operations

| Operation | Design |
|-----------|--------|
| Assignment | Set/change `employee_id`; history in chatter or `daftar.asset.event` log |
| Transfer | Change location and/or analytic department/project; optional non-accounting event; **no GL** unless transferring between legal entities (out of single-company scope) |
| Maintenance | Optional log (date, cost, vendor, notes). Routine maintenance → expense (**614000** / **514000** by nature). Do not capitalize repairs that only restore original condition (IAS 16 concept) |
| Improvements / additional capex | Increase gross cost (and optionally revise remaining life); post Dr **151xxx** / Cr AP or bank; regenerate future depreciation |
| Impairment (IAS 36 concept) | If recoverable amount < NBV: recognize loss; reduce NBV (via accum. impairment or direct write-down — FA-IMP-2). Indicators reviewed at period end — **not automated guessing** |
| Revaluation | **Not recommended for pilot.** Prefer IAS 16 **cost model**. Revaluation model needs policy, frequency, surplus equity account — **FA-REV-1 open / discourage** |
| Disposal — sale | Clear gross + accum.; recognize cash/AR; residual to gain/loss |
| Disposal — loss / write-off / theft | Clear gross + accum.; loss to P&L; police/insurance docs as attachments; insurance recovery separately to other income when received |

### 3.6 E — Reporting

See §9.

---

## 4. Account mapping (proposed CoA — not finance-approved)

### 4.1 Existing / already proposed (ADR-012)

| Code | English | Type | Role |
|------|---------|------|------|
| **151100** | Furniture & Fixtures | `asset_fixed` | Gross |
| **151200** | Office Equipment & Computers | `asset_fixed` | Gross |
| **151300** | Vehicles | `asset_fixed` | Gross |
| **151400** | Tools & Site Equipment | `asset_fixed` | Gross |
| **151000** | Other / Unclassified Fixed Assets | `asset_fixed` | Residual catch-all |
| **152100–152400** | Accum. Dep. by class | `asset_fixed` (contra) | Accumulated depreciation |
| **619000** | Depreciation Expense | `expense_depreciation` | Periodic dep. |
| **611000** | Tools & Minor Equipment Expensed | `expense` | Below threshold / non-capex |
| **211000** | Trade Payables | `liability_payable` | Acquisition on credit |
| **101401 / 101200 / 101510** | Banks / cash | `asset_cash` | Cash purchase / sale proceeds |
| **121000** | Trade Receivables | `asset_receivable` | Sale on credit |
| **441000 / 641000** | FX Gain / Loss | income / expense | FX on foreign-currency bills/settlements |

### 4.2 NEW free codes proposed for asset P&L (add to CoA when approved)

| Code | English | Arabic (UI proposal) | Type | Purpose | Status |
|------|---------|----------------------|------|---------|--------|
| **451000** | Gain on Disposal of Fixed Assets | أرباح التخلص من أصول ثابتة | `income_other` | Sale proceeds > NBV | NEW (free) |
| **619100** | Loss on Disposal / Write-off of Fixed Assets | خسائر التخلص / شطب أصول ثابتة | `expense` | Sale/write-off below NBV | NEW (free) |
| **619200** | Impairment Loss — Fixed Assets | خسائر تدني قيمة أصول ثابتة | `expense` | IAS 36-style impairment | NEW (free) |

**Collision check:** `451000`, `619100`, `619200` are **not** in the verified 50-account inventory and are **not** reserved by prior CoA NEW proposals (619000/619500 exist in design; 450000 is Other Income — keep separate).

Optional later (not required for pilot): `152500` Accum. Impairment contra if finance prefers gross/accum presentation (FA-IMP-2).

### 4.3 Analytic expectations

| Event | Analytic |
|-------|----------|
| Capitalization (balance sheet gross) | Usually **No** (BS); optional project if construction WIP capitalizes to project asset — rare |
| Depreciation expense **619000** | **Optional → Yes for admin assets by Department**; project if asset is dedicated to a single project (FA-ANA-1) |
| Maintenance expense | **Yes** (dept ± project) per expense nature |
| Disposal gain/loss | Optional Admin dept; avoid project unless project-owned asset |
| Impairment | Same as depreciation policy |

---

## 5. Accounting treatment & illustrative examples

Amounts are **illustrative USD** for training. Not live postings. IAS references are **management principles**, not a claim of Syrian legal compliance.

### 5.1 Capitalization via vendor bill (IT laptop)

**Facts:** Cost $1,200 USD; category Office Equipment; capitalize full amount; AP.

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 151200 Office Equipment & Computers | 1,200 | | — |
| 211000 Trade Payables | | 1,200 | — |

**Payment later:** Dr 211000 / Cr 101401.

**Financial statements:** BS fixed assets ↑; liabilities ↑ until paid. No P&L until depreciation.

**SYP bill example:** Bill in SYP; company currency amount = USD at bill rate; store original currency/rate on asset for audit. Subsequent AP payment FX → **441000/641000** (WF-ACC-016); **do not** revise historical capitalized USD cost for payment-date FX (cost model).

### 5.2 Cash purchase below threshold (expense)

**Facts:** $80 tool; below FA-CAP-1 threshold.

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 611000 Tools & Minor Equipment Expensed | 80 | | Dept (optional) |
| 101510 Cash — SYP (USD books) | | 80 | — |

No asset record (or optional “tracked non-capital” list — out of scope).

### 5.3 Directly attributable costs added to asset

**Facts:** Machine 151400 $5,000 + installation $400 on separate bill.

| Account | Dr | Cr |
|---------|----|----|
| 151400 Tools & Site Equipment | 5,400 | |
| 211000 Trade Payables | | 5,400 |

Asset acquisition cost = **5,400**. Depreciate from combined cost.

### 5.4 Straight-line depreciation

**Facts:** Cost $12,000; residual $0; life 36 months; monthly.

Monthly dep. = 12,000 / 36 = **$333.33** (final period adjusts cents).

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 619000 Depreciation Expense | 333.33 | | Architecture dept 100% |
| 152200 Accum. Dep. — Equipment | | 333.33 | — |

**After 12 months:** Accum = 4,000; NBV = 8,000.  
**P&L:** operating expense. **BS:** gross 12,000 − accum 4,000 = NBV 8,000.

### 5.5 Change in estimate (prospective)

**Facts:** After 12 months, remaining life revised from 24 to 36 months; residual still 0; NBV 8,000.

New monthly = 8,000 / 36 ≈ **222.22**. Future schedule only; past posted periods unchanged.

### 5.6 Improvement (capital expenditure)

**Facts:** Vehicle NBV exists; engine overhaul meeting capitalization criteria $2,000.

| Account | Dr | Cr |
|---------|----|----|
| 151300 Vehicles | 2,000 | |
| 211000 Trade Payables | | 2,000 |

Increase depreciable base; optionally extend remaining life (policy). Regenerate **future** dep. lines.

### 5.7 Impairment (IAS 36 concept)

**Facts:** Equipment NBV $4,000; recoverable amount assessed $2,500; impairment $1,500.

| Account | Dr | Cr |
|---------|----|----|
| 619200 Impairment Loss — Fixed Assets | 1,500 | |
| 152200 Accum. Dep. — Equipment *(or accum. impairment)* | | 1,500 |

Thereafter depreciate revised NBV over remaining life. **Tax deductibility of impairment = FA-TAX-1 / FA-IMP-1 — open.**

### 5.8 Disposal — sale above NBV

**Facts:** Gross 10,000; Accum 7,000; NBV 3,000; sold for 3,500 cash USD.

| Account | Dr | Cr |
|---------|----|----|
| 101401 Bank — USD | 3,500 | |
| 152200 Accum. Dep. — Equipment | 7,000 | |
| 151200 Office Equipment | | 10,000 |
| 451000 Gain on Disposal of Fixed Assets | | 500 |

### 5.9 Disposal — write-off / loss

**Facts:** Gross 10,000; Accum 7,000; NBV 3,000; stolen; no insurance yet.

| Account | Dr | Cr |
|---------|----|----|
| 152200 Accum. Dep. — Equipment | 7,000 | |
| 619100 Loss on Disposal / Write-off | 3,000 | |
| 151200 Office Equipment | | 10,000 |

Later insurance receipt → Dr bank / Cr **450000** Other Income (or dedicated recovery account if finance adds one).

### 5.10 Multi-currency note

| Topic | Treatment |
|-------|-----------|
| Books | Always USD company currency |
| Capitalized cost | USD amount on the capitalization move |
| Asset form | Show `currency_id`, `acquisition_amount_currency`, `exchange_rate` for audit |
| Depreciation | Always in USD |
| Sale in SYP | Receipt in SYP; USD on move; gain/loss in USD vs NBV |

### 5.11 IAS vs Syrian statutory (explicit split)

| Topic | International principle (reference) | Syrian statutory / tax |
|-------|-------------------------------------|-------------------------|
| Recognition & measurement | IAS 16 | Local law / chart presentation — **accountant** |
| Depreciation method/life | IAS 16 useful life judgment | Tax lives/rates — **do not invent** (FA-LIFE-1) |
| Impairment | IAS 36 | Local allowance rules — **open** |
| Revaluation | IAS 16 revaluation model optional | Often restricted — **discourage for pilot** |
| Dual books | Management vs tax depreciation | If required later — separate tax schedule flag (**FA-TAXBOOK-1**), not assumed |

---

## 6. Workflows (index)

| ID | Title | Status | Path |
|----|-------|--------|------|
| **WF-ACC-010** | Asset capitalization & depreciation (umbrella) | design (custom) | This doc |
| **WF-ACC-010-A** | Register & capitalize from bill / opening | design | §3.2–3.3, §5.1 |
| **WF-ACC-010-B** | Periodic depreciation run | design | §3.4, §5.4 |
| **WF-ACC-010-C** | Assignment & transfer | design | §3.5 |
| **WF-ACC-010-D** | Improvement / additional capex | design | §5.6 |
| **WF-ACC-010-E** | Impairment | design | §5.7 |
| **WF-ACC-010-F** | Disposal / sale / write-off | design | §5.8–5.9 |

Detail also mirrored in [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md).

### 6.1 Actors & SoD

| Step | Actor | Must not also be |
|------|-------|------------------|
| Create / draft asset | Accountant / Procurement | — |
| Approve capitalization | Finance Controller / Accounting Manager | Same as sole preparer above threshold |
| Post depreciation batch | Accountant | — |
| Approve disposal / impairment / write-off | Controller | Sole requestor of write-off |
| Custody confirmation | Employee / Admin | — |

---

## 7. Proposed data model (design — not implemented)

### 7.1 New models (`daftar_asset_management`)

| Model | Kind | Purpose |
|-------|------|---------|
| `daftar.asset.category` | New | Name, sequence code, default gross/accum/expense accounts, default life months, residual %, method, analytic defaults |
| `daftar.asset` | New | Register header — identity, cost, NBV computes, status, custody, links |
| `daftar.asset.depreciation.line` | New | Schedule lines; link to posted `account.move` |
| `daftar.asset.event` | New (optional) | Assignment, transfer, maintenance, impairment, disposal log |
| `daftar.asset.location` | New (optional) | Physical locations (Office HQ, Site X, Warehouse) — prefer over inventing stock locations |
| `daftar.asset.depreciate.wizard` | Transient | Period depreciation run (date to, journal, preview) |
| `daftar.asset.dispose.wizard` | Transient | Sale/write-off parameters → generate JE |
| `daftar.asset.transfer.wizard` | Transient | Location/employee/analytic change |

### 7.2 Key fields on `daftar.asset` (design)

| Field | Type | Notes |
|-------|------|-------|
| `name` | Char | Description |
| `asset_number` | Char | Unique; from sequence; readonly after register |
| `category_id` | Many2one `daftar.asset.category` | Required |
| `serial_number` | Char | Optional |
| `company_id` | Many2one | Required |
| `currency_id` | Many2one | Transaction currency |
| `acquisition_date` | Date | Purchase / acquisition |
| `date_start_depreciation` | Date | Dep start |
| `original_value` | Monetary (company) | Capitalized cost USD |
| `salvage_value` | Monetary | Residual |
| `method` | Selection | `linear` (default); optional others if FA-METH-1 |
| `method_number` / `method_period` | Integer | Life in months (preferred) |
| `book_value` | Monetary computed | NBV |
| `value_residual` | Monetary computed | Amount still depreciable |
| `state` | Selection | See §3.1 |
| `employee_id` | Many2one `hr.employee` | Custodian |
| `location_id` | Many2one / Char | Physical location |
| `analytic_distribution` | JSON (mixin) | Default for dep. expense |
| `account_asset_id` | Many2one `account.account` | Gross |
| `account_depreciation_id` | Many2one | Accum |
| `account_depreciation_expense_id` | Many2one | Expense |
| `invoice_id` / `invoice_line_ids` | Links | Source bill(s) |
| `depreciation_line_ids` | One2many | Schedule |
| `move_ids` | Many2many / One2many | Related accounting moves |
| `parent_id` / `child_ids` | Optional | Component / improvement link |

### 7.3 Inherit / reuse (no fork)

| Model | Use |
|-------|-----|
| `account.move` / `account.move.line` | All capitalization, dep, impairment, disposal entries |
| `account.account` | Types `asset_fixed`, `expense_depreciation` |
| `account.journal` | Dedicated “Miscellaneous / Depreciation” journal recommended |
| `ir.sequence` | Asset numbers |
| `ir.attachment` + `mail.thread` | Documents & audit |
| `analytic.mixin` | Distribution on asset / dep lines |
| `hr.employee` | Custodian |
| `res.currency` / rates | FX display |

**Do not** create a parallel GL. **Do not** depend on Enterprise `account_asset`.

### 7.4 Relationship sketch

```text
daftar.asset.category ──defaults──► account.account (gross / accum / expense)
daftar.asset ──category_id──► daftar.asset.category
daftar.asset ──employee_id──► hr.employee
daftar.asset ──location_id──► daftar.asset.location
daftar.asset ──► account.move (capitalization, dep, disposal)
daftar.asset.depreciation.line ──move_id──► account.move
account.move (in_invoice) ──wizard──► daftar.asset
daftar.asset ──analytic_distribution──► account.analytic.line (via dep expense move lines)
```

### 7.5 Computed amounts & constraints (design)

- `book_value = original_value - sum(posted depreciation) - sum(impairments)` (formula refined if gross/accum presentation differs).
- Block depreciation if `state` in terminal set or period already posted.
- Block disposal if unposted draft dep lines exist (post or cancel first).
- Unique `(company_id, asset_number)`.
- `original_value > 0` when registering; `salvage_value < original_value`.
- Period lock: respect Odoo tax lock / fiscal lock dates on moves (WF-ACC-017 / W-LOCK-1).

---

## 8. Proposed UI and menus

| Menu (under Accounting) | Action |
|-------------------------|--------|
| Accounting → Assets → Assets | `daftar.asset` list/kanban/form |
| Accounting → Assets → Asset Categories | `daftar.asset.category` |
| Accounting → Assets → Locations | `daftar.asset.location` (if used) |
| Accounting → Assets → Depreciation Lines | Schedule list (filter draft/posted) |
| Accounting → Assets → Run Depreciation | Wizard |
| Accounting → Assets → Reporting | Register / NBV / assignments (see §9) |

**Asset form tabs (proposed):** Main; Depreciation; Accounting; Custody & Location; History/Events; Attachments.

**Bill integration:** smart button or action “Create Asset” on posted vendor bill lines that use `asset_fixed` accounts.

**No Enterprise Apps menu dependency.**

---

## 9. Reporting requirements

| Report | Content | Path |
|--------|---------|------|
| Asset register | Number, category, cost, accum, NBV, status, location, custodian, dates | Custom (`daftar_asset_management`) |
| Depreciation schedule | Per asset / period; draft vs posted; batch id | Custom |
| Acquisitions | Assets capitalized in period; linked bills | Custom + bill links |
| Disposals | Disposals in period; proceeds; gain/loss | Custom |
| NBV by category | Gross, accum, NBV, impairment | Custom pivot |
| Assets by employee | Custodian assignments | Custom |
| Assets by department / location | Via analytic / location master | Custom |
| GL reconciliation | Sum of register NBV vs GL 151xxx−152xxx (and impairment) | Controller checklist + custom wizard later |
| Legal BS fixed-asset note | Presentation | Later `daftar_account_reports` |

---

## 10. Security and approval rules

| Group (proposed) | Rights |
|------------------|--------|
| `group_daftar_asset_user` | Create/edit draft assets; run dep preview; see own custody assets |
| `group_daftar_asset_manager` | Approve register; post depreciation; transfer; categories |
| `group_daftar_asset_controller` | Approve disposal/impairment/write-off; unlock estimate changes; full reports |

Map to existing `group_account_user` / `group_account_manager` where practical; do not grant asset write-off without controller policy.

| Control | Rule |
|---------|------|
| SoD | Approver ≠ preparer above threshold |
| Posting | Only posted moves affect NBV |
| Reverse | Depreciation reverse requires reason + manager |
| Attachments | Required for disposal/write-off evidence (policy FA-DOC-1) |
| Record rules | Multi-company ready (`company_id`); single company first |

---

## 11. Implementation architecture (later — not this task)

### 11.1 Proposed module

| Item | Value |
|------|-------|
| Technical name | `daftar_asset_management` |
| Depends | `account`, `analytic`, `mail`; soft/optional `hr` for custodian |
| Does **not** depend on | `daftar_account_base`, Enterprise `account_asset`, `account_reports` |
| Related | CoA accounts must exist; analytic plans for dep distribution; later reports pack |

### 11.2 Scheduled action

- Cron: “Daftar Post Draft Depreciation” or “Generate monthly depreciation lines” — frequency monthly; creates draft moves or posts per company setting (FA-AUTO-1).
- Safeguards: skip locked periods; skip disposed; idempotent per asset/period; email/activity on failures.

### 11.3 Posting & reconciliation controls

1. Preview batch totals before post.  
2. One move per asset per period **or** one consolidated move with analytic lines — **FA-POST-1** (recommend **per asset** for audit clarity in pilot).  
3. Month-end: register NBV ↔ GL trial balance for 151/152/619.  
4. No deletion of posted dep lines — reverse only.

### 11.4 Error handling

| Error | Handling |
|-------|----------|
| Missing accounts on category | Block register/post with clear ValidationError |
| Double post same period | Unique constraint asset+period posted |
| Negative NBV | Block; force review |
| Bill already linked to asset | Warn / prevent duplicate capitalization |
| Currency missing rate | Block company amount compute |
| Cron failure mid-batch | Partial post OK if each move atomic; report failed assets |

### 11.5 Audit trail

- `mail.thread` + tracking on cost, life, residual, state, accounts, custodian.  
- Link all `account.move` ids on asset.  
- Event log for transfers/disposals.  
- Attachments retained after disposal (archive asset, do not scrub).

---

## 12. Native vs custom feature matrix

| Capability | Native Community | Custom? | Module / config |
|------------|------------------|---------|-----------------|
| `asset_fixed` / `expense_depreciation` account types | **Yes** | No | `account` |
| Manual JE / bill to FA accounts | **Yes** | No | `account` |
| Asset register & numbering | **No** | **Yes** | `daftar_asset_management` |
| Categories & default accounts | **No** | **Yes** | same |
| Depreciation schedule & cron | **No** | **Yes** | same |
| Assignment / transfer / disposal wizards | **No** | **Yes** | same |
| Impairment / estimate change UX | **No** | **Yes** | same |
| Analytic on dep expense | **Yes** (on moves) | Thin defaults on asset | `analytic` + custom |
| Legal BS/P&L FA presentation | Partial engine only | **Yes** later | `daftar_account_reports` |
| Enterprise Assets | ENT absent | Do not use | — |
| Capex threshold enforcement | **No** | **Yes** (policy) | custom validation |
| Tax depreciation dual book | **No** | Later optional | FA-TAXBOOK-1 |

---

## 13. Test and acceptance criteria (for future implementation)

### 13.1 Unit / model tests

1. Sequence uniqueness per company.  
2. NBV compute after posted dep lines.  
3. Cannot post dep twice for same period.  
4. Straight-line amounts sum to (cost − residual) within rounding.  
5. State machine transitions (e.g. no dep from `draft`).  
6. Salvage ≥ cost rejected.

### 13.2 Integration tests

1. Vendor bill → create asset → cost matches bill line company amount.  
2. Run depreciation wizard → `account.move` posted balanced; analytic lines created when distribution set.  
3. SYP bill capitalization → USD original_value; asset stores rate.  
4. Improvement increases cost and future dep.  
5. Sale disposal clears gross/accum; posts gain **451000**.  
6. Write-off posts loss **619100**; asset terminal state.  
7. Impairment posts **619200**; subsequent dep uses revised NBV.  
8. Period lock blocks dep post.  
9. Register NBV sum reconciles to GL for sample set.

### 13.3 Acceptance (UAT)

| # | Criterion |
|---|-----------|
| A1 | Finance can list all in-use assets with NBV |
| A2 | Month-end dep batch posts without manual JE typing |
| A3 | Custodian and location visible; transfer history available |
| A4 | Disposal produces correct gain/loss vs NBV |
| A5 | Below-threshold purchase can be forced to expense without asset |
| A6 | Specs updated; no dependency on `daftar_account_base` |

---

## 14. Open financial / legal decisions

| ID | Topic | Options | Recommendation |
|----|-------|---------|----------------|
| **ADR-014** | Adopt this asset/depreciation design | Accept / edit / reject | Accept as **working design**; **not** final policy approval |
| **C-FA-1** | Asset categories & default lives | Four classes as CoA / simplify | Keep four classes; lives TBD by accountant |
| **FA-LIFE-1** | Useful lives & residuals per category | Accountant/tax adviser defined | **Mandatory before go-live** — do not invent |
| **FA-CAP-1** | Capitalization threshold (USD) | e.g. policy amount / none | Finance sets; enforce in module when set |
| **FA-METH-1** | Allow non-linear methods | Linear only / linear+DB | **Linear only** for pilot |
| **FA-FREQ-1** | Depreciation frequency | Monthly / quarterly / annual | **Monthly** |
| **FA-ANA-1** | Analytic on depreciation | Dept mandatory / optional / project rules | Dept **optional→recommended** for admin assets |
| **FA-REV-1** | Revaluation model | Cost only / revaluation | **Cost model only** for pilot |
| **FA-IMP-1** | Impairment policy & frequency | Annual review / ad hoc | Annual indicator review; accountant confirms local rules |
| **FA-IMP-2** | Impairment presentation | Credit accum. dep. / separate contra | Credit class accum. dep. for pilot simplicity |
| **FA-TAX-1** | Tax treatment of dep/impairment/capital allowances | Syrian adviser | Open — no rates invented |
| **FA-TAXBOOK-1** | Separate tax depreciation book | No / yes later | **No** for pilot |
| **FA-COMP-1** | Component accounting | Rare / systematic | Rare; only material components |
| **FA-POST-1** | One JE per asset vs consolidated batch | Per asset / consolidated | **Per asset** for pilot audit |
| **FA-AUTO-1** | Auto-post vs draft-then-review | Auto / draft | **Draft then Controllerview** for first 3 months |
| **FA-DOC-1** | Mandatory attachments on disposal | Yes / no | **Yes** |
| **FA-OPEN-1** | Opening balances migration | Per-asset opening JE / aggregated | Per-asset when register built |
| **FA-GL-NEW** | Approve NEW accounts 451000 / 619100 / 619200 | Accept / alternate codes | Accept if free at cutover |
| CoA / ADR-012 | Overall chart approval | — | Still **NOT finance-approved** |

**This document does not mark accounting policies as finally approved.**

---

## 15. Implementation prerequisites & dependencies

1. Finance approves CoA FA accounts (**151xxx / 152xxx / 619000**) and NEW **451000 / 619100 / 619200**.  
2. Configure USD company currency + SYP rates (ADR-008 / KI-010).  
3. Accountant access path resolved (KI-005) so misc/dep journals are usable.  
4. Analytic Departments plan available if FA-ANA-1 requires dept on dep (ADR-009).  
5. Policy decisions: FA-CAP-1, FA-LIFE-1, FA-FREQ-1, FA-AUTO-1.  
6. Scaffold `daftar_asset_management` only after Phase 1 approvals — roadmap Phase 6.  
7. Prefer implementing after analytic seed + CoA load; reports pack can follow.  
8. **Never** restore `daftar_account_base`.  
9. Do not install or vendor Enterprise Accounting Assets.

---

## 16. Document history

| Date | Change |
|------|--------|
| 2026-11-26 | Initial design: asset lifecycle, IAS-aware accounting examples, Community gap analysis (no `account_asset`), proposed `daftar_asset_management` data model/UI/security/tests, NEW CoA codes 451000/619100/619200, open FA-* decisions. Documentation only; **not** finance/legal-approved. |
