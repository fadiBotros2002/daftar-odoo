# Changelog

Project-level chronological log of meaningful custom ERP changes (code and specs).

Format: newest first.

---

## 2026-12-05

### DEV — DEMO UI seed + CV screenshots

- **What**: Backup `20261205_150342`; seed script `scripts/seed_demo_ui_data.py` (partners/invoices/bills/payment/expense/advance/JE prefixed DEMO); screenshots under `custom_addons/backups/demo_ui_screenshots/` + `CV_ANNOUNCEMENT.md`. Fixed em-dash parse bug in `scripts/backup-odoo.ps1`.
- **Why**: Owner asked for fake UI data + screenshots for CV portfolio.
- **Note**: DEV only — not production data.

### F10 — report wizard breadcrumb NewId

- **What**: `daftar.financial.report.wizard` had no `_rec_name` / display_name override → control panel showed `model,NewId_0x…`. Now `_compute_display_name` uses Arabic `report_type` label (ميزان مراجعة / …). Module **20.0.1.3.0**.
- **Why**: Sidebar reports under الإدارة المالية opened with a technical title.
- **Affected files**: `daftar_account_reports/models/daftar_report_wizard.py`

### F04 UX — IM status opens on click only

- **What**: Patched nested `Dropdown` so `o-mail-ImStatusDropdown` (user menu Online / Away / Do Not Disturb / Offline) no longer opens on `mouseenter`; click still opens. Module **20.0.6.4.5**.
- **Why**: Accidental hover opened presence submenu while using the avatar menu.
- **Affected files**: `daftar_accounting_ui/static/src/mail/im_status_click_only.js`, `__manifest__.py`

### F10 — report wizard ACL for Odoo 20 manager/invoice groups

- **What**: `daftar.financial.report.wizard` / `.line` had ACL only on `account.group_account_readonly`. On Odoo 20, Accounting Manager no longer implies Readonly → admin got AccessError (HTTP 500) from sidebar reports. Extended `ir.access.csv` to invoice/user/manager/readonly. Module **20.0.1.2.0**.

### Product rebrand — ASAS → الدفتر / `daftar_`

- **What**: Full technical + UI rename of custom modules (`asas_*` → `daftar_*`, models `daftar.*`, app **الدفتر**). Backup `20261205_132800` then **fresh** `odoo_20` (two-pass install). Author/category **Daftar**. Archived PostgreSQL lab DB name remains `odoo_asas_learn` (physical). Forbidden CoA module: historical `asas_account_base` / do not create `daftar_account_base`.
- **Why**: Product sellable for multiple companies — brand is الدفتر, not a single company name.
- **Note**: Fresh DB resets CoA/journals/pilot data; F01 liquidity (BNKS/CSHS/CSH1) must be re-applied when needed.

### F04 UX — homepage copy: operational accounting tone

- Removed onboarding help cards («أين أنا؟ / ماذا أفعل؟»). Section retitled **مستندات معلّقة**; AR/AP labels use ذمم / فواتير مبيعات·مشتريات; page **لوحة التشغيل**. Module **20.0.6.4.0**.

### F01/F04 — USD Cash journal `CSH1` + clear USD/SYP names

- **What**: After backup `20261205_125329`, audited cash/bank journals on `odoo_20`. USD Cash was missing (only `CSHS` SYP). Created Preserve+Add GL **101500** + cash journal **CSH1** (company USD); renamed `BNK1`/`101401` to Bank — USD Operating / بنك — دولار تشغيلي. No second USD bank; SYP `BNKS`/`CSHS` unchanged. Verified AR/AP wizard lists four journals, USD default **BNK1**, partial/full CSH1 payments, OR/OP + statement match onto **101500**.
- **Why**: Vendor payment wizard showed generic Bank + SYP cash/bank only — no clear USD cash path (ADR-008).
- **Affected files**: live `odoo_20`; `03-accounting/F01_ADD_101500.md`; control/progress docs

### F04 — Owner-editable Daftar UI theme colors

- New model `daftar.ui.theme` (per company): brand title/subtitle + navbar/sidebar/page colors.
- Menu: الدفتر → الإدارة/المظهر → ألوان الواجهة (also sidebar for managers).
- Shell applies CSS variables from `get_theme_payload()`; backup `20261205_120631`. Module **20.0.6.2.0**.

### F04 — Persistent App Shell (WebClient outlet)

- Shell no longer dies on `doAction`: sidebar/chrome live on patched `WebClient` when app = الدفتر; native controllers render in `.o_daftar_outlet`.
- Module `daftar_accounting_ui` **20.0.6.1.0**. Evidence journey PNGs `persist_0*.png`. Backup `20261205_115846`.

### F04 — OWL App Shell + homepage (`daftar_workspace`)

- Owner rejected incremental form/CSS dashboard. Implemented dedicated OWL client action with RTL sidebar, page header, role-aware queues/CTAs; native Daftar actions for ops.
- Module `daftar_accounting_ui` **20.0.5.2.0**. Visual evidence: `ux-redesign/evidence/shell_home_{1920x1080,1440x900,1366x768}.png`.
- ACLs/accounting unchanged. Shell hides duplicate Odoo menu sections while active.

### F04 — UX Phases 1–3 foundation implemented on `odoo_20`

- After backup `20261205_111135`: Design System SCSS; task-oriented Arabic menus; UI visibility groups (AR/AP split without ACL expansion); role-aware الرئيسية; list-first invoices/bills; hide standalone reports app; restrict native Invoicing to accountants; Arabic admin under Daftar.
- Modules: `daftar_accounting_ui` 20.0.4.1.0, `daftar_security_access` 20.0.1.3.0, related menu bumps.
- Tests: 19/19 PASS (`daftar_security_access` + `daftar_accounting_ui`).
- Evidence: `specs/03-accounting/ux-redesign/09_IMPLEMENTATION_EVIDENCE_2026-12-05.md`.

### F04 — UX Redesign Phase 1 design package

- Added `specs/03-accounting/ux-redesign/` (audit, IA, role navigation, design system, wireframes, screen mapping, roadmap, acceptance criteria).
- Owner later authorized autonomous implementation (same day).

## 2026-12-02

### MVP extension — office expenses, simple payroll, employee advances

- **What**: Owner expanded MVP with three installable modules on `odoo_20`: `daftar_office_expenses`, `daftar_payroll_accounting`, `daftar_employee_advances` (+ `hr`). Seeded working CoA **614000** / **111500**. Menus under الدفتر. Automated tests **16/16 PASS**. Documented UAT pack; **not** production GO; no invented tax/insurance rates.
- **Why**: Staff-needed operational flows before employee rollout.
- **Affected files**: `daftar_office_expenses/**`, `daftar_payroll_accounting/**`, `daftar_employee_advances/**`, `MVP_V1_EXT_EXPENSES_PAYROLL_ADVANCES.md`, `PROJECT_CONTROL.md`, feature index/progress, module registry/specs
- **Compatibility**: native `account.move` / `account.payment` only; Feature IDs stable; full F05/F08 remain open for legal/GO
- **Backup**: `custom_addons/backups/dev/20261202_110148/`

### Scope lock — MVP V1 (employee-testable pack)

- **What**: Owner redefined execution to MVP V1 (dashboard, partners, invoices/PDF, treasury/cash, CoA/JE, TB/PnL/BS/partner ledger, role packs). Deferred F05–F09/F11–F12. Added `MVP_V1_SCOPE.md`; rewrote `PROJECT_CONTROL.md`.
- **Why**: Ship a simple Arabic Community pack for staff testing — not full ERP / not production GO.
- **Affected files**: `PROJECT_CONTROL.md`, `03-accounting/MVP_V1_SCOPE.md`, plan/progress/registry
- **Compatibility**: Feature IDs F00–F12 unchanged; statuses DEFERRED for out-of-V1

### F10 / reports — scaffold `daftar_account_reports` 20.0.1.0.0

- **What**: New Community module: wizard reports Trial Balance, P&L, Balance Sheet, Partner Ledger + PDF; reads posted `account.move.line` only.
- **Why**: V1 item 6 — no Enterprise `account_reports`.
- **Affected files**: `custom_addons/daftar_account_reports/**`
- **Compatibility**: no GL writes

### F04-UI — MVP V1 shell 20.0.3.0.0

- **What**: Daftar partner/contact forms; cash inbound/outbound/transactions menus; reports submenu under الدفتر; dashboard report shortcuts; depends on `daftar_account_reports`.
- **Why**: Close V1 UI gaps in one pack.
- **Affected files**: `daftar_partner_views.xml`, `daftar_v1_menus.xml`, dashboard, manifest
- **Compatibility**: native models only

### F02 — Arabic V1 role pack labels 20.0.1.2.0

- **What**: Renamed role packs to Arabic (موظف عملاء/موردين، محاسب، مدير مالي، …). Imply graph unchanged.
- **Why**: V1 item 7 — staff-facing labels.
- **Affected files**: `daftar_security_access/security/daftar_security_groups.xml`, manifest
- **Compatibility**: same group XML IDs

## 2026-12-01

### F04-UI — S-UX-05 Daftar invoice PDF 20.0.2.8.0

- **What**: Community QWeb PDF «فاتورة الدفتر» for invoice/bill/credit/refund + header print buttons; binding on `account.move`. Upgraded after backup `20261201_163429`.
- **Why**: Plan phase 1.4 — UI only, no GL pilot.
- **Affected files**: `report/daftar_invoice_report.xml`, invoice/bill/credit views, manifest; plan/control
- **Compatibility**: Odoo 20 `ir.actions.report` (no `report_file` field)

### F04-UI — S-UX-03/04 filters + payment state 20.0.2.7.0

- **What**: Arabic search filters (draft/posted/unpaid/paid/unmatched) + payment_state/residual on invoice lists/forms + is_matched on payment lists. Upgraded after backup `20261201_163309`.
- **Why**: Plan phase 1.3 — UI only.
- **Affected files**: `daftar_search_views.xml`, invoice/bill/payment views, manifest; plan/control
- **Compatibility**: native fields only

### F04-UI — S-UX-02 analytic on invoice lines 20.0.2.6.0

- **What**: Added `analytic_distribution` column (قسم / مشروع) on Daftar customer invoice, vendor bill, credit note, refund, and JE line lists. Upgraded after backup `20261201_163046`.
- **Why**: Plan phase 1.2 — UI only, no GL pilot.
- **Affected files**: `account_move_views.xml`, `vendor_bill_views.xml`, `daftar_credit_je_views.xml`, manifest; plan/control
- **Compatibility**: requires `analytic.group_analytic_accounting`; native widget

### F04-UI — S-UX-01 register payment from invoice 20.0.2.5.0

- **What**: Buttons «تسجيل المقبوض» / «تسجيل الدفعة» on Daftar invoice/bill forms; opens native `account.payment.register` with Daftar Arabic form. Upgraded on `odoo_20` after backup `20261201_161627`.
- **Why**: Plan phase 1.1 — program UIs first, no GL pilot this step.
- **Affected files**: `models/account_move.py`, `views/daftar_payment_register_views.xml`, invoice/bill views, manifest; plan/control docs
- **Compatibility**: wraps native `action_register_payment`

### F04 — Step6 vendor bill + payment PASS (OP 101404)

