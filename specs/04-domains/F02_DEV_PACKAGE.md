# F02 — DEV completion package (A→Z management scope)

**Feature**: F02 — Security, permissions & audit  
**Date**: 2026-11-30  
**DB**: `odoo_20`  
**Status**: **IMPLEMENTED** for **DEV / management** scope  
**Not**: finance/legal GO · SEC-THRESH-1 amounts · SEC-AUDIT-1 legal weight · full T-SEC-01..16 multi-app UAT

**Backup before install**: `custom_addons/backups/dev/20261130_155442/`

---

## Delivered on `odoo_20`

| Area | Evidence |
|------|----------|
| SEC-MOD-1 | Adopted working lean: **build thin** `daftar_security_access` |
| Module | **installed** `20.0.1.1.0` on `odoo_20` |
| Role packs (7) | AP Clerk, AR Clerk, Treasury, Accountant, Accounting Admin, Finance Controller, Internal Auditor |
| KI-005 / ADR-007 | Accountant → `group_account_user`; Accounting Admin → manager **+** user; native manager imply **unchanged** |
| No Settings leak | No pack implies `base.group_system` (unit-tested) |
| Grant wizard | Accounting → Configuration → Daftar Security → Grant Role Pack |
| Lock wizard | Period Lock Dates (W-LOCK-1 Controller; hard lock needs confirm) |
| Approval matrix | Model + 4 interim SOP rows; `threshold_set=False` (SEC-THRESH-1 open) |
| Pilot SoD SOP | `daftar_security_access/F02_SOD_PILOT_SOP.md` |
| Unit tests | **13/13 PASS** (`--test-tags=daftar_security`) |

---

## Explicitly out of F02 DEV close

- Inventing USD approval thresholds (SEC-THRESH-1)  
- Claiming audit trail/hash legally tamper-proof (SEC-AUDIT-1)  
- Full T-SEC cases needing HR / purchase / stock / project / advances / payroll / budget modules  
- Production Settings break-glass final list (SEC-ADMIN-1)  
- Finance/legal policy approval (KI-022)

---

## Checklist

| # | Item | Status |
|---|------|--------|
| 1 | Backup before DB change | DONE `20261130_155442` |
| 2 | SEC-MOD-1 thin module | DONE |
| 3 | Role packs + KI-005 path | DONE |
| 4 | Grant wizard | DONE |
| 5 | Lock UI (SEC-LOCK-UI-1 lean) | DONE |
| 6 | Matrix skeleton + interim SOP | DONE (thresholds unset) |
| 7 | Unit smoke T-SEC core imply/ACL | DONE 13/13 |
| 8 | Close package → unlock F03 path | **DONE** (F03 still has own blockers) |

---

## Next feature

**F03** — Analytic departments & projects (still **BLOCKED** on project install / product decisions — see FEATURE_INDEX).
