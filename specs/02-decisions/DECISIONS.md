# Decisions

Architecture and product decisions (lightweight ADR style). Newest first.

---

## ADR-024 — Infrastructure, environments, backup & disaster recovery design

| Field | Value |
|-------|-------|
| **Date** | 2026-11-28 |
| **Status** | proposed (design documented; **not** IT/finance/production-approved; **not** production-ready) |
| **Context** | Daftar runs Odoo 20 Community from source on a Windows workstation (`odoo_20`, nested `custom_addons` Git, local AppData filestore). Read-only inspection 2026-11-28 found Python **3.10.11** below Odoo 20 `MIN_PY` **3.12**, PostgreSQL **18.4** (≥16 OK), `list_db=True` / `proxy_mode=False` suitable only for local bind, secrets in untracked conf (KI-002), and no prior INFRA/BDR specs. Windows DEV must not be assumed as PROD. Git is not an operational backup of DB/filestore. DOC-BK-1 remains open until paired restore drills succeed. |
| **Decision** | Adopt [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](../05-infrastructure/INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md) and [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](../05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md): (1) separate DEV / UAT / PROD databases, filestores, configs, secrets; (2) recommend Linux single-node Community + reverse-proxy TLS for PROD (INFRA-HOST-1); (3) paired PostgreSQL + filestore backups with encryption, offsite, verification, retention; (4) RPO/RTO as management decisions (INFRA-RPO-1 / INFRA-RTO-1); (5) HA deferred; (6) release promotion via Git review → UAT → pre-PROD backup → deploy → verify/rollback; (7) never restore `daftar_account_base`; (8) do **not** claim infrastructure production-ready until INFRA-* / DOC-BK-1 gates pass. |
| **Alternatives considered** | Windows Server as PROD; Git-only “backup”; shared filestore across envs; HA before tested restore; restore `daftar_account_base` |
| **Consequences** | New KI-028; INFRA-* in decision register; DOC-BK-1 points to BDR design; blueprint P0 references both designs; open host/residency/RPO/RTO/Python upgrade decisions |

---

## ADR-023 — Document management & accounting archive design (native attachments first)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-28 |
| **Status** | proposed (design documented; **not** finance/legal/IT-security-approved) |
| **Context** | Daftar needs supporting documents for invoices, payments, bank statements, POs, advances, payroll, assets, inventory, projects, tax filings, and migration evidence on Odoo 20 Community. Enterprise Documents is absent. Native `ir.attachment` (filestore/DB, checksum, parent-record ACL), `mail.thread` / main attachment, and `mail.activity` exist; `account.move` already inherits thread + activity mixins and invoice PDF attachment fields. Syrian Commercial Code Law 33/2007 Art. 19 frames **10-year** retention for commercial books and a conditional Ministry-approved electronic-copy route; Labor Law 17/2010 Art. 91 requires employee files **≥1 year** after termination. Broader tax retention and e-archive legal validity for Odoo filestore remain open. |
| **Decision** | Adopt [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md): (1) **native-first** attachments/chatter/activities; (2) no Enterprise Documents/OCR dependency; (3) no parallel binary storage engine; (4) optional thin **`daftar_document_archive`** only after DOC-MOD-1 (checklists, required-docs gates, retention metadata, missing/expiry reports, unlink soft-block); (5) configurable retention classes — do not invent statutory periods; Art. 19 / Art. 91 cited with confidence tags; TAX-RET-1 / DOC-LEGAL-1 / DOC-ELEC-1 before GO claims; (6) never claim WORM/legal immutability without SEC-AUDIT-1; (7) never restore `daftar_account_base`. |
| **Alternatives considered** | Enterprise Documents; full custom DMS/filestore; claim Odoo = Ministry e-books without advice; restore `daftar_account_base` |
| **Consequences** | New KI-027; DOC-* in decision register; security/tax designs cross-linked; module registry gains conditional archive addon; policies remain unapproved |

---

