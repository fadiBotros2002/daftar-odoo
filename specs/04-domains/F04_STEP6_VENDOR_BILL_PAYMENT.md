# F04 — Step 6: Vendor bill + payment (OP 101404)

**Feature**: F04 core  
**Date**: 2026-12-01  
**DB**: `odoo_20`  
**Backup before**: `custom_addons/backups/dev/20261201_160928/`

## Result

| Item | Value |
|------|-------|
| Vendor | **Daftar Pilot Vendor** |
| Bill | **BILL/2026/12/0001** · 50 USD · posted → `payment_state=paid`, residual **0** |
| Payment | **PBNK1/2026/00002** · outbound · `reconciled` · `is_matched=False` |
| **101404** (OP) | **0 → -50** (outstanding payments credit) |
| **101401** (Bank) | **100** unchanged (no statement match yet) |
| Verdict | **PASS** |

## Meaning

- Vendor AP cleared on the bill.  
- Cash sits on **Outstanding Payments 101404** until bank statement match (outbound −50) moves OP → bank.

## Next

Outbound bank line −50 + Daftar match wizard → clear **101404** and reduce **101401** by 50.
