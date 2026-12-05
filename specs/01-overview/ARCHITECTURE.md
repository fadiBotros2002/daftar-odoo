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
daftar_financial_dashboard          (planned, late — consumes report services)
daftar_payroll_accounting           (design — not implemented)
daftar_budget_management            (design — not implemented)
daftar_asset_management             (design — not implemented)
daftar_project_costing              (design — thin; after native stock/project pilot)
daftar_employee_advances            (design — not implemented)
daftar_account_reports              (design — not implemented; ADR-018)
daftar_analytic_accounting          (design — not implemented)
daftar_security_access              (design — thin role packs / SoD matrix / lock UI; ADR-019)
daftar_account_base                 (deprecated — do not restore)
─────────────────────────────────────────────────
account / analytic / hr / hr_expense / hr_timesheet / project / project_account
(HR/timesheet/project currently uninstalled on odoo_20 — see KI-012 / KI-019)
```

Rules specific to accounting:

1. Never reimplement double-entry; inherit `account.move` / lines / payments.
2. Financial statements that Enterprise ships in `account_reports` are custom Community reports (`daftar_account_reports` design — [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md)).
3. Do **not** change global `group_account_manager` implications (ADR-007). Accountant unlock via deliberate grants / planned `daftar_security_access` role packs (ADR-019) — **do not** restore `daftar_account_base`.
4. `custom_addons` is on `addons_path` (updated 2026-11-23 in `odoo20.conf`).
5. Departments/projects costing: two analytic plans (Project Plan + Departments); see [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md) (ADR-009) — **preserve this design**.
6. Full audit: [ACCOUNTING_CORE_AUDIT.md](../03-accounting/ACCOUNTING_CORE_AUDIT.md). Deprecated module note: [modules/daftar_account_base.md](../modules/daftar_account_base.md).
7. Security: native-first groups/`ir.access`/locks/chatter; thin `daftar_security_access` only for cross-cutting packs/matrix/lock UI — [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md).

## Cross-Cutting Concerns (planned)

| Concern | Approach | Status |
|---------|----------|--------|
| Multi-company | Follow standard Odoo company rules unless decided otherwise | planned |
| Company currency | USD company; SYP (and others) on transactions | accepted (ADR-008; supersedes ADR-004) |
| Analytic / project costing | Departments plan (dynamic analytic accounts) + Project Plan; optional project→department field | **design** (ADR-009); module not implemented |
| Localization (Syria) | CoA/taxes still planned (no `l10n_sy`); packaging approach TBD without `daftar_account_base` | planned (ADR-003) |
| Security / SoD / audit | Native groups + locks + chatter; Daftar role packs / approval matrix / domain SoD; never Settings for clerks | **design** (ADR-019); not security-approved |
| External integrations | Document per module when introduced | none yet |

## Related Documents

- Module inventory: [MODULE_REGISTRY.md](MODULE_REGISTRY.md)
- Accounting roadmap: [ACCOUNTING_ROADMAP.md](../03-accounting/ACCOUNTING_ROADMAP.md)
- Implementation blueprint: [IMPLEMENTATION_BLUEPRINT.md](../06-delivery/IMPLEMENTATION_BLUEPRINT.md)
- Final spec audit: [FINAL_SPEC_AUDIT.md](../06-delivery/FINAL_SPEC_AUDIT.md)
- Decision/blocker register: [DECISION_AND_BLOCKER_REGISTER.md](../02-decisions/DECISION_AND_BLOCKER_REGISTER.md)
- Analytic design: [ANALYTIC_ACCOUNTING_DESIGN.md](../03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md)
- Financial reports design: [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md)
- Security design: [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md)
- Decisions: [DECISIONS.md](../02-decisions/DECISIONS.md)
- Data models: [DATA_MODELS.md](DATA_MODELS.md)
