# F04-UI — Bank transactions + match wizard (20.0.2.2.0)

**Date**: 2026-12-01  
**DB**: `odoo_20`  
**Backup**: `20261201_142724`

## What shipped

Arabic Community bank UX under **محاسبة أساس → الخزينة والبنك**:

| Screen | Model | Purpose |
|--------|-------|---------|
| حركات البنك والنقد | `account.bank.statement.line` | Enter bank/cash lines; match outstanding payments |
| كشوف مجمّعة | `account.bank.statement` | Group lines with opening/closing balances |
| مطابقة حركة بنك | `asas.bank.match.wizard` | Match statement suspense ↔ payment outstanding (e.g. 101403 → 101401) |

## Engine notes

- No Enterprise bank reconciliation widget.
- Match follows Community test pattern: set statement suspense AML account to payment liquidity/outstanding account, then `reconcile()`.
- Access via Odoo 20 `ir.access.csv` (not legacy `ir.model.access.csv`).

## Owner check

1. Refresh UI (`Ctrl+F5`).
2. Open **محاسبة أساس → الخزينة والبنك → حركات البنك والنقد**.
3. New line: journal BNK1, amount +100, partner of pilot payment, label.
4. **مطابقة مع دفعة معلّقة** → select `PBNK1/2026/00001` → confirm.
5. Expect OR **101403** cleared toward bank **101401**.
