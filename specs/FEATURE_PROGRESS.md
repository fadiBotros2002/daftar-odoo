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

- **Status**: **IMPLEMENTED** (DEV / management scope on **`odoo_20`**)
- **Last completed action**: Closed F01 DEV after backup **`20261130_154605`**: SYP FX watermark **1 USD = 10 000 SYP** (`rate=10000`, conversion verified); company defaults spot-check PASS (101701/101402/441000/641000/EXCH); template taxes renamed with **DEV-WATERMARK — NOT Syrian statutory** (amounts unchanged); liquidity 101200/BNKS + 101510/CSHS already in place. Package: `F01_CLOSE_DEV.md`.
- **Evidence**: `F01_CLOSE_DEV.md`, `F01_BASELINE_odoo20.md`, `F01_ADD_101200.md`, `F01_JOURNAL_BNKS.md`, `F01_ADD_101510.md`, `F01_CURRENCY_VERIFY.md`; backups `20261130_153418` / `_153820` / `_154220` / `_154605`
- **Open for GO only**: GATE-TAX-LEGAL-1 / C-TAX-* / full finance CoA approval — **do not block F02**
- **Next action**: Complete (DEV). GO tax/CoA gates remain separate.
- **Date updated**: 2026-11-30

## F02 — Security

- **Status**: **IMPLEMENTED** (DEV / management scope on **`odoo_20`**)
- **Last completed action**: Built & installed thin `asas_security_access` **20.0.1.1.0** after backup `20261130_155442`: 7 role packs (KI-005 dual grant; ADR-007 preserved), grant wizard, Controller lock wizard, approval matrix skeleton + 4 interim SOP rows (`threshold_set=False`), pilot SoD SOP. Unit tests **13/13 PASS**.
- **Evidence**: `04-domains/F02_DEV_PACKAGE.md`, `modules/asas_security_access.md`, `asas_security_access/F02_SOD_PILOT_SOP.md`, `tests/test_role_packs.py`
- **Open for GO only**: SEC-THRESH-1 amounts, SEC-AUDIT-1, KI-022 policy approval, full T-SEC-01..16 needing HR/domain apps — **do not block F03 design work**
- **Next action**: Owner UI smoke (Grant pack / Lock dates menus); then F03 when project-install blocker cleared
- **Date updated**: 2026-11-30

## F03 — Analytic departments & projects

- **Status**: **IMPLEMENTED** (DEV / management scope on **`odoo_20`**)
- **Last completed action**: F03-3 — After backup `20261130_163843`, created sample project **F03 DEV Sample — Architecture Pilot** with Project Plan analytic + DEPT-ARCH; distribution `{'5,1': 100}` verified. Closed DEV package (F03-1..3).
- **Evidence**: `03-accounting/F03_CLOSE_DEV.md`, `F03_STEP3_SAMPLE_PROJECT.md`, `F03_STEP2_DEPARTMENTS_SEED.md`, `F03_STEP1_PROJECT_INSTALL.md`
- **Open for later**: D9 auto-create policy; D4 mandatory later; KI-012 stock/purchase/HR; analytic posting on live invoices → F04
- **Next action**: Owner UI check (Projects + Analytic); then `نفذ F04` only on explicit request
- **Date updated**: 2026-11-30

## F04 — Core AR/AP / treasury / documents SOP

- **Status**: **IN_PROGRESS** — owner redirected to **UI-first** accountant app (2026-12-01).
- **Last completed action**: **F04 Step6 vendor bill+payment PASS** after backup `20261201_160928`: `BILL/2026/12/0001` 50 USD paid via `PBNK1/2026/00002`; OP **101404 0→-50**; bank still 100 (match pending).
- **Evidence**: `specs/04-domains/F04_STEP6_VENDOR_BILL_PAYMENT.md`
- **Open blockers**: outbound bank match; owner tour; F10; finance/legal GO
- **Last completed action (UI)**: **S-UX-02** — analytic «قسم / مشروع» on invoice/bill/credit/JE lines; `asas_accounting_ui` **20.0.2.6.0** after backup `20261201_163046` (no GL pilot).
- **Evidence**: invoice/bill/credit/JE list columns `analytic_distribution`
- **Next action**: S-UX-03/04 list filters + payment state clarity
- **Date updated**: 2026-12-01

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
