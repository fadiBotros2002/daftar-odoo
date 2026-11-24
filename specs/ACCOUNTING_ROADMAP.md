# Accounting Roadmap — ASAS Ventures (Odoo 20 Community)

**Status**: Phase 1A of `asas_account_base` implemented (2026-11-23); later phases still planned  
**Constraint**: Community only; no Enterprise; no paid Accounting subscription; no core patches.

---

## 1. Principles

1. Reuse the Community `account` / `analytic` engines.
2. Avoid duplicate modules that reimplement invoices, payments, or double-entry.
3. Prefer extending `hr_expense` over a parallel expense engine.
4. Document every module under `custom_addons/specs/modules/` when code exists.
5. Mark features `planned` until code exists.

---

## 2. Recommended Custom Modules

### Keep (recommended)

| Module | Purpose | Why needed |
|--------|---------|------------|
| `asas_account_base` | Company finance foundation: SYP, accountant groups, CoA/tax baseline, journals defaults, naming | Community lacks Syria localization and deliberate accountant unlock |
| `asas_analytic_accounting` | Department + project analytic plans, distribution rules for four ASAS departments | Standard analytic is generic; ASAS costing standards are custom |
| `asas_account_reports` | Balance Sheet, P&L, Trial Balance, General Ledger, Aged AR/AP, Partner Ledger (as needed) | Enterprise `account_reports` absent |
| `asas_employee_advances` | Employee advances / recoveries with GL | Not in Community |
| `asas_asset_management` | Fixed assets register, depreciation entries | No `account_asset` |
| `asas_budget_management` | Analytic / departmental budgets vs actuals | Enterprise `account_budget` absent |
| `asas_payroll_accounting` | Post payroll results to GL with analytics | No Community payroll |
| `asas_financial_dashboard` | Management KPIs over posted moves | After data + reports exist |

### Conditional

| Module | Recommendation |
|--------|----------------|
| `asas_cash_bank` | **Defer** until Community statement/payment UX is tested. Build only if bank reconciliation UX is insufficient without Enterprise widget. |
| `asas_expenses` | **Thin or merge into base/advances**. Prefer configure/extend `hr_expense`; create only for ASAS-specific policies (approval matrix, project rules, advance integration). |

### Do not create (duplicate)

| Temptation | Prefer instead |
|------------|----------------|
| Custom invoice/bill engine | `account.move` |
| Custom payment register | `account.payment` / `account.payment.register` |
| Custom analytic models | Extend `account.analytic.*` |
| Parallel CoA outside `account.account` | Chart template on `account.account` |

---

## 3. Technical Dependency Map

```text
account ──────────────┐
analytic ─────────────┼──► asas_account_base
contacts (partners) ──┤         │
base (SYP currency) ──┘         │
                                ├──► asas_analytic_accounting
                                │         │
                                │         ├──► asas_account_reports
                                │         │
                                │         ├──► asas_cash_bank (optional)
                                │         │
hr + hr_expense ────────────────┼──► asas_expenses (optional)
                                │
                                ├──► asas_employee_advances
                                │
                                ├──► asas_asset_management
                                │
                                ├──► asas_budget_management
                                │
payroll engine (future) ────────┴──► asas_payroll_accounting
                                              │
asas_account_reports + analytics ─────────────┴──► asas_financial_dashboard
```

### Standard Community dependencies (install/configure, not develop)

| Module | Role |
|--------|------|
| `account` | Engine |
| `analytic` | Analytic core |
| `account_payment` | Portal payments (auto with account) |
| `account_debit_note` | Optional debit notes |
| `hr` | Employees / departments |
| `hr_expense` | Expenses |
| `project` + `project_account` | Project ↔ analytic / profitability hooks |
| `contacts` | Partner UI |

---

## 4. Development Order

| Phase | Module | Status | Deliverable |
|-------|--------|--------|-------------|
| 0 | Specs / audit | **done** (2026-11-23) | This roadmap + audit docs |
| 1A | `asas_account_base` | **in_progress / Phase 1A done** | Scaffold, ASAS groups, grant wizard, company/settings markers, chart hooks, tests |
| 1B | `asas_account_base` (extend) | planned | Syrian/ASAS CoA + taxes (finance-approved); optional SYP activation helpers (no silent overwrite) |
| 2 | `asas_analytic_accounting` | planned | Plans for Architecture / Construction / IT / Admin; project rules |
| 3 | `asas_account_reports` | planned | Legal & management statements on Community |
| 4 | Runtime UX decision | planned | Trial Community bank recon → decide `asas_cash_bank` |
| 5 | `asas_expenses` (if needed) + `asas_employee_advances` | planned | Expense policy + advances cycle |
| 6 | `asas_asset_management` | planned | Assets + depreciation moves |
| 7 | `asas_budget_management` | planned | Budget vs analytic actuals |
| 8 | Payroll scope + `asas_payroll_accounting` | planned | Depends on payroll product decision |
| 9 | `asas_financial_dashboard` | planned | Executive views |

**Stop after Phase 1A until approval to start Phase 1B (CoA/taxes).**

---

## 5. Scope of `asas_account_base`

### Phase 1A — implemented (2026-11-23)

1. Module scaffold; depends: `account` only.
2. ASAS groups (`group_asas_accountant`, `group_asas_accounting_admin`) implying Community accounting groups **without** changing `group_account_manager` implications.
3. Wizard + Settings/menu entry to grant access per user.
4. Company/settings localization markers and SYP informational fields (no currency overwrite).
5. Chart template extension hooks (`_asas_localization_ready`, pending code `asas_sy`).
6. Automated install/permission tests on disposable DB `asas_account_base_test`.

### Phase 1B — planned (awaiting approval)

1. Finance-approved Syrian / ASAS CoA + tax/fiscal position data.
2. Optional guided SYP activation (explicit action; never silent overwrite of existing company currency).
3. Journal/account defaults only if required after CoA load (still no automatic move posting).

### Out of scope for `asas_account_base`

- Full financial statement pack → `asas_account_reports`
- Bank recon widget → optional `asas_cash_bank`
- Assets, budgets, payroll, advances
- Enterprise module stubs or paid connectors
- Modifying `addons/account` source

### Open decisions before Phase 1B

| Decision | Options | Status |
|----------|---------|--------|
| CoA design | Full Syrian statutory chart vs ASAS management chart vs start from `generic_coa` and customize | **open** |
| Tax regime | Syrian VAT/taxes as of go-live | **open** |
| Whether analytic plans live in base or dedicated module | Split recommended | proposed: split |
| Multi-company | Single company first | proposed |

---

## 6. Success Criteria (later phases)

- Finance users can post misc entries, invoices, bills, payments in SYP.
- Analytic distribution available on invoices, bills, expenses, misc entries.
- Management can run BS / P&L / TB / GL / Aged without Enterprise.
- Advances and assets post into the same CoA.
- Specs stay updated with each module.

---

## Related Documents

- [ACCOUNTING_CORE_AUDIT.md](ACCOUNTING_CORE_AUDIT.md)
- [ACCOUNTING_FEATURE_MATRIX.md](ACCOUNTING_FEATURE_MATRIX.md)
- [MODULE_REGISTRY.md](MODULE_REGISTRY.md)
- [DECISIONS.md](DECISIONS.md)
