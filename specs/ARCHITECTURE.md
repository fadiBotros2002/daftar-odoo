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
asas_payroll_accounting           (planned)
asas_budget_management            (planned)
asas_asset_management             (planned)
asas_employee_advances            (planned)
asas_account_reports              (planned)
asas_analytic_accounting          (planned)
asas_account_base                 (Phase 1A implemented; 1B CoA planned)
─────────────────────────────────────────────────
account / analytic / hr_expense / project_account
```

Rules specific to accounting:

1. Never reimplement double-entry; inherit `account.move` / lines / payments.
2. Financial statements that Enterprise ships in `account_reports` are custom Community reports.
3. Accountant UI access: assign ASAS groups / grant wizard; do **not** change global `group_account_manager` implications (ADR-007).
4. `custom_addons` is on `addons_path` (updated 2026-11-23 in `odoo20.conf`).
5. Full audit: [ACCOUNTING_CORE_AUDIT.md](ACCOUNTING_CORE_AUDIT.md). Spec: [modules/asas_account_base.md](modules/asas_account_base.md).

## Cross-Cutting Concerns (planned)

| Concern | Approach | Status |
|---------|----------|--------|
| Multi-company | Follow standard Odoo company rules unless decided otherwise | planned |
| Company currency | SYP (`base.SYP`) | accepted (ADR-004) |
| Analytic / project costing | Align four departments + projects with analytic plans | planned (`asas_analytic_accounting`) |
| Localization (Syria) | Hooks in `asas_account_base`; CoA/taxes in Phase 1B (no `l10n_sy`) | Phase 1A hooks done; CoA planned (ADR-003) |
| External integrations | Document per module when introduced | none yet |

## Related Documents

- Module inventory: [MODULE_REGISTRY.md](MODULE_REGISTRY.md)
- Accounting roadmap: [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md)
- Decisions: [DECISIONS.md](DECISIONS.md)
- Data models: [DATA_MODELS.md](DATA_MODELS.md)
