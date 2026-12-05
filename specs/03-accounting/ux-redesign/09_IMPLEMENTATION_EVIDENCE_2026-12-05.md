# UX Implementation Evidence — 2026-12-05

**Backup before upgrade:** `custom_addons/backups/dev/20261205_111135/`  
**Modules upgraded:** `asas_security_access` 20.0.1.3.0 · `asas_accounting_ui` 20.0.4.1.0 · `asas_account_reports` 20.0.1.1.0 · office/advances/payroll 20.0.1.1.0  

## Delivered in this step (Phases 1–3 foundation)

| Area | Status |
|------|--------|
| Design System SCSS tokens + shared components | Implemented (`asas_design_system.scss`) |
| App menu IA (الرئيسية، عملاء، موردون، مصاريف، صندوق، موظفون، تقارير، متقدمة، إدارة) | Implemented |
| UI visibility groups (AR/AP split, no ACL expansion) | Implemented |
| Role-aware الرئيسية (queues + CTAs + finance indicators for accountant+) | Implemented |
| List-first invoices/bills | Implemented |
| Clerk Arabic copy (اعتماد بدل ترحيل) | Implemented |
| Hide standalone تقارير أساس app | Implemented (`active=False`) |
| Native Invoicing → محاسبة أودو for accountants only | Implemented |
| Admin security menus Arabic under ASAS الإدارة | Implemented |

## Tests

```text
0 failed, 0 error(s) of 19 tests
tags: /asas_security_access,/asas_accounting_ui
```

(Filestore PermissionError noise on Windows concurrent access — tests still green.)

## Shell verification

- Root children: الرئيسية · العملاء · الموردون · المصاريف · الصندوق والبنك · الموظفون والسلف · التقارير المالية · المحاسبة المتقدمة · الإدارة  
- `menu_asas_reports_root.active = False`  
- Native menu renamed محاسبة أودو; groups = account user/manager + auditor + system  
- AR pack implies `واجهة: العملاء`; AP pack does **not**  
- After group fix: AR/AP menus use UI groups only  

## Browser visual QA

Login credentials for owner UI were not available to the agent in this session. Odoo HTTP 200 on `:8069` after restart. **Owner should open محاسبة أساس and confirm visually.** Agent will continue browser QA when a DEV login is provided or already authenticated session exists.

## Rollback

1. Stop Odoo.  
2. Restore `custom_addons/backups/dev/20261205_111135/` (dump + filestore paired).  
3. Or reinstall previous module versions from git.

## Known follow-ups (next increments)

- Full form polish for payments / expenses / advances / payroll (Phase 4)  
- Treasury unmatched-first UX polish (Phase 5)  
- Browser screenshots per role  
- Ensure existing users get ASAS role packs so UI groups apply (grant wizard)  
- Soft-hide leftover English native strings inside authorized محاسبة أودو escape hatch  

## Not claimed

- Production-ready  
- Finance/legal GO  
- Complete OWL custom app shell replacing Odoo navbar (hybrid: Odoo shell + ASAS menus/CSS)  
