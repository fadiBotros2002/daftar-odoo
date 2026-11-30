# F01 — DEV completion package (A→Z management scope)

**Feature**: F01  
**Date**: 2026-11-30  
**DB**: `odoo_20`  
**Status**: **IMPLEMENTED** for **DEV / management** scope  
**Not**: legal/GO finance approval · Syrian statutory tax · production rates

**Final backup before close writes**: `custom_addons/backups/dev/20261130_154605/`

---

## Delivered on `odoo_20`

| Area | Evidence |
|------|----------|
| Company currency USD | KI-010 / ADR-008 PASS |
| DEV CoA policy Preserve+Add | Owner accepted; ADR-012 DEV baseline |
| Bank SYP GL + journal | **101200** + **BNKS** (SYP) |
| Cash SYP GL + journal | **101510** + **CSHS** (SYP) |
| Still have BNK1 USD | **101401** |
| Liquidity utilities | 101402 / 101403 / 101404 / 101701 present |
| Company FX defaults | transfer 101701 · suspense 101402 · gain 441000 · loss 641000 · journal EXCH |
| DEV FX watermark | SYP rate **1 USD = 10 000 SYP** (technical `rate=10000`) — **not** market/legal |
| Multi-currency group | present on admin |
| Tax | Template 15%/0% **amounts unchanged**; names tagged **`[DEV-WATERMARK — NOT Syrian statutory]`**; **GATE-TAX-LEGAL-1 still OPEN** |
| Account count | **52** |
| Moves | 2 draft / 0 posted (unchanged by F01 close) |

---

## Explicitly out of F01 DEV close

- Inventing Syrian tax rates or changing fiscal country to Syria for GO  
- Full NEW CoA catalog (revenue splits, FA classes, advances GLs, …) — add later when needed under Preserve+Add  
- F02 security packs · F03 analytics · F04 post/pay  
- Approving CoA for production statutory filing  

---

## Checklist final

| # | Item | Status |
|---|------|--------|
| 1 | USD company currency | DONE |
| 2 | Baseline inspect | DONE |
| 3–4 | Preserve+Add DEV accept | DONE |
| 5 | DEV FX watermark | DONE |
| 6–7 | SYP bank + cash liquidity | DONE |
| 8 | Company defaults spot-check | DONE (OK) |
| 9 | Tax management-only watermark | DONE (gate remains for GO) |
| 10 | Close package → unlock F02 | **DONE** |

---

## Next feature

**F02** — Security, permissions & audit (after owner says `نفذ F02`).
