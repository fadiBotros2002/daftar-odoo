# asas_security_access

## A. Module Overview

- **Technical name**: `asas_security_access`
- **Display name**: ASAS Security, Permissions & Audit Access
- **Business purpose**: Thin cross-cutting security layer — ASAS role packs that compose native Odoo groups (without changing global `group_account_manager` implications), shared approval-threshold matrix, optional lock-date UI, optional structured audit events, and access-test helpers. Does **not** reimplement Odoo ACL/record-rule engines or restore `asas_account_base`.
- **Current status**: `design`
- **Version**: —
- **Dependencies** (`depends`): `base`, `account` (proposed); soft links to domain modules when installed
- **Related modules**: All planned accounting custom modules consume role packs / matrix; native `account` / `hr` / `purchase` / `stock` / `project` remain ACL owners for their models
- **Design doc**: [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) (ADR-019 proposed)

## B. Business Scenarios

### Scenario: Grant accountant full journal features without Settings admin
- **Actors / roles**: System Admin or Controller using grant wizard
- **Business requirements**: Assign `group_asas_accountant` → implies `account.group_account_user`; never grant `base.group_system` to clerks
- **Preconditions**: Module installed; ADR-007 preserved
- **Steps**: Select user → apply role pack → verify menus
- **Expected results**: Misc JE visible; Settings not granted
- **Exceptions / edge cases**: User already has conflicting packs — wizard shows diff

### Scenario: Controller sets period lock
- **Actors / roles**: Finance Controller
- **Business requirements**: Soft/hard locks with chatter; exceptions time-boxed
- **Preconditions**: Lock UI (SEC-LOCK-UI-1) or Settings write rights
- **Steps**: Set fiscal/tax/sale/purchase/hard dates → optional exception
- **Expected results**: Posting respects native lock engine
- **Exceptions / edge cases**: Hard lock irreversible

## C. Technical Architecture

- **Odoo models used**: `res.users`, `res.groups`, `res.company` (lock fields), `account.lock_exception`, `mail.message`
- **Inherited models**: Possibly `res.users` / `res.company` for wizards only
- **New models** (proposed): approval matrix config; optional `asas.audit.event`; role-pack grant wizard
- **Security rules**: ASAS composition groups only; no duplicate move ACLs
- **XML views**: Grant wizard; lock wizard; matrix config; auditor menus read-only links
- **Menus and actions**: Under Accounting → Configuration / Review (group-gated)
- **Scheduled actions**: None required for pilot
- **External integrations**: None

## D. Implemented Features

| Feature | Status | Notes |
|---------|--------|-------|
| Role packs / grant wizard | `design` | Replaces intent of deleted base grant UX |
| Approval matrix | `design` | Thresholds finance-owned (SEC-THRESH-1) |
| Lock-date UI | `design` | SEC-LOCK-UI-1 |
| Structured audit events | `design` | Optional; chatter-first (SEC-EVT-1) |
| Access test helpers | `design` | T-SEC-01..16 |

**No feature is `implemented` — no module folder/code exists.**

## E. Change History

| Date | What changed | Why | Files | Workflows | Compatibility |
|------|--------------|-----|-------|-----------|---------------|
| 2026-11-26 | Module spec created (design only) | Phase 1 security design | this file; SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md | WF-SEC-*; WF-ACC-017 | docs only |
