# Decision and Blocker Register — Daftar Accounting

**Status**: living register — **updated 2026-11-28** (design closure A/B/C/D)  
**Scope**: Collects open decisions from ADRs, known issues, and domain designs.  
**Rules**: Do **not** mark unresolved items approved. Do **not** invent Syrian legal/tax rates. Do **not** restore `daftar_account_base`.  
**Design closure**: [DESIGN_CLOSURE_REPORT.md](../06-delivery/DESIGN_CLOSURE_REPORT.md) — **DESIGN COMPLETE**; Class A = none.

**Related**: [FINAL_SPEC_AUDIT.md](../06-delivery/FINAL_SPEC_AUDIT.md), [IMPLEMENTATION_BLUEPRINT.md](../06-delivery/IMPLEMENTATION_BLUEPRINT.md), [FEATURE_INDEX.md](../FEATURE_INDEX.md), [`../PROJECT_CONTROL.md`](../../PROJECT_CONTROL.md), [DECISIONS.md](DECISIONS.md), [KNOWN_ISSUES.md](KNOWN_ISSUES.md)

---

## 1. Classification legend

| Class | Meaning | Who decides |
|-------|---------|-------------|
| **TECH** | Resolvable by Odoo 20 Community source inspection / runtime verify | Technical |
| **PRODUCT** | Product/process choice for Daftar operations | Management / Finance ops |
| **FINANCE** | Accounting policy / CoA / recognition / presentation | Finance / Controller / Accountant |
| **LEGAL** | Syrian tax, employment, statutory filings | Local professional (lawyer / tax adviser) |
| **HR** | Employment / payroll policy & confidentiality | HR + Legal + Finance |

| Approval status | Meaning |
|-----------------|---------|
| `accepted` | Formally decided (ADR or explicit sign-off) |
| `proposed` | Working recommendation documented; **not** approved |
| `open` | No working recommendation, or recommendation pending owner |
| `superseded` | Replaced by later ADR |

| Blocking phase | Blueprint phase that cannot complete without this decision |
|----------------|-----------------------------------------------------------|
| P0 | Environment / foundation |
| P1 | CoA & journals |
| P2 | Security & access |
| P3 | Analytic / projects |
| P4 | Core AR/AP/bank pilot |
| P5 | Advances |
| P6 | Assets |
| P7 | Inventory & project costing |
| P8 | Payroll |
| P9 | Budgets |
| P10 | Reports & dashboards |
| GO | Go-live / production approval |

---

## 2. Accepted ADRs (not reopened)

| ID | Title | Status | Notes |
|----|-------|--------|-------|
| ADR-001 | Specs knowledge base | accepted | Specs under `custom_addons/specs/` |
| ADR-002 | Custom code only under `custom_addons/` | accepted | No core patches |
| ADR-003 | No Syria localization in Community tree | accepted | Custom CoA/tax; no `l10n_sy*` |
| ADR-004 | Company currency SYP | **superseded** by ADR-008 | Historical |
| ADR-005 | Reuse Community engine; no Enterprise | accepted | |
| ADR-006 | Custom accounting module set | accepted (amended ADR-010) | No `daftar_account_base` dependency |
| ADR-007 | Do not globally imply `group_account_user` | accepted | |
| ADR-008 | Company currency USD; SYP transactions | accepted | Runtime currency **verified USD** 2026-11-29 (KI-010); FX rates still empty |
| ADR-009 | Flexible analytic departments & projects | accepted (design) | Module not coded |
| ADR-010 | Do not restore `daftar_account_base` | accepted | Permanent |

---

## 3. Proposed ADRs (design documented — not policy-approved)

| ID | Domain | Owner | Blocking | Status |
|----|--------|-------|----------|--------|
| ADR-011 | Core accounting workflows | Finance | P4 | proposed |
| ADR-012 | Management CoA from `generic_coa` | Finance / Legal | P1 / GO | **DEV baseline accepted 2026-11-30** (Preserve+Add); GO/legal still open |
| ADR-013 | Advances & prepayments | Finance / Legal / HR | P5 | proposed |
| ADR-014 | Fixed assets & depreciation | Finance / Legal | P6 | proposed |
| ADR-015 | Inventory & project costing | Finance | P7 | proposed |
| ADR-016 | Payroll & employee accounting | Finance / Legal / HR | P8 | proposed |
| ADR-017 | Budget management | Finance / Legal | P9 | proposed |
| ADR-018 | Financial reports & dashboards | Finance / Legal | P10 | proposed |
| ADR-019 | Security, permissions & audit | Finance / Legal / HR / IT | P2 | proposed |
| ADR-020 | Opening balances & data migration | Finance / IT | P12 / GO | proposed — **not** finance-approved |
| ADR-021 | Syrian tax & statutory accounting | Legal / Finance | P1 / GO | proposed — **not** finance/legal-approved; no rates activated |
| ADR-022 | Bank reconciliation & treasury | Finance / Treasury | P4 | proposed — **not** finance/legal-approved |
| ADR-023 | Document management & archiving | Finance / Legal / IT | P2 / P4 / GO | proposed — **not** finance/legal-approved |
| ADR-024 | Infrastructure, environments, backup & DR | IT / Management | P0 / GO | proposed — **not** IT/finance/production-approved; **not** production-ready |

---

## 4. Master decision register

