# Feature Progress Log — ASAS Ventures

**Purpose**: Single technical progress ledger per Feature ID.  
**Human summary**: [`../PROJECT_CONTROL.md`](../PROJECT_CONTROL.md)  
**Catalog**: [FEATURE_INDEX.md](FEATURE_INDEX.md)  

**Rules**
- One section per Feature ID (F00–F12).  
- Update after **verified** work only.  
- `IMPLEMENTED` / `TESTED` require evidence paths (PR, commit, test log, screenshot note — no secrets).  
- Do not invent finance/legal **APPROVED**.

**DEV database policy (locked 2026-11-29)**  
- Primary development DB: **`odoo_20`** only (Build + Learn; owner UI tests on `localhost:8069`).  
- **`odoo_asas_learn`**: do **not** use again; do **not** delete for now (archived lab).  
- Do **not** auto-copy learn pilot data into `odoo_20`.  
- Before impactful writes to `odoo_20`: restorable backup (e.g. `scripts/backup-odoo.*`), explain step first, one small step, then stop.

---

## Template (copy when starting a feature)

```text
### Fxx — <name>
- Status:
- Last completed action:
- Evidence:
- Open blockers:
- Next action:
- Date updated:
```

---

## F00 — Infrastructure, environments, backup & DR

- **Status**: TESTED (local DEV)
- **Last completed action**: **Policy lock** — primary DEV DB is **`odoo_20`**; `odoo_asas_learn` archived (keep, do not use); docs/AGENTS/Cursor rules updated (docs-only; no DB mutation this step)
- **Evidence**: `../PROJECT_CONTROL.md` (DEV DB section), root `AGENTS.md`, `.cursor/rules/feature-execution.mdc`; prior lab `F00_BUILD_LEARN_LAB.md` (historical)
- **Open blockers (GO only)**: INFRA-HOST-1, INFRA-RPO-1, INFRA-RTO-1, INFRA-OFFSITE-1 — deferred to production prep
- **Next action**: Use `scripts/backup-odoo.*` before impactful `odoo_20` changes; optional later cleanup of scratch DBs only with owner OK
- **Date updated**: 2026-11-29

## F01 — CoA, journals, USD/SYP & tax

- **Status**: IN_PROGRESS — **ACTIVE priority** (owner 2026-11-30: finish F01 A→Z on **`odoo_20`** before F02/F03; stop treating F04-UI as the main track)
- **Last completed action**: Owner re-ordered execution: **F01 → F02 → F03**, each feature end-to-end. Prior learn-lab evidence remains historical and must **not** be auto-migrated.
- **Evidence (historical lab, do not copy)**: `F01_LEARN_FIRST_PAYMENT.md`, `F01_LEARN_FIRST_INVOICE.md`, `F01_LEARN_BNK1_CUSTOMER.md`, `F01_LEARN_INSPECT.md`
- **Open blockers**: GATE-TAX-LEGAL-1 (no invented rates); CoA/journals/currency steps must be completed/verified on `odoo_20` with backup-first
- **Next action**: On `نفذ F01`: explain first small F01 step in Arabic → backup if impactful → one step on `odoo_20` → stop for owner check; continue until F01 A→Z done, then F02
- **Date updated**: 2026-11-30

## F02 — Security

- **Status**: BLOCKED (DESIGNED)
- **Last completed action**: Security design ADR-019
- **Evidence**: `04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md`
- **Open blockers**: SEC-MOD-1, KI-005, SEC-THRESH-1
- **Next action**: After F00/F01 path — decide manual grants vs thin module
- **Date updated**: 2026-11-28

## F03 — Analytic departments & projects

- **Status**: BLOCKED (DESIGNED)
- **Last completed action**: Analytic design ADR-009
- **Evidence**: `03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md`
- **Open blockers**: KI-012 / D8 project install
- **Next action**: Product decision + install plan (permission required)
- **Date updated**: 2026-11-28

## F04 — Core AR/AP / treasury / documents SOP

