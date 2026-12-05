# 01 — UX Audit (Current State)

**Sources audited (2026-12-05):**  
`PROJECT_CONTROL.md`, `FEATURE_INDEX.md` (F04/F02/F10/F05/F08), `MVP_V1_SCOPE.md`, `MVP_V1_EXT_*`, `ACCOUNTING_UI_AND_STORIES_PLAN.md`, `daftar_accounting_ui` (menus, dashboard, invoice/payment/bank views, SCSS), `daftar_security_access` groups/menus, menus in `daftar_office_expenses`, `daftar_employee_advances`, `daftar_payroll_accounting`, `daftar_account_reports`.

**Verdict:** Accounting **capability** for MVP is largely present; **employee experience** is incomplete. The app still feels like a technical accountant shell with decorative cards, duplicated entry points, and weak role differentiation.

---

## 1. Information architecture & entry points

### Findings

| ID | Severity | Finding |
|----|----------|---------|
| IA-01 | **High** | Two competing app roots for reports: **الدفتر** (nested تقارير) **and** standalone **تقارير الدفتر** (`daftar_account_reports.menu_daftar_reports_root`). Same four reports appear twice in the Apps switcher. |
| IA-02 | **High** | Native Odoo **Accounting** app remains available alongside **الدفتر**. Non-experts can open the dense native UI and bypass Daftar simplifications. |
| IA-03 | **Medium** | Top-level Daftar items are flat and accountant-centric: عملاء · موردون · مصاريف · رواتب · سلف · جهات اتصال · خزينة · محاسبة · تقارير — no “Today / My work” primary workspace. |
| IA-04 | **Medium** | **جهات الاتصال** sits as a top-level sibling of Customers/Vendors, overlapping “بطاقات العملاء/الموردين”. |
| IA-05 | **Medium** | Treasury menus mix concepts: bank movements, aggregated statements, cash inbound, cash outbound, cash movements — five items without a clear “what do I do first?” path. |
| IA-06 | **Low** | Extension menus (expenses / payroll / advances) correctly parent under الدفتر, but sequence numbers interleave with AR/AP without visual grouping (“عمليات يومية” vs “محاسبة متقدمة”). |
| IA-07 | **Medium** | `daftar_security_access` menus live under **native** Accounting → Configuration, with **English** labels (`Daftar Security`, `Grant Role Pack`, `Period Lock Dates`). Breaks Arabic-first promise and pulls controllers into native app. |

### Duplicate / confusing entry map (as-is)

```text
Apps bar
├── الدفتر          ← intended Daftar app
├── تقارير الدفتر          ← DUPLICATE of nested reports
├── Accounting (native)  ← full technical Odoo
├── Contacts / Invoicing / … (if installed)
└── Daftar Security path only via native Accounting → Configuration
```

---

## 2. Dashboards & workflows

### Dashboard (`daftar.accounting.dashboard`)

**Strengths**
- Arabic labels; task-count focus (drafts / unpaid / unmatched) rather than P&L totals.
- Shortcuts jump to existing Daftar actions (good reuse).

**Weaknesses**

| ID | Severity | Finding |
|----|----------|---------|
| DASH-01 | **High** | Single “لوحة المحاسب” for all roles with `group_account_invoice`. AR clerk, AP clerk, treasury, and controller see the same layout — not role-based. |
| DASH-02 | **Medium** | Layout is nested **stat buttons inside decorative cards** — dense, low scanability; not task-queue oriented (Linear/Ramp style). |
| DASH-03 | **Medium** | No primary CTAs (“أنشئ فاتورة”, “سجّل مصروف”) — only counters. |
| DASH-04 | **Low** | Subtitle teaches a technical pipeline (`شريك → فاتورة → ترحيل…`) useful for accountants, intimidating for clerks. |
| DASH-05 | **Medium** | Reports block on home mixes **operational work** with **financial statements** — auditors/controllers need reports; clerks usually do not. |
| DASH-06 | **Info** | Counts are operational queues (acceptable). Must **not** expand into sensitive totals (cash balances, revenue, payroll totals) without explicit finance approval — redesign will keep queue-only metrics. |

### Daily workflows (from stories + code)

| Flow | UI maturity | Pain |
|------|-------------|------|
| Customer invoice → post → receive → bank match | Strongest Daftar path | Still multi-menu; payment/bank concepts parallel |
| Vendor bill → pay | Present | Similar complexity |
| Office expense | Separate submenu | Good candidate for “employee simple form” |
| Advance / payroll | Separate submenus | Extra groups; not on home |
| JE / CoA / journals | Present for accountants | Visible structure OK; clerks partially gated by groups |

---

## 3. Forms, lists, Kanban

### Customer invoice form (reference Daftar form)

**Strengths**
- Clear Arabic primary actions: حفظ كمسودة · ترحيل · تسجيل المقبوض · طباعة PDF.
- Draft/posted banners; statusbar; reduced field set vs native.
- Lines hide `account_id`; tax/analytic optional.

**Weaknesses**

| ID | Severity | Finding |
|----|----------|---------|
| FORM-01 | **Medium** | Card chrome + long subtitle add noise; content hierarchy competes with Odoo header/statusbar. |
| FORM-02 | **Medium** | Confirm dialog for post is technical (“تُنشأ القيود المحاسبية…”) — OK for accountant; too GL-heavy for clerk. |
| FORM-03 | **Low** | Tax column still shown by default optional=show — risky while rates are DEV/unapproved (watermark elsewhere, but UI still invites tax selection). |
| FORM-04 | **Medium** | Kanban is default view mode for invoices — pretty, but list is faster for clerks clearing queues (Ramp/Stripe ops pattern prefers dense list + filters). |
| FORM-05 | **Medium** | Visual system only partially applied: invoice/kanban polished; payments/bank/JE/partners/reports/security less consistent. |
| FORM-06 | **Low** | Empty states exist on some actions; inconsistent tone and depth across modules. |