### 4.1 Chart of Accounts & localization

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-012 | Adopt management CoA design | Accept / edit / reject | Accept as management baseline pending Syrian accountant | Finance | FINANCE | High — wrong chart | P1 | proposed |
| C-NUM-1 | Full renumber vs preserve+add | Preserve+add / staged / full | **Preserve + Add** | Finance | FINANCE | Medium — migration risk | P1 | proposed |
| C-TAX-1 | Tax regime & rates | Accountant-defined | Placeholder accounts only; no rates invented; see ADR-021 design | Legal + Finance | LEGAL | High — compliance | P1 / GO | open |
| C-TAX-2 | Fiscal country / positions | Replace US generic / neighbor proxy | Replace US assumption; **no** blind `l10n_*` | Legal + Finance | LEGAL | High | P1 / GO | open |
| C-PAY-1 | Payroll statutory GL labels | Keep 230xxx REVIEW / redefine | Labels TBD; rates undefined | Legal + Finance | LEGAL | High | P8 / GO | open |
| C-FA-1 | Asset classes & dep policy shell | Four classes / simplify | Four classes; lives = FA-LIFE-1 | Finance | FINANCE | Medium | P6 | proposed |
| C-REV-1 | Construction revenue recognition | Invoice / WIP / % completion | **Invoice-based pilot**; reserve 110500/519000 | Finance | FINANCE | High — revenue timing | P7 / P10 | proposed |
| C-INV-1 | Keep inventory GL active | Keep / archive | **Keep & configure** on stock go-live | Finance | FINANCE | Medium | P7 | proposed |
| C-LEGAL-1 | Statutory vs management CoA | Dual map / management-only | Management first; statutory map later | Legal + Finance | LEGAL | High | GO | open |
| C-AR-1 | Arabic statutory captions | UI Arabic / filing Arabic | UI proposed; filing TBD | Legal | LEGAL | Low–Med | GO | open |
| C-EMP-1 | Create 111500 when CoA approved | Create / wait for module | **Create when CoA approved** | Finance | FINANCE | Medium | P5 | proposed |
| C-OH-1 | Overhead clearing 619500 | Use / skip | **Skip** pilot (align W-OH-1) | Finance | FINANCE | Low | P4 | proposed |
| C-OWN-1 | Owner's current account | Keep / archive | Management review | Management | PRODUCT | Medium | P1 | open |
| C-POS-1 | PoS receivable 101300 | Archive / keep | **Archive** | Finance | FINANCE | Low | P1 | proposed |
| C-PACK-1 | CoA packaging module name | Manual / new data module | Manual first; **never** `daftar_account_base` | Technical | TECH | Low | P1 | proposed |
| INV-SCRAP-1 | Scrap expense account | NEW 511500 / reuse 514000 | Prefer **511500** | Finance | FINANCE | Low | P7 | proposed |
| FA-GL-NEW | NEW 451000 / 619100 / 619200 | Accept / alternate | Accept if free at cutover | Finance | FINANCE | Medium | P6 | proposed |
| KI-004 | No `l10n_sy*` | — | Custom CoA/tax required; design baseline ADR-021 | Finance / Legal | LEGAL | High | P1 / GO | open |

### 4.1a Tax & statutory (ADR-021)

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-021 | Tax architecture design | Accept / edit / reject | Native Community tax engine first; GATE-TAX-LEGAL-1 | Legal + Finance | LEGAL | High | P1 / GO | proposed |
| TAX-SCOPE-1 | Consumption duty (Decree 11) applies to Daftar? | Yes lines / no | Confirm vs tables — **not assumed** | Legal | LEGAL | High | P1 / GO | open |
| TAX-WHT-1 | Non-payroll withholding | Confirm / none | Open — do not invent | Legal | LEGAL | High | P4 / GO | open |
| TAX-STAMP-1 | Stamp duty process | Expense/misc / tax engine | Adviser | Legal | LEGAL | Medium | P4 / GO | open |
| TAX-EINV-1 | Electronic invoice linking mandate | Obligated / not / deferred | Confirm directorate decisions — **no connector yet** | Legal | LEGAL | High | GO | open |
| TAX-FX-1 | Statutory FX conversion method | Adviser tables | Open | Legal + Finance | LEGAL | High | GO | open |
| TAX-FX-PAY-1 | Wage-tax FX rule | Align PAY-CUR-1 | Open | Legal + HR | LEGAL | High | P8 / GO | open |
| TAX-SETTLE-1 | Output/input netting vs gross remit | Net / gross | Adviser | Finance | FINANCE | Medium | P4 / GO | open |
| TAX-PRICE-1 | Default tax-included pricing | Included / excluded | **Excluded** B2B pilot | Finance | FINANCE | Low | P4 | proposed |
| TAX-DP-1 | Tax on customer down payments | Yes / no | Adviser | Legal | LEGAL | Medium | P5 / GO | open |
| TAX-RET-1 | Record retention years | Adviser | Open — do not invent; see also DOC-* / Art. 19 books baseline | Legal | LEGAL | Medium | GO | open |
| TAX-MOD-1 | Build Syrian tax localization module | Now / defer | **Defer** until verified gap | Product + Legal | PRODUCT | Medium | — | proposed |
| GATE-TAX-LEGAL-1 | Legal sign-off before production taxes | Pass / fail | **Hard block** for GO tax claims | Legal + Finance + MD | LEGAL | Critical | P1 / GO | open |

### 4.2 Currency & FX

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-008 | USD books + SYP txns | — | Accepted policy | Finance | FINANCE | — | — | accepted |
| KI-010 | Runtime company currency on `odoo_20` | Verify USD / correct | Verify before posting pilot | Technical | TECH | High if wrong | P0 / P4 | **verified 2026-11-29** — USD (`F01_CURRENCY_VERIFY.md`); FX rates still empty |
| W-FX-1 | Analytic on FX gain/loss | Blank / Admin-Shared / project | Blank or Admin/Shared — **not** project | Finance | FINANCE | Medium — costing distortion | P4 | proposed |
| SEC-FX-1 | FX rate change approval | Manager+SOP / dual approve | Manager + chatter | Finance | FINANCE | Medium | P2 / P4 | proposed |
| BUD-FX-1 | Budget entry rate | Entry date / period avg | Open | Finance | FINANCE | Medium | P9 | open |
| BUD-FX-PO-1 | Open PO commitment FX | Freeze at confirm / revalue | Open | Finance | FINANCE | Medium | P9 | open |
| PAY-CUR-1 | Contract wage currency | USD / SYP / dual | Finance+HR | Finance + HR | HR | High | P8 | open |

### 4.3 Workflows, approvals & period control

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-011 | Native-first core workflows | Accept / edit | Accept design | Finance | PRODUCT | Medium | P4 | proposed |
| W-APPR-1 | Document approval matrix | Chatter-only / formal before post | Chatter+SOP for core AR/AP; formal SoD for advances/payroll/budget/disposal | Finance | FINANCE | High — SoD | P2 / P4 | proposed |
| W-OH-1 | Overhead reclass GL | Same expense + analytic / clearing accts | Same expense + analytic for pilot | Finance | FINANCE | Low | P4 | proposed |
| W-LOCK-1 | Period lock ownership | Accountant / Controller | **Controller** owns locks | Finance | FINANCE | High — close integrity | P2 / P4 | proposed (lean accepted in security design) |
| SEC-APPR-1 | Dual-control before post | SOP / custom matrix | Pilot SOP+`review_state`; matrix for high-risk docs | Finance | FINANCE | High | P2 | proposed |
| SEC-THRESH-1 | USD approval thresholds | Finance sets numbers | Placeholders only until set | Finance | FINANCE | High | P2 / GO | open |
| SEC-LOCK-UI-1 | Lock wizard vs Settings | Custom thin UI / Settings-only | Custom wizard in `daftar_security_access` | Technical + Finance | PRODUCT | Medium | P2 | **accepted (DEV)** — wizard shipped 2026-11-30 |
| SEC-MOD-1 | Build thin security module | Build / SOP-only | **Build thin** | Management + Technical | PRODUCT | Medium | P2 | **accepted (DEV)** — module installed 2026-11-30 |

