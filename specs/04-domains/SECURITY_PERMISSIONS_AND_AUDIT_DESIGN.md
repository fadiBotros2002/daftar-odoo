# Security, Permissions & Audit Controls Design — Daftar

**Status**: `design` + **DEV implemented** (`daftar_security_access` on `odoo_20` 2026-11-30) — **NOT finance/legal/HR/IT-security GO-approved**  
**Date**: 2026-11-26 (design); 2026-11-30 (DEV module)  
**Scope**: Design + thin module. Evidence: [F02_DEV_PACKAGE.md](F02_DEV_PACKAGE.md). No restore of `daftar_account_base`.  
**Company**: Daftar (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community native security (`res.groups`, `ir.access`, field `groups=`, `mail.thread`) + planned custom module groups  
**Related**: [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md), [ACCOUNTING_FEATURE_MATRIX.md](../03-accounting/ACCOUNTING_FEATURE_MATRIX.md), [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md), [DECISIONS.md](../02-decisions/DECISIONS.md) (ADR-007/010/011–018), domain designs (advances, assets, inventory, payroll, budget, reports)

### Principles (preserved)

1. Prefer **native** Odoo 20 Community security first — do not reimplement ACL/record-rule engines.
2. Never grant `base.group_system` (Settings / technical admin) to normal accounting users.
3. Do **not** change global `group_account_manager` implications (ADR-007). Assign `group_account_user` / `group_account_readonly` deliberately.
4. Never restore `daftar_account_base` (ADR-010). A differently named thin security layer may host role packs / grant UX if approved.
5. No Enterprise Approvals, Studio field-security UI, or Enterprise Accounting subscription.
6. Custom modules own their model ACLs/groups; shared cross-cutting controls stay thin.
7. Do **not** claim mail chatter, restrictive audit trail, or hash chains are legally tamper-proof without Syrian legal adviser confirmation (SEC-AUDIT-1).
8. CoA, tax, statutory, and financial policies remain **unapproved**; this design does not approve them.

---

## 1. Business requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| BR-SEC-01 | Named business roles mapped to Odoo groups without over-privileged admins | Must |
| BR-SEC-02 | Role–permission matrix covering AR/AP, cash, JE, analytic, advances, assets, inventory, payroll, budget, reports | Must |
| BR-SEC-03 | Segregation of duties (SoD) for create vs approve vs pay vs reconcile vs master-data change | Must |
| BR-SEC-04 | Configurable approval thresholds (amount / document type / exception) | Must |
| BR-SEC-05 | Posted move immutability via SOP + native controls; proper reversals | Must |
| BR-SEC-06 | Period / fiscal / tax / hard lock ownership and exceptions | Must |
| BR-SEC-07 | Audit visibility (chatter, audit trail menu, custom event logs where native gaps) | Must |
| BR-SEC-08 | Attachment requirements for high-risk docs (disposal, advances, exceptions) | Must — detail [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) ADR-023 |
| BR-SEC-09 | Duplicate invoice/payment safeguards | Must |
| BR-SEC-10 | Multi-currency rate change restricted and auditable | Must |
| BR-SEC-11 | Bank/cash reconciliation access separated from payment approval where practical | Must |
| BR-SEC-12 | Confidentiality: wages, private HR, own-only advances, project/dept scoped reports | Must |
| BR-SEC-13 | No sensitive leakage via dashboards, search, attachments, exports, or RPC | Must |
| BR-SEC-14 | Access-control test cases under multiple roles | Must |
| BR-SEC-15 | Migration/upgrade safeguards for groups and rules | Should |

**Out of scope for this design:** rebuilding Odoo ACL engine; Enterprise Approvals/Studio; full SIEM; claiming cryptographic legal non-repudiation; Syrian statutory auditor certification of the log.

---

## 2. Odoo 20 Community capability analysis (source-verified)

**Verification date**: 2026-11-26  
**Tree**: `addons/` + `odoo/addons/` under this workspace.  
**Note**: Odoo 20 folds classic `ir.model.access` + `ir.rule` into **`ir.access`** rows (CSV/XML). Multi-company “record rules” appear as `ir.access` with empty `group_id` + domain.

### 2.1 Accounting groups (NATIVE)

**Evidence**: `addons/account/security/account_security.xml`

| XML ID | UI name | Implies | Community role |
|--------|---------|---------|----------------|
| `account.group_account_readonly` | Show Accounting Features - Readonly | `base.group_user` | Read journals/items/reports menus |
| `account.group_account_invoice` | Invoicing | `base.group_user` | Invoice/bill/payment CRUD |
| `account.group_account_basic` | Basic | `group_account_invoice` | Bank statement CRUD, basic recon |
| `account.group_account_user` | Show Full Accounting Features | `basic` + `readonly` | Full accountant (misc JE UI) |
| `account.group_account_manager` | Administrator | **`group_account_invoice` only** | CoA/journals/taxes/config |
| `account.group_account_secured` | Show Inalterability Features | — | Hash / secured entries |
| `account.group_validate_bank_account` | Validate bank account | implied by `base.group_system` | Bank account validation |

**Critical Community fact (ADR-007 / KI-005):** `group_account_manager` does **not** imply `group_account_user` / `readonly` / `basic`. Users labeled “Accounting / Administrator” may lack misc JE menus and bank-statement write unless those groups are assigned explicitly. Enterprise `account_accountant` (which rewires implications) is **absent**.

### 2.2 Move / payment / journal ACL (NATIVE)

**Evidence**: `addons/account/security/ir.access.csv`

| Model | Readonly group | Invoice group | Manager notes |
|-------|----------------|---------------|---------------|
| `account.move` | r | **crud** | Company domain `company_id in company_ids` |
| `account.move.line` | r | **crud** | Same |
| `account.payment` | r | **crud** | Same |
| `account.journal` | r (readonly + invoice) | — | **crud** only manager |
| Bank statements | r (readonly + invoice) | — | **crud** on `group_account_basic` |
| Currency rates | — | — | **crud** on `group_account_manager` (+ `base.group_system`) |
| Lock exceptions | r user | — | create manager; revoke manager |

**Implication:** Community does **not** separate “create invoice” from “post invoice” at ACL level — both require `group_account_invoice` and `_post` checks the same group. Maker-checker is **not** native.

### 2.3 Posting, reset, reverse (NATIVE methods; weak SoD)

**Evidence**: `addons/account/models/account_move.py`, views

| Action | Method / UI | Group gate |
|--------|-------------|------------|
| Post | `action_post` → `_post` | `group_account_invoice` (AccessError otherwise); misc list Post often `group_account_user` |
| Reset to draft | `button_draft` | `group_account_invoice`; blocked if `inalterable_hash` / exchange move / cancel-request |
| Cancel | `button_cancel` | `group_account_invoice` |
| Reverse | `action_reverse` + `account.move.reversal` | `group_account_invoice` |
| Review state | `review_state` | Review: `group_account_user` or manager; Supervise: **manager only** (when company `set_to_review_documents`) |

**NATIVE vs CUSTOM:** Engine exists. Formal dual-control before post = **CUSTOM** or organizational SOP (W-APPR-1 / SEC-APPR-1).

### 2.4 Lock dates (NATIVE backend; UI gap)

**Evidence**: `addons/account/models/company.py` — fields with `tracking=True` on `mail.thread` company.

| Field | Soft/Hard | Behavior |
|-------|-----------|----------|
| `fiscalyear_lock_date` | Soft | Global soft lock; soft locks typically shift accounting date / warn |
| `tax_lock_date` | Soft | Tax-affecting posted lines checked (`_check_tax_lock_date`) |
| `sale_lock_date` | Soft | Sales journals |
| `purchase_lock_date` | Soft | Purchase journals |
| `hard_lock_date` | **Hard** | Irreversible; no lock exceptions |

**Exceptions:** `account.lock_exception` — create/revoke by `group_account_manager`; hard lock not exceptionable.

**Who can write company locks:** company write is Settings-level (`base.group_erp_manager` ACL on `res.company`). **No Community Closing → Lock Dates UI** under `addons/account` (Enterprise Closing kit). → Backend **NATIVE**; usable Controller UI often **CUSTOM** (SEC-LOCK-UI-1).

### 2.5 Audit trails (NATIVE — limited)

| Capability | Status | Notes |
|------------|--------|-------|
| `mail.thread` / chatter on `account.move` | NATIVE | Header fields tracked (`state`, amounts, partner, currency, …); line helpers track qty/price/analytic |
| `audit_trail_message_ids` + Review → Control menu | NATIVE | Visible to `group_account_readonly` |
| `restrictive_audit_trail` / `force_restrictive_audit_trail` | NATIVE | Restricts unlink/reset after posted-once |
| Journal `restrict_mode_hash_table` + `inalterable_hash` | NATIVE | Chain hash; `group_account_secured` |
| OCA `auditlog` / full model change log | **Absent** | CUSTOM if required |
| Enterprise Approvals app | **Absent** | CUSTOM states/activities |
| Studio field-level security UI | **Absent** | Use field `groups=` / view `groups` |

**Do not claim** restrictive audit trail or hash as legally tamper-proof without SEC-AUDIT-1.

### 2.6 Multi-company (NATIVE)

Company domains on moves, payments, journals (`parent_of` where hierarchical), accounts, taxes, statements — **NATIVE**. Journal-level “only my journals” segregation — **CUSTOM** if required (SEC-JRNL-1).

### 2.7 Analytic, purchase, stock, project, HR (NATIVE when installed)

| App | Groups | Confidentiality notes |
|-----|--------|----------------------|
| Analytic | `analytic.group_analytic_accounting` | Enable feature; ACL on plans/accounts/lines |
| Purchase | `purchase.group_purchase_user` / `_manager` | Optional `po_double_validation` amount threshold |
| Stock | `stock.group_stock_user` / `_manager` | |
| Project | `project.group_project_user` / `_manager` | `privacy_visibility` domains |
| HR | `hr.group_hr_user` / `hr.group_hr_manager` | Public employee facade for all users; **wage** field `groups="hr.group_hr_manager"`; private PII → `group_hr_user` |

Runtime on `odoo_20`: HR / purchase / stock / project often **uninstalled** (KI-012 / KI-019) — ACLs exist in source but inactive until install.

### 2.8 Native vs custom summary

| Need | Verdict |
|------|---------|
| Group hierarchy & multi-company isolation | **NATIVE** |
| Invoice/bill/payment CRUD + post | **NATIVE** (same group — weak SoD) |
| Misc JE / bank statement write | **NATIVE** if `group_account_user` / `basic` assigned |
| Field-level wage / HR PII | **NATIVE** |
| Chatter + restrictive audit + hash | **NATIVE** (not proven legal non-repudiation) |
| Lock-date engine | **NATIVE**; Controller UI often **CUSTOM** |
| Maker-checker / approval matrix | **CUSTOM** (+ SOP) |
| Role packs without global imply change | **CUSTOM** thin layer or manual assignment SOP |
| Journal-level ACL | **CUSTOM** if needed |
| Full cross-model auditlog | **CUSTOM** |
| Domain module SoD (advances/assets/payroll/budget) | **CUSTOM** in those modules |

---

## 3. Proposed Daftar business roles

Business roles are **logical personas**. Each maps to a **privilege pack** of native + planned Daftar groups. Users receive packs; they do **not** receive `base.group_system` unless they are System Administrators.

| # | Business role | Intent | Must NOT have |
|---|---------------|--------|---------------|
| R1 | System Administrator | Technical Settings, installs, debug | Day-to-day posting of operational docs (policy) |
| R2 | Finance Controller | Period lock, exceptions, disposal/impairment, budget activate, report maps, SoD oversight | Routine invoice typing as primary job (optional dual hat — SEC-DUAL-1) |
| R3 | Accountant | Full accounting features: misc JE, invoices, bills, payments, reconcile, analytic | Settings admin; wage master edit; sole payroll approve if also calculator |
| R4 | Accounts Payable Clerk | Vendor bills, refunds, AP payments draft, PO bill matching | Customer invoice mass create; CoA edit; lock dates; misc JE (unless granted) |
| R5 | Accounts Receivable Clerk | Customer invoices, credit notes, AR receipts | Vendor bill mass create; CoA edit; lock dates |
| R6 | Cashier / Treasury | Register payments, cash/bank journals, remittances | Approve own prepared payment above threshold; edit CoA; wage data |
| R7 | Procurement Officer | RFQ/PO, vendor master (limited), receipts coordination | Post bills as sole control above threshold; GL config |
| R8 | Project Manager | Own projects, analytic visibility, timesheets oversight, budget draft for project | Company-wide GL; all-employee wages; all projects if private |
| R9 | Department Manager | Own department analytic / expense approvals / dept budget draft | Other departments’ confidential data; GL config |
| R10 | HR Manager | Employees, versions/wages, HR approve payroll | Post payroll GL unless also Finance; Settings admin |
| R11 | Employee | Own expenses, own advances, own timesheets, public employee directory | Others’ advances/wages; post accounting |
| R12 | Internal Auditor / Read-only reviewer | Read accounting, audit trail, reports; no post | Create/post/pay/approve operational docs |

### 3.1 Privilege pack → native / Daftar groups (proposed)

| Role | Native groups (minimum) | Planned Daftar groups | Notes |
|------|-------------------------|---------------------|-------|
| R1 System Admin | `base.group_system` | — | Break-glass; dual control offline for production changes |
| R2 Finance Controller | `group_account_readonly` + `group_account_manager` (+ `group_account_user` if must supervise/post) | `group_daftar_budget_controller`, `group_daftar_asset_controller`, `group_daftar_report_manager`, payroll manager/finance as needed | Owns locks (W-LOCK-1) via Settings or custom lock UI |
| R3 Accountant | `group_account_user` (implies basic+readonly+invoice path) | Report user; asset user/manager as assigned; advances accountant | Deliberate `group_account_user` grant (KI-005) |
| R4 AP Clerk | `group_account_invoice` (+ purchase user) | — | Optionally **omit** `group_account_user` to hide misc JE |
| R5 AR Clerk | `group_account_invoice` | — | Same; sales rights if needed |
| R6 Treasury | `group_account_invoice` + ideally `group_account_basic` | `daftar.group_payroll_treasury` when payroll live | Statement write needs basic/user |
| R7 Procurement | `purchase.group_purchase_user` (± manager) | — | Bill post remains Accounting |
| R8 PM | `project.group_project_user` (+ analytic) | Budget user; report management scoped | Record rules: own projects |
| R9 Dept Manager | Analytic + expense approver | Budget user | Record rules: own dept analytic |
| R10 HR Manager | `hr.group_hr_manager` | `daftar.group_payroll_hr_approver` / manager | Wage field already manager-gated |
| R11 Employee | `base.group_user` (+ expense user) | — | Own-only record rules on advances |
| R12 Internal Auditor | `group_account_readonly` (+ report user read) | Read-only on custom models | No invoice CRUD; verify ACL strips write |

**Daftar role-pack composition** (optional module — §8): store these mappings as data so grants are consistent without changing Odoo’s global imply graph.

---

## 4. Role–permission matrix

Legend: **C** create/draft · **R** read · **U** write draft · **P** post/confirm · **A** approve · **X** none · **S** own-scope only

### 4.1 Native accounting & operations

| Function | R1 Admin | R2 Ctrl | R3 Acct | R4 AP | R5 AR | R6 Treas | R7 Proc | R8 PM | R9 Dept | R10 HR | R11 Emp | R12 Aud |
|----------|----------|---------|---------|-------|-------|----------|---------|-------|--------|--------|--------|---------|
| CoA / journals / taxes | C/U | A/U | R | X | X | X | X | X | X | X | X | R |
| Currency rates | C/U | A/U | R* | X | X | X | X | X | X | X | X | R |
| Customer invoice | — | R/A† | C/U/P | X | C/U/P | R | X | R S | X | X | X | R |
| Vendor bill | — | R/A† | C/U/P | C/U/P | X | R | R | R S | X | X | X | R |
| Customer/vendor payment | — | R/A† | C/U/P | C/U‡ | C/U‡ | C/U/P | X | X | X | X | X | R |
| Misc journal entry | — | R/A | C/U/P | X | X | X§ | X | X | X | X | X | R |
| Bank statement / recon | — | R | C/U/P | R | R | C/U/P | X | X | X | X | X | R |
| Analytic distribute | — | R | C/U | U | U | X | U | R S | R S | X | X | R |
| Lock dates | Tech/Ctrl | **Own** | X | X | X | X | X | X | X | X | X | R |
| Lock exceptions | — | A | R | X | X | X | X | X | X | X | X | R |
| Audit trail menu | R | R | R | R‖ | R‖ | R‖ | X | X | X | X | X | R |

\* Rate **write** = Controller / Accounting Admin (`group_account_manager`), not every Accountant.  
† Approval = policy/threshold (SEC-APPR-1), not native ACL.  
‡ Draft/prepare only when SoD-PAY-1; above threshold needs second actor.  
§ Treasury misc only if explicitly packed with `group_account_user` (discouraged).  
‖ If they have readonly; invoice-only users may lack audit menu.

### 4.2 Custom / designed modules

| Function | R2 Ctrl | R3 Acct | R6 Treas | R8 PM | R9 Dept | R10 HR | R11 Emp | R12 Aud | Other |
|----------|---------|---------|----------|-------|--------|--------|--------|---------|-------|
| Employee advances | A / all | Settle / all | Pay | A team S | A team S | Salary adv A | C/R S | R | SoD: A ≠ Pay |
| Supplier/customer advances | A thresh | P / apply | Pay | — | — | — | — | R | Native docs |
| Fixed assets register | Controller ops | User/Manager | — | Custody S | — | — | — | R | Disposal = Controller |
| Depreciation post | A / review | Prepare | — | — | — | — | — | R | FA-AUTO-1 |
| Stock / PO | — | Bill P | — | Project PO | — | — | — | R | R7 creates PO |
| Project cost sheet | R all | R | — | S | S | — | — | R | Thin custom later |
| Payroll run | Finance A / post | — | Pay nets | X wages | X | HR A / calc | X | R limited | Calc ≠ A ≠ Pay |
| Budgets | Activate / ctrl | R | — | Draft S | Draft S | — | — | R | Prep ≠ A ≠ activate |
| Budget exceptions | A | R | — | Request S | Request S | — | — | R | ≠ requestor |
| Financial reports run | R/A maps | R run | R cash | Mgmt S | Mgmt S | — | X | R | Config ≠ sole poster |
| Dashboards | All KPI | Ops KPI | Liquidity | Project S | Dept S | HR KPI | Self | Audit KPI | Record rules |

Detailed group XML names remain in domain designs (ADR-013…018); this matrix is the cross-cutting authority.

---

## 5. Segregation of Duties (SoD)

### 5.1 Conflict matrix

| ID | Conflict | Prevent technically? | Workflow / state machine? | Organizational policy only? |
|----|----------|----------------------|---------------------------|-----------------------------|
| SoD-INV-1 | Invoice create vs approve (above threshold) | Partial — same ACL today | Yes — review_state / activities / custom approve | Threshold policy SEC-APPR-1 |
| SoD-PAY-1 | Payment prepare vs approve | Partial | Yes — payment states / dual user | Cash policy / treasury design |
| SoD-PAY-2 | Payment approve vs bank reconciliation | Soft — different menus/groups if Treasury≠Accountant | Assign packs so recon uses Accountant/Controller | Yes — [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) |
| SoD-PAY-3 | Same user posts vendor bill and pays it above threshold | Custom constraint optional | Activity + report exception | Yes for pilot |
| SoD-BANK-1 | Bank master (`res.partner.bank`) change vs payment execute | Partial — `group_validate_bank_account` | Chatter + dual control | Treasury design TREAS-* |
| SoD-SAL-1 | Salary calculation vs HR/Finance approval | Yes — payroll groups + states | Yes (WF-ACC-011) | — |
| SoD-SAL-2 | Payroll approve vs net payment | Yes — treasury vs finance groups | Yes | — |
| SoD-ADV-1 | Advance request vs approve | Yes — record rules + state | Yes | — |
| SoD-ADV-2 | Advance approve vs pay | Yes — `approver_id != payer_id` | Yes (ADV SoD-1) | — |
| SoD-ADV-3 | Own advance sole settle/approve | Yes — block self | Yes | — |
| SoD-BUD-1 | Budget prepare vs approve vs activate | Yes — groups + states | Yes | — |
| SoD-BUD-2 | Budget exception requestor ≠ approver | Yes — hard rule | Yes | — |
| SoD-BUD-3 | Budget approve vs revision above %/$ | Partial | Yes — revision workflow | Thresholds BUD-APPR-1 |
| SoD-FA-1 | Asset draft vs capitalize approve | Yes — asset groups | Yes | FA-CAP-1 |
| SoD-FA-2 | Disposal/impairment request vs Controller approve | Yes | Yes + attachments FA-DOC-1 | — |
| SoD-JE-1 | Misc JE create vs post | **No** native split | Optional custom / review_state | SOP for pilot (W-APPR-1) |
| SoD-JE-2 | Post vs reverse / reset draft | Weak — same invoice group | Restrictive audit + hash + SOP | Controller review of reversals |
| SoD-MD-1 | Partner / bank / CoA / tax master changes | Journal/CoA = manager ACL | Chatter on company/partners | Dual control offline for sensitive masters |
| SoD-FX-1 | FX rate change vs posting at that rate | Rate write = manager | Chatter tracking | Controller owns rates |
| SoD-RPT-1 | Report map config vs sole posting authority | Report manager ≠ only accountant | SOP | ADR-018 |

### 5.2 Technical enforcement tiers

| Tier | Meaning | Examples |
|------|---------|----------|
| T1 — ACL / groups | Impossible without group | Wage field; CoA CRUD; statement CRUD |
| T2 — Record rules | Row invisible / non-writable | Own advances; project privacy; company_id |
| T3 — State machine | Action blocked by state/user | Advance pay without approved; payroll post without finance approve |
| T4 — Python constraint | Same-user conflict raise | Approver ≠ payer; exception ≠ requestor |
| T5 — SOP / detective | Allowed but monitored | Invoice create=post same user below threshold; exception reports |

Pilot lean (aligns W-APPR-1): **T5 + native review_state** for core AR/AP; **T3/T4** mandatory for advances, payroll, budgets, asset disposal when those modules ship.

---

## 6. Approval matrix design

### 6.1 Configurable matrix (logical model)

Proposed config entity (lives in thin `daftar_security_access` or per-module until shared):

| Field | Purpose |
|-------|---------|
| `document_type` | vendor_bill, customer_invoice, payment, expense, advance, po, stock_adjust, asset_capex, asset_disposal, payroll_run, budget, budget_exception, fx_rate, … |
| `company_id` | Multi-company ready |
| `currency_id` / `amount_min` / `amount_max` | Threshold band in **company currency USD** |
| `approver_role` / `approver_group_id` | Who may approve |
| `require_attachment` | Boolean |
| `require_dual` | Second approver |
| `block_self_approve` | Default true |
| `active` | Soft archive |

**Placeholder thresholds — finance must set (SEC-APPR-1); not approved:**

| Document | Band (USD illustrative) | Approver | Notes |
|----------|-------------------------|----------|-------|
| Vendor bill / AP payment | 0–X | Accountant | SOP |
| Vendor bill / AP payment | X–Y | Accountant + Manager | Dual |
| Vendor bill / AP payment | >Y | Finance Controller | |
| Customer credit / write-off | >X | Controller | |
| Employee advance | 0–X | Manager | Pay ≠ Approver |
| Employee advance | >X | Manager + HR/Controller | ADV-APPR-1 |
| Supplier advance | >X | Purchase Mgr + Finance | ADV SoD-3 |
| PO | Native `po_double_validation` ± Daftar | Purchase manager | Not full matrix |
| Stock adjust/scrap | >X | Controller | INV-ADJ-1 |
| Asset capitalize | ≥ FA-CAP-1 | Asset manager / Controller | |
| Asset disposal / impairment | Any | **Controller** | Attachments mandatory |
| Payroll run | Any | HR then Finance | Calc ≠ Finance ≠ Treasury |
| Budget activate | Any | Controller | |
| Budget revision | >% or >$ | Controller (+ CFO if SEC-CFO-1) | BUD-APPR-1 |
| Budget exception | Any | Controller ≠ requestor | |
| FX rate create/write | Any | Accounting Admin / Controller | Chatter |

### 6.2 State machines (per domain — summary)

| Domain | States (simplified) | Gate |
|--------|---------------------|------|
| Native `account.move` | draft → posted (optional review_state) | Post = invoice/user group |
| Advances | draft → submitted → approved → paid → settling → done | Approve ≠ pay |
| Assets | draft → confirmed → open → (disposed/impaired) | Controller for exit |
| Payroll | draft → calculated → hr_approved → finance_approved → posted → paid | Split groups |
| Budget | draft → submitted → approved → active → closed | Activate = controller |
| Budget exception | requested → approved / rejected | ≠ requestor |

---

## 7. Financial controls and audit

### 7.1 Posted move immutability & reversal

| Control | Mechanism | Native? |
|---------|-----------|---------|
| Prefer reverse, not silent edit | SOP + `account.move.reversal` | Yes |
| Restrictive audit trail | Company setting; blocks casual unlink after posted-once | Yes |
| Inalterable hash | Journal `restrict_mode_hash_table` | Yes |
| Period lock | Soft/hard lock dates | Yes |
| Reset-to-draft monitoring | Exception report of `button_draft` on posted-before | Custom detective + chatter |

### 7.2 Period locking (W-LOCK-1)

| Rule | Owner | Notes |
|------|-------|-------|
| Soft locks (fiscal/sale/purchase/tax) | Finance Controller | Accountants post only in open period |
| Hard lock | Controller + System Admin break-glass | Irreversible |
| Lock exceptions | Controller (`group_account_manager`) | Time-boxed; audited |
| UI | Custom wizard recommended (SEC-LOCK-UI-1) | Community lacks Closing UI |

### 7.3 Audit events (design)

**Native sources:** chatter messages, `audit_trail_message_ids`, tracking on lock fields, payment/move state changes.

**Custom event catalog** (write from custom modules; do not duplicate GL):

| Event code | When |
|------------|------|
| `SEC.LOGIN` | Rely on server/OS logs — out of Odoo scope detail |
| `ACC.POST` / `ACC.DRAFT_RESET` / `ACC.REVERSE` | Move lifecycle |
| `ACC.LOCK_SET` / `ACC.LOCK_EXCEPTION` | Period controls |
| `FX.RATE_WRITE` | Currency rate change |
| `ADV.APPROVE` / `ADV.PAY` | Advances |
| `PAY.CALC` / `PAY.HR_APPROVE` / `PAY.FIN_APPROVE` / `PAY.POST` / `PAY.PAY` | Payroll |
| `BUD.APPROVE` / `BUD.ACTIVATE` / `BUD.REVISE` / `BUD.EXCEPTION` | Budgets |
| `FA.DISPOSE` / `FA.IMPAIR` | Assets |
| `RPT.EXPORT` | Sensitive report download |

Storage: `mail.message` where possible; optional `daftar.audit.event` only if detective reporting needs structured query (SEC-EVT-1). **Not** claimed legally tamper-proof.

### 7.4 Attachments

Mandatory (policy — FA-DOC-1 / ADV / exceptions): asset disposal, impairment, advance > threshold, budget exception, payroll statutory filings (when defined), manual FX rate evidence if required.

### 7.5 Duplicate safeguards

| Risk | Native / custom |
|------|-----------------|
| Duplicate vendor bill (ref + partner + amount) | Community warnings / bill matching — verify runtime; strengthen in custom if weak (SEC-DUP-1) |
| Double payment | Payment reconciliation state; advances module blocks duplicate pay |
| Double payroll post | Payroll state machine + move link uniqueness |
| Double depreciation period | Asset schedule period unique constraint |

### 7.6 Multi-currency rates

- Write: `group_account_manager` / System Admin only.  
- Tracking: enable chatter on rate changes where available; log `FX.RATE_WRITE`.  
- SOP: rates for period close set before posting SYP docs; no silent mid-day rewrite without Controller note (SEC-FX-1).

### 7.7 Bank & cash reconciliation

- Statement CRUD: `group_account_basic` / user — grant Treasury and/or Accountant packs deliberately.  
- Prefer SoD-PAY-2: payment approver ≠ sole reconciler for material accounts.  
- Enterprise recon widget absent (KI-006) — control is process + Community forms, not ENT UI.

### 7.8 Exception reporting (detective)

| Report | Audience |
|--------|----------|
| Users with both prepare+approve rights on same doc type | Controller / Auditor |
| Posted-by = created-by above threshold | Controller |
| Lock exceptions in period | Controller |
| Reset-to-draft after post | Auditor |
| FX rate changes in period | Controller |
| Failed SoD checks / budget exceptions | Controller |
| Report exports of wage register | HR Manager / Controller |

---

## 8. Confidentiality and access scope

### 8.1 Record-rule strategy

| Dimension | Rule pattern | Applies to |
|-----------|--------------|------------|
| Company | `company_id in company_ids` | All accounting (native) |
| Employee own | `employee_id.user_id = user` | Advances, expenses, timesheets |
| Project | Project privacy / member | PM dashboards, project budgets |
| Department | Analytic account in user’s dept set | Dept manager budgets/reports |
| Payroll confidential | Payroll groups only | Runs, registers, wage-derived lines |
| Asset custody | `employee_id = user.employee` for user group | Asset user |
| Auditor | Read domains; no write ACL | Custom models |

### 8.2 Field-level

| Data | Protection |
|------|------------|
| `hr.version.wage` | Native `hr.group_hr_manager` |
| Private PII | Native `hr.group_hr_user` |
| Payroll nets/gross on runs | Custom payroll groups |
| Bank accounts of employees | Native HR / billing officer rules |

Community has **no** Studio field-security product; use `groups=` on fields and separate views.

### 8.3 Reporting / export / RPC leakage

| Channel | Control |
|---------|---------|
| Dashboards | Role boards + record rules (ADR-018); no wage KPIs on PM boards |
| Search / name_search | Ensure confidential models not globally searchable |
| Attachments | Access follows parent record rules |
| XLSX/PDF export | Report groups; wage register = payroll manager/controller only |
| RPC / API | Same ACL as UI; no elevated portal rights for finance |
| Chatter followers | Do not auto-subscribe broad groups to payroll/advance records |

### 8.4 Multi-role access test plan (mandatory before go-live)

| ID | Persona | Expect |
|----|---------|--------|
| T-SEC-01 | Employee | Create own expense/advance; cannot see peer wages/advances; cannot post JE |
| T-SEC-02 | AR Clerk | CRUD customer invoices; cannot open CoA write; cannot see wage |
| T-SEC-03 | AP Clerk | CRUD vendor bills; cannot pay above threshold without second user |
| T-SEC-04 | Treasury | Register payment; cannot approve own high-value payment; limited/no wage |
| T-SEC-05 | Accountant | Misc JE + post + reconcile; cannot set hard lock; cannot edit wage |
| T-SEC-06 | Controller | Set soft locks / exceptions; approve disposal/budget; read audit trail |
| T-SEC-07 | HR Manager | Edit wage; HR-approve payroll; cannot finance-post payroll alone |
| T-SEC-08 | Payroll officer | Calculate run; cannot finance-approve or pay |
| T-SEC-09 | PM | Own project analytic/budget; no other private projects; no wage |
| T-SEC-10 | Dept Manager | Own dept only |
| T-SEC-11 | Internal Auditor | Read moves/audit/reports; AccessError on post/pay/approve |
| T-SEC-12 | System Admin | Settings only for break-glass; monitor dual control offline |
| T-SEC-13 | Cross-company | User with company A cannot read company B moves |
| T-SEC-14 | Advance SoD | Approver cannot mark paid as same user |
| T-SEC-15 | Budget exception | Requestor cannot approve own exception |
| T-SEC-16 | Report export | PM export lacks wage/register; payroll export restricted |

Automate as HTTP case / `TransactionCase` with multiple `env` users when modules exist.

---

## 9. Proposed architecture

### 9.1 Evaluation: thin security layer

| Option | Pros | Cons |
|--------|------|------|
| A. SOP + native groups only | Zero code | Inconsistent grants; KI-005 persists; no matrix |
| B. Groups only inside each feature module | Matches Odoo norms | Duplicated role packs; no shared approval matrix |
| C. Thin `daftar_security_access` + feature-module ACLs | Role packs, lock UI, shared matrix, grant wizard **without** restoring `daftar_account_base` | Extra module dependency |

**Decision (proposed ADR-019):** adopt **Option C** — thin modular layer **only** for cross-cutting concerns. Do **not** recreate `ir.access` / rule engines. Feature modules keep their model ACLs/groups.

### 9.2 `daftar_security_access` (DEV implemented 2026-11-30)

| Item | Spec |
|------|------|
| Status | `implemented` (DEV); GO policy gates open |
| Depends | `account`, `mail` |
| Version on `odoo_20` | `20.0.1.1.0` |
| Must not depend on | deprecated `daftar_account_base` |
| Contains | Daftar privilege/role groups that **imply** native packs; grant wizard/UI; approval matrix model; optional lock-date wizard; optional structured audit event; security test helpers |
| Does not contain | CoA data, invoices engine, report engine, payroll calc |

Suggested groups (composition only):

| XML ID (proposed) | Implies (conceptually) |
|-------------------|------------------------|
| `daftar_security_access.group_daftar_accountant` | `account.group_account_user` |
| `daftar_security_access.group_daftar_accounting_admin` | `account.group_account_manager` + `group_account_user` (explicit dual grant) |
| `daftar_security_access.group_daftar_controller` | readonly + manager + custom controller flags |
| `daftar_security_access.group_daftar_auditor` | readonly (+ custom read ACLs) |
| `daftar_security_access.group_daftar_treasury` | invoice + basic |
| `daftar_security_access.group_daftar_ap_clerk` | invoice (no user) |
| `daftar_security_access.group_daftar_ar_clerk` | invoice (no user) |

These replace the **intent** of deleted base-module grant UX (ADR-007) under a **new name**.

### 9.3 Integration with native accounting

```text
base.group_* / account.group_* / hr.* / purchase.* / stock.* / project.*
        ▲ implied by
daftar_security_access role packs + approval matrix + lock UI
        ▲ used by
daftar_employee_advances / daftar_asset_management / daftar_payroll_accounting /
daftar_budget_management / daftar_account_reports / daftar_project_costing (thin)
        ▲ post into
account.move / account.payment / analytic (unchanged engines)
```

### 9.4 Migration & upgrade safeguards

| Risk | Mitigation |
|------|------------|
| Group XML ID rename | Stable IDs; noupdate on security data carefully |
| Over-grant on upgrade | Post-upgrade checklist T-SEC-*; no imply of `group_system` |
| Lock date wipe | Never reset company locks in data XML |
| Duplicate ACL rows | Module ownership clarity; no parallel ACL for same model/group |
| Deleted `daftar_account_base` leftovers | Do not reintroduce; migrate any remembered groups to `daftar_security_access` only if needed |

### 9.5 Testing strategy

1. Unit: group imply graph does not grant `group_system` to clerks.  
2. ACL: each custom model CRUD matrix.  
3. SoD: T4 constraints (approver≠payer, etc.).  
4. Multi-user cases: T-SEC-01..16.  
5. UAT: Controller period close with locks; Auditor read-only tour.  
6. Regression on Odoo minor upgrades: re-run security suite.

---

## 10. Open organizational / legal decisions

| ID | Topic | Options | Lean | Blocks |
|----|-------|---------|------|--------|
| SEC-APPR-1 | Formal dual-control before post vs chatter+SOP | Align W-APPR-1 | Pilot SOP+review_state; custom matrix for advances/payroll/budget/disposal | Core AR/AP custom approve |
| SEC-THRESH-1 | USD thresholds for all bands | Finance sets numbers | Placeholders only here | Matrix go-live |
| SEC-LOCK-UI-1 | Custom lock wizard vs Settings-only | Custom thin UI | Custom wizard in `daftar_security_access` | Controller UX |
| SEC-AUDIT-1 | Legal weight of Odoo audit trail/hash | Adviser opinion | Do not claim tamper-proof | External audit assertions |
| SEC-EVT-1 | Structured `daftar.audit.event` vs chatter-only | Extra model vs mail | Chatter first; structured later if reporting needs | Event module scope |
| SEC-JRNL-1 | Journal-level record rules | Yes/No | No for single-company pilot | Multi-cashier segregation |
| SEC-DUP-1 | Strengthen duplicate bill detection | Native vs custom | Verify runtime then decide | AP risk |
| SEC-FX-1 | FX rate change approval | Manager write + SOP vs dual approve | Manager + chatter | FX control |
| SEC-DUAL-1 | Controller also posting | Allowed dual-hat vs pure oversight | Dual-hat OK small team with Auditor detective | Role purity |
| SEC-CFO-1 | Extra CFO role above Controller | Separate vs Controller=CFO | Controller sufficient until scale | Budget revision band |
| SEC-ADMIN-1 | Production Settings access | Named admins only | 1–2 System Admins; no finance clerks | Ops security |
| SEC-MOD-1 | Confirm `daftar_security_access` module | Build vs SOP-only | **Build thin** (ADR-019 proposed) | Phase 1→2 security |
| W-LOCK-1 | Lock ownership | Controller | **Accepted lean** | Period close |
| KI-005 / ADR-007 | Accountant `group_account_user` grant | Role pack / wizard | Via `daftar_security_access` | JE menus |
| ADV-APPR-1 / BUD-APPR-1 / FA-CAP-1 / INV-ADJ-1 | Domain thresholds | Finance | Still open in domain designs | Domain SoD |

**Still unapproved:** CoA, tax, Syrian statutory, payroll deduction law, asset tax lives — unchanged by this document.

---

## 11. Implementation blockers

1. Finance sign-off on SEC-APPR-1 / SEC-THRESH-1.  
2. Decision SEC-MOD-1 / ADR-019 on thin module.  
3. Runtime assignment of `group_account_user` (KI-005) even before custom module.  
4. Install HR/purchase/stock/project before those ACLs can be tested (KI-012/KI-019).  
5. Domain modules not coded — their groups/SoD cannot be enforced yet.  
6. Lock UI gap until SEC-LOCK-UI-1.  
7. Legal opinion SEC-AUDIT-1 before external “tamper-proof” claims.  
8. Do not restore `daftar_account_base`.

---

## 12. Documentation cross-links

| Document | Relationship |
|----------|--------------|
| [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md) | Actors, WF-ACC-017, W-APPR-1, W-LOCK-1, WF-SEC-* |
| [ACCOUNTING_FEATURE_MATRIX.md](../03-accounting/ACCOUNTING_FEATURE_MATRIX.md) | Feature #20 Security & audit |
| [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md) | Phase 1/0k + `daftar_security_access` |
| [DECISIONS.md](../02-decisions/DECISIONS.md) | ADR-019 proposed; ADR-007 preserved |
| Domain designs | Module-specific groups/SoD remain authoritative for that domain |
| [KNOWN_ISSUES.md](../02-decisions/KNOWN_ISSUES.md) | KI-005, KI-022, KI-028 |
| [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](../05-infrastructure/INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md) | Env isolation, HTTPS, `list_db`, admin break-glass (SEC-ADMIN-1), secrets |
| [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](../05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md) | Encrypted backups; payroll/accounting dump access restrictions |

---

## 13. Change history

| Date | Change | Why |
|------|--------|-----|
| 2026-11-30 | DEV implement thin `daftar_security_access` (packs/grant/lock/matrix skeleton); F02 DEV close | SEC-MOD-1 lean; KI-005 mitigated without changing native manager imply |
| 2026-11-28 | Cross-link ADR-024 infra/BDR designs; SEC-ADMIN-1 ↔ PROD Settings; backup dump ACL | Align security with environments and restore controls |
| 2026-11-28 | Cross-link document archive design (ADR-023); BR-SEC-08 points to attachment/checklist design | Align attachments/SoD with [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) |
| 2026-11-28 | Cross-link treasury design; add SoD-BANK-1; SoD-PAY-* note ADR-022 | Align cash/bank SoD with [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](BANK_RECONCILIATION_AND_TREASURY_DESIGN.md) |
| 2026-11-26 | Initial design: roles, matrices, SoD, native capability audit, thin `daftar_security_access`, test cases, open SEC-* | Phase 1 foundation; documentation only |
