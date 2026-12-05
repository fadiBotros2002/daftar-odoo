# F04 — Step 1: Core path unlock + baseline (read)

**Feature**: F04 (core AR/AP / treasury — **not** F04-UI track)  
**Date**: 2026-11-30  
**DB**: `odoo_20`  
**Backup before**: `custom_addons/backups/dev/20261130_164043/`  
**Owner go-ahead**: `وين صرنا؟؟` + `نفذ`

## Scope decision this step

| Track | Action |
|-------|--------|
| **F04 core** (native invoice/bill/payment/bank) | **UNLOCK → IN_PROGRESS** |
| **F04-UI** (asas_accounting_ui polish / UI-6) | Remains **paused as priority** — no UI work this step |

## Baseline (verified)

| Check | Result |
|-------|--------|
| Company | ASAS Ventures · **USD** |
| Transfer / suspense | **101701** / **101402** |
| Bank USD `BNK1` | → **101401** (renamed 2026-12-05: Bank — USD Operating) |
| Bank SYP `BNKS` | → **101200** |
| Cash USD `CSH1` | → **101500** (added 2026-12-05 — see `F01_ADD_101500.md`) |
| Cash SYP `CSHS` | → **101510** |
| Sale / Purchase | `INV` / `BILL` |
| OR / OP accounts | **101403** / **101404** present |
| BNK1 method `payment_account_id` | NULL (intentional; Community fallback to OR/OP — see F01 learn notes) |
| FX gain/loss | **441000** / **641000** · journal `EXCH` |
| Moves | 2 draft / **0 posted** |
| Partners | 1 customer (`Test Company`); **0 vendors** |
| F03 sample project | Present |
| `asas_accounting_ui` on DB | installed **20.0.1.8.0** (UI track still paused) |

## Not done this step

- Create/post customer invoice  
- Register payment / bank statement  
- Create vendor  
- SYP FX document  
- UI-6 testing  

## Next small step

**F04-2**: DEV customer invoice draft (+ optional analytic from F03 sample) — post only after owner OK or as next explicit `كمل`.
