# asas_account_reports

## A. Module Overview

- **Technical name**: `asas_account_reports`
- **Display name**: ASAS Accounting Reports
- **Business purpose**: Provide Odoo 20 Community financial and management statement packs for ASAS Ventures — Balance Sheet, P&L, Trial Balance, General Ledger, Journal Report, Partner Ledger, Aged AR/AP, Cash Flow Statement (pilot), bank/cash extracts, and structured management profitability views — with PDF/XLSX export and AML reconciliation. Does **not** recreate the GL; reads native posted moves/lines (and analytic/PO/budget sources for management layers).
- **Current status**: `design` (documented; **no** installable module folder)
- **Version**: n/a (not scaffolded)
- **Dependencies** (`depends` proposed): `account`, `analytic`; soft/optional: `purchase`, `project`, `stock_account`, `asas_budget_management`, `asas_asset_management`, `asas_employee_advances`, `asas_payroll_accounting`, `asas_project_costing`
- **Related modules**: Later `asas_financial_dashboard` (KPI boards); analytic seed; CoA design; inventory/budget/payroll/asset designs for management columns
- **Do not depend on / restore**: `asas_account_base` (ADR-010); Enterprise `account_reports` (absent from Community)

Full design: [../FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md) (ADR-018).

## B. Business Scenarios

### Scenario: Month-end statutory pack (WF-ACC-007)
- **Actors / roles**: Accountant, Finance Controller
- **Business requirements**: Produce BS, P&L, TB, GL, Aged AR/AP for the period in USD; export PDF/XLSX
- **Preconditions**: Posted operational moves; CoA maps configured (finance-approved before production statutory use); `group_asas_report_user`
- **Steps**: Open report wizard → set dates/comparatives → compute → drill sample lines → export → run REC checklist
- **Expected results**: REC-01..09 pass; Assets = L+E with correct `999998`/`999999` CY earnings treatment
- **Exceptions**: Draft moves excluded; unapproved CoA maps watermarked as management-only

### Scenario: Project profitability review
- **Actors / roles**: Project Manager, Controller
- **Business requirements**: Revenue/cost/margin from posted analytic; commitments separate; timesheets labeled estimate
- **Preconditions**: Analytic distribution on postings; purchase/project installed for commitments (KI-012)
- **Steps**: Filter project → view GL/AN columns → open commitments section → drill to AML/POL
- **Expected results**: No mixing of CM/FC into GL net profit; Path 1/2 actuals not duplicated
- **Exceptions**: C-REV-1 WIP unresolved — WIP section placeholder / hidden until policy

### Scenario: Budget vs actual board
- **Actors / roles**: Controller, Department/Project owner
- **Business requirements**: Show \(B, A, C, R, V, Avail\) with \(Avail = B - A - C - R - V\)
- **Preconditions**: `asas_budget_management` data; native actual/PO sources
- **Steps**: Open management report → reconcile sample line to budget module
- **Expected results**: Same figures as budget design §4; payments not in \(A\)
- **Exceptions**: Missing analytic → understated \(A\) flagged

### Scenario: Cash flow pilot (indirect)
- **Actors / roles**: Controller
- **Business requirements**: Indirect CFS reconciling to Δ cash
- **Preconditions**: RPT-CF-1 accepted for pilot; classification maps (not raw generic tags)
- **Steps**: Run CFS → compare beginning/ending cash to BS
- **Expected results**: CFS-REC-01..04 pass
- **Exceptions**: Unretagged CoA — use ASAS maps only (RPT-CF-TAG-1)

## C. Technical Architecture

- **New models (proposed)**: `asas.financial.report`, `asas.financial.report.line`, `asas.financial.report.line.map`; optional `asas.financial.report.run` / export wizards
- **Inherited**: None required for core reads; optional menu hooks only
- **Computation**: Service aggregating posted `account.move.line` (`balance`/`debit`/`credit`); management extensions read `account.analytic.line`, `purchase.order.line`, budget/asset/advance APIs
- **Reuse native**: Journal Items, Partner Ledger list, Invoice Analysis, Analytic Items, Cashflow Analysis as interim/drill-down — **not** as statutory BS/P&L
- **Community `account.report`**: Optional reference for tax definitions; **not** assumed runnable without Enterprise
- **GL**: Read-only; no duplicate balances; no moves created by reports
- **Security**: report user / manager / management groups; PM/Dept record rules on management views
- **Menus**: Accounting → Reporting → ASAS Statements (+ Management)
- **Exports**: QWeb PDF + XLSX
- **Tests**: REC-* / UAT-RPT-* / CFS-REC-* per design
- **No Enterprise**: no `account_reports` dependency

## D. Implemented Features

| Feature | Status |
|---------|--------|
| Design documentation | `design` (2026-11-26) |
| Installable code | **not started** |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-11-26 | Module spec created at `design`; points to financial reports & dashboards design | Phase 1 foundation; close KI-003 design gap | `modules/asas_account_reports.md`, `FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md` |
