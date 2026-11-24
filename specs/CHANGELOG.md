# Changelog

Project-level chronological log of meaningful custom ERP changes (code and specs).

Format: newest first.

---

## 2026-11-23

### asas_account_base Phase 1A (TASK 02)

- **What**: Implemented installable `custom_addons/asas_account_base` — foundation only: company/settings markers, ASAS accountant groups, grant-access wizard, chart template hooks, automated tests. No CoA/taxes, no move posting, no currency overwrite. Did not change global `group_account_manager` implications (ADR-007).
- **Why**: Provide a safe Community foundation and deliberate accountant access path before localization content.
- **Affected files**:
  - `custom_addons/asas_account_base/**` (new module)
  - `odoo20.conf` (`addons_path` += `custom_addons`)
  - `odoo20_asas_test.conf` (disposable test DB config)
  - `custom_addons/specs/modules/asas_account_base.md`
  - `custom_addons/specs/MODULE_REGISTRY.md`, `ACCOUNTING_ROADMAP.md`, `ARCHITECTURE.md`, `DECISIONS.md`, `KNOWN_ISSUES.md`, `DATA_MODELS.md`, `PROJECT_OVERVIEW.md`, `CHANGELOG.md`
- **Affected workflows**: WF-ACC-005 access path; localization state tracking
- **Compatibility**: Install/upgrade verified on disposable DB `asas_account_base_test`; 11/11 tagged tests passed
- **UNVERIFIED**: UI menu visibility on interactive login; install onto existing company DB `odoo_20` (intentionally not done)

### Accounting core source audit (TASK 01)

- **What**: Completed a source-only technical audit of Odoo 20 Community accounting (`account`, `analytic`, `contacts`, `hr`, `hr_expense`, related). Documented feature matrix, custom module recommendations, dependency map, development order, and proposed `asas_account_base` scope. No custom modules coded; no DB mutations; no journal posts.
- **Why**: Establish factual Community baseline before building ASAS accounting modules.
- **Affected files**:
  - `custom_addons/specs/ACCOUNTING_CORE_AUDIT.md` (new)
  - `custom_addons/specs/ACCOUNTING_FEATURE_MATRIX.md` (new)
  - `custom_addons/specs/ACCOUNTING_ROADMAP.md` (new)
  - `custom_addons/specs/README.md`
  - `custom_addons/specs/PROJECT_OVERVIEW.md`
  - `custom_addons/specs/MODULE_REGISTRY.md`
  - `custom_addons/specs/BUSINESS_WORKFLOWS.md`
  - `custom_addons/specs/ARCHITECTURE.md`
  - `custom_addons/specs/DECISIONS.md` (ADR-003..006)
  - `custom_addons/specs/KNOWN_ISSUES.md` (KI-003..007)
  - `custom_addons/specs/CHANGELOG.md`
- **Affected workflows**: documented Community baselines WF-ACC-001..011 as planned
- **Compatibility**: documentation-only; no impact on running Odoo databases
- **UNVERIFIED**: runtime install state, menu visibility, end-to-end posting flows

---

## 2026-11-16

### Specs & Cursor memory bootstrap

- **What**: Created `custom_addons/specs/` knowledge base and always-applied Cursor rule `.cursor/rules/odoo-specs.mdc`. Allowed `.cursor` in `.gitignore` so project rules can be versioned.
- **Why**: Establish mandatory, self-updating documentation as the source of truth before custom module development.
- **Affected files**:
  - `.gitignore` (`!.cursor` exception)
  - `.cursor/rules/odoo-specs.mdc`
  - `custom_addons/specs/README.md`
  - `custom_addons/specs/PROJECT_OVERVIEW.md`
  - `custom_addons/specs/ARCHITECTURE.md`
  - `custom_addons/specs/MODULE_REGISTRY.md`
  - `custom_addons/specs/BUSINESS_WORKFLOWS.md`
  - `custom_addons/specs/DATA_MODELS.md`
  - `custom_addons/specs/CHANGELOG.md`
  - `custom_addons/specs/DECISIONS.md`
  - `custom_addons/specs/KNOWN_ISSUES.md`
  - `custom_addons/specs/modules/.gitkeep`
  - `custom_addons/specs/modules/README.md`
- **Affected workflows**: none (no business modules yet)
- **Compatibility**: documentation-only; no impact on running Odoo databases
