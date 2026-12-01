# F04 — Step 4: Customer receipt 100 USD via BNK1

**Feature**: F04 core  
**Date**: 2026-12-01  
**DB**: `odoo_20`  
**Backup before**: `custom_addons/backups/dev/20261201_135617/`

## Result

| Item | Value |
|------|-------|
| Invoice | **INV/2026/00001** → `payment_state=paid`, residual **0** |
| Payment | **PBNK1/2026/00001** · reconciled · 100 USD |
| Outstanding account | **101403** (Community fallback; method line NULL) |
| Payment GL | Dr **101403** 100 · Cr **121000** 100 |
| Bank **101401** balance | **0** (not moved yet — no statement recon) |
| OR **101403** balance | **100** |

## Meaning

- Customer AR cleared in the books.  
- Cash sits in **Outstanding Receipts** until a bank statement line is matched → then 101403 → 101401.

## Next

Bank statement line + reconcile to clear **101403 → 101401**.
