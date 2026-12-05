# Daftar — Project Brief for AI Assistants (ChatGPT / Claude / Cursor)

**Purpose:** Paste this document into another AI so it understands the project before answering.  
**Authority:** Living truth lives in `custom_addons/PROJECT_CONTROL.md`, `FEATURE_INDEX.md`, and **current code** under `custom_addons/`. If this brief conflicts with code, trust the code and update docs.  
**Last synced:** 2026-12-05 (from owner board dated 2026-12-02)

---

## 1) One-sentence summary

Custom internal ERP for **Daftar** (Syria) on **Odoo 20 Community**, focused first on Arabic-friendly accounting / office ops (MVP V1), without Odoo Enterprise, without inventing legal tax rates, and without modifying Odoo core.

---

## 2) Company & domains

Daftar operates across:

| Domain | Needs |
|--------|--------|
| Architecture & engineering design | Projects, deliverables, costing |
| Construction & contracting | Job costing, materials, subcontractors |
| IT / software services | Service projects, billing |
| Shared back-office | Accounting, purchasing, inventory, HR, PM |

**Currency policy:** company books in **USD**; operational transactions often in **SYP** (ADR-008).

---

## 3) Tech stack & layout

| Item | Value |
|------|--------|
| Platform | Odoo **20 Community** (source tree) |
| Language | Python + XML (+ OWL/JS only when needed) |
| DB (DEV) | PostgreSQL — database name **`odoo_20` only** |
| UI for owner tests | `http://localhost:8069` |
| Custom code | `custom_addons/<daftar_*>/` |
| Specs (source of truth) | `custom_addons/specs/` |
| Owner board (Arabic) | `custom_addons/PROJECT_CONTROL.md` |
| Feature catalog | `custom_addons/specs/FEATURE_INDEX.md` (IDs **F00–F12** fixed) |
| Agent rules | workspace `AGENTS.md` |

**Do not use** archived learn DB `odoo_daftar_learn` for new work.  
**Do not** auto-copy data from learn → `odoo_20`.  
**Backup** before impactful writes to `odoo_20` (`scripts/backup-odoo.*`).

---

## 4) Non-negotiable constraints

1. **Odoo Community only** — no Enterprise modules as dependencies (`account_reports`, `account_budget`, `account_asset`, `hr_payroll*`, Documents, Enterprise bank widget, etc.).
2. **Never patch Odoo core** (`odoo/`, standard `addons/`).
3. **Never restore** deleted module `daftar_account_base` (ADR-010).
4. **Never invent** Syrian tax / social-insurance / statutory rates. Legal gates stay open (`GATE-TAX-LEGAL-1`, ADV-LEGAL-1, etc.).
5. Reuse native **`account`** double-entry engine; do not reimplement GL.
6. Feature IDs **F00–F12** are stable — do not renumber.
7. Docs under `custom_addons/specs/` must stay consistent with implemented code.
8. Do **not** mark features `IMPLEMENTED` / `TESTED` / `APPROVED` without evidence.
9. This system is **not production-approved** and **not finance/legal GO**.

---

## 5) Current phase (operational truth)

**Phase:** MVP V1 + operational extension, ready for **owner UAT** on `odoo_20`.  
**Not:** full ERP, not production go-live.

### In MVP V1 (+ extension 2026-12-02)

1. Arabic home / shortcuts (“الدفتر”)
2. Customers / vendors / contacts
3. Customer & vendor invoices (draft, post, PDF)
4. Receipts / payments / bank / cash / basic reconciliation
5. Chart of accounts + journals + misc entries
6. Reports: Trial Balance · P&L · Balance Sheet · Partner Ledger
7. Role packs: clerk / accountant / finance controller (via `daftar_security_access`)
8. Office expenses (`daftar_office_expenses`)
9. Simple payroll (`daftar_payroll_accounting`) — **no invented statutory deductions**
10. Employee advances (`daftar_employee_advances`) — receivable **111500**

### Out of scope for now

Fixed assets · inventory/project costing full · budgets · advanced dashboards · production cutover · full F05/F08 (Pay-Split, legal rates, commercial prepayments full design) · inventing tax packs.

### Status snapshot

| Area | Status |
|------|--------|
| Design package F00–F12 | Designed (closure 2026-11-28) |
| MVP code on `odoo_20` | Largely implemented; UAT in progress |
| Automated tests (extension pack) | Reported **16/16 PASS** (+ prior V1 8/8) |
| Finance/legal approval | **Not approved** |
| Production readiness | **No** |

---

## 6) Feature map (F00–F12)

| ID | Name | MVP role | Typical readiness |
|----|------|----------|-------------------|
| F00 | Infra / backup / DEV launch | Foundation | TESTED (local DEV) |
| F01 | CoA / USD-SYP / tax placeholders | Foundation | IMPLEMENTED (DEV); tax GO blocked |
| F02 | Security role packs | V1 roles | IMPLEMENTED (DEV) |
| F03 | Analytic dept/project | Optional | IMPLEMENTED (DEV) |
| F04 | AR/AP / payments / treasury + Arabic UI | **Core V1** | IN_PROGRESS |
| F05 | Advances & prepayments | MVP advances subset | IN_PROGRESS (MVP) |
| F06 | Fixed assets | After UAT | BLOCKED / deferred |
| F07 | Inventory & project costing | After UAT | BLOCKED / deferred |
| F08 | Payroll GL | MVP simple payroll | IN_PROGRESS (MVP) |
| F09 | Budgets | After UAT | BLOCKED / deferred |
| F10 | Financial reports | **Core V1** (4 reports) | IN_PROGRESS (module live) |
| F11 | Management dashboards | Later | DEFERRED |
| F12 | E2E / opening balances / GO | Later | BLOCKED |