### 4.4 Analytic / departments / projects

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-009 | Two plans: Project + Departments | — | Accepted design | Finance | PRODUCT | — | P3 | accepted (design) |
| D3 | Project↔department link | Native plan column / custom M2O | **Native** plan column | Technical | TECH | Low | P3 | proposed (revised) |
| D4 | Department applicability | Optional pilot / mandatory day 1 | Optional → then mandatory | Finance | FINANCE | Medium | P3 / P4 | **accepted lean (DEV optional)** — Departments plan seeded optional 2026-11-30 |
| D5 | Shared-cost engine | Native A–C / custom drivers | Native first; revisit after 1–2 closes | Finance | PRODUCT | Medium | P4 | proposed |
| D7 | Report ownership | Pivots only / early custom P&L | Pivots first; structured with reports | Finance | PRODUCT | Medium | P10 | proposed |
| D8 | Use Odoo `project` app | Install & use / analytic-only | **Install & use** | Management | PRODUCT | High | P3 / P7 | **accepted (DEV 2026-11-30)** |
| D9 | Project analytic auto-create | Manual/timesheets / thin custom | **Manual / native `_create_analytic_account` for pilot** | Technical | TECH | Low | P3 | **accepted lean (DEV)** — auto-create policy still open for later |
| KI-012 | Project/stock/purchase uninstalled | Install / defer | Install before inventory/project costing | Technical + Mgmt | TECH | High | P3 / P7 | **partial** — `project`/`project_account` installed; stock/purchase/HR still open |

### 4.5 Advances & prepayments

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-013 | Advances design | Accept / edit / reject | Working design | Finance | FINANCE | Medium | P5 | proposed |
| ADV-GL-1 | Share 111500 salary+expense | Shared+type / split GL | **Shared 111500** | Finance | FINANCE | Low | P5 | proposed |
| ADV-TYPE-111500 | Receivable vs current asset type | receivable / current | Keep receivable; confirm | Finance | FINANCE | Low | P5 | proposed |
| ADV-SUP-1 | Supplier advances path | 112000 / AP debit only | **112000** | Finance | FINANCE | Medium | P5 | proposed |
| ADV-CUST-1 | DP account = 212000 | Yes / other | **Yes** (avoid income) | Finance | FINANCE | High — income misstatement | P4 / P5 | proposed |
| ADV-PAY-1 | Payroll deduction automation | After payroll / manual JE | Manual until payroll module | Technical | PRODUCT | Medium | P5 / P8 | proposed |
| ADV-LEGAL-1 | Syrian deduction limits & consent | Lawyer/HR review | **Mandatory before go-live** | Legal + HR | LEGAL | High | P5 / P8 / GO | open |
| ADV-TAX-1 | Taxable benefit on advances | Accountant review | Open — do not invent | Legal + Finance | LEGAL | High | GO | open |
| ADV-INT-1 | Interest on advances | None / charge | **None** for pilot | Finance | FINANCE | Low | P5 | proposed |
| ADV-APPR-1 | Advance approval thresholds | Chatter / custom states | Align W-APPR-1; custom states in module | Finance | FINANCE | Medium | P5 | proposed |
| ADV-TERM-1 | Leaver with open advance | Final settle / legal | Policy with HR | HR + Legal | HR | High | P5 / GO | open |
| KI-016 | Advances policy unapproved | — | Block employee advances go-live | Finance / Legal | FINANCE | Medium | P5 | open |

### 4.6 Fixed assets

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-014 | Asset management design | Accept / edit / reject | Working design | Finance | FINANCE | Medium | P6 | proposed |
| FA-LIFE-1 | Useful lives & residuals | Adviser-defined | **Mandatory before go-live** | Finance + Legal | LEGAL | High | P6 / GO | open |
| FA-CAP-1 | Capitalization threshold USD | Policy amount / none | Finance sets | Finance | FINANCE | Medium | P6 | open |
| FA-METH-1 | Depreciation methods | Linear / linear+DB | **Linear only** pilot | Finance | FINANCE | Low | P6 | proposed |
| FA-FREQ-1 | Dep frequency | Monthly / Q / annual | **Monthly** | Finance | FINANCE | Low | P6 | proposed |
| FA-ANA-1 | Analytic on depreciation | Mandatory / optional / project | Optional→recommended Dept | Finance | FINANCE | Low | P6 | proposed |
| FA-REV-1 | Revaluation model | Cost / revaluation | **Cost only** pilot | Finance | FINANCE | Medium | P6 | proposed |
| FA-IMP-1 | Impairment policy | Annual / ad hoc | Annual indicator; local rules TBD | Finance + Legal | LEGAL | Medium | P6 | open |
| FA-IMP-2 | Impairment presentation | Credit accum / separate contra | Credit accum. dep. pilot | Finance | FINANCE | Medium | P6 | proposed |
| FA-TAX-1 | Tax dep / capital allowances | Syrian adviser | Open — no rates | Legal | LEGAL | High | GO | open |
| FA-TAXBOOK-1 | Separate tax book | No / yes later | **No** pilot | Finance | FINANCE | Low | P6 | proposed |
| FA-COMP-1 | Component accounting | Rare / systematic | Rare | Finance | FINANCE | Low | P6 | proposed |
| FA-POST-1 | JE per asset vs batch | Per asset / consolidated | **Per asset** pilot | Finance | FINANCE | Low | P6 | proposed |
| FA-AUTO-1 | Auto-post vs draft review | Auto / draft | **Draft then Controller** first 3 months | Finance | FINANCE | Medium | P6 | proposed |
| FA-DOC-1 | Attachments on disposal | Yes / no | **Yes** | Finance | FINANCE | Low | P6 | proposed |
| FA-OPEN-1 | Opening balances | Per-asset / aggregated | Per-asset | Finance | FINANCE | Medium | P6 | proposed |
| KI-017 | Assets policy unapproved | — | Block asset go-live | Finance / Legal | FINANCE | Medium | P6 | open |

