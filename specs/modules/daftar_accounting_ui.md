# Module: daftar_accounting_ui

## A. Module Overview

| Field | Value |
|-------|--------|
| Technical name | `daftar_accounting_ui` |
| Business purpose | Arabic **accountant app** (الدفتر): invoices, bills, payments, bank, JE — native engines underneath |
| Current status | **in_progress** — DB **20.0.6.4.0** Persistent Shell + theme + operational homepage copy on `odoo_20` |
| Dependencies | `account`, `daftar_security_access`, `daftar_account_reports` (Community) |
| Related modules | Native Accounting; Feature **F04** / F04-UI; WF-ACC-* |
| Related Feature IDs | F04 (parent). Does **not** renumber F00–F12. |

## B. Business Scenarios

- Actor: user with `account.group_account_invoice`
- Goal: open **Daftar Accounting → فواتير العملاء**, create draft `out_invoice`, save, then post via native `action_post`
- Out of scope (UI-6): payment, bank reconciliation, OWL/JS, core patches

## C. Technical Architecture

- Models: `daftar.accounting.dashboard` (+ `get_workspace_data`); otherwise native `account.move` / payments
- Persistent shell: `static/src/shell/*` patches `WebClient` when current app is الدفتر; `ActionContainer` is the content outlet
- Homepage client action tag `daftar_workspace` — content only (`static/src/workspace/*`)
- Views: Daftar list/form (priority 99) rendered inside outlet
- Menus: independent root الدفتر
- No Odoo core file edits; no Enterprise; no iframes

## D. Implemented Features

