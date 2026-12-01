# F04-UI — ASAS Accounting app shell (20.0.2.0.0)

**Date**: 2026-12-01  
**DB**: `odoo_20`  
**Backup**: `20261201_140154`  
**Owner ask**: واجهات كاملة للمحاسبة لموظف المحاسب (شركة أساس)

## What this is

Arabic **accountant-facing app** `محاسبة أساس` on top of native Odoo Community accounting engines.  
**Not** a rewrite of GL/invoice/payment engines.

## Menus shipped

| Section | Screens |
|---------|---------|
| العملاء | فواتير العملاء (UI مبسّطة) · مقبوضات · بطاقات العملاء |
| الموردون | فواتير الموردين (UI مبسّطة + ترحيل) · مدفوعات · بطاقات الموردين |
| الخزينة والبنك | حركات البنك والنقد (+ مطابقة) · كشوف مجمّعة |
| المحاسبة | قيود يومية · دليل الحسابات · الدفاتر |

## Still next (programming polish)

- Credit notes / refunds menus
- Analytic fields on invoice lines in ASAS form
- Dashboard home for accountant
- App icon

## Upgrade trail

- **20.0.2.0.0** app shell · **20.0.2.1.0** payments · **20.0.2.2.0** bank match (`F04_UI_BANK_RECON.md`)
