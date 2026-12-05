# 06 — Screen ↔ Odoo Model / Action Mapping

All proposed screens map to **existing** models and ASAS/native actions. Redesign = views/menus/CSS/copy — not new accounting engines.

---

## 1. Shell & home

| Proposed screen | Model | Action / entry (current) | Change type |
|-----------------|-------|--------------------------|-------------|
| App: محاسبة أساس | — | `menu_asas_accounting_root` | Rename sections; group menus |
| اليوم | `asas.accounting.dashboard` | `action_asas_accounting_dashboard` | Role-conditional form; rename from لوحة المحاسب |
| Hide app: تقارير أساس | — | `asas_account_reports.menu_asas_reports_root` | Deactivate root or remove `web_icon` application entry |
| Soft-hide native Accounting | — | `account.menu_finance` (upstream) | `groups=` restrict via inherit menuitem in custom module |

---

## 2. Customers (AR)

| Proposed screen | Model | Current ASAS action | Views to evolve |
|-----------------|-------|---------------------|-----------------|
| فواتير للعملاء | `account.move` (`out_invoice`) | `action_asas_customer_invoice` | list default; form SimpleForm; copy |
| إشعارات تخفيض للعملاء | `account.move` (`out_refund`) | `action_asas_customer_credit_notes` | labels + consistency |
| قبض من عميل | `account.payment` inbound | `action_asas_customer_payments` | simplify form; method bank/cash |
| بطاقات العملاء | `res.partner` | `action_asas_customers` | keep; trim fields if needed |
| تسجيل المقبوض (from invoice) | `account.payment.register` | `action_asas_register_payment` / wizard form | copy + style |
| PDF فاتورة | report | `action_report_asas_invoice` | keep |

---

## 3. Vendors (AP)

| Proposed screen | Model | Current ASAS action | Views to evolve |
|-----------------|-------|---------------------|-----------------|
| فواتير من الموردين | `account.move` (`in_invoice`) | `action_asas_vendor_bill` | align to customer SimpleForm |
| مرتجعات لمورد | `account.move` (`in_refund`) | `action_asas_vendor_refunds` | labels |
| دفع لمورد | `account.payment` outbound | `action_asas_vendor_payments` | simplify |
| بطاقات الموردين | `res.partner` | `action_asas_vendors` | keep |
| مصاريف المكتب | `asas.office.expense` (module) | `action_asas_office_expense` | employee-simple form |
| أنواع المصاريف | expense type model | `action_asas_office_expense_type` | accountant+ menu group |

---

## 4. Treasury

| Proposed screen | Model | Current action(s) | Mapping notes |
|-----------------|-------|-------------------|---------------|
| حركات للتسوية | `account.bank.statement.line` | `action_asas_bank_transactions` (+ cash twin) | Merge domains bank+cash unmatched; filters for type |
| قبض وصرف | `account.payment` | customer + vendor + cash in/out actions | One action with filters OR keep 2 actions under one menu |
| كشوف البنك/الصندوق | `account.bank.statement` | `action_asas_bank_statements` | Rename |
| معالج المطابقة | wizard | `asas.bank.match.wizard` | Copy/UX only |

---

## 5. Employees / advances / payroll

| Proposed screen | Model | Module | Action |
|-----------------|-------|--------|--------|
| سلف الموظفين | advance model | `asas_employee_advances` | `action_asas_employee_advance` |
| مسيرات الرواتب | payroll run | `asas_payroll_accounting` | `action_asas_payroll_run` |
| الموظفون (مبسّط) | `hr.employee` | `asas_payroll_accounting` | `action_asas_simple_employees` |

---

## 6. Reports (F10)

| Proposed screen | Model | Action |
|-----------------|-------|--------|
| ميزان مراجعة | report transient | `asas_account_reports.action_asas_report_trial_balance` |
| قائمة الدخل | report transient | `…profit_loss` |
| الميزانية | report transient | `…balance_sheet` |
| كشف حساب شريك | report transient | `…partner_ledger` |

Menus: only under محاسبة أساس → التقارير (duplicate app removed).

---

## 7. Advanced accounting

| Proposed screen | Model | Action |
|-----------------|-------|--------|
| قيود يومية | `account.move` entry | `action_asas_journal_entries` |
| دليل الحسابات | `account.account` | `action_asas_accounts` |
| الدفاتر | `account.journal` | `action_asas_journals` |

Groups unchanged in spirit: user / readonly / manager as today.

---

## 8. Administration (F02)

| Proposed screen | Model | Current | Target |
|-----------------|-------|---------|--------|
| منح حزمة صلاحيات | wizard | under native Accounting EN | Under محاسبة أساس → الإدارة · Arabic |
| تواريخ إقفال الفترات | wizard | same | same move + Arabic |
| مصفوفة الموافقات | `asas.approval.matrix` | same | same move + Arabic |

---

## 9. Contacts demotion

| Screen | Action | Proposal |
|--------|--------|----------|
| جهات الاتصال | `action_asas_contacts` | Move under المحاسبة المتقدمة or hide from clerks |

---

## 10. Explicit non-mappings (out of redesign)

| Idea | Why excluded |
|------|--------------|
| New KPI models | Sensitive / F11 deferred |
| New OWL service apps | Not needed for Phase 1 |
| Enterprise report runner | Forbidden |
| Restoring `asas_account_base` | Forbidden |
