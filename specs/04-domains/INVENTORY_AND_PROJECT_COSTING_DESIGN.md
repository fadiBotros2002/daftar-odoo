# Inventory Management & Project Cost Accounting Design — Daftar

**Status**: `design` proposal — **NOT finance/legal-approved**  
**Date**: 2026-11-26  
**Scope**: Documentation only. No modules, no database changes, no restore of `daftar_account_base`.  
**Company**: Daftar (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community `account` + `analytic` + (when installed) `stock` / `stock_account` / `purchase` / `purchase_stock` / `project` / bridges  
**Related**: [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md), [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md), [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md), [ASSET_MANAGEMENT_DESIGN.md](ASSET_MANAGEMENT_DESIGN.md), [ADVANCES_AND_PREPAYMENTS_DESIGN.md](ADVANCES_AND_PREPAYMENTS_DESIGN.md), [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md), [DECISIONS.md](../02-decisions/DECISIONS.md) (ADR-008/009/010/011/012/015)

### Principles (preserved)

1. Prefer **native** Community stock, purchase, project, and analytic engines; custom only for proven gaps (profitability pack, WIP helpers, budget vs actual, Daftar SOP enforcement).
2. Departments and projects remain **flexible analytic dimensions** (ADR-009); do not encode them in GL product accounts.
3. Working CoA = **Preserve + Add** (ADR-012). Inventory/WIP use **existing** **110100 / 110200 / 110500** until C-NUM-1; direct costs use NEW **511xxx**.
4. Distinguish **source availability** from **runtime install** on `odoo_20` (verified 2026-11-26: stock/purchase/project family **uninstalled**).
5. Do **not** assume Enterprise inventory valuation UX, project profitability dashboard, or `account_budget`.
6. Do **not** invent Syrian statutory valuation rules, tax rates, or construction-contract revenue methods (C-REV-1 / INV-TAX-1 remain open).
7. Never restore `daftar_account_base` (ADR-010).

---

## 1. Architecture and scope

### 1.1 Goals

| Goal | Description |
|------|-------------|
| Inventory ops | Product masters, multi-warehouse receipts/deliveries/transfers/returns/adjustments/scrap |
| Valuation | Community-supported costing + GL reconciliation in **USD** |
| Project materials | Issue stock to projects with quantity, unit cost, analytic traceability; returns |
| Project cost accounting | Direct materials, labor, subcontractors, rentals, travel/site, overhead; commitments vs actual; budget vs actual; optional WIP; billing/margin |
| Dual-posting control | Prevent double-counting the same cost in stock valuation **and** vendor bill expense **and** analytic |

### 1.2 Non-goals (this design)

- Implementing/installing modules or changing the DB
- Manufacturing MRP as a required pilot path (`mrp` exists in source but **out of pilot** unless approved — INV-MRP-1)
- Enterprise project update profitability UI
- Full IFRS 15 % of completion automation without finance choice (C-REV-1)
- Restoring `daftar_account_base`

### 1.3 Layered architecture

```text
┌─ Reporting / margin / WIP helpers ─┐  optional thin custom: daftar_project_costing
│  (+ later daftar_budget_management,  │  (+ daftar_account_reports for legal BS/P&L)
│   daftar_account_reports)            │
├─ Analytic profitability items ─────┤  account.analytic.line (native)
├─ GL double-entry ──────────────────┤  account.move (native)
├─ Stock valuation ──────────────────┤  stock_account (native; Odoo 20 move-value model)
├─ Warehouse operations ─────────────┤  stock (native)
├─ Procurement ──────────────────────┤  purchase + purchase_stock (native)
└─ Project masters ──────────────────┘  project + bridges (native; KI-012)
```

**Rule:** Never rebuild `stock.move`, valuation engines, `account.move`, or `account.analytic.*`.

---

## 2. Odoo 20 Community capability analysis (source + runtime)

**Verification date**: 2026-11-26  
**Source**: `addons/` in this workspace  
**Runtime DB `odoo_20`**: read-only module-state query (documentation only)

### 2.1 Module existence vs install

| Module | In Community source? | Depends (summary) | State on `odoo_20` |
|--------|----------------------|-------------------|--------------------|
| `account` | Yes | — | **installed** (50 accounts) |
| `analytic` | Yes | — | **installed** (implied with account/project design) |
| `stock` | Yes | `product`, barcodes, digest | **uninstalled** |
| `stock_account` | Yes | `stock`, `account` (`auto_install`) | **uninstalled** |
| `purchase` | Yes | `account` | **uninstalled** |
| `purchase_stock` | Yes | `stock_account`, `purchase` (`auto_install`) | **uninstalled** |
| `project` | Yes | `analytic`, mail, … | **uninstalled** (KI-012) |
| `project_account` | Yes | `account`, `project` (`auto_install`) | **uninstalled** |
| `project_purchase` | Yes | `purchase`, `project_account` (`auto_install`) | **uninstalled** |
| `project_stock` | Yes | `stock`, `project` (`auto_install`) | **uninstalled** |
| `project_stock_account` | Yes | `stock_account`, `project_stock` (`auto_install`) | **uninstalled** |
| `hr_timesheet` | Yes | `hr`, `analytic`, `project`, `uom` | **uninstalled** |
| `stock_landed_costs` | Yes (LGPL Community) | stock_account family | **uninstalled** |
| `mrp` / `mrp_account` | Yes | — | **uninstalled** (pilot optional) |
| `account_budget` / project profitability ENT | **Absent** | — | N/A |

### 2.2 Inventory valuation — Odoo 20 Community facts

| Topic | Community fact | Evidence |
|-------|----------------|----------|
| Costing methods | **standard**, **average (AVCO)**, **fifo** | `product.category.property_cost_method`; FIFO added in `stock_account` |
| Valuation modes | **periodic** (at closing) and **perpetual / real_time** (at invoicing) | `property_valuation`; company `inventory_valuation` |
| Default | Category data defaults often **periodic** + **standard** | `stock_account` data XML |
| Valuation layers model | **`stock.valuation.layer` absent** in Odoo 20 this tree | Redesign: value on `stock.move` (`value`, `remaining_qty`/`remaining_value`); history via `product.value` |
| When stock JE created | Only if product `valuation=real_time` **and** location has `valuation_account_id` (loss/production counterpart) | `stock.move._should_create_account_move` |
| Perpetual AP/AR path | Vendor bill lines for storables → stock valuation account; customer invoice COGS when anglo-saxon | `stock_account` + `purchase_stock` / sale paths |
| Periodic path | Closing via `res.company.action_close_stock_valuation` / cron | `account` + `stock_account` extensions |
| Anglo-Saxon flag | `res.company.anglo_saxon_accounting` | Price differences on bills when perpetual |
| Multi-currency | Valuation in **company currency (USD)**; PO/bill FX converted into move value | `purchase_stock` helpers |
| Analytic on stock move | **No** stored `analytic_distribution` on `stock.move` by default; `_get_analytic_distribution()` returns `{}` | `stock_account/models/stock_move.py` |
| Project analytic from picking | **Yes** when `project_stock_account` installed, picking has `project_id`, and picking type `analytic_costs=True` | Creates `account.analytic.line` from move value |
| `project_account` profitability | Manifest claims sections; **Community code only opens Analytic Items** | KI-013 |

### 2.3 Product model note (Odoo 20)

| Concept | Field |
|---------|-------|
| Goods vs service | `product.template.type`: `consu` (Goods), `service` |
| Track inventory (stockable) | `is_storable` on goods |
| Consumable (not tracked) | Goods with `is_storable=False` |
| Fixed assets | Not a product type — capitalize via bills/`daftar_asset_management` (ADR-014); optional service/goods products for purchasing only |

---

## 3. Inventory lifecycle

### 3.1 A — Product and material master data

| Class | Odoo setup | Valuation | Typical Daftar use |
|-------|------------|-----------|------------------|
| Stockable materials | Goods + `is_storable=True` | Category cost method + valuation mode | Cement, cable, hardware held in warehouse |
| Consumables (untracked) | Goods + `is_storable=False` | No qty tracking; expense on bill or issue policy | Small site consumables |
| Services | `type=service` | No stock; expense/revenue on bill/invoice | Subcontract, design fees, rentals |
| Fixed assets | Purchase as goods/service → **capitalize** (not inventory asset long-term) | Capex policy FA-CAP-1 | Laptops, tools above threshold → `daftar_asset_management` |

**Masters to configure (native):**

- Units of measure (`uom.uom`) and category conversions  
- Product categories with: income/expense/stock valuation accounts, cost method, valuation mode  
- Supplier info on `product.supplierinfo` (price, delay) — informational for PO  
- Company inventory valuation / period / anglo-saxon settings  

**Recommended pilot defaults (pending INV-* approval):**

| Setting | Recommendation | Open ID |
|---------|----------------|---------|
| Cost method | **AVCO** for bulk materials; **standard** only if price list stable | INV-COST-1 |
| Valuation mode | **Periodic** for pilot simplicity **or** **Perpetual** if finance wants continuous BS inventory | INV-VAL-1 |
| Anglo-Saxon | Align with perpetual COGS needs; confirm with accountant | INV-AS-1 |

### 3.2 B — Warehouse operations

| Operation | Native model | Notes |
|-----------|--------------|-------|
| Warehouses / locations | `stock.warehouse`, `stock.location` | Multi-warehouse supported |
| Receipt (vendor → stock) | `stock.picking` incoming from PO | `purchase_stock` |
| Delivery (stock → customer) | Outgoing picking | Sales path if used |
| Internal transfer | Internal picking | Between warehouses/locations |
| Return | Return picking / credit flows | Vendor return or project return |
| Adjustment | Inventory adjustment on quants | Requires rights; loss location |
| Scrap / damage | `stock.scrap` → inventory loss location | Set loss account when perpetual |

**Project-linked picking:** `stock.picking.project_id` (`project_stock`). Enable **Analytic Costs** on the operation type used for **project issues** (`project_stock_account`).

### 3.3 C — Inventory valuation & GL reconciliation

| Topic | Design |
|-------|--------|
| USD books | All stock values in company currency |
| SYP purchases | PO/bill in SYP; move value / bill company amount in USD at document rate |
| Price differences | Perpetual + anglo-saxon: bill vs receipt value differences posted per Community logic; periodic: absorb in closing variation |
| Landed costs | Optional Community `stock_landed_costs` after INV-LAND-1 |
| Reconciliation | Period-end: inventory valuation report / product value vs GL **110100** (and variation **110200** on closing); investigate variances before close |

**Important Odoo 20 nuance:** Do not document “valuation layers” as the primary model — use **stock move values** + **product value** history. Older Odoo 16/17 layer language is obsolete here.

### 3.4 D — Project material consumption

#### Path 1 — Stock then issue (recommended when materials are warehoused)

1. PO → receipt into warehouse (inventory asset / valued stock).  
2. Internal/outgoing picking **to project consumption** (project on picking; `analytic_costs` on type).  
3. Analytic cost = move value (qty × unit cost) → `account.analytic.line` on Project (± Department via project plans).  
4. GL expense recognition depends on INV-VAL-1 / location accounts (see §5).

#### Path 2 — Buy direct to project (no warehouse)

1. PO with `project_id`; lines get `analytic_distribution` from project (`project_purchase`).  
2. Product as non-storable goods or service, **or** dropship.  
3. Vendor bill posts expense **511000** (or nature account) **with analytic** — cost recognized at bill.  
4. **Do not** also create a stock issue for the same qty.

#### Path 3 — Expense report / site purchase

- `hr_expense` or vendor bill with analytic (WF-ACC-008/014) — no stock move.

#### Double-costing prevention (mandatory SOP)

| Forbidden | Why |
|-----------|-----|
| Bill expense **511000** + later stock issue analytic for same delivery | Double project cost |
| Analytic on bill **and** `analytic_costs` picking for same goods without offsetting | Double analytic |
| Capitalize to **151xxx** and also expense to project | Capex vs project opex conflict |

| Allowed | Pattern |
|---------|---------|
| Receive to stock (BS) then issue with analytic_costs | One economic consumption event |
| Bill direct with analytic, never stock | One recognition event |
| Supplier advance **112000** then bill application | Advance design ADR-013; expense/analytic at recognition |

#### Returns from project

- Return picking project → warehouse: reverses qty; analytic reversal when `analytic_costs` path supports reverse moves (verify in UAT).  
- If materials permanently unused and sold/scrap: separate delivery/scrap with correct accounts.

#### Traceability

| Link | Native |
|------|--------|
| Stock move → picking → `project_id` | `project_stock` |
| Stock move → `analytic_account_line_ids` | `stock_account` + `project_stock_account` |
| Bill line → `analytic_distribution` → analytic lines on post | `account` / `purchase` |
| PO → `project_id` | `project_purchase` |

---

## 4. Project cost accounting lifecycle

### 4.1 Cost categories → CoA / analytic

| Cost nature | Typical GL (proposed) | Analytic | Source document |
|-------------|----------------------|----------|-----------------|
| Direct materials (from stock) | Per INV-VAL-1 (see §5.3) | Project **Yes** via picking | Stock picking issue |
| Direct materials (direct buy) | **511000** | Project **Yes** on bill | Vendor bill |
| Direct labor (timesheet) | Optional later payroll GL; analytic **amount** from hourly cost | Project **Yes** | `hr_timesheet` → analytic line |
| Direct labor (payroll bridge) | **512000** when `daftar_payroll_accounting` exists | Project/Dept | Future |
| Subcontractors | **513000** | Project **Yes** | Vendor bill |
| Equipment rentals | **514000** (or dedicated later) | Project **Yes** | Vendor bill / service PO |
| Travel & site expenses | **514000** / expense products | Project **Yes** | `hr_expense` / bill |
| Shared overhead | **612000** etc. | Dept split; project only if allocated | WF-ANA-005 |
| Depreciation of project-dedicated assets | **619000** | Optional project (FA-ANA-1) | Asset module |

### 4.2 Conceptual distinctions (critical)

| Concept | Meaning | Typical timing |
|---------|---------|----------------|
| **Procurement** | Commit to buy (PO) | No GL (unless accrual policy) |
| **Inventory movement** | Qty/location change (`stock.move`) | Always logistics; valuation optional |
| **Expense recognition** | P&L debit (or COGS) | Bill post, issue+accounts, closing, or expense sheet |
| **WIP capitalization** | Hold contract costs on **110500** until recognition | Only if C-REV-1 chooses WIP/% completion |
| **Revenue recognition** | Credit **411–413** / clear **212000** advances | Invoice-based pilot vs % completion — **open** |
| **Analytic profitability** | Management margin on `account.analytic.line` | When analytic lines exist — **not** the same as posted GL net income alone |

**Verified:** Material consumption does **not** automatically create analytic entries unless `project_stock_account` conditions are met **or** cost is on a posted bill/expense/timesheet with distribution.

### 4.3 Commitments vs actuals

| Measure | Source | GL? |
|---------|--------|-----|
| Purchase commitment | Open PO lines (qty/price not yet billed) | **No** (native PO) |
| Actual cost | Posted bills, valued issues, timesheets, expenses | Yes / analytic yes |
| Budget | Planned amounts per project/analytic | Custom `daftar_budget_management` (ENT `account_budget` absent) — [BUDGET_MANAGEMENT_DESIGN.md](BUDGET_MANAGEMENT_DESIGN.md), ADR-017 |

### 4.4 WIP, advances, billing, margin

| Topic | Design stance |
|-------|---------------|
| WIP **110500** | Reserved; use only if finance adopts capitalization policy (C-REV-1). Pilot recommendation remains **invoice-based** revenue without WIP unless approved. |
| Clearing **519000** | Optional companion for COR release — REVIEW |
| Customer advances **212000** | Native DP (ADR-013 / WF-ACC-019) |
| Progress billing | Customer invoices on project analytic (WF-ACC-002); % completion rules **not invented** |
| Margin | Revenue analytic − cost analytic (materials, labor, subcon, expenses, allocated OH) — report via custom pack |

### 4.5 Is `daftar_project_costing` necessary?

| Need | Native enough? | Custom? |
|------|----------------|---------|
| Warehousing & valuation | **Yes** (`stock`/`stock_account`) | No |
| PO ↔ project analytic | **Yes** (`project_purchase`) | No |
| Issue to project analytic | **Yes** if `project_stock_account` + config | SOP / defaults helper optional |
| Timesheet labor analytic | **Yes** (`hr_timesheet`) | GL labor later |
| Analytic Items list | **Yes** (`project_account`) | No |
| Project profitability / margin dashboard | **No** (KI-013) | **Yes** — thin |
| Budget vs actual | **No** | **`daftar_budget_management`** (separate) |
| WIP capitalize/release wizards | **No** | **Yes** only if C-REV-1 requires |
| Double-costing hard block | Partial | Soft validation / warnings useful |

**Decision (proposed ADR-015):** Introduce a **thin** `daftar_project_costing` module **after** native stack is installed and piloted — scope = project cost sheet / margin views, optional WIP helpers, configuration defaults (e.g. suggest `analytic_costs` on issue types), and tests/docs. **Do not** reimplement stock or analytic engines. If finance accepts Analytic Items + spreadsheets for pilot margin, defer the module.

---

## 5. Accounting treatment (illustrative USD)

Amounts are training examples. **Not** live postings. **Not** finance-approved.  
**EXISTING** = code in verified 50-account inventory. **NEW** = proposed free CoA code.

### Account map used below

| Code | Name | Status | Role |
|------|------|--------|------|
| **110100** | Inventory Valuation | EXISTING-RENAME REVIEW | Stock asset |
| **110200** | Inventory Variation | EXISTING-RENAME REVIEW | Periodic closing / variation |
| **110500** | Project Work in Progress | EXISTING-RENAME | Optional WIP asset |
| **211000** | Trade Payables | EXISTING | AP |
| **121000** | Trade Receivables | EXISTING | AR |
| **101401** | Bank — USD | EXISTING-RENAME | Payment |
| **412000** | Construction Contract Revenue | NEW | Progress billing example |
| **212000** | Customer Prepayments / Deferred Revenue | EXISTING-RENAME | Advances |
| **511000** | Direct Project Materials | NEW | Materials expense / COR |
| **512000** | Direct Project Labor | NEW | Labor (when GL used) |
| **513000** | Subcontractor Costs | NEW | Subcon |
| **514000** | Other Direct Project Costs | NEW | Travel, rentals, etc. |
| **519000** | WIP / Cost of Revenue Clearing | NEW / REVIEW | Optional |
| **441000 / 641000** | FX Gain / Loss | EXISTING | FX |
| **511500** | Inventory Adjustments & Scrap | **NEW free (proposed)** | Shrinkage/scrap expense |

Policy still open: C-INV-1 (keep inventory accounts), INV-VAL-1, C-REV-1, INV-SCRAP-1 (approve **511500** or reuse another expense).

---

### 5.1 Inventory purchase (PO commitment)

**No journal entry** on PO confirm (commitment only).

### 5.2 Receipt and valuation

#### A) Periodic valuation (pilot-friendly)

Receipt updates qty and move **value** in USD; **no** automatic stock JE on normal receipt.

At period close (simplified illustration — exact Community closing shape follows `action_close_stock_valuation`):

| Account | Dr | Cr |
|---------|----|----|
| 110100 Inventory | 10,000 | |
| 110200 Inventory Variation | | 10,000 |

*(Closing mechanics may combine purchases/variation differently under continental vs anglo settings — finance must confirm INV-VAL-1 / INV-AS-1 before training users on a single template.)*

#### B) Perpetual (at invoicing) — bill after/with receipt

When vendor bill posts for storable product under real-time valuation, Community routes product line to **stock valuation** (not P&L expense):

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 110100 Inventory | 10,000 | | — |
| 211000 Trade Payables | | 10,000 | — |

### 5.3 Materials issued to a project

**Facts:** Issue materials cost $2,000 to Project P1 / Construction dept.  
**Analytic:** Created on picking validate if `analytic_costs` + `project_id` (−$2,000 analytic).

#### GL option I — Perpetual with consumption/loss location account = **511000**

| Account | Dr | Cr | Analytic on AML / AAL |
|---------|----|----|------------------------|
| 511000 Direct Project Materials | 2,000 | | Project + Dept |
| 110100 Inventory | | 2,000 | — |

#### GL option II — Periodic

Qty leaves stock; GL inventory true-up at closing; **analytic still posts** from `project_stock_account` for management costing. Finance must accept analytic-leading vs GL timing differences (**INV-ANA-1**).

### 5.4 Materials returned from a project

Reverse of §5.3 (qty back; analytic reversal; GL reverse if perpetual consumption JE existed):

| Account | Dr | Cr |
|---------|----|----|
| 110100 Inventory | 500 | |
| 511000 Direct Project Materials | | 500 |

### 5.5 Inventory adjustment / scrap

**Facts:** Scrap damaged stock $300; loss account **511500** on inventory location; perpetual.

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 511500 Inventory Adjustments & Scrap | 300 | | Optional Admin / project if attributable |
| 110100 Inventory | | 300 | — |

### 5.6 Direct subcontractor vendor bill

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 513000 Subcontractor Costs | 4,000 | | Project + Construction |
| 211000 Trade Payables | | 4,000 | — |

### 5.7 Project labor cost

#### A) Timesheet only (native Community)

- Creates **analytic** cost: amount = −(hours × employee hourly cost).  
- **No** GL payroll entry from `hr_timesheet` alone.

#### B) When payroll GL bridge exists (future)

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 512000 Direct Project Labor | 1,200 | | Project + Dept |
| 230000 Salaries Payable *(or clearing)* | | 1,200 | — |

Prefer **Pay-Split** with remaining admin on **630000** so total expense = payroll cost (see [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), ADR-016). Until then: optional manual misc JE with Controller approval — do not invent statutory payroll.

### 5.8 WIP capitalization, release, cost recognition

**Only if C-REV-1 adopts WIP** (otherwise skip; invoice-based pilot).

Illustrative capitalize site costs into WIP:

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 110500 Project WIP | 8,000 | | Project |
| 511000 / 513000 / … | | 8,000 | (clear P&L or reclass) |

Release / recognize cost of revenue when revenue recognized (method TBD — **not invented**):

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 519000 or COR account | 8,000 | | Project |
| 110500 Project WIP | | 8,000 | Project |

### 5.9 Customer progress billing and revenue

**Invoice-based pilot (recommended until C-REV-1 decided):**

| Account | Dr | Cr | Analytic |
|---------|----|----|----------|
| 121000 Trade Receivables | 20,000 | | — |
| 412000 Construction Contract Revenue | | 20,000 | Project + Construction |

With prior customer advance **212000** $5,000 applied — follow WF-ACC-019 (net AR $15,000; clear liability).

**% of completion** journal shapes require finance/legal method choice — **out of scope to prescribe**.

### 5.10 Multi-currency purchase and FX

**Facts:** SYP bill for materials; company amount $1,000 at bill rate; paid later when USD equivalent of payment is $980.

Bill (perpetual stock or expense per path):

| Account | Dr | Cr |
|---------|----|----|
| 110100 or 511000 | 1,000 | |
| 211000 | | 1,000 |

Payment / reconcile FX (illustrative):

| Account | Dr | Cr |
|---------|----|----|
| 211000 | 1,000 | |
| 101200 Bank SYP (USD books) | | 980 |
| 441000 FX Gain | | 20 |

Stock **historical USD value** from bill/receipt is not rewritten by payment-date FX (cost model).

### 5.11 Impact on financial statements (summary)

| Event | BS | P&L | Analytic |
|-------|----|-----|----------|
| PO confirm | — | — | — |
| Receipt periodic | qty only until close | — | — |
| Bill perpetual storable | Inventory ↑ AP ↑ | — | usually no |
| Issue to project (opt I) | Inventory ↓ | Materials expense | Project cost |
| Subcon bill | AP ↑ | Subcon expense | Project cost |
| Timesheet | — | — (no GL) | Project labor cost |
| Customer invoice | AR ↑ | Revenue | Project revenue |
| WIP (if used) | WIP ↔ P&L reclass | timing change | Project |

---

## 6. Proposed integration (stock ↔ accounting ↔ analytic)

```text
purchase.order.project_id
        │
        ▼
purchase.order.line.analytic_distribution ──on bill post──► account.analytic.line
        │
        ▼
stock.picking (receipt) ──► stock.move.value (USD)
        │
        ▼
stock.picking.project_id + picking_type.analytic_costs
        │
        ▼
stock.move._create_analytic_move() ──► account.analytic.line (project plans)
        │
        ├─ (optional) account.move valuation/consumption JE ──► GL 110100 / 511000 / 511500
        │
hr.expense / account.move (in_invoice) analytic_distribution ──► analytic + GL
hr_timesheet ──► account.analytic.line (labor, no GL)
```

**Department flexibility:** Project’s native plan columns (`x_plan{id}_id`) supply department in `_get_analytic_distribution()` when set (ADR-009).

---

## 7. Native vs custom capability matrix

| Capability | Native Community | Custom? | Module / notes |
|------------|------------------|---------|----------------|
| Warehouses, pickings, transfers, scrap | **Yes** | No | `stock` |
| AVCO / FIFO / standard; periodic / perpetual | **Yes** | No | `stock_account` |
| PO, receipts, bills | **Yes** | No | `purchase`, `purchase_stock` |
| PO project + analytic defaults | **Yes** | No | `project_purchase` |
| Picking project + analytic costs | **Yes** | Config | `project_stock_account` |
| Timesheet analytic labor | **Yes** | No GL | `hr_timesheet` |
| Analytic Items on project | **Yes** | No | `project_account` |
| Project profitability dashboard | **No** | **Yes** thin | `daftar_project_costing` |
| Budget vs actual | **No** (ENT absent) | **Yes** | `daftar_budget_management` |
| WIP capitalize/release UX | **No** | Optional | `daftar_project_costing` if C-REV-1 |
| Legal BS inventory / WIP notes | Partial | **Yes** | `daftar_account_reports` |
| Double-costing hard stop | **No** | Optional warnings | thin custom / SOP |
| Landed costs | **Yes** optional | No | `stock_landed_costs` |
| Enterprise Accounting inventory | ENT absent | Do not use | — |

---

## 8. Workflows (index)

| ID | Title | Status | Path |
|----|-------|--------|------|
| **WF-PUR-001** | Project-linked PR → RFQ → PO | design (native) | §3, §4 |
| **WF-INV-001** | Receive to stock / project location | design (native) | §3.2–3.3 |
| **WF-INV-002** | Issue materials to project | design (native + config) | §3.4 |
| **WF-INV-003** | Returns, adjustments, scrap | design (native) | §3.2, §5.5 |
| **WF-INV-004** | Period inventory valuation close & GL reconcile | design (native) | §3.3 |
| **WF-PROJ-004** | Project costing vs budget / margin | design (mixed) | §4; custom reports |
| **WF-PROJ-005** | WIP capitalize & release (optional) | design (policy-gated) | §5.8 |
| Cross | WF-ACC-001/002/014/016/019, WF-ANA-005 | existing | bills, revenue, OH, FX, advances |

---

## 9. Reporting requirements

| Report | Content | Path |
|--------|---------|------|
| On-hand & inventory value | Qty, USD value by warehouse/product | Native stock / stock_account |
| Inventory vs GL | 110100 (± 110200) reconciliation | Controller checklist + native value reports |
| Project material issues | Qty, unit cost, total, picking, analytic | Native moves + analytic; custom cost sheet |
| Project cost sheet | Materials, labor, subcon, expenses, OH allocated | **`daftar_project_costing`** |
| Commitments vs actual | Open PO vs billed/issued | Native PO + custom merge |
| Budget vs actual | By project/analytic | `daftar_budget_management` |
| Margin / profitability | Revenue − costs analytic | Custom (not Community `project_account`) |
| WIP aging | Open 110500 by project | Custom if WIP used |
| Legal statements | Inventory & WIP presentation | `daftar_account_reports` |

---

## 10. Security and approval controls

| Area | Control |
|------|---------|
| Inventory adjust / scrap | Restricted group; dual control above threshold (INV-ADJ-1) |
| Issue to project | Warehouse user; project required on issue picking type (config) |
| Vendor bill project costs | Accountant posts; analytic mandatory where applicability requires (D4) |
| WIP journals | Controller only |
| Period valuation close | Accounting Manager; lock dates (W-LOCK-1) |
| SoD | PO requestor ≠ sole bill poster for material thresholds (align W-APPR-1) |

Proposed groups lean on native `stock` / `purchase` / `account` / `project` groups; custom groups only inside `daftar_project_costing` for WIP/margin publish.

---

## 11. Data models and relationships

### 11.1 Native (reuse — do not fork)

| Model | Role |
|-------|------|
| `product.template` / `product.product` | Masters; `type`, `is_storable`, cost method |
| `product.category` | Valuation & account defaults |
| `stock.warehouse` / `stock.location` / `stock.picking` / `stock.move` / `stock.quant` / `stock.scrap` | Logistics |
| `stock.move` value fields / `product.value` | Valuation (Odoo 20) |
| `purchase.order` / `.line` | Procurement; `project_id`; analytic mixin |
| `account.move` / `.line` | GL |
| `account.analytic.*` | Plans, accounts, lines, distribution |
| `project.project` | `account_id` + plan columns |
| `hr.expense` / `account.analytic.line` (timesheet) | Expenses / labor analytic |

### 11.2 Custom proposed (`daftar_project_costing`) — only if justified after pilot

| Model | Kind | Purpose |
|-------|------|---------|
| `daftar.project.cost.report` | Transient / SQL view | Cost sheet / margin wizard |
| `daftar.project.wip.move` | Optional New | WIP capitalize/release header linking projects ↔ moves |
| Config settings | Inherit `res.config.settings` | Defaults: issue picking types with analytic_costs; WIP journal |

**No** custom stock move engine. **No** parallel valuation tables.

### 11.3 Relationship sketch

```text
project.project ──account_id──► analytic.account (Project Plan)
purchase.order ──project_id──► project.project
stock.picking ──project_id──► project.project
stock.move ──analytic_account_line_ids──► account.analytic.line
account.move.line ──analytic_distribution──► account.analytic.line
hr.analytic.line (timesheet) ──project_id──► project.project
```

---

## 12. Implementation prerequisites

1. Finance decides **C-INV-1** (activate inventory accounts) and **INV-VAL-1** / **INV-COST-1** / **INV-AS-1**.  
2. Approve CoA direct-cost NEW accounts **511000–514000** (+ optional **511500**, **519000**).  
3. Stakeholder accepts **Project app** install (KI-012 / D8) — required for native project↔stock↔purchase bridges.  
4. Install/configure (future task): `stock`, `stock_account`, `purchase`, `purchase_stock`, `project`, auto bridges, optionally `hr_timesheet`, `stock_landed_costs`.  
5. USD/SYP rates and accountant access (KI-010 / KI-005).  
6. Analytic Departments plan seeded (`daftar_analytic_accounting` design).  
7. SOP for Path 1 vs Path 2 materials (anti double-cost).  
8. C-REV-1 before any WIP automation.  
9. Only then consider coding `daftar_project_costing`.  
10. Never restore `daftar_account_base`; never depend on Enterprise Accounting/Budget.

---

## 13. Test and acceptance criteria (future)

### 13.1 Unit / integration (native stack)

1. AVCO receipt + issue computes expected move value.  
2. Periodic close posts balancing valuation entry; GL **110100** reconciles to on-hand value within tolerance.  
3. Perpetual bill for storable debits **110100** not P&L.  
4. PO with project_id defaults analytic on lines → bill AALs.  
5. Issue picking with `analytic_costs` creates AAL; without flag does **not**.  
6. Direct bill Path 2 expenses **511000** with analytic; no stock qty.  
7. SYP PO/bill stores USD company amounts; payment FX to **441000/641000**.  
8. Timesheet creates analytic labor without GL.  
9. Return from project reverses qty (± analytic as designed).

### 13.2 Custom module tests (when built)

1. Cost sheet totals = sum of analytic cost natures for project.  
2. Margin = revenue analytic − cost analytic.  
3. WIP wizard posts balanced **110500** moves only when policy enabled.  
4. Warning when bill already analytic-expensed product also issued with analytic_costs (if implemented).

### 13.3 UAT acceptance

| # | Criterion |
|---|-----------|
| U1 | Warehouse can receive PO and issue to named project |
| U2 | Finance reconciles inventory GL to stock value at month-end |
| U3 | PM sees project material + subcon + labor costs without double count |
| U4 | SYP purchase reflects correctly in USD books |
| U5 | Specs updated; no `daftar_account_base`; no Enterprise dependency |

---

## 14. Open financial / legal decisions

| ID | Topic | Options | Recommendation |
|----|-------|---------|----------------|
| **ADR-015** | Adopt this inventory & project costing design | Accept / edit / reject | Accept as working design; **not** final approval |
| **C-INV-1** | Activate inventory accounts / process | Keep **110100/110200** / archive | **Keep & configure** when stock go-live approved (revise prior “archive until” lean) |
| **INV-VAL-1** | Periodic vs perpetual | Periodic / perpetual | **Periodic** for short pilot **or** perpetual if BS inventory required continuously — finance chooses |
| **INV-COST-1** | Cost method | AVCO / FIFO / standard | **AVCO** for site materials |
| **INV-AS-1** | Anglo-Saxon accounting | On / off | Accountant confirms with INV-VAL-1 |
| **INV-ANA-1** | Accept analytic cost before GL under periodic | Yes / force perpetual for project issues | Document explicitly in training |
| **INV-LAND-1** | Landed costs module | Install / defer | Defer until import freight common |
| **INV-MRP-1** | Manufacturing | Out of pilot / enable | **Out of pilot** |
| **INV-SCRAP-1** | Scrap expense account | NEW **511500** / reuse 514000/611000 | Prefer **511500** |
| **INV-ADJ-1** | Adjustment approval threshold | Policy amount | Finance sets |
| **C-REV-1** | Revenue / WIP method | Invoice-based / % completion / WIP | **Invoice-based pilot**; reserve **110500/519000** |
| **PC-MOD-1** | Build `daftar_project_costing` now vs after native pilot | After pilot / now | **After native pilot** |
| **PC-LAB-1** | Labor GL timing | Timesheet analytic only / payroll bridge | Analytic only until payroll; then **Pay-Split** per [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) (ADR-016) — do not double-count |
| KI-012 / D8 | Install Project app | Yes / analytic-only projects | **Yes** required for this design’s native bridges |
| CoA / ADR-012 | Chart approval | — | Still **NOT finance-approved** |

**This document does not mark valuation, tax, or revenue recognition policies as approved.**

---

## 15. Document history

| Date | Change |
|------|--------|
| 2026-11-26 | Initial design: inventory lifecycle, Odoo 20 valuation model (no SVL), project material paths, costing distinctions, illustrative journals, native vs thin `daftar_project_costing`, open INV/C-REV decisions. Source + runtime install verification. Documentation only; **not** finance/legal-approved. |