## ADR-022 — Bank reconciliation & treasury management design (Community native-first)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-28 |
| **Status** | proposed (design documented; **not** finance/legal-approved) |
| **Context** | Daftar needs multi-currency (USD/SYP) bank and cash operations, outstanding receipt/payment clearing, internal transfers, statement matching, petty cash, and treasury controls on Odoo 20 Community. Fresh read-only SQL on `odoo_20` (**2026-11-28**) confirms **101401** Bank (`asset_cash`, journal default), **101402** Suspense, **101403** Outstanding Receipts, **101404** Outstanding Payments, **101701** Funds in Transit, FX **441000/641000**, cash difference **442000/642000**, bank fees **620000**. Community ships journals, payments, statements, reconcile APIs, and reconcile models, but **not** the Enterprise reconciliation widget, online bank sync, or QIF/OFX import packs. An early CoA/treasury draft inverted Bank↔utility codes; that was a documentation error (DB unchanged since 2026-11-23). |
| **Decision** | Adopt [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](../04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md): (1) native payments + outstanding **101403/101404** + statement matching via suspense **101402** onto bank **101401**; (2) internal transfers via **101701**; (3) NEW **101200** SYP bank and **101510** cash when CoA approved; (4) no Enterprise banking dependencies; (5) defer `daftar_cash_bank` until P4 UX trial (TREAS-UX-1 / KI-006); (6) treasury SoD with security design; (7) treasury reports reconcile to posted GL via `daftar_account_reports` extracts; (8) never restore `daftar_account_base`. Open TREAS-* remain. |
| **Alternatives considered** | Depend on Enterprise recon/sync/import; build custom payment/recon engine; treat **101404** as the operating bank (rejected — contradicts live inventory; 101404 is Outstanding Payments); restore `daftar_account_base` |
| **Consequences** | Blueprint P4 gains detailed treasury design; KI-026; ADR-022 / TREAS-* in register; liquidity evidence locked to 2026-11-28 SQL; NEW accounts gated on CoA approval; policies remain unapproved |

---

## ADR-021 — Syrian tax & statutory accounting design (native tax engine first)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 |
| **Status** | proposed (design documented; **not** finance/legal-approved; **no rates activated**) |
| **Context** | Daftar (Syria) has no `l10n_sy*` pack (ADR-003, KI-004). Management CoA proposes tax/payroll placeholders (131000/251000/252000/230xxx) but fiscal country, applicable taxes, rates, e-invoice duties, and statutory SYP presentation remain open. Odoo 20 Community ships a full `account.tax` engine (groups, repartition, tags, fiscal positions, cash basis, `tax_lock_date`) plus Generic Tax Report **definitions**, but **not** Enterprise tax closing UI and **not** Syrian filing forms. Inventing VAT-like rates or assuming Decree 11 consumption duty / e-link mandates apply to Daftar would be unsafe. |
| **Decision** | Adopt [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](../03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md): (1) research Syrian frameworks with sources/confidence — **do not** treat cited rates as Daftar config; (2) prefer **native** Community tax engine for any approved invoice/bill taxes; (3) payroll statutory via `daftar_payroll_accounting` after legal rates; CIT via misc JE; (4) management tax ledger/summary via reports extracts — Generic Tax Report ≠ Syrian law; (5) **defer** speculative `l10n_sy` / tax localization module (TAX-MOD-1) until a verified gap; (6) **GATE-TAX-LEGAL-1** + CV-* checklist before production tax activation; (7) never restore `daftar_account_base`. Open C-TAX-* / TAX-* remain. |
| **Alternatives considered** | Blind copy of neighbor `l10n_*`; invent VAT pack; build localization module before legal confirmation; claim Community Generic Tax Report is statutory |
| **Consequences** | KI-004 / C-TAX-* gain a design baseline without approval; RPT-TAX-1 clarified; blueprint P1/P4/P8/P10/P12 tax gates reference GATE-TAX-LEGAL-1; no DB tax config in this task |

---

