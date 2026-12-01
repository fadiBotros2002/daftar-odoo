# F04 — Step 3: Post DEV customer invoice

**Feature**: F04 core  
**Date**: 2026-12-01  
**DB**: `odoo_20`  
**Backup before**: `custom_addons/backups/dev/20261201_135323/`

## Result

| Item | Value |
|------|-------|
| Invoice | **INV/2026/00001** (`ref=F04-2-DEV`, id=6) |
| State | **posted** |
| Payment state | **not_paid** |
| Amount / residual | **100.00 USD** |
| GL | Dr **121000** 100 · Cr **400000** 100 |
| Analytic | 1 line: project **F03 DEV Sample** + **DEPT-ARCH**, amount **100** |
| Posted moves on DB | **1** |

## Not done

- Customer payment / BNK1  
- Bank statement recon (OR 101403 → 101401)  
- Vendor bill  

## Next

Register 100 USD receipt on **BNK1** (expect outstanding **101403** until recon).
