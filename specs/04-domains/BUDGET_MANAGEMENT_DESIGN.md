# Budget Management & Financial Controls Design — Daftar

**Status**: `design` proposal — **NOT finance/legal-approved**  
**Date**: 2026-11-26  
**Scope**: Documentation only. No modules, no database changes, no restore of `daftar_account_base`.  
**Company**: Daftar (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community `account` + `analytic` (+ purchase / stock / project / HR when installed)  
**Related**: [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md), [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md), [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](INVENTORY_AND_PROJECT_COSTING_DESIGN.md), [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), [ASSET_MANAGEMENT_DESIGN.md](ASSET_MANAGEMENT_DESIGN.md), [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md), [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md), [ACCOUNTING_FEATURE_MATRIX.md](../03-accounting/ACCOUNTING_FEATURE_MATRIX.md), [DECISIONS.md](../02-decisions/DECISIONS.md) (ADR-008/009/010/011/012/015/016/017)

### Principles (preserved)

1. Prefer **native** Community engines for GL (`account.move`), analytic actuals, purchase amounts, and stock/project bridges; build custom **only** for budget planning, commitment/control math, and approval matrices missing from Community.
2. Do **not** assume Enterprise `account_budget` / Budget Management — **absent** from this Odoo 20 Community tree (source-verified 2026-11-26). Settings expose only an `upgrade_boolean` upsell.
3. **Budgets are planning/control records**, not GL journal entries. Native GL remains the source of truth for accounting balances.
4. Departments and projects stay on **analytic** dimensions (ADR-009); do not encode org structure in budget GL codes.
5. Prevent **double counting** across PO → receipt → vendor bill → payment → project analytic costing (align with ADR-015 Path 1/2).
6. Working CoA is **Preserve + Add** (ADR-012) — **not finance-approved**. Budget categories map to proposed expense/asset accounts when approved.
7. Never restore `daftar_account_base` (ADR-010). No Enterprise Approvals / Accounting subscription dependency.
8. Distinguish **management budgeting policy** from **Syrian statutory / tax rules** — do not invent legal appropriation or tax-budget requirements.

---

## 1. Business requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| BR-BUD-01 | Annual company operating and capital budgets in USD reporting | Must |
| BR-BUD-02 | Department budgets linked to Departments analytic plan | Must |
| BR-BUD-03 | Project budgets linked to Project Plan analytic / `project.project` | Must |
| BR-BUD-04 | Budget periods (fiscal year / quarters / months) and controlled revisions | Must |
| BR-BUD-05 | Multi-level budget lines and categories (opex vs capex; materials/labor/subcon/OH) | Must |
| BR-BUD-06 | Track original, revised, and current approved amounts | Must |
| BR-BUD-07 | Lifecycle: draft → submit → approve → activate → revise → close | Must |
| BR-BUD-08 | Multi-currency line input (USD/SYP) with company-currency (USD) control totals | Must |
| BR-BUD-09 | Compute actual, commitment, received-not-billed, reserved, available, variance, FAC | Must |
| BR-BUD-10 | Configurable soft (warn) vs hard (block) spending controls on PO / bill / expense | Must |
| BR-BUD-11 | Over-budget exception approval with audit trail | Must |
| BR-BUD-12 | Segregation of duties (prepare ≠ approve ≠ activate; exception ≠ requestor) | Must |
| BR-BUD-13 | Period-end budget reconciliation vs posted analytic / GL | Must |
| BR-BUD-14 | Budget owner responsibilities and dept/project access restrictions | Must |
| BR-BUD-15 | Reports: budget vs actual, commitment aging, revision history, exception log | Must |

**Out of scope for pilot module (unless later approved):** cash-flow forecasting engine; statutory appropriation accounting; Enterprise Budget UI clone; OCA `account_budget_oca` as a hard dependency (evaluate later — BUD-OCA-1); automatic board-pack dashboards (later `daftar_financial_dashboard`).

---

## 2. Odoo 20 Community capability analysis (source-verified)

**Verification date**: 2026-11-26  
**Tree**: `addons/` + `odoo/addons/` under this workspace.  
**Install note**: Distinguish **SOURCE PRESENT** from **currently installed** on `odoo_20`.

### 2.1 Dedicated budget modules

| Check | Result | Evidence |
|-------|--------|----------|
| Module `account_budget` | **Absent** (Enterprise) | No addon directory; Community settings use `module_account_budget` + `upgrade_boolean` |
| Module `project_account_budget` | **Absent** | Demo comments only in `addons/project/data/project_demo.xml` |
| Models `crossovered.budget*` / budget lines | **Absent** | No Community budget models |
| `account.report` `filter_budgets` | **Present (stub)** | Hook for Enterprise reports; no Community consumer |
| OCA `account_budget_oca` | **Not in this tree** | External; v20 migration not assumed (BUD-OCA-1) |

### 2.2 What Community *does* provide (actuals / ops — not budgets)

| Capability | SOURCE | Typical install on `odoo_20` | Notes |
|------------|--------|------------------------------|-------|
| Analytic plans / accounts / lines | Yes (`analytic`) | **Installed** (project baseline) | AAL `amount` in **company currency** (USD) |
| Analytic distribution on moves | Yes (`account` + mixin) | Installed with `account` | Actuals created on **post** via `_create_analytic_lines` |
| Project ↔ Project Plan analytic | Yes (`project`) | **Uninstalled** (KI-012) | `account_id`, `analytic_account_balance` (actuals) |
| Project allocated **hours** | Yes (`hr_timesheet`) | **Uninstalled** | Time budget only — **not** money |
| Purchase PO amounts + analytic on lines | Yes (`purchase`) | **Uninstalled** | Commitment data; **no** AAL on PO confirm |
| PO two-step amount approval | Yes (`po_double_validation`) | When purchase installed | Simple threshold — **not** a matrix |
| Stock receipt / issue valuation | Yes (`stock_account`) | **Uninstalled** | No SVL in Odoo 20; move values |
| Project material analytic on issue | Yes (`project_stock_account`) | **Uninstalled** | Only if `analytic_costs` configured |
| Expense product×job limits | Yes (`hr_expense`) | **Uninstalled** | Per-product caps — not budgets |
| Multi-currency USD/SYP | Yes (`base` + `account`) | Policy ADR-008; runtime UNVERIFIED (KI-010) | AML `balance` = company currency |

### 2.3 Native vs custom summary

| Capability | Path |
|------------|------|
| Planned budget amounts, periods, revisions, states | **Custom** `daftar_budget_management` |
| Budget vs actual / commitment / available | **Custom** (reads native sources) |
| Soft/hard spend control + exception approvals | **Custom** (hooks PO/bill/expense) |
| Analytic / GL actuals | **Native** |
| Open PO commitment amounts | **Native** PO fields (no encumbrance GL) |
| Received-not-billed operational qty | **Native** `qty_received` / `qty_invoiced` |
| Legal BS/P&L presentation of budget | Later reports — budgets stay off GL |
| Enterprise / OCA budget apps | **Do not depend** unless BUD-OCA-1 accepts |

**Conclusion:** Community supports **actual** cost tracking and **operational** PO open amounts. It does **not** provide monetary budgets, encumbrance accounting, or multi-level budget controls. Feature matrix budgets row remains CUSTOM.

---

## 3. Budgeting workflows

### 3.1 Budget scopes

| Scope | Owner (typical) | Analytic binding | Notes |
|-------|-----------------|------------------|-------|
| **Company annual** | CFO / Controller | Optional rollup only | Master envelope; may allocate to dept/project child budgets |
| **Department** | Department budget owner | Departments plan analytic account | Operating overhead, admin payroll, shared costs |
| **Project** | Project manager + Finance | Project Plan analytic (`project.project.account_id`) | Construction / AE / IT jobs |
| **Operating (opex)** | Flag on budget / lines | Expense GL categories | Consumed via P&L actuals |
| **Capital (capex)** | Flag on budget / lines | Asset / capex categories (**151xxx**) | Consumed via capitalization / asset acquisition — **not** double-counted as opex |

A single fiscal **budget set** may contain company + department + project documents, or finance may keep company as parent with linked children (BUD-HIER-1).

### 3.2 Periods

| Concept | Design |
|---------|--------|
| Fiscal year | Align with `res.company` fiscal year / accounting dates when configured |
| Budget period | Header `date_from` / `date_to` (annual default; optional quarterly/monthly child periods) |
| Control period | Spend checks use document date ∈ active budget period (BUD-PERIOD-1) |
| Closed period | No new activations; revisions blocked except Controller reopen (audit) |

### 3.3 Status model (proposed)

```text
draft → submitted → approved → active ⇄ under_revision → active
                              ↓
                            closed
                              ↓
                         cancelled (pre-active only)
```

| Status | Meaning | GL impact |
|--------|---------|-----------|
| `draft` | Preparation by budget owner / finance analyst | None |
| `submitted` | Awaiting approval | None |
| `approved` | Formally approved; not yet controlling spend | None |
| `active` | Controls apply; amounts = **current approved** | None |
| `under_revision` | Revision draft in progress; policy chooses whether old limits still control (BUD-REV-CTRL-1) | None |
| `closed` | Period ended; read-only; used for variance archive | None |
| `cancelled` | Abandoned before activation | None |

**Approval of a budget never posts an `account.move`.**

### 3.4 Amount versions

| Field (conceptual) | Meaning |
|--------------------|---------|
| **Original** | First approved total / line amounts (immutable after first approve) |
| **Revised** | Sum of approved revision deltas (or last revision pack) |
| **Current approved** | Amount used for controls = original ± all approved revisions |

Each revision creates an audited revision record (who/when/why/attachments) before updating current approved.

### 3.5 Multi-level lines & categories

Proposed hierarchy:

```text
Budget (header: scope, period, currency reporting = USD)
  └── Budget line (category, analytic project and/or department, GL account domain)
        └── optional sub-lines (phase / cost type) — BUD-DEPTH-1
```

| Category examples (management — not statutory) | Typical CoA map (proposed, unapproved) | Analytic |
|------------------------------------------------|------------------------------------------|----------|
| Direct materials | **511000** | Project (± dept) |
| Direct labor | **512000** | Project |
| Subcontractors | **513000** | Project |
| Other direct | **514000** | Project |
| Operating salaries | **630000** | Department |
| Benefits | **612100** | Department |
| Shared overhead pool | **612000** etc. | Department (allocate later WF-ANA-005) |
| Capex — furniture/IT/vehicles/tools | **1511–1514** | Dept or project per FA-ANA-1 |
| Depreciation (memo / funding only) | **619000** | Usually **not** a spend commitment — BUD-DEP-1 |

### 3.6 Multi-currency

| Rule | Design |
|------|--------|
| Reporting / control currency | **Company currency = USD** |
| Line entry currency | Allowed USD or SYP (and others if activated) |
| Storage | Store entered amount + currency + rate date; compute `amount_company` at entry/revision rate (BUD-FX-1) |
| Control checks | Always compare spend measures in **USD company currency** |
| SYP actuals | Use posted AML `balance` / AAL `amount` (already USD) — do not re-convert with today’s rate |
| Open PO in SYP | Convert outstanding using PO `currency_rate` / `amount_total_cc` pattern (native company-currency totals) |

### 3.7 End-to-end workflows

#### WF-BUD-001 — Create & activate annual / department / project budget

1. Budget owner creates draft header (scope, period, owner, analytic links).
2. Enter lines by category (USD and/or SYP); system stores company-currency equivalents.
3. Submit → Approver (Finance / Controller per matrix) reviews vs company envelope.
4. Approve → sets **original** = **current approved**.
5. Activate on/after period start → controls become live.
6. **Expected**: No journal entry; budget visible on reports; owners notified.

#### WF-BUD-002 — Budget revision

1. Owner requests revision (increase/decrease/reclass lines) with reason + attachment.
2. Status `under_revision`; revision lines drafted.
3. Approve revision → update **current approved**; append revision audit; restore `active`.
4. **Expected**: Original unchanged; variance reports show original vs current.

#### WF-BUD-003 — Controlled spend (PO / bill / expense)

1. User confirms PO or posts bill/expense with analytic distribution.
2. Control engine resolves matching active budget line(s) (analytic + category/GL domain).
3. Compute **available**; if breach → warn or block per config; exception workflow if allowed.
4. On success, operational document proceeds; budget measures refresh (computed, not posted).

#### WF-BUD-004 — Period close & reconciliation

1. Freeze new revisions (or require Controller).
2. Reconcile: sum of Actual (budget) vs sum of qualifying posted analytic/GL; investigate gaps (missing analytic, Path 1/2, payroll timing).
3. Close budget; archive variance and FAC snapshot.
4. Optional: seed next-year draft from current (BUD-ROLLOVER-1).

#### WF-BUD-005 — Over-budget exception

1. Blocking control refuses document.
2. Requestor opens exception (amount, justification, linked document).
3. Exception approver (≠ requestor) approves/rejects.
4. On approve, document may proceed within exception ceiling; exception logged forever.

---

## 4. Budget control calculations

All money figures below are in **company currency (USD)** unless noted.  
Measures are **computed from source documents** — they are not stored as GL.

### 4.1 Definitions (mutually exclusive layers)

| Measure | Symbol | Meaning |
|---------|--------|---------|
| Budget amount (current approved) | \(B\) | Control ceiling for the line/header |
| Actual posted expenses | \(A\) | Qualifying **posted** P&L (or capex capitalization) consumption |
| Outstanding purchase commitments | \(C\) | Ordered **not yet received** on open POs |
| Received but not yet billed | \(R\) | Received **not yet invoiced** on open POs |
| Reserved amounts | \(V\) | Soft holds (approved reservations / selected RFQs) — policy BUD-RES-1 |
| Available budget | \(Avail\) | Remaining controllable headroom |
| Variance | \(Var\) | Budget vs actual (and vs forecast) |
| Forecast at completion | \(FAC\) | Expected total cost at end of scope |

**Recommended available formula (anti double-count):**

\[
Avail = B - A - C - R - V
\]

Do **not** also subtract “open PO total” as a fifth layer: open PO = \(C + R +\) (portion already billed, which sits in \(A\) when billed/posted).

### 4.2 Source-of-truth table

| Measure | Source record(s) | Include when | Exclude / notes |
|---------|------------------|--------------|-----------------|
| **\(B\)** | `daftar.budget` / lines current approved | Budget `active` or per report | Draft/submitted do not control |
| **\(A\)** opex | Posted `account.move.line` with expense (or direct cost) accounts in category domain **and** analytic distribution matching line; equivalently sum qualifying `account.analytic.line` linked to those AMLs | `move.state == 'posted'`; date in period (BUD-ACT-DATE-1) | **Payments** (`account.payment`); AP/AR balance-sheet lines; draft bills; pure inventory asset receipts without P&L |
| **\(A\)** Path 1 materials | Analytic lines from project issue (`project_stock_account` when `analytic_costs`) **and/or** COR/expense AML on issue valuation — pick **one** policy (BUD-ACT-STK-1) | Done issue | Do not also count the supplier bill that capitalized inventory if Path 1 |
| **\(A\)** Path 2 materials | Posted vendor bill expense AML + analytic | Bill posted | Do not invent a stock issue actual |
| **\(A\)** payroll | Posted payroll `account.move` expense lines (**630000** / **512000** after Pay-Split) + analytic | Per ADR-016 | Do **not** use timesheet AAL monetary amount as a second GL actual (BUD-ACT-TS-1) |
| **\(A\)** expenses | Posted `hr.expense` → accounting move | Posted | Advance issuance (**111500**) is **not** expense (ADR-013) |
| **\(A\)** credit notes / returns | `in_refund` / return pickings reversing prior actual | Posted / done | Reduce \(A\) (negative consumption) |
| **\(A\)** capex | Capitalization to **151xxx** (asset module / bill to FA account) | Posted | Capex budget lines only; do not also hit opex \(A\) |
| **\(C\)** | `purchase.order.line` on PO `state in ('purchase','done')` | `(product_qty - qty_received) > 0` | Cancelled/RFQ drafts; fully received; apply `analytic_distribution` %; use company-currency unit value |
| **\(R\)** | Same POL | `(qty_received - qty_invoiced) > 0` | Credit notes reduce invoiced; returns reduce received |
| **\(V\)** | Custom reservation / optional RFQ | Reservation `active` | Must not overlap confirmed PO lines for same qty (release \(V\) when PO confirms → moves to \(C\)) |

### 4.3 Commitment & RNB formulas (per POL, then distribute)

Let \(q_o, q_r, q_i\) = ordered / received / invoiced qty.  
Let \(p_{cc}\) = unit price in company currency (from POL price × PO currency rate / native `price_subtotal` company conversion).  
Let \(d\%\) = analytic share for this budget line’s analytic keys.

\[
C_{pol} = \max(q_o - q_r,\, 0) \times p_{cc} \times d\%
\]

\[
R_{pol} = \max(q_r - q_i,\, 0) \times p_{cc} \times d\%
\]

Cancelled PO (`cancel`) → \(C=R=0\).  
Qty returns → decrease \(q_r\); vendor credit notes → decrease effective \(q_i\) / reverse \(A\).

### 4.4 Actual formula (analytic-preferred)

Preferred management actual for a budget line:

\[
A = \sum \text{AAL.amount (sign-normalized to cost)} \text{ matching analytic + date + category filter}
\]

With category filter either:

- via linked AML `account_id` ∈ budget category account domain, **or**
- via budget category tags on products/expense types (BUD-CAT-MAP-1).

**Sign convention:** Community expense AALs are typically negative amounts on cost; reports should present costs as positive consumption. Document conversion in implementation tests.

### 4.5 Variance & FAC

| Metric | Formula | Use |
|--------|---------|-----|
| Variance vs actual | \(Var_A = B - A\) | Period performance |
| Variance vs committed load | \(Var_L = B - (A+C+R+V)\) | Same as \(Avail\) |
| % spent | \(A / B\) | Dashboards |
| % loaded | \((A+C+R+V)/B\) | Control tightness |
| FAC (simple) | \(FAC = A + C + R + V + ETC\) | \(ETC\) = estimate to complete (manual or remaining plan) — BUD-FAC-1 |
| FAC variance | \(B - FAC\) | Overrun forecast |

### 4.6 Double-counting prevention matrix

| Event | \(C\) | \(R\) | \(A\) | Payment | Notes |
|-------|-------|-------|-------|---------|-------|
| PO confirm | ↑ | — | — | — | No GL |
| Partial receipt | ↓ | ↑ | — | — | Inventory asset may move; **not** project opex yet (Path 1) |
| Vendor bill for received qty | — | ↓ | ↑ (Path 2 / non-stock) or inventory/AP only (Path 1 stock bill) | — | Path 1: bill often hits inventory/GRNI — **opex \(A\) later on issue** |
| Project material issue (Path 1) | — | — | ↑ | — | Analytic/COR per ADR-015 |
| Vendor payment | — | — | — | BS only | **Never** in \(A\) |
| PO cancel | ↓ to 0 | ↓ to 0 | — | — | |
| Credit note / return | adj | adj | ↓ | — | |
| Payroll post | — | — | ↑ | later BS | |
| Timesheet save | — | — | **no** (money) | — | Hours only unless BUD-ACT-TS-1 changes |
| Budget approve/activate | — | — | — | — | **No GL** |

### 4.7 FX treatment

| Case | Treatment |
|------|-----------|
| SYP bill posted | \(A\) uses AML `balance` (USD at posting rate) |
| SYP open PO | \(C\)/\(R\) use PO company-currency amounts; refresh on rate change policy (BUD-FX-PO-1: freeze at confirm vs revalue — **open**) |
| Payment FX gain/loss **441000/641000** | **Not** budget consumption of the original category (separate FX lines / exclude) |
| Budget line entered in SYP | Convert to USD at revision/entry rate into `amount_company`; do not silently rewrite history when rates move |

---

## 5. Financial controls

### 5.1 Control modes

| Mode | Behavior |
|------|----------|
| **Off** | Compute & report only |
| **Warn** | Allow confirm/post; chatter + activity to owner |
| **Block** | Prevent confirm/post unless exception approved |

Configurable per company, budget scope, category, and document type (PO / bill / expense / misc entry / asset capitalize) — BUD-CTRL-1.

### 5.2 Approval matrices (proposed)

| Trigger | Levels (illustrative — amounts TBD finance) |
|---------|-----------------------------------------------|
| Budget submit | Owner → Department head → Controller (company envelope) |
| Revision > X% or > $Y | Extra CFO / Controller |
| Over-budget exception | Requestor → Budget owner → Controller (SoD) |
| Native PO two-step | Keep Community `po_double_validation` **in addition** to budget checks — not a replacement |

Amounts/thresholds are **placeholders until finance approves** (BUD-APPR-1).

### 5.3 Segregation of duties

| Role | May prepare | May approve budget | May activate | May approve exception | May close |
|------|-------------|--------------------|--------------|----------------------|-----------|
| Budget user / owner | Yes (own) | No | No | No | No |
| Budget manager | Yes | Limited | No | Limited | No |
| Controller / Finance | Yes | Yes | Yes | Yes | Yes |
| System admin | Config only | — | — | — | — |

Same user must not both request and approve the same exception (hard rule).

### 5.4 Audit trail

- mail.thread on budget, revision, exception
- Immutable revision snapshots (original values retained)
- Log control decisions (warn/block/override) with document reference
- Period-end reconciliation report stored or attachable

### 5.5 Access restrictions

| Rule | Design |
|------|--------|
| Department budgets | Record rules: users in owner group or linked dept analytic see own |
| Project budgets | Project members / budget followers + Finance see |
| Company budgets | Finance groups only |
| Analytic privacy | Align with analytic account rights; do not expose all projects to all PMs |

### 5.6 Budget owner responsibilities

1. Draft realistic lines; maintain analytic quality on spend docs.
2. Monitor \(Avail\) and FAC monthly.
3. Initiate revisions before hard blocks strand operations.
4. Clear exceptions with justification.
5. Sign period-end reconciliation with Accounting.

---

## 6. Accounting and analytics

### 6.1 Separation of concerns

```text
daftar.budget*  ──(controls/reads)──►  purchase.order.line (C, R)
                 │
                 ├──► account.move.line / account.analytic.line (A)
                 │
                 └──► NO account.move on approve/activate/revise
```

Native GL (`account.move`) remains authoritative for trial balance, BS, P&L. Budgets never create balancing journal items.

### 6.2 Mapping model (proposed)

| Budget artifact | Maps to |
|-----------------|---------|
| Budget category | Domain of `account.account` (+ optional product categories) |
| Department budget | Departments plan `account.analytic.account` |
| Project budget | Project Plan analytic / `project.project` |
| Commitment bridge | POL `analytic_distribution` keys ∩ budget analytic |
| Capex category | FA gross accounts **151xxx** / asset categories |

### 6.3 Illustrative examples (USD training — not finance-approved)

#### Example A — Budget approval (no GL)

- Project P-100 materials line \(B = 50{,}000\) activated.  
- **Journal**: none.

#### Example B — Purchase commitment

- PO confirmed SYP equivalent \(10{,}000\) USD, analytic 100% P-100 materials, nothing received.  
- \(C = 10{,}000\), \(R = 0\), \(A = 0\), \(Avail = 40{,}000\).  
- **Journal**: none.

#### Example C — Partial receipt & invoice (Path 2 service/subcon)

- Receive/bill not applicable as stock; bill posted \(4{,}000\) of \(10{,}000\).  
- Remaining open qty → \(C = 6{,}000\) (if no receipt concept) or adjust per service qty policy.  
- \(A = 4{,}000\).  
- **Journal**: Dr **513000** 4,000 / Cr **211000** 4,000 (+ analytic).

#### Example D — Path 1 stock: receipt then issue

- PO \(10{,}000\); receive all; bill posts to inventory (**110100**), not project expense.  
- After receipt before issue: \(C=0\), \(R=0\) once fully invoiced; **project \(A\) still 0**.  
- Issue \(6{,}000\) to project with analytic_costs: project \(A = 6{,}000\) (511000/COR per INV policy).  
- **Do not** also add the inventory bill into project budget actuals.

#### Example E — Budget consumption summary

- After D: \(B=50{,}000\), \(A=6{,}000\), \(C=0\), \(R=0\), \(Avail=44{,}000\).

#### Example F — PO cancellation

- Cancel remaining PO: \(C\to 0\). Prior posted \(A\) unchanged.

#### Example G — Credit note / return

- Credit note \(1{,}000\) on Path 2 bill: \(A \mathrel{-}= 1{,}000\).  
- Stock return before issue: restores inventory; project \(A\) unchanged if never issued.

#### Example H — Project budget revision

- Approve +$5,000 materials: original \(50{,}000\) retained; current \(B=55{,}000\). No GL.

#### Example I — Direct payroll & overhead

- Payroll posts Dr **630000** / Cr **230000**; Pay-Split moves project share to **512000** with project analytic → project labor \(A\) increases; department opex \(A\) decreases for that share (ADR-016).  
- Overhead allocation JE (WF-ANA-005) moves department cost analytic to projects → updates \(A\) on both budgets when categories include those accounts.  
- Timesheet-only AALs do not increase monetary \(A\) under default BUD-ACT-TS-1.

---

## 7. Architecture — `daftar_budget_management`

### 7.1 Why a custom module?

| Gap | Covered by native Community? |
|-----|------------------------------|
| Planned amounts / periods / revisions / states | No |
| Available / commitment / RNB / FAC | No (data sources exist; engine does not) |
| Warn/block controls + exceptions | No (only PO amount two-step + expense product limits) |
| Monetary project budgets | No (`allocated_hours` only) |
| Multi-level company/dept/project envelopes | No |

Custom module should **read** native PO/AML/AAL/stock bridges — **not** fork purchase, stock, or analytic engines.

### 7.2 Proposed dependencies

```text
daftar_budget_management
  depends: account, analytic, mail
  optional / soft: purchase, project, hr_expense, stock, daftar_analytic_accounting,
                    daftar_asset_management (capex hooks), daftar_payroll_accounting (labor actuals)
```

Do **not** depend on: `daftar_account_base`, Enterprise `account_budget`, Approvals app.

Suggested roadmap position: after analytic seed + purchase/project install pilot (Phase **7b**); controls on PO need `purchase` installed.

### 7.3 Proposed models

| Model | Kind | Purpose |
|-------|------|---------|
| `daftar.budget.type` / category | New | Opex/capex categories + GL domain |
| `daftar.budget` | New | Header: scope, period, owner, state, originals/current |
| `daftar.budget.line` | New | Lines: analytic, category, amounts, computed A/C/R/V/Avail |
| `daftar.budget.revision` (+ lines) | New | Revision packs + audit |
| `daftar.budget.reservation` | New (optional) | Soft \(V\) holds |
| `daftar.budget.exception` | New | Over-budget exception requests |
| `daftar.budget.control.config` | New / company settings | Warn/block matrices |
| Inherit `purchase.order` / `purchase.order.line` | Thin | Confirm-time budget check |
| Inherit `account.move` | Thin | Post-time check for bills/entries |
| Inherit `hr.expense` / sheets | Thin | Optional |
| Inherit `project.project` | Thin | Smart button to project budget |

### 7.4 Key fields (header / line — conceptual)

**Header:** `name`, `company_id`, `scope` (company/department/project), `budget_kind` (operating/capital/mixed), `date_from`, `date_to`, `analytic_account_id` / plan fields, `project_id`, `user_id` (owner), `state`, `amount_original`, `amount_current`, `currency_id` (company), revision_ids, company_envelope_id (optional parent).

**Line:** `category_id`, `account_ids` domain, analytic distribution keys, `amount_original`, `amount_current`, `input_currency_id`, `amount_currency`, `amount_company`, computed `actual_amount`, `commitment_amount`, `received_not_billed_amount`, `reserved_amount`, `available_amount`, `variance_amount`, `fac_amount`.

### 7.5 Security groups (proposed)

| Group | Rights |
|-------|--------|
| `group_daftar_budget_user` | Create/edit own drafts; see own budgets |
| `group_daftar_budget_manager` | Approve limited; see dept/project set |
| `group_daftar_budget_controller` | Approve/activate/close; configure controls; all exceptions |
| Record rules | By owner / project members / department membership |

### 7.6 UI / reports (proposed)

- Menus under Accounting → Budgets (or Finance Controllership)
- Budget form with line notebook, revision history, computed KPI box
- Exception and reservation lists
- Reports: Budget vs Actual, Commitment & RNB, Revision audit, Exception log, Period reconciliation
- Project form smart button “Budgets”

### 7.7 Integration points

| Module / engine | Integration |
|-----------------|-------------|
| `analytic` | Actuals; applicability still native |
| `purchase` | \(C\)/\(R\); confirm constraints |
| `stock` / bridges | Path 1 actuals timing |
| `daftar_project_costing` | Margin views may display \(B\) vs cost sheet — budgets remain this module |
| `daftar_asset_management` | Capex consumption events |
| `daftar_payroll_accounting` | Labor actuals after GL post |
| `daftar_account_reports` | Optional later columns — do not require Enterprise `filter_budgets` |

---

## 8. Acceptance criteria

### 8.1 Unit

- Available formula excludes double count of received-unbilled (tests with \(q_o,q_r,q_i\) permutations).
- Cancelled PO zeroes \(C\)/\(R\).
- Credit note reduces \(A\).
- Budget approve/activate creates **zero** `account.move`.
- SYP line entry stores USD `amount_company` at configured rate.
- SoD: same user cannot approve own exception.
- Capex line ignores opex AML; opex line ignores **151xxx** capitalization.

### 8.2 Integration

- PO confirm warn/block respects config and analytic distribution splits (e.g. 60/40 two projects).
- Path 1: inventory bill does not inflate project \(A\); issue does.
- Path 2: bill inflates project \(A\); no duplicate stock issue.
- Payroll Pay-Split updates labor \(A\) once.
- Payment register does not change \(A\).
- Revision changes \(B\) with original preserved.

### 8.3 UAT

| ID | Scenario | Pass |
|----|----------|------|
| UAT-BUD-01 | Activate department + project budgets for a fiscal year | Controls on; no GL |
| UAT-BUD-02 | SYP PO then USD reporting available correct | Avail matches finance spreadsheet |
| UAT-BUD-03 | Partial receipt + bill Path 2 | \(C\)/\(R\)/\(A\) move correctly |
| UAT-BUD-04 | Path 1 issue after GRN | Project actual only on issue |
| UAT-BUD-05 | Hard block + exception approve | Document proceeds; audit exists |
| UAT-BUD-06 | Revision + close + reconciliation | Sign-off packet complete |
| UAT-BUD-07 | PO cancel / credit note | Measures unwind |
| UAT-BUD-08 | Access: PM cannot see other dept company envelope detail | Record rules OK |

---

## 9. Open decisions (not finance-approved)

| ID | Topic | Options | Status |
|----|-------|---------|--------|
| BUD-HIER-1 | Company envelope vs independent budgets | Parent-child forced vs soft rollup reports | open |
| BUD-PERIOD-1 | Control date basis | Accounting date vs document date vs delivery date | open |
| BUD-DEPTH-1 | Sub-lines / phases | Header+lines only vs nested WBS | open |
| BUD-RES-1 | Reserved \(V\) | Off / RFQ / explicit reservation docs | open |
| BUD-CTRL-1 | Default warn vs block by doc type | Matrix TBD | open |
| BUD-APPR-1 | Amount thresholds / roles | Finance to set | open |
| BUD-REV-CTRL-1 | Controls during `under_revision` | Keep old \(B\) vs freeze spend | open |
| BUD-FX-1 | Budget entry rate | Rate on entry date vs period average | open |
| BUD-FX-PO-1 | Open PO revaluation | Freeze at confirm vs revalue with rates | open |
| BUD-ACT-DATE-1 | Actual cut-off | Move date vs period lock | open |
| BUD-ACT-STK-1 | Path 1 actual source | Issue AAL only vs COR AML only | open |
| BUD-ACT-TS-1 | Timesheet money in \(A\) | Exclude (default) vs include as estimate layer | **proposed default: exclude** |
| BUD-CAT-MAP-1 | Category mapping | GL domain vs product category vs both | open |
| BUD-FAC-1 | ETC method | Manual only vs % complete bridge | open |
| BUD-DEP-1 | Depreciation in budgets | Exclude / memo funding line | open |
| BUD-ROLLOVER-1 | Year rollover wizard | Yes/no pilot | open |
| BUD-OCA-1 | Consider OCA `account_budget_oca` | Build Daftar-native vs vendor/OCA base | **proposed: Daftar-native** (OCA lacks commitments/controls/SYP policy depth; v20 not assumed) |
| BUD-INSTALL-1 | Purchase/project install prerequisite | Block Phase 7b until KI-012 resolved | open |

---

## 10. Implementation blockers

1. CoA / category↔account maps **not finance-approved** (KI-004 / KI-015).
2. Analytic Departments plan not seeded; `daftar_analytic_accounting` not implemented (ADR-009).
3. `purchase` / `project` / stock bridges **uninstalled** on `odoo_20` (KI-012) — commitment and Path 1 actuals need them.
4. USD/SYP runtime rates UNVERIFIED (KI-010).
5. Open BUD-* policy items above.
6. Payroll/expense actuals depend on later modules / HR install (KI-019).
7. No custom module code until Phase 1 approvals explicitly green-light implementation.

---

## 11. Related documents

- Module spec: [modules/daftar_budget_management.md](../modules/daftar_budget_management.md)
- Inventory commitments: [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](INVENTORY_AND_PROJECT_COSTING_DESIGN.md) §4.3
- Analytic plans: [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md)
- ADR-017 (this design)

---

## 12. Change history

| Date | Change |
|------|--------|
| 2026-11-26 | Initial design proposal (documentation only); Community `account_budget` absence verified; formulas and controls drafted; **not** finance/legal-approved |