## ADR-020 — Opening balances & accounting data migration design (native-first cutover)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 |
| **Status** | proposed (design documented; **not** finance/legal-approved) |
| **Context** | Final spec audit (2026-11-26) found company-wide opening trial balance / migration design missing (only FA-OPEN-1 and CoA packaging notes existed). Daftar will cut over to Odoo 20 Community with USD books and SYP transactions, existing 50-account `generic_coa` (Preserve + Add proposed), and multiple subledgers (AR/AP, banks, advances, inventory, assets, payroll, projects). Community provides opening move (`account_opening_date`, `opening_debit`/`credit`, auto **999999** balancer, opening bank statements) plus `base_import` / invoice / AML / CoA templates; it does **not** provide an Enterprise migration cockpit, asset register import, or payroll engine. |
| **Decision** | Adopt [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](../04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md): (1) Finance-owned cutover date \(D\) with opening move on \(D-1\); (2) default **BS + open subledgers** (MIG-MODE-1) — open invoices/bills for AR/AP, **no dual summary GL**; (3) do not repost full historical P&L unless MIG-HIST-1 explicitly chooses otherwise; (4) native opening fields + import templates first; audited scripts only if needed; **no** new migration module unless MIG-TOOL-1 proves a gap; (5) inventory/asset/payroll/WIP openings follow domain designs and remain policy-gated; (6) INT-* reconciliation pack and A-MIG-* acceptance before unlock; (7) never restore `daftar_account_base`. Open MIG-* items remain. |
| **Alternatives considered** | Summary-only TB without open invoices; full multi-year P&L repost; custom `daftar_data_migration` module day one; Enterprise migration apps |
| **Consequences** | Blueprint P12 gains detailed cutover design; new KI-024; ADR-020/MIG-* enter decision register; production cutover blocked on CoA/currency and domain policy gates; no balances invented; policies remain unapproved |

---

## ADR-019 — Security, permissions & audit controls design (native-first; thin `daftar_security_access`)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 |
| **Status** | accepted for **DEV implementation** 2026-11-30 (`daftar_security_access` on `odoo_20`); **not** finance/legal/HR/IT-security GO-approved |
| **Context** | Daftar needs roles, SoD, approval thresholds, period locks, audit visibility, and confidentiality across AR/AP, cash, advances, assets, inventory, payroll, budgets, and reports on Odoo 20 Community. Native `res.groups` / `ir.access` / field `groups=` / multi-company domains / lock-date engine / chatter / restrictive audit trail / hash exist. Community gaps: `group_account_manager` does not imply `group_account_user` (ADR-007/KI-005); no maker-checker ACL split on post; no Closing Lock Dates UI; no Enterprise Approvals/Studio/auditlog. Former grant wizard lived in deleted `daftar_account_base` — must not restore (ADR-010). |
| **Decision** | Adopt [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md): (1) **Native-first** security; (2) twelve business roles with privilege packs — never grant `base.group_system` to normal accounting users; (3) SoD via ACL + record rules + state machines + constraints where modules exist, else SOP/detective for core AR/AP pilot (align W-APPR-1); (4) configurable approval matrix with finance-owned thresholds (SEC-THRESH-1); (5) Controller owns locks (W-LOCK-1); (6) thin **`daftar_security_access`** for role packs/grant UX, matrix, lock UI — does **not** reimplement Odoo security engines; (7) do not claim audit trail/hash legally tamper-proof without SEC-AUDIT-1; (8) do not restore `daftar_account_base`. |
| **Alternatives considered** | SOP + native groups only; duplicate role logic only inside each feature module; restore `daftar_account_base` grant wizard; depend on Enterprise Approvals/Studio |
| **Consequences** | DEV: module installed; KI-005 mitigated via packs; SEC-THRESH-1 / SEC-AUDIT-1 / KI-022 still block GO claims; domain SoD waits on later modules |
| **Evidence** | [F02_DEV_PACKAGE.md](../04-domains/F02_DEV_PACKAGE.md) |

---