### 4.7 Inventory & project costing

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-015 | Inventory/project costing design | Accept / edit / reject | Working design; native-first | Finance | FINANCE | High | P7 | proposed |
| INV-VAL-1 | Periodic vs perpetual | Periodic / perpetual | Finance chooses; both documented | Finance | FINANCE | High — BS inventory | P7 | open |
| INV-COST-1 | Cost method | AVCO / FIFO / standard | **AVCO** for site materials | Finance | FINANCE | Medium | P7 | proposed |
| INV-AS-1 | Anglo-Saxon | On / off | Accountant with INV-VAL-1 | Finance | FINANCE | Medium | P7 | open |
| INV-ANA-1 | Analytic before GL (periodic) | Accept / force perpetual | Document in training | Finance | FINANCE | Medium — double-count risk | P7 | proposed |
| INV-LAND-1 | Landed costs | Install / defer | **Defer** | Management | PRODUCT | Low | P7 | proposed |
| INV-MRP-1 | Manufacturing | Out / enable | **Out of pilot** | Management | PRODUCT | Low | — | proposed |
| INV-ADJ-1 | Adjustment approval threshold | Policy amount | Finance sets | Finance | FINANCE | Medium | P7 | open |
| PC-MOD-1 | Build `daftar_project_costing` | After pilot / now | **After native pilot** | Technical + Finance | PRODUCT | Medium | P7 | proposed |
| PC-LAB-1 | Labor GL timing | Analytic only / Pay-Split | Analytic until payroll; then Pay-Split | Finance | FINANCE | High — double expense | P7 / P8 | proposed |
| KI-018 | Inventory policy unapproved | — | Block stock go-live | Finance | FINANCE | Medium | P7 | open |

### 4.8 Payroll

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-016 | Payroll accounting design | Accept / edit / reject | Working design; no Enterprise payroll | Finance + HR | FINANCE | High | P8 | proposed |
| PAY-PROD-1 | Calc product | Full custom / import+GL / hybrid | **Hybrid** | Management + Technical | PRODUCT | High | P8 | proposed |
| PAY-ALL-1 | Allowances account | 612100 / all 630000 | Split when material | Finance | FINANCE | Low | P8 | proposed |
| PAY-ER-1 | Employer cost account | 630000 / 612100 | Accountant | Finance | FINANCE | Medium | P8 | open |
| PAY-ER-ALLOC-1 | Employer project split | Follow wage / admin only | Admin only pilot | Finance | FINANCE | Low | P8 | proposed |
| PAY-TS-1 | Role of hourly_cost | Allocation key / = GL | **Allocation key only** | Finance | FINANCE | High — double count | P8 | proposed |
| PAY-TS-2 | Missing timesheets | Block / default admin | Default admin + exception list | Finance + HR | PRODUCT | Medium | P8 | proposed |
| PAY-JE-1 | Move grain | Batch / per employee | Batch + analytic per employee | Finance | FINANCE | Low | P8 | proposed |
| PAY-ACCR-1 | Unapproved at lock | Force post / misc / delay lock | Force post preferred | Finance | FINANCE | High | P8 | proposed |
| PAY-DED-GL-1 | Other deductions GL | Net only / NEW 230300 | Recoveries→111500; statutory 230100 | Finance | FINANCE | Medium | P8 | proposed |
| PAY-NET-1 | Negative net | No / yes with approval | **No** pilot | Finance + HR | HR | Medium | P8 | proposed |
| PAY-TERM-1 | Termination / leave accrual | Lawyer+HR+accountant | **Mandatory before go-live** | Legal + HR | LEGAL | High | P8 / GO | open |
| PAY-BANK-1 | Bank file format | Manual / CSV | Treasury | Management | PRODUCT | Low | P8 | open |
| KI-019 | HR apps uninstalled + policy open | Install HR / defer payroll | Install before payroll pilot | Technical + HR | TECH | High | P8 | open |

### 4.9 Budgets

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-017 | Budget design | Accept / edit / reject | Custom `daftar_budget_management`; no ENT | Finance | FINANCE | Medium | P9 | proposed |
| BUD-HIER-1 | Company envelope hierarchy | Forced parent-child / soft rollup | Open | Finance | FINANCE | Medium | P9 | open |
| BUD-PERIOD-1 | Control date basis | Acct / document / delivery | Open | Finance | FINANCE | Medium | P9 | open |
| BUD-DEPTH-1 | Sub-lines / WBS | Header+lines / nested | Open | Finance | PRODUCT | Low | P9 | open |
| BUD-RES-1 | Reserved amounts V | Off / RFQ / explicit | Open | Finance | FINANCE | Medium | P9 | open |
| BUD-CTRL-1 | Warn vs block matrix | Matrix TBD | Finance | Finance | FINANCE | High | P9 | open |
| BUD-APPR-1 | Amount thresholds | Finance sets | Open | Finance | FINANCE | Medium | P9 | open |
| BUD-REV-CTRL-1 | Controls under revision | Keep B / freeze spend | Open | Finance | FINANCE | Medium | P9 | open |
| BUD-ACT-DATE-1 | Actual cut-off | Move date / period lock | Open | Finance | FINANCE | Medium | P9 | open |
| BUD-ACT-STK-1 | Path 1 actual source | Issue AAL / COR AML | Open — anti double-count | Finance | FINANCE | High | P9 | open |
| BUD-ACT-TS-1 | Timesheet money in Actuals | Exclude / include estimate | **Exclude** default | Finance | FINANCE | High | P9 | proposed |
| BUD-CAT-MAP-1 | Category mapping | GL / product / both | Open | Finance | FINANCE | Medium | P9 | open |
| BUD-FAC-1 | ETC method | Manual / % complete | Open | Finance | FINANCE | Low | P9 | open |
| BUD-DEP-1 | Depreciation in budgets | Exclude / memo | Open | Finance | FINANCE | Low | P9 | open |
| BUD-ROLLOVER-1 | Year rollover wizard | Yes / no | Open | Technical | PRODUCT | Low | P9 | open |
| BUD-OCA-1 | OCA vs Daftar-native | OCA base / Daftar-native | **Daftar-native** | Technical | TECH | Medium | P9 | proposed |
| BUD-INSTALL-1 | Purchase/project prerequisite | Block until KI-012 | Block Phase 9 until install | Technical | TECH | High | P9 | open |
| KI-020 | Budget policy unapproved | — | Block budget go-live | Finance | FINANCE | Medium | P9 | open |