- **What**: On `odoo_20` after backup `20261201_160928`, created vendor **Daftar Pilot Vendor**, posted **BILL/2026/12/0001** (50 USD), registered outbound **PBNK1/2026/00002**. Bill paid; OP **101404** −50; bank **101401** still 100.
- **Why**: Complete AP half of F04 pilot after AR cycle.
- **Affected files**: `F04_STEP6_VENDOR_BILL_PAYMENT.md`; `scripts/f04_step6_vendor_bill_payment.py`; control/progress
- **Compatibility**: Community payment + payable reconcile; bank match still next

### F04 — Step5 bank match pilot PASS (101403 → 101401)

- **What**: On `odoo_20` after backup `20261201_154959`, created BNK1 statement line +100 and matched via `daftar.bank.match.wizard` to `PBNK1/2026/00001`. Balances: 101403 100→0, 101401 0→100.
- **Why**: Close invoice→payment→bank cycle evidence for F04 core on DEV.
- **Affected files**: `F04_STEP5_BANK_MATCH.md`; `daftar_accounting_ui/scripts/f04_step5_bank_match.py`; control/progress
- **Compatibility**: Community reconcile path; no Enterprise widget

### F04-UI — Accountant dashboard + app icon 20.0.2.4.0

- **What**: Home dashboard with draft/open/unmatched counts and shortcuts; app icon on الدفتر menu; upgraded on `odoo_20` after backup `20261201_144624`.
- **Why**: Owner asked to continue finishing accounting UI polish.
- **Affected files**: `daftar_accounting_dashboard.py`, `daftar_dashboard_views.xml`, menus, `ir.access.csv`, `static/description/icon.png`, manifest
- **Compatibility**: Transient dashboard only; native actions underneath

### F04-UI — Credit notes + JE form 20.0.2.3.0

- **What**: Daftar customer credit notes, vendor refunds, and simplified journal-entry list/form; upgraded on `odoo_20` after backup `20261201_143540`. Core accountant UI menu coverage complete.
- **Why**: Owner asked to finish accounting interfaces.
- **Affected files**: `daftar_accounting_ui/views/daftar_credit_je_views.xml`, menus, `__manifest__.py`; control/progress
- **Compatibility**: native `account.move` types `out_refund` / `in_refund` / `entry`

### F04-UI — Bank transactions + match wizard 20.0.2.2.0

- **What**: Daftar list/form for `account.bank.statement.line`, statement grouping form, and Community match wizard (`daftar.bank.match.wizard`) to clear outstanding payments onto bank; upgraded on `odoo_20` after backup `20261201_142724`. Access via Odoo 20 `ir.access.csv`.
- **Why**: Owner asked to continue accountant UI; Enterprise bank widget unavailable in Community.
- **Affected files**: `daftar_accounting_ui/models/*`, `wizard/*`, `views/daftar_bank_views.xml`, menus, `security/ir.access.csv`, `__manifest__.py`; control/progress; `F04_UI_BANK_RECON.md`
- **Compatibility**: native reconcile APIs; does not restore `daftar_account_base` / no Enterprise

### F04-UI — Daftar payment screens 20.0.2.1.0

- **What**: Added simplified Arabic list/form for customer receipts and vendor payments under الدفتر; upgraded on `odoo_20` after backup `20261201_140417`.
- **Why**: Owner asked to continue programming accountant UIs (payments after app shell).
- **Affected files**: `daftar_accounting_ui/views/daftar_payment_views.xml`, `__manifest__.py`; control/progress
- **Compatibility**: native `account.payment.action_post`; bank recon UI still next

### F04-UI — Daftar Accounting app shell 20.0.2.0.0

- **What**: Owner requested full accountant UIs (not manual GL testing). Expanded `daftar_accounting_ui` to Arabic app **الدفتر**: customer invoices, vendor bills (+ post), receipts/payments, bank statements, journal entries, CoA, journals, partners. Upgraded on `odoo_20` after backup `20261201_140154`.
- **Why**: Deliver programmer-built Daftar front-end for accountant handover; keep native engines.
- **Affected files**: `daftar_accounting_ui/views/*`, `__manifest__.py`, `F04_UI_APP_SHELL.md`; PROJECT_CONTROL; FEATURE_PROGRESS
- **Compatibility**: no Enterprise; no daftar_account_base; payment/bank forms still largely native pending next polish

### F04-4 — customer receipt PBNK1/2026/00001 (OR 101403)

- **What**: After backup `20261201_135617`, paid **INV/2026/00001** via BNK1 Manual → **PBNK1/2026/00001**. Invoice paid; outstanding **101403** +100; bank **101401** unchanged.
- **Why**: Core AR receipt pilot; outstanding fallback confirmed on `odoo_20`.
- **Affected files**: live `odoo_20`; `F04_STEP4_CUSTOMER_PAYMENT.md`; control/progress
- **Compatibility**: no bank statement/recon this step

### F04-3 — post INV/2026/00001 on odoo_20

- **What**: After backup `20261201_135323`, posted draft F04-2 invoice → **INV/2026/00001** (100 USD, not_paid). Analytic line created for F03 project + DEPT-ARCH.
- **Why**: Owner approved posting (`اي`) to advance core AR pilot.
- **Affected files**: live `odoo_20`; `F04_STEP3_POST_INVOICE.md`; control/progress
- **Compatibility**: no payment/recon this step

### F04-2 — DEV draft customer invoice 100 USD + analytic

- **What**: After backup `20261201_120238`, created DEV partner/product and draft `out_invoice` ref **F04-2-DEV** (100 USD, no tax, analytic from F03 sample project + DEPT-ARCH). Not posted.
- **Why**: First core AR pilot document on `odoo_20` after F04-1 baseline.
- **Affected files**: live `odoo_20`; `F04_STEP2_DRAFT_INVOICE.md`; control/progress
- **Compatibility**: 0 posted moves still; UI track untouched

## 2026-11-30

### F04-1 — unlock core AR/AP path + liquidity baseline

- **What**: Owner `نفذ` after status ask. Backup `20261130_164043`. Marked F04 **IN_PROGRESS** for **native** invoice/payment/bank path only. Baseline verified (BNK1/BNKS/CSHS, OR/OP 101403/101404, 0 posted). **F04-UI remains paused**.
- **Why**: F01–F03 DEV predecessors done; resume core P4 without restarting UI track.
- **Affected files**: `F04_STEP1_BASELINE.md`; PROJECT_CONTROL; FEATURE_*; CHANGELOG
- **Compatibility**: no invoice/payment created this step

### F03 DEV close — sample project + distribution verified

- **What**: After backup `20261130_163843`, created project **F03 DEV Sample — Architecture Pilot** with Project Plan analytic (`_create_analytic_account`) and Departments **DEPT-ARCH**; verified `_get_analytic_distribution()` → `{'5,1': 100}`. Marked F03 **IMPLEMENTED** (DEV). D9 remains open (pilot = manual native helper).
- **Why**: Complete P3 DEV gate after F03-1/2.
- **Affected files**: live `odoo_20` project/analytic; `F03_STEP3_SAMPLE_PROJECT.md`; `F03_CLOSE_DEV.md`; control/progress/FEATURE_INDEX
- **Compatibility**: no invoice posting this step; F04 still paused as priority until owner asks

### F03-2 — Departments plan seed via `daftar_analytic_accounting`

- **What**: After backup `20261130_163257`, installed thin `daftar_analytic_accounting` **20.0.1.0.0**: root plan **Departments** (`optional`) + starter accounts DEPT-ARCH/CONST/IT/ADMIN. Verified dynamic column `x_plan2_id` on `project.project` / analytic lines.
- **Why**: F03 next step after project install; D4 remains optional for pilot.
- **Affected files**: `daftar_analytic_accounting/**`; `F03_STEP2_DEPARTMENTS_SEED.md`; module registry/spec; control/progress
- **Compatibility**: no sample project yet; D9 still open

### F03-1 — install native Project on `odoo_20` (D8)

- **What**: After backup `20261130_160709`, installed `project` + `project_account` (also pulled rating/portal_rating/project_sms/project_todo). Recorded **D8 = Yes (DEV)**. Project Plan intact; no Departments plan yet; 0 projects.
- **Why**: Owner go-ahead to start F03; unblock KI-012 project slice.
- **Affected files**: live `odoo_20` modules; `F03_STEP1_PROJECT_INSTALL.md`; control/progress/FEATURE_INDEX; decision register D8/KI-012
- **Compatibility**: stock/purchase/HR still uninstalled; Departments seed = next step

### F02 DEV close — thin `daftar_security_access` installed on `odoo_20`

- **What**: After backup `20261130_155442`, implemented and installed `daftar_security_access` **20.0.1.1.0**: 7 Daftar role packs composing native account groups (KI-005 dual grant; ADR-007 native manager imply unchanged; no pack implies `base.group_system`), grant wizard, Controller lock-date wizard, approval matrix skeleton with 4 interim SOP rows (`threshold_set=False`), pilot SoD SOP. Unit tests **13/13 PASS**. Marked F02 **IMPLEMENTED** (DEV).
- **Why**: Owner `نفذ F02 كامل`; SEC-MOD-1 working lean = build thin; do not invent SEC-THRESH-1 amounts.
- **Affected files**: `custom_addons/daftar_security_access/**`; `F02_DEV_PACKAGE.md`; `modules/daftar_security_access.md`; MODULE_REGISTRY; DATA_MODELS; BUSINESS_WORKFLOWS WF-SEC-*; FEATURE_*; PROJECT_CONTROL; KNOWN_ISSUES KI-005; decision register notes
- **Compatibility**: Community-only; SEC-THRESH-1 / SEC-AUDIT-1 / KI-022 remain open for GO; full T-SEC multi-app deferred

### F01 DEV close — FX watermark + tax labels + unlock F02

- **What**: After backup `20261130_154605`, set SYP technical rate **10000** (1 USD = 10000 SYP DEV watermark; conversion verified), confirmed company FX/liquidity defaults, tagged template taxes `[DEV-WATERMARK — NOT Syrian statutory]` without changing amounts. Marked F01 **IMPLEMENTED** (DEV); F02 **READY**.
- **Why**: Owner requested finish F01 A→Z for development scope without inventing Syrian legal tax rates.
- **Affected files**: live `odoo_20` rates/taxes; `F01_CLOSE_DEV.md`; control/progress/FEATURE_INDEX
- **Compatibility**: GATE-TAX-LEGAL-1 still open for GO; not production statutory approval

### F01-4 — add `101510` Cash SYP + journal `CSHS`

- **What**: After backup `20261130_154220`, created GL **101510** and cash journal **CSHS** (SYP). Avoided native auto-journal alias clash via `chart_template_load` + manual journal.
- **Why**: Complete SYP petty-cash side of F01 liquidity setup.
- **Affected files**: live `odoo_20`; `F01_ADD_101510.md`; control/progress docs
- **Compatibility**: no FX/tax; accounts now 52

### F01-3 — configure Bank SYP journal `BNKS`

- **What**: After backup `20261130_153820`, set auto journal on 101200 to code **BNKS**, currency **SYP**, Arabic name. BNK1 unchanged (USD/company → 101401).
- **Why**: Complete Bank SYP liquidity journal side of Preserve+Add first ADD.
- **Affected files**: live `odoo_20` `account.journal` id=8; `F01_JOURNAL_BNKS.md`; control/progress docs
- **Compatibility**: no FX/tax/cash journal this step