## ADR-018 — Financial reports & management dashboards design (Community custom; no Enterprise `account_reports`)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 |
| **Status** | proposed (design documented; **not** finance/legal-approved) |
| **Context** | Daftar needs BS, P&L, TB, GL, Partner Ledger, Aged AR/AP, Cash Flow, bank/cash extracts, management profitability/budget boards, and role dashboards on Odoo 20 Community. Community provides AML/analytic pivots, Invoice/Cashflow Analysis, Partner Ledger **list**, `account.report` **definition** models + Generic Tax Report data, and cash-flow **tags**, but **no** Enterprise `account_reports` runner/UI (KI-003). Dashboard soft-links to P&L/Aged are absent gracefully. CoA preserves **999998** / **999999**. Budgets use \(Avail = B - A - C - R - V\) (ADR-017). |
| **Decision** | Adopt [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md): (1) **Custom** `daftar_account_reports` statement engine reading posted `account.move.line` (no GL duplicate); (2) management reports separate GL / analytic / commitment / forecast / timesheet layers; (3) CFS **indirect pilot** with explicit classification maps — **not** prefix-only and **not** raw unverified generic tags; (4) treat **999998** (RE) / **999999** (unaffected CYE) per design §5.7 without double-counting profit; (5) `daftar_financial_dashboard` remains late Phase 9 consumer of the same services; (6) no Enterprise `account_reports`; do not restore `daftar_account_base`. Open RPT-* items remain for finance/legal. |
| **Alternatives considered** | Spreadsheet-only statements; depend on Enterprise Accounting reports; reimplement full Enterprise OWL report stack on incomplete Community `account.report`; classify cash flow by account code prefixes alone |
| **Consequences** | Roadmap Phase 3 becomes design-complete; implementation blocked on CoA/maps, RPT-* sign-off, and data volume for management reports (KI-012); matrix #11 remains CUSTOM; policies remain unapproved |

---

## ADR-017 — Budget management & financial controls design (Community custom; no Enterprise budget)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 |
| **Status** | proposed (design documented; **not** finance/legal-approved) |
| **Context** | Daftar needs company/department/project operating and capital budgets, revisions, commitment vs actual vs available, and warn/block spend controls with exceptions. Odoo 20 Community has **no** `account_budget` module (settings upsell only); analytic actuals, PO open qty/amounts, and project `allocated_hours` exist but are not monetary budgets or encumbrance. On `odoo_20`, `account`/`analytic` installed; purchase/project/stock/HR often **uninstalled** (KI-012/KI-019). CoA and analytic designs exist but are unapproved/unimplemented. |
| **Decision** | Adopt [BUDGET_MANAGEMENT_DESIGN.md](../04-domains/BUDGET_MANAGEMENT_DESIGN.md): (1) **Custom** `daftar_budget_management` for budget headers/lines, revisions, reservations (optional), exceptions, and control config; (2) **Native** sources for \(A\) (posted AML/AAL), \(C\)/\(R\) (POL qty ordered/received/invoiced), never payments; (3) budgets **never** post GL on approve/activate; (4) anti double-count Path 1/2 aligned with ADR-015; (5) Daftar-native design preferred over Enterprise/`account_budget_oca` unless BUD-OCA-1 reverses; (6) do not restore `daftar_account_base`. Open BUD-* items remain for finance. |
| **Alternatives considered** | Spreadsheet-only budgets; Enterprise Accounting Budget; adopt OCA `account_budget_oca` as base; encumbrance GL postings on PO confirm |
| **Consequences** | Roadmap Phase 7b becomes design-complete; implementation blocked on CoA, analytic seed, purchase/project install, BUD-* sign-off; matrix budgets row remains CUSTOM; policies remain unapproved |

---

## ADR-016 — Payroll & employee accounting design (Community custom; no Enterprise payroll)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 |
| **Status** | proposed (design documented; **not** finance/legal/HR-policy-approved) |
| **Context** | Daftar needs employee masters, salary structure, monthly payroll GL, settlements (advances/reimbursements/termination), and project labor costing without double expense. Odoo 20 Community provides `hr` (with `hr.version` wage — **no separate `hr_contract` module**), attendance/leave/work entries, `hr_timesheet` analytic labor (`-(hours×hourly_cost)`), and `hr_expense`. **No** `hr_payroll*` / payslips in this Community tree (source + runtime verified 2026-11-26). On `odoo_20`, HR apps are **uninstalled**; `account`/`analytic` installed. CoA already reserves **230000/230100/230200/630000** and NEW **512000/612100/111500/214xxx** (ADR-012/013/015). |
| **Decision** | Adopt [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md): (1) **Native** HR masters, attendance/leave inputs, timesheets, expenses; (2) **Custom** `daftar_payroll_accounting` for payroll run calculation/import, approval, and GL posting via native `account.move` (calculation layer separate from posting); (3) recoveries via `daftar_employee_advances` (ADR-013); (4) **Pay-Split** (or Pay-Reclass) between **512000** and **630000** so timesheet analytic is not a second GL expense; (5) no Enterprise payroll; do not invent Syrian statutory rates; do not restore `daftar_account_base`. Open PAY-* items remain for professionals. |
| **Alternatives considered** | Manual JE-only payroll forever; Enterprise `hr_payroll`; spreadsheet-only with no GL bridge; posting timesheet analytic amounts as GL payroll; merging advances into payroll module |
| **Consequences** | Roadmap Phase 8 becomes design-complete; implementation blocked on CoA, HR/timesheet install, statutory/legal sign-off, PAY-PROD-1; matrix #15 remains CUSTOM; policies remain unapproved |