### 4.10 Reports & cash flow

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-018 | Reports & dashboards design | Accept / edit / reject | Custom `daftar_account_reports`; no ENT | Finance | FINANCE | High | P10 | proposed |
| RPT-ENGINE-1 | Definition store | Daftar models / extend `account.report` | **Daftar models + AML engine** | Technical | TECH | Medium | P10 | proposed |
| RPT-CF-1 | CFS method | Indirect / Direct / both | **Indirect pilot** | Finance | FINANCE | High | P10 | proposed |
| RPT-CF-TAG-1 | Generic cash-flow tags | Retag / ignore | Open with CoA | Finance | FINANCE | High — wrong CFS | P10 | open |
| RPT-CF-LEGAL-1 | Statutory CFS format | Adviser | Open | Legal | LEGAL | High | GO | open |
| RPT-TAX-1 | Tax report pack | Custom / defer | Management extracts OK; statutory forms defer (ADR-021) | Legal + Finance | LEGAL | High | GO | open |
| RPT-SIGN-1 | Presentation signs | Confirm conventions | Open | Finance | FINANCE | Medium | P10 | open |
| RPT-COMP-1 | Comparatives default | Prior year / period / both | Open | Finance | FINANCE | Low | P10 | open |
| RPT-AGE-1 | Aging buckets | 30/60/90+ / other | Open | Finance | FINANCE | Low | P10 | open |
| RPT-CLOSE-1 | Year-end → 999998/999999 | Procedure & timing | Open | Finance | FINANCE | High — equity | P10 / GO | open |
| RPT-MC-1 | Multi-company | Single / multi | **Single** first | Management | PRODUCT | Low | P10 | proposed |
| RPT-DASH-CACHE-1 | Dashboard caching | Live / snapshot | **Live** | Technical | TECH | Low | P10 | proposed |
| RPT-LOCALE-1 | AR/EN labels | Dual / EN only | Open | Management | PRODUCT | Low | P10 | open |
| KI-003 | No Enterprise legal statements | Custom pack | Design exists; not coded | Technical | TECH | High | P10 | open |
| KI-021 | Reports policy unapproved | — | Block production statements | Finance / Legal | FINANCE | High | P10 / GO | open |

### 4.11 Security & audit

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-019 | Security design | Accept / edit / reject | Native-first + thin `daftar_security_access` | IT + Finance | PRODUCT | High | P2 | **accepted (DEV implementation)**; finance/legal GO still open |
| SEC-AUDIT-1 | Legal weight of audit trail/hash | Adviser opinion | **Do not claim tamper-proof** | Legal | LEGAL | High | GO | open |
| SEC-EVT-1 | Structured audit events | Extra model / chatter | Chatter first | Technical | TECH | Low | P2 | proposed |
| SEC-JRNL-1 | Journal-level record rules | Yes / No | **No** single-company pilot | Technical | TECH | Low | P2 | proposed |
| SEC-DUP-1 | Duplicate bill detection | Native / custom | Verify runtime then decide | Technical | TECH | Medium | P4 | open |
| SEC-DUAL-1 | Controller also posting | Dual-hat / pure oversight | Dual-hat OK small team + Auditor | Management | PRODUCT | Medium | P2 | proposed |
| SEC-CFO-1 | Separate CFO role | Separate / Controller=CFO | Controller until scale | Management | PRODUCT | Low | P2 | proposed |
| SEC-ADMIN-1 | Production Settings access | Named admins only | 1–2 System Admins | IT | PRODUCT | High | P0 / GO | proposed |
| KI-005 | Accountant access path | Manual grants / role packs | Role packs via `daftar_security_access` | Technical | TECH | High | P2 / P4 | **mitigated (DEV 2026-11-30)** |
| KI-022 | Security policy unapproved | — | Block production SoD claims | IT / Finance | PRODUCT | Medium | P2 / GO | open |

### 4.11a Document management & archiving (ADR-023)

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-023 | Document archive design | Accept / edit / reject | Native `ir.attachment` + chatter first | Finance + IT | PRODUCT | Medium | P2 / P4 | proposed |
| DOC-MOD-1 | Build `daftar_document_archive`? | Defer / thin custom | **Native+SOP first**; custom after checklist pain | Technical + Finance | PRODUCT | Medium | P4 | proposed |
| DOC-LEGAL-1 | Confirm commercial books + e-archive rules for Daftar | Lawyer | **Mandatory before GO claims** | Legal | LEGAL | High | GO | open |
| DOC-ELEC-1 | Ministry-approved electronic means (Art. 19/2) | Adviser | Open — do not claim Odoo = approved e-books | Legal | LEGAL | High | GO | open |
| DOC-DEL-1 | Block unlink on posted parents | SOP / constrain | SOP pilot → constrain if needed | Finance | FINANCE | Medium | P4 | proposed |
| DOC-NUM-1 | Separate DMS numbering | No / yes | **No** default | Finance | PRODUCT | Low | — | proposed |
| DOC-HOLD-1 | Legal hold | SOP / custom | SOP until volume | Legal + Finance | LEGAL | Medium | GO | proposed |
| DOC-STORE-1 | External object storage | Filestore / S3 | Filestore first | IT | TECH | Medium | Scale | proposed |
| DOC-BK-1 | Filestore+DB backup & restore drills | IT standard | Follow [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](../05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md); drills still open | IT | TECH | High | P0 / GO | open |
| KI-027 | Document archive policy unapproved | — | Block production archive claims | Finance / Legal / IT | PRODUCT | Medium | P4 / GO | open |

