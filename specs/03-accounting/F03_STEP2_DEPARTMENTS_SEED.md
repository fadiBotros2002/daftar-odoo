# F03 — Step 2: Departments plan + starter accounts

**Feature**: F03  
**Date**: 2026-11-30  
**DB**: `odoo_20`  
**Backup before**: `custom_addons/backups/dev/20261130_163257/`

## Delivered

| Item | Result |
|------|--------|
| Module | `asas_analytic_accounting` **20.0.1.0.0** installed |
| Plan | **Departments** (`id=2`), `default_applicability=optional` (D4 pilot lean) |
| Dynamic column | `x_plan2_id` on `project.project` and `account.analytic.line` |
| Starter depts | DEPT-ARCH, DEPT-CONST, DEPT-IT, DEPT-ADMIN (company ASAS Ventures) |
| Project Plan | Unchanged (`id=1`, optional) |
| Projects | Still 0 |

## Starter departments

| Code | Name |
|------|------|
| DEPT-ARCH | Architecture & Engineering |
| DEPT-CONST | Construction & Contracting |
| DEPT-IT | IT & Software |
| DEPT-ADMIN | Administration / Shared Services |

Finance may rename/archive in UI; codes are stable hints.

## Not done this step

- Sample project with Project Plan analytic + optional Departments column  
- D9 auto-create analytic on project  
- Mandatory applicability (D4 later)  
- Distribution models  

## Next small step

Create one sample project linked to Project Plan analytic (± optional department).