- **Status**: BLOCKED (full scope); UI-1/UI-2 owner PASS; F04-UI-5 visual PASS on DB (`20.0.1.7.2`); **F04-UI-6 code ready for review** (`20.0.1.8.0` filesystem only — **not** DB-upgraded, **not** TESTED)
- **Last completed action**: Implemented F04-UI-6 post button on ASAS customer invoice form: native `account.move.action_post` with `groups=account.group_account_invoice`, same analytic/abnormal context as core form, Odoo `confirm=` ConfirmationDialog, visible only when saved draft (`id` + not `hide_post_button`). Added unit tests under `tests/test_asas_post_invoice.py`. **No** `-u` on `odoo_20`; **no** agent-created/posted invoices on DEV DB.
- **Evidence**: `asas_accounting_ui/views/account_move_views.xml`; `asas_accounting_ui/__manifest__.py` (`20.0.1.8.0`); `asas_accounting_ui/tests/test_asas_post_invoice.py`; `asas_accounting_ui/F04_UI6_REVIEW.md`
- **Open blockers**: F01/F02/F03 predecessors; full F04 after core path; UI-6 code parked (no `-u` unless owner explicitly resumes); payment UI not started; TREAS-UX-1; KI-006
- **Next action**: **Paused as priority.** Resume only on explicit owner request after F01–F03 path. Do not auto-offer UI/post upgrades.
- **Date updated**: 2026-11-30

### F04-UI-3 backlog (loaded on DB with 20.0.1.3.0 upgrade)

1. Clear **«حفظ كمسودة»** — done in XML (`special=save`); present in DB view.
2. Reduce empty lines table height — done in SCSS.
3. Clearer New inputs — done (placeholders + input emphasis CSS).
4. Shorter draft banner — done.
5. Arabic/RTL consistency — done (logical CSS + `text-align: start`).

## F05 — Advances & prepayments

- **Status**: BLOCKED (DESIGNED)
- **Last completed action**: Advances design ADR-013
- **Evidence**: `04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md`
- **Open blockers**: ADV-LEGAL-1; F04
- **Next action**: Policy sign-off then module scaffold (future)
- **Date updated**: 2026-11-28

## F06 — Fixed assets

- **Status**: BLOCKED (DESIGNED)
- **Last completed action**: Asset design ADR-014
- **Evidence**: `04-domains/ASSET_MANAGEMENT_DESIGN.md`
- **Open blockers**: FA-LIFE-1, FA-CAP-1, FA-GL-NEW
- **Next action**: Finance lives/threshold then module
- **Date updated**: 2026-11-28

## F07 — Inventory & project costing

- **Status**: BLOCKED (DESIGNED)
- **Last completed action**: Inventory/project costing design ADR-015
- **Evidence**: `04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md`
- **Open blockers**: INV-VAL-1, INV-COST-1, KI-012
- **Next action**: Valuation method + stock/project install decision
- **Date updated**: 2026-11-28

## F08 — Payroll accounting

- **Status**: BLOCKED (DESIGNED)
- **Last completed action**: Payroll design ADR-016
- **Evidence**: `04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md`
- **Open blockers**: Statutory rates; KI-019
- **Next action**: Legal/HR rates then HR install + module
- **Date updated**: 2026-11-28

## F09 — Budgets

- **Status**: BLOCKED (DESIGNED)
- **Last completed action**: Budget design ADR-017
- **Evidence**: `04-domains/BUDGET_MANAGEMENT_DESIGN.md`
- **Open blockers**: BUD-* matrices; F03
- **Next action**: Threshold matrix then module
- **Date updated**: 2026-11-28

## F10 — Financial reports

- **Status**: BLOCKED (DESIGNED)
- **Last completed action**: Reports design ADR-018
- **Evidence**: `04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md`
- **Open blockers**: RPT-*; posted pilot data; KI-003
- **Next action**: After F04 pilot data — scaffold `asas_account_reports`
- **Date updated**: 2026-11-28

## F11 — Dashboards

- **Status**: BLOCKED (DESIGNED / late)
- **Last completed action**: Dashboard consumer described in reports design
- **Evidence**: `04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md`
- **Open blockers**: F10
- **Next action**: After F10 TESTED
- **Date updated**: 2026-11-28

## F12 — Testing, migration & GO

- **Status**: BLOCKED (DESIGNED)
- **Last completed action**: Migration design + E2E test plan + design closure
- **Evidence**: `04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md`, `06-delivery/END_TO_END_TEST_PLAN.md`
- **Open blockers**: MIG-*; Class C approvals; DOC-BK-1 drills
- **Next action**: After in-scope features TESTED — dry-run on UAT
- **Date updated**: 2026-11-28

---

## Log

| Date | Feature | Note |
|------|---------|------|
| 2026-11-28 | — | Progress ledger initialized; all features DESIGNED; none IMPLEMENTED |