---

## ADR-015 — Inventory management & project cost accounting design (Community-native first)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 |
| **Status** | proposed (design documented; **not** finance/legal-approved) |
| **Context** | Daftar needs warehouse materials, USD inventory valuation, project material issues, and project cost/margin visibility. Odoo 20 Community ships `stock`/`stock_account` (periodic & perpetual; AVCO/FIFO/standard; move-value model — **no** `stock.valuation.layer`), `purchase`/`purchase_stock`, and project bridges (`project_purchase`, `project_stock`, `project_stock_account` analytic costs). On runtime `odoo_20` these apps are **uninstalled** (KI-012). Community `project_account` does **not** implement a profitability pack (KI-013). Enterprise budget/profitability absent. CoA reserves **110100/110200/110500** and NEW **511xxx** (ADR-012). |
| **Decision** | Adopt [INVENTORY_AND_PROJECT_COSTING_DESIGN.md](../04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md): (1) **Native-first** inventory & procurement & project material analytic (install/configure stock+purchase+project bridges when approved); (2) prevent double costing via Path 1 (stock then issue) vs Path 2 (direct bill) SOP; (3) thin optional **`daftar_project_costing`** only for cost sheet/margin, config defaults, and WIP helpers **if** C-REV-1 requires — after native pilot (PC-MOD-1); (4) budgets remain `daftar_budget_management`; (5) revise C-INV-1 lean toward **keep** inventory accounts when stock go-live approved; (6) do not rebuild stock/analytic/GL; do not restore `daftar_account_base`. Open INV-* / C-REV-1 remain for finance. |
| **Alternatives considered** | Spreadsheet-only inventory; force Enterprise Accounting; custom stock engine; always expense materials (no warehouse); build full WIP/% completion before pilot |
| **Consequences** | Roadmap gains inventory/project-cost design phase; implementation blocked on CoA, KI-012 Project install, INV-VAL-1/INV-COST-1; custom module deferred until native pilot proves gaps |

---

## ADR-014 — Fixed asset management & depreciation design (Community custom)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 |
| **Status** | proposed (design documented; **not** finance/legal-approved) |
| **Context** | Daftar needs a PPE register, capitalization controls, straight-line depreciation, custody/transfers, impairment, and disposal gain/loss. Odoo 20 Community provides `asset_fixed` / `expense_depreciation` account types and manual bills/JEs, but **no** `account_asset` module (source-verified 2026-11-26). CoA already reserves **151xxx / 152xxx / 619000** (ADR-012). Tax/statutory lives must not be invented (C-FA-1). |
| **Decision** | Adopt [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md) as the working design: (1) **Custom** `daftar_asset_management` for register, categories, schedules, cron/wizards, assignment/transfer, improvement, impairment, disposal; (2) **Native** `account.move` for all postings; (3) default **straight-line** / cost model; (4) propose NEW free P&L accounts **451000** / **619100** / **619200**; (5) open FA-* policy items for finance/Syrian adviser; (6) do not use Enterprise Assets; do not restore `daftar_account_base`. |
| **Alternatives considered** | Manual JE-only with spreadsheet register; vendor Enterprise Accounting; clone full Enterprise asset UX; dual tax+management books from day one |
| **Consequences** | Roadmap Phase 6 scope clarified; implementation blocked on CoA/FA policy approval and FA-LIFE-1/FA-CAP-1; matrix #13 remains CUSTOM; policies remain unapproved |

---

