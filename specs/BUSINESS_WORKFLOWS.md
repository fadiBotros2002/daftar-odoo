# Business Workflows

Cross-module business processes for the custom ERP.

Document end-to-end flows here. Module-specific detail belongs in `modules/<module_name>.md`.

## Status

No custom workflows are implemented yet. Accounting workflows below reflect **Community capabilities** (source-verified 2026-11-23) plus **planned** ASAS customizations. Runtime end-to-end tests: **UNVERIFIED**.

---

## Domain: Project Delivery (Design / Construction / IT)

| ID | Workflow | Actors | Status | Owning modules |
|----|----------|--------|--------|----------------|
| WF-PROJ-001 | Create engagement/project and analytic structure (optional responsible department) | PM, Finance | planned | `project` (+ optional seed/`asas_analytic_accounting`; department via native plan column) |
| WF-PROJ-002 | Plan tasks/phases and assign resources | PM, Team leads | planned | `project` |
| WF-PROJ-003 | Timesheet / progress capture | Employees, PM | planned | TBD |
| WF-PROJ-004 | Project costing vs budget | PM, Finance | planned | analytic + `asas_budget_management` (planned) |

## Domain: Purchasing & Inventory

| ID | Workflow | Actors | Status | Owning modules |
|----|----------|--------|--------|----------------|
| WF-PUR-001 | Project-linked purchase request → RFQ → PO | Requestor, Purchase, PM | planned | TBD |
| WF-INV-001 | Receive materials to stock or project location | Warehouse, Site | planned | TBD |
| WF-INV-002 | Issue materials to project / job | Warehouse, Site | planned | TBD |

## Domain: Accounting

Community engine: `account` (+ `analytic`, `hr_expense`). Custom modules: see [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md).

| ID | Workflow | Actors | Status | Owning modules |
|----|----------|--------|--------|----------------|
| WF-ACC-001 | Vendor bill from PO / project cost | Accounting | planned (Community models exist) | `account`, later purchase links |
| WF-ACC-002 | Customer invoicing from project/SO | Accounting, Sales/PM | planned (Community models exist) | `account` |
| WF-ACC-003 | Analytic distribution for multi-domain jobs (dept ± project) | Accounting, PM | planned | `analytic`, `asas_analytic_accounting` |
| WF-ACC-004 | Register customer/vendor payment and reconcile | Accounting | planned (Community models exist) | `account` (`account.payment`, `account.payment.register`) |
| WF-ACC-005 | Miscellaneous journal entry | Accounting | planned (group-gated in Community) | `account` (accountant group assignment still open — KI-005) |
| WF-ACC-006 | Bank/cash statement matching | Accounting | planned (partial Community; widget ENT) | `account`, optional `asas_cash_bank` |
| WF-ACC-007 | Period financial statements (BS/P&L/TB/GL/Aged) | Finance management | planned (custom required) | `asas_account_reports` |
| WF-ACC-008 | Employee expense reimbursement | Employee, Manager, Accounting | planned (Community `hr_expense`) | `hr_expense`, optional `asas_expenses` |
| WF-ACC-009 | Employee advance issue & recovery | HR, Accounting | planned (custom required) | `asas_employee_advances` |
| WF-ACC-010 | Asset capitalization & depreciation | Accounting | planned (custom required) | `asas_asset_management` |
| WF-ACC-011 | Payroll posting to GL | HR, Accounting | planned (custom required) | `asas_payroll_accounting` |

### WF-ACC-002 — Customer Invoice (Community baseline)

- **Status**: planned (standard models exist; company config pending)
- **Actors**: Accounting, Sales/PM
- **Preconditions**: CoA loaded; sale journal; partner; products/accounts
- **Steps**: 1. Create `account.move` `out_invoice`. 2. Confirm/post. 3. Register payment via `account.payment.register`. 4. Reconcile AR lines.
- **Expected results**: Posted receivable and income lines; payment reconciled
- **Exceptions**: Credit notes (`out_refund`); partial payments
- **Modules / models**: `account.move`, `account.payment`, `account.partial.reconcile`
- **Spec links**: [ACCOUNTING_FEATURE_MATRIX.md](ACCOUNTING_FEATURE_MATRIX.md) #3–#6

### WF-ACC-008 — Employee Expense (Community baseline)

- **Status**: planned (standard `hr_expense` exists)
- **Actors**: Employee, Team Approver, Accounting
- **Preconditions**: `hr_expense` installed; employee linked; expense products/accounts
- **Steps**: 1. Draft expense. 2. Submit. 3. Approve. 4. Accountant posts (`_create_move`). 5. Pay/reconcile.
- **Expected results**: Posted move linked to expense; optional analytic distribution
- **Modules / models**: `hr.expense`, `account.move`
- **Evidence**: `addons/hr_expense/models/hr_expense.py`

## Domain: Analytic Costing (Departments & Projects)

Design reference: [ANALYTIC_ACCOUNTING_DESIGN.md](ANALYTIC_ACCOUNTING_DESIGN.md). Mostly **native** Community analytic; custom only where noted.

| ID | Workflow | Actors | Status | Owning modules |
|----|----------|--------|--------|----------------|
| WF-ANA-001 | Maintain departments as analytic accounts (create/rename/archive) | Finance | planned (native) | `analytic` (+ optional seed in `asas_analytic_accounting`) |
| WF-ANA-002 | Create project with optional responsible department | PM, Finance | planned (native department column; verify `project` app — KI-012) | `project` (+ optional `asas_analytic_accounting` seed/auto-create) |
| WF-ANA-003 | Post revenue with project/department distribution | Accounting | planned (native) | `account`, `analytic` |
| WF-ANA-004 | Post direct cost with analytics | Accounting | planned (native) | `account`, `hr_expense`, `analytic` |
| WF-ANA-005 | Allocate shared/overhead costs (split, reclass, or distribution model) | Accounting | planned (native first) | `account`, `analytic` |
| WF-ANA-006 | Review performance by department/project | Finance, management | planned | analytic pivot; later reports modules |

## Domain: HR

| ID | Workflow | Actors | Status | Owning modules |
|----|----------|--------|--------|----------------|
| WF-HR-001 | Employee on project assignment | HR, PM | planned | `hr`, `project` |
| WF-HR-002 | Attendance / leave affecting delivery capacity | HR, Employees | planned | TBD |
| WF-HR-003 | HR org departments (separate from analytic costing departments) | HR | planned | `hr.department` (optional future sync to analytic — see design decision D2) |

## Template for New Workflow Entries

```markdown
### WF-XXX-000 — Title
- **Status**: planned | in_progress | implemented
- **Actors**: …
- **Preconditions**: …
- **Steps**: 1. … 2. …
- **Expected results**: …
- **Exceptions**: …
- **Modules / models**: …
- **Spec links**: …
```
