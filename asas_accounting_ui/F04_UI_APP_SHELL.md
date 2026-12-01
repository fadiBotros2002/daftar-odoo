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
| العملاء | فواتير · إشعارات دائن · مقبوضات · بطاقات |
| الموردون | فواتير · مرتجعات · مدفوعات · بطاقات |
| الخزينة والبنك | حركات (+ مطابقة) · كشوف مجمّعة |
| المحاسبة | قيود يومية مبسّطة · دليل الحسابات · الدفاتر |

## Still next

- Owner tour + F04 accounting verify (e.g. bank match pilot)
- Analytic columns on invoice lines (optional)
- Financial reports → Feature F10

## Upgrade trail

- **2.0.0** shell · **2.1.0** payments · **2.2.0** bank · **2.3.0** credit/JE · **2.4.0** dashboard+icon
