# Module: daftar_account_reports

## A. Module Overview

| Field | Value |
|-------|--------|
| Technical name | `daftar_account_reports` |
| Business purpose | MVP V1 Arabic financial reports over Community posted moves |
| Current status | **implemented** (DEV) — **20.0.1.3.0** (display_name fix); auto-tests PASS; not finance GO |
| Dependencies | `account` only |
| Related | `daftar_accounting_ui` (menus/dashboard); Feature **F10** V1 subset |
| Out of V1 | Aged AR/AP, cash flow, management profitability, Enterprise `account_reports` |

## B. Business Scenarios

- Accountant opens الدفتر → التقارير → ميزان مراجعة / قائمة الدخل / الميزانية / كشف شريك
- Sets dates → عرض التقرير → optional PDF
- Reads native posted `account.move.line` only — no GL writes

## C. Technical Architecture

- Models: `daftar.financial.report.wizard`, `daftar.financial.report.line` (transient)
- QWeb PDF: `action_report_daftar_financial`
- Menus: standalone «تقارير الدفتر» + nested under الدفتر via UI module
- Security: `account.group_account_readonly` access

## D. Implemented Features

| Feature | Status |
|---------|--------|
| Trial Balance | implemented (code) |
| Profit & Loss | implemented (code) |
| Balance Sheet (+ computed CY earnings) | implemented (code) |
| Partner Ledger | implemented (code) |
| PDF export | implemented (code) |
| Automated tests | coded (`test_v1_reports.py`) |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-12-05 | `_compute_display_name` from `report_type` (20.0.1.3.0) | Breadcrumb showed `daftar.financial.report.wizard,NewId_…` | `models/daftar_report_wizard.py` |
| 2026-11-26 | Design-only spec | ADR-018 | design docs |
| 2026-12-02 | MVP V1 installable scaffold | Owner V1 scope | `daftar_account_reports/**` |