Execution protocol when owner says `نفذ Fxx` / `كمل` / `وين وصلنا؟`:

1. Read `PROJECT_CONTROL.md`
2. Open that Feature in `FEATURE_INDEX.md`
3. Read only primary + listed supporting specs
4. Check blockers in `02-decisions/DECISION_AND_BLOCKER_REGISTER.md`
5. Explain one small step (Arabic OK) → backup if impactful → execute one step → evidence → **stop**

---

## 7) Installable custom modules (code exists)

| Module | Role |
|--------|------|
| `daftar_accounting_ui` | Arabic accounting UX / menus / shortcuts (“الدفتر”) |
| `daftar_account_reports` | Community TB / P&L / BS / Partner Ledger |
| `daftar_security_access` | Role packs / SoD helpers (native-first) |
| `daftar_analytic_accounting` | Analytic seed / dept–project helpers |
| `daftar_office_expenses` | Office expense MVP |
| `daftar_employee_advances` | Employee salary advances MVP |
| `daftar_payroll_accounting` | Simple payroll runs → `account.move` |

**Forbidden / deprecated:** `daftar_account_base` (deleted — do not restore).

**Designed but not MVP-required yet:** `daftar_asset_management`, `daftar_project_costing`, `daftar_budget_management`, `daftar_financial_dashboard`, conditional `daftar_cash_bank`, conditional `daftar_document_archive`.

---

## 8) Architecture principles

```text
Custom UI / reports / controllers
        ↓
Custom daftar_* modules (custom_addons)
        ↓
Odoo Community apps (account, analytic, hr, project, …)
        ↓
Odoo ORM / HTTP / PostgreSQL
```

- Prefer inherit/extend over duplication.
- Thin custom modules only where Community has a real gap.
- Liquidity accounts in use (authority): **101401** Bank · **101402** Suspense · **101403** Outstanding Receipts · **101404** Outstanding Payments · **101701** Transit.
- Analytic: two plans (Project + Departments) — preserve ADR-009 design.
- Attachments: native `ir.attachment` first.

---

## 9) Spec library map

```text
custom_addons/
├── PROJECT_CONTROL.md          # Arabic owner board
└── specs/
    ├── README.md / NAVIGATION.md
    ├── FEATURE_INDEX.md / FEATURE_PROGRESS.md
    ├── CHATGPT_PROJECT_BRIEF.md  # this file
    ├── 01-overview/              # overview, architecture, workflows, data models, module registry
    ├── 02-decisions/             # ADRs, blockers, known issues, changelog
    ├── 03-accounting/            # CoA, tax, analytic, MVP scope
    ├── 04-domains/               # advances, assets, inventory, payroll, budgets, reports, security, treasury…
    ├── 05-infrastructure/        # deploy, backup/DR, F00 runbooks
    ├── 06-delivery/              # blueprint, E2E tests, audits, design closure
    └── modules/<daftar_*.md>       # per-module specs
```

Important MVP docs:

- `03-accounting/MVP_V1_SCOPE.md`
- `03-accounting/MVP_V1_EXT_EXPENSES_PAYROLL_ADVANCES.md`

---

## 10) How you (the AI) should behave on this project

### Always

- Prefer **extending** existing `daftar_*` modules over creating redundant ones.
- Treat **code** as authority; fix docs when they drift.
- Keep answers actionable; for owner chat, simple Arabic summaries are welcome.
- Before changing `odoo_20` in a hard-to-reverse way: explain → backup → one step → stop for UI check.

### Never

- Depend on Enterprise.
- Patch Odoo core.
- Restore `daftar_account_base`.
- Invent tax/payroll statutory rates or claim legal compliance.
- Skip open finance/legal blockers silently.
- Mark production / GO / APPROVED without evidence.
- Renumber F00–F12.
- Use `odoo_daftar_learn` for new implementation.
- Dump the entire specs library into context — load only the Feature’s primary/supporting docs.

### Status vocabulary

`DESIGNED` | `BLOCKED` | `READY` | `IN_PROGRESS` | `IMPLEMENTED` | `TESTED` | `APPROVED`

---

## 11) Key open gates (do not “solve” by inventing policy)

- **GATE-TAX-LEGAL-1** — Syrian tax rates / statutory activation
- **ADV-LEGAL-1** / payroll statutory — legal/HR rates
- Finance approval of full CoA / reporting maps
- Production infra (host, RPO/RTO, offsite backup, Python ≥3.12 for PROD claims)
- Many Class C domain decisions in `DECISION_AND_BLOCKER_REGISTER.md`

---

## 12) Suggested first question for a new AI session

Ask the human:

> Are we working on MVP UAT fixes, a specific Feature ID (F00–F12), or a new design?  
> Confirm DEV DB is `odoo_20` and that we must not restore `daftar_account_base` / use Enterprise / invent tax rates.

Then read `PROJECT_CONTROL.md` + the relevant Feature section in `FEATURE_INDEX.md` before proposing code changes.

---

## 13) Ultra-short memory card (optional paste)

```text
Daftar = Syrian multi-domain company ERP on Odoo 20 Community.
Custom code in custom_addons/daftar_*; specs in custom_addons/specs/.
DEV DB = odoo_20; UI :8069; no Enterprise; no core patches; never restore daftar_account_base.
Currency: company USD + SYP txns. No invented Syrian tax rates.
MVP V1: Arabic accounting UI + AR/AP/cash + 4 reports + security packs + office expenses + simple payroll + employee advances.
Full design exists for F00–F12; many domains still deferred after UAT.
Feature protocol: PROJECT_CONTROL → FEATURE_INDEX → primary spec → one small step → evidence → stop.
Not production / not finance-legal approved.
```
