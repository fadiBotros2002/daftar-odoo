# F01 — Company currency verification (KI-010)

**Feature**: F01  
**Date**: 2026-11-29  
**Scope**: Read-only SQL on `odoo_20`. **No** account creates, **no** rates invented, **no** DB writes.

## Result

| Check | Value | Verdict |
|-------|-------|---------|
| Company | ASAS Ventures (`res_company` id=1) | OK |
| `currency_id` → | **USD** (`$`, active) | **PASS** vs ADR-008 |
| SYP currency row | active=`t` | Present |
| EUR currency row | active=`f` | Inactive (info) |
| `res_currency_rate` for USD/SYP | **0** rows each | Rates **not** configured yet |
| `account_account` count | **50** | Unchanged |
| `account_move` count | **0** | Safe for future CoA work *after* approval |

## Method

Local `psql` via credentials in workstation `odoo20.conf` (secrets not recorded). Queries: `res_company` ⋈ `res_currency`; currency list; account/move counts; rate row counts.

## What this does **not** approve

- ADR-012 / KI-015 — CoA design still **not** finance-approved  
- GATE-TAX-LEGAL-1 — no tax activation  
- Creating NEW GL accounts, journals, or FX rates  

## Next gate

Owner/finance: accept or edit [CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md) (**ADR-012**). Until then F01 stays **BLOCKED** for config changes.
