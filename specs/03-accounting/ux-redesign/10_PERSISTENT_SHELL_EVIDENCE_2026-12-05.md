# Persistent Daftar App Shell — Evidence 2026-12-05

**Backup:** `custom_addons/backups/dev/20261205_115846/`  
**Module:** `daftar_accounting_ui` **20.0.6.1.0**  
**DEV DB:** `odoo_20`

## Root cause

Homepage was an OWL **client action**. Sidebar lived inside that action. Calling `action.doAction()` replaced the controller in `ActionContainer`, which **unmounted** the shell and restored the default Odoo chrome.

## Architecture chosen (Odoo 20 Community)

Maintainable extension — **no core edits, no iframes, no DOM relocation**:

1. Patch `WebClient` + inherit `web.WebClient` template.
2. When current app is الدفتر (`daftar_accounting_ui.menu_daftar_accounting_root`), wrap `ActionContainer` in `.o_daftar_app` with persistent `DaftarShellSidebar`.
3. Native `act_window` / client actions render in `.o_daftar_outlet` only.
4. Homepage `daftar_workspace` is **content-only** (queues/CTAs) inside the outlet.
5. Styles scoped under `body.o_daftar_shell_mode` / `.o_daftar_app` so other apps stay native.

## Browser journey (Playwright, `daftar_ui`, 1440×900)

| Step | Screenshot | Sidebar | Shell mode | Dark navbar |
|------|------------|---------|------------|-------------|
| Homepage | `persist_01_home_1440.png` | yes | yes | `rgb(11,18,32)` |
| Customers list | `persist_02_customers_1440.png` | yes | yes | yes |
| Invoice form | `persist_03_invoice_form_1440.png` | yes | yes | yes |
| Browser back → list | `persist_04_back_list_1440.png` | yes | yes | yes |
| Vendors | `persist_05_vendors_1440.png` | yes | yes | yes |
| Home again | `persist_06_home_again_1440.png` | yes | yes | yes |

- Console page errors: **none**
- `OK_ALL_SIDEBAR`: **True**
- URLs use normal action routes (`/odoo/action-589`, `/odoo/action-589/6`) — shell stays via WebClient, not nested fake stacks

## Files

- `static/src/shell/daftar_shell.{js,xml,scss}`
- `static/src/shell/daftar_shell_constants.js`
- `static/src/workspace/*` (homepage content only)
- `models/daftar_workspace.py` (`action_id` on nav items)

## Follow-ups

- Further density polish on native control panel / badges inside outlet
- Expand journey screenshots for expenses, treasury, reports
- Owner visual APPROVE
