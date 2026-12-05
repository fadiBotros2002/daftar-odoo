# F04 — Step 5: Bank match clears OR → Bank (101403 → 101401)

**Feature**: F04 core  
**Date**: 2026-12-01  
**DB**: `odoo_20`  
**Backup before**: `custom_addons/backups/dev/20261201_154959/`  
**Tool**: Daftar wizard `daftar.bank.match.wizard` (Community path)

## Result

| Item | Value |
|------|-------|
| Payment | **PBNK1/2026/00001** → `is_matched=True` |
| Statement line | id **1** · +100 USD · BNK1 · reconciled |
| **101403** before → after | **100 → 0** |
| **101401** before → after | **0 → 100** |
| Verdict | **PASS** |

## Meaning

Pilot AR receipt cash is now on operating bank **101401**. Outstanding receipts **101403** cleared. Full invoice→payment→bank match cycle evidenced on DEV.

## Script

`daftar_accounting_ui/scripts/f04_step5_bank_match.py` (shell one-shot).
