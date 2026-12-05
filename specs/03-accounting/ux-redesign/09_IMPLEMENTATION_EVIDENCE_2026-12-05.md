# UX Implementation Evidence — 2026-12-05

**Backup before upgrades:** `custom_addons/backups/dev/20261205_111135/` · `20261205_112624/`  
**Modules:** `daftar_security_access` 20.0.1.3.0 · `daftar_accounting_ui` **20.0.5.2.0**

## Architecture pivot (owner rejection → OWL App Shell)

Incremental form/CSS dashboard was rejected. Replaced primary home with:

| Piece | Path |
|-------|------|
| OWL client action `daftar_workspace` | `static/src/workspace/daftar_workspace.{js,xml,scss}` |
| `ir.actions.client` | `views/daftar_workspace_action.xml` |
| Menu الرئيسية | → `action_daftar_workspace` |
| Backend payload | `models/daftar_workspace.py` → `get_workspace_data()` |

Shell provides RTL sidebar, page header, role-aware queues/quick actions, and opens **native** Daftar `act_window` actions (ACLs preserved).

## Visual evidence (Playwright, headless Chromium)

Saved under `ux-redesign/evidence/`:

| File | Viewport | Sidebar box |
|------|----------|-------------|
| `shell_home_1920x1080.png` | 1920×1080 | x=1660, w=260 |
| `shell_home_1440x900.png` | 1440×900 | x=1200, w=240 |
| `shell_home_1366x768.png` | 1366×768 | x=1126, w=240 |

Verified in browser:

- Title «الرئيسية» + Arabic subtitle  
- Persistent RTL dark sidebar (الدفتر / Daftar)  
- Nav: العمل اليومي + الإدارة المالية  
- Quick actions: فاتورة عميل / فاتورة مورد / مصروف مكتب  
- Finance strip + attention queues (e.g. 2 مسودات فواتير)  
- Orientation cards: أين أنا؟ / ماذا أفعل؟ / كيف أعود؟  
- Odoo horizontal menu sections **hidden** while shell is active  
- Sidebar nav → فواتير العملاء (native list) works  

## Tests / upgrade

- Module upgrade on `odoo_20` clean (no CRITICAL)  
- Workspace RPC `get_workspace_data` returns role-aware payload for `daftar_ui`

## Known follow-ups (not milestone blockers)

- Persist App Shell around native list/form screens (sidebar stays while browsing)  
- Phase 4+ screen polish (payments / expenses / advances)  
- Soften remaining Odoo systray chrome further  
- Role screenshots (clerk / cashier packs)  

## Not claimed

- Production-ready / finance-legal GO  
- Full replacement of every native Odoo view  
- APPROVED by owner (awaiting owner visual review of evidence PNGs)
