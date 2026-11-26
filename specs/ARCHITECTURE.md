# Architecture

## Platform

- **Framework**: Odoo 20 Community
- **Language**: Python (models, business logic), XML (views/data/security), JS/OWL where UI customization is required
- **Database**: PostgreSQL
- **Custom code location**: `custom_addons/<module_name>/`

## Layering

```text
┌─────────────────────────────────────────────┐
│  Custom UI / Reports / Controllers          │
├─────────────────────────────────────────────┤
│  Custom business modules (custom_addons)    │
├─────────────────────────────────────────────┤
│  Odoo standard apps (project, account, …)   │
├─────────────────────────────────────────────┤
│  Odoo ORM / HTTP / services                 │
└─────────────────────────────────────────────┘
```

### Rules

1. Prefer **new modules** or **inherit** over editing upstream Odoo code.
2. Keep industry logic in clearly named custom modules; avoid god-modules when domains diverge.
3. Declare dependencies accurately in each module’s `__manifest__.py`.
4. Security (groups, ACLs, record rules) lives with the module that owns the models/features.
5. Specs under `custom_addons/specs/` mirror architecture decisions and actual module boundaries.

## Addons Path Strategy

Expected final `addons_path` order (when custom modules are ready):

1. `custom_addons` — highest priority for overrides of same technical name (avoid name collisions)
2. `addons` / `odoo/addons` — standard Community

Until the first custom module is installed, document any conf change in `CHANGELOG.md` and `DECISIONS.md`.

## Module Design Conventions (initial)

| Topic | Convention |
|-------|------------|
| Naming | `snake_case`, preferably prefixed for company/project uniqueness when public collision risk exists |
| Models | Explicit `_inherit` for extensions; new models use clear `_name` |
| Security | `security/ir.model.access.csv` + XML groups/rules as needed |
| Data | `data/`, `views/`, `report/`, `wizard/` folders by concern |
| Tests | Prefer module `tests/` for business-critical flows |

## Accounting Layer (Community + planned custom)

```text
asas_financial_dashboard          (planned, late)
asas_payroll_accounting           (design — not implemented)
asas_budget_management            (design — not implemented)
asas_asset_management             (design — not implemented)
asas_project_costing              (design — thin; after native stock/project pilot)
asas_employee_advances            (design — not implemented)
asas_account_reports              (planned)
asas_analytic_accounting          (design — not implemented)
asas_account_base                 (deprecated — do not restore)
─────────────────────────────────────────────────
account / analytic / hr / hr_expense / hr_timesheet / project / project_account
(HR/timesheet/project currently uninstalled on odoo_20 — see KI-012 / KI-019)
```

Rules specific to accounting:

1. Never reimplement double-entry; inherit `account.move` / lines / payments.
2. Financial statements that Enterprise ships in `account_reports` are custom Community reports.
3. Do **not** change global `group_account_manager` implications (ADR-007). Accountant unlock remains an open foundation topic (no deleted-module restore).
4. `custom_addons` is on `addons_path` (updated 2026-11-23 in `odoo20.conf`).
5. Departments/projects costing: two analytic plans (Project Plan + Departments); see [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md) (ADR-009) — **preserve this design**.
6. Full audit: [ACCOUNTING_CORE_AUDIT.md](ACCOUNTING_CORE_AUDIT.md). Deprecated module note: [modules/asas_account_base.md](modules/asas_account_base.md).

## Cross-Cutting Concerns (planned)

| Concern | Approach | Status |
|---------|----------|--------|
| Multi-company | Follow standard Odoo company rules unless decided otherwise | planned |
| Company currency | USD company; SYP (and others) on transactions | accepted (ADR-008; supersedes ADR-004) |
| Analytic / project costing | Departments plan (dynamic analytic accounts) + Project Plan; optional project→department field | **design** (ADR-009); module not implemented |
| Localization (Syria) | CoA/taxes still planned (no `l10n_sy`); packaging approach TBD without `asas_account_base` | planned (ADR-003) |
| External integrations | Document per module when introduced | none yet |

## Related Documents

- Module inventory: [MODULE_REGISTRY.md](MODULE_REGISTRY.md)
- Accounting roadmap: [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md)
- Analytic design: [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md)
- Decisions: [DECISIONS.md](DECISIONS.md)
- Data models: [DATA_MODELS.md](DATA_MODELS.md)