### 4.11b Infrastructure, environments, backup & DR (ADR-024)

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-024 | Infra + BDR design | Accept / edit / reject | DEV/UAT/PROD isolation; paired DB+filestore backups; Linux PROD preferred | IT + Management | TECH | High — continuity | P0 / GO | proposed |
| INFRA-HOST-1 | PROD host model | Linux VM / Compose / managed PG / Windows | **Linux VM** default | IT | TECH | High | P0 / GO | open |
| INFRA-RESIDE-1 | Data residency / hosting location | On-prem / regional cloud | Legal + management | Legal + Management | LEGAL | High | GO | open |
| INFRA-PY-1 | Python runtime vs Odoo 20 min 3.12 | Stay 3.10 / upgrade ≥3.12 | **Upgrade ≥3.12** on UAT/PROD | IT | TECH | High | P0 | open |
| INFRA-COMPAT-1 | Pin Odoo SHA + PG major | Document matrix | Required per env | IT | TECH | Medium | P0 | open |
| INFRA-SANITIZE-1 | PROD→UAT scrub procedure | Define / forbid clones | Define before first PROD clone | IT + Finance | TECH | High | UAT | open |
| INFRA-RPO-1 | Recovery Point Objective | Management | Set before GO | Management | PRODUCT | High | GO | open |
| INFRA-RTO-1 | Recovery Time Objective | Management | Set before GO | Management | PRODUCT | High | GO | open |
| INFRA-OFFSITE-1 | Offsite backup location | TBD | Encrypted offsite | IT | TECH | High | GO | open |
| INFRA-PITR-1 | WAL point-in-time recovery | Dump-only / PITR | Dump-only first; PITR optional | IT | TECH | Medium | Scale | proposed |
| INFRA-HA-1 | High availability | Restore-only / HA | **Restore-only** Phase 1 | IT | TECH | Medium | Later | proposed |
| INFRA-PATCH-1 | Patch cadence | Monthly + emergency | Working recommendation | IT | TECH | Medium | GO | proposed |
| DOC-BK-1 | Paired restore drills | — | Quarterly + pre-GO | IT | TECH | High | P0 / GO | open |
| KI-028 | Infra/BDR design not approved/implemented | — | Block production-ready claims | IT | TECH | High | P0 / GO | open |

### 4.12 Runtime / environment known issues (blockers)

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| KI-001 | `addons_path` includes `custom_addons` | Mirror all envs | Confirm other envs | Technical | TECH | Medium | P0 | mitigated locally |
| KI-002 | Conf/secrets untracked | Keep local | Do not commit secrets; use conf.example | Technical | TECH | High if leaked | — | open (hygiene) |
| KI-028 | Infra/BDR not production-ready | Implement ADR-024 | Designs exist; drills/host/RPO open | IT | TECH | High | P0 / GO | open |
| KI-006 | Bank recon widget ENT | Trial Community UX / custom | Trial before `daftar_cash_bank` (TREAS-UX-1) | Finance + Technical | PRODUCT | Medium | P4 | open |
| KI-026 | Treasury design not finance-approved | Accept / edit ADR-022 | Design exists; policies open | Finance | FINANCE | Medium | P4 / GO | open |
| KI-008 | Windows/Postgres collation | Explicit DB create | Match `odoo_20` collation | Technical | TECH | Medium | P0 | open |
| KI-009 | `daftar_account_base` deleted | Do not restore | **Accepted** ADR-010 | Technical | TECH | — | — | mitigated (docs) |
| KI-011 | Analytic pivot ≠ mgmt P&L | Custom reports | ADR-018 | Finance | FINANCE | Medium | P10 | open |
| KI-013 | `project_account` marketing drift | Ignore ENT wording | Docs corrected | Technical | TECH | Low | — | mitigated |
| KI-014 | Workflow pilot blockers | Resolve P1–P5 prereqs | CoA, currency, access, project | Finance + Technical | PRODUCT | High | P4 | open |
| KI-015 | CoA design not finance-approved | Approve / edit | Inventory verified ≠ approved | Finance | FINANCE | High | P1 / GO | open |

### 4.13a Bank reconciliation & treasury (ADR-022)

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-022 | Treasury & bank recon design | Accept / edit / reject | Native Community first; live CoA **101401–404/701** | Finance + Treasury | FINANCE | High — liquidity integrity | P4 | proposed |
| TREAS-UX-1 | Community recon UX sufficient? | Defer custom / build `daftar_cash_bank` | **Trial in P4** then decide | Finance + Technical | PRODUCT | Medium | P4 | open |
| TREAS-IMP-1 | Statement file import | Manual / CSV helper / OCA | **Manual** first; no Enterprise QIF | Technical | PRODUCT | Medium | P4 | proposed |
| TREAS-XFER-1 | Internal transfer UX | Two-leg SOP / custom wizard | Confirm runtime; **SOP + 101701** first | Technical | TECH | Medium | P4 | open |
| TREAS-SUSP-1 | Shared vs per-journal suspense | Shared **101402** / split | Shared pilot | Finance | FINANCE | Low | P1 | proposed |
| TREAS-OROP-1 | Shared vs per-journal OR/OP | Shared **101403/404** / split | Shared pilot | Finance | FINANCE | Low | P1 | proposed |
| TREAS-CASH-1 | Number of cashboxes | One / many | Start one **101510** | Finance | FINANCE | Low | P1 | proposed |
| TREAS-LIMIT-1 | Cashbox limits | Amounts TBD | Finance sets | Finance | FINANCE | Medium | GO | open |
| TREAS-COUNT-1 | Count frequency / dual custody | Policy | Finance | Finance | FINANCE | Medium | GO | open |
| TREAS-CUST-1 | Custody assignment | SOP / field | **SOP** first | Finance | PRODUCT | Low | GO | proposed |
| TREAS-FX-1 | Who may override FX rates | Admin / Controller | Restrict + audit | Finance + IT | FINANCE | High | P4 / GO | open |
| TREAS-DUP-1 | Duplicate payment enforcement | Warn / block | **Warn** pilot | Finance | PRODUCT | Medium | P4 | proposed |
| TREAS-FEE-1 | Fee analytic | None / admin dept | Optional admin | Finance | FINANCE | Low | P4 | proposed |
| KI-006 | Bank recon widget ENT | Trial / custom | Linked to TREAS-UX-1 | Finance + Technical | PRODUCT | Medium | P4 | open |
| KI-026 | Treasury policy unapproved | — | Block production treasury SoD claims | Finance | FINANCE | Medium | P4 / GO | open |

**Live inventory reminder (SQL 2026-11-28):** **101401**=Bank (id 46, journal default); **101402**=Suspense; **101403**=OR; **101404**=Outstanding Payments (id 50) — **never** invert Bank↔OP. DB rows unchanged since 2026-11-23.

### 4.13 Opening balances & data migration