### F01-2 — owner DEV CoA accept + create `101200` Bank SYP

- **What**: Owner accepted Preserve+Add as DEV baseline (ADR-012). After backup `20261130_153418`, created `account.account` **101200** Bank — SYP Operating (`asset_cash`, id=51). Accounts 51; moves/payments unchanged.
- **Why**: First concrete Preserve+Add step toward USD books + SYP liquidity.
- **Affected files**: live `odoo_20`; `F01_ADD_101200.md`; `DECISIONS.md` ADR-012 note; control/progress docs
- **Compatibility**: no journal/FX/tax this step; GO/legal CoA still open

### F01-1 — live baseline inspect on `odoo_20` (read-only)

- **What**: Re-verified F01 starting state: USD company currency, SYP active/no rates, 50 accounts, journal set, US fiscal country + template 15% taxes; wrote A→Z checklist.
- **Why**: Resume F01 end-to-end after owner priority lock; evidence before any CoA/journal writes.
- **Affected files**: `specs/03-accounting/F01_BASELINE_odoo20.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`
- **Compatibility**: read-only; no rates invented; no CoA mutation

### Owner priority lock — F01→F02→F03 A→Z; pause F04-UI track

- **What**: Owner directed strict sequence: finish each feature end-to-end; current order **F01 then F02 then F03**; stop treating invoice UI/posting as the active track. Updated `PROJECT_CONTROL.md` / `FEATURE_PROGRESS.md` accordingly. UI-6 code remains filesystem-only and paused.
- **Why**: Avoid jumping between UI polish and core accounting setup.
- **Affected files**: `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `CHANGELOG.md`
- **Compatibility**: docs/priority only; no DB mutation

### F04-UI-6 — native post button (code review only)

- **What**: Added Daftar form button «ترحيل الفاتورة» calling native `account.move.action_post` with invoice-group rights, native confirm dialog, saved-draft visibility; unit tests; bumped filesystem module to **20.0.1.8.0**. **No** `-u` on `odoo_20`; **no** agent posting of existing drafts.
- **Why**: Enable WF-ACC-002 post step from Daftar UI without a parallel posting engine or payment scope.
- **Affected files**: `daftar_accounting_ui/views/account_move_views.xml`, `__manifest__.py`, `tests/`, `F04_UI6_REVIEW.md`, control/progress/module docs
- **Compatibility**: filesystem only until owner approves backup + upgrade; not marked TESTED

### F04-UI-5 visual verify PASS on `action-589`

- **What**: Confirmed on live `odoo_20` UI (`:8069`) that Style/CSS error is gone after `20.0.1.7.2`: Kanban Draft(2), List (`view_type=list`), Form (`/1`) all render without «خطأ في الشكل» / `o_scss_error_dialog`.
- **Why**: Close the post-fix visual gate before any UI-6 work.
- **Affected files**: `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `daftar_accounting_ui/F04_UI5_REVIEW.md` (docs only; no code/DB mutation)
- **Compatibility**: No accounting changes; push-notification toast unrelated

### F04-UI-5 SCSS fix — libsass `min()` compile error on `odoo_20`

- **What**: Fixed Style/CSS compilation failure (`خطأ في الشكل`) by escaping CSS `min(100%, 28rem)` as `#{"min(100%, 28rem)"}` in `daftar_invoice_form.scss`; bumped module to **20.0.1.7.2**; upgraded on `odoo_20` after backup `20261130_112456`; regenerated `web.assets_web` LTR/RTL without `css_error`.
- **Why**: libsass 0.22.0 treats bare `min()` as Sass and rejects mixed `%` + `rem` units; this was introduced in UI-5 search-bar styling and survived the Kanban XML hotfix.
- **Affected files**: `daftar_accounting_ui/static/src/scss/daftar_invoice_form.scss`, `daftar_accounting_ui/__manifest__.py`, `daftar_accounting_ui/F04_UI5_REVIEW.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `modules/daftar_accounting_ui.md`
- **Compatibility**: DB-upgraded on `odoo_20`; no XML/view/accounting changes; invoices 500/30 USD and payment/account counts unchanged

## 2026-11-29

### F04-UI-5 hotfix — fix UI composition regression on `odoo_20`

- **What**: After owner-reported visual composition failure, applied a minimal safe hotfix and upgraded `daftar_accounting_ui` to **20.0.1.7.1** on `odoo_20`: changed Kanban `quick_create` to boolean (`false`) and removed dynamic partner title expression from card template. Upgrade completed after fresh paired backup `20261129_163759`.
- **Why**: Stabilize customer invoice list/Kanban rendering and remove risky template expression path.
- **Affected files**: `daftar_accounting_ui/views/account_move_views.xml`, `daftar_accounting_ui/__manifest__.py`, `daftar_accounting_ui/F04_UI5_REVIEW.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `modules/daftar_accounting_ui.md`
- **Compatibility**: DB-upgraded on `odoo_20`; no `ERROR`/`Traceback` in upgrade log; existing invoices (500/30 USD), payment count, and account count unchanged

### F04-UI-5 — customer invoice list/kanban usability polish (code only)

- **What**: Implemented UI-only improvements for customer invoices (`action-589`) and bumped module to **20.0.1.7.0**: stronger RTL kanban ordering, responsive card fill behavior, clearer customer name/amount/date/state presentation, control-panel search/actions styling, and disabled confusing Kanban quick-create via `quick_create="0"` while keeping New (`create="1"`). No OWL/JS and no accounting logic changes.
- **Why**: Owner requested practical readability and navigation improvements without touching Odoo core or invoice engine.
- **Affected files**: `daftar_accounting_ui/views/account_move_views.xml`, `daftar_accounting_ui/static/src/scss/daftar_invoice_form.scss`, `daftar_accounting_ui/__manifest__.py`, `daftar_accounting_ui/F04_UI5_REVIEW.md`, control/progress/module docs
- **Compatibility**: filesystem only until owner approves backup + `-u daftar_accounting_ui` on `odoo_20`; no invoice/payment mutations

### F04-UI-4 — Modern Full-Width Daftar Invoice UI (code only)

- **What**: Implemented modern full-width RTL invoice draft layout on native `account.move` (module **20.0.1.4.0**): clear page title, customer card, invoice-details card, lines card, financial-summary card, larger **حفظ كمسودة** button, stronger input visibility, responsive behavior. XML + SCSS only; no OWL; no DB upgrade.
- **Why**: Owner approved UI direction to replace centered paper-like form with modern full-screen card UX.
- **Affected files**: `daftar_accounting_ui/views/account_move_views.xml`, `daftar_accounting_ui/static/src/scss/daftar_invoice_form.scss`, `daftar_accounting_ui/__manifest__.py`, `daftar_accounting_ui/F04_UI4_REVIEW.md`, control/progress/module docs
- **Compatibility**: filesystem only until owner approves `-u daftar_accounting_ui`; no accounting data mutations

### F04-UI-4b — `action-589` visual upgrade (code only)

- **What**: Added modern customer-invoice **Kanban** view for action `589` and made it first in `view_mode` (`kanban,list,form`), with additional list styling polish; module bumped to **20.0.1.5.0**. No accounting logic changes.
- **Why**: Owner requested better look for `http://localhost:8069/odoo/action-589`.
- **Affected files**: `daftar_accounting_ui/views/account_move_views.xml`, `daftar_accounting_ui/static/src/scss/daftar_invoice_form.scss`, `daftar_accounting_ui/__manifest__.py`, `daftar_accounting_ui/F04_UI4_REVIEW.md`, control/progress/module docs
- **Compatibility**: filesystem only until owner approves `-u daftar_accounting_ui`; no invoice/payment mutations

### F04-UI-4c — `action-589` denser Kanban layout (code only)

- **What**: Improved Kanban density to reduce empty page space: responsive grid columns via `auto-fill minmax`, full-width record cards, and mobile breakpoints. Module bumped to **20.0.1.6.0**.
- **Why**: Owner asked for better visual fill after previewing `action-589`.
- **Affected files**: `daftar_accounting_ui/static/src/scss/daftar_invoice_form.scss`, `daftar_accounting_ui/__manifest__.py`, `daftar_accounting_ui/F04_UI4_REVIEW.md`, control/progress/module docs
- **Compatibility**: filesystem only until owner approves `-u daftar_accounting_ui`; no accounting logic/data changes

### Apps category — `Daftar` upgraded on `odoo_20`

- **What**: Fresh paired backup `20261129_153558` PASS; `-u daftar_accounting_ui` only (exit 0); created/linked `ir.module.category` **Daftar** (id=87); module `category_id=87`, version **20.0.1.3.0**; invoice/payment/account counts unchanged. Evidence `F04_APPS_CATEGORY_UPGRADE.md`.
- **Why**: Owner approved completing Apps category organization on DEV DB.
- **Affected files**: DB module metadata only (no invoice edits); control/progress/`CHANGELOG`; `05-infrastructure/F04_APPS_CATEGORY_UPGRADE.md`
- **Compatibility**: reusable category string for future `daftar_*`; UI-3 views also loaded with this upgrade

### Apps category — `Daftar` (code only)

- **What**: Set `daftar_accounting_ui` manifest `category` to **`Daftar`** (v20.0.1.3.0) so Apps search panel can filter Daftar modules; kept `application=True` after evaluation (root Daftar Accounting menu). Documented reuse for future `daftar_*`. **No `-u` / no DB mutate.**
- **Why**: Owner asked for a clear Apps category for custom Daftar modules.
- **Affected files**: `daftar_accounting_ui/__manifest__.py`, `APPS_CATEGORY_REVIEW.md`, control/progress docs
- **Compatibility**: filesystem only until upgrade

### F04-UI-3 — UX polish code ready (not DB-upgraded)

- **What**: Bumped module to **20.0.1.2.0**: header button **حفظ كمسودة** via native `special=save`, shorter draft banner, denser empty lines table (CSS), clearer New field placeholders/emphasis, RTL/`text-align:start`. No OWL/JS. **Did not** run `-u` on `odoo_20`. Review: `F04_UI3_REVIEW.md`.
- **Why**: Owner said «يلا» to start F04-UI-3 backlog after UI-2 visual PASS.
- **Affected files**: `account_move_views.xml`, `daftar_invoice_form.scss`, `__manifest__.py`, `F04_UI3_REVIEW.md`, control/progress docs
- **Compatibility**: filesystem only until owner approves upgrade

### F04-UI-2 — owner visual PASS + F04-UI-3 backlog (docs only)

- **What**: Recorded owner confirmation that compact UI is visible (draft banner, field layout, lines, totals; 500 USD draft still present). Captured F04-UI-3 UX backlog; **no code**, **no module upgrade**, **no DB changes**, did not start UI-3.
- **Why**: Owner completed visual check after upgrade.
- **Affected files**: `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `FEATURE_INDEX.md`, `modules/daftar_accounting_ui.md`, `F04_UI2_UPGRADE.md`, `CHANGELOG.md`
- **Compatibility**: documentation only

### F04-UI-2 — upgraded `daftar_accounting_ui` to 20.0.1.1.0 on `odoo_20`

- **What**: Fresh paired backup `20261129_151259` PASS; `-u daftar_accounting_ui` only; version **20.0.1.1.0**; existing draft invoice (500 USD) and 50 accounts unchanged; upgrade log no ERROR; SCSS still declared on `web.assets_backend`. Evidence `F04_UI2_UPGRADE.md`. **Did not** start F04-UI-3; no agent invoices.
- **Why**: Owner approved applying compact UX to DEV DB.
- **Affected files**: `F04_UI2_UPGRADE.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, module/registry/index docs; DB module metadata/views/assets declaration
- **Compatibility**: `odoo_20` only

