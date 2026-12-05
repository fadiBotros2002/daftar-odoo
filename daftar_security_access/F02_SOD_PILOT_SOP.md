# F02 — Pilot SoD / Attachment SOP (DEV)

**Date**: 2026-11-30  
**DB**: `odoo_20`  
**Status**: interim operating procedure — **not** finance/legal GO approval  
**Module**: `daftar_security_access` 20.0.1.0.0

## Role packs (use Grant wizard)

| Pack | Use for | Must not |
|------|---------|----------|
| AP Clerk | Vendor bills draft/post (invoice group) | Misc JE, CoA, Settings |
| AR Clerk | Customer invoices | Misc JE, CoA, Settings |
| Treasury | Payments + bank statements | CoA, Settings, wages |
| Accountant | Full accounting incl. misc JE | Settings admin |
| Accounting Admin | CoA/journals/taxes + full accounting | Settings (`base.group_system`) |
| Finance Controller | Locks, exceptions, oversight (+ dual-hat post) | Day-to-day as only clerk if staffing allows |
| Internal Auditor | Read-only / audit trail | Create/post/pay |

Never grant **Settings / Administration** to clerks via the grant wizard.

## Core AR/AP (pilot — W-APPR-1)

- Dual-control before post = **chatter + optional `review_state`**, not a custom ACL split.
- Prefer different users for prepare vs pay when two people exist (SoD-PAY-1 detective).
- Approval Matrix rows exist as placeholders; **Threshold Confirmed by Finance = False** until SEC-THRESH-1.

## Period locks (W-LOCK-1)

- Owner: **Finance Controller** via Accounting → Configuration → Daftar Security → Period Lock Dates.
- Prefer soft locks; hard lock needs explicit confirmation and is irreversible.

## Attachments / confidentiality

- Follow document design ADR-023 checklists when available.
- No public payroll/wage files; wage fields remain native HR-manager gated when HR is installed.
- Do **not** claim chatter/hash legally tamper-proof (SEC-AUDIT-1 open).

## Out of this DEV SOP

- Domain SoD for advances / payroll / budgets / assets (modules not installed yet).
- Invented USD approval thresholds.
- Production Settings break-glass policy finalization (SEC-ADMIN-1).
