# F04-UI — Credit notes + journal entries (20.0.2.3.0)

**Date**: 2026-12-01  
**DB**: `odoo_20`  
**Backup**: `20261201_143540`

## Shipped

| Menu | Model / type |
|------|----------------|
| العملاء → إشعارات دائن | `account.move` `out_refund` |
| الموردون → مرتجعات الموردين | `account.move` `in_refund` |
| المحاسبة → قيود يومية | `account.move` `entry` (debit/credit lines + post) |

## Core accountant UI checklist (app محاسبة أساس)

- [x] فواتير العملاء
- [x] إشعارات دائن
- [x] مقبوضات العملاء
- [x] بطاقات العملاء
- [x] فواتير الموردين
- [x] مرتجعات الموردين
- [x] مدفوعات الموردين
- [x] بطاقات الموردين
- [x] حركات البنك + مطابقة
- [x] كشوف مجمّعة
- [x] قيود يومية
- [x] دليل الحسابات
- [x] الدفاتر
- [ ] لوحة رئيسية / أيقونة تطبيق (polish)
- [ ] تقارير مالية (Feature F10 — not this module alone)

## Not production-ready

Finance/legal approval still open; owner should tour UI on `:8069`.