### F04-UI-2 — compact draft invoice UX code (not DB-upgraded)

- **What**: Bumped `daftar_accounting_ui` to **20.0.1.1.0**: denser Arabic form (draft-save banner, customer/date/currency row, lines without notebook, clearer totals) + backend SCSS. No OWL/JS. **Did not** run `-u` / mutate `odoo_20`. Review: `F04_UI2_REVIEW.md`.
- **Why**: Owner asked to simplify UX after successful draft save; keep native `account.move`.
- **Affected files**: `daftar_accounting_ui/views/account_move_views.xml`, `static/src/scss/daftar_invoice_form.scss`, `__manifest__.py`, `F04_UI2_REVIEW.md`, control/progress docs
- **Compatibility**: filesystem only until owner approves upgrade

### F04-UI-1 — owner draft create/save PASS (docs only)

- **What**: Recorded owner manual test on `odoo_20`: draft customer invoice saved via Daftar UI (Test Company, 500 USD, tax 0, state draft). Daftar post/pay **not** tested. UX note: still too close to native Odoo look — gradual simplification planned. No code/DB agent changes.
- **Why**: Owner completed create/save smoke after open-UI PASS.
- **Affected files**: `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `FEATURE_INDEX.md`, `modules/daftar_accounting_ui.md`, `F04_UI1_INSTALL.md`, `CHANGELOG.md`
- **Compatibility**: documentation status only

### F04-UI-1 — owner open-UI PASS (docs only)

- **What**: Recorded owner manual smoke: Daftar Accounting → Customer Invoices → New shows simplified form fields. Create/save invoice still open. Planned gradual UX simplification after owner save test. No code/DB changes.
- **Why**: Owner reported successful UI open on `localhost:8069` / `odoo_20`.
- **Affected files**: `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `FEATURE_INDEX.md`, `modules/daftar_accounting_ui.md`, `F04_UI1_INSTALL.md`, `CHANGELOG.md`
- **Compatibility**: documentation status only

### F04-UI-1 — installed `daftar_accounting_ui` on `odoo_20`