## ADR-013 — Advances & prepayments design (employee + commercial)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 |
| **Status** | proposed (design documented; **not** finance/legal-approved) |
| **Context** | Daftar needs salary advances, employee expense advances, supplier prepayments, and customer down payments. Community provides sale/purchase down-payment flows and generic payments/reconcile, but **no** employee advance lifecycle and **no** Community payroll. CoA already reserves **111500**, **112000**, **212000**, **214000** (ADR-012). Advances must not be booked as income/expense at issuance. |
| **Decision** | Adopt [ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md) as the working design: (1) **Custom** `daftar_employee_advances` for salary + expense advances (WF-ACC-009-A/B) posting to **111500**, settling vs repayment/payroll/`hr.expense`, overspend via **214000**; (2) **Native-first** supplier advances on **112000** (WF-ACC-018) and customer advances on **212000** via `sale` DP + `downpayment_account_id` (WF-ACC-019); (3) do not abuse Trade Payables for employee advances; (4) do not restore `daftar_account_base`. Open ADV-* legal/tax/payroll decisions remain for professionals. |
| **Alternatives considered** | Manual JE-only for all advances; Enterprise payroll/Approvals; booking customer DP to income; supplier advances only as AP debits; expanding `hr_expense` into an advance engine |
| **Consequences** | Phase 5 module scope clarified; commercial pilot can proceed with config/SOP after CoA approval; employee advances blocked on module + legal sign-off; policies remain unapproved |

---

## ADR-012 — Daftar management Chart of Accounts design (from generic_coa)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 (DEV accept note 2026-11-30) |
| **Status** | **DEV working baseline accepted by owner 2026-11-30** (Preserve+Add). Still **not** legal/GO finance-approved for production statutory claims. |
| **Context** | `odoo_20` started with 50 GL accounts from Community `generic_coa`. `generic_coa` is US-oriented and too coarse for Daftar lines (architecture, construction, IT). ADR-003 forbids assuming Syrian legal compliance from generic/neighbor charts. Departments/projects must stay analytic (ADR-009). |
| **Decision** | Adopt [CHART_OF_ACCOUNTS_DESIGN.md](../03-accounting/CHART_OF_ACCOUNTS_DESIGN.md) as the **working management CoA**: **preserve existing account codes** (rename in place), archive placeholders only after impact analysis (e.g. PoS AR `101300`), and add Daftar accounts only on **free** codes. Full renumbering to ideal Daftar bands is optional and requires explicit C-NUM-1 approval. Tax/statutory remain gated (GATE-TAX-LEGAL-1). Package later under a new data module name if needed — **do not restore** `daftar_account_base`. First ADD executed: **101200** Bank SYP (`F01_ADD_101200.md`). |
| **Alternatives considered** | Immediate full renumber while empty; adopt `l10n_lb`/`l10n_jo` as Syrian proxy; encode departments in GL |
| **Consequences** | DEV may add free NEW accounts step-by-step; renumber map is migration-only; GO still needs formal finance/legal; KI-004 remains open |

---

## ADR-011 — Core accounting workflows on Community native first

| Field | Value |
|-------|-------|
| **Date** | 2026-11-26 |
| **Status** | proposed (design documented; awaiting finance approval of open workflow decisions) |
| **Context** | Phase 1 requires end-to-end process design for AR, AP, expenses, liquidity, analytic allocation, overhead, FX, and period controls before custom modules. Community already provides moves, payments, reconcile, analytic distribution, expenses, and multi-currency; Enterprise report/recon widgets and advances/assets/payroll are absent. |
| **Decision** | Document and operate core accounting workflows primarily on **native** Community `account` / `analytic` / `hr_expense` (and optional `project` / `project_account` when D8 accepts). Do not reimplement invoices, bills, payments, or double-entry. Defer custom work to known gaps: `daftar_account_reports`, conditional `daftar_cash_bank`, thin `daftar_expenses`, `daftar_employee_advances`, and thin `daftar_analytic_accounting` seed/validation. Preserve ADR-008/009/010. Open subprocess choices W-APPR-1, W-FX-1, W-OH-1, W-LOCK-1 remain for finance sign-off ([BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md)). |
| **Alternatives considered** | Build parallel AR/AP engines; assume Enterprise Accounting features; restore `daftar_account_base` for process packaging |
| **Consequences** | Specs hold detailed workflow IDs WF-ACC-001..017; implementation stays blocked on CoA/tax, accountant access, currency runtime, and project-app decisions; no custom code in this ADR’s task |

