# F00 — Environment verification log (DEV workstation)

**Feature**: F00  
**Date**: 2026-11-28  
**Scope**: Read-only checks + conf template. No DB mutation. No secrets recorded.

## Checks performed

| Check | Result | Notes |
|-------|--------|-------|
| Odoo version | 20.0 FINAL | `odoo/release.py` |
| MIN_PY / MAX_PY | 3.12 … 3.14 | Official |
| System `python` | **3.10.11** | Below MIN_PY if used to run Odoo |
| Project `venv` Python | **3.12.10** | Meets MIN_PY — prefer this interpreter for Odoo |
| MIN_PG | 16 | Previously observed PG 18.4 on this host |
| `addons_path` includes `custom_addons` | **Yes** | KI-001 mitigated locally |
| `db_name` (local conf) | `odoo_20` | Live DEV DB name — do not mutate without owner OK |
| `http_interface` | `127.0.0.1` | Local-only bind |
| `list_db` | `True` | OK for local DEV; False on PROD |
| `proxy_mode` | `False` | OK for local DEV |
| Conf template | Created | `custom_addons/config/odoo.conf.example` (no secrets) |

## Still open (not done this step)

| ID | Item |
|----|------|
| INFRA-PY-1 | Launch scripts added (`scripts/start-odoo.*`); still confirm owner uses them daily |
| INFRA-HOST-1 | PROD host choice |
| INFRA-RPO-1 / INFRA-RTO-1 | Management targets |
| DOC-BK-1 | DB restore drill **PASS** on scratch (`F00_BACKUP_DRILL.md`); full filestore pair still open |
| T-INFRA / T-BDR | Formal test execution |

## Evidence paths

- This file  
- `custom_addons/config/odoo.conf.example`  
- Shell read-only: `python --version`, `venv\Scripts\python.exe --version`, conf key grep (no passwords)