- **What**: Paired backup `20261129_122543` (dump+filestore PASS); installed module **installed/20.0.1.0.0**; verified menus Daftar Accounting → customer invoices action (`out_invoice` domain); 0 moves/payments created; install log without ERROR. Evidence `F04_UI1_INSTALL.md`.
- **Why**: Owner approved install step for Build+Learn UI; owner will create drafts in the UI.
- **Affected files**: `F04_UI1_INSTALL.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, module/registry/index docs; DB metadata for module/menus only
- **Compatibility**: `odoo_20` only; no learn-lab; no core edits

### F04-UI-1 — scaffold `daftar_accounting_ui` (code only, not installed)

- **What**: Added Community module `daftar_accounting_ui`: root menu **Daftar Accounting**, action/list/form for draft customer invoices on native `account.move` (`out_invoice`). No Python models; no core view inherit; no auto-post/payments; no Enterprise. Install/test deferred pending owner approval + backup.
- **Why**: First Build+Learn UI layer for WF-ACC-002 without parallel invoice engine.
- **Affected files**: `custom_addons/daftar_accounting_ui/**`, `modules/daftar_accounting_ui.md`, `MODULE_REGISTRY.md`, `FEATURE_INDEX.md`, `FEATURE_PROGRESS.md`, `PROJECT_CONTROL.md`, `CHANGELOG.md`, `NAVIGATION.md`
- **Compatibility**: filesystem only — **`odoo_20` not mutated**; `odoo_daftar_learn` unused

### Policy — primary DEV DB locked to `odoo_20` (docs only)

- **What**: Official Build+Learn policy: develop on **`odoo_20`** only; keep but do not use `odoo_daftar_learn`; no auto data copy from learn lab; backup before impactful DEV writes; owner UI tests on `:8069`. Updated `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, root/`custom_addons` `AGENTS.md`, `.cursor/rules/feature-execution.mdc`.
- **Why**: Owner formal change of development database strategy.
- **Affected files**: `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `AGENTS.md`, `custom_addons/AGENTS.md`, `feature-execution.mdc`, `CHANGELOG.md`
- **Compatibility**: documentation only — **no DB create/drop/mutate**, learn DB not deleted

### F01 Build+Learn — first inbound payment 100 USD (no bank rec)

- **What**: On `odoo_daftar_learn` only: paid existing **INV/2026/00001** via BNK1 Manual inbound → **PBNK1/2026/00001**; lines Dr **101403** / Cr **121000**; `payment_state` **not_paid→paid**; Community fallback confirmed (PML NULL). No bank statement/reconciliation. **`odoo_20` untouched.**
- **Why**: Complete customer-side settlement of the learn invoice before bank matching.
- **Affected files**: `F01_LEARN_FIRST_PAYMENT.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `NAVIGATION.md`, `CHANGELOG.md`; evidence `backups/f01_learn_payment/20261129/`
- **Compatibility**: learn DB only

### F01 Build+Learn — first untaxed customer invoice 100 USD

- **What**: On `odoo_daftar_learn` only: created service **Consulting Service** (income **400000**, no taxes); draft then posted **INV/2026/00001** for **Daftar Test Customer** via journal **INV**; lines Dr 121000 / Cr 400000; balanced; `payment_state=not_paid`; no payments. **`odoo_20` still 0 moves.**
- **Why**: Owner Build+Learn first accounting cycle (invoice only, stop before payment).
- **Affected files**: `F01_LEARN_FIRST_INVOICE.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `NAVIGATION.md`, `CHANGELOG.md`; evidence `backups/f01_learn_invoice/20261129/`
- **Compatibility**: learn DB only

### F01 Build+Learn — BNK1 outstanding fallback + test customer

- **What**: On `odoo_daftar_learn` only: verified Odoo 20 Community uses chart xmlids **101403/101404** when BNK1 `payment_account_id` is NULL (`_get_invoice_in_payment_state()==paid`); left PML unchanged; created **Daftar Test Customer** with receivable **121000**. No invoices/moves/payments/taxes. `odoo_20` untouched.
- **Why**: Owner asked to validate outstanding wiring before inventing config, then add the minimum partner for a later USD cycle.
- **Affected files**: `F01_LEARN_BNK1_CUSTOMER.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `NAVIGATION.md`, `CHANGELOG.md`; evidence under `backups/f01_learn_bnk1/20261129/`
- **Compatibility**: learn DB only; reversible by archiving/deleting the test partner

### F01 Build+Learn — read-only inspect on `odoo_daftar_learn`

- **What**: Inspected company/currency/journals/50 accounts/taxes/partners on learn DB only; wrote `F01_LEARN_INSPECT.md` with Account vs Journal vs Entry explainer and minimum gaps for first USD untaxed cycle. **No creates, no moves, no tax changes, `odoo_20` untouched.**
- **Why**: Owner started F01 Build+Learn; understand current Odoo state before changing anything.
- **Affected files**: `F01_LEARN_INSPECT.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `FEATURE_INDEX.md`, `NAVIGATION.md`, `CHANGELOG.md`; raw SQL under `backups/f01_learn_inspect/20261129/`
- **Compatibility**: documentation + read-only QA

### F00 Build+Learn — scratch lab DB `odoo_daftar_learn`

- **What**: One small F00 learning step: read-only `pg_dump` of `odoo_20` → create/restore **`odoo_daftar_learn`**; verified 684 modules / 50 accounts / USD; local `odoo20_daftar_learn.conf`. Evidence `F00_BUILD_LEARN_LAB.md`. **`odoo_20` not mutated.**
- **Why**: Owner chose Build+Learn; need a safe playground separate from live DEV DB before accounting config.
- **Affected files**: `F00_BUILD_LEARN_LAB.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `NAVIGATION.md`, `CHANGELOG.md`; local (gitignored-ish) dump under `backups/f00_learn/`, `odoo20_daftar_learn.conf`
- **Compatibility**: reversible via `DROP DATABASE odoo_daftar_learn`

### F01 first step — KI-010 company currency verified (read-only)

- **What**: Started **F01** with the only safe technical step: confirmed `odoo_20` company currency is **USD** (Daftar); SYP currency active; **0** FX rate rows; still 50 accounts / 0 moves. Evidence `F01_CURRENCY_VERIFY.md`. **Did not mutate `odoo_20`.** CoA/tax remain **BLOCKED** (KI-015 / ADR-012 / GATE-TAX-LEGAL-1).
- **Why**: Owner asked to proceed on F01; currency verify unlocks the ADR-008 runtime gate without inventing rates or approving CoA.
- **Affected files**: `F01_CURRENCY_VERIFY.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `FEATURE_INDEX.md`, `DECISION_AND_BLOCKER_REGISTER.md`, `NAVIGATION.md`, `CHANGELOG.md`
- **Compatibility**: documentation + read-only QA only

## 2026-11-28

### F00 DEV completion — filestore pair + backup script (TESTED)

- **What**: Completed local F00: copied filestore (147 files) into drill backup set; verified 5/5 attachment `store_fname` samples; added `scripts/backup-odoo.ps1`/`.bat` and ran successfully to `backups/dev/…`; wrote `F00_COMPLETION.md`. Marked F00 **TESTED** for DEV (not production-approved). Open INFRA-HOST/RPO/RTO/offsite remain GO-only.
- **Why**: Owner asked to finish F00 fully for local infrastructure readiness.
- **Affected files**: `F00_COMPLETION.md`, `F00_BACKUP_DRILL.md`, `scripts/backup-odoo.*`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `FEATURE_INDEX.md`, `CHANGELOG.md`, `NAVIGATION.md`
- **Compatibility**: local DEV ops only; `odoo_20` not mutated

### F00 scratch backup/restore drill (DOC-BK-1 partial PASS)

- **What**: With owner permission for experimental DBs only: created `odoo_f00_drill` / `odoo_f00_drill_b`; `pg_dump -Fc` of `odoo_20` (read-only); restored into scratch; second dump/restore to `odoo_f00_drill_b`; verified `ir_module_module` count **684** on all three. Filestore full copy deferred. Dumps under gitignored `custom_addons/backups/`. Evidence `F00_BACKUP_DRILL.md`. **Did not mutate `odoo_20`.**
- **Why**: Execute first real backup/restore path for F00 / DOC-BK-1 without risking live DB writes.
- **Affected files**: `F00_BACKUP_DRILL.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `.gitignore` (`backups/`), `CHANGELOG.md`
- **Compatibility**: local ops drill only

### F00 owner confirmed start-odoo.bat success

- **What**: Owner reported launch via `scripts\start-odoo.bat` succeeded. Progress updated; next F00 gate = backup/restore drill pending explicit permission.
- **Why**: Close the DEV launch smoke-test for INFRA-PY-1 path.
- **Affected files**: `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `F00_DEV_LAUNCH_SOP.md`, `CHANGELOG.md`
- **Compatibility**: documentation status only

### F00 DEV launch SOP + start scripts (venv Python ≥3.12)

- **What**: Continued **F00**: added `scripts/start-odoo.ps1` and `scripts/start-odoo.bat` that refuse Python &lt;3.12 and launch `odoo-bin -c odoo20.conf` via project venv; Arabic owner SOP `specs/05-infrastructure/F00_DEV_LAUNCH_SOP.md`. No DB mutation; no secrets in Git; does not start the server automatically.
- **Why**: Make the safe launch path obvious so Odoo 20 is not started with system Python 3.10.
- **Affected files**: `scripts/start-odoo.ps1`, `scripts/start-odoo.bat`, `F00_DEV_LAUNCH_SOP.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `CHANGELOG.md`
- **Compatibility**: local DEV tooling only

### F00 first execution step — DEV env verify + conf template

- **What**: Started Feature **F00**: read-only verification of Odoo 20 mins, `addons_path` (includes `custom_addons`), HTTP bind; discovered system Python **3.10.11** vs project **venv 3.12.10**; added `custom_addons/config/odoo.conf.example` (no secrets) and `specs/05-infrastructure/F00_ENV_VERIFICATION.md`. Updated `PROJECT_CONTROL` / `FEATURE_PROGRESS` to **IN_PROGRESS**. No DB/config mutation of live `odoo_20`; no installs; no commits.
- **Why**: First safe P0 step toward infrastructure readiness without touching production data.
- **Affected files**: `config/odoo.conf.example`, `F00_ENV_VERIFICATION.md`, `PROJECT_CONTROL.md`, `FEATURE_PROGRESS.md`, `FEATURE_INDEX.md`, `CHANGELOG.md`
- **Compatibility**: docs/ops hygiene only

### Specs folder reorganization (documentation only)

- **What**: Moved flat `specs/*.md` designs into role folders: `01-overview/`, `02-decisions/`, `03-accounting/`, `04-domains/`, `05-infrastructure/`, `06-delivery/` (+ existing `modules/`). Root keeps only `README.md`, `NAVIGATION.md`, `FEATURE_INDEX.md`, `FEATURE_PROGRESS.md`. Relative links rewritten; `PROJECT_CONTROL` / `AGENTS` / cursor rules updated. No accounting policy changes; no code/DB.
- **Why**: Make the library scannable for humans and agents.
- **Affected files**: all moved specs; indexes; `PROJECT_CONTROL.md`; `.cursor/rules/odoo-specs.mdc`
- **Compatibility**: documentation-only; prefer new paths

### Feature execution system — owner board & Feature IDs (documentation only)

- **What**: Reorganized documentation navigation for human-friendly execution: Arabic owner board `PROJECT_CONTROL.md` with stable Feature IDs **F00–F12** aligned to blueprint P0–P12/P12a; technical `FEATURE_INDEX.md` (specs/deps/tests/decisions); `FEATURE_PROGRESS.md`; `NAVIGATION.md`; workspace `AGENTS.md` + `.cursor/rules/feature-execution.mdc` protocol for `نفذ Fxx` / `وين وصلنا؟` / `كمل الميزة الحالية`. No file moves (links only). No implementation; no approvals invented; `daftar_account_base` not restored.
- **Why**: Let the project owner drive progress by Feature ID without reading the full specs library each time.
- **Affected files**:
  - `custom_addons/PROJECT_CONTROL.md`, `custom_addons/AGENTS.md` (new)
  - `specs/FEATURE_INDEX.md`, `FEATURE_PROGRESS.md`, `NAVIGATION.md` (new)
  - `AGENTS.md` (workspace root), `.cursor/rules/feature-execution.mdc`
  - `IMPLEMENTATION_BLUEPRINT.md`, `specs/README.md`, `custom_addons/README.md`, `ACCOUNTING_ROADMAP.md`, `CHANGELOG.md`
- **Compatibility**: documentation-only

### Final design closure & readiness audit (documentation only)

- **What**: Cross-specification design-phase closure audit of **41** Markdown files under `custom_addons/specs/`. Consistency re-check: liquidity **101401–404/701**, USD/SYP, Community-only, no `daftar_account_base` restore, module graph, backup/filestore, double-posting safeguards. Open decisions classified A/B/C/D — **Class A = none**. Separate statuses: functional/technical design **complete**; accounting/legal **not approved**; implementation readiness **low**; production readiness **no**. Verdict **DESIGN COMPLETE** (documentation package). Post-closure QA fixed shorthand typos that repeated **101402** and omitted **101404** in a few clearing lists, plus TREAS-OROP-1 **101403/404**. No invented approvals; no code/DB/config/commits.
- **Why**: Close Phase 1 design without conflating design completeness with implementation or go-live approval.
- **Affected files**:
  - `DESIGN_CLOSURE_REPORT.md` (new)
  - `FINAL_SPEC_AUDIT.md`, `DECISION_AND_BLOCKER_REGISTER.md` (§8 A/B/C/D), `IMPLEMENTATION_BLUEPRINT.md`, `END_TO_END_TEST_PLAN.md`
  - `ACCOUNTING_ROADMAP.md`, `KNOWN_ISSUES.md` (KI-023), `README.md`, `PROJECT_OVERVIEW.md`, `CHANGELOG.md`
  - Typo fixes: `BUSINESS_WORKFLOWS.md`, `CHART_OF_ACCOUNTS_DESIGN.md`, `BANK_RECONCILIATION_AND_TREASURY_DESIGN.md`, `DECISION_AND_BLOCKER_REGISTER.md` (ADR-022 cell)
- **Affected workflows**: Blueprint entry (P0+); policy approval tracks remain open
- **Compatibility**: documentation-only

### Infrastructure, environments, backup & disaster recovery design (documentation only)

- **What**: Designed Daftar deployment environments (DEV/UAT/PROD isolation), production hosting options for Odoo 20 Community (Linux VM recommended; Windows = DEV only), configuration/secret management, release promotion, paired PostgreSQL + filestore backup architecture, verification/retention/offsite, and disaster-recovery playbooks with RPO/RTO as open management decisions. Read-only env inspection recorded (Odoo 20.0 FINAL; Python 3.10.11 vs MIN_PY 3.12; PG 18.4; local filestore; nested `custom_addons` Git). ADR-024 / KI-028. **Not** IT/finance/production-approved; **not** production-ready; no installs/config/DB/commits; no credentials in docs; `daftar_account_base` not restored.
- **Why**: Close Phase 1 ops gap (DOC-BK-1 / env promotion) before any production accounting GO without claiming readiness.
- **Affected files**:
  - `INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md` (new), `BACKUP_AND_DISASTER_RECOVERY_DESIGN.md` (new)
  - `DECISIONS.md` (ADR-024), `DECISION_AND_BLOCKER_REGISTER.md` (§4.11b), `IMPLEMENTATION_BLUEPRINT.md` (P0), `END_TO_END_TEST_PLAN.md` (T-INFRA/T-BDR)
  - `SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md`, `DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md` (DOC-BK-1)
  - `ACCOUNTING_ROADMAP.md`, `KNOWN_ISSUES.md` (KI-028), `README.md`, `FINAL_SPEC_AUDIT.md`, `CHANGELOG.md`
- **Affected workflows**: Blueprint P0; release/rollback; restore drills; attachment recoverability
- **Compatibility**: documentation-only

### Document management & accounting archive design (documentation only)

- **What**: Designed Daftar document management and accounting archive on Odoo 20 Community: native-first `ir.attachment` + `mail.thread` / `mail.activity` (source-verified; Enterprise Documents **absent**); category taxonomy for invoices, payments, bank, PO, advances, payroll (confidential), assets, inventory, projects, tax, migration; lifecycle/version SOP; security (parent ACL, delete restrictions, backup); retention research — Commercial Code Law **33/2007** Art. **19** (10 years commercial books; conditional Ministry e-copy) and Labor Law **17/2010** Art. **91** (≥1 year employee files) with confidence tags; tax retention remains **UNVERIFIED** (TAX-RET-1). Optional thin `daftar_document_archive` only if DOC-MOD-1. ADR-023 proposed. **Not** finance/legal-approved; no modules/DB/code/commits; `daftar_account_base` not restored.
- **Why**: Close Phase 1 gap for supporting-document controls without inventing statutory periods or claiming immutable legal archive.
- **Affected files**:
  - `DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md` (new)
  - `DECISIONS.md` (ADR-023), `DECISION_AND_BLOCKER_REGISTER.md` (§4.11a), `IMPLEMENTATION_BLUEPRINT.md` (P0 DOC-BK-1), `END_TO_END_TEST_PLAN.md` (T-DOC-*)
  - `SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md`, `SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md` (retention cross-link), `BUSINESS_WORKFLOWS.md`
  - `ACCOUNTING_ROADMAP.md`, `MODULE_REGISTRY.md`, `KNOWN_ISSUES.md` (KI-027), `README.md`, `FINAL_SPEC_AUDIT.md`, `CHANGELOG.md`
- **Affected workflows**: WF-DOC-*; period close evidence; migration A-MIG packs; payroll confidentiality
- **Compatibility**: documentation-only

### Treasury liquidity code QA — live SQL re-verification (documentation only)

- **What**: Strictly read-only PostgreSQL query on `odoo_20` (UTC ~2026-11-28 08:08) for codes **101401–101404** and **101701**, plus Bank journal BNK1 and company/xmlid roles. **Actual live map:** id 46 **101401** Bank `asset_cash`; id 47 **101402** Bank Suspense; id 49 **101403** Outstanding Receipts; id 50 **101404** Outstanding Payments; id 48 **101701** Funds in Transit. Journal default=**101401**, suspense=**101402**. OR/OP xmlids → 101403/101404; payment method `payment_account_id` NULL. `create_date`=`write_date`=2026-11-23 10:18:18 for all five — **no DB change** since chart load. Prior CoA/treasury draft that placed Bank on 101404 was a **documentation reconstruction error**. Specs and JE examples corrected to live evidence (cyclic remap + narrative QA). Still **not** finance-approved. No accounting/DB/code/commits.
- **Why**: Resolve contradiction between prior Odoo Shell capture and morning treasury draft; evidence before further design trust.
- **Affected files**: `BANK_RECONCILIATION_AND_TREASURY_DESIGN.md` §1; `CHART_OF_ACCOUNTS_DESIGN.md` §2.3/§2.3a; advances/assets/payroll/inventory/migration/workflows/reports/blueprint/tests/ADR-022/register/KI-015/KI-026/CHANGELOG; related examples using bank **101401** and OP **101404**.
- **Compatibility**: documentation-only; read-only DB access

### Bank reconciliation & treasury management design (documentation only)

- **What**: Designed Daftar bank reconciliation and treasury on Odoo 20 Community: multi-currency bank/cash journals; customer receipts and vendor/employee payments via outstanding **101403/101404**; statement matching via suspense **101402** onto bank **101401**; internal transfers via **101701**; petty cash counts (**442000/642000**); bank fees **620000**; FX **441000/641000**. Source-verified Community capabilities vs Enterprise gaps. Eleven balanced USD JE examples; treasury SoD; `daftar_cash_bank` conditional; T-TREAS-* tests. ADR-022 proposed. Liquidity codes later confirmed by afternoon SQL QA (see entry above). **Not** finance/legal-approved; no modules/DB/code/commits; `daftar_account_base` not restored.
- **Why**: Close Phase 1 gap for treasury/bank recon before P4 pilot; prefer Community engine without Enterprise banking dependencies.
- **Affected files**:
  - `BANK_RECONCILIATION_AND_TREASURY_DESIGN.md` (new)
  - `DECISIONS.md` (ADR-022), `DECISION_AND_BLOCKER_REGISTER.md` (§4.13a), `IMPLEMENTATION_BLUEPRINT.md` (P4), `END_TO_END_TEST_PLAN.md` (T-BNK/T-TREAS)
  - `BUSINESS_WORKFLOWS.md` (WF-ACC-004/006/015 + WF-TREAS-001..003), `CHART_OF_ACCOUNTS_DESIGN.md`, `FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md`
  - `ACCOUNTING_ROADMAP.md`, `MODULE_REGISTRY.md`, `KNOWN_ISSUES.md` (KI-006 update, KI-026), `README.md`, `CHANGELOG.md`
- **Affected workflows**: WF-ACC-004/006/015/016; WF-TREAS-001..003; WF-MIG-008; P4 pilot gates
- **Compatibility**: documentation-only

## 2026-11-26

### Syrian tax & statutory accounting design (documentation only)

- **What**: Designed Daftar Syrian tax & statutory accounting architecture on Odoo 20 Community: research of potentially applicable frameworks (income tax Law 24/2003 + Decree 30/2023; consumption duty Decree 11/2015 + Law 15/2024; payroll tax Title IV; GESS Law 92/1959; stamp Decree 44/2005; e-invoice linking notices) with sources, applicability conditions, and confidence tags — **Daftar rates/applicability not assumed**. Source-verified Community tax engine (`account.tax` / groups / repartition / tags / fiscal positions / exigibility / locks; Generic Tax Report **definitions** only; no Enterprise `account_reports`; no `l10n_sy*`). Architecture: native-first configurable taxes; CoA placeholders 131/251/252/230xxx; hypothetical illustrative JEs; management tax reports + REC-TAX-*; CV-* compliance checklist; **GATE-TAX-LEGAL-1** legal sign-off gate. TAX-MOD-1 defers speculative localization. ADR-021 proposed. **Not** finance/legal-approved; no tax activation; `daftar_account_base` not restored. No modules/DB/code/commits.
- **Why**: Close critical audit gap (Syrian tax rates/fiscal/filing) with a design that prefers Community tax engine and blocks unverified statutory claims.
- **Affected files**:
  - `SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md` (new)
  - `DECISIONS.md` (ADR-021), `DECISION_AND_BLOCKER_REGISTER.md` (§4.1a), `IMPLEMENTATION_BLUEPRINT.md` (P1/GO), `FINAL_SPEC_AUDIT.md`
  - `CHART_OF_ACCOUNTS_DESIGN.md`, `FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md`, `ACCOUNTING_ROADMAP.md`
  - `KNOWN_ISSUES.md` (KI-004 update, KI-025), `README.md`, `CHANGELOG.md`
- **Affected workflows**: Invoice/bill tax (when approved); payroll statutory; period close tax lock; P12 MIG-TAX-1; GO compliance
- **Compatibility**: documentation-only

### Opening balances & accounting data migration design (documentation only)

- **What**: Designed Daftar cutover and opening-balance migration on Odoo 20 Community: cutover date \(D\) / opening move \(D-1\); BS + open-subledger mode; AR/AP by open invoice/bill without dual summary GL; bank/cash by currency; advances/prepayments; inventory quants vs GL; per-asset FA opening; payroll liabilities; RE/CYE (**999998**/**999999**); WIP/project advances; FX rate evidence; INT-* integrity rules; native opening move / CoA & invoice & AML import / opening bank statements vs gaps; templates, import order, dry-run, approvals, rollback, recon pack, A-MIG-* acceptance. Source-verified Community opening APIs. ADR-020 proposed. **No** real Daftar balances assumed; **not** finance-approved; no new migration module by default; `daftar_account_base` not restored. No modules/DB/code/imports/commits.
- **Why**: Close final-audit gap for company-wide opening TB / migration before any go-live execution (blueprint P12).
- **Affected files**:
  - `OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md` (new)
  - `DECISIONS.md` (ADR-020), `IMPLEMENTATION_BLUEPRINT.md` (P12), `DECISION_AND_BLOCKER_REGISTER.md` (§4.13), `END_TO_END_TEST_PLAN.md` (T-MIG-*), `FINAL_SPEC_AUDIT.md`
  - `ACCOUNTING_ROADMAP.md`, `KNOWN_ISSUES.md` (KI-024), `README.md`, `BUSINESS_WORKFLOWS.md` (WF-MIG pointer), `CHANGELOG.md`