---

## ADR-010 — Do not restore `daftar_account_base`; Phase 1 is design-only

| Field | Value |
|-------|-------|
| **Date** | 2026-11-25 |
| **Status** | accepted |
| **Context** | `daftar_account_base` was briefly implemented then intentionally deleted (`8c83f20`). Specs had drifted to claim it was still implemented. The project is in **Phase 1 — Accounting Foundation Design**. |
| **Decision** | Keep `daftar_account_base` **deprecated**. **Do not restore** it. Do not mark any custom accounting module as `implemented` until code exists under `custom_addons/`. Foundation work continues as documentation/design (audit, analytic design, ADRs). Future modules must not depend on `daftar_account_base`. |
| **Alternatives considered** | Restore Phase 1A from git; keep status `planned` implying rebuild |
| **Consequences** | Registry/roadmap/module spec updated; accountant-access and CoA gaps remain open design topics without that module |

---

## ADR-009 — Flexible analytic departments and projects

| Field | Value |
|-------|-------|
| **Date** | 2026-11-25 |
| **Status** | accepted (design); amended 2026-11-25 after `project` / `project_account` source verification |
| **Context** | Daftar needs costing by department and project, but departments must change without code. Community provides analytic plans/accounts, distribution on moves, and project→Project Plan analytic links. `hr.department` has no analytic link. Source review showed `project.project` inherits `analytic.plan.fields.mixin`, so other root plans (e.g. Departments) already appear as optional columns on the project — no custom Many2one required. |
| **Decision** | Use two root analytic plans: native **Project Plan** for projects, and a **Departments** plan whose analytic accounts are the department masters (create/rename/archive via UI). Optional project→department link uses the **native** Departments-plan field on `project.project` (not a parallel custom field unless UX/validation needs exceed stock). Prefer native distribution for shared costs before building an allocation engine. Do not hardcode department names in Python. Do not patch Odoo core. |
| **Alternatives considered** | Hardcoded four departments in code; use `hr.department` as costing entity; custom `daftar.department` model parallel to analytic; custom `daftar_department_analytic_id` Many2one |
| **Consequences** | Phase 2 `daftar_analytic_accounting` shrinks toward seed data + optional auto-create/validation/UX; structured dept/project P&L still may need `daftar_account_reports`. Full design: [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md). |

---

## ADR-008 — Company currency USD; SYP for transactions

| Field | Value |
|-------|-------|
| **Date** | 2026-11-25 |
| **Status** | accepted (supersedes ADR-004) |
| **Context** | Earlier ADR-004 targeted SYP as company currency. Finance direction for the internal accounting system is USD books with local SYP operational transactions. |
| **Decision** | Set `res.company.currency_id` to **USD**. Activate **SYP** (and other currencies as needed) for document currencies. Analytic line amounts remain in company currency (USD) via standard conversion. FX rate source remains open (manual vs future feed). |
| **Alternatives considered** | SYP company currency (ADR-004); USD reporting only with SYP books |
| **Consequences** | Overview/roadmap/currency wording use USD company + SYP transactions. `daftar_account_base` is deprecated and must not be restored (ADR-010); currency setup is configuration / future modules, not that deleted module. |

---

## ADR-006 — Custom accounting module set (post Community audit)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Status** | accepted (amended 2026-11-25 by ADR-010) |
| **Context** | Audit showed Community has the accounting engine but lacks Syria CoA, legal statement pack, assets, budgets, advances, payroll GL, and Enterprise bank recon widget. |
| **Decision** | Proceed with planned custom modules ordered in `ACCOUNTING_ROADMAP.md`; treat `daftar_cash_bank` and `daftar_expenses` as conditional/thin; do not reimplement invoices/payments/double-entry. Original “start with `daftar_account_base`” path is **superseded**: that module is deprecated and must not be restored. Current Phase 1 focuses on **foundation design** (including analytic design); next implementation candidates follow the roadmap without depending on `daftar_account_base`. |
| **Alternatives considered** | Install Enterprise Accounting; buy third-party accounting suite; build one monolithic finance module; restore deleted base module |
| **Consequences** | No custom module code in tree; CoA/tax and accountant UX remain open; analytic design ready for later implementation approval |

