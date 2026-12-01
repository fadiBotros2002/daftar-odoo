# F04 — Step 2: DEV draft customer invoice (+ analytic)

**Feature**: F04 core  
**Date**: 2026-12-01  
**DB**: `odoo_20`  
**Backup before**: `custom_addons/backups/dev/20261201_120238/`

## Created

| Item | Value |
|------|-------|
| Partner | **F04 DEV Customer — Test Co** (`ref=F04-DEV-CUST`) |
| Product | **F04 DEV Consulting Service** (`F04-DEV-SVC`) → income **400000**, no taxes |
| Invoice | `account.move` **id=6**, `ref=F04-2-DEV` |
| Journal | **INV** |
| State | **draft** (not posted) |
| Amount | **100.00 USD** · tax 0 · residual 100 |
| Analytic | `{'5,1': 100}` = F03 sample project + DEPT-ARCH |
| Preview AML | Dr **121000** 100 / Cr **400000** 100 |

## Explicitly not done

- **Post** / confirm  
- Payment / bank statement  
- Vendor bill  

## Next small step

Post this invoice (`action_post`) and verify AR balance + analytic lines — then payment via BNK1.
