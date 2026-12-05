# MVP V1 — Test Evidence

**Date:** 2026-12-02  
**DB:** `odoo_20`  
**Backup before install/upgrade:** `20261202_104142`

## Modules installed/upgraded

| Module | Version | Action |
|--------|---------|--------|
| `daftar_account_reports` | 20.0.1.0.0 | installed |
| `daftar_accounting_ui` | 20.0.3.0.0 | upgraded |
| `daftar_security_access` | 20.0.1.2.0 | upgraded (Arabic role labels) |

## Automated tests

Command:

```text
odoo-bin -c odoo20.conf -d odoo_20 -u daftar_account_reports --test-enable --stop-after-init --no-http --test-tags=daftar_account_reports,daftar_accounting_ui
```

**Result:** `0 failed, 0 error(s) of 8 tests`

| Suite | Cases |
|-------|--------|
| `daftar_account_reports.tests.test_v1_reports` | TB, P&L, BS, Partner Ledger |
| `daftar_accounting_ui.tests.test_daftar_post_invoice` | native post button, post once, reject re-post, access group |

Filestore GC `PermissionError` noise on Windows — unrelated to test assertions.

## Owner UAT checklist (manual — not run by agent)

1. Open **الدفتر** → لوحة المحاسب  
2. Create customer / vendor / contact  
3. Draft + post customer invoice + print PDF  
4. Register payment + bank/cash match  
5. Open reports: TB / P&L / BS / Partner ledger → عرض التقرير  
6. Confirm role packs Arabic names under Daftar Security  
7. Confirm tax rates remain DEV watermark (not production statutory)

**Status after this package:** ready for **employee/owner testing** — **not** production GO.