| Stable ID | Description | Options | Working recommendation | Owner | Class | Risk | Blocks | Approval |
|-----------|-------------|---------|------------------------|-------|-------|------|--------|----------|
| ADR-020 | Opening balances & migration design | Accept / edit / reject | Working design — native-first cutover | Finance + IT | FINANCE | High — BS integrity | P12 / GO | proposed |
| MIG-DATE-1 | Cutover date \(D\) | Finance calendar | Open until Finance sets | Finance | FINANCE | High | P12 / GO | open |
| MIG-MODE-1 | BS+subledgers vs full history | BS / history | **BS + open subledgers** | Finance | FINANCE | High | P12 | proposed |
| MIG-HIST-1 | YTD P&L at cutover | Roll to equity / summary P&L / full detail | Roll **or** summary — not full detail | Finance | FINANCE | High — P&L distortion | P12 | open |
| MIG-ARAP-1 | Open docs vs summary AR/AP | Docs / summary AML | **Open invoices/bills**; no dual GL | Finance | FINANCE | High — double count | P12 | proposed |
| MIG-ARAP-2 | Counterpart for open AR/AP docs | Equity/clearing / prior-FY P&L | BS-neutral counterpart preferred | Finance | FINANCE | High | P12 | open |
| MIG-INV-1 | Inventory GL source at cutover | Quants / opening move / hybrid | Single source aligned INV-VAL-1 | Finance | FINANCE | High | P7 / P12 | open |
| MIG-FX-1 | Cutover FX rate source | CB / bank / management | Frozen rate table | Finance | FINANCE | Medium | P12 | open |
| MIG-DUAL-1 | Dual-run length | None / short | Optional short dual-run | Management | PRODUCT | Medium | GO | open |
| MIG-DRY-1 | Clean UAT dry-runs required | 1 / 2 / 3 | **2** | IT + Finance | TECH | Medium | P12 | proposed |
| MIG-TOOL-1 | Custom migration module | None / scripts / module | **Native + scripts**; module only if gap proven | Technical | TECH | Low | P12 | proposed |
| MIG-TAX-1 | Tax on open invoices | Tax lines / gross watermark | Depends C-TAX-* | Legal + Finance | LEGAL | High | P12 / GO | open |
| KI-024 | Opening TB / migration design was missing | Design now proposed | Execute only behind P12 gates | Finance + IT | FINANCE | High | P12 / GO | open (design done; approval pending) |

---

## 5. Decision class summary (counts approximate)

| Class | Approximate open/proposed count | Typical blocker |
|-------|----------------------------------|-----------------|
| FINANCE | ~70 | CoA, valuation, recognition, budgets, reports |
| LEGAL | ~25 | Tax/statutory (ADR-021), payroll statutory, deduction limits, audit weight |
| PRODUCT / Management | ~20 | Project app, module build vs SOP, multi-company |
| TECH | ~15 | Runtime verify, installs, engine choices |
| HR | ~8 | Wage currency, termination, confidentiality |

---

## 6. Highest-risk unresolved blockers (must clear before production)

1. **KI-004 / C-TAX-*** / **GATE-TAX-LEGAL-1** — Syrian tax design proposed (ADR-021) but regime/rates/e-invoice applicability **unapproved**; no production tax activation.  
2. **ADR-012 / KI-015** — CoA not finance-approved (50-account inventory verified only).  
3. **C-REV-1** — Construction revenue / WIP method.  
4. **ADV-LEGAL-1 / PAY-TERM-1 / PAY statutory** — Employment law & payroll compliance.  
5. **INV-VAL-1 / INV-COST-1** — Inventory valuation method.  
6. **FA-LIFE-1 / FA-TAX-1** — Asset lives & tax depreciation.  
7. **RPT-CF-*** / **RPT-CLOSE-1** — Cash flow & equity close procedures.  
8. **SEC-THRESH-1 / SEC-AUDIT-1** — Approval thresholds & audit legal weight.  
9. **KI-010** — Runtime USD company currency **verified 2026-11-29**; SYP rate table still empty before multi-currency posting.  
10. **KI-012 / D8 / KI-019** — Project/stock/HR apps uninstalled on `odoo_20`.  
11. **ADR-020 / MIG-*** — Opening balances cutover date, YTD P&L treatment, AR/AP counterpart, and inventory GL source undecided; production migration blocked until signed.  
12. **ADR-024 / DOC-BK-1 / INFRA-*** — Infrastructure & backup designed but not implemented; RPO/RTO/host/residency/Python ≥3.12 and paired restore drills open; **not** production-ready.

---

## 7. Technical decisions resolved by source inspection (2026-11-26 audit)

| Claim | Result | Evidence |
|-------|--------|----------|
| No Enterprise `account_reports` | Confirmed absent | No module folder |
| No `account_budget` (upsell only) | Confirmed | `widget="upgrade_boolean"` |
| No `account_asset` | Confirmed absent | Hooks only in CE |
| No `hr_payroll*` | Confirmed absent | — |
| No separate `hr_contract`; wage on `hr.version` | Confirmed | `addons/hr/models/hr_version.py` |
| No `stock.valuation.layer`; move/`product.value` | Confirmed | `stock_account` |
| `project.project` inherits analytic plan mixin | Confirmed | `project_project.py` |
| `group_account_manager` ↛ `group_account_user` | Confirmed | `account_security.xml` |
| No `l10n_sy*` | Confirmed | — |
| Cash-flow tags exist on generic CoA | Confirmed (unreliable for Daftar CFS without remapping) | `account` data + template |
| Types `asset_fixed` / `expense_depreciation` | Confirmed | `account_account.py` |
| No installable custom modules under `custom_addons/` | Confirmed | Only `specs/` |
| Native opening move + `opening_debit`/`credit`/`balance` + CoA import precommit | Confirmed | `account_account.py`, `company.py` `_update_opening_move` |
| Opening bank statements on opening-move post | Confirmed | `account_move._create_opening_balance_bank_statements` |
| Invoice / misc / AML import templates | Confirmed | `account.move` / `account.move.line` `get_import_templates` |
| No Enterprise migration cockpit in Community tree | Confirmed | Absent |
| Bank statement models + reconcile API (no ENT widget) | Confirmed | `account.bank.statement(.line)`; test comment widget=ENT |
| Community `bank_statements_source` selection | Confirmed = `undefined` only | `account_journal._get_bank_statements_available_sources` |
| QIF/OFX import / online sync in Community tree | Confirmed **absent** (upsell flags only) | `res_config_settings` `upgrade_boolean` |
| Live liquidity codes 101401 Bank / 402 Suspense / 403 OR / 404 OP / 701 Transit | **Re-confirmed SQL 2026-11-28** (ids 46/47/49/50/48; unchanged since 2026-11-23) | Prior CoA draft Bank@101404 was docs-only error |
| `ir.attachment` + mail.thread/activity; account.move inherits both | Confirmed | `ir_attachment.py`, `account_move.py` |
| Enterprise Documents app in Community tree | Confirmed **absent** | No `documents*` under addons |
| Commercial Code Art. 19 (10y books); Labor Art. 91 (≥1y employee file) | Framework cited | parliament.gov.sy / WIPO; Daftar e-archive still UNVERIFIED |
| Odoo 20.0 FINAL; MIN_PY 3.12–3.14; MIN_PG 16 | Confirmed | `odoo/release.py` (2026-11-28) |
| Workstation Python 3.10.11 | Confirmed below MIN_PY | `python --version` (2026-11-28) |
| PostgreSQL 18.4; DB `odoo_20` UTF8 | Confirmed | `psql` (2026-11-28) |
| Local `data_dir` filestore `odoo_20` exists; HTTP 127.0.0.1:8069 | Confirmed | conf + path check (secrets redacted) |
| `custom_addons` nested Git (specs only); root = upstream odoo | Confirmed | remotes / tree (2026-11-28) |