| Feature | Status | Notes |
|---------|--------|-------|
| F04-UI-1 Draft customer invoice UI | draft create/save PASS; post/pay not tested | Owner: Test Company / 500 USD / tax 0 / draft |
| F04-UI-2 Compact Arabic UX | upgraded + owner visual PASS | Owner 2026-11-29; `F04_UI2_UPGRADE.md` |
| F04-UI-3 UX polish | upgraded on DB | `special=save`, denser lines, shorter banner |
| F04-UI-4/4b/4c Modern Full-Width + Action-589 UX | code ready / not upgraded | `F04_UI4_REVIEW.md`; full-width cards + responsive RTL + bigger draft button + modern Kanban + denser card layout for customer invoices |
| F04-UI-5 Customer Invoice List/Kanban Usability | upgraded + visual PASS (`20.0.1.7.2`) | `F04_UI5_REVIEW.md`; Kanban/List/Form live check 2026-11-30 — no Style/CSS error |
| F04-UI-6 Native post button | **code ready / not DB-upgraded / not TESTED** | `F04_UI6_REVIEW.md`; `action_post` + confirm; no payment |
| S-UX-01 Register payment from invoice | **implemented** (DEV) | Buttons + Daftar payment.register form — 20.0.2.5.0 |
| S-UX-02 Analytic on lines | **implemented** (DEV) | `analytic_distribution` column — 20.0.2.6.0 |
| S-UX-03/04 Filters + payment state | **implemented** (DEV) | Search filters + badges — 20.0.2.7.0 |
| S-UX-05 Daftar invoice PDF | **implemented** (DEV) | QWeb PDF + طباعة PDF — 20.0.2.8.0 |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-12-05 | IM status click-only 20.0.6.4.5 | User-menu Online/Away/DND no longer opens on accidental hover | `static/src/mail/im_status_click_only.js` |
| 2026-12-05 | Homepage copy 20.0.6.4.0 | Removed junior help cards; ledger-style queue labels | `daftar_workspace.xml`, `daftar_workspace.py` |
| 2026-12-05 | UI theme 20.0.6.2.0 | Owner edits shell/navbar/brand colors | `daftar_ui_theme.py`, `daftar_ui_theme_views.xml`, `daftar_theme.js` |
| 2026-12-05 | Persistent shell 20.0.6.1.0 | Sidebar survives native navigation | `static/src/shell/*`, WebClient inherit, evidence `persist_0*.png` |
| 2026-12-05 | OWL App Shell 20.0.5.2.0 | Real product shell vs form dashboard | `static/src/workspace/*`, `daftar_workspace.py`, `daftar_workspace_action.xml`, evidence PNGs |
| 2026-12-05 | UX foundation 20.0.4.1.0 on `odoo_20` | Arabic task IA, DS, role home, AR/AP menu split | `daftar_accounting_ui/*`, `daftar_security_access/security/daftar_ui_visibility_groups.xml`, ux-redesign evidence |
| 2026-12-05 | UX Redesign Phase 1 specification | Design package before build | `specs/03-accounting/ux-redesign/*` |
| 2026-12-01 | S-UX-05 Daftar Arabic invoice PDF v20.0.2.8.0 on `odoo_20` | Plan phase 1.4; print from form | `report/daftar_invoice_report.xml`, invoice/bill/credit views, manifest |
| 2026-12-01 | Bank transactions UI + match wizard v20.0.2.2.0 on `odoo_20` | Community path for OR/OP → bank without Enterprise widget | `views/daftar_bank_views.xml`, `wizard/*`, `models/*`, `security/ir.access.csv`, menus |
| 2026-12-01 | Payment screens v20.0.2.1.0 | Simplified customer/vendor payment forms | `views/daftar_payment_views.xml` |
| 2026-12-01 | App shell v20.0.2.0.0 | Full accountant menus | menus + ops actions |
| 2026-11-29 | Scaffold module + Daftar menu + simplified draft form/list | First Build+Learn UI on Community `account.move` | `daftar_accounting_ui/*` |
| 2026-11-29 | Installed on `odoo_20` after backup `20261129_122543` | Owner-approved install; no sample invoice | `F04_UI1_INSTALL.md` |
| 2026-11-29 | Owner open-UI PASS (New form fields visible) | Manual smoke on `:8069` | progress/control docs only |
| 2026-11-29 | Owner draft create/save PASS (Test Company, 500 USD, tax 0, draft) | Manual test; UX still close to native Odoo — simplify gradually | progress/control docs only |
| 2026-11-29 | F04-UI-2 compact form + SCSS (v20.0.1.1.0) — review only | Reduce empty space; clearer draft save; no OWL | `account_move_views.xml`, `daftar_invoice_form.scss`, manifest |
| 2026-11-29 | Upgraded module on `odoo_20` after backup `20261129_151259` | Owner-approved `-u`; data counts unchanged | `F04_UI2_UPGRADE.md` |
| 2026-11-29 | Owner visual PASS for F04-UI-2; F04-UI-3 backlog recorded | Banner/layout/lines/totals OK; 500 USD draft kept | progress/control docs only |
| 2026-11-29 | F04-UI-3 code v20.0.1.2.0 (review only) | Save-as-draft button; denser lines; shorter banner; RTL CSS | views + scss + manifest |
| 2026-11-29 | Apps category `Daftar` (v20.0.1.3.0, review only) | Filter daftar_* in Apps search panel; keep `application=True` | `__manifest__.py`, `APPS_CATEGORY_REVIEW.md` |
| 2026-11-29 | F04-UI-4/4b/4c code v20.0.1.6.0 (review only) | Modern full-width card UI + modern Kanban/List polish + denser responsive Kanban grid for `action-589`, without business logic changes | `views/account_move_views.xml`, `static/src/scss/daftar_invoice_form.scss`, `__manifest__.py`, `F04_UI4_REVIEW.md` |
| 2026-11-29 | F04-UI-5 code v20.0.1.7.0 (review only) | Customer invoice list/kanban usability polish: stronger RTL ordering, responsive card utilization, clearer key fields, improved control panel search/actions, disable Kanban quick-create and keep New | `views/account_move_views.xml`, `static/src/scss/daftar_invoice_form.scss`, `__manifest__.py`, `F04_UI5_REVIEW.md` |
| 2026-11-29 | F04-UI-5 hotfix v20.0.1.7.1 + upgrade on `odoo_20` | Fixed UI composition regression by switching to safe `quick_create=\"false\"` and removing dynamic partner title expression in card; upgrade log clean; existing invoices/data unchanged | `views/account_move_views.xml`, `__manifest__.py`, `F04_UI5_REVIEW.md`, backup+upgrade logs |
| 2026-11-30 | F04-UI-5 SCSS fix v20.0.1.7.2 + upgrade on `odoo_20` | Escaped CSS `min(100%, 28rem)` for libsass; rebuilt `web.assets_web` LTR/RTL without css_error; invoices/payments/accounts unchanged | `static/src/scss/daftar_invoice_form.scss`, `__manifest__.py`, `F04_UI5_REVIEW.md`, backup `20261130_112456` |
| 2026-11-30 | F04-UI-5 visual verify PASS | Live `:8069` Kanban + List + Form `/1` — no «خطأ في الشكل»; no UI-6 | control/progress/review docs only |
| 2026-11-30 | F04-UI-6 code v20.0.1.8.0 (review only) | Native `action_post` button for saved drafts + ConfirmationDialog + unit tests; no DB upgrade; no payment | `views/account_move_views.xml`, `__manifest__.py`, `tests/*`, `F04_UI6_REVIEW.md` |
