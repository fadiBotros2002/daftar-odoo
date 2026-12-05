# daftar_account_base

## A. Module Overview

- **Technical name**: `daftar_account_base`
- **Display name**: Daftar Accounting Base
- **Business purpose** *(historical)*: Was intended as Phase 1A technical foundation (configuration markers, Daftar accountant groups, grant-access wizard, localization hooks) without loading CoA/taxes or posting moves.
- **Current status**: `deprecated` — **intentionally deleted** from `custom_addons/` (git `8c83f20`, 2026-11-24). **Must not be restored.** No installable code exists. Do not treat as implemented or installed.
- **Version**: `1.0.0` (historical spec only)
- **Dependencies** (`depends`): `account` (historical)
- **Related modules**: Do **not** hard-depend new work on this module. Prefer Community `account` / `analytic` / planned modules that do not require `daftar_account_base`.

## B. Business Scenarios

Historical scenarios (groups/wizard/localization markers) are **obsolete as product direction** while this module remains deleted. Accountant access and CoA strategy must be redesigned under current Phase 1 foundation design if still needed — without restoring this module.

## C. Technical Architecture

Historical design summary (for archaeology only; **not present in the tree**):

- Inherited: `res.company`, `res.config.settings`, `account.chart.template`
- Transient: `daftar.grant.accounting.access.wizard`
- Currency fields in the old design assumed SYP company currency — **superseded by ADR-008 (USD company / SYP transactions)**
- Groups: `group_daftar_accountant`, `group_daftar_accounting_admin` (ADR-007 policy remains valid as a principle even without this module)

## D. Implemented Features

**None in the current repository.** Prior Phase 1A code was removed intentionally. Do not mark any feature here as `implemented`.

## E. Change History

### 2026-11-25 — Consistency review: deprecated / do not restore

- **What changed**: Status set to `deprecated`; clarified intentional deletion; currency note aligned to ADR-008; removed false `implemented` claims.
- **Why**: Specs must match the empty custom-module tree and Phase 1 design-only posture.
- **Affected files**: this spec; registry; roadmap; known issues; decisions
- **Compatibility**: documentation-only

### 2026-11-24 — Module files deleted

- **What changed**: All `custom_addons/daftar_account_base/**` files removed from git (`8c83f20`).
- **Why**: Intentional deprecation (project decision).
- **Affected workflows**: none active (no custom module installed)

### 2026-11-23 — Phase 1A implementation *(historical)*

- Brief installable scaffold existed then; superseded by deletion. Kept only as history in `CHANGELOG.md`.
