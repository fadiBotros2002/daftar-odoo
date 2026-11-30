# asas_security_access

## A. Module Overview

- **Technical name**: `asas_security_access`
- **Display name**: ASAS Security Access
- **Business purpose**: Thin cross-cutting security layer — ASAS role packs that compose native Odoo groups (without changing global `group_account_manager` implications), shared approval-threshold matrix skeleton, Controller lock-date UI, and grant wizard. Does **not** reimplement Odoo ACL/record-rule engines or restore `asas_account_base`.
- **Current status**: `implemented` (DEV on `odoo_20`)
- **Version**: `20.0.1.1.0`
- **Dependencies** (`depends`): `account`, `mail`
- **Related modules**: Consumed later by domain modules; native `account` remains ACL owner for moves/payments
- **Design doc**: [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) (ADR-019)
- **Evidence**: [F02_DEV_PACKAGE.md](../04-domains/F02_DEV_PACKAGE.md), `asas_security_access/F02_SOD_PILOT_SOP.md`

## B. Business Scenarios

### Scenario: Grant accountant full journal features without Settings admin
- **Actors / roles**: System Admin or Finance Controller
- **Steps**: Accounting → Configuration → ASAS Security → Grant Role Pack → select user → Accountant → Apply
- **Expected results**: User gets `account.group_account_user` via pack; no `base.group_system`
- **Status**: `implemented`

### Scenario: Controller sets period lock
- **Actors / roles**: Finance Controller
- **Steps**: ASAS Security → Period Lock Dates → set soft locks → Apply (hard lock requires confirmation)
- **Expected results**: Native company lock fields updated; chatter note posted
- **Status**: `implemented`

### Scenario: Review approval bands
- **Actors / roles**: Controller / Accounting Admin / Auditor (read)
- **Steps**: ASAS Security → Approval Matrix
- **Expected results**: Interim SOP rows visible; `threshold_set` false until Finance fills SEC-THRESH-1
- **Status**: `implemented` (skeleton; enforcement for core AR/AP remains SOP)

## C. Technical Architecture

- **New models**: `asas.approval.matrix`
- **Wizards**: `asas.role.grant.wizard`, `asas.lock.date.wizard`
- **Groups** (privilege `ASAS Role Pack`):
  - `group_asas_ap_clerk` → `account.group_account_invoice`
  - `group_asas_ar_clerk` → `account.group_account_invoice`
  - `group_asas_treasury` → `account.group_account_basic`
  - `group_asas_accountant` → `account.group_account_user`
  - `group_asas_accounting_admin` → `account.group_account_manager` + `account.group_account_user`
  - `group_asas_controller` → manager + user (dual-hat lean)
  - `group_asas_auditor` → `account.group_account_readonly`
- **Menus**: under `account.menu_finance_configuration` → ASAS Security
- **Tests**: `tests/test_role_packs.py` (tag `asas_security`)

## D. Implemented Features

| Feature | Status | Notes |
|---------|--------|-------|
| Role packs | `implemented` | 7 packs; ADR-007 preserved |
| Grant wizard | `implemented` | Controller / System Admin |
| Approval matrix | `implemented` | Skeleton + 4 interim SOP rows; thresholds unset |
| Lock-date UI | `implemented` | Controlled sudo write of lock fields only |
| Structured audit events | `design` | Chatter-first (SEC-EVT-1); not built |
| Full T-SEC-01..16 multi-app | `planned` | Blocked on HR/project/domain modules |

## E. Change History

| Date | What changed | Why | Files | Workflows | Compatibility |
|------|--------------|-----|-------|-----------|---------------|
| 2026-11-26 | Module spec created (design only) | Phase 1 security design | this file; SECURITY… | WF-SEC-* | docs only |
| 2026-11-30 | Implemented thin module on `odoo_20`; 13 unit tests PASS | F02 DEV A→Z; SEC-MOD-1 | `custom_addons/asas_security_access/**`; F02_DEV_PACKAGE.md | WF-SEC-001/002 | Community; no Enterprise |
