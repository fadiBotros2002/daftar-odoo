# F01 — Baseline live inspect on `odoo_20` (step 1 / A→Z)

**Feature**: F01  
**Date**: 2026-11-30  
**DB**: `odoo_20` only  
**Scope**: **Read-only** SQL. No creates, no rates invented, no CoA mutation, no tax activation, no learn-lab copy.

---

## Live snapshot

| Check | Value | Notes |
|-------|-------|-------|
| Company | ASAS Ventures | id=1 |
| Company currency | **USD** active | KI-010 still **PASS** (ADR-008) |
| SYP currency | **active** | Present |
| FX rates (`res_currency_rate`) USD/SYP | **0** rows | Block for multi-currency posting until SOP rate |
| `account_account` | **50** | Unchanged vs prior inventory |
| `account_move` | **2 draft** / 0 posted | Draft UI invoices only; not opening balances |
| `account_payment` | **0** | — |
| Journals | INV (sale→400000), BILL (purchase→600000), BNK1 (bank→**101401**), MISC, EXCH, CABA, STJ | **No** Bank SYP / Cash SYP journals yet |
| Liquidity codes | 101401 Bank · 101402 Suspense · 101403 OR · 101404 OP · 101701 Transit | Matches design authority |
| Fiscal country | **US** (id 233) | Generic template — **not** Syria statutory |
| Taxes present | 15% sale/purchase + 0% export/import | **Template leftovers** — do **not** treat as Syrian law; GATE-TAX-LEGAL-1 still open |

---

## F01 A→Z checklist (working)

| # | Item | Status |
|---|------|--------|
| 1 | Verify company currency USD (KI-010) | **DONE** |
| 2 | Live baseline (this doc) | **DONE** 2026-11-30 |
| 3 | Owner accept management CoA Preserve+Add as **DEV working baseline** (ADR-012) — not full legal/GO approval | **DONE** 2026-11-30 |
| 4 | Decide C-NUM-1 = Preserve+Add (no full renumber) | **DONE** (with #3) |
| 5 | DEV FX watermark SYP↔USD | **DONE** (1 USD = 10000 SYP) |
| 6 | Journals: BNK1 + **BNKS** + **CSHS** | **DONE** |
| 7 | NEW free GL: **101200** + **101510** | **DONE** |
| 8 | Company defaults spot-check | **DONE** |
| 9 | Tax management-only watermark; no invented Syrian rates | **DONE** (GATE remains for GO) |
| 10 | F01 completion package → unlock F02 | **DONE** (`F01_CLOSE_DEV.md`) |

---

## What this step does **not** do

- Approve CoA legally  
- Create accounts/journals  
- Set FX rates  
- Change fiscal country to Syria  
- Touch F04-UI / posting

---

## Next action (owner)

Reply with one of:

1. **`أوافق CoA Preserve+Add للتطوير`** — نعتبر تصميم الدليل قاعدة عمل DEV وننتقل لخطوة إعداد صغيرة (حساب/دفتر SYP أو سعر تجريبي موثّق).  
2. **`عدّل القائمة أولاً`** — تحدد ما يُقبل/يُرفض من NEW accounts قبل أي كتابة.  
3. **`سعر تجريبي فقط`** — إن أردت تأجيل CoA edits وبدء خطوة أسعار DEV فقط (مع watermark).
