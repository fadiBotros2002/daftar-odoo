# asas_account_base

## A. Module Overview

- **Technical name**: `asas_account_base`
- **Display name**: ASAS Accounting Base
- **Business purpose**: Phase 1A technical foundation for ASAS Ventures accounting on Odoo 20 Community. Provides configuration markers, ASAS accountant groups, a grant-access wizard, and extension hooks for future Syrian localization — without loading CoA/taxes or posting moves.
- **Current status**: `in_progress` (Phase 1A implemented; CoA/tax localization deferred to Phase 1B+)
- **Version**: `1.0.0`
- **Dependencies** (`depends`): `account`
- **Related modules**: planned consumers — `asas_analytic_accounting`, `asas_account_reports`, later localization data

## B. Business Scenarios

### Scenario: Enable full Community accounting UI for finance users

- **Actors / roles**: Accounting Administrator / System Admin
- **Business requirements**: Journal entries and full accounting menus require `account.group_account_user`. Community `account.group_account_manager` does not imply that group.
- **Preconditions**: `asas_account_base` installed; user is internal
- **Steps**:
  1. Open Invoicing → Configuration → ASAS Accounting → Grant Accounting Access, or Settings → Invoicing → ASAS Accounting → Grant Access to Users.
  2. Select users; optionally also grant ASAS Accounting Administrator.
  3. Confirm.
- **Expected results**: Users receive `group_asas_accountant` (implies `account.group_account_user`). Standard `group_account_manager` implications unchanged.
- **Exceptions / edge cases**: Do not use this to change company currency or load CoA.

### Scenario: Track localization progress

- **Actors / roles**: Finance lead
- **Business requirements**: Record that foundation is installed and CoA is still pending.
- **Steps**: Set company / settings field `asas_localization_state` (`foundation` → `coa_pending` → `localized`).
- **Expected results**: Marker only; no accounting data created.

## C. Technical Architecture

- **Odoo models used**: `res.company`, `res.config.settings`, `account.chart.template`, `res.users`, `res.groups`
- **Inherited models**:
  - `res.company`
  - `res.config.settings`
  - `account.chart.template`
- **New models**:
  - `asas.grant.accounting.access.wizard` (TransientModel)
- **Fields and relationships** (`res.company`):
  - `asas_localization_state` (Selection)
  - `asas_accounting_notes` (Text)
  - `asas_target_currency_code` (Char, computed, always `SYP`)
  - `asas_is_syp_company_currency` (Boolean, computed)
- **Computed fields**: currency info fields; settings `asas_localization_ready` from chart template hook
- **Constraints**: none beyond standard
- **Security rules** (groups, ACLs, record rules):
  - Privilege `ASAS Accounting`
  - `group_asas_accountant` → implies `account.group_account_user`
  - `group_asas_accounting_admin` → implies ASAS accountant + `account.group_account_manager`
  - **Does not** modify `account.group_account_manager` implied_ids
  - Wizard ACLs via `security/ir.access.csv` (Odoo 20 `ir.access` format)
- **XML views**: company page, settings block, wizard form
- **Menus and actions**: Configuration → ASAS Accounting → Grant Accounting Access
- **Scheduled actions**: none
- **External integrations**: none
- **Extension hooks**:
  - `account.chart.template._asas_localization_ready()` → `False` in Phase 1A
  - `account.chart.template._asas_get_pending_localization_code()` → `'asas_sy'`

## D. Implemented Features

### Feature: Phase 1A technical foundation

- **Business scenario**: Safe installable base for ASAS accounting
- **Implementation details**: Module scaffold, company/settings markers, ASAS groups, grant wizard, chart template hooks; no CoA/tax/journal/move creation; no currency overwrite
- **Important methods and fields**: `action_grant` on wizard; `_asas_localization_ready` on chart template
- **Related file paths**:
  - `custom_addons/asas_account_base/__manifest__.py`
  - `custom_addons/asas_account_base/models/*.py`
  - `custom_addons/asas_account_base/wizard/*`
  - `custom_addons/asas_account_base/security/*`
  - `custom_addons/asas_account_base/views/*`
  - `custom_addons/asas_account_base/tests/*`
- **Dependencies**: `account`
- **Status**: `implemented` (Phase 1A only)

## E. Change History

### 2026-11-23 — Phase 1A implementation

- **What changed**: Created installable `asas_account_base` with groups, wizard, company/settings UI, chart template hooks, and automated tests.
- **Why**: Establish a safe Community foundation before Syrian CoA/tax content (Phase 1B).
- **Affected files**: all files under `custom_addons/asas_account_base/`; specs updates listed in `CHANGELOG.md`
- **Affected workflows**: WF-ACC-005 group policy path; localization tracking
- **Compatibility**: Safe on existing DBs; does not post moves or change currency. Tested on disposable DB `asas_account_base_test`.
