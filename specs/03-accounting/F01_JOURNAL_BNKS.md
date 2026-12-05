# F01-3 — Configure Bank SYP journal `BNKS`

**Feature**: F01  
**Date**: 2026-11-30  
**DB**: `odoo_20`  
**Backup**: `custom_addons/backups/dev/20261130_153820/`

---

## Context

Creating GL `101200` (`asset_cash`) auto-created journal **BNK2** via native `_create_default_journals`.  
This step configures that journal as the Daftar **Bank SYP** journal.

---

## Changes

| Field | Before | After |
|-------|--------|-------|
| id | 8 | 8 |
| code | BNK2 | **BNKS** |
| currency_id | empty (company USD) | **SYP** |
| default_account_id | 101200 | 101200 (unchanged) |
| name EN | Bank — SYP Operating | same |
| name AR | — | بنك — ليرة سورية تشغيلي |

Payment method lines (Manual inbound/outbound): left as native defaults (same pattern as BNK1).

---

## Journal map (bank/cash) after step

| Code | Currency | Default account |
|------|----------|-----------------|
| BNK1 | company (USD) | 101401 |
| **BNKS** | **SYP** | **101200** |

---

## Not done this step

- Cash SYP account/journal `101510`  
- FX rates  
- Tax  
- Payments / posting

---

## Next F01 step

Add **101510** Cash — SYP Petty Cash (+ auto cash journal), **or** one watermark DEV FX rate SYP↔USD.