### Lists / filters

- Customer list has Arabic columns + payment badges — good baseline.
- Search filters (S-UX-04) exist for invoices; consistency across payments/bank/expenses/advances not audited as equal.

---

## 4. Arabic / RTL

| ID | Severity | Finding |
|----|----------|---------|
| RTL-01 | **Medium** | Invoice SCSS forces `direction: rtl` on Daftar classes — good for Arabic, but may fight user language switch (EN users of same DB). Prefer `dir` inheritance + logical properties (already partly used). |
| RTL-02 | **High** | Security menus and many native residual strings remain English. |
| RTL-03 | **Medium** | Mixed alignment: `.o_daftar_payment_state_wrap { justify-content: flex-end }` can feel LTR-biased under RTL. |
| RTL-04 | **Low** | Hard-coded hex blues (#1f2a44, #243b67…) — not tokenized; theme/dark-mode / contrast not systematic. |
| RTL-05 | **Info** | No dedicated a11y pass (focus order, contrast AA, `aria` beyond Odoo defaults). |

---

## 5. Terminology exposed to employees

| Current term | Risk | Prefer for clerks |
|--------------|------|-------------------|
| ترحيل / قيود محاسبية | High | اعتمد الفاتورة / ثبّت الفاتورة (accountant can keep ترحيل) |
| إشعارات دائن | Medium | إشعار تخفيض / مرتجع عميل |
| كشوف مجمّعة | High | كشوف البنك (أو إخفاء عن غير المحاسب) |
| دليل الحسابات / الدفاتر | High | Hide from clerks |
| حالة الدفع: in_payment / partial | Medium | Arabic badge labels already partly handled — verify all enums |
| قسم / مشروع (analytic) | Low–Med | Keep optional; label “التوزيع على قسم أو مشروع” |
| Daftar Security / Grant Role Pack | High | أمان أساس / منح صلاحية / تواريخ الإقفال |

---

## 6. Visual hierarchy, spacing, typography

| ID | Severity | Finding |
|----|----------|---------|
| VIS-01 | **Medium** | Design is “card-on-sheet” everywhere — usable but heavy; references (Linear/Notion) prefer calm surfaces, one primary action, sparse chrome. |
| VIS-02 | **Medium** | Typography relies on system/Odoo fonts + weight jumps (800 titles). No Daftar type scale documented. |
| VIS-03 | **Low** | Shadows/borders inconsistent density between kanban cards and form cards. |
| VIS-04 | **Medium** | No shared component inventory (PageHeader, QueueCard, StatusPill, EmptyState, FilterChip). SCSS is invoice-centric. |
| VIS-05 | **Low** | Responsive breakpoints exist for invoice cards/kanban; other screens inherit stock Odoo behavior. |

---

## 7. Role needs vs current UX

| Role pack | Native imply | What they need | What they get today |
|-----------|--------------|----------------|---------------------|
| موظف عملاء (AR) | invoice | Create/post customer invoices, receipts, customers | Full الدفتر shell + dashboard with AP/treasury/reports noise |
| موظف موردين (AP) | invoice | Bills, vendor payments, vendors, office expenses | Same shell; AR + reports visible |
| خزينة | basic | Bank/cash match, payments | Shares invoice menus; no treasury-first home |
| محاسب | user | JE, CoA read, full ops + reports | Same home; advanced menus gated partially |
| مدير محاسبة / مدير مالي | manager+user | Config, locks, oversight | Security tools in **native EN** Accounting config |
| مدقق | readonly | Reports + read lists | Can open reports; home still “accountant” framing |
| رواتب (extra groups) | payroll_* | Employees + runs | Nested under الدفتر but off-home |

**Core gap:** ACL packs exist (F02) but **navigation and home are not role-filtered** beyond coarse Odoo groups (`invoice` vs `user` vs `manager` vs `readonly`). AR and AP clerks share the same menu tree.

---

## 8. Accessibility & states

| State | Current | Gap |
|-------|---------|-----|
| Validation | Native Odoo | Need plain-Arabic field messages on Daftar forms |
| Loading | Native | No Daftar skeleton/queue loading pattern |
| Empty | Partial smiling_face helps | Standardize copy + one primary CTA |
| Success | Banners on invoice post path | Missing toast/next-step pattern after payment/match |
| Error | Native | Avoid exposing traceback language; map common errors |

---

## 9. What to keep (do not throw away)

1. Separate Daftar views (priority 99) bound to Daftar actions — correct Community pattern.  
2. Native `action_post` / payments / bank match engines.  
3. Queue counts on dashboard (not financial KPIs).  
4. Arabic PDF + register-payment-from-invoice.  
5. Role packs in `daftar_security_access` (compose, don’t rewrite ACLs).  
6. Extension modules parented under الدفتر.

---

## 10. Audit summary scorecard

| Dimension | Score (1–5) | Note |
|-----------|-------------|------|
| Arabic-first | 3 | Core ops Arabic; security/native leftovers EN |
| Navigation clarity | 2 | Duplicate apps + flat accountant tree |
| Role-based UX | 2 | Packs exist; UI not differentiated |
| Employee simplicity | 3 | Invoice path simplified; treasury/home not |
| Consistency | 2 | Invoice SCSS island |
| Accessibility | 2 | Untested systematically |
| Operational efficiency | 3 | Shortcuts exist; queues not first-class |

**Overall:** Ready for a **UX redesign phase under F04**, without new accounting features.