---

## ADR-007 — Do not globally imply group_account_user from group_account_manager

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Status** | accepted |
| **Context** | Community `account.group_account_manager` implies only `group_account_invoice`. Full journal UI needs `group_account_user`. Changing manager implications globally would alter Odoo’s intended Community privilege model for all databases. |
| **Decision** | Leave standard group implications unchanged. Provide Daftar groups (`group_daftar_accountant` / `group_daftar_accounting_admin`) and a grant wizard that assigns them per user. |
| **Alternatives considered** | Make `group_account_manager` imply `group_account_user` via XML inherit; server action only |
| **Consequences** | Explicit assignment required; tested that manager still does not imply account_user after module install |

---

## ADR-005 — Reuse Community accounting engine; no Enterprise

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Status** | accepted |
| **Context** | Daftar needs a complete internal accounting system on Odoo 20 Community without Enterprise or paid Accounting subscription. |
| **Decision** | Use existing Community modules (`account`, `analytic`, `hr_expense`, related) as the double-entry engine. Do not install Enterprise accounting modules. Close Community gaps with custom modules under `custom_addons/`. |
| **Alternatives considered** | Odoo Enterprise Accounting; external accounting software only; forking Enterprise addons |
| **Consequences** | Must custom-build financial statements, assets, budgets, advances, payroll GL; accountant groups must be configured deliberately (`group_account_user` not implied by Administrator alone) |

---

## ADR-004 — Company currency SYP

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Status** | superseded by ADR-008 (2026-11-25) |
| **Context** | Daftar operates in Syria; books should be in Syrian pounds. |
| **Decision** | Target company currency is SYP. Use Odoo `base.SYP` (activate and set on company during setup). Multi-currency remains available for foreign transactions. |
| **Alternatives considered** | USD books with SYP reporting only |
| **Consequences** | Superseded: company currency is now USD with SYP transactions (ADR-008). |

---

## ADR-003 — No Syria localization in Community tree

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Status** | accepted |
| **Context** | Source audit found no `l10n_sy*` module. Neighbor charts (e.g. Lebanon) are not Syrian statutory packages. |
| **Decision** | Treat Syrian / Daftar chart of accounts and taxes as custom data under `custom_addons/` (packaging module TBD — **not** via restoring deprecated `daftar_account_base`). Do not assume `generic_coa` alone is sufficient for production without finance review. |
| **Alternatives considered** | Adopt Lebanon chart as-is; stay on generic CoA indefinitely |
| **Consequences** | Finance must approve CoA/tax design before Phase 1 data freeze |

---

## ADR-001 — Permanent specs knowledge base

| Field | Value |
|-------|-------|
| **Date** | 2026-11-16 |
| **Status** | accepted |
| **Context** | Custom ERP will grow across design, construction, IT, and back-office domains. Agents and developers need shared memory that stays aligned with code. |
| **Decision** | Maintain `custom_addons/specs/` as the official source of truth, enforced by always-applied Cursor rule `.cursor/rules/odoo-specs.mdc`. Documentation updates are mandatory with every custom-module code change. |
| **Alternatives considered** | Ad-hoc chat memory only; wiki outside the repo; documenting only on request |
| **Consequences** | Specs live in git; every feature change must update relevant docs; code remains authority when docs drift |

---

## ADR-002 — Custom code only under `custom_addons/`

| Field | Value |
|-------|-------|
| **Date** | 2026-11-16 |
| **Status** | accepted |
| **Context** | Need a clean boundary between Odoo Community upstream and company-specific ERP. |
| **Decision** | All custom modules live under `custom_addons/`. Do not patch core `odoo/` or standard `addons/` trees for business features. |
| **Alternatives considered** | Editing upstream modules in place |
| **Consequences** | Easier upgrades; clear ownership; `addons_path` must eventually include `custom_addons` |

---

## Template

```markdown
## ADR-XXX — Title
| Field | Value |
|-------|-------|
| **Date** | YYYY-MM-DD |
| **Status** | proposed \| accepted \| superseded \| rejected |
| **Context** | … |
| **Decision** | … |
| **Alternatives considered** | … |
| **Consequences** | … |
```