- **Affected workflows**: WF-MIG-001..010; P12 cutover; links to AR/AP/bank/advances/assets/inventory/payroll/reports
- **Compatibility**: documentation-only

### Final cross-specification audit & implementation blueprint (documentation only)

- **What**: Completed Phase 1 cross-spec quality audit across all specs under `custom_addons/specs/`. Produced inventory of **30** Markdown specs; consistency/accounting-integrity/native-vs-custom review; consolidated decision/blocker register; ordered implementation blueprint (P0–P12, not executed); cross-module E2E test plan with sample procurement→close lifecycle. Source-reverified Community gaps (`account_reports`, `account_budget`, `account_asset`, `hr_payroll*`, no SVL, wage on `hr.version`, manager↛account_user, no `l10n_sy*`). Justified doc corrections: feature-matrix UNVERIFIED staleness; CoA §10 C-INV-1 + §12 working vs migrate-only split; added `modules/daftar_analytic_accounting.md` stub. New KI-023. Policies remain **not** finance/legal-approved; system **not** production-ready; `daftar_account_base` not restored. No modules/DB/code/installs/commits.
- **Why**: Gate Phase 1 design before any implementation; surface contradictions and blockers without inventing finance/legal choices.
- **Affected files**:
  - `FINAL_SPEC_AUDIT.md`, `DECISION_AND_BLOCKER_REGISTER.md`, `IMPLEMENTATION_BLUEPRINT.md`, `END_TO_END_TEST_PLAN.md` (new)
  - `modules/daftar_analytic_accounting.md` (new stub)
  - `ACCOUNTING_FEATURE_MATRIX.md`, `CHART_OF_ACCOUNTS_DESIGN.md` (corrections)
  - `README.md`, `modules/README.md`, `MODULE_REGISTRY.md`, `PROJECT_OVERVIEW.md`, `ACCOUNTING_ROADMAP.md`, `KNOWN_ISSUES.md` (KI-023), `CHANGELOG.md`
- **Affected workflows**: Cross-cutting; blueprint maps WF-* to phases P0–P12
- **Compatibility**: documentation-only

### Security, permissions & audit controls design (documentation only)

