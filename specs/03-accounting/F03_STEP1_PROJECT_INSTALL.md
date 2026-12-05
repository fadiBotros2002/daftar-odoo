# F03 — Step 1: Install Project app (D8 / KI-012)

**Feature**: F03  
**Date**: 2026-11-30  
**DB**: `odoo_20`  
**Backup before**: `custom_addons/backups/dev/20261130_160709/`

## Decision recorded (DEV)

| ID | Decision | Notes |
|----|----------|-------|
| **D8** | **Yes — use Odoo `project` app** | Owner go-ahead (`اتكل ع الله`) after F02 |
| **KI-012** (project slice) | **Mitigated for Project** | `project` + `project_account` installed; stock/purchase/HR still uninstalled |

## Installed

| Module | State |
|--------|-------|
| `project` | **installed** |
| `project_account` | **installed** (auto with account) |
| Also pulled | `rating`, `portal_rating`, `project_sms`, `project_todo` |

## Verified

| Check | Result |
|-------|--------|
| Project Plan analytic | Present (`id=1`, name Project Plan) |
| `project.project` has `account_id` | True (analytic mixin) |
| Projects count | 0 (clean; no seed projects created this step) |
| Departments plan | **Not yet** — next F03 step |
| Analytic accounts | 0 |

## Not done this step

- Departments plan / starter depts  
- Sample project  
- `daftar_analytic_accounting` module  
- D4 mandatory applicability  
- D9 auto-create  

## Next small step

Create **Departments** analytic plan + starter department accounts (UI or thin seed module).
