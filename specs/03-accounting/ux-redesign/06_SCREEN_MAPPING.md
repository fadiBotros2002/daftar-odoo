# 06 — Screen ↔ Odoo Model / Action Mapping

All proposed screens map to **existing** models and Daftar/native actions. Redesign = views/menus/CSS/copy — not new accounting engines.

---

## 1. Shell & home

| Proposed screen | Model | Action / entry (current) | Change type |
|-----------------|-------|--------------------------|-------------|
| App: الدفتر | — | `menu_daftar_accounting_root` | Rename sections; group menus |
| اليوم | `daftar.accounting.dashboard` | `action_daftar_accounting_dashboard` | Role-conditional form; rename from لوحة المحاسب |
| Hide app: تقارير الدفتر | — | `daftar_account_reports.menu_daftar_reports_root` | Deactivate root or remove `web_icon` application entry |
| Soft-hide native Accounting | — | `account.menu_finance` (upstream) | `groups=` restrict via inherit menuitem in custom module |

---

## 2. Customers (AR)

| Proposed screen | Model | Current Daftar action | Views to evolve |
|-----------------|-------|---------------------|-----------------|
| فواتير للعملاء | `account.move` (`out_invoice`) | `action_daftar_customer_invoice` | list default; form SimpleForm; copy |
| إشعارات تخفيض للعملاء | `account.move` (`out_refund`) | `action_daftar_customer_credit_notes` | labels + consistency |
| قبض من عميل | `account.payment` inbound | `action_daftar_customer_payments` | simplify form; method bank/cash |
| بطاقات العملاء | `res.partner` | `action_daftar_customers` | keep; trim fields if needed |
| تسجيل المقبوض (from invoice) | `account.payment.register` | `action_daftar_register_payment` / wizard form | copy + style |
| PDF فاتورة | report | `action_report_daftar_invoice` | keep |

---

## 3. Vendors (AP)

| Proposed screen | Model | Current Daftar action | Views to evolve |
|-----------------|-------|---------------------|-----------------|
| فواتير من الموردين | `account.move` (`in_invoice`) | `action_daftar_vendor_bill` | align to customer SimpleForm |
| مرتجعات لمورد | `account.move` (`in_refund`) | `action_daftar_vendor_refunds` | labels |
| دفع لمورد | `account.payment` outbound | `action_daftar_vendor_payments` | simplify |
| بطاقات الموردين | `res.partner` | `action_daftar_vendors` | keep |
| مصاريف المكتب | `daftar.office.expense` (module) | `action_daftar_office_expense` | employee-simple form |
| أنواع المصاريف | expense type model | `action_daftar_office_expense_type` | accountant+ menu group |

---

## 4. Treasury

| Proposed screen | Model | Current action(s) | Mapping notes |
|-----------------|-------|-------------------|---------------|
| حركات للتسوية | `account.bank.statement.line` | `action_daftar_bank_transactions` (+ cash twin) | Merge domains bank+cash unmatched; filters for type |
| قبض وصرف | `account.payment` | customer + vendor + cash in/out actions | One action with filters OR keep 2 actions under one menu |
| كشوف البنك/الصندوق | `account.bank.statement` | `action_daftar_bank_statements` | Rename |
| معالج المطابقة | wizard | `daftar.bank.match.wizard` | Copy/UX only |

---

## 5. Employees / advances / payroll

| Proposed screen | Model | Module | Action |
|-----------------|-------|--------|--------|
| سلف الموظفين | advance model | `daftar_employee_advances` | `action_daftar_employee_advance` |
| مسيرات الرواتب | payroll run | `daftar_payroll_accounting` | `action_daftar_payroll_run` |
| الموظفون (مبسّط) | `hr.employee` | `daftar_payroll_accounting` | `action_daftar_simple_employees` |

---

## 6. Reports (F10)

| Proposed screen | Model | Action |
|-----------------|-------|--------|
| ميزان مراجعة | report transient | `daftar_account_reports.action_daftar_report_trial_balance` |
| قائمة الدخل | report transient | `…profit_loss` |
| الميزانية | report transient | `…balance_sheet` |
| كشف حساب شريك | report transient | `…partner_ledger` |

Menus: only under الدفتر → التقارير (duplicate app removed).

---

## 7. Advanced accounting

| Proposed screen | Model | Action |
|-----------------|-------|--------|
| قيود يومية | `account.move` entry | `action_daftar_journal_entries` |
| دليل الحسابات | `account.account` | `action_daftar_accounts` |
| الدفاتر | `account.journal` | `action_daftar_journals` |

Groups unchanged in spirit: user / readonly / manager as today.

---

## 8. Administration (F02)

| Proposed screen | Model | Current | Target |
|-----------------|-------|---------|--------|
| منح حزمة صلاحيات | wizard | under native Accounting EN | Under الدفتر → الإدارة · Arabic |
| تواريخ إقفال الفترات | wizard | same | same move + Arabic |
| مصفوفة الموافقات | `daftar.approval.matrix` | same | same move + Arabic |

---

## 9. Contacts demotion

| Screen | Action | Proposal |
|--------|--------|----------|
| جهات الاتصال | `action_daftar_contacts` | Move under المحاسبة المتقدمة or hide from clerks |

---

## 10. Explicit non-mappings (out of redesign)

| Idea | Why excluded |
|------|--------------|
| New KPI models | Sensitive / F11 deferred |
| New OWL service apps | Not needed for Phase 1 |
| Enterprise report runner | Forbidden |
| Restoring `daftar_account_base` | Forbidden |