- **What**: Designed Daftar security on Odoo 20 Community: twelve business roles (System Admin through Internal Auditor); role–permission matrices for native accounting and designed custom modules; SoD conflict matrix (technical vs workflow vs policy); configurable approval matrix placeholders; period lock ownership; audit/chatter/hash controls with explicit **non**-claim of legal tamper-proof status; confidentiality (wage, own advances, project/dept scope); access test cases T-SEC-01..16. Source-verified native groups/`ir.access`/locks/`review_state`/restrictive audit; gaps: no maker-checker ACL on post, no Closing Lock Dates UI, no Enterprise Approvals/Studio/auditlog; `group_account_manager` ≠ full accountant (ADR-007). Proposed thin `daftar_security_access` (role packs/matrix/lock UI) — **not** a security-engine rebuild; **do not** restore `daftar_account_base`. ADR-019 proposed. Policies **not** finance/legal/HR/IT-security-approved. No modules/DB/code.
- **Why**: Close Phase 1 gap for access control and audit before implementation; keep Community-native first and avoid over-privileged finance users.
- **Affected files**:
  - `custom_addons/specs/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md` (new)
  - `custom_addons/specs/modules/daftar_security_access.md` (new)
  - `BUSINESS_WORKFLOWS.md` (actors; WF-SEC-001..003; W-APPR-1/W-LOCK-1/SEC-* links), `DECISIONS.md` (ADR-019), `ACCOUNTING_ROADMAP.md`
  - `MODULE_REGISTRY.md`, `DATA_MODELS.md`, `ACCOUNTING_FEATURE_MATRIX.md` (#20)
  - `KNOWN_ISSUES.md` (KI-005/KI-022), `README.md`, `modules/README.md`, `ARCHITECTURE.md`, `PROJECT_OVERVIEW.md`
  - `CHANGELOG.md`
- **Affected workflows**: WF-ACC-017; WF-SEC-001..003; cross-links to advances/payroll/budget/asset SoD
- **Compatibility**: documentation-only

### Financial reports & management dashboards design (documentation only)

- **What**: Designed Daftar financial statements and management dashboards on Odoo 20 Community: BS, P&L, TB, GL, Journal Report, Partner Ledger, Aged AR/AP, Cash Flow Statement (indirect pilot), bank/cash extracts, tax (legal review pending), management profitability/budget/WIP/advances/assets/inventory/FX reports with explicit GL vs analytic vs commitment vs forecast vs timesheet layers; statement engine reading posted AML (no GL duplicate); careful **999998**/**999999** equity treatment; role dashboards deferred to late `daftar_financial_dashboard`; cross-check budget \(Avail = B - A - C - R - V\) and Path 1/2 anti double-count. Source-verified **no** Enterprise `account_reports`; Community pivots/`account.report` defs/Cashflow Analysis ≠ statutory pack. Proposed `daftar_account_reports`. ADR-018 proposed. Policies **not** finance/legal-approved. No modules/DB/code; `daftar_account_base` not restored.
- **Why**: Close Phase 1 gap for reporting (KI-003) before implementation; avoid Enterprise report assumptions and cash-flow prefix/tag fallacies.
- **Affected files**:
  - `custom_addons/specs/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md` (new)
  - `custom_addons/specs/modules/daftar_account_reports.md` (new)
  - `BUSINESS_WORKFLOWS.md` (WF-ACC-007 detail; WF-ACC-017 links), `DECISIONS.md` (ADR-018), `ACCOUNTING_ROADMAP.md`
  - `MODULE_REGISTRY.md`, `DATA_MODELS.md`, `ACCOUNTING_FEATURE_MATRIX.md` (#11)
  - `KNOWN_ISSUES.md` (KI-003/KI-011/KI-021), `README.md`, `modules/README.md`, `ARCHITECTURE.md`, `PROJECT_OVERVIEW.md`
  - `CHANGELOG.md`
- **Affected workflows**: WF-ACC-007, WF-ACC-017; management cross-links to budget/project/inventory designs
- **Compatibility**: documentation-only

### Budget management & financial controls design (documentation only)

- **What**: Designed Daftar budgeting and financial controls on Odoo 20 Community: company/department/project operating and capital budgets; periods/revisions; original vs current approved; states draft→submit→approve→activate→revise→close; multi-currency inputs with USD control totals; formulas for Actual / Commitment / Received-not-billed / Reserved / Available / Variance / FAC with anti double-counting across PO→receipt→bill→payment→analytic; warn/block controls, exceptions, SoD, access rules; budgets never post GL. Source-verified **no** `account_budget` (Enterprise upsell only). Proposed `daftar_budget_management`. ADR-017 proposed. Policies **not** finance/legal-approved. No modules/DB/code; `daftar_account_base` not restored.
- **Why**: Close Phase 1 gap for budgets before implementation; keep Community-native actuals/PO sources and avoid Enterprise Budget assumptions.
- **Affected files**:
  - `custom_addons/specs/BUDGET_MANAGEMENT_DESIGN.md` (new)
  - `custom_addons/specs/modules/daftar_budget_management.md` (new)
  - `BUSINESS_WORKFLOWS.md` (WF-BUD-001..005; WF-PROJ-004 link), `DECISIONS.md` (ADR-017), `ACCOUNTING_ROADMAP.md`
  - `MODULE_REGISTRY.md`, `DATA_MODELS.md`, `ACCOUNTING_FEATURE_MATRIX.md` (#19)
  - `KNOWN_ISSUES.md` (KI-007/KI-020), `README.md`, `modules/README.md`, `ARCHITECTURE.md`, `PROJECT_OVERVIEW.md`
  - `CHANGELOG.md`
- **Affected workflows**: WF-BUD-001..005; cross-links WF-PROJ-004, WF-PUR-001, WF-ACC-001/008/011
- **Compatibility**: documentation-only

### Payroll & employee accounting design (documentation only)

- **What**: Designed Daftar payroll and employee accounting on Odoo 20 Community: employee master/confidential wage (`hr.version`; **no** separate `hr_contract`), salary structure components, monthly cycle (inputs→calc→approve→GL post→pay→reconcile), settlements (advances/reimbursements/termination), and project labor dual-layer (timesheet analytic ≠ GL). Source-verified **no** `hr_payroll*`; HR/timesheet/expense apps **uninstalled** on `odoo_20`. Ten illustrative USD journals mapped to EXISTING **230000/230100/230200/630000** + NEW **512000/612100/111500/214xxx**. Proposed `daftar_payroll_accounting` with calc/posting separation and Pay-Split anti-duplication. ADR-016 proposed. Policies **not** finance/legal/HR-approved. No modules/DB/code; `daftar_account_base` not restored.
- **Why**: Close Phase 1 gap for payroll before implementation; keep Community-native HR masters and avoid Enterprise payroll assumptions.
- **Affected files**:
  - `custom_addons/specs/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md` (new)
  - `custom_addons/specs/modules/daftar_payroll_accounting.md` (new)
  - `BUSINESS_WORKFLOWS.md` (WF-ACC-011 detail), `DECISIONS.md` (ADR-016), `ACCOUNTING_ROADMAP.md`
  - `MODULE_REGISTRY.md`, `DATA_MODELS.md`, `ACCOUNTING_FEATURE_MATRIX.md` (#15)
  - `KNOWN_ISSUES.md` (KI-007/KI-019), `CHART_OF_ACCOUNTS_DESIGN.md`, `README.md`, `modules/README.md`, `ARCHITECTURE.md`, `PROJECT_OVERVIEW.md`
  - `ADVANCES_AND_PREPAYMENTS_DESIGN.md`, `INVENTORY_AND_PROJECT_COSTING_DESIGN.md` (cross-links)
  - `CHANGELOG.md`
- **Affected workflows**: WF-ACC-011 / 011-ACC / 011-REV; WF-HR-PAY-TERM; cross-links WF-ACC-008/009, WF-PROJ-003/LAB
- **Compatibility**: documentation-only

### Inventory management & project cost accounting design (documentation only)

- **What**: Designed Daftar inventory lifecycle (masters, warehouses, receipts/issues/returns/adjustments/scrap), Odoo 20 Community valuation (periodic/perpetual; AVCO/FIFO/standard; **no** `stock.valuation.layer` — move values), project material Path 1/2 with anti double-costing, project cost categories (materials/labor/subcon/OH), WIP/billing/margin distinctions, and 10 illustrative USD journals mapped to EXISTING **110100/110200/110500** + NEW **511xxx/511500**. Source-verified stock/purchase/project bridges; runtime **uninstalled** on `odoo_20`. Justified thin deferred `daftar_project_costing` (margin/WIP helpers only). ADR-015 proposed. Policies **not** finance-approved. No modules/DB/code; `daftar_account_base` not restored.
- **Why**: Close Phase 1 gap for inventory and project costing before implementation; keep Community-native first.
- **Affected files**:
  - `custom_addons/specs/INVENTORY_AND_PROJECT_COSTING_DESIGN.md` (new)
  - `custom_addons/specs/modules/daftar_project_costing.md` (new)
  - `BUSINESS_WORKFLOWS.md`, `DECISIONS.md` (ADR-015), `ACCOUNTING_ROADMAP.md`
  - `MODULE_REGISTRY.md`, `DATA_MODELS.md`, `ACCOUNTING_FEATURE_MATRIX.md` (#17–18)
  - `KNOWN_ISSUES.md` (KI-012/KI-018), `CHART_OF_ACCOUNTS_DESIGN.md`, `README.md`, `modules/README.md`, `ARCHITECTURE.md`, `PROJECT_OVERVIEW.md`
  - `CHANGELOG.md`
- **Affected workflows**: WF-PUR-001, WF-INV-001..004, WF-PROJ-003..005; cross-links WF-ACC-001/002/014/016/019, WF-ANA-005
- **Compatibility**: documentation-only

### Fixed asset management & depreciation design (documentation only)

- **What**: Designed Daftar PPE lifecycle on Odoo 20 Community: registration, capitalization (bill/opening), straight-line depreciation, assignment/transfer, improvements, impairment, disposal/sale/write-off, and reporting. Source-verified **no** `account_asset` in Community (only `asset_fixed` / `expense_depreciation` account types + manual JE/bills). Documented GL mapping to working CoA **151xxx / 152xxx / 619000** plus NEW free **451000 / 619100 / 619200**, illustrative USD journals, IAS 16/36 vs Syrian statutory split (no invented tax lives), proposed `daftar.asset*` data model, UI/menus, security/SoD, cron/posting controls, tests/UAT, and open FA-* decisions. ADR-014 proposed. Policies remain **not** finance/legal-approved. No modules/DB/code; `daftar_account_base` not restored.
- **Why**: Close Phase 1 foundation gap for fixed assets before any implementation; keep Community-first and CoA collision-free numbering.
- **Affected files**:
  - `custom_addons/specs/ASSET_MANAGEMENT_DESIGN.md` (new)
  - `custom_addons/specs/modules/daftar_asset_management.md` (new)
  - `custom_addons/specs/BUSINESS_WORKFLOWS.md` (WF-ACC-010 detail), `DECISIONS.md` (ADR-014), `ACCOUNTING_ROADMAP.md`
  - `custom_addons/specs/MODULE_REGISTRY.md`, `DATA_MODELS.md`, `ACCOUNTING_FEATURE_MATRIX.md`
  - `custom_addons/specs/KNOWN_ISSUES.md` (KI-007/KI-017), `CHART_OF_ACCOUNTS_DESIGN.md`, `README.md`, `modules/README.md`, `ARCHITECTURE.md`
  - `custom_addons/specs/CHANGELOG.md`
- **Affected workflows**: WF-ACC-010 / 010-A..F; cross-links WF-ACC-001 (capex vs expense), WF-ACC-016 (FX on bills)
- **Compatibility**: documentation-only

### Advances & prepayments design (documentation only)

- **What**: Designed Daftar treatment for (A) salary advances, (B) employee expense advances, (C) supplier advances, (D) customer advances/prepayments. Documented GL mapping to working CoA (**111500**, **112000**, **212000**, **214000**), journal examples (USD + SYP/FX notes), controls/SoD, native vs custom matrix, proposed `daftar.employee.advance` data model, workflows WF-ACC-009/018/019, and open finance/legal decisions (ADV-*). Commercial flows = native-first (`sale` DP + prepaid supplier payments); employee lifecycle = custom `daftar_employee_advances`. ADR-013 proposed. Policies remain **not** finance/legal-approved. No modules/DB/code; `daftar_account_base` not restored.
- **Why**: Close Phase 1 foundation gap for advances before any implementation; preserve CoA collision resolutions and Community-first approach.
- **Affected files**:
  - `custom_addons/specs/ADVANCES_AND_PREPAYMENTS_DESIGN.md` (new)
  - `custom_addons/specs/modules/daftar_employee_advances.md` (new)
  - `custom_addons/specs/BUSINESS_WORKFLOWS.md`, `DECISIONS.md` (ADR-013), `ACCOUNTING_ROADMAP.md`
  - `custom_addons/specs/MODULE_REGISTRY.md`, `DATA_MODELS.md`, `ACCOUNTING_FEATURE_MATRIX.md`
  - `custom_addons/specs/KNOWN_ISSUES.md` (KI-007/KI-016), `CHART_OF_ACCOUNTS_DESIGN.md`, `README.md`, `modules/README.md`
  - `custom_addons/specs/CHANGELOG.md`
- **Affected workflows**: WF-ACC-009-A/B, WF-ACC-018, WF-ACC-019; cross-links WF-ACC-008/011/001/002
- **Compatibility**: documentation-only

### CoA live inventory verification (documentation only)

- **What**: Recorded a fresh read-only verification of `odoo_20`: `account.account` = **50** records; codes, names, and types match the documented inventory (samples include `101300`, `101402`, `212000`, `302000`, `611000`, `612000`, `630000`, `999998`). Updated KI-015 accordingly. Working numbering recommendation remains **Preserve + Add**, pending formal approval. CoA design stays **NOT finance-approved**. No DB/module/config changes.
- **Why**: Close the inventory-freshness gap before any future migration planning; keep design status honest.
- **Affected files**: `CHART_OF_ACCOUNTS_DESIGN.md`, `KNOWN_ISSUES.md` (KI-015), `CHANGELOG.md`
- **Compatibility**: documentation-only

### CoA QA — code conflict resolution (documentation only)

- **What**: Validated proposed CoA against the **documented** 50-account inventory (not a fresh `odoo_20` DB export). Fixed hard collisions: `101300` PoS AR vs proposed SYP cash → cash **101510**; `212000` deferred revenue vs employee payables → employee **214000/214100**; blocked RE→`302000` while Dividends lives there; blocked rent/salary swaps onto `611000`/`612000`. Working design now **preserves existing codes** + adds free NEW codes; ideal renumber map is C-NUM-1 only. Still **not finance-approved**.
- **Why**: Prevent implementing colliding account codes; separate migration from additive design.
- **Affected files**: `CHART_OF_ACCOUNTS_DESIGN.md`, `BUSINESS_WORKFLOWS.md`, `CHANGELOG.md`
- **Compatibility**: documentation-only

### Chart of Accounts design — Daftar management CoA (documentation only)

- **What**: Designed proposed Daftar Chart of Accounts from the existing `generic_coa` inventory on `odoo_20` (50 accounts, zero moves — reconstructed from Community template + liquidity/utility accounts). Classified each existing account KEEP/REVIEW/RENAME/RECLASSIFY/ARCHIVE; proposed full bilingual CoA (cash/bank, AR/AP, advances, inventory/WIP, fixed assets & accum. dep., tax/payroll placeholders, capital, AE/construction/IT revenue, direct costs, opex, FX). Separated GL from analytic dimensions. Flagged Syrian tax/payroll/depreciation/legal assumptions for accountant approval. **Not finance-approved.** No DB/module/core changes; `daftar_account_base` not restored.
- **Why**: ADR-003 requires an explicit CoA design before production; workflows need real account targets.
- **Affected files**:
  - `custom_addons/specs/CHART_OF_ACCOUNTS_DESIGN.md` (new)
  - `custom_addons/specs/DECISIONS.md` (ADR-012 proposed)
  - `custom_addons/specs/ACCOUNTING_ROADMAP.md`, `README.md`, `KNOWN_ISSUES.md`, `BUSINESS_WORKFLOWS.md`
  - `custom_addons/specs/CHANGELOG.md`
- **Affected workflows**: WF-ACC-* account shorthand aligned to proposed codes
- **Compatibility**: documentation-only

### Core accounting workflows design (documentation only)

- **What**: Designed and documented Daftar core accounting workflows on Odoo 20 Community: customer invoices/credit notes/receipts; vendor bills/refunds/payments; direct project expenses & reimbursements; cash/bank payments/receipts/internal transfers; revenue & direct-cost analytic allocation; shared overhead allocation; USD/SYP multi-currency & exchange differences; draft→review→post→reconcile→report lifecycle. Each workflow specifies actors/approvals, Community models, GL/analytic needs, illustrative journal entries, exceptions/controls, and native vs custom split. Preserved ADR-005/008/009/010; did not restore `daftar_account_base`; no modules, installs, DB changes, or commits.
- **Why**: Complete Phase 1 foundation design so finance can approve process before any custom code.
- **Affected files**:
  - `custom_addons/specs/BUSINESS_WORKFLOWS.md` (primary)
  - `custom_addons/specs/ANALYTIC_ACCOUNTING_DESIGN.md` (cross-links / history)
  - `custom_addons/specs/ACCOUNTING_ROADMAP.md`
  - `custom_addons/specs/DECISIONS.md` (ADR-011 proposed workflow decisions)
  - `custom_addons/specs/README.md`
  - `custom_addons/specs/KNOWN_ISSUES.md` (KI-014)
  - `custom_addons/specs/CHANGELOG.md`
- **Affected workflows**: WF-ACC-001..017, WF-ANA-001..006 (detail expanded)
- **Compatibility**: documentation-only; no Odoo core/module/DB changes

---

## 2026-11-25

### Project / project_account source verification (analytic design correction)

- **What**: Source-reviewed Community `project` and `project_account` against `ANALYTIC_ACCOUNTING_DESIGN.md`. Confirmed architecture is feasible **without core patches**. Corrected overstated custom needs: optional responsible department is **native** via `analytic.plan.fields.mixin` / `x_plan{id}_id` once a Departments plan exists; `_get_analytic_distribution()` already combines project + department for SO/PO helpers. Clarified `project_account` Community code = Analytic Items + partner context only (no profitability pack). Clarified project analytic auto-create is not universal (mainly `hr_timesheet` / manual). Revised D3; added D9; ADR-009 amended.
- **Why**: Avoid building a redundant custom department Many2one; keep Phase 2 scope honest before implementation.
- **Affected files**:
  - `custom_addons/specs/ANALYTIC_ACCOUNTING_DESIGN.md`
  - `custom_addons/specs/DECISIONS.md` (ADR-009)
  - `custom_addons/specs/DATA_MODELS.md`, `BUSINESS_WORKFLOWS.md`
  - `custom_addons/specs/ACCOUNTING_CORE_AUDIT.md`, `ACCOUNTING_FEATURE_MATRIX.md`, `ACCOUNTING_ROADMAP.md`
  - `custom_addons/specs/MODULE_REGISTRY.md`, `KNOWN_ISSUES.md` (KI-012/KI-013)
  - `custom_addons/specs/CHANGELOG.md`
- **Affected workflows**: WF-PROJ-001, WF-ANA-002
- **Compatibility**: documentation-only; no installs, no DB changes, no `daftar_account_base` restore, no commit/push

### Specs consistency review — Phase 1 foundation design

- **What**: Documentation-only consistency pass after analytic design. Corrected false claims that `daftar_account_base` is implemented/installed; marked it **deprecated / do not restore** (ADR-010). Aligned module statuses (`design` / `planned` / `deprecated`). Reframed roadmap around **Phase 1 — Accounting Foundation Design** (no custom modules implemented). Ensured USD company + SYP transaction currency wording. Preserved analytic design; added `project` app verification notes (KI-012). Updated root `custom_addons/README.md`.
- **Why**: Specs must match the empty custom-module tree and confirmed product decisions.
- **Affected files**:
  - `custom_addons/README.md`
  - `custom_addons/specs/README.md`, `PROJECT_OVERVIEW.md`, `ARCHITECTURE.md`, `MODULE_REGISTRY.md`
  - `custom_addons/specs/ACCOUNTING_ROADMAP.md`, `ACCOUNTING_CORE_AUDIT.md`, `ACCOUNTING_FEATURE_MATRIX.md`
  - `custom_addons/specs/BUSINESS_WORKFLOWS.md`, `DATA_MODELS.md`, `KNOWN_ISSUES.md`, `DECISIONS.md`
  - `custom_addons/specs/ANALYTIC_ACCOUNTING_DESIGN.md` (status/dependency clarifications only)
  - `custom_addons/specs/modules/daftar_account_base.md`, `modules/README.md`
  - `custom_addons/specs/CHANGELOG.md`
- **Affected workflows**: WF-ACC-005 ownership note; WF-ANA-002 project verification
- **Compatibility**: documentation-only; no code, DB, or Odoo config changes; no module restore; no commit

### Analytic accounting design — flexible departments & projects (design only)

- **What**: Documented proposed department/project analytic architecture for Daftar. Departments = dynamic `account.analytic.account` records under a **Departments** root plan (create/rename/archive without code). Projects = native `project.project` + Project Plan analytics, with optional responsible department (custom field planned). Documented native allocation patterns for revenue, direct cost, and shared overhead; separated Community capabilities from custom work for `daftar_analytic_accounting`. Adopted **USD company currency** with **SYP** (and other) transaction currencies (ADR-008). No modules created, no installs, no DB changes, `daftar_account_base` not recreated.
- **Why**: Provide an agreed design before Phase 2 implementation; correct prior “four fixed departments in code” framing and SYP-as-company-currency assumption.
- **Affected files**:
  - `custom_addons/specs/ANALYTIC_ACCOUNTING_DESIGN.md` (new)
  - `custom_addons/specs/README.md`
  - `custom_addons/specs/PROJECT_OVERVIEW.md`
  - `custom_addons/specs/ARCHITECTURE.md`
  - `custom_addons/specs/MODULE_REGISTRY.md`
  - `custom_addons/specs/BUSINESS_WORKFLOWS.md`
  - `custom_addons/specs/DATA_MODELS.md`
  - `custom_addons/specs/DECISIONS.md` (ADR-008, ADR-009)
  - `custom_addons/specs/ACCOUNTING_ROADMAP.md`
  - `custom_addons/specs/KNOWN_ISSUES.md`
  - `custom_addons/specs/CHANGELOG.md`
- **Affected workflows**: WF-PROJ-001, WF-ACC-003, WF-HR-003; new WF-ANA-001..006 (documented in design + workflows)
- **Compatibility**: documentation-only; no impact on running Odoo databases

---

## 2026-11-23

### daftar_account_base Phase 1A (TASK 02) — historical; later deleted

- **What**: Briefly implemented installable `custom_addons/daftar_account_base` — foundation only: company/settings markers, Daftar accountant groups, grant-access wizard, chart template hooks, automated tests. No CoA/taxes, no move posting, no currency overwrite. Did not change global `group_account_manager` implications (ADR-007). **Superseded**: module intentionally deleted 2026-11-24 (`8c83f20`); status **deprecated / do not restore** (ADR-010). This changelog entry is retained as history only.
- **Why**: Provide a safe Community foundation and deliberate accountant access path before localization content.
- **Affected files**:
  - `custom_addons/daftar_account_base/**` (new module)
  - `odoo20.conf` (`addons_path` += `custom_addons`)
  - `odoo20_daftar_test.conf` (disposable test DB config)
  - `custom_addons/specs/modules/daftar_account_base.md`
  - `custom_addons/specs/MODULE_REGISTRY.md`, `ACCOUNTING_ROADMAP.md`, `ARCHITECTURE.md`, `DECISIONS.md`, `KNOWN_ISSUES.md`, `DATA_MODELS.md`, `PROJECT_OVERVIEW.md`, `CHANGELOG.md`
- **Affected workflows**: WF-ACC-005 access path; localization state tracking
- **Compatibility**: Install/upgrade verified on disposable DB `daftar_account_base_test`; 11/11 tagged tests passed
- **UNVERIFIED**: UI menu visibility on interactive login; install onto existing company DB `odoo_20` (intentionally not done)

### Accounting core source audit (TASK 01)

- **What**: Completed a source-only technical audit of Odoo 20 Community accounting (`account`, `analytic`, `contacts`, `hr`, `hr_expense`, related). Documented feature matrix, custom module recommendations, dependency map, development order, and proposed `daftar_account_base` scope. No custom modules coded; no DB mutations; no journal posts.
- **Why**: Establish factual Community baseline before building Daftar accounting modules.
- **Affected files**:
  - `custom_addons/specs/ACCOUNTING_CORE_AUDIT.md` (new)
  - `custom_addons/specs/ACCOUNTING_FEATURE_MATRIX.md` (new)
  - `custom_addons/specs/ACCOUNTING_ROADMAP.md` (new)
  - `custom_addons/specs/README.md`
  - `custom_addons/specs/PROJECT_OVERVIEW.md`
  - `custom_addons/specs/MODULE_REGISTRY.md`
  - `custom_addons/specs/BUSINESS_WORKFLOWS.md`
  - `custom_addons/specs/ARCHITECTURE.md`
  - `custom_addons/specs/DECISIONS.md` (ADR-003..006)
  - `custom_addons/specs/KNOWN_ISSUES.md` (KI-003..007)
  - `custom_addons/specs/CHANGELOG.md`
- **Affected workflows**: documented Community baselines WF-ACC-001..011 as planned
- **Compatibility**: documentation-only; no impact on running Odoo databases
- **UNVERIFIED**: runtime install state, menu visibility, end-to-end posting flows

---

## 2026-11-16

### Specs & Cursor memory bootstrap

- **What**: Created `custom_addons/specs/` knowledge base and always-applied Cursor rule `.cursor/rules/odoo-specs.mdc`. Allowed `.cursor` in `.gitignore` so project rules can be versioned.
- **Why**: Establish mandatory, self-updating documentation as the source of truth before custom module development.
- **Affected files**:
  - `.gitignore` (`!.cursor` exception)
  - `.cursor/rules/odoo-specs.mdc`
  - `custom_addons/specs/README.md`
  - `custom_addons/specs/PROJECT_OVERVIEW.md`
  - `custom_addons/specs/ARCHITECTURE.md`
  - `custom_addons/specs/MODULE_REGISTRY.md`
  - `custom_addons/specs/BUSINESS_WORKFLOWS.md`
  - `custom_addons/specs/DATA_MODELS.md`
  - `custom_addons/specs/CHANGELOG.md`
  - `custom_addons/specs/DECISIONS.md`
  - `custom_addons/specs/KNOWN_ISSUES.md`
  - `custom_addons/specs/modules/.gitkeep`
  - `custom_addons/specs/modules/README.md`
- **Affected workflows**: none (no business modules yet)
- **Compatibility**: documentation-only; no impact on running Odoo databases