These are **not** finance or production approvals.

---

## 8. Design closure classification (2026-11-28)

Legend used for Phase 1 **design-phase closure** (distinct from FINANCE/LEGAL/TECH owner classes in §1):

| Class | Meaning |
|-------|---------|
| **A** | Design blocker — specs incomplete without it |
| **B** | Implementation blocker — design may close; coding/config waits |
| **C** | Production/legal blocker — isolated impl OK; go-live needs approval |
| **D** | Deferred enhancement |

### 8.1 Class A — Design blockers

**None.** All Phase 1 design packages exist as proposals.

### 8.2 Class B — Implementation blockers (representative)

| IDs | Notes |
|-----|-------|
| KI-010 | ~~Verify company currency USD~~ → **done 2026-11-29** (USD); rates config still open before SYP posting |
| ~~KI-005, SEC-MOD-1, ADR-019~~ | Accountant access path / thin security module → **DEV done 2026-11-30** (`daftar_security_access`); GO policy still open |
| INFRA-PY-1, KI-028 (runtime) | Python ≥3.12 on UAT/PROD |
| KI-001, KI-008 | Env addons_path / collation on new DBs |
| KI-012, KI-019, D8 | Install project/stock/purchase/HR before those pilots |
| C-PACK-1 | CoA packaging procedure/name (never `daftar_account_base`) |
| TREAS-UX-1, DOC-MOD-1, PC-MOD-1, TAX-MOD-1, MIG-TOOL-1 | Build-vs-native decisions after trial/gap proof |
| ADV-PAY-1, ADV-CUST-1 | Bridges/config at module/config time |

### 8.3 Class C — Production / legal blockers (representative)

| IDs | Notes |
|-----|-------|
| ADR-012, KI-015, C-NUM-1, C-* (policy) | CoA not finance-approved |
| GATE-TAX-LEGAL-1, C-TAX-*, TAX-*, KI-004, KI-025, RPT-TAX-1 | Tax/statutory unapproved; no rates invented |
| MIG-*, KI-024, ADR-020 | Cutover decisions & real balances |
| ADV-LEGAL-1, ADV-TAX-1, FA-LIFE-1, FA-TAX-1, FA-CAP-1, INV-VAL-1, INV-COST-1, C-REV-1 | Domain accounting policies |
| PAY statutory / PAY-CUR-1 / PAY-TERM-1, KI-016..019 | Payroll/HR legal |
| RPT-CF-*, RPT-CLOSE-1, SEC-THRESH-1, SEC-AUDIT-1, SEC-APPR-1 | Reports/audit weight |
| DOC-LEGAL-1, DOC-ELEC-1, TAX-RET-1, KI-027 | Archive legality |
| INFRA-HOST-1, INFRA-RESIDE-1, INFRA-RPO-1, INFRA-RTO-1, INFRA-OFFSITE-1, DOC-BK-1 | Continuity before GO |
| TREAS-LIMIT-1, TREAS-COUNT-1, TREAS-FX-1 | Treasury policy at GO |

### 8.4 Class D — Deferred enhancements (representative)

| IDs / topics | Notes |
|--------------|-------|
| Multi-company / MRP / landed costs | Out of pilot |
| INFRA-HA-1, INFRA-PITR-1, INFRA-IMMUT-1, INFRA-SCALE-1 | Continuity depth later |
| `daftar_cash_bank` if Community UX OK; `daftar_document_archive` if SOP OK | Conditional modules |
| `daftar_financial_dashboard` wireframes | Late P11 |
| Ideal full CoA renumber | Only if C-NUM-1 chooses migrate |
| Detailed multi-partial FX cookbook expansion | Partial coverage acceptable for design close |

**No item in this section was newly finance/legal-approved.**

---

## 9. Document history

| Date | Change |
|------|--------|
| 2026-11-28 | Added §8 design-closure A/B/C/D classification; Class A = none; linked DESIGN_CLOSURE_REPORT. No items newly approved. |
| 2026-11-28 | Added §4.11b infrastructure/BDR decisions (ADR-024, INFRA-*, KI-028); updated DOC-BK-1; env evidence rows; blocker #12. No items newly approved; not production-ready. |
| 2026-11-28 | Added §4.11a document management decisions (ADR-023, DOC-*, KI-027); linked TAX-RET-1. No items newly approved; no retention durations invented beyond cited Art. 19 / Art. 91. |
| 2026-11-28 | Liquidity SQL QA: corrected live map to **101401**=Bank / **101404**=OP; evidence row + reminder updated. No items newly approved. |
| 2026-11-28 | Added §4.13a treasury decisions (ADR-022, TREAS-*, KI-026); Community banking evidence rows; live CoA liquidity reminder. No items newly approved. |
| 2026-11-26 | Added §4.1a tax/statutory decisions (ADR-021, TAX-*, GATE-TAX-LEGAL-1); linked C-TAX-* / RPT-TAX-1 / KI-004 to [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](../03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md). No items newly approved; no rates invented. |
| 2026-11-26 | Added §4.13 opening balances / migration decisions (ADR-020, MIG-*, KI-024); native opening/import evidence rows. No items newly approved. |
| 2026-11-26 | Initial consolidated Decision and Blocker Register from Phase 1 specs audit. Documentation only; no decisions newly approved. |
